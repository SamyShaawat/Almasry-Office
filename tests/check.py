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
