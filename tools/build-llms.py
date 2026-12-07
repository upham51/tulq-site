#!/usr/bin/env python3
"""Write care/llms.txt (served at tulqhealth.com/llms.txt) from care/sitemap.xml.

Added 7 December 2026 for answer engine optimization: assistants that read
llms.txt get one plain index of the site, built only from pages that are in
the sitemap, each line the page's own title and meta description. Run by
build-pages.py after the tribal mirror, so /tribal/ pages are on disk.
Edit INTRO here, never care/llms.txt by hand.
"""
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CARE = ROOT / "care"
BASE = "https://tulqhealth.com"

INTRO = """# TULQ

> TULQ is a nurse-led clinical services company. Licensed registered nurses run after-hours telephone triage, Medicare care management and annual wellness visits for rural health clinics, community health centers, critical access hospitals, hospices, home health agencies, physician practices, and tribal and urban Indian health programs. The registered nurse owns every disposition; software only handles intake.

Nurses work Schmitt-Thompson telephone triage protocols. Clinical content is reviewed by Jayson Forrest Minagawa, RN, BSN, Clinical Director. TULQ is pre-launch: no page claims call volumes, uptime or client references. Factual claims cite public sources (CMS, IHS, HRSA, KFF, statute and the CFR). Contact: https://tulqhealth.com/contact
"""

SECTIONS = [
    ("Services", lambda p: p == "/" or p.startswith("/services") or p in ("/awv",)),
    ("By practice type", lambda p: p.startswith("/for/") or p.startswith("/nurse-triage-for")),
    ("Free tools", lambda p: p.startswith("/tools/")),
    ("Comparisons", lambda p: p.startswith("/compare")),
    ("Resources", lambda p: p.startswith("/resources")),
    ("Tribal and Indian health programs", lambda p: p.startswith("/tribal")),
    ("Company", lambda p: True),
]


def file_for(path: str):
    rel = path.strip("/")
    for cand in ((rel + "/index.html") if rel else "index.html", rel + ".html", rel):
        f = CARE / cand
        if f.is_file():
            return f
    return None


def meta(f: Path):
    s = f.read_text(encoding="utf-8", errors="replace")[:40000]
    t = re.search(r"<title>(.*?)</title>", s, re.S)
    d = re.search(r'<meta name="description" content="([^"]*)"', s)
    clean = lambda x: html.unescape(re.sub(r"\s+", " ", x)).strip()
    return (clean(t.group(1)) if t else "", clean(d.group(1)) if d else "")


def build() -> str:
    urls = re.findall(r"<loc>([^<]+)</loc>", (CARE / "sitemap.xml").read_text(encoding="utf-8"))
    groups = {name: [] for name, _ in SECTIONS}
    for u in urls:
        p = u.replace(BASE, "") or "/"
        f = file_for(p)
        if not f:
            continue
        title, desc = meta(f)
        if not title:
            continue
        for name, test in SECTIONS:
            if test(p):
                groups[name].append(f"- [{title}]({u})" + (f": {desc}" if desc else ""))
                break
    out = [INTRO.rstrip("\n"), ""]
    for name, _ in SECTIONS:
        if groups[name]:
            out += [f"## {name}", ""] + groups[name] + [""]
    return "\n".join(out).rstrip("\n") + "\n"


def main() -> int:
    text = build()
    (CARE / "llms.txt").write_text(text, encoding="utf-8")
    print(f"  care/llms.txt ({sum(1 for l in text.splitlines() if l.startswith('- ['))} pages)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
