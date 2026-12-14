from pathlib import Path
import html, shutil, markdown, yaml
root=Path(__file__).parent
raw=(root/"content/resume.md").read_text(encoding="utf-8")
_, front, body=raw.split("---",2)
d=yaml.safe_load(front)
for k in ("name","email","profile_image","pdf","links"):
    if not d.get(k): raise SystemExit(f"Missing required field: {k}")
e=lambda x:html.escape(str(x),quote=True)
rendered=markdown.markdown(body.strip(),extensions=["extra","toc","sane_lists"],output_format="html5")
social="".join(f'<a href="{e(x["url"])}" target="_blank" rel="noopener noreferrer">{e(x["label"])} ↗</a>' for x in d["links"])
mail=f'<a href="mailto:{e(d["email"])}">{e(d["email"])}</a>'
if d.get("secondary_email"): mail+=f' / <a href="mailto:{e(d["secondary_email"])}">{e(d["secondary_email"])}</a>'
verify=f'<meta name="google-site-verification" content="{e(d["google_site_verification"])}">' if d.get("google_site_verification") else ""
page=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(d["name"])} — Resume</title><meta name="description" content="{e(d.get("description","Professional resume"))}"><meta name="theme-color" content="#f3f1e9"><link rel="canonical" href="https://sadeghimd.ir/"><link rel="icon" href="{e(d["profile_image"])}"><link rel="stylesheet" href="assets/css/site.css">{verify}</head><body><div class="shell"><header class="top"><a class="logo" href="#top">AS<span>.</span></a><nav><a href="#skills-qualifications">Expertise</a><a href="#work-history">Experience</a><a href="#education">Education</a><a href="#publications">Publications</a></nav><a class="contact" href="mailto:{e(d["email"])}">CONTACT ↗</a></header><main id="top"><section class="hero"><div><p class="eyebrow"><i></i>{e(d.get("eyebrow","Professional profile"))}</p><h1>{e(d["name"])}<span>.</span></h1><p class="location">{e(d.get("location",""))}</p><hr><div class="intro"><small>PROFILE / 001</small><div><p>General physician, researcher, computer programmer, and clinical data scientist at Shiraz University of Medical Sciences, Shiraz, Iran.</p><p>{mail}</p></div></div><div class="actions"><a class="button" href="{e(d["pdf"])}" target="_blank">DOWNLOAD CV ↗</a><a class="underlink" href="mailto:{e(d["email"])}">GET IN TOUCH ↗</a></div></div><figure><img src="{e(d["profile_image"])}" alt="Portrait of {e(d["name"])}"><figcaption><span>FIG. 01</span><span>SHIRAZ / IRAN</span></figcaption></figure></section><section class="social"><small>ELSEWHERE</small><div>{social}</div></section><div class="layout"><aside class="index"><small>INDEX</small><a href="#skills-qualifications">01 / Expertise</a><a href="#work-history">02 / Experience</a><a href="#education">03 / Education</a><a href="#peer-reviews">04 / Peer review</a><a href="#passions">05 / Interests</a><a href="#publications">06 / Publications</a><p>LAST UPDATED<br><b>DECEMBER 2026</b></p></aside><article class="resume">{rendered}</article></div></main><footer><span>ALIREZA SADEGHI, MD</span><span>PHYSICIAN · RESEARCHER · BUILT WITH MARKDOWN</span><a href="#top">BACK TO TOP ↑</a></footer></div><script>const hs=document.querySelectorAll('.resume h2[id]'),as=document.querySelectorAll('.index a');if('IntersectionObserver'in window){const ob=new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting)as.forEach(a=>a.classList.toggle('active',a.hash==='#'+x.target.id))}),{rootMargin:'-15% 0px -70% 0px'});hs.forEach(h=>ob.observe(h))}</script></body></html>'''
out=root/"_site";out.mkdir(exist_ok=True);(out/"index.html").write_text(page,encoding="utf-8")
shutil.copytree(root/"assets",out/"assets",dirs_exist_ok=True)
(out/"CNAME").write_text("sadeghimd.ir\n")
(out/"robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://sadeghimd.ir/sitemap.xml\n")
print("Built _site/index.html")
