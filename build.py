from pathlib import Path
from string import Template
import html
import shutil

import markdown
import yaml


ROOT = Path(__file__).parent
SOURCE = ROOT / "content" / "resume.md"
OUTPUT = ROOT / "_site"


def escape(value):
    return html.escape(str(value), quote=True)


def main():
    raw = SOURCE.read_text(encoding="utf-8")
    try:
        _, front_matter, body = raw.split("---", 2)
    except ValueError as exc:
        raise SystemExit(
            "resume.md must start with YAML front matter delimited by ---"
        ) from exc

    data = yaml.safe_load(front_matter) or {}
    for key in ("name", "email", "profile_image", "pdf", "links"):
        if not data.get(key):
            raise SystemExit(f"Missing required field in resume.md: {key}")

    rendered = markdown.markdown(
        body.strip(),
        extensions=["extra", "toc", "sane_lists"],
        output_format="html5",
    )

    social_links = "".join(
        f'<a href="{escape(item["url"])}" target="_blank" rel="noopener noreferrer">'
        f"{escape(item['label'])} ↗</a>"
        for item in data["links"]
    )

    contact = f'<a href="mailto:{escape(data["email"])}">{escape(data["email"])}</a>'
    if data.get("secondary_email"):
        secondary = escape(data["secondary_email"])
        contact += f' / <a href="mailto:{secondary}">{secondary}</a>'

    verification_meta = ""
    if data.get("google_site_verification"):
        verification_meta = (
            '<meta name="google-site-verification" '
            f'content="{escape(data["google_site_verification"])}">'
        )

    # Keep substitutions separate from the HTML template. This avoids nested
    # quote parsing in a giant f-string and is compatible across Python versions.
    template = Template("""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>$name — Resume</title>
<meta name="description" content="$description">
<meta name="theme-color" content="#050505">
<link rel="canonical" href="https://sadeghimd.ir/">
<link rel="icon" href="$profile_image">
<link rel="stylesheet" href="assets/css/site.css">
$verification_meta
</head>
<body>
<div class="shell">
<header class="top">
<a class="logo" href="#top">AS<span>.</span></a>
<nav>
<a href="#skills-qualifications">Expertise</a>
<a href="#work-history">Experience</a>
<a href="#education">Education</a>
<a href="#publications">Publications</a>
</nav>
<a class="contact" href="mailto:$email">CONTACT ↗</a>
</header>
<main id="top">
<section class="hero">
<div>
<p class="eyebrow"><i></i>$eyebrow</p>
<h1>$name<span>.</span></h1>
<p class="location">$location</p>
<hr>
<div class="intro">
<small>PROFILE / 001</small>
<div>
<p>General physician, researcher, computer programmer, and clinical data scientist at Shiraz University of Medical Sciences, Shiraz, Iran.</p>
<p>$contact</p>
</div>
</div>
<div class="actions">
<a class="button" href="$pdf" target="_blank">DOWNLOAD CV ↗</a>
<a class="underlink" href="mailto:$email">GET IN TOUCH ↗</a>
</div>
</div>
<div class="portrait-reveal">
<details>
<summary>IF YOU’RE CURIOUS ENOUGH ABOUT ME, MAYBE YOU’D LIKE TO SEE WHAT I LOOK LIKE <span>↴</span></summary>
<figure>
<img src="$profile_image" alt="Portrait of $name">
<figcaption><span>FIG. 01</span><span>SHIRAZ / IRAN</span></figcaption>
</figure>
</details>
</div>
</section>
<section class="social">
<small>ELSEWHERE</small>
<div>$social_links</div>
</section>
<div class="layout">
<aside class="index">
<small>INDEX</small>
<a href="#skills-qualifications">01 / Expertise</a>
<a href="#work-history">02 / Experience</a>
<a href="#education">03 / Education</a>
<a href="#peer-reviews">04 / Peer review</a>
<a href="#passions">05 / Interests</a>
<a href="#publications">06 / Publications</a>
<p>LAST UPDATED<br><b>DECEMBER 2026</b></p>
</aside>
<article class="resume">$resume_body</article>
</div>
</main>
<footer>
<span>ALIREZA SADEGHI, MD</span>
<span>PHYSICIAN · RESEARCHER · CLINICAL DATA SCIENTIST</span>
<a href="#top">BACK TO TOP ↑</a>
</footer>
</div>
<script>
const headings = document.querySelectorAll('.resume h2[id]');
const links = document.querySelectorAll('.index a');
if ('IntersectionObserver' in window) {
  const observer = new IntersectionObserver(entries => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        links.forEach(link => link.classList.toggle('active', link.hash === '#' + entry.target.id));
      }
    });
  }, { rootMargin: '-15% 0px -70% 0px' });
  headings.forEach(heading => observer.observe(heading));
}
</script>
</body>
</html>
""")

    page = template.substitute(
        name=escape(data["name"]),
        description=escape(data.get("description", "Professional resume")),
        profile_image=escape(data["profile_image"]),
        verification_meta=verification_meta,
        email=escape(data["email"]),
        eyebrow=escape(data.get("eyebrow", "Professional profile")),
        location=escape(data.get("location", "")),
        contact=contact,
        pdf=escape(data["pdf"]),
        social_links=social_links,
        resume_body=rendered,
    )

    OUTPUT.mkdir(exist_ok=True)
    (OUTPUT / "index.html").write_text(page, encoding="utf-8")
    shutil.copytree(ROOT / "assets", OUTPUT / "assets", dirs_exist_ok=True)
    (OUTPUT / "CNAME").write_text("sadeghimd.ir\n", encoding="utf-8")
    (OUTPUT / "robots.txt").write_text(
        "User-agent: *\nAllow: /\nSitemap: https://sadeghimd.ir/sitemap.xml\n",
        encoding="utf-8",
    )
    print(f"Built {OUTPUT / 'index.html'}")


if __name__ == "__main__":
    main()
