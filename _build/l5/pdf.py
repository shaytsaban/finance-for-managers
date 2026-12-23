# Lesson 5 PDFs: the full summary (same content as the deck, solutions open) and the formula sheet. python3 build.py pdf
import shutil, subprocess, tempfile
PCSS = '''@font-face{font-family:"David";src:url("david.ttf");font-weight:400}@font-face{font-family:"David";src:url("davidbd.ttf");font-weight:700}
@page{size:A4;margin:14mm 14mm 14mm}
*{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}html{direction:rtl}body{font-family:"David";font-size:11.4pt;line-height:1.34;color:#16213a;margin:0}
b,strong{font-weight:700}button{font:inherit;border:0;background:none;padding:0;color:inherit}
.cover{padding:4mm 0 3mm;border-bottom:3px solid #16213a;margin-bottom:4mm}.cover h1{font-size:25pt;margin:0;line-height:1.1}.cover p{margin:1.4mm 0 0;font-size:12pt}
h2.part{font-size:19pt;margin:6mm 0 1mm;padding:1.6mm 4mm;background:#16213a;color:#fff;border-radius:2.5mm;break-after:avoid}
.part.sub{background:#0e7490;font-size:15pt}
.fc2,.fks,.fl,.kn{display:block}.asm,.fq,.fq2{font-weight:700}.fq{font-size:13pt;margin:1mm 0}.fk{border:.3mm solid #cfd6e4;border-radius:2mm;padding:1mm 2.6mm;margin:0 0 1.4mm;break-inside:avoid}.fa{font-weight:700;color:var(--pc)}.ff{display:inline-block;margin-inline-end:5mm}.ff small{color:#475569;margin-inline-end:2mm}.fw{display:grid;grid-template-columns:50mm 1fr;gap:3mm;border-top:.25mm solid #e2dccd;padding:.5mm 0}.fm small{margin-inline-start:3mm;color:#475569}.fk p{margin:.3mm 0}.go,.tl{display:none}.lf0 .go,.kc button{display:inline-block;margin-inline-end:3mm}.kr{margin-bottom:1.6mm}.ku{display:block}.kc i{font-style:normal;color:#475569;margin-inline-start:1mm}.fcs{grid-template-columns:1fr 1fr!important}.qz .qn{display:none}.two2{display:block}.big4 button{display:block}
.pq{color:#475569;margin:0 0 2mm;break-after:avoid}
section{margin:0 0 4mm;padding-top:1.2mm;border-top:.4mm solid #ddd3c0}
h3{font-size:14pt;margin:0 0 1.4mm;color:var(--pc);break-after:avoid}h3 small{font-size:10pt;color:#64748b;font-weight:400;margin-inline-start:2mm}
.co,.tp,.bt,.cols{display:block}.co>*,.tp>*,.bt>*{margin:0 0 1.6mm}
.n,.m{direction:ltr;unicode-bidi:isolate;white-space:nowrap}.m{font-weight:700}.mh{unicode-bidi:isolate;direction:rtl}
sup,sub{font-size:.68em;line-height:0}.fr{display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;line-height:1.12;margin:0 .14em}.fr>span{padding:.08em .28em 0}.fr>span:first-child{border-bottom:1.4px solid currentColor;padding:0 .28em .06em}.rt{white-space:nowrap;display:inline-flex;align-items:stretch;vertical-align:middle;line-height:1.2}.rt>svg{width:.6em;height:auto;align-self:stretch;flex:none;overflow:visible}.rt>svg path{fill:none;stroke:currentColor;stroke-width:1.4;vector-effect:non-scaling-stroke;stroke-linejoin:round}.rt>span{border-top:1.4px solid currentColor;padding:.06em .12em 0;margin-inline-start:-1px}.sp .ltr{direction:ltr;unicode-bidi:isolate}
.cA{color:#1d4ed8}.cB{color:#b93a14}.cC{color:#6d28d9}.cD{color:#0e7490}.cM{color:#855408}.cF{color:#0b6b52}.cR{color:#a3154e}.cX{color:#475569}.cP{color:#16213a}
.term{font-weight:700}
.bd{display:flex;gap:2mm;align-items:baseline;border-radius:2mm;padding:1mm 2.6mm;border:.3mm solid #d8d0bf;background:#fbfaf6;break-inside:avoid}.bl{flex:none;font-size:9.6pt;background:#16213a;color:#fff;border-radius:1.4mm;padding:0 1.8mm}.bd.trap{background:#fdeceb}.bd.trap .bl{background:#b91c1c}.bd.ok{background:#e3f6ea}.bd.ok .bl{background:#15803d}.bd.learn{background:#e6f7f4}.bd.learn .bl{background:#0b7a70}.bd.key{background:#e9edf5}
.df{border:.3mm solid #cfd6e4;border-radius:2mm;padding:1.2mm 2.8mm;break-inside:avoid}.dh{display:flex;gap:2.4mm;align-items:baseline}.dh b{font-size:12.6pt;color:var(--pc)}.dh i{font-style:normal;color:#64748b;font-size:9.6pt;margin-inline-start:auto}.df p{margin:.3mm 0}.dx{display:flex;gap:2mm;font-size:11pt}.dx b{color:#0b7a70;flex:none}
.qc{border:.4mm solid #16213a;border-radius:2mm;overflow:hidden;break-inside:avoid}.qh{background:#16213a;color:#fff;padding:.6mm 2.8mm}.qh i{display:none}.qs{padding:1.2mm 2.8mm .6mm}.tis{display:flex;flex-wrap:wrap;gap:1.4mm;padding:.4mm 2.8mm 1mm}.tis.row{padding:0}.ti{border-inline-start:1mm solid #94a3b8;background:#f1f4f9;border-radius:1mm;padding:.3mm 2mm}.ti small{display:inline;font-size:9.6pt;color:#475569;margin-inline-end:1.6mm}.qa{background:#fff1cf;padding:.8mm 2.8mm;display:flex;gap:2mm}.qa>b{flex:none;font-size:9.6pt;background:#855408;color:#fff;border-radius:1.4mm;padding:0 1.8mm;height:fit-content}.qa span{font-weight:700}
.ec{display:flex;align-items:stretch;justify-content:center;gap:1.2mm;break-inside:avoid;padding:.6mm 0}.el,.eo{align-self:center;font-size:13pt;font-weight:700}.et{border:.3mm solid #b9c3d6;border-radius:2mm;background:#f8fafd;padding:.6mm 2.2mm;text-align:center}.ew{font-size:9.6pt;color:#475569;font-weight:700}.eu{border-top:.25mm dashed #94a3b8;margin-top:.4mm;padding-top:.4mm}.ev{font-size:13pt}.er{align-self:center}.er .m{background:#16213a;color:#fff;border-radius:1.6mm;padding:.4mm 2.4mm;font-size:13pt}.er .m *{color:#fff}
.ln{display:flex;gap:3mm;align-items:center;break-inside:avoid;margin-bottom:.8mm!important}.lb{flex:none;width:44mm;color:#334155;font-weight:700;font-size:10.8pt}.lm{flex:1;text-align:left;font-size:12pt}.lp{margin-right:1.2mm}.lp.res{background:#16213a;color:#fff;border-radius:1.4mm;padding:0 1.8mm}.lp.res *{color:#fff}
table{width:100%;border-collapse:collapse;break-inside:avoid;font-size:10.8pt}th{background:#e9edf5;padding:.7mm 1.6mm;border:.25mm solid #b9c3d6;font-size:10pt}td{padding:.7mm 1.6mm;border:.25mm solid #cfd6e4;text-align:center}td.rh{text-align:right;font-weight:700}.tf td{background:#f6f1e6;font-weight:700}td.hit{background:#fff4d6}td.g{background:#e3f6ea}td.r{background:#fdeceb}td.y{background:#fff6dd}
.map,.fig{display:block;width:96mm!important;margin:0 auto 1.6mm!important;break-inside:avoid;border:.25mm solid #ddd3c0;border-radius:2mm}.fig{width:120mm!important}svg{direction:ltr}svg text{font-family:"David";direction:ltr;unicode-bidi:normal}svg text[direction=rtl]{direction:rtl}.pulse{display:none}
.mc{display:block}.o{display:flex;gap:2mm;text-align:right;padding:.3mm 2mm;width:100%}.o em{display:none}.o.correct{background:#e3f6ea;border-radius:1.4mm;font-weight:700}.o.correct:after{content:"✓";color:#15803d}
.mr{display:grid;grid-template-columns:66mm 1fr;gap:3mm;border-bottom:.25mm solid #e2dccd;padding:.5mm 0;break-inside:avoid}.mr .vd{margin-inline-start:2mm}i.land{display:none}.pair{display:block}.pair>*{margin:0 0 1.2mm}
.cm{display:flex;gap:2mm;break-inside:avoid;margin-bottom:.9mm!important}.cl{flex:none;width:5mm;color:var(--pc)}.cw{font-weight:700}.vd.ok{color:#15803d}.vd.no{color:#b91c1c}
.rw{display:grid;grid-template-columns:1.2fr auto 1fr;gap:3mm;border-bottom:.25mm solid #e2dccd;padding:.7mm 0;break-inside:avoid}.rt1{font-weight:700}.cb{display:none}.cb.ok{display:inline;color:#0b6b52;font-weight:700}.ry{color:#334155}
.sp{display:flex;gap:2mm;break-inside:avoid;margin-bottom:.8mm}.sp i{font-style:normal;font-weight:700;color:var(--pc)}.cards{display:grid;gap:2mm}.kd{border:.3mm solid #cfd6e4;border-radius:2mm;padding:1mm 2.4mm;break-inside:avoid}.kd h4{margin:0;font-size:11.4pt}.kd p{margin:.2mm 0;font-size:10.8pt}.ppl{display:grid;grid-template-columns:repeat(3,1fr);gap:2mm}.pr{border:.3mm solid #cfd6e4;border-radius:2mm;padding:1mm 2mm;text-align:center;break-inside:avoid}.pr h4,.pr p{margin:0}.fc{font-size:17pt}.gen{font-size:9.4pt;color:#64748b}.pk{font-weight:700}
.flow{display:flex;gap:1.6mm;break-inside:avoid}.flow>div{flex:1;border:.3mm solid #cfd6e4;border-radius:2mm;padding:1mm 2mm;text-align:center}.flow>i{align-self:center;font-style:normal}.flow b{display:block}.mm>div{border:.3mm solid #cfd6e4;border-radius:2mm;padding:2mm 4mm;text-align:center;break-inside:avoid}.mm svg{display:none}.a,.b{font-weight:700}.go{font-weight:700}
.fms .m{display:block}.fms.row .m{display:inline-block;margin:0 1.4mm}.ch{break-inside:avoid;margin-bottom:2.4mm}.ch h3{font-size:12pt;margin:0;padding:.4mm 2mm;background:#e9edf5;border-radius:1.2mm}.as{margin:.4mm 0;font-size:10pt;color:#475569}.ch td{vertical-align:middle}.ch td:first-child{width:52mm}.a2{width:44mm}.fm{text-align:center;background:#f8fafd}.fm small{display:block;font-size:9.6pt;color:#475569}.lp.res:has(.fr){display:inline-block;padding:.5mm 1.6mm}
.tight{font-size:10.6pt;margin-bottom:2.4mm}.tight table{font-size:10.2pt}.tight td{padding:.35mm 1.4mm}.tight .co>*{margin-bottom:1mm}
.stopm{background:#c2410c;color:#fff;font-weight:700;font-size:13pt;border-radius:2mm;padding:1.4mm 4mm;margin:2mm 0 4mm;text-align:center;break-inside:avoid}
.gl p{margin:0 0 1.2mm;break-inside:avoid}.gl b{color:#0b5a50}'''


def printpdf(bodies, css, out, title, numbers=True):
    """Every body is printed on its own (little memory), the pieces are joined, page numbers are stamped at the end."""
    import fitz
    d = tempfile.mkdtemp(dir=os.environ.get('TMPDIR'))
    for f in ('david.ttf', 'davidbd.ttf'): shutil.copy(os.path.join(UP, '..', '..', 'iit-build', 'fonts', f), d)
    jobs = []
    for i, body in enumerate(bodies):
        page = f'<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><title>{title}</title><style>{css}</style></head><body>{body}</body></html>'
        guard(page); p = os.path.join(d, f'{i}.html'); open(p, 'w', encoding='utf8').write(page); jobs += [p, p[:-4] + 'pdf']
    subprocess.run(['nice', 'node', os.path.join(H, 'print.mjs')] + jobs, check=True, timeout=300)
    doc = fitz.open()
    ns = []
    for i in range(len(bodies)):
        one = fitz.open(os.path.join(d, f'{i}.pdf')); ns.append(len(one)); doc.insert_pdf(one)
    if numbers:
        for i, pg in enumerate(doc):
            pg.insert_font(fontname='dv', fontfile=os.path.join(d, 'david.ttf')); pg.insert_text((pg.rect.width / 2 - 5, pg.rect.height - 20), str(i + 1), fontname='dv', fontsize=10, color=(.36, .42, .53))
    doc.set_metadata({'title': title, 'author': 'ד״ר שי צבאן'})
    os.makedirs(OUT, exist_ok=True); o = os.path.abspath(os.path.join(OUT, out)); doc.save(o, garbage=4, deflate=True, deflate_fonts=True)
    shutil.rmtree(d, ignore_errors=True); print(out, 'pages', len(doc), 'bytes', os.path.getsize(o))
    return ns


def flat(s):
    """A slide for print: both columns in reading order. A lab slide keeps only its definitions and its rule."""
    keep = lambda x: x if isinstance(x, str) else x.svg()
    if any(isinstance(x, str) and 'class="lab"' in x for v in s.c.values() for x in v):
        its = [x for k in ('top', 0, 1, 'bot') for x in s.c.get(k, []) if isinstance(x, str) and re.match(r'<div class="(st )?(df|bd key|bd trap)', x)]
        return ''.join(its) if its else ''
    o = []
    for k in ('top', 0, 1, 'bot'): o += [keep(x) for x in s.c.get(k, [])]
    # the question card and its choices first, then figures and working
    return '<div class="co">' + ''.join(sorted(o, key=lambda x: 0 if 'class="qc"' in x[:20] else 1 if 'class="mc"' in x[:16] else 2)) + '</div>'


def summary():
    b = f'<div class="cover"><h1>{TX(LESSON["title"])}</h1><p>{TX("סיכום שיעור 5 · יחידות 7 עד 9 · " + COURSE + ", קורס 13005")}</p><p>{TX("ד״ר שי צבאן · האוניברסיטה הפתוחה · סמסטר 2027א. כל תוכן המצגת, עם פתרונות מלאים.")}</p></div>'
    bs, hg = [], None
    for s in SLIDES:
        if s.kind == 'raw': continue
        if s.kind == 'opener' and s.part in (3, 4, 5, 6, 8, 9): bs.append(b); b = ''
        pc = PC.get(s.part or 0, '#16213a')
        if s.kind == 'opener': b += f'<h2 class="part">{"" if s.home else TX(f"חלק {s.part}: ")}{s.h}</h2><p class="pq">{TX(s.oq)}</p>'; continue
        if s.id in ('s-route', 'c-meme', 'g-meme') or s.id.startswith('z-f') and s.id != 'z-f5' or s.id == 'z-choose': continue
        if s.grp is not None and s.grp != hg:
            if hg is not None: bs.append(b); b = ''
            hg = s.grp; b += f'<h2 class="part sub">{TX(HNAME[hg])}</h2>'
        if s.id == 'f-flow2': continue  # the printed chart of this topic is one table
        fl = next((k for k, v in FLOWS.items() if v['slide'] == s.id), None)
        f = chart_txt(fl) if fl else flat(s)
        if s.id == STOP['next']: b += f'<p class="stopm">{TX("עד כאן הגענו במפגש 5, 23.12.2026. מכאן ממשיכים במפגש הבא.")}</p>'
        if f: b += f'<section class="{"tight" if s.id in ("z-map1", "z-map2", "z-know") else ""}" style="--pc:{pc}"><h3>{TX(s.h)}<small>{TX(s.kick)}</small></h3>{f}</section>'
    b += '<h2 class="part">מילון המושגים</h2><div class="gl">' + ''.join(f'<p><b>{g["h"]}</b> ({g["en"]}). {TX(g["p"])} {TX(g["f"])} <b>דוגמה:</b> {TX(g["ex"])} <b>שימו לב:</b> {TX(g["tr"])}</p>' for g in G.values()) + '</div>'
    return printpdf([fill(x) for x in bs + [b]], PCSS, 'summary.pdf', 'סיכום שיעור 5')


FCSS = '''@font-face{font-family:"David";src:url("david.ttf");font-weight:400}@font-face{font-family:"David";src:url("davidbd.ttf");font-weight:700}
@page{size:A4;margin:10mm 11mm}*{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}html{direction:rtl}body{font-family:"David";font-size:11pt;line-height:1.18;color:#16213a;margin:0}
h1{font-size:17pt;margin:0}.s{color:#475569;margin:0 0 1.6mm}h2{font-size:12.4pt;margin:2.6mm 0 .8mm;padding:.6mm 2.6mm;background:var(--c);color:#fff;border-radius:1.4mm;break-after:avoid}h2.nb{break-before:page;margin-top:0}
table{width:100%;border-collapse:collapse}tr{break-inside:avoid}td{border:.25mm solid #cfd6e4;padding:.55mm 1.6mm;vertical-align:middle}.ft td:nth-child(1){width:31mm;font-weight:700}.ft td:nth-child(2){width:62mm;text-align:center;background:#f8fafd;font-size:11.6pt}.ft td:nth-child(3){width:48mm;font-size:10.4pt}.ft td:nth-child(4){font-size:10.4pt}
.ch{break-inside:avoid;margin-bottom:2.4mm}.ch h3{font-size:12pt;margin:0;padding:.4mm 2mm;background:#e9edf5;border-radius:1.2mm}.as{margin:.4mm 0;font-size:10pt;color:#475569}.ch td:first-child{width:52mm}.a2{width:44mm}.fm{text-align:center;background:#f8fafd}.fm small{display:block;font-size:9.6pt;color:#475569}
.fms .m{display:block}.fms.row .m{display:inline-block;margin:0 1.4mm}.n,.m{direction:ltr;unicode-bidi:isolate;white-space:nowrap}.m{font-weight:700}.mh{unicode-bidi:isolate;direction:rtl}sup,sub{font-size:.68em;line-height:0}.fr{display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;line-height:1.08;margin:0 .14em}.fr>span{padding:.08em .26em 0}.fr>span:first-child{border-bottom:1.3px solid currentColor;padding:0 .26em .06em}.rt{white-space:nowrap;display:inline-flex;align-items:stretch;vertical-align:middle;line-height:1.2}.rt>svg{width:.6em;height:auto;align-self:stretch;flex:none;overflow:visible}.rt>svg path{fill:none;stroke:currentColor;stroke-width:1.4;vector-effect:non-scaling-stroke;stroke-linejoin:round}.rt>span{border-top:1.4px solid currentColor;padding:.06em .12em 0;margin-inline-start:-1px}.sp .ltr{direction:ltr;unicode-bidi:isolate}
.two{columns:2;column-gap:6mm}.two p{margin:0 0 .8mm;break-inside:avoid}'''
def chart_txt(fid):
    """A decision chart in print: the question, and under it every answer with its formula."""
    f = FLOWS[fid]
    m = lambda k: fml(FORM[k][2] if k in FORM else k, True)
    o = f'<div class="ch"><h3>{TX(f["q"])}</h3><p class="as">{TX("ההנחות: " + f["asm"])}</p><table>'
    for _, ans, _, x, y in f['kids']:
        if isinstance(y, list):
            for n, (_, a2, _, k2, nt) in enumerate(y): o += '<tr>' + (f'<td rowspan="{len(y)}"><b>{TX(ans)}</b><br>{TX(x)}</td>' if n == 0 else '') + f'<td class="a2">{TX(a2)}</td><td class="fm">{m(k2)}{"<small>" + TX(nt) + "</small>" if nt else ""}</td></tr>'
        else: o += f'<tr><td colspan="2"><b>{TX(ans)}</b></td><td class="fm">{"<br>".join(m(k) for k in x)}{"<small>" + TX(y) + "</small>" if y else ""}</td></tr>'
    return o + '</table></div>'


def formulas():
    b = f'<h1>{TX("דף נוסחאות: יחידות 7 עד 9")}</h1><p class="s">{TX(COURSE + ", קורס 13005 · ד״ר שי צבאן · כל דוגמה לקוחה מהמצגת של שיעור 5")}</p>'
    for g, c in ((1, '#0f766e'), (2, '#1d4ed8'), (3, '#9a3412'), (4, '#9d174d')):
        b += f'<h2 style="--c:{c}">{TX(FG[g])}</h2><table class="ft">' + ''.join(f'<tr><td>{TX(v[1])}</td><td>{fml(v[2])}</td><td>{TX(v[3])}</td><td>{TX(v[4])}</td></tr>' for v in FORM.values() if v[0] == g) + '</table>'
    b += f'<h2 class="nb" style="--c:#16213a">{TX("איזו נוסחה מתאימה? שבעת תרשימי הזרימה")}</h2><div class="chs">' + ''.join(chart_txt(x) for x in FLOWS) + '</div>'
    b += f'<h2 style="--c:#b91c1c">{TX("שמונה טעויות נפוצות")}</h2><div class="two">' + ''.join(f'<p><b>{i + 1}. {t}.</b> {TX(x)}</p>' for i, (t, x, _) in enumerate(TR)) + '</div>'
    return printpdf([fill(b)], FCSS, 'formulas.pdf', 'דף נוסחאות, יחידות 7 עד 9', False)


if len(sys.argv) < 3 or 'formulas' in sys.argv: formulas()
if len(sys.argv) < 3 or 'summary' in sys.argv: summary()
if len(sys.argv) < 3 or 'exercises' in sys.argv: exec(R('ex.py')); exercises()
