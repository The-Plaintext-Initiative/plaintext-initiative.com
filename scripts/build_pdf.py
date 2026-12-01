#!/usr/bin/env python3
"""Build the branded PDF edition from content/.

  python3 scripts/build_pdf.py            # public edition -> static/downloads/<pdf_file>
  python3 scripts/build_pdf.py --review   # review edition with new text highlighted -> build/

Needs requirements-pdf.txt (WeasyPrint) and the TeX Gyre Heros / TeX Gyre Cursor fonts
(Debian/Ubuntu: apt install fonts-texgyre). Not run by the Cloudflare build: commit the
public PDF to static/downloads/ when a version is released.
"""
import sys
from pathlib import Path

from jinja2 import Environment, FileSystemLoader

sys.path.insert(0, str(Path(__file__).parent))
from content import ROOT, Lexicon  # noqa: E402

review = "--review" in sys.argv
lex = Lexicon(ref_href="#ref-{n}", review=review)
if lex.todo:
    print("WARNING: still to be confirmed before publishing:", "; ".join(lex.todo))
if lex.unused_refs:
    print("WARNING: references never cited:", ", ".join(lex.unused_refs))

toc = [{"title": t["title"], "anchor": f"term-{t['slug']}"} for t in lex.toc]
toc += [{"title": "Appendix: Terms to Retire", "anchor": "retire"},
        {"title": f"What Changed in Version {lex.meta['version']}", "anchor": "changes"},
        {"title": "References", "anchor": "references"}]

env = Environment(loader=FileSystemLoader(ROOT / "pdf"), autoescape=False)
html = env.get_template("template.html").render(
    meta=lex.meta, about_html=lex.about_html, terms=lex.terms, retire=lex.retire, retire_fm=lex.retire_fm,
    changelog_html=lex.changelog_html, ref_groups=lex.ref_groups, toc=toc, review=review,
)

from weasyprint import HTML  # noqa: E402

if review:
    out = ROOT / "build" / lex.meta["pdf_file"].replace(".pdf", "-review.pdf")
else:
    out = ROOT / "static" / "downloads" / lex.meta["pdf_file"]
out.parent.mkdir(parents=True, exist_ok=True)
HTML(string=html, base_url=str(ROOT)).write_pdf(out)
print("wrote", out.relative_to(ROOT))
