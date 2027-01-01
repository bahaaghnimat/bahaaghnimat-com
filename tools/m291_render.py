"""Bilingual (EN/AR) server-side renderer for Math 291, Maple Command Finder, Library, Videos, and Blog."""
import html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = json.load(open(os.path.join(ROOT, "tools", "maple_data.json"), encoding="utf-8"))

ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 17 17 7M8 7h9v9"/></svg>'
COPY_ICO = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/></svg>'
PLAY_ICO = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M8 5v14l11-7z"/></svg>'

def esc(s):
    return html.escape(str(s), quote=True)

def pick(v, lang):
    if isinstance(v, list) and len(v) == 2 and all(isinstance(x, str) for x in v):
        return v[0] if lang == "ar" else v[1]
    return v

KW_RE = re.compile(
    r'(#[^\n]*)|("(?:[^"\\]|\\.)*")|'
    r'\b(with|for|from|to|by|do|end|if|then|elif|else|fi|while|proc|local|return|and|or|not|in)\b|'
    r'\b(plot|display|polarplot|implicitplot|textplot|plot3d|limit|diff|implicitdiff|int|Int|Sum|sum|taylor|subs|eval|evalf|evalc|fsolve|solve|factor|expand|simplify|collect|convert|numer|denom|piecewise|abs|sin|cos|tan|exp|ln|sqrt|Pi|Digits|array|matrix|vector|isprime|nextprime|rand|lprint|print|nops|op|leftbox|rightbox|leftsum|rightsum|completesquare|changevar|value|infinity|I)\b|'
    r'(:=|\.\.)',
    re.M
)

def hl_maple(code):
    """Lightweight Maple syntax highlighter outputting safe spans."""
    out = []
    pos = 0
    for m in KW_RE.finditer(code):
        if m.start() > pos:
            out.append(esc(code[pos:m.start()]))
        tok = m.group(0)
        if m.group(1):
            cls = "tk-c"
        elif m.group(2):
            cls = "tk-s"
        elif m.group(3):
            cls = "tk-k"
        elif m.group(4):
            cls = "tk-f"
        else:
            cls = "tk-o"
        out.append(f'<span class="{cls}">{esc(tok)}</span>')
        pos = m.end()
    if pos < len(code):
        out.append(esc(code[pos:]))
    return "".join(out)

def code_block(code, label="", lang="en", copy_btn=True):
    if not code or not code.strip():
        return ""
    cp_lbl = "نسخ" if lang == "ar" else "Copy"
    btn = f'<button class="cp-btn" type="button" data-copy="{esc(code)}" aria-label="{cp_lbl}">{COPY_ICO}<span>{cp_lbl}</span></button>' if copy_btn else ""
    hdr = f'<div class="mcode-h"><span>{esc(label)}</span>{btn}</div>' if (label or copy_btn) else ""
    return f'<div class="mcode" dir="ltr">{hdr}<pre><code>{hl_maple(code)}</code></pre></div>'

def video_cards(lang="en", lab_indices=None):
    ar = lang == "ar"
    items = []
    for idx, lab in enumerate(DATA["labs"], 1):
        if lab_indices and idx not in lab_indices:
            continue
        title = lab["ar"] if ar else lab["en"]
        vids = lab.get("v", [])
        for part, vid in enumerate(vids, 1):
            part_txt = (f" · الجزء {part}" if ar else f" · Part {part}") if len(vids) > 1 else ""
            lbl = (f"لاب {idx}{part_txt}" if ar else f"Lab {idx}{part_txt}")
            watch = "شاهد الشرح" if ar else "Watch walkthrough"
            thumb = f"https://i.ytimg.com/vi/{esc(vid)}/hqdefault.jpg"
            items.append(f'''<article class="vcard card rv" data-yt="{esc(vid)}" data-title="{esc(title)}">
  <div class="vthumb">
    <img src="{thumb}" alt="{esc(title)}" loading="lazy" decoding="async">
    <button class="vplay" type="button" aria-label="{esc(watch)}: {esc(title)}">{PLAY_ICO}</button>
    <span class="vtag">{esc(lbl)}</span>
  </div>
  <div class="vmeta"><h3>{esc(title)}</h3><span class="vgo">{esc(watch)} {ARROW}</span></div>
</article>''')
    return '<div class="vgrid">' + "".join(items) + '</div>'

def library_grid(lang="en"):
    ar = lang == "ar"
    open_t = "فتح PDF" if ar else "Open PDF"
    dl_t = "تحميل" if ar else "Download"
    pg_t = "صفحة" if ar else "pages"
    cards = []
    for it in DATA["library"]:
        tag = pick(it["tag"], lang)
        title = pick(it["t"], lang)
        desc = pick(it["d"], lang)
        href = "/" + it["f"]
        img = "/" + it["img"]
        cards.append(f'''<article class="lib-card card rv">
  <a class="lib-cov" href="{esc(href)}" target="_blank" rel="noopener">
    <img src="{esc(img)}" alt="{esc(title)}" loading="lazy" decoding="async">
    <span class="lib-tag">{esc(tag)}</span>
    <span class="lib-meta">{it["pg"]} {pg_t} · {esc(it["sz"])}</span>
  </a>
  <div class="lib-body">
    <h3>{esc(title)}</h3>
    <p>{esc(desc)}</p>
    <div class="lib-acts">
      <a class="btn gold sm" href="{esc(href)}" target="_blank" rel="noopener">{open_t} {ARROW}</a>
      <a class="btn ghost sm" href="{esc(href)}" download>{dl_t}</a>
    </div>
  </div>
</article>''')
    return '<div class="lib-grid">' + "".join(cards) + '</div>'

def command_finder(lang="en", compact=False):
    ar = lang == "ar"
    ph = "ابحث عن أمر أو كلمة مفتاحية... (مثل plot, limit, :=, تكامل)" if ar else "Search any Maple command or keyword... (e.g. plot, limit, :=, taylor)"
    all_lbl = f"الكل ({len(DATA['cmds'])})" if ar else f"All ({len(DATA['cmds'])})"
    pkgs = ["plots", "student"]
    pills = [f'<button class="fpill act" type="button" data-lab="all">{all_lbl}</button>']
    for i in range(1, 5):
        cnt = sum(1 for c in DATA["cmds"] if c["l"] == i)
        pills.append(f'<button class="fpill" type="button" data-lab="{i}">{"لاب" if ar else "Lab"} {i} ({cnt})</button>')
    for p in pkgs:
        cnt = sum(1 for c in DATA["cmds"] if c["p"] == p)
        pills.append(f'<button class="fpill" type="button" data-pkg="{p}">with({p}) ({cnt})</button>')

    cards = []
    for idx, c in enumerate(DATA["cmds"]):
        desc = pick(c["d"], lang)
        lab_lbl = f"{'لاب' if ar else 'Lab'} {c['l']}"
        pkg_html = f'<span class="cpkg">with({esc(c["p"])});</span>' if c["p"] else ""
        forms_html = ""
        if c.get("f"):
            fl = "الصيغ (Syntax Forms)" if ar else "Syntax Forms"
            rows = []
            for frm in c["f"]:
                rows.append(f'<div class="cf-row"><code dir="ltr">{hl_maple(frm[0])}</code><span>{esc(frm[1] if ar else frm[2])}</span></div>')
            forms_html = f'<div class="csec"><h5>{fl}</h5>{"".join(rows)}</div>'

        ex_html = ""
        if c.get("e") and (c["e"][0] or c["e"][1]):
            el = "مثال وناتج" if ar else "Example & Output"
            in_code, out_code = c["e"][0], c["e"][1]
            ex_note = (c["e"][2] if ar else c["e"][3]) if len(c["e"]) > 3 else ""
            blocks = code_block(pick(in_code, lang), "Maple Input" if not ar else "الإدخال", lang)
            if isinstance(out_code, list):
                out_txt = pick(out_code, lang)
                if out_txt:
                    lbl = "الناتج" if ar else "Result"
                    blocks += f'<div class="qnote"><b>{lbl}:</b> {esc(out_txt)}</div>'
            elif out_code:
                blocks += code_block(out_code, "Output" if not ar else "الناتج", lang, copy_btn=False)
            note_p = f'<p class="cnote">{esc(ex_note)}</p>' if ex_note else ""
            ex_html = f'<div class="csec"><h5>{el}</h5>{blocks}{note_p}</div>'

        mis_html = ""
        if c.get("m"):
            ml = "أخطاء شائعة وتصحيحها" if ar else "Common Mistakes"
            mrows = []
            for m in c["m"]:
                w_lbl = "خطأ" if ar else "Wrong"
                r_lbl = "صح" if ar else "Fix"
                why = m[2] if ar else m[3]
                mrows.append(f'''<div class="cmis">
  <div class="cmis-pair" dir="ltr">
    <div class="cmis-w"><span>{w_lbl}</span><code>{esc(m[0])}</code></div>
    <div class="cmis-r"><span>{r_lbl}</span><code>{hl_maple(m[1])}</code></div>
  </div>
  <p>{esc(why)}</p>
</div>''')
            mis_html = f'<div class="csec"><h5>{ml}</h5>{"".join(mrows)}</div>'

        search_blob = f"{c['n']} {c['p']} {c.get('k','')} {c['d'][0]} {c['d'][1]}".lower()
        hidden_cls = " is-extra" if (compact and idx >= 12) else ""
        cards.append(f'''<article class="cmd-card card{hidden_cls}" data-lab="{c['l']}" data-pkg="{esc(c['p'])}" data-q="{esc(search_blob)}">
  <button class="cmd-head" type="button" aria-expanded="false">
    <div class="cmd-title"><code dir="ltr">{esc(c["n"])}</code>{pkg_html}</div>
    <span class="cmd-lab">{esc(lab_lbl)}</span>
  </button>
  <p class="cmd-desc">{esc(desc)}</p>
  <div class="cmd-body">{forms_html}{ex_html}{mis_html}</div>
</article>''')

    count_tpl = "يعرض <b>{n}</b> أمر" if ar else "Showing <b>{n}</b> commands"
    empty_txt = "ما لقينا أمر مطابق — جرّب كلمة أخرى مثل plot أو diff أو limit." if ar else "No matching command found — try plot, diff, limit, or :=."
    more_btn = ""
    if compact:
        more_lbl = f"عرض جميع الـ {len(DATA['cmds'])} أمر هنا" if ar else f"Expand all {len(DATA['cmds'])} commands"
        all_link = "/ar/math291/maple-commands" if ar else "/math291/maple-commands"
        full_lbl = "فتح صفحة الباحث الكاملة" if ar else "Open full Command Finder page"
        more_btn = f'''<div class="cf-more">
  <button class="btn ghost" type="button" data-expand-cmds>{more_lbl}</button>
  <a class="btn gold" href="{all_link}">{full_lbl} {ARROW}</a>
</div>'''

    return f'''<div class="cmd-finder" data-cmd-finder data-compact="{1 if compact else 0}">
  <div class="cf-bar">
    <div class="cf-search">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>
      <input type="search" placeholder="{esc(ph)}" aria-label="{esc(ph)}" data-cmd-input>
    </div>
    <div class="cf-count" data-cmd-count>{count_tpl.format(n=len(DATA['cmds']))}</div>
  </div>
  <div class="cf-pills" role="group" aria-label="Filter commands">{"".join(pills)}</div>
  <div class="cmd-grid" data-cmd-grid>{"".join(cards)}</div>
  <p class="cf-empty" data-cmd-empty hidden>{empty_txt}</p>
  {more_btn}
</div>'''

def test_bank_app(lang="en"):
    ar = lang == "ar"
    total_q = sum(len(l["q"]) for l in DATA["labs"])
    total_mcq = len(DATA["bank"])
    t_lab_btn = f"بنك الأسئلة الكامل ({total_q})" if ar else f"Lab Question Bank ({total_q})"
    t_mcq_btn = f"اختبار سريع MCQ ({total_mcq})" if ar else f"Quick MCQ Quiz ({total_mcq})"

    kind_labels = {
        "out": ("توقّع الناتج" if ar else "Predict output"),
        "err": ("اكتشف الخطأ" if ar else "Fix the error"),
        "code": ("اكتب الكود" if ar else "Write the code"),
    }
    kind_counts = {k: sum(1 for l in DATA["labs"] for q in l["q"] if q[0] == k) for k in ("out", "err", "code")}

    lab_pills = [f'<button class="fpill act" type="button" data-qlab="all">{"كل اللابات" if ar else "All Labs"} ({total_q})</button>']
    for i, l in enumerate(DATA["labs"], 1):
        lab_pills.append(f'<button class="fpill" type="button" data-qlab="{i}">{"لاب" if ar else "Lab"} {i} ({len(l["q"])})</button>')

    kind_pills = [f'<button class="fpill act" type="button" data-qkind="all">{"كل الأنواع" if ar else "All Formats"}</button>']
    for k in ("out", "err", "code"):
        kind_pills.append(f'<button class="fpill" type="button" data-qkind="{k}">{kind_labels[k]} ({kind_counts[k]})</button>')

    q_cards = []
    q_num = 0
    for li, lab in enumerate(DATA["labs"], 1):
        for qi, q in enumerate(lab["q"], 1):
            q_num += 1
            kind, prompt_pair, given_code, ans_code, note_pair = q
            qid = f"L{li}Q{qi}"
            prompt = prompt_pair[0] if ar else prompt_pair[1]
            note = note_pair[0] if ar else note_pair[1]
            k_lbl = kind_labels[kind]
            rev_lbl = "أظهر الحل والشرح" if ar else "Reveal solution"
            hide_lbl = "إخفاء الحل" if ar else "Hide solution"
            mast_lbl = "أُتقن ✓" if ar else "Mastered ✓"
            given_html = code_block(given_code, "Maple Code" if not ar else "الكود المعطى", lang) if given_code else ""
            ans_title = {
                "out": ("الناتج المتوقع" if ar else "Expected output"),
                "err": ("التصحيح الصحيح" if ar else "Corrected Maple code"),
                "code": ("الحل البرمجي" if ar else "Solution code"),
            }[kind]
            ans_code_html = code_block(ans_code, ans_title, lang) if ans_code else ""
            note_html = f'<p class="qnote"><strong>{"الشرح" if ar else "Note"}:</strong> {esc(note)}</p>' if note else ""
            q_cards.append(f'''<article class="qcard card" data-qid="{qid}" data-lab="{li}" data-kind="{kind}">
  <div class="qtop">
    <div class="qbadges"><span class="qn">#{q_num:02d}</span><span class="qlab">{"لاب" if ar else "Lab"} {li}</span><span class="qkind k-{kind}">{esc(k_lbl)}</span></div>
    <button class="qmaster" type="button" data-master="{qid}" aria-pressed="false">{mast_lbl}</button>
  </div>
  <h3 class="qprompt">{esc(prompt)}</h3>
  {given_html}
  <div class="qactions">
    <button class="btn ghost sm" type="button" data-reveal data-show="{esc(rev_lbl)}" data-hide="{esc(hide_lbl)}">{rev_lbl}</button>
  </div>
  <div class="qans" hidden>{ans_code_html}{note_html}</div>
</article>''')

    # 24 MCQs
    mcq_cards = []
    letters = ["A", "B", "C", "D"]
    for idx, m in enumerate(DATA["bank"], 1):
        prompt = pick(m["q"], lang)
        code = m.get("c", "")
        ans_i = m["a"]
        why = pick(m["w"], lang)
        c_html = code_block(code, "Maple" if not ar else "كود Maple", lang) if code else ""
        opts = []
        for oi, opt in enumerate(m["o"]):
            otxt = pick(opt, lang)
            is_dir_ltr = isinstance(opt, str) or all(ord(ch) < 128 for ch in otxt)
            odir = ' dir="ltr"' if is_dir_ltr else ""
            opts.append(f'<button class="mopt" type="button" data-oi="{oi}"><span class="ml">{letters[oi]}</span><span class="mt"{odir}>{esc(otxt)}</span></button>')
        mcq_cards.append(f'''<article class="mcard card" data-mi="{idx-1}" data-ans="{ans_i}">
  <div class="mtop"><span class="qn">Q{idx:02d}</span><span class="mstat"></span></div>
  <h3 class="qprompt">{esc(prompt)}</h3>
  {c_html}
  <div class="mopts">{"".join(opts)}</div>
  <div class="mwhy" hidden><b>{"التوضيح" if ar else "Why"}:</b> {esc(why)}</div>
</article>''')

    prog_lbl = "الإتقان" if ar else "Mastered"
    rev_all = "كشف الكل" if ar else "Reveal all"
    hide_all = "إخفاء الكل" if ar else "Hide all"
    reset_lbl = "تصفير التقدم" if ar else "Reset"
    score_lbl = "النتيجة" if ar else "Score"
    streak_lbl = "سلسلة" if ar else "Streak"
    ansd_lbl = "المجاب عنها" if ar else "Answered"
    shuf_lbl = "ترتيب عشوائي" if ar else "Shuffle questions"
    reset_q = "إعادة الاختبار" if ar else "Restart quiz"

    return f'''<div class="tb-app" data-tb-app>
  <div class="tb-tabs" role="tablist">
    <button class="tb-tab act" type="button" role="tab" aria-selected="true" data-tab="bank">{t_lab_btn}</button>
    <button class="tb-tab" type="button" role="tab" aria-selected="false" data-tab="quiz">{t_mcq_btn}</button>
  </div>

  <div class="tb-pane act" data-pane="bank">
    <div class="tb-prog">
      <div class="tb-prog-row"><span>{prog_lbl}: <b data-mcount>0</b> / {total_q}</span><span data-vis-count>{total_q} {"سؤال ظاهر" if ar else "questions shown"}</span></div>
      <div class="tb-pbar"><i data-mpbar></i></div>
    </div>
    <div class="tb-controls">
      <div class="cf-pills">{"".join(lab_pills)}</div>
      <div class="cf-pills">{"".join(kind_pills)}</div>
      <div class="tb-acts">
        <button class="btn ghost sm" type="button" data-reveal-all>{rev_all}</button>
        <button class="btn ghost sm" type="button" data-hide-all>{hide_all}</button>
        <button class="btn ghost sm" type="button" data-reset-master>{reset_lbl}</button>
      </div>
    </div>
    <div class="qlist" data-qlist>{"".join(q_cards)}</div>
  </div>

  <div class="tb-pane" data-pane="quiz" hidden>
    <div class="mcq-hud">
      <div class="mh-stat"><span>{score_lbl}</span><b data-qscore>0</b></div>
      <div class="mh-stat"><span>{ansd_lbl}</span><b><i data-qdone>0</i> / {total_mcq}</b></div>
      <div class="mh-stat"><span>{streak_lbl}</span><b data-qstreak>0 🔥</b></div>
      <div class="mh-btns">
        <button class="btn ghost sm" type="button" data-qshuffle>{shuf_lbl}</button>
        <button class="btn ghost sm" type="button" data-qreset>{reset_q}</button>
      </div>
    </div>
    <div class="mcq-list" data-mcq-list>{"".join(mcq_cards)}</div>
  </div>
</div>'''

def blog_mistakes_article(lang="en"):
    ar = lang == "ar"
    # Combine all 11 lab err questions + key golden syntax traps from commands
    err_items = []
    for li, lab in enumerate(DATA["labs"], 1):
        for q in lab["q"]:
            if q[0] == "err":
                err_items.append((li, q[2], q[3], q[4][0] if ar else q[4][1]))

    sections = []
    for idx, (li, wrong, right, why) in enumerate(err_items, 1):
        w_lbl = "كود خاطئ" if ar else "Broken Code"
        r_lbl = "التصحيح" if ar else "Working Fix"
        sections.append(f'''<article class="err-post card rv" id="mistake-{idx}">
  <div class="ep-h"><span class="ep-n">#{idx:02d}</span><span class="qlab">{"لاب" if ar else "Lab"} {li}</span><h3>{esc(why)}</h3></div>
  <div class="ep-diff">
    {code_block(wrong, w_lbl, lang)}
    {code_block(right, r_lbl, lang)}
  </div>
</article>''')

    trap_cmds = [c for c in DATA["cmds"] if c["n"] in (":=", "Pi", "I", "exp(x)", "fsolve", "plot", "with(plots)", "limit", "diff", "for ... do", "evalf")]
    trap_rows = []
    for c in trap_cmds:
        if not c.get("m"):
            continue
        m = c["m"][0]
        trap_rows.append(f'<tr><td><code dir="ltr">{esc(c["n"])}</code></td><td><code dir="ltr" class="bad">{esc(m[0])}</code></td><td><code dir="ltr" class="ok">{esc(m[1])}</code></td><td>{esc(m[2] if ar else m[3])}</td></tr>')

    if ar:
        intro = """<p class="lead rv">خلال تدريسي لمادة <b>Math 291</b> لثلاثة فصول متتالية لأكثر من 100 طالب في كل فصل بجامعة اليرموك، لاحظت إن 80٪ من العلامات بتضيع بسبب نفس الأخطاء التركيبية الدقيقة — مش لأن الطالب مش فاهم الرياضيات. جمعت هون 11 خطأ حقيقي من بنك الاختبارات مع تصحيحها الفوري.</p>"""
        h_traps = "ملخص الفخاخ الذهبية من باحث الأوامر"
        cols = ("الأمر", "الكتابة الخاطئة", "الصحيحة", "السبب")
    else:
        intro = """<p class="lead rv">Across three semesters teaching <b>Math 291</b> to 100+ students per semester at Yarmouk University, I noticed that most lab-test points aren't lost on mathematics — they vanish on small Maple syntax traps. Here are the 11 recurring mistakes pulled straight from the course question bank, paired with working fixes.</p>"""
        h_traps = "Quick Trap Reference from the Command Finder"
        cols = ("Command", "Wrong Syntax", "Fixed Syntax", "Why")

    table = f'''<div class="trap-wrap card rv"><h3>{h_traps}</h3><div class="trap-scroll"><table class="trap-tbl">
<thead><tr><th>{cols[0]}</th><th>{cols[1]}</th><th>{cols[2]}</th><th>{cols[3]}</th></tr></thead>
<tbody>{"".join(trap_rows)}</tbody></table></div></div>'''

    return intro + '<div class="ep-list">' + "".join(sections) + '</div>' + table

def mathlab_widget(lang="en"):
    ar = lang == "ar"
    modes = [
        ("polar", "01 · الوردة القطبية" if ar else "01 · Polar Rose"),
        ("wave", "02 · موجة مخمدة" if ar else "02 · Damped Wave"),
        ("taylor", "03 · متسلسلة تايلور" if ar else "03 · Taylor Series"),
        ("surface3d", "04 · مجسم ثلاثي 3D" if ar else "04 · 3D Wireframe"),
    ]
    btns = "".join(
        f'<button class="mlab-tab{" act" if k=="polar" else ""}" type="button" data-mlab-mode="{k}" aria-pressed="{"true" if k=="polar" else "false"}">{lbl}</button>'
        for k, lbl in modes
    )
    run_lbl = "إعادة كتابة" if ar else "Replay"
    find_lbl = "افتح بباحث الأوامر" if ar else "Command Finder"
    cmd_path = "/ar/math291/maple-commands" if ar else "/math291/maple-commands"
    p_lbl = "المعامل" if ar else "Parameter"
    return f'''<div class="mlab rv" data-mathlab>
  <div class="mlab-top" role="group" aria-label="Maple experiments">{btns}</div>
  <div class="mlab-grid">
    <div class="mlab-term card">
      <div class="mcode-h"><span>Maple Worksheet · Math 291</span>
        <div style="display:flex;gap:8px;align-items:center">
          <button class="cp-btn" type="button" data-mlab-run>{run_lbl}</button>
          <a class="cp-btn" href="{cmd_path}" data-mlab-find>{find_lbl} {ARROW}</a>
        </div>
      </div>
      <div class="mlab-body" dir="ltr">
        <div class="mlab-ps">&gt;</div>
        <pre><code data-mlab-cmd>with(plots):&#10;polarplot(cos(3*theta), theta = 0..2*Pi);</code><span class="caret"></span></pre>
      </div>
      <div class="mlab-out" dir="ltr" data-mlab-out>PolarPlot: cos(3*theta) · 3 petals</div>
      <div class="mlab-ctrl">
        <div class="mlab-cmeta"><span>{p_lbl} <b data-mlab-plabel>n</b> = <em data-mlab-pval>3</em></span><small data-mlab-hint></small></div>
        <input type="range" min="2" max="8" step="1" value="3" data-mlab-range aria-label="Parameter slider">
      </div>
    </div>
    <div class="mlab-stage card">
      <canvas data-mlab-canvas aria-label="Interactive mathematical plot"></canvas>
    </div>
  </div>
</div>'''

def omega_case_study(lang="en"):
    ar = lang == "ar"
    if ar:
        metrics = [("5", "لابات فيديو مسجلة"), ("44", "سؤال تدريبي محلول"), ("24", "اختبار MCQ سريع"), ("52", "أمر Maple مشروح"), ("50د", "امتحان ميد تجريبي"), ("6", "ملفات PDF شاملة")]
        prob_h, prob_t = "المشكلة اللي شفتها بالجامعة", "طالب الرياضيات والبرمجة بتشتت بين سلايدات PDF ناقصة، فيديوهات طويلة غير منظمة، وأسئلة بدون شرح للخطأ الشائع. النتيجة: ضياع علامات سهلة في امتحانات المختبر."
        sol_h, sol_t = "الحل الهندسي عبر Omega", "بنيت omegaedu.tech كمنصة متكاملة: شرح مرئي متدرج، باحث أوامر فوري يوضح الفخاخ قبل الكود، مكتبة PDF منظمة، وبنك أسئلة وامتحان ميد مؤقّت مع تتبع التقدم."
        arch_title = "البنية والقرارات الهندسية"
        arch = [
            ("ثنائي اللغة عربي / إنجليزي", "تبديل فوري بين العربية والإنجليزية مع الحفاظ على اتجاه الأكواد الرياضية والـ RTL."),
            ("سرعة فائقة على الحافة Edge", "استضافة ثابتة خفيفة على Cloudflare لتفتح المنصة في أقل من ثانية من أي موبايل بالجامعة."),
            ("مختبر تعلم تفاعلي", "أسئلة توقّع الناتج واكتشف الخطأ وكتابة الكود، مربوطة بباحث الـ 52 أمر."),
            ("تصميم موجه للطالب", "مكتبة PDF بمعاينات مباشرة، امتحان 50 دقيقة يحاكي أجواء المختبر، وتقدم محفوظ."),
        ]
        cta_h, cta_t, cta_b = "جرّب منصة Omega بنفسك", "تصفح المساقات وبنك الأسئلة وامتحان الميد مباشرة على omegaedu.tech.", "افتح omegaedu.tech"
        cap_dev = "لقطات حقيقية لمنصة omegaedu.tech على الكمبيوتر والموبايل"
    else:
        metrics = [("5", "Recorded video labs"), ("44", "Exam practice questions"), ("24", "Interactive MCQ drills"), ("52", "Maple commands indexed"), ("50m", "Timed midterm exam"), ("6", "PDF library guides")]
        prob_h, prob_t = "The Problem I Kept Seeing", "University STEM students juggle scattered PDFs, unindexed recordings, and lab problems without error explanations. Marks disappear on tiny syntax details rather than mathematics."
        sol_h, sol_t = "The Omega Product Solution", "I engineered omegaedu.tech to unify the full study loop in one fast place: structured video walkthroughs, an instant 52-command reference highlighting traps, a curated PDF library, and timed exam simulation."
        arch_title = "Architecture & Product Decisions"
        arch = [
            ("Zero-Friction Speed", "Served as a streamlined edge-hosted web application on Cloudflare for instant loading on campus mobile networks."),
            ("Bilingual AR / EN UX", "Seamless Arabic-English interface switching while preserving strictly LTR mathematical & Maple syntax blocks."),
            ("Interactive Mastery Loop", "Links lectures directly to 44 output/error/code drills, 24 quick MCQs, and a 50-minute midterm exam simulator."),
            ("Visual Library & Command Finder", "Replace endless scrolling through slides with cover-indexed PDFs and real-time keyword + package filtering."),
        ]
        cta_h, cta_t, cta_b = "Founder & CEO — Built for Clarity", "Explore the live platform, start a course, or test yourself on the interactive Math 291 track.", "Open omegaedu.tech"
        cap_dev = "Live production screenshots of omegaedu.tech across desktop and mobile viewports"

    m_html = '<div class="m291-metrics rv">' + "".join(f'<div class="mm"><b>{v}</b><span>{esc(k)}</span></div>' for v, k in metrics) + '</div>'
    dev_html = f'''<figure class="devices rv">
  <div class="dev-stage">
    <div class="laptop"><div class="laptop-scr"><img src="/assets/omega/omega-desktop.webp" alt="Omega platform desktop interface — omegaedu.tech" width="1280" height="790" loading="eager"></div></div>
    <div class="laptop-base"></div>
    <div class="phone"><div class="phone-scr"><img src="/assets/omega/omega-mobile.webp" alt="Omega platform mobile interface — omegaedu.tech" width="460" height="996" loading="eager"></div></div>
  </div>
  <figcaption style="text-align:center;margin-top:42px;font-family:var(--mono);font-size:12px;color:var(--mute)">{esc(cap_dev)}</figcaption>
</figure>'''

    story = f'''<div class="cs-grid">
  <article class="cs-card card rv"><span class="cn">01 · Challenge</span><h3>{esc(prob_h)}</h3><p>{esc(prob_t)}</p></article>
  <article class="cs-card card rv" style="--d:.08s"><span class="cn">02 · Solution</span><h3>{esc(sol_h)}</h3><p>{esc(sol_t)}</p></article>
</div>'''

    arch_cards = '<div class="eyebrow rv" style="margin-top:60px">' + esc(arch_title) + '</div><div class="arch-grid">' + "".join(
        f'<div class="arch-card card rv"><b>{esc(t)}</b><p>{esc(d)}</p></div>' for t, d in arch
    ) + '</div>'

    banner = f'''<div class="omega" style="border-radius:28px;border:1px solid var(--line);padding:clamp(30px,5vw,60px);margin-bottom:60px">
  <div class="grid" style="display:grid;grid-template-columns:1.2fr .8fr;gap:40px;align-items:center">
    <div><div class="eyebrow">Founder Case Study</div><h2 class="title" style="font-size:clamp(38px,5.5vw,74px)">{esc(cta_h)}</h2>
    <p class="lead">{esc(cta_t)}</p>
    <div style="margin-top:26px;display:flex;gap:14px;flex-wrap:wrap">
      <a class="btn gold" href="https://omegaedu.tech/" target="_blank" rel="noopener">{esc(cta_b)} {ARROW}</a>
      <a class="btn ghost" href="{"/ar/math291/test-bank" if ar else "/math291/test-bank"}">{"جرّب بنك الأسئلة هنا" if ar else "Try Test Bank here"} {ARROW}</a>
    </div></div>
    <div class="bigO" aria-hidden="true" style="font-size:clamp(160px,22vw,290px)">Ω</div>
  </div>
</div>'''

    return m_html + dev_html + story + arch_cards + banner

def cv_sheet(lang="en", certs=None, socials=None, email=""):
    ar = lang == "ar"
    certs = certs or []
    socials = socials or {}
    links = [f'<a href="https://bahaaghnimat.com/">bahaaghnimat.com</a>', f'<a href="https://omegaedu.tech/" target="_blank" rel="noopener">omegaedu.tech</a>']
    if socials.get("GitHub"):
        links.append(f'<a href="{esc(socials["GitHub"])}" target="_blank" rel="noopener">github.com/bahaaghnimat</a>')
    if socials.get("LinkedIn"):
        links.append(f'<a href="{esc(socials["LinkedIn"])}" target="_blank" rel="noopener">LinkedIn</a>')
    if email:
        links.append(f'<a href="mailto:{esc(email)}">{esc(email)}</a>')

    if ar:
        role = "مؤسس ومدير Omega التنفيذي · مدرّس مساعد للحزم البرمجية الرياضية (Math 291)"
        loc = "كلية العلوم · جامعة اليرموك، الأردن"
        sum_h = "الملخص التنفيذي"
        sum_p = "مؤسس منصة تعليمية ومعلّم جامعي متخصص في تبسيط البرمجيات الرياضية (Maple و Mathematica و Python). خلال ثلاثة فصول متتالية كمدرّس أقران أساسي لمساق Math 291 في جامعة اليرموك، قمت بتدريس أكثر من 100 طالب فصلياً، وتأليف دليل مرجعي من 170 صفحة، وتأسيس وتطوير منصة Omega التعليمية (omegaedu.tech)."
        exp_h = "القيادة والخبرة الأكاديمية"
        exps = [
            ("مؤسس ومدير تنفيذي — منصة Omega التعليمية", "مستمر · omegaedu.tech", [
                "تأسيس وبناء منصة تعليمية جامعية متكاملة تضم شروحات فيديو، اختبارات تفاعلية، باحث أوامر ذكي (52 أمر Maple)، ومكتبة ملفات PDF.",
                "تصميم تجربة تعلم ثنائية اللغة (عربي / إنجليزي) مع بنك من 44 سؤال مختبر و24 سؤال MCQ ومحاكي امتحان ميد 50 دقيقة.",
                "هندسة الواجهة وتجربة المستخدم بسرعة استجابة عالية على الشبكات الجامعية."
            ]),
            ("مدرّس أقران أساسي (Peer Instructor) — مساق Math 291", "3 فصول دراسية · جامعة اليرموك", [
                "تدريس أكثر من 100 طالب في كل فصل التطبيقات العملية لـ Maple و Mathematica في التفاضل والتكامل والجبر الخطي والمعادلات التفاضلية.",
                "تأليف دليل مرجعي شامل من 170 صفحة يغطي قواعد الكتابة والأوامر والتطبيقات الرياضية.",
                "تصميم وتقييم اختبارات مختبر مخصصة (Lab Tests) لقياس مهارات الحساب الرمزي، وتقديم سيمينارات علمية لطلبة كلية العلوم."
            ]),
        ]
        proj_h = "المشاريع والمصادر المفتوحة"
        projs = [
            ("Math-291-Mathematical-Software (GitHub)", "مستودع مفتوح المصدر لأكواد وسكربتات ومراجع Math 291 لطلبة جامعة اليرموك."),
            ("الدليل المرجعي (170 صفحة) ومكتبة المراجعة", "6 كتيّبات PDF متخصصة تغطي اللابات 1–4 ومراجعة الميد الكاملة مع الملاحظات بخط اليد."),
        ]
        sk_h = "المهارات والتخصصات"
        sk_groups = [
            ("البرمجيات والحوسبة", "Maple · Mathematica · Python · الحساب الرمزي والعددي"),
            ("الرياضيات", "التفاضل والتكامل · الجبر الخطي · المعادلات التفاضلية · الرياضيات المتقطعة"),
            ("المنتجات والويب", "HTML5 / CSS3 / JavaScript · أنظمة التعليم التفاعلي · التوثيق التقني و LaTeX"),
        ]
        cert_h = "الشهادات المهنية"
        dl_lbl = "تحميل السيرة الذاتية PDF"
        pr_lbl = "طباعة / حفظ كـ PDF"
    else:
        role = "Founder & CEO of Omega · Peer Instructor of Mathematical Software"
        loc = "Faculty of Science · Yarmouk University, Jordan"
        sum_h = "Executive Profile"
        sum_p = "EdTech founder and peer instructor focused on making computational mathematics intuitive and interactive. Across three academic semesters as primary Peer Instructor for Math 291 at Yarmouk University, taught 100+ students per semester, authored a 170-page Maple & Mathematica manual, and built the Omega learning platform (omegaedu.tech)."
        exp_h = "Venture Leadership & Academic Experience"
        exps = [
            ("Founder & CEO — Omega Learning Platform", "Ongoing · omegaedu.tech", [
                "Founded and engineered an online university learning platform unifying video walkthroughs, interactive practice drills, a searchable 52-command Maple finder, and downloadable course PDFs.",
                "Designed a 44-question exam preparation bank, 24 quick MCQ drills, and a 50-minute timed midterm simulator.",
                "Built bilingual Arabic / English product UX optimized for fast campus mobile performance on edge hosting."
            ]),
            ("Primary Peer Instructor — Math 291 (Mathematical Software Packages)", "3 Academic Semesters · Yarmouk University", [
                "Taught 100+ students per semester practical applications of Maple and Mathematica across calculus, linear algebra, and differential equations.",
                "Authored a comprehensive 170-page reference manual covering software syntax, core commands, plotting, and symbolic computation workflows.",
                "Designed and evaluated customized Laboratory Tests (Lab Tests) and delivered STEM academic seminars at the Faculty of Science."
            ]),
        ]
        proj_h = "Open Source & Authored Work"
        projs = [
            ("bahaaghnimat/Math-291-Mathematical-Software (GitHub)", "Public educational repository of Maple & Mathematica scripts, worked examples, and learning resources for Yarmouk University."),
            ("170-Page Reference Manual & 6 Curated Study PDFs", "Complete typeset and handwritten guides spanning Labs 1–4, golden syntax rules, and full midterm revision."),
        ]
        sk_h = "Technical & Mathematical Stack"
        sk_groups = [
            ("Computational Tools", "Maple · Mathematica · Python · Symbolic & Numerical Computation"),
            ("Mathematics", "Calculus · Linear Algebra · Differential Equations · Discrete Mathematics"),
            ("Product & Web", "HTML5 / CSS3 / JavaScript · EdTech Systems · Technical Documentation & LaTeX"),
        ]
        cert_h = "Certifications"
        dl_lbl = "Download PDF CV"
        pr_lbl = "Print / Save as PDF"

    exp_blocks = "".join(
        f'''<div class="cv-item"><div class="cv-ih"><h3>{esc(t)}</h3><span>{esc(w)}</span></div><ul>{"".join(f"<li>{esc(b)}</li>" for b in bs)}</ul></div>'''
        for t, w, bs in exps
    )
    proj_blocks = "".join(
        f'<div class="cv-mini"><b>{esc(t)}</b><p>{esc(d)}</p></div>' for t, d in projs
    )
    sk_blocks = "".join(
        f'<div class="cv-sk"><b>{esc(k)}</b><span>{esc(v)}</span></div>' for k, v in sk_groups
    )
    cert_blocks = "".join(
        f'<div class="cv-cert"><div><b>{esc(c["title"])}</b><span>{esc(c["issuer"])} · Instructor: {esc(c["instructor"])}</span></div><span>{esc(c["date"])} · {esc(c["hours"])}</span></div>'
        for c in certs
    )

    return f'''<div class="cv-bar rv">
  <a class="btn gold" href="/Bahaa-Ghnimat-CV.pdf" download>{esc(dl_lbl)} {ARROW}</a>
  <button class="btn ghost" type="button" data-print>{esc(pr_lbl)}</button>
</div>
<article class="cv-sheet card">
  <header class="cv-head">
    <div class="cv-id">
      <img src="/assets/bahaa-cutout.webp" alt="Bahaa Ghnimat" width="110" height="168">
      <div>
        <h2>{"بهاء غنيمات" if ar else "Bahaa Ghnimat"}</h2>
        <p class="cv-role">{esc(role)}</p>
        <p class="cv-loc">{esc(loc)}</p>
      </div>
    </div>
    <div class="cv-links">{" · ".join(links)}</div>
  </header>

  <section class="cv-sec"><h3>{esc(sum_h)}</h3><p class="cv-sum">{esc(sum_p)}</p></section>
  <section class="cv-sec"><h3>{esc(exp_h)}</h3>{exp_blocks}</section>
  <div class="cv-2col">
    <section class="cv-sec"><h3>{esc(proj_h)}</h3>{proj_blocks}</section>
    <section class="cv-sec"><h3>{esc(sk_h)}</h3>{sk_blocks}</section>
  </div>
  <section class="cv-sec"><h3>{esc(cert_h)}</h3>{cert_blocks}</section>
</article>'''
