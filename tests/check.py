"""Static checks for the landing page. Stdlib only. Exit 1 on any failure."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"


def load(name="index.html"):
    return (SITE / name).read_text(encoding="utf-8")


def check_shell():
    html = load()
    assert html.count("<h1") == 1, "need exactly one <h1>"
    for sid in ("about", "products", "contact"):
        assert f'id="{sid}"' in html, f"missing section #{sid}"
    assert '<link rel="stylesheet" href="styles.css">' in html, "styles.css not linked"
    m = re.search(r'<img[^>]*src="assets/logo\.webp"[^>]*>', html)
    assert m, "logo img missing"
    for attr in ("alt=", "width=", "height="):
        assert attr in m.group(0), f"logo img missing {attr}"
    assert (SITE / "styles.css").stat().st_size > 1000, "styles.css not built"


TEL = ["+2034293041", "+2034264820", "+2034593385", "+201001201144",
       "+201001664842", "+201001664845"]
BRANDS = ["Bosch Rexroth", "Eaton", "Vickers", "Char-Lynn", "Aeroquip", "Uranie",
          "AVENTICS", "Emerson", "Metal Work", "Freudenberg Sealing Technologies", "Merkel"]


def check_content():
    html = load()
    for tel in TEL:
        assert f'href="tel:{tel}"' in html, f"missing tel:{tel}"
    for brand in BRANDS:
        assert brand in html, f"missing brand {brand}"
    for s in ("1978", "1992", "Alexandria", "Borg El Arab", "mailto:info@almasry-office.com"):
        assert s in html, f"missing {s}"
    low = html.lower()
    for bad in ("suez", "lorem", "testimonial"):
        assert bad not in low, f"forbidden text {bad}"
    assert 'class="tabs' in html and len(re.findall(r'class="panel[ "]', html)) == 3, "need 3 product panels"



def check_motion():
    html = load()
    css = (SITE / "styles.css").read_text(encoding="utf-8")
    assert '<script src="main.js" defer></script>' in html, "main.js not deferred"
    assert (SITE / "main.js").exists(), "main.js missing"
    assert "prefers-reduced-motion" in css, "no reduced-motion rule"
    assert "hover:hover" in css.replace(" ", ""), "hover effects not gated"
    assert re.search(r"\.js \.reveal\{", css), "reveal hiding must be scoped to .js"
    assert not re.search(r"(^|})\.reveal\{[^}]*opacity:0", css), "bare .reveal hides content without JS"
    m = re.search(r'<button[^>]*class="[^"]*menu-btn[^"]*"[^>]*>', html)
    assert m and "aria-expanded=" in m.group(0) and "aria-controls=" in m.group(0), "mobile menu button needs aria"
    assert "100svh" in css and "safe-area-inset" in css, "svh/safe-area missing"



OLD_PAGES = ["index", "about", "contact", "product", "supplires", "techsupp",
             "00hydraulic", "0hydraulic", "0pneumatic", "0sealing", "electronic"]


def check_seo():
    html = load()
    title = re.search(r"<title>(.*?)</title>", html).group(1)
    assert title == "Al Masry Office for Industrial Services | Hydraulics, Pneumatics &amp; Sealing in Alexandria", f"title must match the Arabic title's pattern (owner request), got {title!r}"
    ar = load("ar/index.html")
    assert '<html lang="ar" dir="rtl"' in ar, "Arabic page must be lang=ar dir=rtl"
    for page in (html, ar):
        assert 'hreflang="ar" href="https://almasry-office.com/ar/"' in page and 'hreflang="en" href="https://almasry-office.com/"' in page, "hreflang pair"
    assert not re.search(r'(?:href|src)="assets/', ar), "Arabic page asset paths must be ../assets/"
    desc = re.search(r'<meta name="description" content="([^"]*)"', html)
    assert desc and 50 <= len(desc.group(1)) <= 160, "meta description 50-160 chars"
    assert '<link rel="canonical" href="https://almasry-office.com/">' in html, "canonical"
    for prop in ("og:title", "og:description", "og:image", "og:url"):
        assert f'property="{prop}"' in html, f"missing {prop}"
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
    assert blocks, "no JSON-LD"
    data = json.loads(blocks[0])
    types = [n.get("@type") for n in data["@graph"]]
    assert types.count("LocalBusiness") == 2 and "Organization" in types, f"JSON-LD types {types}"
    ht = (SITE / ".htaccess").read_text().replace("\\.", ".")
    for page in OLD_PAGES:
        assert f"{page}.shtml" in ht, f"no redirect for {page}.shtml"
    assert "X-Robots-Tag" in ht, "demo host must be noindex"
    assert "Sitemap: https://almasry-office.com/sitemap.xml" in (SITE / "robots.txt").read_text()
    assert "<loc>https://almasry-office.com/</loc>" in (SITE / "sitemap.xml").read_text()
    assert (SITE / "assets/favicon.png").exists(), "favicon"



def check_review_fixes():
    html = load()
    assert 'role="tab"' not in html and 'role="tablist"' not in html, "tab roles must be added by JS, not static HTML"
    ht = (SITE / ".htaccess").read_text()
    assert "Redirect 301" not in ht, "use RewriteRule [NE] so # is not encoded"
    for page in OLD_PAGES:
        assert re.search(rf"RewriteRule \^{page}\\.shtml\$ \S+ \[R=301,L,NE\]", ht), f"{page} rule"
    assert "<If " not in ht and "<IfModule mod_headers.c>" in ht and "env=NOINDEX" in ht, "noindex via env + IfModule"
    js = (SITE / "main.js").read_text()
    assert "btn.focus()" in js, "Escape must return focus to menu button"
    wf = (ROOT / ".github/workflows/ci-cd.yml").read_text()
    assert wf.count("git remote set-url origin") == 2, "strip token from clone URL"
    assert re.search(r'&copy; <span data-year>\d{4}</span> Al Masry Office for Industrial Services', html), "footer copyright"
    assert 'href="https://rowad.com"' in html and "Powered by" in html, "Rowad credit"
    assert "data-year" in js, "year must be set dynamically"
    for invented in ("Talk to our team", "Fluid power specialists", "Brands we supply", "Borg El Arab, Alexandria, Egypt"):
        assert invented not in html, f"copy not from old site: {invented}"
    assert "eyebrow" not in html, "small labels above headings removed (owner request)"



def check_images_lazy():
    html = load()
    imgs = re.findall(r"<img[^>]*>", html)
    assert imgs, "no images found"
    for img in imgs:
        if 'src="assets/logo.webp"' in img:
            # logo is the LCP element: must load eagerly with high priority
            assert 'fetchpriority="high"' in img and 'loading="lazy"' not in img, "logo must stay eager"
        else:
            assert 'loading="lazy"' in img and 'decoding="async"' in img, f"image not lazy: {img[:80]}"
        assert "width=" in img and "height=" in img, f"image missing size: {img[:80]}"
        assert re.search(r'src="[^"]+\.webp"', img), f"image not webp: {img[:80]}"


def check_page_skeleton():
    html = load()
    assert 'id="page-skel"' in html, "page skeleton missing"
    assert html.index("#page-skel{") < html.index('href="styles.css"'), "skeleton CSS must be inline before styles.css"
    assert 'addEventListener("load"' in html and "setTimeout(h," in html, "skeleton needs load hide + timeout"


def check_lazy():
    html = load()
    imgs = re.findall(r"<img[^>]*>", html)
    eager = [i for i in imgs if 'loading="lazy"' not in i]
    assert len(eager) == 1 and "logo.webp" in eager[0], "all images except header logo must be lazy"
    assert "content-visibility: auto" in (ROOT / "src/input.css").read_text(), "below-fold sections must render lazily"


def check_caching():
    ht = (SITE / ".htaccess").read_text()
    assert 'Header set Cache-Control "no-cache"' in ht, "HTML must revalidate"
    assert "immutable" in ht, "versioned CSS/JS must be long-cached"
    wf = (ROOT / ".github/workflows/ci-cd.yml").read_text()
    assert "styles.css?v=" in wf and "main.js?v=" in wf, "deploy must cache-bust CSS/JS"


def check_client_feedback():
    html = load()
    for gone in ("Ter Elbar", "Mohamed Abdallah", "Amr Abd El-Haliem", "Ayman Kamal",
                 "1001664840", "1001664841", "1001664843", "1001664844", "Sole agent", "distributor"):
        assert gone not in html, f"must be removed: {gone}"
    assert "respective owners" in html, "IP/rights notice missing"


def main():
    checks = [f for n, f in sorted(globals().items()) if n.startswith("check_") and callable(f)]
    failed = 0
    for check in checks:
        try:
            check()
            print(f"PASS {check.__name__}")
        except (AssertionError, FileNotFoundError) as e:
            failed += 1
            print(f"FAIL {check.__name__}: {e}")
    print(f"{len(checks) - failed}/{len(checks)} checks passed")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
