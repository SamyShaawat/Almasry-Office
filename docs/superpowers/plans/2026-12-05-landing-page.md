# Al Masry Office Landing Page Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Replace the 2003 Flash site with one static, responsive, animated, SEO-complete landing page.

**Architecture:** Plain `index.html` + Tailwind-compiled `styles.css` + tiny `main.js`. No framework, no runtime deps. Deployable by uploading `site/` to cPanel `public_html`.

**Tech Stack:** HTML5, Tailwind CSS v4 standalone CLI (no Node project), vanilla JS, Python 3 stdlib for checks.

**Spec:** `docs/superpowers/specs/2026-12-05-landing-page-design.md`

## Global Constraints

- Content ONLY from old site (captured in spec). No invented copy, stats, photos, testimonials.
- English only, `lang="en"`.
- Colours: navy `#344a79`, steel grey `#868686`, white, near-black text. Font: Inter (self-hosted woff2).
- Design language: Siemens iX (radius ≤4px, 8px grid, dense layout, strong dividers). No gradient blobs, glassmorphism, emoji.
- Logo: existing `images/0t-2.JPG` unchanged (copied to `site/assets/logo.jpg`).
- All motion off under `prefers-reduced-motion: reduce`; durations 150–500 ms; no loops/parallax.
- Works 320px → 2560px+, portrait + landscape, 200% zoom; no horizontal scroll.
- Git: one branch + PR into `dev` per task; branch `task-N-<slug>`; NO Claude co-author/attribution in commits or PRs.

## Review Focus

- 320px phone with long spec lists → wraps, never overflows. (Task 3 width sweep.)
- JS disabled → all content visible (hide-before-reveal only under `html.js`). (Task 3 check.)
- Reduced-motion user → no animations/transforms. (Task 3 check.)
- Old Google links (`about.shtml`, `0hydraulic.shtml` …) → 301, not 404. (Task 4 check.)
- Phone conversion typo → every `tel:` matches table exactly. (Task 2 check.)

---

## File Structure

```
site/                 deploy root (upload this)
  index.html
  styles.css          build output (committed)
  main.js
  assets/logo.jpg, assets/fonts/inter-*.woff2, assets/favicon.png
  sitemap.xml, robots.txt, .htaccess
src/input.css         Tailwind source + @theme tokens + keyframes
tools/build.sh        fetch standalone CLI if missing (gitignored), build minified CSS
tests/check.py        stdlib HTML/content/SEO checks (grows per task)
```

---

### Task 0: CI/CD (GitHub Actions → cPanel over SSH)

Branch `task-0-ci-cd`. **Files:** `.github/workflows/ci-cd.yml`, `tests/check.py` (stub: runs every `check_*`, passes when none fail).

- Triggers: `pull_request` → dev, `push` → dev.
- Job `ci`: checkout, `bash tools/build.sh` (if present), `python3 tests/check.py`.
- Job `deploy`: `needs: ci`, only `push` to `dev`, `environment: production`, `concurrency: deploy`. Writes `SSH_PRIVATE_KEY` to `~/.ssh/id`, `ssh-keyscan -p $SSH_PORT $SSH_HOST`, then `rsync -az --exclude-from=.deployignore site/ $SSH_USER@$SSH_HOST:$DEPLOY_PATH/` (no `--delete`).
- `DEPLOY_PATH` = repo variable `vars.DEPLOY_PATH`, default `public_html/new` (preview at `/new/`) so half-built tasks never replace the live site. Launch = owner sets `DEPLOY_PATH=public_html`.
- Skips deploy if `site/` missing.

- [ ] Step 1: `python3 tests/check.py` passes locally (no checks yet).
- [ ] Step 2: Workflow written; `actionlint` (if available) or YAML parse OK.
- [ ] Step 3: Commit, push, PR → CI job green on the PR.

### Task 1: Scaffold, tokens, build, page shell

Branch `task-1-scaffold`.

**Files:** Create `src/input.css`, `tools/build.sh`, `.gitignore`, `site/index.html` (head + header + empty sections + footer), `site/assets/logo.jpg`, `site/assets/fonts/`, `tests/check.py`.

**Interfaces — Produces:**
- Section ids `#about`, `#products`, `#contact`; hero holds the only `<h1>`.
- Theme tokens: `--color-navy:#344a79`, `--color-steel:#868686`, `--color-ink:#1a1f2b`, `--font-sans:"Inter",system-ui,sans-serif`, `--radius-ix:4px`.
- CSS: `.reveal` hidden only under `html.js`; `.reveal.is-in` visible; keyframes `fade-up`, `draw-line`.
- `tests/check.py`: `load() -> str` (index.html text), runs every `check_*()`, exits 1 on any failure.

- [ ] Step 1: Write `tests/check.py` with `check_shell()`: one `<h1>`; ids about/products/contact; `<link rel="stylesheet" href="styles.css">`; logo `<img>` has `alt`, `width`, `height`.
- [ ] Step 2: `python3 tests/check.py` → FAIL (no index.html).
- [ ] Step 3: `tools/build.sh` downloads `tailwindcss-linux-x64` (GitHub release) to `tools/tailwindcss` if missing, runs `-i src/input.css -o site/styles.css --minify`. Copy logo + Inter woff2 (400/600/700 latin). Write shell HTML.
- [ ] Step 4: `bash tools/build.sh && python3 tests/check.py` → PASS.
- [ ] Step 5: Commit, push, `gh pr create --base dev`.

### Task 2: Content sections

Branch `task-2-content`. **Consumes:** ids + tokens from Task 1.

Hero (tagline from `index.shtml`), About (`about.shtml`, typos fixed), Products as 3 tab panels — Hydraulic: Bosch Rexroth, Eaton (Vickers / Char-Lynn / Aeroquip lines), Uranie; Pneumatic: AVENTICS (Emerson), Metal Work; Sealing: Freudenberg Sealing Technologies (Merkel) — lists/specs verbatim from old pages. Contact: both offices, sales, tech support, `info@almasry-office.com`. Tab ARIA: `role="tablist"`/`tab`/`tabpanel`, `aria-controls`; without JS all panels visible. Layout: 1 col → `sm:grid-cols-2` → `lg:grid-cols-3`; offices `lg:grid-cols-2`; container `max-w-[1280px] mx-auto`; `clamp()` headings.

| Who | Display | tel: |
|---|---|---|
| Alexandria tel/fax | +20 3 429 3041 | +2034293041 |
| Alexandria tel | +20 3 426 4820 | +2034264820 |
| Borg El Arab tel/fax | +20 3 459 3385 | +2034593385 |
| Kamal Al-Masry (sales + tech support) | +20 100 120 1144 | +201001201144 |
| Mohamed Ter Elbar | +20 100 166 4840 | +201001664840 |
| Mohamed Farouk (sales + tech support) | +20 100 166 4842 | +201001664842 |
| Amr Abd El-Haliem | +20 100 166 4841 | +201001664841 |
| Office mobile | +20 100 166 4845 | +201001664845 |
| Mohamed Abdallah (Borg El Arab) | +20 100 166 4843 | +201001664843 |
| Ayman Kamal (Borg El Arab) | +20 100 166 4844 | +201001664844 |

- [ ] Step 1: `check_content()`: every `tel:` above present; each brand name present; `1978`, `1992`, `Alexandria`, `Borg El Arab` present; `Suez`, `Lorem`, `testimonial` absent.
- [ ] Step 2: Run → FAIL.
- [ ] Step 3: Write content HTML.
- [ ] Step 4: Build + run → PASS.
- [ ] Step 5: Commit, PR.

### Task 3: Motion, interactions, responsive polish

Branch `task-3-motion`. **Consumes:** `.reveal`, keyframes, tab markup.

**Produces `site/main.js` (defer):** adds `js` to `<html>`; IntersectionObserver → `.is-in` with stagger via `--d`; header `.is-scrolled` after 8px; active nav link per section; tabs (click + arrow keys, sliding indicator, cross-fade); count-up on `[data-count]`; mobile menu toggle updating `aria-expanded`. CSS: hover effects inside `@media (hover:hover)`; hero `min-height:100svh`; `env(safe-area-inset-*)` padding; reduced-motion block disabling animation/transition/transform.

- [ ] Step 1: `check_motion()`: `<script src="main.js" defer>`; CSS has `prefers-reduced-motion` and `hover:hover`; `.js .reveal` rule exists (not bare `.reveal{opacity:0}`); menu button has `aria-expanded` + `aria-controls`.
- [ ] Step 2: Run → FAIL.
- [ ] Step 3: Implement.
- [ ] Step 4: Build + run → PASS. Browser (local `python3 -m http.server -d site`): at 320, 360, 375, 414, 768, 834, 1024, 1280, 1440, 1920, 2560 `scrollWidth <= innerWidth` true; landscape 812×375 hero not clipped; tabs, menu, keyboard work; screenshots 375 + 1440.
- [ ] Step 5: Commit, PR.

### Task 4: SEO + redirects

Branch `task-4-seo`. **Files:** `site/index.html` head; create `site/sitemap.xml`, `site/robots.txt`, `site/.htaccess`, `site/assets/favicon.png` (crop of logo "M").

Title `Al Masry Office — Hydraulic, Pneumatic & Sealing Systems, Alexandria`; meta description from about text (≤160); canonical `https://almasry-office.com/`; OG + Twitter (image = logo); JSON-LD `Organization` + 2 `LocalBusiness` (Task 2 data). `.htaccess`: force HTTPS, `Redirect 301` `index.shtml`→`/`, `about.shtml`→`/#about`, `contact.shtml`→`/#contact`, `product.shtml` `supplires.shtml` `techsupp.shtml` `00hydraulic.shtml` `0hydraulic.shtml` `0pneumatic.shtml` `0sealing.shtml` `electronic.shtml`→`/#products`; gzip + cache headers.

- [ ] Step 1: `check_seo()`: title ≤70 chars; description 50–160; canonical; `og:title/description/image`; JSON-LD `json.loads` OK with 2 `LocalBusiness`; all 11 old `.shtml` in `.htaccess`; robots references sitemap.
- [ ] Step 2: Run → FAIL.
- [ ] Step 3: Implement.
- [ ] Step 4: Run → PASS. Lighthouse on local server: SEO ≥95, Accessibility ≥95, Performance ≥90.
- [ ] Step 5: Commit, PR.

### Task 5 (owner action, no code): Deploy

No upload without owner approval. After PRs merged and owner confirms numbers/brands/sole-agent: move old files to `public_html/old-2003/`, upload `site/*`, verify `curl -sI https://almasry-office.com/about.shtml` → 301.
