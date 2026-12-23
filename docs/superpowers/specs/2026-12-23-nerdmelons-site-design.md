# NerdMelons website: design

23 December 2026. Agreed by Sandia Trent and Ji Hee Han in conversation; written up by Claude.

## Why

NerdMelons is Sandia's and Ji Hee's two-person app workshop. The site does two jobs:

1. **A business card.** It shows Shelfish and Shelfhop to people who might use them, and shows recruiters and collaborators how the two of you build with AI agents. It will be shared on LinkedIn and features both partners equally.
2. **A home for the apps' legal pages.** Google Play needs a public privacy policy address for Shelfish before the closed test. Shelfhop will need one later.

## Goals

- Put the two agreed mockup pages live at nerdmelons.com: Home and How we build (canvas: https://claude.ai/artifact/1rjZq2UQDdLbkkd73kssK8).
- Publish the Shelfish privacy policy at `nerdmelons.com/shelfish/privacy`, and leave a clear place for `nerdmelons.com/shelfhop/privacy`.
- Keep privacy text easy for either partner to change, including in the browser on github.com.
- Make it easy to rebuild as a larger site later without rewriting the content.

## Non-goals

- No blog, contact form, sign-up or shop for now.
- No Shelfhop privacy page until Shelfhop has a policy to publish.

## Anti-goals

- **No tracking.** No analytics, no cookies, no third-party scripts. The site should keep the same promise as the apps: nothing collected to sell. A privacy policy page that tracks its readers would undercut itself. Changed 23 December 2026: Cloudflare Web Analytics added to count visits. It sets no cookies and collects nothing personal; it is the only outside script.
- No personal library data, and nothing from Shelfish Private: screenshots come from the beta or the prototype only.

## Approaches considered

1. **Plain HTML pages, with the privacy pages in Markdown.** GitHub Pages turns Markdown into pages by itself, so there's no build tool. **Picked**, on condition that the site can be rebuilt as a larger one later.
2. **Astro.** Shared header and footer and room to grow, but it needs Node and a build step on GitHub, and is harder to edit on github.com. Kept as the upgrade path.

## Design

**Pages**

| Address | Source | Notes |
|---|---|---|
| `/` | `index.html` | Home, as in the canvas: logo and tagline, the two partners' LinkedIn links, a Shelfish band with the Home screenshot, a Shelfhop band with its logo and the Reading shelves screenshot, a How we build band, the footer. |
| `/how-we-build/` | `how-we-build/index.html` | As in the canvas, with the numbers refreshed on 23 December. |
| `/shelfish/privacy/` | `shelfish/privacy.md` | The Shelfish privacy policy, without its "Notes for review" section. |
| `/shelfhop/privacy/` | later | Not built yet. |

The footer links each published privacy page. The Shelfish band also links its privacy policy.

**Built from:** one shared stylesheet (`assets/site.css`) with the canvas's colours (paper #F6F0E1, ink #1C1C1C, red #D93A30, yellow #F7C23E, green #3E7A2E) and type (Fraunces headings, Inter body, Space Mono for numbers and code). The Markdown pages use a small layout file (`_layouts/page.html`) with the same header, footer and stylesheet.

**Fonts are served from the site itself**, not from Google Fonts, so visitors' browsers don't contact Google. (Claude's call, following the no-tracking anti-goal.)

**Images:** the NerdMelons logo, the Shelfhop logo and the two hero screenshots, resized and compressed, with alt text. Pages work at phone width.

**Hosting:** a public GitHub repository, GitHub Pages from the main branch, the custom domain nerdmelons.com with HTTPS. At Porkbun, the domain gets GitHub's four A records and a `www` CNAME. The repository holds only the site.

**Path to a larger site:** each page section is a self-contained block of HTML, so it can become an Astro component as it is. The Markdown pages move into Astro unchanged, and the addresses stay the same.

## Decided by the partners

- Hosting on GitHub Pages; plain HTML plus Markdown (approach 1).
- Hero screenshots: Shelfish Home (beta version 69) and Shelfhop Reading shelves.
- No role labels; each name links to that partner's LinkedIn profile.
- Show the numbers. Every change is a pull request that a person approves, true for both apps. Showing the Shelfhop house rules and commit log is fine.
- Codex is on "Our bench".

## Open before going live

1. **Which GitHub account owns the repository:** Sandia's (sandiatrent-cmyk) or a new NerdMelons organization with both partners as owners.
2. **The Shelfish privacy policy's review notes:** whether it names the two partners, and how to describe Anthropic's data retention. The policy page can't go live until these are settled.

## Left to the builder

Exact spacing, the phone-width layout, image sizes, and the wording of alt text.
