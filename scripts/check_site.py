#!/usr/bin/env python3
"""Check the NerdMelons site before it goes live.

Fails on: anything loaded from another host (the site promises no tracking), links to
hosts outside the allowed list, local links to pages that don't exist, images without
alt text, and review notes left in a page.

Usage: python3 scripts/check_site.py [root]
"""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

# Hosts a page may link to (never load from).
LINK_HOSTS = {
    "www.linkedin.com", "linkedin.com", "github.com", "play.google.com", "nerdmelons.com",
    "www.nerdmelons.com", "www.anthropic.com", "privacy.anthropic.com", "openlibrary.org",
    "archive.org", "policies.google.com", "developers.google.com", "www.cloudflare.com", "books.google.com",
}
# The only host a page may load from: Cloudflare Web Analytics (no cookies, nothing personal).
LOAD_HOSTS = {"static.cloudflareinsights.com"}
SKIP_FILES = {"README.md"}
SKIP_DIRS = {".git", ".superpowers", "docs", "scripts", "node_modules", "_site", ".jekyll-cache"}


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.loads, self.links, self.bad_imgs = [], [], 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "img" and "alt" not in a:
            self.bad_imgs += 1
        for key in ("src", "srcset"):
            if a.get(key):
                self.loads.append(a[key])
        if tag == "link" and a.get("href"):
            self.loads.append(a["href"])
        elif tag == "a" and a.get("href"):
            self.links.append(a["href"])


def permalinks(root):
    found = set()
    for md in root.rglob("*.md"):
        if not any(p in SKIP_DIRS for p in md.relative_to(root).parts):
            m = re.search(r"^permalink:\s*(\S+)", md.read_text(), re.M)
            if m:
                found.add(m.group(1).strip("/"))
    return found


def local_exists(root, page, href, pretty):
    path = urlparse(href).path
    if not path:
        return True
    target = (root / path.lstrip("/")) if path.startswith("/") else (page.parent / path)
    target = target.resolve()
    rel = str(target.relative_to(root.resolve())) if target.is_relative_to(root.resolve()) else None
    if target.is_file() or (target / "index.html").is_file():
        return True
    return rel is not None and rel.strip("/") in pretty


def check(root):
    root = Path(root)
    pretty = permalinks(root)
    problems = []
    files = [f for f in root.rglob("*") if f.suffix in (".html", ".md")
             and f.name not in SKIP_FILES and not any(p in SKIP_DIRS for p in f.relative_to(root).parts)]
    for f in files:
        text = f.read_text()
        name = f.relative_to(root)
        if "Notes for review" in text:
            problems.append(f"{name}: still has 'Notes for review'")
        page = Page()
        page.feed(text)
        # Markdown links become <a href> too.
        page.links += re.findall(r"\]\(([^)\s]+)\)", text) if f.suffix == ".md" else []
        if page.bad_imgs:
            problems.append(f"{name}: {page.bad_imgs} image(s) without alt text")
        for src in page.loads:
            for part in src.split(","):
                url = part.strip().split(" ")[0]
                if (urlparse(url).scheme in ("http", "https") or url.startswith("//")) and urlparse(url).hostname not in LOAD_HOSTS:
                    problems.append(f"{name}: loads from another host: {url}")
        for href in page.links:
            u = urlparse(href)
            if u.scheme in ("mailto", "tel") or href.startswith("#") or "{{" in href:
                continue
            if u.scheme in ("http", "https"):
                if u.hostname not in LINK_HOSTS:
                    problems.append(f"{name}: links to a host not on the list: {href}")
            elif not local_exists(root, f, href, pretty):
                problems.append(f"{name}: broken local link: {href}")
    return problems


if __name__ == "__main__":
    problems = check(sys.argv[1] if len(sys.argv) > 1 else ".")
    for p in problems:
        print(p)
    print(f"{len(problems)} problem(s)")
    sys.exit(1 if problems else 0)
