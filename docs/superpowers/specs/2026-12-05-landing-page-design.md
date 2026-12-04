# Al Masry Office — Landing Page Redesign

## Intent
Replace the 2003 Flash site (almasry-office.com) with one modern landing page that defines the company: who they are, what they supply, how to reach them. Informational only — no ordering, no forms.

## Goals
- Simple, modern, fast single page; fully responsive.
- Full on-page + technical SEO.
- Look grounded in a real design system (Flowbite; was Siemens iX until 2026-12-05), not a generic AI template.

## Non-goals
- No new marketing copy, stats, testimonials, photos or claims. Only content from the old site.
- No Arabic version (no Arabic copy exists).
- No CMS, framework, backend, or contact form.

## Anti-goals (failure even if it works)
- Looks like an AI/stock template (gradient blobs, glassmorphism, emoji icons, invented "Why choose us" blocks).
- Any invented fact, number, or brand.

## Content (source: old site, captured 2026-12-04)
- **Hero:** company name + tagline paragraph from `index.shtml`.
- **About:** `about.shtml` text (est. 1978; Alexandria office 1992; hydraulic, pneumatic, sealing; overhaul, tested, guaranteed). Light grammar/typo fixes only.
- **Products:** from unlinked `0hydraulic.shtml`, `0pneumatic.shtml`, `0sealing.shtml` — grouped Hydraulic / Pneumatic / Sealing, per-brand cards with the original product lists/specs.
- **Contact:** `contact.shtml` — Alexandria (Semoha) office, Borg El Arab office, sales people, technical support, email.

### Approved updates
- Mobile numbers converted to 2011 Egyptian 11-digit format (`010xxxxxxx` → `0100xxxxxxx`), shown as `+20 …`, `tel:` links. Landlines unchanged.
- Brand names modernised: Rexroth → Bosch Rexroth; Bosch pneumatics → AVENTICS (Emerson); Vickers / Char-Lynn / Aeroquip → under Eaton; Simrit/Merkel → Freudenberg Sealing Technologies (Merkel). Uranie, Metal Work unchanged.
- Dropped: `HM_Arrays.js` (foreign shipping menu), Flash movie, empty Suppliers/Tech Support pages.

### Owner must verify before launch
- Each salesperson still on listed number.
- Brands still carried; "Sole Agent" (Vickers, Metal Work) still valid.

## Approaches considered
- **A. Single static HTML page** — picked. Matches "just a landing page"; fastest; strongest one-page SEO.
- B. Landing + 3 product pages — better brand-search ranking, more upkeep. Possible later.
- C. Same as A with Material Design 3 — softer, app-like feel.

Design system: **Flowbite** (owner switched from Siemens iX on 2026-12-05). Flowbite 4 tokens + plugin; brand tokens set to logo navy. Flowbite JS not used — own tabs/menu script kept (works without JS).

## Design
- **Design language:** Flowbite 4 default theme — `rounded-base` (12px), `shadow-xs`, Flowbite button / card / underline tabs / badge / alert styles, token classes (`bg-brand`, `text-heading`, `text-body`, `border-default`).
- **Colours (from logo):** primary navy `#344a79`, steel grey `#868686`, white, near-black text; navy tints for surfaces.
- **Font:** Inter (self-hosted woff2) — iX's Siemens Sans is proprietary.
- **Logo:** existing image unchanged; swapped when owner supplies a sharper file.
- **Animations** (CSS keyframes + Tailwind utilities, tiny IntersectionObserver script; all off under `prefers-reduced-motion`):
  - Hero: logo + heading fade-up on load, staggered (heading → tagline → buttons), thin navy line draws left→right under heading.
  - Header: transparent → solid white with shadow on scroll; active nav link underline slides to current section.
  - Sections: fade + 16px slide-up as they enter viewport; product cards stagger in one by one.
  - Products: tabs Hydraulic / Pneumatic / Sealing with sliding indicator and cross-fade of panel.
  - Cards: hover lift (translate-y -4px) + navy top border grows; spec list rows highlight on hover.
  - "Since 1978" / "1992" year markers count up when visible (real numbers only).
  - Contact: phone/email links underline-slide on hover; smooth scroll for anchor nav.
  - Motion kept short (150–500 ms, ease-out), no looping or parallax.
- **Responsive** (mobile-first, Tailwind breakpoints):
  - `<640px`: single column; header collapses to hamburger opening full-width slide-down menu; tabs become horizontally scrollable chips; phones as large tap targets (min 44px).
  - `sm 640–1024px`: 2-column product cards, offices stacked.
  - `lg ≥1024px`: 3-column product cards, offices side by side, max content width ~1200px.
  - `xl ≥1280px` / `2xl ≥1536px`: wider gutters, larger fluid type; content capped (~1280px) and centred so lines stay readable on 1920px, 2560px and 4K screens; section backgrounds still span full width.
  - Fluid type and spacing (`clamp()`) everywhere, so every in-between width fits, not just breakpoints.
  - Short/landscape screens (phones sideways, small laptops): hero height uses `min-height` with `svh` units, never cut off; menu scrollable.
  - Safe-area insets for notched phones; works at 200% browser zoom; touch and mouse both supported (hover effects only on hover-capable devices).
  - Logo and images scale with `max-width:100%`; no horizontal scroll from 320px up.
  - Tested at 320, 360, 375, 414, 768, 834, 1024, 1280, 1440, 1920, 2560 widths, portrait and landscape.
- **Layout:** sticky header (logo + anchor nav), Hero, About, Products (3 tabbed groups), Contact (2 office blocks + team), footer.

## SEO
- Semantic HTML5, one `h1`, ordered headings, `lang="en"`.
- Title, meta description, canonical, Open Graph, Twitter card.
- JSON-LD: `Organization` + two `LocalBusiness` entries (both offices, phones, email).
- `sitemap.xml`, `robots.txt`, favicon from logo.
- 301 redirects in `.htaccess`: old `*.shtml` → `/` or matching `#section`.
- Image `alt`, width/height, lazy-load; no render-blocking JS.

## Build / deploy
- Files: `index.html`, `styles.css` (Tailwind standalone CLI build, minified), `main.js` (tiny reveal script), `assets/`, `sitemap.xml`, `robots.txt`, `.htaccess`.
- Source `src/input.css` + Tailwind config kept in repo.
- Deploy: upload to `public_html` via cPanel File Manager — only with owner approval. Old files left untouched until owner approves removal.

## Left to builder
Exact spacing/typography values, card layout, mobile nav behaviour, redirect map per old URL.
