# The Plaintext Initiative

**Defining PQC Once and For All.** A peer-reviewed, jurisdiction-neutral lexicon of the post-quantum cryptography terms everyone uses and almost no one defines the same way.

Live at **[plaintext-initiative.com](https://plaintext-initiative.com)** · Current version: **4.0 (December 2026)** · Authors: Samuel Tseitkin (ExeQuantum) and Brad McInnis (cyberzero)

This repository is the single source for both the website and the PDF edition. Edit the Markdown in `content/`, and both are rebuilt from it.

## Layout

```
content/                 the lexicon itself
  meta.yaml              version, authors, peer reviewers, site settings
  about.md               the About section (home page)
  guidelines.md          Contributor Guidelines (/guidelines/)
  feedback.md            feedback archive with editorial responses (/feedback/)
  terms/NN-slug.md       one file per term; the slug is the page URL (/terms/<slug>/)
  retire.md              Appendix: Terms to Retire
  changelog.md           what changed in the current version
  references.yaml        all references, grouped by jurisdiction
site/                    website templates and assets
pdf/template.html        PDF edition template
scripts/build_site.py    builds the website into public/
scripts/build_pdf.py     builds the PDF into static/downloads/
static/                  copied as-is into the site (PDF downloads, Cloudflare _headers and _redirects)
wrangler.jsonc           Cloudflare deployment
```

## Writing conventions

- Each term has front matter (`number`, `title`, `slug`, `v4`) and three labelled parts: `**Common misconceptions:**`, `**What it is:**`, `**Why it matters:**`.
- Cite with `[@key]` or `[@key1; @key2]`, using keys from `references.yaml`. Numbers are assigned at build time, so references can be added anywhere without renumbering by hand. The build fails on an unknown key.
- Mark text that is new in the current version with `{+ ... +}`, or wrap a whole block (such as a table) in `::: new` / `:::`. The markers are invisible on the website and in the public PDF. They are only highlighted in the review edition, which is for co-author review before a release.
- Keep slugs stable once published: people cite these URLs.

## Build locally

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python3 scripts/build_site.py                   # website -> public/
python3 -m http.server -d public 8000           # preview at http://localhost:8000
```

PDF edition (needs WeasyPrint and the TeX Gyre fonts, for example `apt install fonts-texgyre`):

```bash
pip install -r requirements-pdf.txt
python3 scripts/build_pdf.py            # public edition -> static/downloads/
python3 scripts/build_pdf.py --review   # review edition with v4 changes highlighted -> build/
```

## Deploy (Cloudflare)

The site is a static-assets Worker. Cloudflare runs `scripts/build_site.py` (via `build.command` in `wrangler.jsonc`) and serves `public/`.

1. In the Cloudflare dashboard, go to **Workers & Pages → Create → Import a repository** and pick this repository. Leave the build command empty and keep the deploy command as `npx wrangler deploy`.
2. The custom domain `plaintext-initiative.com` is declared in `wrangler.jsonc` and attached on first deploy.
3. Add **Redirect Rules** (Rules → Redirect Rules) to send `www.plaintext-initiative.com` and `plaintext-initiative.org` (and `www.` on it) to `https://plaintext-initiative.com` with the path preserved, status 301.
4. Turn on **Email Routing** for `plaintext-initiative.com` and forward `hello@` to the authors.

Every push to `main` then rebuilds and redeploys the site. Pull requests get preview URLs.

## Releasing a new version

1. Move the current version into `previous_versions` in `content/meta.yaml`, update `version`, `date` and `pdf_file`, rewrite `content/changelog.md`, and add the new feedback and responses to `content/feedback.md`.
2. Build the review PDF and circulate it. Changes to published definitions need the agreement of both authors and at least two peer reviewers (Contributor Guidelines, section 7).
3. Remove the `{+ +}` and `::: new` markers from the previous version's text where they no longer apply.
4. Build the public PDF, commit it to `static/downloads/`, and point `/pdf` and `/latest` at it in `static/_redirects`.

## Contributing

See the [Contributor Guidelines](content/guidelines.md) and [CONTRIBUTING.md](CONTRIBUTING.md), or [plaintext-initiative.com/contribute](https://plaintext-initiative.com/contribute/).

## Licence

Content is licensed under [CC BY 4.0](LICENSE).
