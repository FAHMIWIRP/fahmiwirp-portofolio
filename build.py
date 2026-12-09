#!/usr/bin/env python3
"""Generator situs statis fahmiwirp.my.id.

Jalankan:  python build.py

Yang dibuat ulang dari projects.json:
  - projects/<slug>/index.html  (halaman detail tiap proyek)
  - 404.html
  - sitemap.xml
  - daftar proyek di index.html (di antara penanda <!--projects:start--> dan <!--projects:end-->)

index.html selebihnya diedit manual.
"""
import json
import os
import re
from html import escape

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = "https://www.fahmiwirp.my.id"
OG_IMAGE = BASE + "/og-image.png"
OG_ALT = "Fahmi, Web & Pawn Developer"

NAV = [
    ("about", "About"),
    ("experience", "Experience"),
    ("guest-teacher", "Guru Tamu"),
    ("skills", "Skills"),
    ("projects", "Projects"),
    ("contact", "Contact"),
]

try:
    from PIL import Image  # opsional: untuk mengisi width/height screenshot
except ImportError:  # pragma: no cover
    Image = None


def icon(name, cls="ic"):
    return f'<svg class="{cls}" aria-hidden="true"><use href="/assets/icons.svg#{name}"></use></svg>'


def head(title, description, path, robots="index, follow", extra=""):
    t, d = escape(title, quote=True), escape(description, quote=True)
    url = BASE + path
    return f"""<!DOCTYPE html><html lang="id"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>{escape(title)}</title>
<meta name="description" content="{d}"><link rel="canonical" href="{url}"><meta name="robots" content="{robots}">
<meta name="theme-color" content="#f3ecdc" media="(prefers-color-scheme: light)"><meta name="theme-color" content="#0d1730" media="(prefers-color-scheme: dark)">
<meta property="og:type" content="website"><meta property="og:site_name" content="Fahmi — Web &amp; Pawn Developer"><meta property="og:locale" content="id_ID"><meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:url" content="{url}"><meta property="og:image" content="{OG_IMAGE}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{OG_ALT}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{t}"><meta name="twitter:description" content="{d}"><meta name="twitter:image" content="{OG_IMAGE}"><meta name="twitter:image:alt" content="{OG_ALT}">
<link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="icon" href="/favicon-32.png" type="image/png" sizes="32x32"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/dm-sans-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="/assets/fonts/space-grotesk-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/style.css">{extra}
<script>try{{var t=localStorage.getItem('theme');if(t==='dark'||(!t&&matchMedia('(prefers-color-scheme: dark)').matches))document.documentElement.classList.add('dark')}}catch(e){{}}document.documentElement.classList.add('js')</script></head>"""


def header():
    links = "".join(f'<a href="/#{k}">{v}</a>' for k, v in NAV)
    return f"""<body><a class="skip" href="#main">Lewati ke konten</a><div id="loader" aria-hidden="true"><div class="lbar"></div></div><header><div class="wrap"><nav aria-label="Navigasi utama"><a class="logo" href="/#hero"><img src="/logo-68.png" alt="" width="34" height="34"> fahmiwirp</a>
<div class="links" id="nav-links">{links}</div>
<div style="display:flex;gap:8px"><button class="btn ib" id="theme" type="button" aria-label="Ganti tema" aria-pressed="false">{icon("contrast")}</button><button class="btn ib" id="menu" type="button" aria-label="Menu" aria-expanded="false" aria-controls="nav-links">{icon("menu")}</button></div></nav></div></header>
"""


FOOTER = """<footer><div class="wrap"><span>Designed and built by fahmiwirp, 2026</span><span>Web Developer &amp; Pawn Game Developer</span></div></footer><div id="toast" role="status" aria-live="polite"></div><script src="/assets/app.js" defer></script></body></html>
"""


def paragraphs(text):
    return "".join(f"<p>{escape(p.strip())}</p>" for p in text.split("\n\n") if p.strip())


def screenshot_html(shots):
    if not shots:
        return ""
    out = []
    for s in shots:
        dims = ""
        path = os.path.join(ROOT, s["src"].lstrip("/"))
        if Image and os.path.exists(path):
            w, h = Image.open(path).size
            dims = f' width="{w}" height="{h}"'
        elif not os.path.exists(path):
            print(f"  ! peringatan: file screenshot tidak ada: {s['src']}")
        cap = f"<figcaption>{escape(s['caption'])}</figcaption>" if s.get("caption") else ""
        out.append(
            f'<figure><img src="{escape(s["src"], quote=True)}" alt="{escape(s["alt"], quote=True)}"{dims} loading="lazy" decoding="async">{cap}</figure>'
        )
    return '<h2>Tampilan</h2><div class="shots">' + "".join(out) + "</div>"


def project_page(p):
    path = f"/projects/{p['slug']}/"
    title = f"{p['title']} — Fahmi"
    robots = "index, follow" if p.get("indexable") else "noindex, follow"
    ld = json.dumps(
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Beranda", "item": BASE + "/"},
                {"@type": "ListItem", "position": 2, "name": p["title"], "item": BASE + path},
            ],
        },
        ensure_ascii=False,
    )
    extra = f'<script type="application/ld+json">{ld}</script>'

    main = [f"<h2>Deskripsi</h2>{paragraphs(p['description'])}"]
    if p.get("role"):
        main.append(f"<h2>Peran</h2>{paragraphs(p['role'])}")
    for key, label in (("challenge", "Tantangan"), ("solution", "Solusi"), ("result", "Hasil")):
        if p.get(key, "").strip():
            main.append(f"<h2>{label}</h2>{paragraphs(p[key])}")

    chips = "".join(f'<span class="chip">{escape(t)}</span>' for t in p["tech"])
    aside = f'<h2 style="margin-top:0">Teknologi</h2><div class="chips">{chips}</div>'
    aside += screenshot_html(p.get("screenshots"))
    if p.get("url"):
        aside += (
            f'<div class="pcta"><a class="btn p" href="{escape(p["url"], quote=True)}" target="_blank" rel="noopener noreferrer">'
            f'{icon("external-link")}Kunjungi<span class="sr"> (buka di tab baru)</span></a></div>'
        )

    body = f"""<main id="main" class="dh"><div class="wrap"><a data-t class="btn" href="/#projects">{icon("arrow-left")}Semua proyek</a><h1 class="ph1">{escape(p['title'])}</h1><p class="lead">{escape(p['subtitle'])}</p>
<div class="dg"><div>{''.join(main)}</div>
<aside>{aside}</aside></div></div></main>"""
    return head(title, p["description"], path, robots, extra) + header() + body + FOOTER


def not_found_page():
    body = f"""<main id="main" class="nf"><div class="wrap"><h1>404</h1><p>Halaman yang kamu cari tidak ada atau sudah dipindahkan.</p><a class="btn p" href="/">{icon("arrow-left")}Kembali ke beranda</a></div></main>"""
    return head("Halaman tidak ditemukan — Fahmi", "Halaman tidak ditemukan.", "/404.html", "noindex, follow") + header() + body + FOOTER


def projects_list(projects):
    items = []
    for i, p in enumerate(projects, 1):
        items.append(
            f'<a class="pr rv" data-t href="/projects/{p["slug"]}/"><span class="n">{i:02d}</span>'
            f'<div><h3>{escape(p["title"])}</h3><p>{escape(p["list_blurb"])}</p></div>{icon("arrow-up-right", "ic ar")}</a>'
        )
    return "".join(items)


def sitemap(data):
    urls = [(BASE + "/", data["site_updated"])]
    urls += [(f"{BASE}/projects/{p['slug']}/", p["updated"]) for p in data["projects"] if p.get("indexable")]
    rows = "".join(f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{d}</lastmod>\n  </url>\n" for u, d in urls)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{rows}</urlset>\n'


def write(rel, text):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("  ✓", rel)


def main():
    with open(os.path.join(ROOT, "projects.json"), encoding="utf-8") as f:
        data = json.load(f)
    projects = data["projects"]
    print("Membangun situs…")
    for p in projects:
        write(f"projects/{p['slug']}/index.html", project_page(p))
    write("404.html", not_found_page())
    write("sitemap.xml", sitemap(data))

    idx_path = os.path.join(ROOT, "index.html")
    with open(idx_path, encoding="utf-8") as f:
        idx = f.read()
    pat = re.compile(r"(<!--projects:start-->).*?(<!--projects:end-->)", re.S)
    if not pat.search(idx):
        raise SystemExit("Penanda <!--projects:start--> / <!--projects:end--> tidak ada di index.html")
    idx = pat.sub(lambda m: m.group(1) + projects_list(projects) + m.group(2), idx)
    with open(idx_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(idx)
    print("  ✓ index.html (daftar proyek)")
    print("Selesai.")


if __name__ == "__main__":
    main()
