# NerdMelons website Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Put nerdmelons.com live on GitHub Pages: Home, How we build, and the Shelfish privacy policy.

**Architecture:** Hand-written HTML pages share one stylesheet and self-hosted fonts. Privacy pages are Markdown, which GitHub Pages' built-in Jekyll renders through one layout. A Python check script guards links, alt text, no-tracking and the privacy page's state.

**Tech Stack:** HTML, CSS, Markdown with GitHub Pages' Jekyll (no local build), Python 3 standard library for checks.

**Spec:** `docs/superpowers/specs/2026-12-23-nerdmelons-site-design.md`

## Global Constraints

- No analytics, cookies or third-party scripts; no request to any host but the site itself (fonts self-hosted).
- Colours: paper #F6F0E1, ink #1C1C1C, red #D93A30, yellow #F7C23E, green #3E7A2E. Type: Fraunces headings, Inter body, Space Mono numbers and code.
- Screenshots from the Shelfish beta or the Shelfhop prototype only, never Shelfish Private.
- Addresses: `/`, `/how-we-build/`, `/shelfish/privacy/` (later `/shelfhop/privacy/`).
- Privacy page publishes without its "Notes for review" section, and only after the partners settle those notes.
- Pages work at 390 px wide.

## Review Focus

- A visitor at phone width: no sideways scrolling on any page. Checked by screenshot at 390 px in Task 3.
- A link to a page that doesn't exist (e.g. `/shelfish/privacy/` before it's published): the check script flags local links whose target file is missing.
- `www.nerdmelons.com` and `http://`: covered by GitHub's HTTPS and `www` CNAME in Task 4.
- A screen reader user: every `<img>` has alt text (empty only for decoration), checked by the script.
- The privacy Markdown rendered by Jekyll: front matter with `layout` and `permalink`, checked after the first GitHub Pages build in Task 4.

---

### Task 1: Site check script

**Files:**
- Create: `scripts/check_site.py`

- [ ] **Step 1:** Write `check_site.py <root>`: for every `.html` and `.md` file, fail on any `src`/`href` to `http(s)://` hosts other than linkedin.com, github.com, play.google.com, nerdmelons.com and the claude/anthropic/google policy pages the privacy policy cites (those are `href`s only; no external `src` at all); fail on a local `href` whose target file (`x/` → `x/index.html` or a Markdown page with that permalink) is missing; fail on an `<img>` without an `alt` attribute; fail if any file contains "Notes for review".
- [ ] **Step 2:** Run it on an empty folder with one bad page (external font link, missing alt) and see both reported; exit code 1.
- [ ] **Step 3:** Commit.

### Task 2: Shared look and Home

**Files:**
- Create: `index.html`, `assets/site.css`, `assets/fonts/*.woff2` (+ `assets/fonts/OFL.txt`), `assets/img/*`

- [ ] **Step 1:** Fonts: Fraunces 600/800, Inter 400/600/700, Space Mono 400/700, Latin subsets, from the `@fontsource` npm packages (OFL); `@font-face` in `site.css`.
- [ ] **Step 2:** Images: NerdMelons logo (~/Downloads/Gemini_Generated_Image_1e82958399d2ce1e.jpeg), Shelfhop logo (~/Downloads/shelfhop.jpeg, cropped), Shelfish Home and Shelfhop Reading shelves screenshots; resized to at most twice their display size and compressed.
- [ ] **Step 3:** `index.html` from the canvas's Home artboard, inline styles moved into `site.css` classes, one block per section; footer links the Shelfish privacy policy once published.
- [ ] **Step 4:** `python3 scripts/check_site.py .` passes.
- [ ] **Step 5:** Commit.

### Task 3: How we build and the privacy page

**Files:**
- Create: `how-we-build/index.html`, `_config.yml`, `_layouts/page.html`, `shelfish/privacy.md`

- [ ] **Step 1:** `how-we-build/index.html` from the canvas artboard, numbers as of 23 December (263 commits, 95%, 14 days, 1 day).
- [ ] **Step 2:** `_layouts/page.html` with the shared header and footer; `_config.yml` setting the title and excluding `docs/` and `scripts/`.
- [ ] **Step 3:** `shelfish/privacy.md` with front matter `layout: page`, `permalink: /shelfish/privacy/`, from the Claude Doc draft minus its review notes. Kept out of the first push until the partners settle the notes.
- [ ] **Step 4:** Screenshot each HTML page at 390 px and 1280 px in headless Chrome; no sideways scroll, nothing cut off.
- [ ] **Step 5:** Check script passes; commit.

### Task 4: GitHub and the domain (needs the partners)

- [ ] **Step 1:** Partner: create the NerdMelons GitHub organization and invite Ji Hee.
- [ ] **Step 2:** Create the public repository in it, push main, add `CNAME` with `nerdmelons.com`, turn on Pages from main.
- [ ] **Step 3:** Partner: at Porkbun, add A records 185.199.108.153, .109.153, .110.153, .111.153 for the bare domain and a CNAME `www` → `<org>.github.io`.
- [ ] **Step 4:** After DNS works, turn on Enforce HTTPS; check `/`, `/how-we-build/` and (once published) `/shelfish/privacy/` over HTTPS and from `www`.
