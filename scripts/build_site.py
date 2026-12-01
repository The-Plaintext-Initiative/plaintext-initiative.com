#!/usr/bin/env python3
"""Build the static website from content/ into public/.

  python3 scripts/build_site.py

Pure Python (requirements.txt): this is the build command Cloudflare runs on every push.
"""
import json
import shutil
import sys
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape

sys.path.insert(0, str(Path(__file__).parent))
from content import ROOT, Lexicon  # noqa: E402

OUT = ROOT / "public"
lex = Lexicon(ref_href="/references/#ref-{n}")
meta = lex.meta
if lex.todo:
    print("WARNING: still to be confirmed before publishing:", "; ".join(lex.todo))
if lex.unused_refs:
    print("WARNING: references never cited:", ", ".join(lex.unused_refs))

env = Environment(loader=FileSystemLoader(ROOT / "site" / "templates"),
                  autoescape=select_autoescape(["html"]))
env.globals.update(meta=meta, pdf_url=f"/downloads/{meta['pdf_file']}",
                   repo_url=f"https://github.com/{meta['github_repo']}")


def page(template, path, **ctx):
    """Render a template to public/<path>/index.html (or public/<path> if it ends in .html)."""
    dest = OUT / path if path.endswith(".html") else OUT / path / "index.html"
    dest.parent.mkdir(parents=True, exist_ok=True)
    url = "/" + ("" if path in ("", "index.html") else path.removesuffix("index.html").strip("/") + "/")
    dest.write_text(env.get_template(template).render(canonical=meta["site_url"] + url, path=url, **ctx),
                    encoding="utf-8")


if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir()

# Static files: site assets, downloads, Cloudflare _headers/_redirects
shutil.copytree(ROOT / "site" / "assets", OUT / "assets")
shutil.copytree(ROOT / "static", OUT, dirs_exist_ok=True)

terms = lex.terms
page("index.html", "", about_html=lex.about_html, terms=lex.toc)
page("terms.html", "terms", terms=lex.toc, retire=lex.retire)
for i, t in enumerate(terms):
    prev_t = terms[i - 1] if i > 0 else None
    next_t = terms[i + 1] if i + 1 < len(terms) else None
    page("term.html", f"terms/{t['slug']}", term=t, prev_t=prev_t, next_t=next_t)
page("retire.html", "terms-to-retire", retire=lex.retire, retire_fm=lex.retire_fm)
page("references.html", "references", ref_groups=lex.ref_groups)
page("changelog.html", "changelog", changelog_html=lex.changelog_html)
page("contribute.html", "contribute")
page("guidelines.html", "guidelines", guidelines_html=lex.guidelines_html)
page("feedback.html", "feedback", feedback_html=lex.feedback_html, feedback_fm=lex.feedback_fm)
page("404.html", "404.html")

# Sitemap
urls = ["", "terms/", "terms-to-retire/", "references/", "changelog/", "contribute/", "guidelines/", "feedback/"]
urls += [f"terms/{t['slug']}/" for t in terms]
(OUT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{meta['site_url']}/{u}</loc></url>\n" for u in urls) + "</urlset>\n",
    encoding="utf-8")
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {meta['site_url']}/sitemap.xml\n", encoding="utf-8")

# Machine-readable lexicon for reuse
(OUT / "lexicon.json").write_text(json.dumps({
    "name": "The Plaintext Initiative", "title": meta["title"], "version": meta["version"], "date": meta["date"],
    "authors": meta["authors"],
    "terms": [{"number": t["number"], "title": t["title"], "slug": t["slug"],
               "url": f"{meta['site_url']}/terms/{t['slug']}/", "summary": t["summary"], "markdown": t["markdown"]}
              for t in terms],
    "references": [{k: r[k] for k in ("n", "key", "text", "url", "group")} for g in lex.ref_groups for r in g["items"]],
}, indent=2, ensure_ascii=False), encoding="utf-8")

print(f"built {sum(1 for _ in OUT.rglob('*.html'))} pages into public/")
