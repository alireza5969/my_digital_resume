# Alireza Sadeghi — digital resume

Edit **content/resume.md** to update the resume. YAML front matter contains contact details, portrait/PDF paths, SEO metadata, and external profile links; everything after the closing --- is Markdown. No HTML editing is needed for routine updates.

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

## Deployment

The workflow in .github/workflows/deploy.yml builds _site/ and deploys it to GitHub Pages on pushes to main; it also runs on redesign/** branches for testing.

For the first deployment, set Settings → Pages → Build and deployment → Source to GitHub Actions. Confirm the custom domain is sadeghimd.ir. The build emits a CNAME file.

The repository metadata currently identifies the GitHub Pages homepage as alireza5969.github.io/my_digital_resume/. If sadeghimd.ir currently routes through Cloudflare Pages, verify the existing DNS and hosting arrangement before switching production DNS or removing the Cloudflare project.

## Files
- content/resume.md — source-of-truth content
- build.py — static-site build script
- assets/css/site.css — responsive styling
- assets/ — existing portrait and downloadable PDF
- .github/workflows/deploy.yml — automation

Generated _site/ is a build artifact and should not be committed.
