#!/usr/bin/env python3
"""
Mirror the tulq.health pages into tulqhealth.com/tribal/.

Why (5 December 2026, Jayson approved the SEO ranking plan): two domains with
almost no links each split every link and mention TULQ earns. tulqhealth.com
is the one domain for search; tulq.health 301s every path to the same page
under /tribal/ (root _redirects). Email addresses at tulq.health are not
affected.

The tribal pages are still written to the repo root by build-pages.py and the
four hand-written root pages, so their content, nav and look stay edited in one
place. This script copies them into care/tribal/ and rewrites:

  1. site-absolute links:      href="/areas/"   -> href="/tribal/areas/"
  2. absolute tulq.health URLs: https://tulq.health/x -> https://tulqhealth.com/tribal/x
  3. the organization and website schema ids to the tulqhealth.com ones, so
     the two sites read as one entity
  4. image refs to the shared /assets/ (care/assets is byte-identical)
  5. /privacy to the tulqhealth.com privacy page (the two were 94% identical)

Run by build-pages.py before stamp-assets.py. Never edit care/tribal/ by hand.
"""

from __future__ import annotations

import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "care" / "tribal"
PREFIX = "/tribal"

# Root pages that are not part of the tribal site.
SKIP = {"privacy.html"}
COPY_FILES = ("styles.css", "pages.css", "rivers.js")

OLD = "https://tulq.health"
NEW = "https://tulqhealth.com"


def tribal_pages() -> list[Path]:
    pages = []
    for p in sorted(ROOT.glob("**/*.html")):
        rel = p.relative_to(ROOT)
        if rel.parts[0] in ("care", "tools", ".git") or rel.name in SKIP and len(rel.parts) == 1:
            continue
        pages.append(p)
    return pages


HREF_ABS = re.compile(r'((?:href|action)=")(/(?!/)[^"]*)(")')
ASSET_REL = re.compile(r'((?:href|src|srcset)="|url\(["\']?)((?:\.\./)*)assets/')


def rewrite(text: str) -> str:
    # Schema entity ids first, so they point at the one organization.
    for frag in ("#organization", "#website"):
        text = text.replace(f"{OLD}/{frag}", f"{NEW}/{frag}")
    text = text.replace(f"{OLD}/assets/", f"{NEW}/assets/")
    text = text.replace(f"{OLD}/privacy", f"{NEW}/privacy")
    # Every other tulq.health URL moves under /tribal/.
    text = re.sub(re.escape(OLD) + r'(?=/|"|<|\s)', NEW + PREFIX, text)

    def abs_link(m: re.Match) -> str:
        pre, path, post = m.groups()
        if path.startswith(("/assets/", PREFIX + "/")) or path == PREFIX:
            return m.group(0)
        if path.split("#")[0].split("?")[0] == "/privacy":
            return m.group(0)
        return f"{pre}{PREFIX}{path}{post}"

    # The organization's sameAs pointed at the other domain; it is now the same site.
    text = re.sub(r'\n\s*"sameAs": \[\s*"https://tulqhealth\.com/"\s*\],', "", text)
    text = HREF_ABS.sub(abs_link, text)
    text = ASSET_REL.sub(r"\1/assets/", text)
    return text


def main() -> int:
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    n = 0
    for page in tribal_pages():
        dest = OUT / page.relative_to(ROOT)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(rewrite(page.read_text(encoding="utf-8")), encoding="utf-8")
        n += 1
    for name in COPY_FILES:
        shutil.copyfile(ROOT / name, OUT / name)
    print(f"  mirrored {n} tulq.health pages into care/tribal/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
