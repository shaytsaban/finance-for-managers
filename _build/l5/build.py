# Lesson 5: deck, summary PDF source and formula sheet. python3 build.py [deck|pdf]  ->  ../../lectures/lecture-5/
import os, re, sys, json, glob
H = os.path.dirname(os.path.abspath(__file__)); UP = os.path.dirname(H)
R = lambda f: open(os.path.join(H, f), encoding='utf8').read()
RU = lambda f: open(os.path.join(UP, f), encoding='utf8').read()
MODE = sys.argv[1] if len(sys.argv) > 1 else 'deck'
OUT = os.environ.get('OUTDIR') or os.path.join(UP, '..', 'lectures', 'lecture-5')
COURSE, LESSONN = 'מימון למנהלות ומנהלים', 5
exec(R('kit.py'))
G = {}
FILES = (os.environ.get('PARTS') or 'c0,c1,c2,c3,c4,c5,c6,c7,c8,c9').split(',')
for f in ['gloss', 'forms', 'flows'] + FILES:
    if os.path.exists(os.path.join(H, f + '.py')): exec(R(f + '.py'))
NP = 8
IDS = {s.id for s in SLIDES}
PARTIAL = bool(os.environ.get('PARTS'))
if not PARTIAL:
    test_flows()
    assert not set(FX) - IDS, set(FX) - IDS
    assert not {x for v in FX.values() for x in v} - set(FORM)
    assert not {v[5] for v in FORM.values()} - IDS, {v[5] for v in FORM.values()} - IDS
    LEFT = [f'{QREG[s.id][0]} {s.id}' for s in SLIDES if s.part == HOME and s.id in QREG]
HNAME = {7: 'יחידה 7', 8: 'יחידה 8', 9: 'יחידה 9', 0: 'שאלות מסכמות'}
HSUB = {7: 'תוחלת, סיכון ובחירה בין חלופות', 8: 'תיקים, מתאם, מכירה בחסר וה-CML', 9: 'ביטא, ה-SML ותמחור', 0: 'שלוש שאלות גדולות מכל היחידות'}
# after every part: the practice at home that belongs to it
PRAC = {'a-stop': 'a-q1 x-reinv a-loss', 'b-stop': 'b-pairs b-dom2 b-q3', 'c-stop': 'c-q4 x-rho x-joint x-tree', 'd-stop': 'x-joint2 d-min2 x-same d-neg d-rev d-q7 d-short2 x-shares', 'e-stop': 'e-two x-lev e-q10', 'f-stop': 'f-q6 f-q9 f-q5 x-mirror f-rf2 f-hist x-n x-funds', 'g-stop': 'g-four x-add x-perp h-1a h-2a h-3a'}


if not PARTIAL: print('home questions in no list:', [x for x in LEFT if x.split()[1] not in ' '.join(PRAC.values()).split()])


def fill(t):
    """Question numbers are known only when every part is built: tokens are resolved at the end."""
    t = re.sub(r'<b data-qn="([\w-]+)"></b>', lambda m: f'<span class="n">{QREG[m.group(1)][0]}</span>' if m.group(1) in QREG else '<span class="n">?</span>', t)
    at = {s.id: s for s in SLIDES}
    t = re.sub(r'<b data-hq="([\w-]+)"></b>', lambda m: f'בבית, שאלה <span class="n">{QREG[m.group(1)][0]}</span>' if m.group(1) in at and at[m.group(1)].part == HOME and m.group(1) in QREG else 'לשקף', t)
    t = re.sub(r'<b data-hc="(\d)"></b>', lambda m: f'<span class="n">{sum(1 for s in SLIDES if s.grp == int(m.group(1)) and s.id in QREG)}</span>', t)
    t = re.sub(r'<b data-sn="([\w-]+)"></b>', lambda m: f'<span class="n">{[s.id for s in SLIDES].index(m.group(1)) + 1}</span>', t)
    return re.sub(r'<b data-sc="(\d)"></b>', lambda m: f'<span class="n">{sum(1 for s in SLIDES if s.part == int(m.group(1)) and s.kind == "slide")}</span>', t)


def tools(s):
    """The two helpers at the top of a slide: its own formulas, and the chart that leads to them."""
    o = f'<button class="tl" data-fx="{" ".join(FX[s.id])}">🧮 נוסחאות</button>' if s.id in FX else ''
    if s.id in WALK and not PARTIAL: o += f'<button class="tl" data-go="{FLOWS[WALK[s.id][0][0]]["slide"]}">🧭 איזו נוסחה?</button>'
    return f'<div class="tls">{o}</div>' if o else ''


def prac(s):
    if s.id not in PRAC or PARTIAL: return ''
    for x in PRAC[s.id].split(): assert x in QREG, x
    return '<div class="prac"><b>עוד תרגול לחלק הזה, בבית:</b>' + ''.join(f'<button class="go" data-go="{x}">שאלה <span class="n">{QREG[x][0]}</span></button>' for x in PRAC[s.id].split()) + '</div>'


# How far the class got. LAST is the last slide taught, NEXT is the slide the next meeting opens with. Shown on both slides, on the contents slide, in the summary and on the site card.
STOP = dict(meet=5, date='23.12.2026', last='c-sig', next='c-sig2')


def mark(s):
    if s.id == STOP['last']: return f'<div class="mark end"><b>📍 {TX(f"עד כאן הגענו במפגש {STOP['meet']}")}</b><span>{TX(STOP["date"])}</span></div>'
    if s.id == STOP['next']: return f'<div class="mark nx"><b>▶ {TX("מכאן ממשיכים במפגש הבא")}</b></div>'
    return ''


FIT = json.loads(R('fit.json')) if os.path.exists(os.path.join(H, 'fit.json')) else {}


def crumb(p, g=None):
    u = UNIT.get(p) if g is None else g
    return '<div class="crumb">' + ''.join(f'<span class="{"on" if x == u else ""}">יחידה <span class="n">{x}</span></span>' for x in (7, 8, 9)) + '</div>' if u else ''


def op9():
    o = ''
    for g in (7, 8, 9, 0):
        xs = [s for s in SLIDES if s.grp == g and s.id in QREG]
        first = next(s for s in SLIDES if s.grp == g and s.kind == 'slide')
        c = {7: '#6ee7c8', 8: '#93c5fd', 9: '#f9a8d4', 0: '#ffd37a'}[g]
        o += f'<div class="hg{" two" if len(xs) > 8 else ""}" style="--c:{c}"><button data-go="{first.id}"><b>{TX(HNAME[g])}</b><em>{TX(HSUB[g])}</em></button><div class="hq">' + ''.join(f'<button data-go="{x.id}"><i>{QREG[x.id][0]}</i><span>{TX(QREG[x.id][1])}</span></button>' for x in xs) + '</div></div>'
    return f'<div class="hgs">{o}</div>'


def slide(s):
    if s.kind == 'raw': return s.html
    p = s.part or 0
    pc = PC.get(p, '#16213a')
    if s.kind == 'opener':
        pcl = {1: '#6ee7c8', 2: '#c4b5fd', 3: '#93c5fd', 4: '#ffb199', 5: '#6ee7c8', 6: '#f9a8d4', 7: '#ffd37a'}.get(p, '#ffd37a')
        if s.home: return (f'<section class="slide dark op oph" id="{s.id}" data-title="{s.title}" style="--pc:{pc};--pcl:#7dd3e8"><div class="ohd"><div><div class="pdn">{TX("אחרי השיעור")}</div><h1>{s.h}</h1></div><div class="oq">{TX(s.oq)}</div></div>{op9()}</section>')
        w = f'חלק {p} מתוך {NP}'
        cap = {1: 'המפה: כמה מרוויחים, וכמה מסתכנים', 2: 'המפה: לאן כדאי לזוז', 3: 'המפה: מה קורה באמצע הדרך', 4: 'המפה: כל התמהילים', 5: 'המפה: הקו שמנצח את כולם', 6: 'מפה חדשה: רק הסיכון שהשוק משלם עליו', 7: 'המפה: מי זול ומי יקר'}.get(p, 'המפה המלאה')
        return (f'<section class="slide dark op" id="{s.id}" data-title="חלק {p}: {s.title}" style="--pc:{pc};--pcl:{pcl}"><div class="pdn">{TX(w)}</div>'
                f'<div class="opw"><h1>{s.h}</h1><div class="oq">{TX(s.oq)}</div><ul>{"".join("<li><span>" + TX(x) + "</span></li>" for x in s.learn)}</ul></div><div class="opm">{growing(min(s.stage, 8)).svg()}<div class="opc">{cap}</div></div></section>')
    k, g, k0, k1, g0, g1 = (FIT.get(s.id, []) + [1, .55, 0, 0, 0, 0][len(FIT.get(s.id, [])):])
    kv = f'--k:{k};--g:{g}em' + ''.join(f';--{n}:{v}{u}' for n, v, u in (('k0', k0, ''), ('k1', k1, ''), ('g0', g0, 'em'), ('g1', g1, 'em')) if v)
    L = len(re.sub(r'<[^>]+>|\$', '', s.h)); lg = ' class="xl"' if L > 62 else ' class="lg"' if L > 50 else ''
    kick = ('תרגול לבית · ' if p == HOME else '') + (s.kick or '')
    pn = '<div class="pn hm">🏠</div>' if p == HOME else f'<div class="pn"><span class="n">{p}</span></div>' if p else ''
    return (f'<section class="slide {s.cls}" id="{s.id}" data-title="{_h.escape(re.sub("<[^>]+>|[$]", "", s.title))}" style="--pc:{pc};{kv}"><div class="hd">{pn}<div class="ht"><div class="kk">{TX(kick)}</div><h2{lg}>{TX(s.h)}</h2></div><div class="hr">{crumb(p, s.grp)}{tools(s)}</div></div>{s.body()}{prac(s)}{mark(s)}</section>')


def build_deck():
    html = fill('\n'.join(slide(s) for s in SLIDES))
    fonts, base, tail = RU('shell/fonts.css'), RU('shell/base.css'), RU('shell/tail.html')
    gj = json.dumps({k: {a: (TX(b) if a in ('p', 'f', 'ex', 'tr') else b) for a, b in v.items()} for k, v in G.items()}, ensure_ascii=False)
    fj = json.dumps({k: dict(g=v[0], n=TX(v[1]), f=fml(v[2]), w=TX(v[3]), e=TX(v[4]), go=v[5]) for k, v in FORM.items()}, ensure_ascii=False)
    css = fonts + base + R('kit.css')
    js = f'const COURSE={json.dumps(COURSE, ensure_ascii=False)};const LESSONN={LESSONN};const G={gj};const FORMS={fj};const FGN={json.dumps(FG, ensure_ascii=False)};\n' + R('kit.js')
    page = (f'<!doctype html>\n<html lang="he" dir="rtl">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n<title>{COURSE} | שיעור 5 | {LESSON["title"]}</title>\n<style>\n{css}</style>\n</head>\n<body>\n<div class="stage" id="stage">\n{html}\n{tail}<script>\n(function(){{\n{js}\n}})();\n</script>\n</body>\n</html>\n')
    guard(page)
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, 'presentation.html'), 'w', encoding='utf8').write(page)
    used = {c for m in re.finditer(r'class="([^"]+)"', html) for c in m.group(1).split()}
    miss = sorted(c for c in used if not re.search(r'\.' + re.escape(c) + r'(?![\w-])', css) and not re.fullmatch(r'co|c\d+|ht|ct|cw|tv|solo|lab|hm|oph|g', c))
    ids = {s.id for s in SLIDES}
    bad = sorted({g for g in re.findall(r'data-go="([^"]+)"', html) if g not in ids})
    terms = sorted({t for t in re.findall(r'data-t="(\w+)"', html) if t not in G})
    import hashlib
    cssh = hashlib.md5((R('kit.css') + R('kit.js')).encode()).hexdigest()
    hs = {s.id: hashlib.md5((cssh + re.sub(r'--k:[^"]+', '', slide(s))).encode()).hexdigest() for s in SLIDES}
    hf = os.path.join(H, 'hash.json'); old = json.loads(R('hash.json')) if os.path.exists(hf) else {}
    if os.environ.get('HASH') == 'save': json.dump(hs, open(hf, 'w'))
    else: print('CHANGED=' + ','.join(k for k, v in hs.items() if old.get(k) != v or k not in FIT and not k.startswith('p-') and k != 's-title'))
    print('slides', len(SLIDES), 'questions', QN[0], 'chains checked', CHECKS[0], 'bytes', len(page), '\nno rule:', miss, '\ndead links:', bad, '\nterms without entry:', terms)


def guard(t):
    for b in ('—', '–', '־'): assert b not in t, 'forbidden character ' + repr(b) + ' near ' + t[max(0, t.index(b) - 60):t.index(b) + 20]
    for b in ('יסודות המימון', '10230', 'רו״ח'): assert b not in t, 'forbidden text ' + b


if MODE == 'deck': build_deck()
elif MODE == 'pdf': exec(R('pdf.py'))
