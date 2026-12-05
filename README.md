# Al Masry Office — Website

Landing page for **Al Masry Office for Industrial Services** (Alexandria, Egypt): hydraulic, pneumatic and sealing components, systems and overhaul service.

**Live demo:** https://demo.almasry-office.com/

Replaces the 2003 Flash site at almasry-office.com, which stays untouched until launch. All content comes from the old site; nothing is invented.

## Stack

- Static HTML (`site/index.html`), no framework
- [Tailwind CSS 4](https://tailwindcss.com) + [Flowbite 4](https://flowbite.com) design tokens, brand colours taken from the logo (navy `#344a79`, steel `#868686`)
- Vanilla JS (`site/main.js`): tabs, mobile menu, scroll reveal, skeleton loading, endless product strip
- Fonts self-hosted: Inter (body), Barlow Condensed (display)
- Images: WebP, compressed, lazy-loaded with skeleton placeholders

## Run locally

Requires Node 26 (see `.nvmrc`) and Python 3.

```bash
npm ci
npm run build                         # compile site/styles.css
python3 -m http.server 8080 -d site   # open http://localhost:8080
```

While editing, run `npm run dev` in a second terminal to rebuild the CSS on save.

## Checks

```bash
npm run check
```

`tests/check.py` (Python stdlib only) verifies page structure, content (phone numbers, brands, no invented copy), motion/accessibility rules, SEO tags, redirects and image rules.

## Project layout

```
site/            deploy root (uploaded as-is)
  index.html     the page
  main.js        interactions
  styles.css     build output (not committed)
  assets/        logo, favicons, fonts, product photos (WebP)
  .htaccess      HTTPS, 301s from old .shtml pages, noindex on demo host, caching
  robots.txt, sitemap.xml
src/input.css    Tailwind source: Flowbite theme, tokens, components, animations
tests/check.py   static checks
docs/superpowers/ design spec and implementation plan
```

## CI/CD

GitHub Actions (`.github/workflows/ci-cd.yml`) runs **on merge to `dev`** only:

1. **ci** — build CSS, run `tests/check.py`
2. **deploy** (only if ci passes) — `rsync` `site/` to the cPanel server over SSH

Deploy target is the repo variable `DEPLOY_PATH` (currently `public_html/demo.almasry-office.com`). Set it to `public_html` to go live on almasry-office.com.

Required `production` environment secrets: `SSH_PRIVATE_KEY`, `SSH_HOST`, `SSH_USER`, `SSH_PORT`.

## Workflow

- Default branch: `dev`
- One branch + pull request per change, merged into `dev`

## Before going live

- Confirm phone numbers, brands carried, and "Sole agent" status
- Back up the old site files, then set `DEPLOY_PATH=public_html`

© Al Masry Office for Industrial Services · Powered by [Rowad](https://rowad.com)
