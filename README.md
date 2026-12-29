# nerdmelons.com

The NerdMelons website: Home, How we build, and the apps' privacy policies. Plain HTML pages plus Markdown pages, served by GitHub Pages with no build step of our own. Design: `docs/superpowers/specs/2026-12-23-nerdmelons-site-design.md`.

## Editing

- **Home** is `index.html`, **How we build** is `how-we-build/index.html`. Both use `assets/site.css`.
- **After changing `assets/site.css`**, raise the number in `site.css?v=…` on every page (`index.html`, `how-we-build/index.html`, `shelfish/index.html`, `ordinary-days/index.html`, `_layouts/page.html`). Browsers keep the stylesheet for 10 minutes, so without it visitors can see a new page with old styles.
- **Privacy policies** are Markdown, e.g. `shelfish/privacy.md`. Edit the text and commit, on github.com if you like; GitHub Pages rebuilds the page in a minute or two. Keep the front matter (the lines between `---`) as it is.
- A page with `published: false` in its front matter is not put on the site. Remove that line to publish it, and update its effective date.

## Rules

- Nothing is loaded from other sites except Cloudflare Web Analytics, which counts visits without cookies or personal data (added 23 December 2026; dashboard: Cloudflare → Analytics & Logs → Web Analytics). No other analytics, cookies, embeds or Google Fonts. Fonts live in `assets/fonts` (SIL Open Font License, see `LICENSES.txt`).
- Screenshots come from the Shelfish beta, the Shelfhop prototype or Record of Ordinary Days with sample entries, never Shelfish Private.

## Checking before a push

```sh
python3 scripts/check_site.py .
```

It fails on anything loaded from another host, links to hosts not on its list, broken local links, images without alt text, and leftover "Notes for review".

To look at the HTML pages locally: `python3 -m http.server 8000`, then open http://localhost:8000. (Markdown pages only render on GitHub Pages.)
