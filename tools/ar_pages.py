"""Full Arabic RTL page generators for bahaaghnimat.com (/ar/...)."""
import glob, os
from tools import m291_render as m291

OMEGA = "https://omegaedu.tech/"
ARROW = m291.ARROW
esc = m291.esc

AR_LABS = [
    ("1", "الأساسيات والرسم ثنائي الأبعاد", "قواعد الكتابة الذهبية، evalf و Digits، subs، diff و collect، ورسم plot و polarplot و display."),
    ("2", "النهايات، الجبر والأعداد المركبة", "نهايات limit من الجهتين، factor و simplify، الحل العددي fsolve، piecewise و evalc."),
    ("3", "متسلسلات تايلور، التكامل وريمان", "taylor و expand و convert، التكامل int / Int + value، مجاميع ريمان وإكمال المربع."),
    ("4", "الاشتقاق الضمني، الحلقات والمصفوفات", "implicitdiff، التعويض changevar، حلقات for و while، جمل if، المصفوفات واختبارات الأعداد الأولية."),
]

def ar_lab_cards(link="/ar/math291/test-bank"):
    return '<div class="cgrid">' + "".join(
        f'<a class="card lab rv" style="--d:{i*.07}s" href="{link}?lab={n}"><span class="n">0{n}</span><h3>{t}</h3><p>{d}</p><span class="go">تدرّب على لاب {n} {ARROW}</span></a>'
        for i, (n, t, d) in enumerate(AR_LABS)) + "</div>"

def ar_coverage():
    cards = [
        ("لاب 01", "الأساسيات والرسم ثنائي الأبعاد", ["القواعد الذهبية (:=, *, Pi, I, ; مقابل :)", "evalf و Digits والدقة العددية", "subs و diff و collect و eval", "plot و polarplot و textplot و display"], 1),
        ("لاب 02", "النهايات، الجبر والأعداد المركبة", ["النهايات limit واليمين واليسار right/left", "factor و expand و simplify و numer/denom", "الحل العددي fsolve مع تحديد المجال", "piecewise و evalc(Re/Im/abs)"], 2),
        ("لاب 03", "تايلور، التكامل وريمان", ["taylor و convert(..., polynom)", "التكامل غير المحلول Int ثم value(%)", "leftbox/rightbox و leftsum/rightsum", "completesquare عبر حزمة student"], 3),
        ("لاب 04", "الاشتقاق الضمني والبرمجة", ["implicitdiff والمشتقات العليا x$n", "التكامل بالتعويض changevar والكسور الجزئية", "حلقات for / while وجمل if / elif", "array و eval و nops/op و isprime/rand"], 4),
    ]
    out = []
    for cn, title, bullets, lnum in cards:
        lis = "".join(f"<li>{esc(b)}</li>" for b in bullets)
        out.append(f'<article class="cov-card card rv"><span class="cn">{cn}</span><h3>{esc(title)}</h3><ul>{lis}</ul><div style="margin-top:18px"><a class="btn ghost sm" href="/ar/math291/test-bank?lab={lnum}">حل أسئلة لاب {lnum} {ARROW}</a></div></article>')
    return '<div class="cov-grid">' + "".join(out) + '</div>'

def ar_cta(title, text, href, label, ext=True):
    attrs = ' target="_blank" rel="noopener"' if ext else ''
    return f'<div class="cta-band rv"><h2>{title}</h2><p>{text}</p><a class="btn gold" href="{href}"{attrs}>{label} {ARROW}</a></div>'

def build_all(ctx):
    """ctx provides: ROOT, head, header, footer, inner_ar, socials_html, CERTS, SOCIALS, EMAIL, testimonials_html"""
    head = ctx["head"]
    header = ctx["header"]
    footer = ctx["footer"]
    inner = ctx["inner"]
    ROOT = ctx["ROOT"]
    CERTS = ctx["CERTS"]

    pages = {}

    # ---------------- HOME /ar
    desc = "بهاء غنيمات — مدرّس أقران لمساق الحزم البرمجية الرياضية (Math 291: Maple & Mathematica) في جامعة اليرموك ومؤسس ومدير منصة Omega التعليمية."
    marquee = ["Maple", "Mathematica", "Python", "الرياضيات الحاسوبية", "تدريس الأقران", "الرياضيات المتقطعة", "Omega", "سيمينارات أكاديمية"]
    mq = "".join(f"<span>{m}</span>" for m in marquee) * 2

    certs = []
    for c in CERTS:
        img = f'<img src="{esc(c["img"])}" alt="{esc(c["title"])}" loading="lazy">' if c.get("img") else ""
        certs.append(f'''<article class="cert card rv"><div class="doc">{img}
<div style="display:flex;justify-content:space-between"><span class="ud">{esc(c["issuer"])}</span><span class="k">CERTIFICATE OF COMPLETION</span></div>
<div><h4>{esc(c["title"])}</h4><div class="sm" style="margin-top:6px">Instructor · {esc(c["instructor"])}</div></div>
<div><div class="nm">Bahaa Ghnimat</div><div class="sm">{esc(c["date"])} · {esc(c["hours"])}</div></div></div>
<div class="meta"><b>{esc(c["title"])}</b><span>{esc(c["issuer"])} · {esc(c["date"])}</span></div></article>''')
    certs.append('''<article class="cert card soon rv"><div class="doc"><div><div style="font-family:var(--serif);font-size:54px;color:var(--gold)">+</div>المزيد من الشهادات قريباً</div></div>
<div class="meta"><b>شهادات قادمة</b><span>قيد الإنجاز</span></div></article>''')

    events = sorted(glob.glob(os.path.join(ROOT, "assets/events/*.*")))
    shots = []
    for i in range(3):
        if i < len(events):
            shots.append(f'<figure class="shot rv" data-cursor="عرض"><img src="/assets/events/{os.path.basename(events[i])}" alt="سيمينار أكاديمي لبهاء غنيمات" loading="lazy"></figure>')
        else:
            shots.append('<figure class="shot rv" data-cursor="عرض">صورة فعالية · قريباً</figure>')
    for e in events[3:]:
        shots.append(f'<figure class="shot rv" data-cursor="عرض" style="grid-column:span 4;grid-row:span 2"><img src="/assets/events/{os.path.basename(e)}" alt="سيمينار أكاديمي لبهاء غنيمات" loading="lazy"></figure>')

    dots = "".join(f'<a href="#{i}" aria-label="{l}"><span>{l}</span></a>' for i, l in
                   [("home", "البداية"), ("about", "عني"), ("experience", "الخبرة"), ("lab", "المختبر"), ("omega", "أوميغا"), ("certifications", "الشهادات"), ("seminars", "الفعاليات"), ("github", "GitHub"), ("contact", "تواصل")])

    testim = ctx["testimonials_html"]("ar")

    body = f'''<nav class="dots" aria-label="الأقسام">{dots}</nav>
<main>
<section class="hero" id="home"><canvas id="gl" aria-hidden="true"></canvas>
<h1 class="hero-name" data-hi><span class="n1">بهاء</span><span class="n2">غنيمات</span></h1>
<div class="hero-fig" data-hi><div class="disc"></div><div class="ringline"></div>
<img class="me" src="/assets/bahaa-cutout.webp" width="628" height="958" alt="بهاء غنيمات — مؤسس منصة Omega ومدرّس مساق Math 291" fetchpriority="high">
<span class="sym">∑</span><span class="sym">∫</span><span class="sym">π</span><span class="sym">∞</span></div>
<div class="hero-l"><div class="hello hi" data-hi><i></i> متاح للتعاون والمشاريع</div>
<p class="role hi" data-hi id="role" data-roles='["مدرّس مساعد للحزم البرمجية الرياضية","مؤسس ومدير منصة Omega","شغوف بالرياضيات الحاسوبية","مؤلف دليل مرجعي من 170 صفحة"]'><span class="t">مدرّس مساعد للحزم البرمجية الرياضية</span><span class="caret"></span></p>
<p class="bio hi" data-hi>بشغف كبير بالرياضيات الحاسوبية، أتخصص في تبسيط البرمجيات الرياضية المعقدة (Maple، Mathematica، Python) لطلبة الجامعات عبر التدريس التفاعلي، المراجع المنظمة والندوات الأكاديمية.</p></div>
<div class="hero-r"><div class="badges hi" data-hi><div class="badge"><b>3</b>فصول تدريس</div><div class="badge"><b>100+</b>طالب كل فصل</div></div>
<a class="btn gold hi" data-hi href="#experience">استعرض خبرتي {ARROW}</a>
<a class="btn ghost hi" data-hi href="/ar/cv">السيرة الذاتية CV {ARROW}</a></div>
<div class="scroll-cue" data-hi><span>مرّر</span><i></i></div></section>

<div class="marq" aria-hidden="true"><div class="tr">{mq}</div></div>

<section id="about"><div class="wrap">
<div class="eyebrow rv">01 — نبذة عني</div>
<h2 class="statement stm">أحوّل البرمجيات الرياضية <em>المعقّدة</em> إلى تجربة واضحة وممتعة — أربط بين <em>الرياضيات النظرية</em> ومنطق البرمجة.</h2>
<div class="bento">
<div class="b-text card rv"><p><strong>أنا بهاء غنيمات</strong> — مدرّس أقران في جامعة اليرموك أعمل على تبسيط Maple و Mathematica و Python لطلبة الكليات العلمية.</p>
<p>يقف شغفي على الجسر بين <strong>الرياضيات النظرية</strong> و<strong>منطق البرمجة</strong>: تأليف المراجع، تصميم اختبارات المختبر، تدريس مئات الطلبة، وبناء <strong>منصة Omega</strong> التي تجعل المساقات الجامعية واضحة وتفاعلية.</p></div>
<div class="stat rv"><b data-count="3">0</b><span>فصول كمدرّس أقران أساسي</span></div>
<div class="stat rv"><b data-count="100">0<sup>+</sup></b><span>طالب أتولّى تدريسهم فصلياً</span></div>
<div class="stat rv"><b data-count="170">0</b><span>صفحة في الدليل المرجعي</span></div>
<div class="stat rv"><b data-count="5">0</b><span>شروحات فيديو للابات على Omega</span></div>
<div class="b-chips rv"><span class="chip">Maple</span><span class="chip">Mathematica</span><span class="chip">Python</span><span class="chip">التفاضل والتكامل</span><span class="chip">الجبر الخطي</span><span class="chip">المعادلات التفاضلية</span><span class="chip">الرياضيات المتقطعة</span><span class="chip">التدريس التفاعلي</span></div>
</div></div></section>

<section id="experience" style="background:var(--bg2);border-block:1px solid var(--line)"><div class="wrap">
<div class="eyebrow rv">02 — الخبرة الأكاديمية والريادية</div><h2 class="title st">مدرّس مساق <em>Math 291</em></h2>
<p class="lead rv">الحزم البرمجية الرياضية — كلية العلوم، جامعة اليرموك.</p>
<div class="tl"><div class="fill"></div>
<div class="job"><div class="when">آخر ثلاثة فصول دراسية</div><h3>المدرّس الأقران الأساسي — Math 291</h3><div class="org">جامعة اليرموك · الحزم البرمجية الرياضية (Maple &amp; Mathematica)</div>
<p>على مدار الفصول الثلاثة الماضية، قمت بتدريس أكثر من 100 طالب في كل فصل التطبيقات العملية لـ Maple و Mathematica في التفاضل والتكامل والجبر الخطي والمعادلات التفاضلية.</p>
<ul><li>تأليف دليل مرجعي شامل من 170 صفحة يغطي قواعد الكتابة وكافة الأوامر والتطبيقات الرياضية.</li>
<li>تصميم وتقييم اختبارات مختبر مخصصة (Lab Tests) لقياس كفاءة الطلبة في الحساب الرمزي.</li>
<li>تطوير منهجية تعليم تفاعلية تربط بين المعادلات الرياضية والمنطق البرمجي.</li></ul>
<a class="btn ghost" href="/ar/math291">ادخل مساق Math 291 {ARROW}</a></div>
<div class="job"><div class="when">مستمر</div><h3>المؤسس والمدير التنفيذي — Omega</h3><div class="org">منصة تعليمية جامعية · omegaedu.tech</div>
<p>بناء وإطلاق منصة Omega: فيديوهات لابات، بنك أسئلة محلول، باحث أوامر لـ 52 أمر Maple، مكتبة PDF واختبار ميد 50 دقيقة — كل ما يحتاجه الطالب في مكان واحد.</p>
<a class="btn ghost" href="/ar/omega">استكشف مشروع Omega {ARROW}</a></div>
</div></div></section>

<section id="lab"><div class="wrap">
<div class="eyebrow rv">03 — مختبر الرياضيات التفاعلي</div>
<h2 class="title st">تجربة Maple <em>مباشرة.</em></h2>
<p class="lead rv">جرّب التبديل بين الأوامر الرياضية، عدّل المعاملات أو اسحب المجسم الثلاثي الأبعاد 3D مباشرة من المتصفح.</p>
{m291.mathlab_widget("ar")}
</div></section>

<section id="omega" class="omega"><div class="omega-bg" aria-hidden="true">Omega Ω Omega</div><div class="wrap grid">
<div><div class="eyebrow rv">04 — مشروعي</div><h2 class="title st">منصة Omega — <em>تعلّم أوضح.</em></h2>
<p class="lead rv">Omega هي المنصة التعليمية التي أسستها لأمنح طلبة الجامعات تجربة دراسة واضحة: شروحات مرتبة، تدريب فوري، وبنك أسئلة متكامل في مكان واحد.</p>
<div class="feats rv"><div class="feat"><b>فيديوهات اللابات</b>شرح عملي خطوة بخطوة</div><div class="feat"><b>باحث الأوامر</b>52 أمر Maple بأمثلتها وأخطائها</div><div class="feat"><b>بنك التدريب</b>44 سؤال مختبر + 24 MCQ</div><div class="feat"><b>المكتبة والامتحانات</b>ملفات PDF + ميد 50 دقيقة</div></div>
<div class="ctas rv" style="display:flex;gap:14px;flex-wrap:wrap"><a class="btn gold" href="{OMEGA}" target="_blank" rel="noopener">افتح omegaedu.tech {ARROW}</a><a class="btn ghost" href="/ar/omega">اقرأ دراسة الحالة</a></div></div>
<div class="bigO" aria-hidden="true">Ω</div></div></section>

<section id="certifications"><div class="wrap"><div class="eyebrow rv">05 — الشهادات</div><h2 class="title st">الشهادات <em>المهنية</em></h2>
<p class="lead rv">دورات وشهادات متخصصة تدعم الربط بين الأساس الرياضي النظري والتطبيق العملي.</p></div>
<div class="wrap"><div class="certs">{"".join(certs)}</div></div></section>

<section id="seminars" style="background:var(--bg2);border-block:1px solid var(--line)"><div class="wrap"><div class="eyebrow rv">06 — المجتمع الجامعي</div><h2 class="title st">السيمينارات <em>واللقاءات الأكاديمية</em></h2>
<p class="lead rv">تقديم تطبيقات عملية للبرمجيات الرياضية أمام طلبة التخصصات العلمية في كلية العلوم لبناء بيئة تعلم تشاركية.</p>
<div class="gallery">{"".join(shots)}</div></div></section>

{testim}

<section id="github"><div class="wrap"><div class="eyebrow rv">07 — المصدر المفتوح</div><h2 class="title st">الأكواد <em>والمصادر</em></h2>
<a class="card gh rv" data-cursor="فتح" href="https://github.com/bahaaghnimat/Math-291-Mathematical-Software" target="_blank" rel="noopener"><img class="av" src="/assets/bahaa-cutout.webp" alt="" width="84" height="84">
<div><h3>bahaaghnimat / Math-291-Mathematical-Software</h3><p>ملفات وأكواد تعليمية وتطبيقات لمادة Math 291 (Maple &amp; Mathematica) في جامعة اليرموك.</p><div class="tags"><span class="chip">Maple</span><span class="chip">Mathematica</span><span class="chip">Education</span></div></div>
<span class="btn gold">عرض على GitHub {ARROW}</span></a></div></section>

<section id="contact" class="contact"><div class="wrap"><div class="eyebrow rv" style="justify-content:center">08 — تواصل معي</div>
<h2 class="rv">لنبني <br><a href="{OMEGA}" target="_blank" rel="noopener">شيئاً استثنائياً.</a></h2>
<div class="socials rv">{ctx["socials_html"]()}</div><div class="ctas rv" style="margin-top:34px;display:flex;gap:14px;justify-content:center;flex-wrap:wrap"><a class="btn gold" href="/ar/cv">السيرة الذاتية CV {ARROW}</a><a class="btn ghost" href="/Bahaa-Ghnimat-CV.pdf" download>تحميل PDF السيرة</a></div></div><div class="giant" aria-hidden="true">Bahaa <em>Ghnimat</em></div></section>
</main>'''
    pages["/ar"] = head("بهاء غنيمات | مؤسس منصة Omega ومدرّس مساق Math 291", desc, "/ar", lang="ar", alt_path="/") + header("home", lang="ar", alt_href="/") + body + footer('<script src="/assets/lab.js?v=10"></script>', lang="ar")

    # ---------------- OMEGA AR
    pages["/ar/omega"] = inner("/ar/omega", "منصة Omega التعليمية — دراسة الحالة | بهاء غنيمات",
        "دراسة حالة Omega", "تفاصيل بناء منصة Omega التعليمية (omegaedu.tech) التي أسسها بهاء غنيمات: 5 فيديوهات لاب، 44 سؤال تدريبي، باحث 52 أمر Maple ومكتبة PDF.",
        [("Omega", "/ar/omega")],
        "كيف صممت وبنيت منصة تعليمية جامعية سريعة تجمع الشرح، باحث الأوامر، بنك التدريب، ومحاكاة الامتحانات.",
        f'''{m291.omega_case_study("ar")}
<div class="eyebrow rv">مسار مساق Math 291 داخل المنصة</div>
{ar_lab_cards("/ar/math291/test-bank")}''', active="omega", em="Omega", med_h1=True)

    # ---------------- CV AR
    pages["/ar/cv"] = inner("/ar/cv", "السيرة الذاتية — بهاء غنيمات | مؤسس ومدير Omega",
        "السيرة الذاتية", "السيرة الذاتية التنفيذية والأكاديمية لبهاء غنيمات — مؤسس منصة Omega ومدرّس أقران لمساق Math 291 في جامعة اليرموك.",
        [("السيرة الذاتية", "/ar/cv")],
        "مؤسس ومدير Omega التنفيذي · مدرّس أقران مساق الحزم البرمجية الرياضية (Math 291) بجامعة اليرموك.",
        m291.cv_sheet("ar", CERTS, ctx["SOCIALS"], ctx["EMAIL"]), active="cv", em="الذاتية", med_h1=True)

    # ---------------- MATH 291 AR
    M = OMEGA + "#math291"
    MJS = '<script src="/assets/math291.js?v=10"></script>'
    metrics = '''<div class="m291-metrics rv">
      <div class="mm"><b>5</b><span>فيديوهات شرح للابات</span></div>
      <div class="mm"><b>44</b><span>سؤال مختبر محلول</span></div>
      <div class="mm"><b>24</b><span>سؤال اختيار من متعدد</span></div>
      <div class="mm"><b>52</b><span>أمر Maple بالأمثلة</span></div>
      <div class="mm"><b>6</b><span>ملفات PDF (66 صفحة)</span></div>
    </div>'''
    sub_ar = [
        ("مادة الميد", "/ar/math291/midterm-subject", "خريطة مهارات امتحان المنتصف والفيديوهات التوضيحية."),
        ("مادة الفاينال", "/ar/math291/final-subject", "نظرة شاملة لكل مواضيع المساق حتى النهاية."),
        ("المراجعة والمكتبة", "/ar/math291/review", "6 ملفات PDF قابلة للتحميل + باحث الأوامر الفوري."),
        ("بنك الأسئلة", "/ar/math291/test-bank", "44 سؤال مختبر تفاعلي + 24 سؤال MCQ مع التقييم."),
        ("باحث الأوامر", "/ar/math291/maple-commands", "جميع أوامر Maple الـ 52 مع الصيغ والأخطاء الشائعة."),
    ]
    hub_cards = "".join(
        f'<a class="card lab rv" style="--d:{i*.07}s" href="{u}"><span class="n">0{i+1}</span><h3>{n}</h3><p>{d}</p><span class="go">افتح القسم {ARROW}</span></a>'
        for i, (n, u, d) in enumerate(sub_ar))

    pages["/ar/math291"] = inner("/ar/math291", "مساق Math 291 — الحزم البرمجية الرياضية (Maple) | بهاء غنيمات",
        "مساق Math 291", "مساق الحزم البرمجية الرياضية Math 291 بجامعة اليرموك: فيديوهات اللابات، بنك الأسئلة، باحث 52 أمر Maple ومكتبة ملفات PDF.",
        [("Math 291", "/ar/math291")],
        "الحزم البرمجية الرياضية في جامعة اليرموك — شروحات فيديو، باحث أوامر وبنك أسئلة متكامل لـ Maple.",
        f'''{metrics}
<div class="eyebrow rv">أقسام المساق</div><div class="cgrid">{hub_cards}</div>
<div class="eyebrow rv" style="margin-top:90px">تسلسل اللابات الأربعة</div>{ar_lab_cards("/ar/math291/test-bank")}
<div class="eyebrow rv" style="margin-top:90px">فيديوهات الشرح</div>{m291.video_cards("ar")}
{ar_cta("جرّب امتحان الميد 50 دقيقة على Omega", "اختبر جاهزيتك تحت توقيت الامتحان الحقيقي وتابع تقدمك على منصة Omega.", M, "افتح Omega")}''', em="291", extra_js=MJS)

    pages["/ar/math291/midterm-subject"] = inner("/ar/math291/midterm-subject", "مادة الميد Math 291 — مواضيع Maple | بهاء غنيمات",
        "مادة الميد", "مادة امتحان المنتصف في مساق Math 291: المواضيع واللابات المطلوبة وفيديوهات الشرح لبهاء غنيمات.",
        [("Math 291", "/ar/math291"), ("مادة الميد", "/ar/math291/midterm-subject")],
        "المهارات الأساسية في Maple المطلوبة لامتحان المختبر مع شروحات الفيديو.",
        f'''<div class="eyebrow rv">توزيع مواضيع الميد</div>{ar_coverage()}
<div class="eyebrow rv" style="margin-top:90px">فيديوهات شرح اللابات</div>{m291.video_cards("ar")}
<p class="lead rv" style="margin-top:34px">التزم دائماً بإعلان مدرّس المساق الرسمي حول حدود مادة الامتحان لكل فصل.</p>
{ar_cta("جاهز للتدريب العملي؟", "انتقل لبنك الأسئلة التفاعلي وتدرّب على الـ 44 سؤال واختبار الـ MCQ مباشرة هنا.", "/ar/math291/test-bank", "افتح بنك الأسئلة", ext=False)}''', em="الميد", med_h1=True, extra_js=MJS)

    pages["/ar/math291/final-subject"] = inner("/ar/math291/final-subject", "مادة الفاينال Math 291 — الخريطة الكاملة | بهاء غنيمات",
        "مادة الفاينال", "مادة الفاينال الشاملة لمساق Math 291: النهايات، متسلسلات تايلور، التكامل، الاشتقاق الضمني والحلقات والمصفوفات.",
        [("Math 291", "/ar/math291"), ("مادة الفاينال", "/ar/math291/final-subject")],
        "نظرة تراكمية لكل مهارات Maple من الأساسيات وحتى الحلقات والمصفوفات والتكامل بالتعويض.",
        f'''<div class="eyebrow rv">مصفوفة المواضيع التراكمية</div>{ar_coverage()}
<div class="eyebrow rv" style="margin-top:90px">كافة فيديوهات المساق</div>{m291.video_cards("ar")}
<p class="lead rv" style="margin-top:34px">يرجى متابعة إعلانات مدرّس الشعبة لتفاصيل التغطية الفصلية المعتمدة.</p>
{ar_cta("راجع الأوامر والأخطاء الشائعة", "تصفح باحث الـ 52 أمر أو اقرأ دليل أشهر 11 خطأ يقع فيها الطلاب.", "/ar/math291/maple-commands", "افتح باحث الأوامر", ext=False)}''', em="الفاينال", med_h1=True, extra_js=MJS)

    pages["/ar/math291/review"] = inner("/ar/math291/review", "المراجعة ومكتبة PDF — Math 291 | بهاء غنيمات",
        "المراجعة والمكتبة", "مكتبة ملفات Math 291 (PDF للابات 1–4 ومراجعة الميد والملاحظات بخط اليد) مع باحث أوامر Maple المباشر.",
        [("Math 291", "/ar/math291"), ("المراجعة", "/ar/math291/review")],
        "حمّل أو تصفح كتيّبات المساق الستة، وابحث عن أي أمر Maple خلال ثوانٍ.",
        f'''<div class="eyebrow rv">مكتبة ملفات PDF (6 ملفات)</div>{m291.library_grid("ar")}
<div class="eyebrow rv" style="margin-top:90px">باحث أوامر Maple السريع (52 أمر)</div>
<p class="lead rv">اضغط على أي أمر لعرض الصيغ والأمثلة والناتج والأخطاء الشائعة.</p>
{m291.command_finder("ar", compact=True)}
<div class="eyebrow rv" style="margin-top:90px">شروحات اللابات المصورة</div>{m291.video_cards("ar")}''', em="والمكتبة", med_h1=True, extra_js=MJS)

    pages["/ar/math291/maple-commands"] = inner("/ar/math291/maple-commands", "باحث أوامر Maple — 52 أمر مشروح بالأمثلة | بهاء غنيمات",
        "باحث الأوامر", "مرجع تفاعلي لـ 52 أمر من أوامر Maple في مساق Math 291: الصيغة، المثال والناتج، الحزم المطلوبة والأخطاء الشائعة.",
        [("Math 291", "/ar/math291"), ("باحث الأوامر", "/ar/math291/maple-commands")],
        "كل أوامر اللابات 1 إلى 4 مع الصيغ، أمثلة مع ناتجها الفعلي، وتحذيرات الأخطاء المتكررة.",
        f'''{m291.command_finder("ar", compact=False)}
{ar_cta("اختبر نفسك بالأكواد", "انتقل إلى بنك الأسئلة لحل أسئلة تتبع الناتج واكتشاف الأخطاء.", "/ar/math291/test-bank", "افتح بنك الأسئلة", ext=False)}''', em="الأوامر", med_h1=True, extra_js=MJS)

    pages["/ar/math291/test-bank"] = inner("/ar/math291/test-bank", "بنك أسئلة Math 291 — 44 سؤال مختبر و24 MCQ | بهاء غنيمات",
        "بنك الأسئلة", "بنك أسئلة Math 291 التفاعلي: 44 سؤال مختبر بالحل والشرح + اختبار سريع من 24 سؤال اختيار من متعدد مع حساب النتيجة.",
        [("Math 291", "/ar/math291"), ("بنك الأسئلة", "/ar/math291/test-bank")],
        "44 سؤال امتحاني بالأنواع الثلاثة + اختبار سريع من 24 سؤال بتصحيح فوري وحفظ للتقدم.",
        f'''{m291.test_bank_app("ar")}
{ar_cta("جرّب امتحان الميد الكامل (50 دقيقة)", "هل تريد تجربة أجواء الامتحان المؤقت مع حساب النقاط؟ افتح المساق على Omega.", M, "ابدأ الامتحان على Omega")}''', em="الأسئلة", med_h1=True, extra_js=MJS)

    # ---------------- BLOG AR
    pages["/ar/blog"] = inner("/ar/blog", "المدونة والملاحظات — رياضيات وتطوير Omega | بهاء غنيمات",
        "المدونة", "مقالات لبهاء غنيمات حول أشهر أخطاء Maple في الامتحانات وقصة تحويل 170 صفحة مراجع إلى منصة Omega التعليمية.",
        [("المدونة", "/ar/blog")],
        "خلاصة تجربة تدريس أكثر من 300 طالب جامعي وبناء منصة تعليمية متكاملة من الصفر.",
        f'''<div class="blog-grid">
  <article class="bpost card rv">
    <div class="bmeta"><span>Maple · Math 291</span><span>·</span><span>8 دقائق قراءة</span></div>
    <h2>أشهر 11 خطأ في Maple وكيف تتفاداها بالامتحان</h2>
    <p>ليش بتضيع علامات سهلة بالمختبر: نسيان <code>with(plots)</code>، حرف <code>i</code> صغير، الإسناد بـ <code>=</code> بدل <code>:=</code>، ونقص <code>do</code> — مباشرة من بنك الأسئلة.</p>
    <a class="go" href="/ar/blog/common-maple-mistakes">اقرأ المقال {ARROW}</a>
  </article>
  <article class="bpost card rv" style="--d:.08s">
    <div class="bmeta"><span>قصة التأسيس · EdTech</span><span>·</span><span>5 دقائق قراءة</span></div>
    <h2>من 170 صفحة مراجع إلى إطلاق منصة Omega</h2>
    <p>كيف تحوّلت خبرة تدريس مساق Math 291 لثلاثة فصول في جامعة اليرموك إلى منصة تعليمية تفاعلية لطلبة الجامعات.</p>
    <a class="go" href="/ar/blog/from-manual-to-omega">اقرأ المقال {ARROW}</a>
  </article>
</div>''', active="blog", em="المدونة", med_h1=True)

    pages["/ar/blog/common-maple-mistakes"] = inner("/ar/blog/common-maple-mistakes",
        "أشهر 11 خطأ في Maple (Math 291) وتصحيحها | بهاء غنيمات",
        "أشهر أخطاء Maple",
        "تجنب الـ 11 خطأ الأكثر تكراراً في امتحانات Maple لمساق Math 291 مع أمثلة الكود الخاطئ وتصحيحه.",
        [("المدونة", "/ar/blog"), ("أشهر أخطاء Maple", "/ar/blog/common-maple-mistakes")],
        "دليل عملي مصحّح مأخوذ مباشرة من بنك الأسئلة وأسئلة المختبرات في جامعة اليرموك.",
        f'''{m291.blog_mistakes_article("ar")}
{ar_cta("تقدر تكتشف كل الأخطاء بنفسك؟", "انتقل مباشرة لقسم اكتشف الخطأ في بنك الأسئلة واختبر تركيزك.", "/ar/math291/test-bank?type=err", "تدرّب على الـ 11 سؤال", ext=False)}''',
        active="blog", em="Maple", med_h1=True, extra_js=MJS)

    pages["/ar/blog/from-manual-to-omega"] = inner("/ar/blog/from-manual-to-omega",
        "من 170 صفحة إلى إطلاق منصة Omega | بهاء غنيمات",
        "من الدليل إلى Omega",
        "كيف أدى تدريس أكثر من 300 طالب في جامعة اليرموك إلى تأليف دليل من 170 صفحة وبناء منصة Omega التعليمية.",
        [("المدونة", "/ar/blog"), ("إلى Omega", "/ar/blog/from-manual-to-omega")],
        "لماذا يجد الطالب المساقات البرمجية الرياضية صعبة في البداية — وكيف صُممت منصة omegaedu.tech.",
        f'''<article class="essay rv">
  <p>عندما يفتح الطالب برنامجاً مثل <strong>Maple</strong> أو <strong>Mathematica</strong> أول مرة في مختبر الجامعة، نادراً ما تكون الصعوبة في فهم الرياضيات نفسها — بل في الفجوة الدقيقة بين <strong>الرمز الرياضي على الورق</strong> و<strong>صرامة كتابته البرمجية على الشاشة</strong>.</p>
  <blockquote>الطالب ما بستصعب الفكرة إذا انشرحت بوضوح وترتيب — الصعوبة بتيجي لما كل المصادر تفترض إنه عارف البداية مسبقاً.</blockquote>
  <h2>01 · تدريس +100 طالب كل فصل</h2>
  <p>خلال عملي كمدرّس أقران أساسي لمساق <strong>Math 291</strong> في جامعة اليرموك على مدار ثلاثة فصول دراسية، لمست نفس الأسئلة المتكررة قبل كل اختبار مختبر. فبدأت بتوثيق كل قاعدة ذهبية، كل مثال مع ناتجه، وكل فخ امتحاني خطوة بخطوة.</p>
  <p>ومع الوقت، تكوّن من هذه الملاحظات <strong>دليل مرجعي من 170 صفحة</strong> يغطي الجبر الرمزي والرسم ثنائي الأبعاد ومتسلسلات تايلور ومجاميع ريمان والحلقات والمصفوفات.</p>
  <h2>02 · تحويل الورق إلى منصة تفاعلية</h2>
  <p>الملفات تساعد، لكن الطالب ليلة الامتحان يحتاج البحث الفوري عن الأمر، والتأكد من ناتج كوده، وتجربة امتحان يحاكي وقت المختبر. ومن هنا وُلدت منصة <strong>Omega</strong> (<a href="{OMEGA}" target="_blank" rel="noopener" style="color:var(--gold)">omegaedu.tech</a>): فيديوهات مرتبة، باحث لـ 52 أمر، بنك أسئلة محلول، ومكتبة ملفات في مكان واحد.</p>
  <h2>03 · مبدأ البناء</h2>
  <p>كل صفحة في Omega وهنا في موقعي تتبع نفس القاعدة: سرعة فائقة، وضوح رياضي، وتطبيق مباشر يمكّن الطالب من دخول الامتحان بثقة حقيقية.</p>
</article>
{ar_cta("اطّلع على دراسة حالة Omega", "شاهد تفاصيل المنصة ولقطات الشاشة والحلول الهندسية.", "/ar/omega", "دراسة حالة Omega", ext=False)}''',
        active="blog", em="Omega", med_h1=True)

    return pages
