"""Static checks for the landing page. Stdlib only. Exit 1 on any failure."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"


def load(name="index.html"):
    return (SITE / name).read_text(encoding="utf-8")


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
