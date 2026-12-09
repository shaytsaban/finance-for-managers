# The formula sheet of lessons 3 and 4 as a printable A4 PDF: lectures/lecture-4/formulas.pdf (David, headless Chrome).
import os, re, shutil, subprocess, sys, tempfile
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
from lib import M, TX, _braces
R = lambda f: open(os.path.join(H, f), encoding='utf8').read()
exec(R('l4_fx.py'))


def M4(s):
    roots = []
    while '√{' in s:
        i = s.find('√{'); inner, j = _braces(s, i + 1); roots.append(M4(inner)); s = s[:i] + f'§{len(roots) - 1}§' + s[j:]
    h = M(s)
    for n, r in enumerate(roots): h = h.replace(f'§{n}§', f'<span class="sq">√<span class="sqx">{r}</span></span>')
    return h


def T(rows):
    return ('<table><tr><th>הכלי</th><th>הנוסחה</th><th>כלל ההחלטה או הערה</th></tr>'
            + ''.join(f'<tr><td class="t">{TX(t)}</td><td class="f"><span dir="ltr">{M4(f)}</span></td><td>{TX(n)}</td></tr>' for t, f, n in rows) + '</table>')


CSS = '''@font-face{font-family:"David";src:url("david.ttf");font-weight:400}@font-face{font-family:"David";src:url("davidbd.ttf");font-weight:700}
@page{size:A4;margin:11mm 11mm 11mm 11mm}*{box-sizing:border-box}html{direction:rtl}body{font-family:"David";font-size:10.6pt;color:#16213a;margin:0}
h1{font-size:17pt;margin:0 0 1mm;color:#1b2d55}.sub{color:#5d6a86;margin:0 0 3mm;font-size:10pt}h2{font-size:12.5pt;margin:3mm 0 1.2mm;color:#c4421f}
table{border-collapse:collapse;width:100%;break-inside:auto}th{background:#1b2d55;color:#fff;padding:1mm 1.6mm;text-align:right;-webkit-print-color-adjust:exact;print-color-adjust:exact}
td{border-bottom:.25mm solid #e4dccd;padding:.9mm 1.6mm;vertical-align:middle}tr{break-inside:avoid}td.t{font-weight:700;white-space:nowrap;color:#1b2d55}td.f{text-align:center;white-space:nowrap;direction:ltr}
.frac{display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;margin:0 .6mm;font-size:.92em}.frac>span{padding:0 1mm}.frac>span:first-child{border-bottom:.25mm solid currentColor}
.m,.n{direction:ltr;unicode-bidi:isolate}.sqx{border-top:.25mm solid currentColor}.mh{font-family:"David"}
.ws{columns:2;column-gap:8mm;margin:1mm 0 0;padding-right:5mm}.ws li{margin:0 0 .4mm}.note{background:#fff3d6;border-right:1.2mm solid #f0b429;padding:1.2mm 2.4mm;margin-top:3mm;-webkit-print-color-adjust:exact;print-color-adjust:exact}'''
body = ('<h1>' + TX('דף נוסחאות: מצגות 3 ו-4, יחידות 5 ו-6') + '</h1><p class="sub">' + TX('מימון למנהלות ומנהלים, קורס 13005 · ד״ר שי צבאן · בסימון של דף הנוסחאות של הקורס: $I_{0}$ השקעה, $CF$ תזרים, $r$ מחיר ההון, $T_{c}$ שיעור המס, $D$ פחת, $IB$ ערך בספרים, $IM$ ערך שוק, $W$ הון חוזר.') + '</p>'
        + '<h2>' + TX('יחידה 5: ענ״נ, שת״פ, בחירה בין פרויקטים') + '</h2>' + T(FX_U5)
        + '<h2>' + TX('יחידה 6: בניית תזרימי המזומנים') + '</h2>' + T(FX_U6)
        + '<h2>' + TX('סדר השורות בנייר העבודה') + '</h2><ol class="ws">' + ''.join(f'<li>{TX(x)}</li>' for x in WS_ROWS) + '</ol>'
        + '<p class="note">' + TX('דף הנוסחאות מסכם, ואינו מחליף את המצגות. מצאו זמן לעבור על מצגות 3 ו-4 במלואן, כולל התרגול לבית.') + '</p>')
page = f'<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><title>דף נוסחאות</title><style>{CSS}</style></head><body>{body}</body></html>'
for bad in ('—', '־'):
    assert bad not in page, bad
d = tempfile.mkdtemp(dir=os.environ.get('TMPDIR'))
for f in ('david.ttf', 'davidbd.ttf'):
    shutil.copy(os.path.join(H, '..', '..', 'iit-build', 'fonts', f), d)
p = os.path.join(d, 'f.html'); open(p, 'w', encoding='utf8').write(page)
out = os.path.abspath(os.path.join(H, '..', 'lectures', 'lecture-4', 'formulas.pdf'))
subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '--headless=new', '--disable-gpu', '--no-sandbox', f'--user-data-dir={d}/p',
                '--no-pdf-header-footer', '--virtual-time-budget=5000', f'--print-to-pdf={out}', 'file://' + p], capture_output=True, timeout=120)
import fitz
doc = fitz.open(out)
print('pages', len(doc), 'bytes', os.path.getsize(out))
doc[0].get_pixmap(dpi=70).save(os.path.join(os.environ.get('SHOT', d), 'formulas_p1.png'))
