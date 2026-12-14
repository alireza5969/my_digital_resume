# Alireza Sadeghi — digital resume

Edit **content/resume.md** to update the resume. YAML front matter contains contact details, portrait/PDF paths, SEO metadata, and external profile links; everything after the closing `---` is Markdown. No HTML editing is needed for routine updates.

## Local preview

Requires Python 3.10+.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python build.py
python -m http.server 8000 --directory _site
```

Open http://localhost:8000.

## Deployment — Cloudflare Pages

The repository is connected to Cloudflare Pages (the existing `my-digital-resume` project), so keep that deployment path rather than switching the domain to GitHub Pages.

In **Cloudflare Dashboard → Workers & Pages → my-digital-resume → Settings → Builds & deployments**, set:

- **Build command:** `python -m pip install -r requirements.txt && python build.py`
- **Build output directory:** `_site`
- **Production branch:** `main`

The GitHub Actions workflow validates the build on pushes and pull requests and stores the generated `_site/` as an artifact; Cloudflare Pages handles actual publishing from the production branch. Keep the existing custom domain and DNS configuration unchanged.

## Files

- `content/resume.md` — source-of-truth content
- `build.py` — static-site build script
- `assets/css/site.css` — responsive styling
- `assets/` — existing portrait and downloadable PDF
- `.github/workflows/deploy.yml` — build validation

Generated `_site/` is a build artifact and should not be committed.
