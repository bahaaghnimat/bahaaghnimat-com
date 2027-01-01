#!/usr/bin/env python3
"""Static generator for bahaaghnimat.com  ->  run: python3 build.py
Outputs plain HTML files (no runtime dependencies). URLs mirror the old Google Sites structure:
  /  /math291  /math291/midterm-subject  /math291/final-subject  /math291/review  /math291/test-bank  /math291/maple-commands  /omega  /blog
Edit the CONFIG block below, then re-run.
"""
import glob, json, os, html, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from tools import m291_render as m291

SITE = "https://bahaaghnimat.com"
OMEGA = "https://omegaedu.tech/"
LASTMOD = "2027-01-01"

# ------------------------------------------------------------------ CONFIG
SOCIALS = {  # leave '' to hide a button until you have the URL
    "GitHub": "https://github.com/bahaaghnimat",
    "LinkedIn": "",
    "Instagram": "",
    "Facebook": "",
}
EMAIL = ""  # e.g. "you@example.com" -> shows a "Say hello" email link
CERTS = [  # add more certificates here. image: put the file in assets/certs/ and set "img"
    {"title": "Discrete Mathematics", "issuer": "Udemy", "instructor": "Miran Fattah",
     "date": "July 7, 2025", "hours": "19 total hours", "img": ""},
]
TESTIMONIALS = []  # add {"quote": "...", "ar": "...", "name": "...", "role": "..."} when ready
GA_ID = ""  # e.g. "G-XXXXXXXXXX"
GSC_VERIFICATION = ""  # Google Search Console verification meta content
# seminar / event photos: just drop images into assets/events/ (jpg, png, webp) and re-run build.py

ICON = {
 "GitHub": "M12 .5a11.5 11.5 0 0 0-3.64 22.41c.58.1.79-.25.79-.56v-2c-3.2.7-3.88-1.37-3.88-1.37-.52-1.33-1.28-1.69-1.28-1.69-1.05-.71.08-.7.08-.7 1.16.08 1.77 1.19 1.77 1.19 1.03 1.77 2.7 1.26 3.36.96.1-.75.4-1.26.73-1.55-2.55-.29-5.24-1.28-5.24-5.69 0-1.26.45-2.28 1.19-3.09-.12-.29-.52-1.46.11-3.05 0 0 .97-.31 3.17 1.18a11 10 0 0 1 5.77 0c2.2-1.49 3.17-1.18 3.17-1.18.63 1.59.23 2.76.11 3.05.74.81 1.19 1.83 1.19 3.09 0 4.42-2.69 5.39-5.25 5.68.41.36.78 1.06.78 2.14v3.17c0 .31.21.67.8.56A11.5 11.5 0 0 0 12 .5z",
 "LinkedIn": "M20.45 20.45h-3.56v-5.57c0-1.33-.03-3.04-1.85-3.04-1.86 0-2.14 1.45-2.14 2.94v5.67H9.35V9h3.41v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28zM5.34 7.43a2.06 2.06 0 1 1 0-4.12 2.06 2.06 0 0 1 0 4.12zM7.12 20.45H3.56V9h3.56v11.45z",
 "Instagram": "M7 2h10a5 5 0 0 1 5 5v10a5 5 0 0 1-5 5H7a5 5 0 0 1-5-5V7a5 5 0 0 1 5-5zm0 2a3 3 0 0 0-3 3v10a3 3 0 0 0 3 3h10a3 3 0 0 0 3-3V7a3 3 0 0 0-3-3H7zm5 3.5a4.5 4.5 0 1 1 0 9 4.5 4.5 0 0 1 0-9zm0 2a2.5 2.5 0 1 0 0 5 2.5 2.5 0 0 0 0-5zm5.25-3.25a1.05 1.05 0 1 1 0 2.1 1.05 1.05 0 0 1 0-2.1z",
 "Facebook": "M22 12a10 10 0 1 0-11.56 9.88v-6.99H7.9V12h2.54V9.8c0-2.5 1.49-3.89 3.78-3.89 1.09 0 2.24.2 2.24.2v2.46h-1.26c-1.25 0-1.63.77-1.63 1.56V12h2.78l-.44 2.89h-2.34v6.99A10 10 0 0 0 22 12z",
}
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 17 17 7M8 7h9v9"/></svg>'
THEME_ICO = ('<svg class="ic-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/></svg>'
             '<svg class="ic-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>')
SFX_ICO = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M11 5 6 9H2v6h4l5 4V5z"/><path class="sfx-w" d="M15.5 8.5a5 5 0 0 1 0 7M18.5 5.5a9 9 0 0 1 0 13"/></svg>'

LABS = [
 ("1", "Maple foundations & plotting", "Golden syntax rules, evalf & Digits, subs, diff, collect, 2-D plot(), polarplot() & display()."),
 ("2", "Limits, algebra & complex numbers", "Two-sided & one-sided limit(), factor/simplify, fsolve(), piecewise() & complex arithmetic via evalc()."),
 ("3", "Taylor series, integrals & Riemann sums", "taylor(), expand(), convert(polynom), definite/indefinite int/Int, leftsum/rightsum & completesquare."),
 ("4", "Implicit differentiation, loops & arrays", "implicitdiff(), u-substitution changevar(), for/while loops, if conditions, array(), nops/op & primes."),
]

LOGO = json.load(open(os.path.join(ROOT, "tools/logo_paths.json")))

def word_svg():
    reg = "".join(f'<path class="lp" d="{d}"/>' for d in LOGO["word"]["reg"])
    ita = "".join(f'<path class="lp" d="{d}"/>' for d in LOGO["word"]["ital"])
    return ('<svg class="lg-word" viewBox="-4 6 678 118" role="img" aria-label="Bahaa Ghnimat">'
            f'<g class="g-reg">{reg}</g><g class="g-it">{ita}</g><path class="lg-line" d="M0 118H670"/></svg>')

def mark_svg():
    reg = "".join(f'<path d="{d}"/>' for d in LOGO["mono"]["reg"])
    ita = "".join(f'<path d="{d}"/>' for d in LOGO["mono"]["ital"])
    return f'<svg class="lg-mark" viewBox="-4 14 134 120" aria-hidden="true"><g class="m-reg">{reg}</g><g class="m-it">{ita}</g></svg>'

NAV = [("Home", "/", "home"),
       ("Math291", "/math291", "math291"),
       ("Omega", "/omega", "omega"),
       ("CV", "/cv", "cv"),
       ("Blog", "/blog", "blog")]
AR_NAV = [("الرئيسية", "/ar", "home"),
          ("Math 291", "/ar/math291", "math291"),
          ("Omega", "/ar/omega", "omega"),
          ("السيرة الذاتية", "/ar/cv", "cv"),
          ("المدونة", "/ar/blog", "blog")]
MATH_SUB = [("Midterm subject", "/math291/midterm-subject"),
            ("Final subject", "/math291/final-subject"),
            ("Review", "/math291/review"),
            ("Test bank", "/math291/test-bank"),
            ("Maple commands", "/math291/maple-commands")]
AR_MATH_SUB = [("مادة الميد", "/ar/math291/midterm-subject"),
               ("مادة الفاينال", "/ar/math291/final-subject"),
               ("المراجعة والمكتبة", "/ar/math291/review"),
               ("بنك الأسئلة", "/ar/math291/test-bank"),
               ("باحث الأوامر", "/ar/math291/maple-commands")]

# ------------------------------------------------------------------ helpers
def esc(s): return html.escape(s, quote=True)

def socials_html():
    out = []
    for name, url in SOCIALS.items():
        if url:
            out.append('<a class="soc" href="%s" target="_blank" rel="noopener me" aria-label="%s"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="%s"/></svg></a>' % (esc(url), name, ICON[name]))
    if EMAIL:
        out.append('<a class="soc" href="mailto:%s" aria-label="Email"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="5" width="18" height="14" rx="3"/><path d="m4 7 8 6 8-6"/></svg></a>' % esc(EMAIL))
    return "".join(out)

def testimonials_html(lang="en"):
    if not TESTIMONIALS:
        return ""
    ar = lang == "ar"
    ey = "06b — آراء وتوصيات" if ar else "06b — Endorsements"
    title = "كلمات من <em>الطلبة والزملاء</em>" if ar else "Voices from <em>campus</em>"
    cards = []
    for t in TESTIMONIALS:
        q = t.get("ar" if ar else "quote") or t.get("quote", "")
        cards.append(f'<article class="tcard-q card rv"><blockquote>“{esc(q)}”</blockquote><cite><b>{esc(t.get("name",""))}</b>{esc(t.get("role",""))}</cite></article>')
    return f'<section id="testimonials"><div class="wrap"><div class="eyebrow rv">{ey}</div><h2 class="title st">{title}</h2><div class="testim-grid">{"".join(cards)}</div></div></section>'

def person_ld():
    same = [u for u in SOCIALS.values() if u] + [OMEGA]
    return {
        "@type": "Person", "@id": SITE + "/#person", "name": "Bahaa Ghnimat",
        "alternateName": ["Bahaa Ghneimat", "بهاء غنيمات"],
        "url": SITE + "/", "image": SITE + "/assets/bahaa-cutout.png",
        "jobTitle": "Peer Instructor of Mathematical Software & Founder of Omega",
        "description": "Peer instructor of Math 291 (Maple & Mathematica) at Yarmouk University and founder of the Omega learning platform.",
        "affiliation": {"@type": "CollegeOrUniversity", "name": "Yarmouk University"},
        "knowsAbout": ["Maple", "Mathematica", "Python", "Computational mathematics", "Discrete mathematics", "Mathematics education"],
        "sameAs": same,
        "worksFor": {"@type": "EducationalOrganization", "name": "Omega", "url": OMEGA},
    }

def paired_paths(path):
    if path == "/ar":
        return "/", "/ar"
    if path.startswith("/ar/"):
        return path[3:], path
    return path, ("/ar" if path == "/" else "/ar" + path)

def head(title, desc, path, crumbs=None, extra_ld=None, noindex=False, lang="en", alt_path=None, og_img="/og-cover.jpg"):
    url = SITE + (path if path != "/" else "/")
    en_p, ar_p = paired_paths(path)
    if alt_path:
        if lang == "ar": en_p = alt_path
        else: ar_p = alt_path
    graph = [person_ld(), {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Bahaa Ghnimat", "publisher": {"@id": SITE + "/#person"}}]
    graph.append({"@type": "WebPage", "@id": url + "#page", "url": url, "name": title, "description": desc, "inLanguage": lang, "isPartOf": {"@id": SITE + "/#website"}, "about": {"@id": SITE + "/#person"}})
    if crumbs:
        base_n = "الرئيسية" if lang == "ar" else "Home"
        base_u = "/ar" if lang == "ar" else "/"
        all_c = [(base_n, base_u)] + crumbs if crumbs[0][1] != base_u else crumbs
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(all_c)]})
    if extra_ld: graph += extra_ld
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    gsc = f'<meta name="google-site-verification" content="{esc(GSC_VERIFICATION)}">\n' if GSC_VERIFICATION else ""
    ga = (f'<script async src="https://www.googletagmanager.com/gtag/js?id={esc(GA_ID)}"></script>'
          f'<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag("js",new Date());gtag("config","{esc(GA_ID)}");</script>\n') if GA_ID else ""
    hreflangs = "" if noindex else f'''<link rel="alternate" hreflang="en" href="{SITE}{en_p}">
<link rel="alternate" hreflang="ar" href="{SITE}{ar_p}">
<link rel="alternate" hreflang="x-default" href="{SITE}{en_p}">\n'''
    ar_pre = '''<link rel="preload" href="/assets/fonts/f_01_amiri.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/f_20_ibmplexsansarabic.woff2" as="font" type="font/woff2" crossorigin>\n''' if lang == "ar" else ""
    og_full = og_img if og_img.startswith("http") else SITE + og_img
    return f'''<!doctype html>
<html lang="{lang}" dir="{'rtl' if lang == 'ar' else 'ltr'}" class="nojs">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="author" content="Bahaa Ghnimat">
{gsc}<meta name="theme-color" content="#06080c">
<meta name="robots" content="{'noindex' if noindex else 'index,follow,max-image-preview:large'}">
<link rel="canonical" href="{url}">
{hreflangs}<meta property="og:type" content="website">
<meta property="og:locale" content="{'ar_JO' if lang == 'ar' else 'en_US'}">
<meta property="og:site_name" content="Bahaa Ghnimat">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og_full}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{og_full}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="manifest" href="/site.webmanifest">
<link rel="preload" href="/assets/fonts/f_40_instrumentserif.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/f_13_geist.woff2" as="font" type="font/woff2" crossorigin>
{ar_pre}<link rel="stylesheet" href="/assets/fonts.css?v=10">
<link rel="stylesheet" href="/assets/style.css?v=10">
<script type="application/ld+json">{ld}</script>
{ga}<script>(function(){{var h=document.documentElement;h.classList.remove('nojs');try{{if(localStorage.getItem('theme')==='light'){{h.dataset.theme='light';var m=document.querySelector('meta[name="theme-color"]');if(m)m.content='#f6f2ea'}}if(sessionStorage.getItem('seen'))h.classList.add('seen');if(sessionStorage.getItem('tr'))h.classList.add('tr-in','seen')}}catch(e){{}}}})()</script>
</head>
'''

def header(active, lang="en", alt_href="/ar"):
    ar = lang == "ar"
    nav_list = AR_NAV if ar else NAV
    sub_list = AR_MATH_SUB if ar else MATH_SUB
    items = []
    for label, href, key in nav_list:
        cls = "l act" if key == active else "l"
        if key == "math291":
            sub = "".join(f'<a href="{h}">{n}</a>' for n, h in sub_list)
            items.append(f'<li><a class="{cls}" href="{href}" data-scramble>{label}</a><div class="sub">{sub}</div></li>')
        else:
            items.append(f'<li><a class="{cls}" href="{href}" data-scramble>{label}</a></li>')
    drawer = []
    i = 0
    for label, href, key in nav_list:
        drawer.append(f'<a style="--i:{i}" href="{href}">{label}</a>'); i += 1
        if key == "math291":
            for n, h in sub_list:
                drawer.append(f'<a class="s" style="--i:{i}" href="{h}">{n}</a>'); i += 1
    home_u = "/ar" if ar else "/"
    cta_lbl = "افتح Omega" if ar else "Visit Omega"
    lang_lbl = "EN" if ar else "عربي"
    lang_sh = "English" if ar else "العربية"
    lang_tag = "en" if ar else "ar"
    tag_l = "المعرض الشخصي" if ar else "Portfolio"
    return f'''<body class="loading">
<div id="progress"></div>
<div id="loader" aria-hidden="true"><div class="panel top"></div><div class="panel bot"></div>
<div class="glow"></div>
<div class="tag"><span>{tag_l}</span><span>MMXXVII</span></div>
<div class="lock">{word_svg()}<div class="dom" data-t="bahaaghnimat.com"></div></div>
<div class="pct"><span>0</span>%</div><div class="bar"><i></i></div></div>
<div id="shutter" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><div class="sh"></div></div>
<script>try{{var l=sessionStorage.getItem('trl');if(l&&document.documentElement.classList.contains('tr-in')){{document.querySelector('#shutter .sh').innerHTML=l;sessionStorage.removeItem('trl')}}}}catch(e){{}}</script>
<div class="cur"></div><div class="cur-dot"></div>
<header class="nav"><div class="wrap in">
<a class="logo" href="{home_u}" aria-label="Bahaa Ghnimat — home">{mark_svg()}<span class="lt"><span class="nm"><i>Bahaa</i> <em>Ghnimat</em></span><small>bahaaghnimat.com</small></span></a>
<ul class="menu">{"".join(items)}</ul>
<div class="nav-act">
  <a class="lang-pill" href="{alt_href}" hreflang="{lang_tag}" data-label="{lang_sh}">{lang_lbl}</a>
  <button class="ico-btn" id="themeBtn" data-theme-toggle type="button" aria-label="Switch color theme" title="Switch light / dark mode">{THEME_ICO}</button>
  <button class="ico-btn sfx-btn" data-sound-toggle type="button" aria-label="Toggle subtle sound effects" title="Sound effects (off by default)">{SFX_ICO}</button>
  <a class="btn gold cta" href="{OMEGA}" target="_blank" rel="noopener">{cta_lbl} {ARROW}</a>
</div>
<button class="burger" aria-label="Menu" aria-expanded="false"><i></i><i></i></button>
</div></header>
<nav class="drawer" aria-label="Mobile">{"".join(drawer)}<div style="display:flex;gap:10px;align-items:center;margin-top:20px"><a class="lang-pill" href="{alt_href}" hreflang="{lang_tag}" data-label="{lang_sh}">{lang_sh}</a><button class="ico-btn" data-theme-toggle type="button" aria-label="Switch color theme">{THEME_ICO}</button><button class="ico-btn sfx-btn" data-sound-toggle type="button" aria-label="Toggle subtle sound effects">{SFX_ICO}</button></div></nav>
'''

def footer(extra_js="", lang="en"):
    if lang == "ar":
        cr = "© 2027 بهاء غنيمات. جميع الحقوق محفوظة."
        links = '<a href="/ar">الرئيسية</a> · <a href="/ar/cv">السيرة</a> · <a href="/ar/math291">Math291</a> · <a href="/ar/math291/test-bank">بنك الأسئلة</a> · <a href="/ar/math291/maple-commands">الأوامر</a> · <a href="/ar/blog">المدونة</a> · <a href="/ar/omega">Omega</a>'
    else:
        cr = "© 2027 Bahaa Ghnimat. All rights reserved."
        links = '<a href="/">Home</a> · <a href="/cv">CV</a> · <a href="/math291">Math291</a> · <a href="/math291/test-bank">Test bank</a> · <a href="/math291/maple-commands">Commands</a> · <a href="/blog">Blog</a> · <a href="/omega">Omega</a>'
    return f'''<footer><div class="wrap in"><span>{cr}</span><span>{links}</span></div></footer>
<script src="/assets/vendor/gsap.min.js"></script><script src="/assets/vendor/ScrollTrigger.min.js"></script><script src="/assets/vendor/SplitText.min.js"></script><script src="/assets/vendor/lenis.min.js"></script><script src="/assets/main.js?v=10"></script>{extra_js}
</body></html>
'''

def write(path, content):
    p = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(content)

# ------------------------------------------------------------------ HOME
def home():
    desc = ("Bahaa Ghnimat — peer instructor of Math 291 (Maple, Mathematica) at Yarmouk University and founder of Omega. "
            "I simplify complex mathematical software packages for university students through interactive peer instruction, reference materials and academic seminars.")
    marquee = ["Maple", "Mathematica", "Python", "Computational Mathematics", "Peer Instruction", "Discrete Mathematics", "Omega", "Academic Seminars"]
    mq = "".join(f"<span>{m}</span>" for m in marquee) * 2

    certs = []
    for c in CERTS:
        img = f'<img src="{esc(c["img"])}" alt="{esc(c["title"])} certificate" loading="lazy">' if c.get("img") else ""
        certs.append(f'''<article class="cert card rv"><div class="doc">{img}
<div style="display:flex;justify-content:space-between"><span class="ud">{esc(c["issuer"])}</span><span class="k">CERTIFICATE OF COMPLETION</span></div>
<div><h4>{esc(c["title"])}</h4><div class="sm" style="margin-top:6px">Instructor · {esc(c["instructor"])}</div></div>
<div><div class="nm">Bahaa Ghnimat</div><div class="sm">{esc(c["date"])} · {esc(c["hours"])}</div></div></div>
<div class="meta"><b>{esc(c["title"])}</b><span>{esc(c["issuer"])} · {esc(c["date"])}</span></div></article>''')
    certs.append('''<article class="cert card soon rv"><div class="doc"><div><div style="font-family:var(--serif);font-size:54px;color:var(--gold)">+</div>More certificates coming soon</div></div>
<div class="meta"><b>Next on the list</b><span>In progress</span></div></article>''')

    events = sorted(glob.glob(os.path.join(ROOT, "assets/events/*.*")))
    shots = []
    for i in range(3):
        if i < len(events):
            shots.append(f'<figure class="shot rv" data-cursor="View"><img src="/assets/events/{os.path.basename(events[i])}" alt="Academic seminar by Bahaa Ghnimat" loading="lazy"></figure>')
        else:
            shots.append('<figure class="shot rv" data-cursor="View">SEMINAR PHOTO · COMING SOON</figure>')
    if len(events) > 3:  # extra photos extend the grid
        for e in events[3:]:
            shots.append(f'<figure class="shot rv" data-cursor="View" style="grid-column:span 4;grid-row:span 2"><img src="/assets/events/{os.path.basename(e)}" alt="Academic seminar by Bahaa Ghnimat" loading="lazy"></figure>')

    dots = "".join(f'<a href="#{i}" aria-label="{l}"><span>{l}</span></a>' for i, l in
                   [("home", "Intro"), ("about", "About"), ("experience", "Experience"), ("lab", "Math Lab"), ("omega", "Omega"), ("certifications", "Certifications"), ("seminars", "Seminars"), ("github", "Open source"), ("contact", "Contact")])

    body = f'''<nav class="dots" aria-label="Sections">{dots}</nav>
<main>
<section class="hero" id="home"><canvas id="gl" aria-hidden="true"></canvas>
<h1 class="hero-name" data-hi><span class="n1">Bahaa</span><span class="n2">Ghnimat</span></h1>
<div class="hero-fig" data-hi><div class="disc"></div><div class="ringline"></div>
<img class="me" src="/assets/bahaa-cutout.webp" width="628" height="958" alt="Bahaa Ghnimat — peer instructor of mathematical software and founder of Omega" fetchpriority="high">
<span class="sym">∑</span><span class="sym">∫</span><span class="sym">π</span><span class="sym">∞</span></div>
<div class="hero-l"><div class="hello hi" data-hi><i></i> Available for collaboration</div>
<p class="role hi" data-hi id="role" data-roles='["Peer Instructor of Mathematical Software","Founder of Omega","Computational Mathematics Enthusiast","Author of a 170-page Maple &amp; Mathematica manual"]'><span class="t">Peer Instructor of Mathematical Software</span><span class="caret"></span></p>
<p class="bio hi" data-hi>With a strong passion for computational mathematics, I specialize in simplifying complex mathematical software packages (Maple, Mathematica, Python) for university students through interactive peer instruction, comprehensive reference materials, and academic seminars.</p></div>
<div class="hero-r"><div class="badges hi" data-hi><div class="badge"><b>3</b>semesters teaching</div><div class="badge"><b>100+</b>students / semester</div></div>
<a class="btn gold hi" data-hi href="#experience">View my experience {ARROW}</a>
<a class="btn ghost hi" data-hi href="{OMEGA}" target="_blank" rel="noopener">Explore Omega {ARROW}</a></div>
<div class="scroll-cue" data-hi><span>SCROLL</span><i></i></div></section>

<div class="marq" aria-hidden="true"><div class="tr">{mq}</div></div>

<section id="about"><div class="wrap">
<div class="eyebrow rv">01 — About</div>
<h2 class="statement stm">I turn <em>intimidating</em> mathematical software into something students actually <em>enjoy</em> — bridging theoretical mathematics with programming logic.</h2>
<div class="bento">
<div class="b-text card rv"><p><strong>I'm Bahaa Ghnimat</strong> — a peer instructor at Yarmouk University who simplifies Maple, Mathematica and Python for university students.</p>
<p>My work sits at the bridge between <strong>theoretical mathematics</strong> and <strong>programming logic</strong>: authoring reference manuals, designing lab tests, teaching hundreds of students, and building <strong>Omega</strong>, an online platform that makes university courses clear and interactive.</p></div>
<div class="stat rv"><b data-count="3">0</b><span>Semesters as primary peer instructor</span></div>
<div class="stat rv"><b data-count="100">0<sup>+</sup></b><span>Students taught every semester</span></div>
<div class="stat rv"><b data-count="170">0</b><span>Pages in my reference manual</span></div>
<div class="stat rv"><b data-count="5">0</b><span>Video labs published on Omega</span></div>
<div class="b-chips rv"><span class="chip">Maple</span><span class="chip">Mathematica</span><span class="chip">Python</span><span class="chip">Calculus</span><span class="chip">Linear Algebra</span><span class="chip">Differential Equations</span><span class="chip">Discrete Math</span><span class="chip">Teaching</span></div>
</div></div></section>

<section id="experience" style="background:var(--bg2);border-block:1px solid var(--line)"><div class="wrap">
<div class="eyebrow rv">02 — Academic Experience</div><h2 class="title st">Peer Instructor for <em>Math 291</em></h2>
<p class="lead rv">Mathematical Software Packages — Faculty of Science, Yarmouk University.</p>
<div class="tl"><div class="fill"></div>
<div class="job"><div class="when">Last three academic semesters</div><h3>Primary Peer Instructor — Math 291</h3><div class="org">Yarmouk University · Mathematical Software Packages (Maple &amp; Mathematica)</div>
<p>For the past three academic semesters, I have served as the primary Peer Instructor for Math 291 at Yarmouk University. My role involves teaching over 100 students per semester, focusing on practical applications of Maple and Mathematica in calculus, linear algebra, and differential equations.</p>
<ul><li>Authored a comprehensive 170-page reference manual covering all software commands and mathematical applications.</li>
<li>Designed and evaluated customized laboratory tests (Lab Tests) to assess student proficiency in symbolic computation.</li>
<li>Developed an interactive teaching methodology that bridges theoretical mathematics with programming logic.</li></ul>
<a class="btn ghost" href="/math291">Enter the Math 291 course {ARROW}</a></div>
<div class="job"><div class="when">Ongoing</div><h3>Founder &amp; CEO — Omega</h3><div class="org">Online learning platform · omegaedu.tech</div>
<p>Built and launched Omega: video labs, practice questions with answers, a Command Finder, a downloadable library and timed exams — everything a student needs to master a university course.</p>
<a class="btn ghost" href="#omega">See the platform {ARROW}</a></div>
</div></div></section>

<section id="lab"><div class="wrap">
<div class="eyebrow rv">03 — Interactive Math Lab</div>
<h2 class="title st">Maple, <em>visualized live.</em></h2>
<p class="lead rv">Switch experiments, adjust mathematical parameters or drag the 3D surface — directly inspired by Math 291 labs.</p>
{m291.mathlab_widget("en")}
</div></section>

<section id="omega" class="omega"><div class="omega-bg" aria-hidden="true">Omega Ω Omega</div><div class="wrap grid">
<div><div class="eyebrow rv">04 — My Project</div><h2 class="title st">Omega — learning, <em>reimagined.</em></h2>
<p class="lead rv">Omega is the learning platform I founded to give university students what I wished I had: clear explanations, structured practice and instant feedback — all in one place.</p>
<div class="feats rv"><div class="feat"><b>Video labs</b>Step-by-step Maple walkthroughs</div><div class="feat"><b>Command Finder</b>52 Maple commands with examples</div><div class="feat"><b>Practice bank</b>44 questions with full answers</div><div class="feat"><b>Library &amp; exams</b>PDF notes + a 50-minute midterm</div></div>
<div class="ctas rv" style="display:flex;gap:14px;flex-wrap:wrap"><a class="btn gold" href="{OMEGA}" target="_blank" rel="noopener">Open omegaedu.tech {ARROW}</a><a class="btn ghost" href="/omega">Read the story</a></div></div>
<div class="bigO" aria-hidden="true">Ω</div></div></section>

<section id="certifications"><div class="wrap"><div class="eyebrow rv">05 — Credentials</div><h2 class="title st">Professional <em>Certifications</em></h2>
<p class="lead rv">Completed advanced professional coursework to bridge theoretical foundations with applied mathematical strategies.</p></div>
<div class="wrap"><div class="certs">{"".join(certs)}</div></div></section>

<section id="seminars" style="background:var(--bg2);border-block:1px solid var(--line)"><div class="wrap"><div class="eyebrow rv">06 — Community</div><h2 class="title st">Leadership &amp; Academic <em>Seminars</em></h2>
<p class="lead rv">Presenting practical applications of mathematical software to fellow STEM students at the Faculty of Science — fostering a collaborative learning environment.</p>
<div class="gallery">{"".join(shots)}</div></div></section>

{testimonials_html("en")}

<section id="github"><div class="wrap"><div class="eyebrow rv">07 — Open Source</div><h2 class="title st">Code <em>&amp;</em> resources</h2>
<a class="card gh rv" data-cursor="Open" href="https://github.com/bahaaghnimat/Math-291-Mathematical-Software" target="_blank" rel="noopener"><img class="av" src="/assets/bahaa-cutout.webp" alt="" width="84" height="84">
<div><h3>bahaaghnimat / Math-291-Mathematical-Software</h3><p>Educational resources, scripts, and codes for Math 291 (Maple &amp; Mathematica) at Yarmouk University.</p><div class="tags"><span class="chip">Maple</span><span class="chip">Mathematica</span><span class="chip">Education</span></div></div>
<span class="btn gold">View on GitHub {ARROW}</span></a></div></section>

<section id="contact" class="contact"><div class="wrap"><div class="eyebrow rv" style="justify-content:center">08 — Connect</div>
<h2 class="rv">Let's build <br><a href="{OMEGA}" target="_blank" rel="noopener">something great.</a></h2>
<div class="socials rv">{socials_html()}</div><div class="ctas rv" style="margin-top:34px;display:flex;gap:14px;justify-content:center;flex-wrap:wrap"><a class="btn gold" href="/cv">Executive CV {ARROW}</a><a class="btn ghost" href="/Bahaa-Ghnimat-CV.pdf" download>Download PDF CV</a></div></div><div class="giant" aria-hidden="true">Bahaa <em>Ghnimat</em></div></section>
</main>
'''
    return head("Bahaa Ghnimat | Peer Instructor of Mathematical Software & Founder of Omega", desc, "/", lang="en", og_img="/assets/og/home.jpg") + header("home", lang="en", alt_href="/ar") + body + footer('<script src="/assets/lab.js?v=10"></script>', lang="en")

# ------------------------------------------------------------------ INNER PAGES
def inner(path, title, h1, desc, crumbs, lead, body_html, active="math291", em=None, med_h1=False, extra_js="", extra_ld=None, og_img=None):
    is_ar = path == "/ar" or path.startswith("/ar/")
    lang = "ar" if is_ar else "en"
    en_p, ar_p = paired_paths(path)
    alt_href = en_p if is_ar else ar_p
    home_u = "/ar" if is_ar else "/"
    home_lbl = "الرئيسية" if is_ar else "Home"
    cr = " ".join(f'<a href="{u}">{n}</a><span class="sep">/</span>' for n, u in crumbs[:-1]) + f"<span>{crumbs[-1][0]}</span>"
    h = h1.replace(em, f"<em>{em}</em>") if em else h1
    sub = ""
    if en_p.startswith("/math291"):
        base_m = "/ar/math291" if is_ar else "/math291"
        ov_lbl = "نظرة عامة" if is_ar else "Overview"
        msub = AR_MATH_SUB if is_ar else MATH_SUB
        sub = '<div class="subnav">' + f'<a href="{base_m}"%s>{ov_lbl}</a>' % (' class="act"' if path == base_m else "") + "".join(
            f'<a href="{u}"{" class=\"act\"" if u == path else ""}>{n}</a>' for n, u in msub) + "</div>"
    elif en_p.startswith("/blog"):
        if is_ar:
            blog_sub = [("كل المقالات", "/ar/blog"), ("أشهر أخطاء Maple", "/ar/blog/common-maple-mistakes"), ("من الدليل إلى Omega", "/ar/blog/from-manual-to-omega")]
        else:
            blog_sub = [("All posts", "/blog"), ("Common Maple mistakes", "/blog/common-maple-mistakes"), ("Manual to Omega", "/blog/from-manual-to-omega")]
        sub = '<div class="subnav">' + "".join(f'<a href="{u}"{" class=\"act\"" if u == path else ""}>{n}</a>' for n, u in blog_sub) + "</div>"
    if not og_img:
        if en_p.startswith("/math291"): og_img = "/assets/og/math291.jpg"
        elif en_p == "/omega": og_img = "/assets/og/omega.jpg"
        elif en_p == "/cv": og_img = "/assets/og/cv.jpg"
        elif en_p.startswith("/blog"): og_img = "/assets/og/blog.jpg"
        else: og_img = "/og-cover.jpg"
    hcls = "st med" if med_h1 else "st"
    page = head(title, desc, path, crumbs=crumbs, extra_ld=extra_ld, lang=lang, og_img=og_img) + header(active, lang=lang, alt_href=alt_href) + f'''<main>
<section class="phero"><canvas aria-hidden="true"></canvas><div class="wrap">
<div class="crumbs rv"><a href="{home_u}">{home_lbl}</a><span class="sep">/</span>{cr}</div>
<h1 class="{hcls}">{h}</h1><p class="lead rv">{lead}</p>{sub}</div></section>
<section style="padding-top:50px"><div class="wrap">{body_html}</div></section></main>''' + footer(extra_js, lang=lang)
    return page

def lab_cards(link="/math291/test-bank"):
    return '<div class="cgrid">' + "".join(
        f'<a class="card lab rv" style="--d:{i*.07}s" href="{link}?lab={n}"><span class="n">0{n}</span><h3>{t}</h3><p>{d}</p><span class="go">PRACTICE LAB {n} {ARROW}</span></a>'
        for i, (n, t, d) in enumerate(LABS)) + "</div>"

def cta(title, text, href, label, ext=True):
    attrs = ' target="_blank" rel="noopener"' if ext else ''
    return f'<div class="cta-band rv"><h2>{title}</h2><p>{text}</p><a class="btn gold" href="{href}"{attrs}>{label} {ARROW}</a></div>'

def coverage_cards():
    cards = [
        ("Lab 01", "Foundations & 2D Plotting", ["Golden rules (:=, *, Pi, I, ; vs :)", "evalf, Digits & exact vs decimal", "subs, diff, collect & eval", "plot(), polarplot(), textplot() & display()"], 1),
        ("Lab 02", "Limits, Solvers & Complex", ["Two-sided & one-sided limits", "factor, expand, simplify, numer & denom", "fsolve() equations & bounds", "piecewise() & complex evalc(Re/Im/abs)"], 2),
        ("Lab 03", "Series, Integrals & Riemann", ["taylor() & convert(..., polynom)", "Indefinite & definite int / Int + value", "leftbox / rightbox & leftsum / rightsum", "completesquare via with(student)"], 3),
        ("Lab 04", "Programming & Implicit Calculus", ["implicitdiff() & nth derivatives (x$n)", "changevar() u-substitution & partial fractions", "for / while loops & if / elif conditions", "array(), eval(), nops, op & isprime/rand"], 4),
    ]
    out = []
    for cn, title, bullets, lnum in cards:
        lis = "".join(f"<li>{esc(b)}</li>" for b in bullets)
        out.append(f'<article class="cov-card card rv"><span class="cn">{cn}</span><h3>{esc(title)}</h3><ul>{lis}</ul><div style="margin-top:18px"><a class="btn ghost sm" href="/math291/test-bank?lab={lnum}">Drill Lab {lnum} questions {ARROW}</a></div></article>')
    return '<div class="cov-grid">' + "".join(out) + '</div>'

def math_pages():
    M = OMEGA + "#math291"
    MJS = '<script src="/assets/math291.js?v=10"></script>'
    pages = {}
    metrics = '''<div class="m291-metrics rv">
      <div class="mm"><b>5</b><span>Video lab walkthroughs</span></div>
      <div class="mm"><b>44</b><span>Interactive exam questions</span></div>
      <div class="mm"><b>24</b><span>Timed-style MCQ drills</span></div>
      <div class="mm"><b>52</b><span>Maple commands + traps</span></div>
      <div class="mm"><b>6</b><span>PDF guides (66 total pages)</span></div>
    </div>'''

    hub_cards = "".join(
        f'<a class="card lab rv" style="--d:{i*.07}s" href="{u}"><span class="n">0{i+1}</span><h3>{n}</h3><p>{d}</p><span class="go">OPEN PAGE {ARROW}</span></a>'
        for i, ((n, u), d) in enumerate(zip(MATH_SUB, [
            "Structured lab syllabus, video walkthroughs and exam prep strategy.",
            "Cumulative map from basic syntax to loops, arrays and integration.",
            "6 downloadable PDFs + live searchable Maple Command Finder.",
            "44 exam questions with answers + 24 interactive MCQs with scoring.",
            "Every Maple command with syntax forms, outputs and common traps."])))

    pages["/math291"] = inner("/math291", "Math 291 — Mathematical Software Packages (Maple & Mathematica) | Bahaa Ghnimat",
        "Math 291", "Math 291 (Mathematical Software Packages) at Yarmouk University — Maple labs, video walkthroughs, interactive test bank, 52-command reference and PDFs by Bahaa Ghnimat.",
        [("Math291", "/math291")],
        "Mathematical Software Packages at Yarmouk University — taught by Bahaa Ghnimat. Complete interactive labs, 52 Maple commands, PDF library and a 68-question practice hub.",
        f'''{metrics}
<div class="eyebrow rv">Course sections</div><div class="cgrid">{hub_cards}</div>
<div class="eyebrow rv" style="margin-top:90px">Core lab sequence</div>{lab_cards("/math291/test-bank")}
<div class="eyebrow rv" style="margin-top:90px">Recorded video labs</div>{m291.video_cards("en")}
{cta("Try the 50-minute midterm on Omega", "Simulate the full exam under realistic timing, earn streaks and track every lab lesson on Omega.", M, "Open Omega")}''', em="291", extra_js=MJS)

    pages["/math291/midterm-subject"] = inner("/math291/midterm-subject", "Math 291 Midterm Subject — Maple Topics & Video Labs | Bahaa Ghnimat",
        "Midterm subject", "Math 291 midterm subject: full breakdown of Maple topics, video labs and practice drills to master before the midterm — Bahaa Ghnimat.",
        [("Math291", "/math291"), ("Midterm subject", "/math291/midterm-subject")],
        "The exact Maple foundations, solvers, series and programming constructs rewarded on the lab-based midterm.",
        f'''<div class="eyebrow rv">Midterm skill breakdown</div>{coverage_cards()}
<div class="eyebrow rv" style="margin-top:90px">Watch the lab walkthroughs</div>{m291.video_cards("en")}
<p class="lead rv" style="margin-top:34px">Always verify your semester's exact midterm cutoff with your official instructor announcement at Yarmouk University.</p>
{cta("Ready to test yourself?", "Jump straight into the 44 practice questions and 24-question MCQ drill right here — or try the 50-minute exam on Omega.", "/math291/test-bank", "Open the Test Bank", ext=False)}''', em="subject", med_h1=True, extra_js=MJS)

    pages["/math291/final-subject"] = inner("/math291/final-subject", "Math 291 Final Subject — Cumulative Maple Guide | Bahaa Ghnimat",
        "Final subject", "Math 291 final subject: cumulative map of Maple topics — limits, Taylor series, Riemann sums, implicit differentiation, loops and arrays.",
        [("Math291", "/math291"), ("Final subject", "/math291/final-subject")],
        "A cumulative view of everything the course builds towards — from symbolic calculus to loops, arrays and numerical approximations.",
        f'''<div class="eyebrow rv">Cumulative topic matrix</div>{coverage_cards()}
<div class="eyebrow rv" style="margin-top:90px">All five video labs</div>{m291.video_cards("en")}
<p class="lead rv" style="margin-top:34px">Always follow your instructor's official announcement for any final-exam syllabus updates.</p>
{cta("Revise commands & past mistakes", "Inspect all 52 Maple commands with outputs, or read our guide to the 11 most frequent syntax mistakes.", "/math291/maple-commands", "Open Command Finder", ext=False)}''', em="subject", med_h1=True, extra_js=MJS)

    pages["/math291/review"] = inner("/math291/review", "Math 291 Review — PDF Library, Notes & Command Finder | Bahaa Ghnimat",
        "Review", "Math 291 review hub: 6 downloadable PDFs (Labs 1–4, midterm review, handwritten notes) plus an instant searchable Command Finder and video walkthroughs.",
        [("Math291", "/math291"), ("Review", "/math291/review")],
        "Download all six handwritten & typeset PDF guides, search any Maple command in seconds, and rewatch the lab sessions.",
        f'''<div class="eyebrow rv">Course PDF library (6 guides)</div>{m291.library_grid("en")}
<div class="eyebrow rv" style="margin-top:90px">Instant Maple Command Finder (52 commands)</div>
<p class="lead rv">Click any command to expand syntax forms, live examples, outputs and common mistakes.</p>
{m291.command_finder("en", compact=True)}
<div class="eyebrow rv" style="margin-top:90px">Video lab walkthroughs</div>{m291.video_cards("en")}''', em="Review", extra_js=MJS)

    pages["/math291/maple-commands"] = inner("/math291/maple-commands", "Maple Command Finder — 52 Math 291 Commands & Traps | Bahaa Ghnimat",
        "Maple commands", "Complete interactive reference of all 52 Maple commands taught in Math 291 — syntax forms, worked examples, outputs, packages and common mistakes.",
        [("Math291", "/math291"), ("Maple commands", "/math291/maple-commands")],
        "Every command from Labs 1–4 with exact Maple syntax, sample outputs, required packages and the mistakes that cost marks.",
        f'''{m291.command_finder("en", compact=False)}
{cta("Put commands into practice", "Switch to the Test Bank to trace code outputs, debug broken scripts and drill 24 quick MCQs.", "/math291/test-bank", "Open the Test Bank", ext=False)}''', em="commands", med_h1=True, extra_js=MJS)

    pages["/math291/test-bank"] = inner("/math291/test-bank", "Math 291 Test Bank — 44 Practice Questions & 24 MCQs | Bahaa Ghnimat",
        "Test bank", "Interactive Math 291 test bank with 44 lab exam questions (predict output, fix error, write code) and a 24-question scored MCQ quiz by Bahaa Ghnimat.",
        [("Math291", "/math291"), ("Test bank", "/math291/test-bank")],
        "44 exam-style Maple questions with full solutions + a 24-question MCQ quiz with instant checking and progress tracking.",
        f'''{m291.test_bank_app("en")}
{cta("Take the full 50-minute simulated midterm", "Want timed exam conditions and full course progress sync? Open Math 291 on Omega.", M, "Start timed midterm")}''', em="bank", med_h1=True, extra_js=MJS)
    return pages

def blog_pages():
    MJS = '<script src="/assets/math291.js?v=10"></script>'
    pages = {}
    blog_ld = [{"@type": "Blog", "name": "Bahaa Ghnimat — Notes & Engineering", "url": SITE + "/blog", "author": {"@id": SITE + "/#person"}}]
    pages["/blog"] = inner("/blog", "Notes & Blog — Mathematics, Teaching & Building Omega | Bahaa Ghnimat",
        "Notes & Blog", "Articles by Bahaa Ghnimat on Maple & Math 291 debugging, authoring a 170-page mathematical software manual, and founding the Omega platform.",
        [("Blog", "/blog")],
        "Field notes from teaching 300+ university students mathematical software and engineering a learning platform from scratch.",
        f'''<div class="blog-grid">
  <article class="bpost card rv">
    <div class="bmeta"><span>Maple · Math 291</span><span>·</span><span>8 min read</span></div>
    <h2>The 11 Most Common Maple Mistakes (and How to Fix Them)</h2>
    <p>Why smart students lose marks on lab tests: missing <code>with(plots)</code>, lowercase <code>i</code>, <code>=</code> instead of <code>:=</code>, forgotten <code>do</code> loops, and more — pulled from the official practice bank.</p>
    <a class="go" href="/blog/common-maple-mistakes">READ ARTICLE {ARROW}</a>
  </article>
  <article class="bpost card rv" style="--d:.08s">
    <div class="bmeta"><span>Founder Story · EdTech</span><span>·</span><span>5 min read</span></div>
    <h2>From 170 Handwritten Pages to Launching Omega</h2>
    <p>How teaching Math 291 across three semesters at Yarmouk University turned a reference manual and seminar slides into an interactive online learning platform.</p>
    <a class="go" href="/blog/from-manual-to-omega">READ ARTICLE {ARROW}</a>
  </article>
</div>''', active="blog", em="Blog", med_h1=True, extra_ld=blog_ld)

    art1_ld = [{"@type": "Article", "headline": "The 11 Most Common Maple Mistakes (and How to Fix Them)",
                "author": {"@id": SITE + "/#person"}, "publisher": {"@id": SITE + "/#person"},
                "datePublished": "2027-01-01", "dateModified": LASTMOD, "url": SITE + "/blog/common-maple-mistakes"}]
    pages["/blog/common-maple-mistakes"] = inner("/blog/common-maple-mistakes",
        "11 Most Common Maple Mistakes in Math 291 | Bahaa Ghnimat",
        "Common Maple mistakes",
        "Avoid the 11 syntax traps that cost the most marks on Maple Math 291 lab tests — with broken vs working code examples.",
        [("Blog", "/blog"), ("Common Maple mistakes", "/blog/common-maple-mistakes")],
        "A practical debugging field guide compiled from hundreds of graded lab tests and practice sessions.",
        f'''{m291.blog_mistakes_article("en")}
{cta("Think you can spot every bug?", "Switch to the Test Bank filtered directly to Fix the Error questions and test yourself.", "/math291/test-bank?type=err", "Drill all 11 error questions", ext=False)}''',
        active="blog", em="mistakes", med_h1=True, extra_js=MJS, extra_ld=art1_ld)

    art2_ld = [{"@type": "Article", "headline": "From 170 Handwritten Pages to Launching Omega",
                "author": {"@id": SITE + "/#person"}, "publisher": {"@id": SITE + "/#person"},
                "datePublished": "2027-01-01", "dateModified": LASTMOD, "url": SITE + "/blog/from-manual-to-omega"}]
    pages["/blog/from-manual-to-omega"] = inner("/blog/from-manual-to-omega",
        "From 170 Pages to Omega — Founder Essay | Bahaa Ghnimat",
        "From manual to Omega",
        "How peer-instructing over 300 students at Yarmouk University led Bahaa Ghnimat to author a 170-page manual and build the Omega learning platform.",
        [("Blog", "/blog"), ("Manual to Omega", "/blog/from-manual-to-omega")],
        "Why university technical courses feel intimidating — and the product philosophy behind omegaedu.tech.",
        f'''<article class="essay rv">
  <p>When you first open a computer algebra system like <strong>Maple</strong> or <strong>Mathematica</strong> in a crowded university lab, it rarely fails because the calculus is too hard. It fails because nobody bridged the five-millimetre gap between <strong>mathematical notation on paper</strong> and <strong>strict symbolic syntax on screen</strong>.</p>
  <blockquote>Students don't struggle with ideas when those ideas are structured clearly — they struggle when every resource assumes they already know what they came to learn.</blockquote>
  <h2>01 · Teaching 100+ students every semester</h2>
  <p>Serving as primary Peer Instructor for <strong>Math 291</strong> at Yarmouk University across three consecutive semesters put me directly inside that gap. After answering the exact same syntax questions during office hours and lab sessions dozens of times, I started writing everything down step by step: golden syntax rules, worked outputs, and the exact traps that cost marks on lab exams.</p>
  <p>Over three semesters, those sheets grew into a <strong>170-page reference manual</strong> covering symbolic algebra, 2D/polar plotting, Taylor series, Riemann sums, implicit differentiation, arrays, and procedural loops.</p>
  <h2>02 · Turning static notes into an interactive system</h2>
  <p>PDFs help — until a student needs to search a command at midnight before a lab test or simulate a 50-minute midterm under real pressure. That sparked <strong>Omega</strong> (<a href="{OMEGA}" target="_blank" rel="noopener" style="color:var(--gold)">omegaedu.tech</a>): a unified university course platform combining structured video labs, a searchable 52-command finder, interactive code-tracing drills, downloadable review libraries, and timed exam simulators.</p>
  <h2>03 · Engineering principle</h2>
  <p>Every feature on Omega and on this portfolio follows one standard: zero fluff, fast static performance, clear mathematical structure, and immediate practical feedback so university students walk into their exams genuinely confident.</p>
</article>
{cta("Explore the Omega case study", "See the architecture, course tools and platform breakdown.", "/omega", "View Omega case study", ext=False)}''',
        active="blog", em="Omega", med_h1=True, extra_ld=art2_ld)
    return pages

def omega_page():
    return inner("/omega", "Omega — Online University Learning Platform Case Study | Bahaa Ghnimat",
        "Omega Case Study", "Inside Omega (omegaedu.tech), the university learning platform founded by Bahaa Ghnimat: product architecture, device screenshots, 5 video labs, 52 Maple commands and timed exams.",
        [("Omega", "/omega")],
        "How I architected an interactive online learning platform for university STEM students — clear explanations, live command lookup and real exam simulation.",
        f'''{m291.omega_case_study("en")}
<div class="eyebrow rv">Core curriculum track inside Omega</div>
{lab_cards("/math291/test-bank")}''', active="omega", em="Study", med_h1=True)

def cv_page():
    return inner("/cv", "Curriculum Vitae — Bahaa Ghnimat | Founder & CEO of Omega",
        "Curriculum Vitae", "Executive founder CV and academic resume for Bahaa Ghnimat — Founder & CEO of Omega and Math 291 Peer Instructor at Yarmouk University.",
        [("CV", "/cv")],
        "Founder & CEO of Omega · Peer Instructor of Mathematical Software Packages (Math 291) at Yarmouk University.",
        m291.cv_sheet("en", CERTS, SOCIALS, EMAIL), active="cv", em="Vitae", med_h1=True)

def not_found():
    return head("Page not found | Bahaa Ghnimat", "Page not found.", "/404", noindex=True) + header("") + '''<main class="err"><div class="wrap"><h1>404</h1><p class="lead" style="margin:0 auto 30px">This page took a derivative and vanished.</p><a class="btn gold" href="/">Back home</a></div></main>''' + footer()

# ------------------------------------------------------------------ run
from tools import ar_pages
pages = {"/": home(), "/omega": omega_page(), "/cv": cv_page()}
pages.update(math_pages())
pages.update(blog_pages())
pages.update(ar_pages.build_all({
    "ROOT": ROOT, "head": head, "header": header, "footer": footer, "inner": inner,
    "socials_html": socials_html, "testimonials_html": testimonials_html,
    "CERTS": CERTS, "SOCIALS": SOCIALS, "EMAIL": EMAIL,
}))
for url, content in pages.items():
    write("index.html" if url == "/" else url.strip("/") + ".html", content)
write("404.html", not_found())

urls = list(pages.keys())
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
for u in urls:
    en_p, ar_p = paired_paths(u)
    pr = "1.0" if u in ("/", "/ar") else ("0.9" if u in ("/math291", "/ar/math291", "/omega", "/ar/omega", "/cv", "/ar/cv", "/blog", "/ar/blog") else "0.7")
    sm += (f'  <url><loc>{SITE}{u}</loc>'
           f'<xhtml:link rel="alternate" hreflang="en" href="{SITE}{en_p}"/>'
           f'<xhtml:link rel="alternate" hreflang="ar" href="{SITE}{ar_p}"/>'
           f'<xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{en_p}"/>'
           f'<lastmod>{LASTMOD}</lastmod><changefreq>monthly</changefreq><priority>{pr}</priority></url>\n')
sm += "</urlset>\n"
write("sitemap.xml", sm)
write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
print("built", len(pages) + 1, "pages")

