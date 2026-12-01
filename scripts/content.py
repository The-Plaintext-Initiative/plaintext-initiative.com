"""Load and render The Plaintext Initiative content. Shared by build_site.py and build_pdf.py.

Content conventions (content/):
  meta.yaml            version, authors, reviewers, contact, site settings
  about.md             About section
  terms/NN-slug.md     one file per term, YAML front matter (number, title, slug, v4)
  retire.md            Appendix: Terms to Retire (## per term)
  changelog.md         What changed in the current version
  references.yaml      references grouped by jurisdiction; cite with [@key] or [@a; @b]
  {+text+}             inline text new in this version (highlighted only in the PDF review edition)
  ::: new ... :::      block (e.g. a table) new in this version
"""
import re
from pathlib import Path

import markdown
import yaml

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"

MD_EXT = ["tables", "md_in_html", "smarty"]
CITE_RE = re.compile(r"\[(@[^\]]+)\]")
NEW_INLINE = re.compile(r"\{\+(.+?)\+\}", re.S)
NEW_BLOCK = re.compile(r"^::: new[ \t]*\n(.*?)\n:::[ \t]*$", re.S | re.M)


def _front_matter(path):
    text = path.read_text(encoding="utf-8")
    if text.startswith("---"):
        _, fm, body = text.split("---", 2)
        return yaml.safe_load(fm) or {}, body.strip()
    return {}, text.strip()


def plain(md_text):
    """Remove review markers, keeping the text."""
    md_text = NEW_BLOCK.sub(lambda m: f"\n{m.group(1)}\n", md_text)
    return NEW_INLINE.sub(lambda m: m.group(1), md_text)


class Lexicon:
    def __init__(self, ref_href="#ref-{n}", review=False):
        self.ref_href = ref_href
        self.review = review
        self.meta = yaml.safe_load((CONTENT / "meta.yaml").read_text(encoding="utf-8"))
        self._load_refs()
        self.used_keys = set()
        self.about_html = self.render((CONTENT / "about.md").read_text(encoding="utf-8"))
        self._load_terms()
        self._load_retire()
        self.changelog_html = self.render((CONTENT / "changelog.md").read_text(encoding="utf-8"))
        self.guidelines_html = self.render((CONTENT / "guidelines.md").read_text(encoding="utf-8"))
        self.feedback_fm, fb = _front_matter(CONTENT / "feedback.md")
        self.feedback_html = self.render(fb)
        self.todo = [f"{a['name']}: disclosure" for a in self.meta["authors"] if a.get("disclosure", "TBC").startswith("TBC")]
        self.unused_refs = sorted(set(self.ref_num) - self.used_keys)

    # ---------- references ----------
    def _load_refs(self):
        data = yaml.safe_load((CONTENT / "references.yaml").read_text(encoding="utf-8"))
        self.ref_num, self.ref_by_key, self.ref_groups, n = {}, {}, [], 0
        for g in data["groups"]:
            items = []
            for it in g["items"]:
                n += 1
                ref = {**it, "n": n, "group": g["name"]}
                self.ref_num[it["key"]] = n
                self.ref_by_key[it["key"]] = ref
                items.append(ref)
            self.ref_groups.append({"name": g["name"], "items": items})

    def _cite(self, match, collect):
        keys = [k.strip().lstrip("@") for k in match.group(1).split(";")]
        for k in keys:
            if k not in self.ref_num:
                raise SystemExit(f"Unknown reference key: {k}")
            self.used_keys.add(k)
            collect.add(k)
        keys.sort(key=lambda k: self.ref_num[k])
        return ", ".join(
            f'<a class="cite" href="{self.ref_href.format(n=self.ref_num[k])}">[{self.ref_num[k]}]</a>' for k in keys
        )

    # ---------- rendering ----------
    def render(self, md_text, collect=None):
        collect = set() if collect is None else collect
        md_text = CITE_RE.sub(lambda m: self._cite(m, collect), md_text)
        if self.review:
            md_text = NEW_BLOCK.sub(lambda m: f'<div class="v4new" markdown="1">\n\n{m.group(1)}\n\n</div>', md_text)
            md_text = NEW_INLINE.sub(lambda m: f'<span class="v4new">{m.group(1)}</span>', md_text)
        else:
            md_text = plain(md_text)
        html = markdown.markdown(md_text, extensions=MD_EXT)
        # Every editorial opinion carries the same visible marker (Contributor Guidelines, section 4)
        return re.sub(r'<strong>(<span class="v4new">)?Editorial position:', r'<strong class="position">\1Editorial position:', html)

    def _load_terms(self):
        self.terms = []
        for p in sorted((CONTENT / "terms").glob("*.md")):
            fm, body = _front_matter(p)
            cited = set()
            html = self.render(body, cited)
            self.terms.append({
                **fm,
                "html": html,
                "markdown": plain(body),
                "summary": self._summary(plain(body)),
                "refs": sorted((self.ref_by_key[k] for k in cited), key=lambda r: r["n"]),
            })
        self.terms.sort(key=lambda t: t["number"])

    @staticmethod
    def _summary(body):
        """First sentence of the 'What it is' paragraph, without citations or markup."""
        m = re.search(r"\*\*What it is:\*\*\s*(.+)", body)
        text = m.group(1) if m else body
        text = CITE_RE.sub("", text)
        text = re.sub(r"[*_`]", "", text).strip()
        sentence = re.split(r"(?<=[.!?])\s", text, maxsplit=1)[0]
        return sentence.strip()

    def _load_retire(self):
        self.retire_fm, body = _front_matter(CONTENT / "retire.md")
        self.retire = []
        for chunk in re.split(r"^## ", body, flags=re.M)[1:]:
            head, _, rest = chunk.partition("\n")
            title_html = self.render(head.strip()).removeprefix("<p>").removesuffix("</p>")
            html = self.render(rest.strip())
            html = html.replace("<strong>Prefer:</strong>", '<strong class="prefer">Prefer:</strong>')
            slug = re.sub(r"[^a-z0-9]+", "-", plain(head).lower()).strip("-")
            self.retire.append({"title": plain(head.strip()), "title_html": title_html, "html": html, "slug": slug})

    @property
    def toc(self):
        return sorted(self.terms, key=lambda t: t["title"].lower())
