#!/usr/bin/env python3
"""Build the resume from content/resume.md into a self-contained static site."""
from pathlib import Path
import html
import shutil
import markdown
import yaml

ROOT = Path(__file__).parent
SOURCE = ROOT / "content" / "resume.md"
OUTPUT = ROOT / "_site"

raw = SOURCE.read_text(encoding="utf-8")
if not raw.startswith("---\n"):
    raise SystemExit("resume.md must start with YAML front matter.")
_, frontmatter, body = raw.split("---", 2)
data = yaml.safe_load(frontmatter)

required = ("name", "email", "profile_image", "pdf", "links")
missing = [key for key in required if not data.get(key)]
if missing:
    raise SystemExit("Missing required resume metadata: " + ", ".join(missing))

body_html = markdown.markdown(
    body.strip(),
    extensions=["extra", "toc", "sane_lists"],
    output_format="html5",
)

def esc(value):
    return html.escape(str(value), quote=True)

links_html = "\n".join(
    f'<a href="{esc(item["url"])}" target="_blank" rel="noopener noreferrer">{esc(item["label"])}</a>'
    for item in data["links"]
)
email_html = (
    f'<a href="mailto:{esc(data["email"])}">{esc(data["email"])}</a>'
    + (f' <span class="separator">/</span> <a href="mailto:{esc(data["secondary_email"])}">{esc(data["secondary_email"])}</a>'
       if data.get("secondary_email") else "")
)
verification = (
    f'<meta name="google-site-verification" content="{esc(data["google_site_verification"])}">'
    if data.get("google_site_verification") else ""
)

page = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(data['name'])} — Resume</title>
  <meta name="description" content="{esc(data.get('description', 'Professional resume'))}">
  <meta name="theme-color" content="#f3f1e9">
  <link rel="canonical" href="https://sadeghimd.ir/">
  <link rel="icon" href="{esc(data['profile_image'])}" type="image/png">
  <link rel="stylesheet" href="assets/css/site.css">
  {verification}
</head>
<body>
  <div class="page-shell">
    <header class="topbar">
      <a class="wordmark" href="#top" aria-label="Back to top">AS<span class="accent">.</span></a>
      <nav aria-label="Main navigation">
        <a href="#skills-qualifications">Expertise</a>
        <a href="#work-history">Experience</a>
        <a href="#education">Education</a>
        <a href="#publications">Publications</a>
      </nav>
      <a class="topbar-contact" href="mailto:{esc(data['email'])}">CONTACT <span aria-hidden="true">↗</span></a>
    </header>

    <main id="top">
      <section class="hero" aria-labelledby="name">
        <div class="hero-copy">
          <p class="eyebrow"><span class="status-dot"></span>{esc(data.get('eyebrow', 'Professional profile'))}</p>
          <h1 id="name">{esc(data['name'])}<span class="accent">.</span></h1>
          <p class="location">{esc(data.get('location', ''))}</p>
          <div class="hero-rule"></div>
          <div class="hero-intro">
            <p class="intro-label">PROFILE / 001</p>
            <div class="intro-content">
              {markdown.markdown(data.get('summary', '')) if data.get('summary') else ''}
              <p>{email_html}</p>
            </div>
          </div>
          <div class="hero-actions">
            <a class="button button-dark" href="{esc(data['pdf'])}" target="_blank" rel="noopener">DOWNLOAD CV <span>↗</span></a>
            <a class="text-link" href="mailto:{esc(data['email'])}">GET IN TOUCH <span>↗</span></a>
          </div>
        </div>
        <figure class="portrait">
          <img src="{esc(data['profile_image'])}" alt="Portrait of {esc(data['name'])}">
          <figcaption><span>FIG. 01</span><span>SHIRAZ / IRAN</span></figcaption>
        </figure>
      </section>

      <section class="link-strip" aria-label="Professional profiles">
        <span class="strip-label">ELSEWHERE</span>
        <div>{links_html}</div>
      </section>

      <div class="content-layout">
        <aside class="section-index" aria-label="Page index">
          <span class="strip-label">INDEX</span>
          <a href="#skills-qualifications">01 / Expertise</a>
          <a href="#work-history">02 / Experience</a>
          <a href="#education">03 / Education</a>
          <a href="#peer-reviews">04 / Peer review</a>
          <a href="#passions">05 / Interests</a>
          <a href="#publications">06 / Publications</a>
          <div class="index-note">LAST UPDATED<br><strong>DECEMBER 2026</strong></div>
        </aside>
        <article class="resume-content">
          {body_html}
        </article>
      </div>
    </main>

    <footer>
      <span>ALIREZA SADEGHI, MD</span>
      <span>PHYSICIAN · RESEARCHER · BUILT WITH MARKDOWN</span>
      <a href="#top">BACK TO TOP ↑</a>
    </footer>
  </div>
  <script>
    // Keep external links safe and make the page's section index reflect the current section.
    const sections = document.querySelectorAll('.resume-content h2[id]');
    const indexLinks = document.querySelectorAll('.section-index a');
    if ('IntersectionObserver' in window) {{
      const observer = new IntersectionObserver(entries => {{
        entries.forEach(entry => {{
          if (entry.isIntersecting) {{
            indexLinks.forEach(link => link.classList.toggle('is-current', link.hash === '#' + entry.target.id));
          }}
        }});
      }}, {{ rootMargin: '-15% 0px -70% 0px' }});
      sections.forEach(section => observer.observe(section));
    }}
  </script>
</body>
</html>
"""

OUTPUT.mkdir(exist_ok=True)
(OUTPUT / "index.html").write_text(page, encoding="utf-8")
shutil.copytree(ROOT / "assets", OUTPUT / "assets", dirs_exist_ok=True)
(OUTPUT / "CNAME").write_text("sadeghimd.ir\n", encoding="utf-8")
(OUTPUT / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://sadeghimd.ir/sitemap.xml\n", encoding="utf-8")
print(f"Built {OUTPUT / 'index.html'}")
