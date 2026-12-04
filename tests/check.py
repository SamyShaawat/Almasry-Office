"""Static checks for the landing page. Stdlib only. Exit 1 on any failure."""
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
    m = re.search(r'<img[^>]*src="assets/logo\.jpg"[^>]*>', html)
    assert m, "logo img missing"
    for attr in ("alt=", "width=", "height="):
        assert attr in m.group(0), f"logo img missing {attr}"
    assert (SITE / "styles.css").stat().st_size > 1000, "styles.css not built"


TEL = ["+2034293041", "+2034264820", "+2034593385", "+201001201144", "+201001664840",
       "+201001664842", "+201001664841", "+201001664845", "+201001664843", "+201001664844"]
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
    assert 'role="tablist"' in html and html.count('role="tabpanel"') == 3, "need 3 tab panels"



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
