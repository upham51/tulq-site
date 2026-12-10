#!/usr/bin/env python3
"""
Put the Google Analytics 4 tag in the head of every page served on
tulqhealth.com (care/, including the care/tribal mirror).

Property "TULQ (tulqhealth.com)", measurement ID below. Google signals and
ad personalisation are off. The block sits between marker comments, so a
re-run replaces it rather than adding a second copy. build-pages.py runs
this after mirror-tribal.py and before stamp-assets.py; hand-written pages
get it the same way.

    python3 tools/inject-analytics.py           # write
    python3 tools/inject-analytics.py --check   # exit 1 if any page lacks it
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "care"
GA_ID = "G-Y0FFME6KNL"

BLOCK = f"""<!-- ga4:start -->
<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>
<script>
window.dataLayer = window.dataLayer || [];
function gtag(){{dataLayer.push(arguments);}}
gtag('js', new Date());
gtag('config', '{GA_ID}', {{ allow_google_signals: false, allow_ad_personalization_signals: false }});
</script>
<!-- ga4:end -->
"""

EXISTING = re.compile(r"<!-- ga4:start -->.*?<!-- ga4:end -->\n?", re.S)


def pages() -> list[Path]:
    return sorted(p for p in SITE.rglob("*.html"))


def main() -> int:
    check = "--check" in sys.argv
    missing, changed = [], 0
    for p in pages():
        html = p.read_text(encoding="utf-8")
        if "</head>" not in html:
            continue
        new = EXISTING.sub("", html).replace("</head>", BLOCK + "</head>", 1)
        if new != html:
            if check:
                missing.append(str(p.relative_to(ROOT)))
            else:
                p.write_text(new, encoding="utf-8")
                changed += 1
    if check:
        if missing:
            print("analytics tag missing or stale on:\n  " + "\n  ".join(missing))
            return 1
        print("analytics tag present on every page")
        return 0
    print(f"  analytics tag written on {changed} page(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
