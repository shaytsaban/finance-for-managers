# Lesson 5 engine (units 7 to 9). Stands on its own: lessons 1 to 4 never load it, so they rebuild unchanged.
# One idea drives the look: the risk-return map (σ across, E up) that grows from part to part.
# Every calculation is ONE expression: words, symbols, numbers and value stacked term by term, never a factor computed aside.
import re, math, json, html as _h

MODE = globals().get('MODE', 'deck')
HEB = re.compile(r'[֐-׿]')
SLIDES, QREG, CUR, GR = [], {}, [None], [None]
QN = [0]
FAM = {'A': 'A', 'B': 'B', 'C': 'C', 'D': 'D', 'M': 'M', 'f': 'F', 'F': 'F', 'P': 'P', 'AB': 'R', 'AC': 'R', 'BC': 'R', 'AM': 'R', 'BM': 'R', 'CM': 'R', 'iM': 'R', 'DM': 'R'}
UNIT = {1: 7, 2: 7, 3: 8, 4: 8, 5: 8, 6: 9, 7: 9}
PARTS = {1: 'מודדים', 2: 'בוחרים', 3: 'שתי מניות יחד', 4: 'איזה תמהיל', 5: 'מוסיפים פיקדון', 6: 'המחיר של סיכון', 7: 'זול או יקר', 8: 'סיכום', 9: 'תרגול לבית'}
HOME = 9
PC = {1: '#0f9d90', 2: '#6d4df2', 3: '#2563eb', 4: '#e2542c', 5: '#0f8a6d', 6: '#be185d', 7: '#b7791f', 8: '#475569', 9: '#0e7490'}


# ------------------------------------------------------------------ math and prose
def _br(s, i):
    d = 0
    for j in range(i, len(s)):
        if s[j] == '{': d += 1
        elif s[j] == '}':
            d -= 1
            if d == 0: return s[i + 1:j], j + 1
    raise ValueError('unbalanced: ' + s)


_AUTO = re.compile(r'(E\(r_\{(\w+)\}\)|Cov_\{(\w+)\}|[σWβρα]_\{(\w+)\}|r_\{([fMABCDP])\})(\^\{[^}]*\})?')


def _paint(s):
    def f(m):
        k = next((g for g in m.groups()[1:5] if g), '')
        c = FAM.get(k)
        if m.group(0).startswith('Cov') or m.group(0).startswith('ρ'): c = 'R'
        return f'\\{c}{{{m.group(0)}}}' if c else m.group(0)
    s = _AUTO.sub(f, s)
    return re.sub(r'(?<![\\\w{])ρ(?!_)', r'\\R{ρ}', s)


def M(s, paint=True):
    if paint: s = _paint(s)
    out, i, buf = [], 0, ''

    def fl():
        nonlocal buf
        if buf: out.append(_h.escape(buf.replace('-', '−'), quote=False))
        buf = ''
    while i < len(s):
        c = s[i]
        if c == '^' and s[i + 1:i + 2] == '{':
            fl(); a, i = _br(s, i + 1); out.append(f'<sup>{M(a, 0)}</sup>')
        elif c == '_' and s[i + 1:i + 2] == '{':
            fl(); a, i = _br(s, i + 1); out.append(f'<sub>{M(a, 0)}</sub>')
        elif s.startswith('\\f{', i):
            fl(); a, i = _br(s, i + 2); b, i = _br(s, i); out.append(f'<span class="fr"><span>{M(a, 0)}</span><span>{M(b, 0)}</span></span>')
        elif s.startswith('\\r{', i):
            fl(); a, i = _br(s, i + 2); out.append(f'<span class="rt"><svg viewBox="0 0 12 20" preserveAspectRatio="none" aria-label="√"><path d="M.6 12.4L3.4 10.6L7 19L11.9 .9"/></svg><span>{M(a, 0)}</span></span>')
        elif s.startswith('\\h{', i):
            fl(); a, i = _br(s, i + 2); out.append(f'<span class="mh" dir="rtl">{a}</span>')
        elif c == '\\' and s[i + 1:i + 2] in 'ABCDMFPRXGN' and s[i + 2:i + 3] == '{':
            k = s[i + 1]; fl(); a, i = _br(s, i + 2); out.append(f'<span class="c{k}">{M(a, 0)}</span>')
        else:
            buf += c; i += 1
    fl()
    return ''.join(out)


def fml(f, row=False):
    """A stand-alone formula. ' // ' breaks it into lines; it never wraps on its own and shrinks to its box. row: everything on one line."""
    if f[0] == '~': return f'<span class="fmw" dir="rtl">{TX(f[1:])}</span>'  # a rule in words reads from the right, like any sentence
    if row: f = f.replace(' // +', ' +')
    return f'<span class="fms{" row" if row else ""}" dir="ltr">' + ''.join(f'<span class="m{" cn" if x[0] == "+" else ""}" dir="ltr">{M(x)}</span>' for x in f.split(' // ')) + '</span>'


NUM = re.compile(r'\d{1,2}\.\d{1,2}\.\d{4}|(?<![\w.,/#&])[−-]?\d(?:[\d,]*\d)?(?:\.\d+)?%?')


def _dots(s):
    """A period after a left-to-right formula lands against its first digit: drop it at the end, break the line in the middle."""
    op = lambda f: re.search(r'[=×+/]|\\f|\\r', f)
    s = re.sub(r'(\$[^$]+\$)\.\s*$', lambda m: m.group(1) if op(m.group(1)) else m.group(0), s)
    return re.sub(r'(\$[^$]+\$)\. ', lambda m: m.group(1) + '<br>' if op(m.group(1)) else m.group(0), s)


def TX(s):
    s = re.sub(r'\[\[(\w+)\|([^\]]+)\]\]', r'<span class="term" data-t="\1">\2</span>', s)
    s = re.sub(r'\*\*([^*]+)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'[א-ת]{1,3}-[A-Za-z]{2,}', r'<span class="nw">\g<0></span>', s)
    s = _dots(s)
    out = []
    for p in re.split(r'(\$[^$]+\$)', s):
        if len(p) > 1 and p[0] == '$' == p[-1]: out.append(f'<span class="m" dir="ltr">{M(p[1:-1])}</span>')
        else: out.append(''.join(g if g.startswith('<') else NUM.sub(lambda m: '<span class="n">' + m.group(0).replace('-', '−') + '</span>', g) for g in re.split(r'(<[^>]+>)', p)))
    return ''.join(out)


def F(x, d=2):
    """A number for display: at most d decimals, no trailing zeros, a true minus."""
    t = f'{round(x + 0.0, d):,.{d}f}'
    if '.' in t: t = t.rstrip('0').rstrip('.')
    return '0' if t in ('-0', '0') else t.replace('-', '−')


# ------------------------------------------------------------------ arithmetic check of every chain
CHECKS = [0]


def ev(s):
    """Value of a numeric expression in the math language, or None when it holds symbols. Percent signs are units."""
    s = s.strip().lstrip('=≈').strip()
    s = re.sub(r'\\h\{[^}]*\}', '', s)
    while re.search(r'\\[ABCDMFPRXGN]\{', s):
        m = re.search(r'\\[ABCDMFPRXGN]\{', s); a, j = _br(s, m.end() - 1); s = s[:m.start()] + '(' + a + ')' + s[j:]
    while '\\f{' in s:
        i = s.index('\\f{'); a, j = _br(s, i + 2); b, j = _br(s, j); s = s[:i] + f'(({a})/({b}))' + s[j:]
    while '\\r{' in s:
        i = s.index('\\r{'); a, j = _br(s, i + 2); s = s[:i] + f'(({a})**0.5)' + s[j:]
    while '^{' in s:
        i = s.index('^{'); a, j = _br(s, i + 1); s = s[:i] + f'**({a})' + s[j:]
    s = s.replace('%²', '').replace('%', '').replace('×', '*').replace('÷', '/').replace('−', '-').replace(',', '').replace('₪', '').replace('[', '(').replace(']', ')')
    if re.search(r'[^\d\s.+\-*/()e]', s) or not re.search(r'\d', s): return None
    try: return float(eval(re.sub(r'\)\s*\(', ')*(', s)))
    except Exception: return None


def chk(parts, tol, where):
    v = None
    for p in [q for p in parts for q in p.split('=')]:
        x = ev(p)
        if x is None: continue
        if v is not None:
            CHECKS[0] += 1
            assert abs(x - v) <= max(tol, abs(v) * tol), f'{where}: {v} vs {x} in {parts}'
        v = x


# ------------------------------------------------------------------ slides
def ST(n, html, tag='div', cls=''):
    return f'<{tag} class="st {cls}" data-n="{n}">{html}</{tag}>'


class Slide:
    """Two columns (0 is the right one). .st() waits for a click, .w() joins the last click, .now() is there from the start."""

    def __init__(s, sid, h, kick='', cols='1fr 1fr', title=None, cls='', pdf=True):
        s.id, s.h, s.kick, s.cols, s.title, s.cls, s.pdf, s.part = sid, h, kick, cols, title or h, cls, pdf, CUR[0]
        s.c, s.n, s.k, s.items, s.kind, s.grp = {}, 0, 0, None, 'slide', GR[0] if CUR[0] == HOME else None
        s.ncol = len(re.sub(r'minmax\([^)]*\)', 'x', cols).split()) if cols else 1
        assert sid not in [x.id for x in SLIDES], 'duplicate id ' + sid
        SLIDES.append(s)

    def col(s, k): s.k = k; return s
    def put(s, x): s.c.setdefault(s.k, []).append(x); return s
    def tick(s): s.n += 1; return s.n
    def now(s, html): return s.put(html)

    def st(s, html, cls='', tag='div', do=''):
        """do: what this click does to the lab of the slide, for example 'r:0' or 'k:2'."""
        n = s.tick(); s.put(ST(n, html, tag, cls + (f'" data-do="{do}' if do else ''))); return n

    def w(s, html, cls='', tag='div'): s.put(ST(s.n, html, tag, cls)); return s.n

    # -- prose
    def p(s, t, cls='', do=''): return s.st(TX(t), 'pp ' + cls, do=do)
    def pw(s, t, cls=''): return s.w(TX(t), 'pp ' + cls)
    def pn(s, t, cls=''): return s.now(f'<div class="pp {cls}">{TX(t)}</div>')

    def band(s, kind, t, now=False, wth=False, do=''):
        lab = {'key': 'העיקר', 'trap': 'המלכודת', 'note': 'שימו לב', 'say': 'במילים', 'ok': 'התשובה', 'why': 'למה'}[kind]
        h = f'<b class="bl">{lab}</b><span>{TX(t)}</span>'
        return s.now(f'<div class="bd {kind}">{h}</div>') if now else s.w(h, 'bd ' + kind) if wth else s.st(h, 'bd ' + kind, do=do)

    def defn(s, key, name, en, t, demo, sym='', now=False):
        h = (f'<div class="dh"><b class="term" data-t="{key}">{name}</b>' + (f'<span class="m ds" dir="ltr">{M(sym)}</span>' if sym else '') + f'<i dir="ltr">{en}</i></div><p>{TX(t)}</p><div class="dx"><b>למשל</b><span>{TX(demo)}</span></div>')
        return s.now(f'<div class="df">{h}</div>') if now else s.st(h, 'df')

    def learn(s, t): return s.st(f'<b class="bl">מה לומדים מהתרגיל</b><span>{TX(t)}</span>', 'bd learn')

    # -- the question card
    def q(s, icon, name, story, ask, data=(), num=True, tag=None):
        if num:
            QN[0] += 1; QREG[s.id] = (QN[0], name); lab = f'שאלה <span class="n">{QN[0]}</span> · {name}'
        else: lab = name
        s.qlab = lab
        t = ''.join(s._tile(*d) for d in data)
        s.now(f'<div class="qc"><div class="qh"><i>{icon}</i><b>{lab}</b></div><div class="qs">{TX(story)}</div>'
              + (f'<div class="tis"{s._cols(len(data))}>{t}</div>' if t else '') + (f'<div class="qa"><b>{tag or "מה שואלים"}</b><span>{TX(ask)}</span></div>' if ask else '') + '</div>')
        return s

    def _cols(s, n):
        c = {2: 2, 3: 3, 4: 2, 5: 3, 6: 3}.get(n) if s.ncol > 1 else None
        return f' style="grid-template-columns:repeat({c},1fr)"' if c else ''

    def _tile(s, sym, val, words, c='X'):
        return f'<div class="ti t{c}"><small>{TX(words)}</small><span class="m" dir="ltr">{M(sym) + " = " if sym else ""}<b class="tv">{M(val)}</b></span></div>'

    def tile_st(s, n, *d): return s._tile(*d).replace('<div class="ti ', f'<div data-n="{n}" class="st ti ', 1)

    def tiles(s, data, now=True):
        h = f'<div class="tis row"{s._cols(len(data))}>' + ''.join(s._tile(*d) for d in data) + '</div>'
        return s.now(h) if now else s.st(h)

    # -- one expression, term by term. terms: (words, symbols, numbers, value, colour)
    def ec(s, lhs, terms, res=None, ops=None, sym='all', tol=.006, unit='', small=False, check=True):
        ops = ops or ['+'] * (len(terms) - 1)
        n0 = s.tick()
        cells = [f'<div class="el st" data-n="{n0}"><span class="m">{M(lhs)}</span></div><div class="eo st" data-n="{n0}">{"" if lhs.rstrip().endswith("<") else "="}</div>']
        tot, vals = '', []
        for i, (wd, sy, nu, va, c) in enumerate(terms):
            if i: cells.append(f'<div class="eo st" data-n="{round(n0 + i / 10, 1)}">{ops[i - 1].replace("-", "−")}</div>')
            n = s.tick()
            if check: chk([nu, va], tol, s.id)
            one = nu.strip() == va.strip()
            cells.append(f'<div class="et t{c} st" data-n="{round(n0 + i / 10, 1)}"><div class="ew" dir="rtl">{TX(wd)}</div><div class="ey m">{M(sy)}</div><div class="eu m st" data-n="{n}">{M(nu)}</div>'
                         + ('' if one else f'<div class="ev m st" data-n="{n}">{M(va)}</div>') + '</div>')
            vals.append(va)
        if res is not None:
            e = vals[0]
            for o, v in zip(ops, vals[1:]): e += f' {o} {v}'
            chk([e, res], max(tol, .012), s.id)
            n = s.tick()
            cells.append(f'<div class="eo st" data-n="{n}">=</div><div class="er st" data-n="{n}"><span class="m">{M(res)}</span></div>')
        s.put(f'<div class="ec{" sm" if small else ""}{" one" if len(terms) == 1 else ""}" dir="ltr">' + ''.join(cells) + '</div>')
        return s.n

    # -- one line that grows to the left: label, then the pieces of a single expression. A piece starting with ! is the result.
    def ln(s, label, *parts, tol=.006, cls='', first_with=False, check=True):
        if check: chk([p.lstrip('!') for p in parts], tol, s.id)
        h = ''
        for i, p in enumerate(parts):
            r = p.startswith('!'); n = s.n if (i == 0 and first_with) else s.tick()
            if i == 0: lab = f'<div class="lb st" data-n="{n}">{TX(label)}</div>' if label else ''
            h += f'<span class="lp st{" res" if r else ""}" data-n="{n}">{M(p.lstrip("!"))}</span>'
        s.put(f'<div class="ln {cls}">{lab}<div class="lm m" dir="ltr">{h}</div></div>')
        return s.n

    # -- tables: a cell is text, or (text, step[, class])
    def tab(s, head, rows, cls='', foot=None, at=0):
        """at: the whole table waits for this step."""
        def td(c, t='td'):
            if isinstance(c, tuple):
                tx, n, k = (c + ('',))[:3]
                return f'<{t} class="{k}{" wt" if k and MODE != "pdf" else ""}"><span class="st" data-n="{n}">{TX(tx)}</span></{t}>' if n else f'<{t} class="{k}">{TX(tx)}</{t}>'
            return f'<{t}>{TX(c)}</{t}>'
        h = '<tr>' + ''.join(td(c, 'th') for c in head) + '</tr>' if head else ''
        def tr(r):
            ns = [c[1] if isinstance(c, tuple) else 0 for c in r]
            return (f'<tr class="st" data-n="{min(ns)}">' if ns and min(ns) > 0 else '<tr>') + ''.join(td(c) for c in r) + '</tr>'
        b = ''.join(tr(r) for r in rows)
        f = '<tr class="tf">' + ''.join(td(c) for c in foot) + '</tr>' if foot else ''
        s.put(f'<table class="tb {cls}{" st" if at else ""}"{f" data-n={chr(34)}{at}{chr(34)}" if at else ""}>{h}{b}{f}</table>')
        return s

    # -- the living distribution table: E first, then the variance, on the same rows. rows: (state, p text, p, x)
    def dist(s, rows, xs='r', name='A', col='A', plab='הסתברות', xlab='תשואה', var=True, first=True, unit='%', slab='מצב', pre=None):
        E = sum(r[2] * r[3] for r in rows); V = sum(r[2] * (r[3] - E) ** 2 for r in rows)
        u2 = unit + '²' if unit else ''
        W = {}
        order = [0] if first else []
        n = s.tick(); nw = s.tick() if first and len(rows) > 1 else n
        a = [n if i == 0 else nw for i in range(len(rows))]; ne = s.tick()
        if var:
            n2 = s.tick(); n3 = s.tick() if len(rows) > 1 else n2; b = [n2 if i == 0 else n3 for i in range(len(rows))]; nv = s.tick()
        head = [slab, f'{plab}<br>$p$', f'{xlab}<br>$\\{col}{{{xs}}}$', (f'משוקלל<br>$p × \\{col}{{{xs}}}$', a[0])]
        if var: head += [(f'מרחק מהתוחלת<br>$\\{col}{{{xs}}} - E$', b[0]), (f'בריבוע, משוקלל<br>$p × (\\{col}{{{xs}}} - E)^{{2}}$', b[0])]
        body = []
        for i, (lab, pt, p, x) in enumerate(rows):
            r = [(lab, 0, 'rh'), f'${pt}$', f'$\\{col}{{{F(x)}{unit}}}$', (f'${pt} × {_par(x)} = {F(p * x)}{unit}$', a[i])]
            if var: r += [(f'${F(x)} - {_par(E)} = {F(x - E)}{unit}$', b[i]), (f'${pt} × {_par(x - E)}^{{2}} = {F(p * (x - E) ** 2)}$', b[i])]
            body.append(r)
        foot = [('סכום', 0, 'rh'), f'${F(sum(r[2] for r in rows))}$', '', (f'$E = {F(E)}{unit}$', ne, 'hit')]
        if var: foot += ['', (f'$σ^{{2}} = {F(V)}$', nv, 'hit')]
        s.tab(head, body, 'ds c' + col, foot)
        return E, V, ne, (nv if var else ne)

    # -- multiple choice: options live in the question card; every claim is read, then judged
    def opts(s, items, ans):
        o = ''.join(f'<button class="o{" correct" if MODE == "pdf" and i == ans else ""}" data-i="{i}"><b>{"אבגדה"[i]}.</b><span>{TX(t)}</span><em></em></button>' for i, t in enumerate(items))
        s.put(f'<div class="mc" data-a="{ans}">{o}</div>'); s.ans = ans; s.op = items
        return s

    def mcq(s, items, ans, why):
        """Full-width rows: the reason is written beside the option it judges, so nothing is read twice."""
        s.ans, s.op, ns, h = ans, items, [], ''
        for i, t in enumerate(items):
            n = s.tick(); ok = i == ans; ns.append(n)
            h += (f'<div class="mr"><button class="o{" correct" if MODE == "pdf" and ok else ""}" data-i="{i}"><b>{"אבגדה"[i]}.</b><span>{TX(t)}</span><em></em></button>'
                  f'<div class="cc st" data-n="{n}" data-o="{i}" data-v="{int(ok)}"><span>{TX(why[i])}</span><b class="vd {"ok" if ok else "no"}">{"✓ נכון" if ok else "✗ לא נכון"}</b></div></div>')
        s.put(f'<div class="mc mw" data-a="{ans}">{h}<i class="land st" data-n="{s.tick()}"></i></div>')
        return ns

    def pair(s, *fns):
        """Several one-line results on one row."""
        s.put('<div class="pair">'); [f() for f in fns]; s.put('</div>'); return s

    def claim(s, i, words, check, ok):
        n = s.tick(); m = s.tick()
        s.put(f'<div class="cm st" data-n="{n}"><b class="cl">{"אבגדה"[i]}</b><div class="ct"><div class="cw"><i>הטענה:</i> {TX(words)}</div><div class="cc st" data-n="{m}" data-o="{i}" data-v="{int(ok)}">{TX(check)} <b class="vd {"ok" if ok else "no"}">{"✓ נכון" if ok else "✗ לא נכון"}</b></div></div></div>')
        return m

    def land(s, t=''):
        """The solution lands on its option."""
        return s.st(f'<b class="bl">התשובה</b><span>{"אבגדה"[s.ans]}. {TX(s.op[s.ans])}{" " + TX(t) if t else ""}</span>', 'bd ok land')

    # -- statements to judge by a click
    def tf(s, rows, labels=('נכון', 'לא נכון')):
        h = ''
        for t, a, why in rows:
            n, m = s.tick(), s.tick()
            b = ''.join(f'<button class="cb{" ok" if MODE == "pdf" and l == a else ""}" data-v="{l}"{" data-k" if l == a else ""}>{l}</button>' for l in labels)
            h += f'<div class="rw st{" done" if MODE == "pdf" else ""}" data-n="{n}" data-ok="{a}"><div class="rt1">{TX(t)}</div><div class="rb">{b}</div><div class="ry st" data-n="{m}">{TX(why)}</div></div>'
        s.put(f'<div class="tfs{" two" if s.ncol > 1 else ""}">{h}</div>'); return s

    def lab(s, name, **kw):
        s.put(f'<div class="lab" data-lab="{name}" data-p=\'{json.dumps(kw, ensure_ascii=False)}\'></div>'); return s

    def steps(s, items, now=False, cls=''):
        for i, t in enumerate(items):
            h = f'<i>{i + 1}</i><span>{TX(t)}</span>'
            s.now(f'<div class="sp {cls}">{h}</div>') if now else s.st(h, 'sp ' + cls)
        return s

    def map(s, **kw):
        m = Map(sl=s, **kw); s.put(m); return m

    def side(s, stage, cap=''):
        """The part's map beside the statements of a checkpoint slide."""
        o = s.k; s.k = 1; s.put(growing(stage, 440, 430, False))
        if cap: s.pn(cap, 'mapc')
        s.k = o; return s

    def body(s):
        cs = []
        for k in range(s.ncol):
            its = ''.join(x.svg() if isinstance(x, (Map, Two)) else x for x in s.c.get(k, []))
            cs.append(f'<div class="co c{k}">{its}</div>')
        top = ''.join(x.svg() if isinstance(x, (Map, Two)) else x for x in s.c.get('top', []))
        bot = ''.join(x.svg() if isinstance(x, (Map, Two)) else x for x in s.c.get('bot', []))
        return (f'<div class="tp">{top}</div>' if top else '') + f'<div class="cols" style="grid-template-columns:{s.cols}">' + ''.join(cs) + '</div>' + (f'<div class="bt">{bot}</div>' if bot else '')


def _par(x):
    t = F(x)
    return f'({t})' if t.startswith('−') else t


def opener(n, title, q, learn, mins, home=False, stage=None):
    CUR[0] = n
    o = Slide(f'p-{n}', title, cols='1fr'); o.kind = 'opener'; o.oq, o.learn, o.mins, o.home, o.stage = q, learn, mins, home, stage or n
    return o


# ------------------------------------------------------------------ the map
INK = {'A': '#2563eb', 'B': '#e2542c', 'C': '#7c3aed', 'D': '#0891b2', 'M': '#b7791f', 'F': '#0f8a6d', 'P': '#16213a', 'R': '#be185d', 'X': '#475569', 'G': '#15803d', 'N': '#dc2626'}


def _t(x, y, t, fs, fill, anchor='middle', w=700):
    """SVG text; subscripts with _{}."""
    r = ' direction="rtl"' if HEB.search(t) else ''
    if r: anchor = {'start': 'end', 'end': 'start'}.get(anchor, anchor)
    o = ''
    for p in re.split(r'(_\{[^}]*\})', t.replace('-', '−') if not HEB.search(t) else t):
        o += f'<tspan dy="{fs * .22:.1f}" font-size="{fs * .74:.1f}">{_h.escape(p[2:-1])}</tspan><tspan dy="{-fs * .22:.1f}">\u200b</tspan>' if p.startswith('_{') else _h.escape(p)
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{fs}" text-anchor="{anchor}" fill="{fill}" font-weight="{w}"{r}>{o}</text>'


XSAY = {'סיכון, σ': 'ציר הרוחב: הסיכון, $σ$. ימינה מסתכנים יותר.', 'ביטא, β': 'ציר הרוחב: הביטא, $β$. ימינה רגישים יותר לשוק.'}
YSAY = {'תוחלת תשואה, E': 'ציר הגובה: התוחלת, $E$. למעלה מצפים להרוויח יותר.'}


class Map:
    """A map that is drawn on the board: horizontal axis, vertical axis, every point (from the axes to the point), then the lines.
    n=0 lets the map take its own clicks, in order: points, lines, words. rep=True: a map the class has already met, two clicks for all of it."""

    def __init__(s, w=600, h=430, xmax=26, ymax=20, xl='סיכון, σ', yl='תוחלת תשואה, E', xt=5, yt=4, xmin=0, ymin=0, dark=False, unit='%', n=0, fs=17, pdfw=None, xu=None, sl=None, rep=False, xs=None, ys=None, both=None, fmt=None):
        s.w, s.h_, s.x0, s.x1, s.y0, s.y1, s.dark, s.fs, s.sl, s.rep = w, h, xmin, xmax, ymin, ymax, dark, fs, sl, rep
        s.it, s.born = [], sl.n if sl else 0
        s.L, s.R, s.T, s.B = 78, 20, 34, 50
        s.unit, s.xu = unit, unit if xu is None else xu
        s.xt, s.yt, s.xl, s.yl, s.fmt = xt, yt, xl, yl, fmt
        g = '#2b3f6b' if dark else '#ece5d8'; a = '#8fa3d1' if dark else '#334155'
        s.txt = '#dbe5ff' if dark else '#334155'
        by = s.Y(ymin)
        X = f'<path d="M{s.L} {by:.1f}H{w - s.R + 4}" fill="none" stroke="{a}" stroke-width="2.6"/><path d="M{w - s.R + 2} {by - 6:.1f}L{w - s.R + 13} {by:.1f}L{w - s.R + 2} {by + 6:.1f}Z" fill="{a}"/>' + _t(w - s.R, h - 6, xl, fs, s.txt, 'end')
        Y = f'<path d="M{s.L} {by:.1f}V{s.T - 6}" fill="none" stroke="{a}" stroke-width="2.6"/><path d="M{s.L - 6} {s.T - 2}L{s.L} {s.T - 13}L{s.L + 6} {s.T - 2}Z" fill="{a}"/>' + _t(s.L + 12, s.T - 10, yl, fs, s.txt, 'start')
        G_ = ''
        x = xmin
        while x <= xmax + 1e-9:
            if x > xmin: G_ += f'<path d="M{s.X(x):.1f} {by - 2:.1f}V{s.T}" stroke="{g}"/>'
            X += _t(s.X(x), by + fs + 5, F(x) + s.xu, fs - 1, s.txt, w=500); x += xt
        y = ymin
        while y <= ymax + 1e-9:
            if y > ymin: G_ += f'<path d="M{s.L + 2} {s.Y(y):.1f}H{w - s.R}" stroke="{g}"/>'
            Y += _t(s.L - 12, s.Y(y) + 6, F(y) + unit, fs - 1, s.txt, 'end', 500); y += yt
        s.grid = f'<g class="grid">{G_}</g>'
        s.ax, s.ay = X, Y
        s.xs, s.ys = xs or XSAY.get(xl, ''), ys or YSAY.get(yl, '')
        s.both = both or ('שוב אותה מפה: ימינה הסיכון, למעלה התוחלת.' if xl.startswith('סיכון') else 'אותה מפה של הביטא: ימינה $β$, למעלה התוחלת.' if xl.startswith('ביטא') else s.xs)

    def X(s, x): return s.L + (x - s.x0) / (s.x1 - s.x0) * (s.w - s.L - s.R - 14)
    def Y(s, y): return s.h_ - s.B - (y - s.y0) / (s.y1 - s.y0) * (s.h_ - s.B - s.T - 12)

    def g(s, html, n=0, cls='', say='', rank=2):
        s.it.append(dict(h=html, n=n, cls=cls, say=say, rank=rank)); return s

    def _pin(s, x, y, k):
        """From the axes to the point: up from its place on the horizontal axis, across from its place on the vertical one."""
        o, lx, ly = '', F(x) + s.xu, F(y) + s.unit
        wide = lambda t: len(t) * s.fs * .6
        ticks = lambda a, b, d: [a + i * d for i in range(int((b - a) / d + 1e-9) + 1)]
        if x > s.x0 + 1e-9:
            for v in ticks(s.x0, s.x1, s.xt):
                q = F(v) + s.xu
                if q != lx and abs(s.X(v) - s.X(x)) < (wide(q) + wide(lx)) / 2 + 3: o += f'<rect x="{s.X(v) - wide(q) / 2 - 3:.1f}" y="{s.Y(s.y0) + 5:.1f}" width="{wide(q) + 6:.1f}" height="{s.fs + 5}" fill="#fff" stroke="none"/>'
        if y > s.y0 + 1e-9:
            for v in ticks(s.y0, s.y1, s.yt):
                q = F(v) + s.unit
                if q != ly and abs(s.Y(v) - s.Y(y)) < s.fs + 1: o += f'<rect x="{s.L - 16 - wide(q):.1f}" y="{s.Y(v) - s.fs * .62:.1f}" width="{wide(q) + 8:.1f}" height="{s.fs * 1.2:.1f}" fill="#fff" stroke="none"/>'
        if x > s.x0 + 1e-9: o += _halo(_t(s.X(x), s.Y(s.y0) + s.fs + 5, F(x) + s.xu, s.fs, k, w=900), s.dark) + (f'<path d="M{s.X(x):.1f} {s.Y(s.y0):.1f}V{s.Y(y):.1f}" fill="none" stroke="{k}" stroke-width="2.4" stroke-dasharray="4 6"/>' if y > s.y0 + 1e-9 else '')
        if y > s.y0 + 1e-9: o += _halo(_t(s.L - 12, s.Y(y) + 6, F(y) + s.unit, s.fs, k, 'end', 900), s.dark) + (f'<path d="M{s.L} {s.Y(y):.1f}H{s.X(x):.1f}" fill="none" stroke="{k}" stroke-width="2.4" stroke-dasharray="4 6"/>' if x > s.x0 + 1e-9 else '')
        return f'<g class="gd">{o}</g>'

    def _where(s, t, x, y):
        a = {'ס': 'סיכון', 'ב': 'ביטא'}.get(s.xl[0])
        if not a or not t: return ''
        xv = F(x) + s.xu
        return f'**{t.rstrip("?")}**: {a} {xv}, תוחלת {F(y)}{s.unit}.'.replace('−', 'מינוס ')

    def pt(s, x, y, t='', c='P', n=0, dx=14, dy=-12, a='start', r=8, sub='', star=False, hollow=False, say=None, pin=True, rank=0):
        X, Y, k = s.X(x), s.Y(y), INK[c]
        if s.dark: k = {'A': '#7db0ff', 'B': '#ff9d7e', 'M': '#ffd37a', 'F': '#6ee7c8', 'P': '#ffffff'}.get(c, k)
        g = s._pin(x, y, k) if pin and s.sl and MODE != 'pdf' else ''
        g += f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="{r + 6}" fill="{k}" opacity=".18"/><circle cx="{X:.1f}" cy="{Y:.1f}" r="{r}" fill="{"#fff" if hollow else k}" stroke="{k if hollow else "#fff"}" stroke-width="{3.4 if hollow else 2.4}"/>'
        if star: g += f'<circle class="pulse" cx="{X:.1f}" cy="{Y:.1f}" r="{r + 5}" fill="none" stroke="{k}" stroke-width="3"/>'
        if t: g += _halo(_t(X + dx, Y + dy, t, s.fs + 1, k, a, 800), s.dark)
        if sub: g += _halo(_t(X + dx, Y + dy + s.fs + 3, sub, s.fs - 1, k, a, 600), s.dark)
        return s.g(g, n, 'pop', s._where(t, x, y) if say is None else say, rank)

    def path(s, pts, c='P', n=0, dash=False, w=4, op=1, col=None, say='', rank=1):
        d = 'M' + 'L'.join(f'{s.X(x):.1f} {s.Y(y):.1f}' for x, y in pts)
        k = col or INK[c]
        return s.g(f'<path d="{d}" fill="none" stroke="{k}" stroke-width="{w}"{" stroke-dasharray=" + chr(34) + "8 7" + chr(34) if dash else ""} opacity="{op}" stroke-linecap="round" stroke-linejoin="round"/>', n, '', say, rank)

    def guide(s, x, y, n=0, c='X', lx='', ly=''):
        k = INK[c]
        g = (_halo(_t(s.X(x), s.Y(s.y0) - 8, lx, s.fs, k), s.dark) if lx else '') + f'<path d="M{s.X(x):.1f} {s.Y(s.y0):.1f}V{s.Y(y):.1f}" fill="none" stroke="{k}" stroke-width="2" stroke-dasharray="3 6"/>' + (_halo(_t(s.L + 8, s.Y(y) - 7, ly, s.fs, k, 'start'), s.dark) if ly else '') + f'<path d="M{s.L} {s.Y(y):.1f}H{s.X(x):.1f}" fill="none" stroke="{k}" stroke-width="2" stroke-dasharray="3 6"/>'
        return s.g(g, n, '', '', 0)

    def txt_(s, x, y, t, c='X', n=0, a='middle', fs=None, w=700, say='', rank=2): return s.g(_halo(_t(s.X(x), s.Y(y), t, fs or s.fs, INK[c], a, w), s.dark), n, '', say, rank)
    def zone(s, x0, y0, x1, y1, c, n=0, op=.12, say=''): return s.g(f'<rect x="{s.X(x0):.1f}" y="{s.Y(y1):.1f}" width="{s.X(x1) - s.X(x0):.1f}" height="{s.Y(y0) - s.Y(y1):.1f}" fill="{INK[c]}" opacity="{op}"/>', n, '', say)

    def arrow(s, x0, y0, x1, y1, c='X', n=0, t='', tx=0, ty=0, w=3.2, say='', rank=2):
        X0, Y0, X1, Y1 = s.X(x0), s.Y(y0), s.X(x1), s.Y(y1); L = math.hypot(X1 - X0, Y1 - Y0) or 1; ux, uy = (X1 - X0) / L, (Y1 - Y0) / L; k = INK[c]
        g = f'<path d="M{X0:.1f} {Y0:.1f}L{X1 - ux * 10:.1f} {Y1 - uy * 10:.1f}" fill="none" stroke="{k}" stroke-width="{w}" stroke-linecap="round"/><path d="M{X1:.1f} {Y1:.1f}L{X1 - ux * 14 - uy * 7:.1f} {Y1 - uy * 14 + ux * 7:.1f}L{X1 - ux * 14 + uy * 7:.1f} {Y1 - uy * 14 - ux * 7:.1f}Z" fill="{k}"/>'
        if t: g += _halo(_t((X0 + X1) / 2 + tx, (Y0 + Y1) / 2 + ty, t, s.fs, k), s.dark)
        return s.g(g, n, '', say, rank)

    def parts(s):
        """The groups of the picture. Without a slide (openers, recaps) they are plain and draw themselves when the slide opens."""
        own = sorted((x for x in s.it if not x['n']), key=lambda x: x['rank'])
        if not s.sl or MODE == 'pdf':
            return f'<g>{s.ax}</g><g>{s.ay}</g>{s.grid}' + ''.join(f'<g class="{x["cls"]}">{x["h"]}</g>' for x in own + [x for x in s.it if x['n']])
        fix = [x['n'] for x in s.it if x['n']]
        b = min([s.born] + [n - 1 for n in fix]); assert b >= 0, (s.sl.id, b)
        k = [0]
        def nx(): k[0] += 1; return round(b + k[0] / 50, 2)
        num, od = {}, {}
        if s.rep:
            nx_, ny_ = (nx(),) * 2; q = nx() if own else 0
            for i, x in enumerate(own): num[id(x)] = q; od[id(x)] = i + 3
        else:
            nx_, ny_ = nx(), nx()
            for x in own: num[id(x)] = nx()
        assert k[0] < 50, s.sl.id
        for i, x in enumerate(s.it): num.setdefault(id(x), x['n']); od.setdefault(id(x), i + 40)
        c = lambda t: f' data-cap="{_h.escape(TX(t), quote=True)}"' if t else ''
        o = f'<g class="st" data-n="{nx_}" data-o="1"{c(s.both if s.rep else s.xs)}>{s.ax}</g><g class="st" data-n="{ny_}" data-o="2"{"" if s.rep else c(s.ys)}>{s.ay}{s.grid}</g>'
        lines = [x for x in s.it if x['rank'] == 1]; rest = [x for x in s.it if x['rank'] != 1]
        s.caps = [y for y in ([s.both] if s.rep else [s.xs, s.ys]) + [x['say'] for x in s.it] if y]
        return o + ''.join(f'<g class="st {x["cls"]}" data-n="{num[id(x)]}" data-o="{od[id(x)]}"{c(x["say"])}>{x["h"]}</g>' for x in lines + rest)

    def svg(s):
        s.caps = []; p = s.parts()
        o = f'<svg class="map" dir="ltr" viewBox="0 0 {s.w} {s.h_}" role="img">{p}</svg>'
        if not s.caps: return o
        z = max(s.caps, key=lambda y: len(re.sub(r'\\\w|[*${}\[\]|]', '', y)))
        return f'<div class="mapw">{o}<div class="cap"><span class="cz">{TX(z)}</span><span class="ct"></span></div></div>'


def _halo(t, dark): return t.replace('<text ', f'<text paint-order="stroke" stroke="{"#12203f" if dark else "#fff"}" stroke-width="5" stroke-linejoin="round" ', 1)


def front(sa, ea, sb, eb, rho, w0=0.0, w1=1.0, k=60):
    """Points of the opportunity set of two assets; w is the weight of the first."""
    r = []
    for i in range(k + 1):
        w = w0 + (w1 - w0) * i / k
        v = (w * sa) ** 2 + ((1 - w) * sb) ** 2 + 2 * w * (1 - w) * rho * sa * sb
        r.append((math.sqrt(max(v, 0)), w * ea + (1 - w) * eb))
    return r


def sp(w, sa, sb, rho): return math.sqrt(max((w * sa) ** 2 + ((1 - w) * sb) ** 2 + 2 * w * (1 - w) * rho * sa * sb, 0))


class Two:
    """Two maps, one above the other, in one picture."""
    def __init__(s, a, b): s.a, s.b = a, b
    def svg(s): return f'<svg class="map" dir="ltr" viewBox="0 0 {s.a.w} {s.a.h_ + s.b.h_ + 10}" role="img"><g>' + s.a.parts() + f'</g><g transform="translate(0,{s.a.h_ + 10})">' + s.b.parts() + '</g></svg>'


def growing(stage, w=560, h=440, dark=True):
    """The map as it stands when part `stage` opens: every part adds one layer."""
    if stage == 8:
        ln = '#ffd37a' if dark else INK['M']; hh = (h - 10) // 2
        a = Map(w, hh, 24, 22, yt=8, dark=dark, yl='CML: מי יעיל?').path([(0, 4), (22, 21.6)], col=ln, w=5).pt(10, 12, 'השוק', 'M', dx=-12, dy=-12, a='end').pt(15, 8, 'אגם', 'A', dx=14, dy=6).pt(20, 16, 'ברק', 'B', dx=12, dy=18)
        b = Map(w, hh, 2.4, 22, 'ביטא, β', 'SML: מי מתומחר נכון?', .5, 8, dark=dark, xu='').path([(0, 4), (2.2, 21.6)], col=ln, w=5).pt(1, 12, 'השוק', 'M', dx=12, dy=22).pt(.5, 8, 'אגם', 'A', dx=12, dy=22).pt(1.5, 16, 'ברק', 'B', dx=12, dy=22)
        return Two(a, b)
    if stage in (6, 7):
        m = Map(w, h, 2.2, 20, 'ביטא, β', 'תוחלת תשואה, E', .5, 4, dark=dark, xu='')
        ln = '#ffd37a' if dark else INK['M']
        m.path([(0, 4), (2, 20)], col=ln, w=5)
        m.pt(0, 4, 'פיקדון', 'F', dx=14, dy=24).pt(1, 12, 'השוק', 'M', dx=12, dy=26).pt(.5, 8, 'אגם', 'A', dx=-14, dy=-14, a='end').pt(1.5, 16, 'ברק', 'B', dx=14, dy=26)
        if stage >= 7: m.pt(.9, 16.8, '', 'P', star=True).g(_t(m.X(.9) - 24, m.Y(16.8) + 6, 'זולה?', 18, '#fff' if dark else INK['P'], 'end', 800), 0)
        return m
    m = Map(w, h, 26, 20, dark=dark)
    m.pt(15, 8, 'אגם', 'A', dy=26).pt(20, 16, 'ברק' if stage > 1 or not dark else '?', 'B')
    if stage == 1:
        m.pt(0, 4, 'פיקדון', 'F', dx=16, dy=-10)
    if stage == 2:
        k = '#6ee7c8' if dark else INK['G']
        m.g(f'<path d="M{m.X(13)} {m.Y(9.4)}L{m.X(6)} {m.Y(16)}" stroke="{k}" stroke-width="5" stroke-linecap="round" stroke-dasharray="2 11"/>' + _t(m.X(7.6), m.Y(17), 'לכאן רוצה כל שונא סיכון', 18, k, 'middle', 800), 0)
    if stage == 3 and dark: m.g(_t(m.X(17.5), m.Y(11.2), '?', 46, '#ffd37a', 'middle', 900), 0); return m
    if stage >= 3: m.path(front(15, 8, 20, 16, 0), col='#ffffff' if dark else INK['P'], w=4, dash=stage == 3)
    if stage == 3: m.pt(12.5, 12, 'חצי וחצי', 'P', dx=-16, dy=-10, a='end', star=True)
    if stage == 4: m.pt(12, 10.88, '?' if dark else 'הסיכון המינימלי', 'P', dx=-16, dy=6, a='end', star=True)
    if stage == 5:
        m.path([(0, 4), (20, 20)], col='#ffd37a' if dark else INK['M'], w=5).pt(0, 4, 'פיקדון', 'F', dx=16, dy=22).pt(10, 12, 'השוק', 'M', dx=-14, dy=-12, a='end', star=True)
    return m
