# Plain text of the deck in click order, for reading and review: python3 dump.py > deck.txt
import re, os, sys, html
sys.argv = ['build.py', 'none']; exec(open('build.py', encoding='utf8').read())
from html.parser import HTMLParser


class P(HTMLParser):
    """Text by click number."""
    def __init__(s): super().__init__(); s.st = [0]; s.out = {}; s.cls = []
    def handle_starttag(s, t, a):
        if t in ('br', 'path', 'circle', 'line', 'rect', 'input', 'stop'):
            if t == 'br': s.add(' ')
            return
        a = dict(a); c = a.get('class') or ''; n = s.st[-1]
        if 'st' in c.split() and 'data-n' in a: n = int(a['data-n'])
        s.st.append(n); s.cls.append((t, c))
        if c == 'fr': s.add('[')
        if t == 'sup': s.add('^')
        if c == 'rt': s.add('')
        if t in ('td', 'th'): s.add(' | ')
        if t in ('tr', 'p', 'h4', 'button') or re.search(r'\b(bd|pp|qs|qa|ec|ln|df|dx|cm|rw|sp|kd|ti|et|dh|qh|lab)\b', c): s.add('\n')
        if 'lab' in c.split(): s.add('[מעבדה אינטראקטיבית: ' + a.get('data-lab', '') + ']')
    def handle_endtag(s, t):
        if t in ('br', 'path', 'circle', 'line', 'rect', 'input', 'stop') or len(s.st) < 2: return
        tt, c = s.cls.pop()
        if c == 'fr': s.add(']')
        if t in ('small', 'b', 'div', 'i', 'h2', 'button') and tt == t: s.add(' ')
        s.st.pop()
        if s.cls and s.cls[-1][1] == 'fr' and tt == 'span' and s.out.get(s.st[-1], '').count('[') and not s.out[s.st[-1]].endswith('/ '): s.add(' / ')
    def add(s, x): s.out[s.st[-1]] = s.out.get(s.st[-1], '') + x
    def handle_data(s, d): s.add(d.replace('\u200b', ''))


for i, sl in enumerate(SLIDES):
    h = slide(sl); p = P(); p.feed(h)
    print(f'\n===== שקף {i + 1} [{sl.id}] {re.sub("<[^>]+>", "", sl.title)}')
    for n in sorted(p.out):
        t = re.sub(r'\n\s*\n+', '\n', re.sub(r'[ \t]+', ' ', p.out[n].replace(' / ]', ']'))).strip()
        if t: print(('' if n == 0 else f'[לחיצה {n}] ') + t)
