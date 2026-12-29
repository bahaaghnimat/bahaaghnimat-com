#!/usr/bin/env python3
"""Static generator for bahaaghnimat.com  ->  run: python3 build.py
Outputs plain HTML files (no runtime dependencies). URLs mirror the old Google Sites structure:
  /  /math291  /math291/midterm-subject  /math291/final-subject  /math291/review  /math291/test-bank  /omega
Edit the CONFIG block below, then re-run.
"""
import glob, json, os, html

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://bahaaghnimat.com"
OMEGA = "https://omegaedu.tech/"
LASTMOD = "2026-12-28"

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
# seminar / event photos: just drop images into assets/events/ (jpg, png, webp) and re-run build.py

ICON = {
 "GitHub": "M12 .5a11.5 11.5 0 0 0-3.64 22.41c.58.1.79-.25.79-.56v-2c-3.2.7-3.88-1.37-3.88-1.37-.52-1.33-1.28-1.69-1.28-1.69-1.05-.71.08-.7.08-.7 1.16.08 1.77 1.19 1.77 1.19 1.03 1.77 2.7 1.26 3.36.96.1-.75.4-1.26.73-1.55-2.55-.29-5.24-1.28-5.24-5.69 0-1.26.45-2.28 1.19-3.09-.12-.29-.52-1.46.11-3.05 0 0 .97-.31 3.17 1.18a11 11 0 0 1 5.77 0c2.2-1.49 3.17-1.18 3.17-1.18.63 1.59.23 2.76.11 3.05.74.81 1.19 1.83 1.19 3.09 0 4.42-2.69 5.39-5.25 5.68.41.36.78 1.06.78 2.14v3.17c0 .31.21.67.8.56A11.5 11.5 0 0 0 12 .5z",
 "LinkedIn": "M20.45 20.45h-3.56v-5.57c0-1.33-.03-3.04-1.85-3.04-1.86 0-2.14 1.45-2.14 2.94v5.67H9.35V9h3.41v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28zM5.34 7.43a2.06 2.06 0 1 1 0-4.12 2.06 2.06 0 0 1 0 4.12zM7.12 20.45H3.56V9h3.56v11.45z",
 "Instagram": "M7 2h10a5 5 0 0 1 5 5v10a5 5 0 0 1-5 5H7a5 5 0 0 1-5-5V7a5 5 0 0 1 5-5zm0 2a3 3 0 0 0-3 3v10a3 3 0 0 0 3 3h10a3 3 0 0 0 3-3V7a3 3 0 0 0-3-3H7zm5 3.5a4.5 4.5 0 1 1 0 9 4.5 4.5 0 0 1 0-9zm0 2a2.5 2.5 0 1 0 0 5 2.5 2.5 0 0 0 0-5zm5.25-3.25a1.05 1.05 0 1 1 0 2.1 1.05 1.05 0 0 1 0-2.1z",
 "Facebook": "M22 12a10 10 0 1 0-11.56 9.88v-6.99H7.9V12h2.54V9.8c0-2.5 1.49-3.89 3.78-3.89 1.09 0 2.24.2 2.24.2v2.46h-1.26c-1.25 0-1.63.77-1.63 1.56V12h2.78l-.44 2.89h-2.34v6.99A10 10 0 0 0 22 12z",
}
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 17 17 7M8 7h9v9"/></svg>'

LABS = [
 ("1", "Maple foundations & plotting", "Getting fluent with the Maple worksheet, core commands, 2-D plots and polar plots."),
 ("2", "Limits, algebra & complex numbers", "limit, factor, fsolve, piecewise functions and complex arithmetic with evalc."),
 ("3", "Taylor series, integrals & Riemann sums", "taylor, Int / value, leftsum & rightsum, completing the square with the student package."),
 ("4", "Implicit differentiation, loops & arrays", "implicitdiff, changevar substitution, for/while loops, arrays and partial fractions."),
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
       ("Omega", "/omega", "omega")]
MATH_SUB = [("Midterm subject", "/math291/midterm-subject"),
            ("Final subject", "/math291/final-subject"),
            ("Review", "/math291/review"),
            ("Test bank", "/math291/test-bank")]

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

def head(title, desc, path, crumbs=None, extra_ld=None, noindex=False):
    url = SITE + (path if path != "/" else "/")
    graph = [person_ld(), {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Bahaa Ghnimat", "publisher": {"@id": SITE + "/#person"}}]
    graph.append({"@type": "WebPage", "@id": url + "#page", "url": url, "name": title, "description": desc, "isPartOf": {"@id": SITE + "/#website"}, "about": {"@id": SITE + "/#person"}})
    if crumbs:
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(crumbs)]})
    if extra_ld: graph += extra_ld
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    return f'''<!doctype html>
<html lang="en" class="nojs">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="author" content="Bahaa Ghnimat">
<meta name="theme-color" content="#06080c">
<meta name="robots" content="{'noindex' if noindex else 'index,follow,max-image-preview:large'}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Bahaa Ghnimat">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/og-cover.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{SITE}/og-cover.jpg">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="manifest" href="/site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Geist:wght@300..700&family=Geist+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css?v=6">
<script type="application/ld+json">{ld}</script>
<script>(function(){{var h=document.documentElement;h.classList.remove('nojs');try{{if(sessionStorage.getItem('seen'))h.classList.add('seen');if(sessionStorage.getItem('tr'))h.classList.add('tr-in','seen')}}catch(e){{}}}})()</script>
</head>
'''

def header(active):
    items = []
    for label, href, key in NAV:
        cls = "l act" if key == active else "l"
        if key == "math291":
            sub = "".join(f'<a href="{h}">{n}</a>' for n, h in MATH_SUB)
            items.append(f'<li><a class="{cls}" href="{href}" data-scramble>{label}</a><div class="sub">{sub}</div></li>')
        else:
            items.append(f'<li><a class="{cls}" href="{href}" data-scramble>{label}</a></li>')
    drawer = []
    i = 0
    for label, href, key in NAV:
        drawer.append(f'<a style="--i:{i}" href="{href}">{label}</a>'); i += 1
        if key == "math291":
            for n, h in MATH_SUB:
                drawer.append(f'<a class="s" style="--i:{i}" href="{h}">{n}</a>'); i += 1
    return f'''<body class="loading">
<div id="progress"></div>
<div id="loader" aria-hidden="true"><div class="panel top"></div><div class="panel bot"></div>
<div class="glow"></div>
<div class="tag"><span>Portfolio</span><span>MMXXVI</span></div>
<div class="lock">{word_svg()}<div class="dom" data-t="bahaaghnimat.com"></div></div>
<div class="pct"><span>0</span>%</div><div class="bar"><i></i></div></div>
<div id="shutter" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><div class="sh"></div></div>
<script>try{{var l=sessionStorage.getItem('trl');if(l&&document.documentElement.classList.contains('tr-in')){{document.querySelector('#shutter .sh').innerHTML=l;sessionStorage.removeItem('trl')}}}}catch(e){{}}</script>
<div class="cur"></div><div class="cur-dot"></div>
<header class="nav"><div class="wrap in">
<a class="logo" href="/" aria-label="Bahaa Ghnimat — home">{mark_svg()}<span class="lt"><span class="nm"><i>Bahaa</i> <em>Ghnimat</em></span><small>bahaaghnimat.com</small></span></a>
<ul class="menu">{"".join(items)}</ul>
<a class="btn gold cta" href="{OMEGA}" target="_blank" rel="noopener">Visit Omega {ARROW}</a>
<button class="burger" aria-label="Menu" aria-expanded="false"><i></i><i></i></button>
</div></header>
<nav class="drawer" aria-label="Mobile">{"".join(drawer)}</nav>
'''

def footer():
    return f'''<footer><div class="wrap in"><span>© 2026 Bahaa Ghnimat. All rights reserved.</span>
<span><a href="/">Home</a> · <a href="/math291">Math291</a> · <a href="/omega">Omega</a> · <a href="{OMEGA}" target="_blank" rel="noopener">omegaedu.tech</a></span></div></footer>
<script src="/assets/vendor/gsap.min.js"></script><script src="/assets/vendor/ScrollTrigger.min.js"></script><script src="/assets/vendor/SplitText.min.js"></script><script src="/assets/vendor/lenis.min.js"></script><script src="/assets/main.js?v=6"></script>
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
                   [("home", "Intro"), ("about", "About"), ("experience", "Experience"), ("omega", "Omega"), ("certifications", "Certifications"), ("seminars", "Seminars"), ("github", "Open source"), ("contact", "Contact")])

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

<section id="omega" class="omega"><div class="omega-bg" aria-hidden="true">Omega Ω Omega</div><div class="wrap grid">
<div><div class="eyebrow rv">03 — My Project</div><h2 class="title st">Omega — learning, <em>reimagined.</em></h2>
<p class="lead rv">Omega is the learning platform I founded to give university students what I wished I had: clear explanations, structured practice and instant feedback — all in one place.</p>
<div class="feats rv"><div class="feat"><b>Video labs</b>Step-by-step Maple walkthroughs</div><div class="feat"><b>Command Finder</b>52 Maple commands with examples</div><div class="feat"><b>Practice bank</b>44 questions with full answers</div><div class="feat"><b>Library &amp; exams</b>PDF notes + a 50-minute midterm</div></div>
<div class="ctas rv" style="display:flex;gap:14px;flex-wrap:wrap"><a class="btn gold" href="{OMEGA}" target="_blank" rel="noopener">Open omegaedu.tech {ARROW}</a><a class="btn ghost" href="/omega">Read the story</a></div></div>
<div class="bigO" aria-hidden="true">Ω</div></div></section>

<section id="certifications"><div class="wrap"><div class="eyebrow rv">04 — Credentials</div><h2 class="title st">Professional <em>Certifications</em></h2>
<p class="lead rv">Completed advanced professional coursework to bridge theoretical foundations with applied mathematical strategies.</p></div>
<div class="wrap"><div class="certs">{"".join(certs)}</div></div></section>

<section id="seminars" style="background:var(--bg2);border-block:1px solid var(--line)"><div class="wrap"><div class="eyebrow rv">05 — Community</div><h2 class="title st">Leadership &amp; Academic <em>Seminars</em></h2>
<p class="lead rv">Presenting practical applications of mathematical software to fellow STEM students at the Faculty of Science — fostering a collaborative learning environment.</p>
<div class="gallery">{"".join(shots)}</div></div></section>

<section id="github"><div class="wrap"><div class="eyebrow rv">06 — Open Source</div><h2 class="title st">Code <em>&amp;</em> resources</h2>
<a class="card gh rv" data-cursor="Open" href="https://github.com/bahaaghnimat/Math-291-Mathematical-Software" target="_blank" rel="noopener"><img class="av" src="/assets/bahaa-cutout.webp" alt="" width="84" height="84">
<div><h3>bahaaghnimat / Math-291-Mathematical-Software</h3><p>Educational resources, scripts, and codes for Math 291 (Maple &amp; Mathematica) at Yarmouk University.</p><div class="tags"><span class="chip">Maple</span><span class="chip">Mathematica</span><span class="chip">Education</span></div></div>
<span class="btn gold">View on GitHub {ARROW}</span></a></div></section>

<section id="contact" class="contact"><div class="wrap"><div class="eyebrow rv" style="justify-content:center">07 — Connect</div>
<h2 class="rv">Let's build <br><a href="{OMEGA}" target="_blank" rel="noopener">something great.</a></h2>
<div class="socials rv">{socials_html()}</div><div class="ctas rv" style="margin-top:34px"><button class="btn ghost" data-print type="button">Save as PDF CV</button></div></div><div class="giant" aria-hidden="true">Bahaa <em>Ghnimat</em></div></section>
</main>
'''
    return head("Bahaa Ghnimat | Peer Instructor of Mathematical Software & Founder of Omega", desc, "/") + header("home") + body + footer()

# ------------------------------------------------------------------ INNER PAGES
def inner(path, title, h1, desc, crumbs, lead, body_html, active="math291", em=None):
    cr = " ".join(f'<a href="{u}">{n}</a><span class="sep">/</span>' for n, u in crumbs[:-1]) + f"<span>{crumbs[-1][0]}</span>"
    h = h1.replace(em, f"<em>{em}</em>") if em else h1
    sub = ""
    if path.startswith("/math291"):
        sub = '<div class="subnav">' + '<a href="/math291"%s>Overview</a>' % (' class="act"' if path == "/math291" else "") + "".join(
            f'<a href="{u}"{" class=\"act\"" if u == path else ""}>{n}</a>' for n, u in MATH_SUB) + "</div>"
    page = head(title, desc, path, crumbs=[("Home", "/")] + crumbs) + header(active) + f'''<main>
<section class="phero"><canvas aria-hidden="true"></canvas><div class="wrap">
<div class="crumbs rv"><a href="/">Home</a><span class="sep">/</span>{cr}</div>
<h1 class="st">{h}</h1><p class="lead rv">{lead}</p>{sub}</div></section>
<section style="padding-top:50px"><div class="wrap">{body_html}</div></section></main>''' + footer()
    return page

def lab_cards(link):
    return '<div class="cgrid">' + "".join(
        f'<a class="card lab rv" style="--d:{i*.07}s" href="{link}" target="_blank" rel="noopener"><span class="n">0{n}</span><h3>{t}</h3><p>{d}</p><span class="go">OPEN ON OMEGA {ARROW}</span></a>'
        for i, (n, t, d) in enumerate(LABS)) + "</div>"

def cta(title, text, href, label):
    return f'<div class="cta-band rv"><h2>{title}</h2><p>{text}</p><a class="btn gold" href="{href}" target="_blank" rel="noopener">{label} {ARROW}</a></div>'

def math_pages():
    M = OMEGA + "#math291"
    pages = {}
    # hub
    hub_cards = "".join(
        f'<a class="card lab rv" style="--d:{i*.07}s" href="{u}"><span class="n">0{i+1}</span><h3>{n}</h3><p>{d}</p><span class="go">OPEN PAGE {ARROW}</span></a>'
        for i, ((n, u), d) in enumerate(zip(MATH_SUB, [
            "What to expect in the midterm and which Maple skills it rewards.",
            "A cumulative view of every topic the course builds towards.",
            "Notes, a midterm review PDF and the Command Finder to revise fast.",
            "Practice questions: predict the output, fix the error, write the code."])))
    pages["/math291"] = inner("/math291", "Math 291 — Mathematical Software Packages (Maple & Mathematica) | Bahaa Ghnimat",
        "Math 291", "Math 291 (Mathematical Software Packages) at Yarmouk University — Maple labs, midterm and final subjects, review material and a practice test bank by Bahaa Ghnimat.",
        [("Math291", "/math291")],
        "Mathematical Software Packages at Yarmouk University — taught by Bahaa Ghnimat. Maple labs, practice questions and exams, all hosted on Omega.",
        f'''<div class="eyebrow rv">Course pages</div><div class="cgrid">{hub_cards}</div>
<div class="eyebrow rv" style="margin-top:90px">The four core labs</div>{lab_cards(M)}
{cta("Learn it on Omega", "Video labs, 44 practice questions with answers, a Command Finder with 52 Maple commands, a PDF library and a 50-minute midterm.", M, "Enter the course")}''', em="291")
    # midterm
    pages["/math291/midterm-subject"] = inner("/math291/midterm-subject", "Math 291 Midterm Subject — Maple Topics | Bahaa Ghnimat",
        "Midterm subject", "Math 291 midterm subject: the Maple topics, commands and question types to master before the exam — Bahaa Ghnimat, Yarmouk University.",
        [("Math291", "/math291"), ("Midterm subject", "/math291/midterm-subject")],
        "The Maple skills the lab-based midterm rewards — practise them on Omega with a timed 50-minute exam.",
        f'''<div class="eyebrow rv">What you should be fluent in</div>{lab_cards(M)}
<p class="lead rv" style="margin-top:34px">Always follow your instructor's official announcement for the exact coverage of your semester's midterm.</p>
{cta("Try the 50-minute midterm", "Simulate the real thing: timed questions, instant marking and the correct answers explained.", M, "Start practising")}''', em="subject")
    pages["/math291/final-subject"] = inner("/math291/final-subject", "Math 291 Final Subject — Maple Topics | Bahaa Ghnimat",
        "Final subject", "Math 291 final subject: a cumulative map of Maple topics — limits, Taylor series, integrals, implicit differentiation, loops and arrays.",
        [("Math291", "/math291"), ("Final subject", "/math291/final-subject")],
        "A cumulative view of everything the course builds towards — from plotting and limits to loops, arrays and symbolic integration.",
        f'''<div class="eyebrow rv">Cumulative topics</div>{lab_cards(M)}
<p class="lead rv" style="margin-top:34px">Always follow your instructor's official announcement for the exact coverage of your semester's final exam.</p>
{cta("Revise everything in one place", "Watch the lab videos again, drill the practice bank and look up any command instantly.", M, "Open the course")}''', em="subject")
    pages["/math291/review"] = inner("/math291/review", "Math 291 Review — Notes, Midterm Review & Command Finder | Bahaa Ghnimat",
        "Review", "Math 291 review material: lab notes (PDF), midterm review, quiz notes and a Command Finder for 52 Maple commands.",
        [("Math291", "/math291"), ("Review", "/math291/review")],
        "Revise faster with downloadable notes, a midterm review and an instant Maple Command Finder.",
        f'''<div class="cgrid">
<a class="card lab rv" href="{OMEGA}#math291-library" target="_blank" rel="noopener"><span class="n">PDF</span><h3>Library</h3><p>Lab 1–4 notes, the midterm review and Quiz 1 notes — open or download.</p><span class="go">OPEN LIBRARY {ARROW}</span></a>
<a class="card lab rv" style="--d:.07s" href="{OMEGA}#math291-commands" target="_blank" rel="noopener"><span class="n">52</span><h3>Command Finder</h3><p>Every Maple command from Labs 1–4 with its form, an example with output and the most common mistakes.</p><span class="go">FIND A COMMAND {ARROW}</span></a>
<a class="card lab rv" style="--d:.14s" href="{M}" target="_blank" rel="noopener"><span class="n">5</span><h3>Video labs</h3><p>Five recorded lab walkthroughs to rewatch before the exam.</p><span class="go">WATCH {ARROW}</span></a></div>
{cta("Everything you need to revise", "All the review material lives on Omega, free for Math 291 students.", M, "Go to Omega")}''', em="Review")
    pages["/math291/test-bank"] = inner("/math291/test-bank", "Math 291 Test Bank — Maple Practice Questions with Answers | Bahaa Ghnimat",
        "Test bank", "Math 291 test bank: 44 Maple practice questions with answers — predict the output, fix the error and write the code — plus a quick quiz.",
        [("Math291", "/math291"), ("Test bank", "/math291/test-bank")],
        "44 practice questions with answers, in the three formats you meet in the lab tests.",
        f'''<div class="cgrid">
<div class="card lab rv"><span class="n">A</span><h3>Predict the output</h3><p>Read a Maple program and write exactly what it prints.</p></div>
<div class="card lab rv" style="--d:.07s"><span class="n">B</span><h3>Fix the error</h3><p>Spot the missing <code>do</code>, the capital <code>I</code> or the forgotten <code>with(student)</code>.</p></div>
<div class="card lab rv" style="--d:.14s"><span class="n">C</span><h3>Write the code</h3><p>Turn a mathematical statement into working Maple commands.</p></div></div>
{cta("Start the practice bank", "Answer, check, learn — plus a quick quiz to test yourself in minutes.", M, "Open the test bank")}''', em="bank")
    return pages

def omega_page():
    return inner("/omega", "Omega — Online University Learning Platform by Bahaa Ghnimat",
        "Omega", "Omega (omegaedu.tech) is the online learning platform founded by Bahaa Ghnimat: video labs, practice questions, Command Finder, PDF library and timed exams for university courses.",
        [("Omega", "/omega")],
        "The online learning platform I founded for university students — clear explanations, structured practice and instant feedback.",
        f'''<div class="omega" style="border-radius:28px;border:1px solid var(--line);padding:clamp(30px,6vw,70px)"><div class="grid" style="display:grid;grid-template-columns:1.1fr .9fr;gap:50px;align-items:center">
<div><div class="eyebrow">Founder &amp; CEO</div><h2 class="title">Why I built <em>Omega</em></h2>
<p class="lead">University courses shouldn't feel like a maze. Omega puts the explanation, the practice and the feedback in one place, so students can learn at their own pace and walk into the exam confident.</p>
<div class="feats"><div class="feat"><b>5 video labs</b>Maple walkthroughs</div><div class="feat"><b>44 practice questions</b>with detailed answers</div><div class="feat"><b>Command Finder</b>52 Maple commands</div><div class="feat"><b>PDF library &amp; exams</b>notes + 50-minute midterm</div></div>
<a class="btn gold" href="{OMEGA}" target="_blank" rel="noopener">Open omegaedu.tech {ARROW}</a></div>
<div class="bigO" aria-hidden="true" style="font-size:clamp(200px,28vw,380px)">Ω</div></div></div>
{lab_cards(OMEGA + "#math291")}''', active="omega", em="Omega")

def not_found():
    return head("Page not found | Bahaa Ghnimat", "Page not found.", "/404", noindex=True) + header("") + '''<main class="err"><div class="wrap"><h1>404</h1><p class="lead" style="margin:0 auto 30px">This page took a derivative and vanished.</p><a class="btn gold" href="/">Back home</a></div></main>''' + footer()

# ------------------------------------------------------------------ run
pages = {"/": home(), "/omega": omega_page()}
pages.update(math_pages())
for url, content in pages.items():
    write("index.html" if url == "/" else url.strip("/") + ".html", content)
write("404.html", not_found())

urls = list(pages.keys())
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for u in urls:
    pr = "1.0" if u == "/" else ("0.9" if u in ("/math291", "/omega") else "0.7")
    sm += f"  <url><loc>{SITE}{u}</loc><lastmod>{LASTMOD}</lastmod><changefreq>monthly</changefreq><priority>{pr}</priority></url>\n"
sm += "</urlset>\n"
write("sitemap.xml", sm)
write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
print("built", len(pages) + 1, "pages")
