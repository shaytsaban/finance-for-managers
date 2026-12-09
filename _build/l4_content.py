# Lesson 4 content (9.12.2026): completing unit 5, then unit 6, building the cash flows of a project. Run with LESSON=4.
# Built 2026-11-26 after the lecturer's review of lesson 3. What did not happen in meeting 3 comes first, in order:
# loans as projects, a project with a subsidized loan, two NPV curves on one set of axes, the profitability index.
# Then the rest of assignment 02 and all of unit 6. Sources: his unit 6 lecture notes (Lecture 5 Only - Unit 6 - CF 10.5.2026),
# the unit 6 exercises and solutions (יחידה 6-2), the formula sheet of units 5 and 6, assignment 02 (2027א) and its solution.
# No assignment question appears as it is: every parallel has another story, other numbers and a small change in structure.
# The look (l4_lib.py, deck4.css): every calculation is a grid, formula on top and its application under it, one row per
# click; one slide per part of a question; graphs inside the solution wherever the shape answers the question.
LESSON = dict(n=4, title='השלמות ביחידה 5 ובניית תזרימי מזומנים', h1=('השלמות ביחידה 5', 'ובניית תזרימי המזומנים'),
              sub='יחידה 5: הלוואות, פרויקט עם הלוואה מסובסדת, שתי עקומות ונקודת פישר, מדד הרווחיות. יחידה 6: תזרימים רלוונטיים, פחת ומגן מס, רווח הון, הון חוזר ודוגמה מסכמת.',
              chips=[], cover_sub='', cover_meta='',
              end_h='היחידה הבאה בקורס', end_p='עד אז: מטלה 02, להגשה עד $20.12.2026$, והתרגול לבית של יחידות 5 ו-6.',
              home_from=13)
TOTAL_PARTS = 15
SPLITS_FILE = 'splits4.json'
CONN = {}
exec(R('core.py'))
exec(R('l3_lib.py'))
exec(R('l4_lib.py'))


def rcard(n, t, d, m, go):
    return f'<button class="rcard" data-go="{go}"><div class="n">{n}</div><b>{t}</b><span>{TX(d)}</span><em>{m}</em></button>'


# ================================================================ opening
SL.append(dict(id='s-title', title='פתיחה', kind='title', part=None, h=LESSON['title'], body='', cls='', kick=None))
import os as _os
for _f in (_os.environ.get('L4FILES') or 'l4_a.py,l4_b.py,l4_c.py,l4_d.py,l4_e.py,l4_f.py,l4_g.py,l4_h.py').split(','):
    if _os.path.exists(_os.path.join(H, _f)):
        exec(R(_f))

# ================================================================ glossary (the drawer and the PDF)
G = {}
exec(R('l4_gloss.py'))
