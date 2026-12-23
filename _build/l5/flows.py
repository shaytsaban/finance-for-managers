# Decision charts: which formula, when, and under which assumptions. The charts are data, so every question of the deck can be run through them.
# A branch: (id, answer in the question's words, condition on the facts, formulas, note) or, with a further question, (id, answer, condition, question, [branches]).
FLOWS = {
    'a': dict(slide='b-fa', q='אילו נתונים קיבלתם על הנכס?', asm='נכס אחד. ההסתברויות של כל המצבים מסתכמות ל-1.', kids=[
        ('a1', 'טבלת מצבים והסתברויות', "data == 'states'", ['ev', 'var', 'sd'], 'שני מספרים מתארים את הנכס. דרך קצרה לשונות: $Σ p × x^{2} - E^{2}$'),
        ('a2', 'תשואות של שנים קודמות, בלי הסתברויות', "data == 'past'", ['hist', 'ev', 'var'], 'כל שנה מקבלת אותו משקל, וממשיכים כרגיל.'),
        ('a3', 'מחיר היום, ותקבולים אפשריים בשקלים', "data == 'payoffs'", ['miss', 'ev', 'var'], 'משלימים מצב חסר, מחשבים תשואה לכל מצב, ואז תוחלת וסיכון.'),
        ('a5', 'מחירים ודיבידנד, בלי הסתברויות', "data == 'prices'", ['ret', 'reinv'], 'הדיבידנד הושקע מחדש? סופרים גם את המניות שנוספו.'),
        ('a4', 'שווי של חברה, ויש לה חוב', "data == 'debt'", ['own', 'ev'], 'מחשבים תקבול לבעלים בכל מצב, ואז תוחלת.')]),
    'b': dict(slide='b-fb', q='האם הטווחים של שתי החלופות חופפים?', asm='בוחרים חלופה אחת. יש יותר משתיים? משווים זוג אחרי זוג, ומוחקים את הנחותות. בשאלות על תיקים, אם לא נאמר אחרת, המשקיע שונא סיכון.', kids=[
        ('b1', 'לא. התוצאה הגרועה של האחת טובה מהטובה של האחרת', "overlap == 'no'", ['dom'], 'סיימנו. סוג המשקיע אינו משנה.'),
        ('b3', 'כן, אבל בכל אחד מהמצבים אותה חלופה נותנת יותר', "overlap == 'state'", ['state'], 'גם כאן סיימנו. שתי החלופות חייבות להיות תלויות באותו מצב.'),
        ('b2', 'כן, או שנתונים רק תוחלת וסיכון', "overlap == 'yes'", 'מי המשקיע?', [
            ('b21', 'אדיש לסיכון, מקסימום תוחלת', "who == 'neutral'", '~בוחרים בתוחלת הגבוהה', ''),
            ('b22', 'שונא סיכון, תוחלת שונות', "who == 'averse'", 'mv', 'גם התוחלת וגם הסיכון גבוהים יותר? אין הכרעה.'),
            ('b24', 'אוהב סיכון', "who == 'seeker'", '~באותה תוחלת, בוחרים בסיכון הגבוה', '')])]),
    'c': dict(slide='c-flow', q='כמה נכסים מסוכנים יש בתיק?', asm='המשקלים נתונים, וסכומם 1. מכרו מניה בחסר, כמו שנלמד בחלק 4? המשקל שלה שלילי: הסכום שנמכר, במינוס, חלקי ההון. פיקדון נוסף אינו משנה את משקלי המניות. התוחלת היא תמיד $W_{A} × E(r_{A}) + W_{B} × E(r_{B})$', kids=[
        ('c1', 'אחד, והיתר בפיקדון', "risky == 1", ['rfp'], 'הפיקדון אינו זז, ולכן אינו תורם סיכון.'),
        ('c2', 'שניים', "risky == 2", 'מה ידוע על הקשר ביניהם?', [
            ('c21', 'מתאם 1', "rho == 1", 'r1', ''),
            ('c22', 'מתאם 0', "rho == 0", 'r0', ''),
            ('c23', 'מתאם מינוס 1', "rho == -1", 'rm1', ''),
            ('c24', 'מתאם אחר, או שונות משותפת', "rho == 'other'", 'vp', 'נתון מתאם? קודם $Cov = ρ × σ_{A} × σ_{B}$'),
            ('c25', 'לא נתון, אבל יש טבלת מצבים', "rho == 'table'", 'cov', 'מחשבים קודם את $Cov$, וחוזרים שורה אחת למעלה.')]),
        ('c3', 'שלושה', "risky == 3", ['vp3'], 'שלוש שונויות, ושלושה זוגות שכל אחד נספר פעמיים.'),
        ('c4', 'הרבה מניות דומות, במשקל שווה', "risky == 'n'", ['vn'], 'החלק הפרטי נעלם, והמשותף נשאר.')]),
    'd': dict(slide='d-flow', q='שני נכסים מסוכנים. מה מחפשים?', asm='יש רק שני נכסים מסוכנים, ואין פיקדון. יש פיקדון ותיק שוק? עוברים לתרשים של ה-CML. נתון מתאם? קודם $Cov = ρ × σ_{A} × σ_{B}$', kids=[
        ('d1', 'התיק עם הסיכון המינימלי', "find == 'min'", 'מה המתאם?', [
            ('d11', 'מינוס 1', "rho == -1", 'minz', 'הסיכון יורד ל-0.'),
            ('d12', 'כל מתאם אחר', "rho != -1", 'minw', 'סיכונים שווים: תמיד חצי וחצי.')]),
        ('d2', 'האם אפשר לרדת מתחת לנכס הפחות מסוכן?', "find == 'limit'", ['lim'], 'כל משקל בין 0 ל-1. המתאם נמוך מהגבול: אפשר.'),
        ('d3', 'תיק עם תוחלת מסוימת', "find == 'goal'", ['goal'], 'משקל שלילי אומר מכירה בחסר. אחר כך מחשבים סיכון.'),
        ('d4', 'נתון שנמחק: סיכון או מתאם', "find == 'missing'", 'מה נתון?', [
            ('d41', 'התמהיל בסיכון המינימלי', "have == 'minmix'", 'minw', 'מציבים, ומבודדים את הנעלם.'),
            ('d42', 'הסיכון של התיק', "have == 'risk'", 'vp', 'מציבים, מבודדים את $Cov$, ומחלקים במכפלת הסיכונים: $ρ = \\f{Cov}{σ_{A} × σ_{B}}$')])]),
    'e': dict(slide='e-flow', q='מה נתון על התיק היעיל?', asm='יש ריבית אחת חסרת סיכון, למי שמפקיד ולמי שלווה. כולם מחזיקים בתיק השוק, כל אחד בכמות אחרת. ציר הסיכון: סטיית תקן.', kids=[
        ('e1', 'סיכון רצוי', "given == 'risk'", ['wm', 'cml'], 'מהסיכון למשקל, ומשם לתוחלת.'),
        ('e2', 'תוחלת רצויה', "given == 'return'", ['wmr', 'rfm'], 'מהתוחלת למשקל, ומשם לסיכון.'),
        ('e3', 'סכומי כסף: הון עצמי, הלוואה או פיקדון', "given == 'money'", ['lev', 'rfm'], 'התוחלת: ממוצע משוקלל. שאלו על שנה שעברה? אותו ממוצע, עם התשואות בפועל.'),
        ('e4', 'תיק השוק לא נתון', "given == 'nomarket'", 'מה כן נתון?', [
            ('e41', 'שני תיקים יעילים', "have == 'two'", 'slope2', 'ומשם לריבית. היעד קובע את המשקל של כל תיק.'),
            ('e42', 'תיק יעיל אחד, והמשקל שלו בשוק', "have == 'one'", 'wm', 'מבודדים את $σ_{M}$. את $E(r_{M})$ מבודדים מהממוצע המשוקלל.')]),
        ('e5', 'נכס או קרן, ושואלים אם הם יעילים', "given == 'check'", ['cml'], 'נותן פחות מהקו באותו סיכון? לא יעיל.')]),
    'f': dict(slide='f-flow', q='מה שואלים על המניה?', asm='ה-CAPM מתקיים: כל נכס נמצא על ה-SML. ציר הסיכון: ביטא. המודל מתאר ממוצע, ולא את מה שיקרה בחודש מסוים.', kids=[
        ('f1', 'מהי הביטא שלה?', "ask == 'beta'", 'מה נתון?', [
            ('f11', 'שונות משותפת עם השוק', "have == 'cov'", 'beta1', ''),
            ('f12', 'מתאם עם השוק', "have == 'rho'", 'beta2', ''),
            ('f13', 'תשואות של שנים קודמות', "have == 'past'", 'beta1', 'מחשבים קודם שונות משותפת ושונות של השוק.'),
            ('f14', 'הרכב של תיק', "have == 'mix'", 'bp', 'יש נכס שלישי? מוסיפים עוד איבר. לפיקדון ביטא 0.'),
            ('f15', 'תיק יעיל', "have == 'eff'", 'effb', 'גם בפיקדון עם תיק השוק.')]),
        ('f2', 'כמה תשואה מגיעה עליה?', "ask == 'required'", 'מה ידוע על הריבית ועל השוק?', [
            ('f21', 'שניהם נתונים', "market == 'yes'", 'sml', ''),
            ('f22', 'חסרים, אבל יש שני נכסים', "market == 'no'", 'slopeb', 'קודם הפרמיה, ואז הריבית.'),
            ('f23', 'הריבית נתונה כמחיר מק״ם', "market == 'makam'", 'yr', 'הריבית לתקופה: 100 חלקי המחיר, פחות 1.')]),
        ('f3', 'איזה חלק מהסיכון שלה שיטתי?', "ask == 'split'", ['dec'], 'החלק השני נעלם בתיק מפוזר.')]),
    'g': dict(slide='g-flow', q='מה שואלים על הנכס?', asm='מה שהנכס צפוי לשלם בעתיד אינו משתנה. רק המחיר היום מתקן את עצמו.', kids=[
        ('g1', 'האם הוא יעיל?', "ask == 'efficient'", ['cml'], 'הציר: סטיית תקן. משווים את התוחלת שלו לקו, באותו סיכון.'),
        ('g2', 'האם המחיר נכון? האם יש שיווי משקל? מה כדאי לעשות?', "ask == 'price'", ['sml', 'alpha'], 'נתונים מחירים? הצפויה היא $\\f{E(P_{1}) - P_{0}}{P_{0}}$. אלפא חיובית: קונים. שלילית: מוכרים, גם בחסר. אפס: שיווי משקל.'),
        ('g3', 'באיזה מחיר הוא יהיה בשיווי משקל?', "ask == 'fair'", 'מה הנכס צפוי לשלם?', [
            ('g31', 'מחיר אחד בעוד שנה', "pay == 'once'", 'fair', 'מהוונים בתשואה הנדרשת, לא בצפויה.'),
            ('g32', 'דיבידנד קבוע לנצח', "pay == 'perp'", 'perp', 'גם כאן בתשואה הנדרשת.')]),
        ('g4', 'כמה מרוויחים כשהמחיר מתקן את עצמו?', "ask == 'gain'", ['fair', 'gain'], 'קודם המחיר ההוגן, ואז ההפרש מהמחיר היום.')]),
}

# What each question gives and asks, read off its text. The build walks every question through its chart: at every fork exactly one
# branch may fit, and the formula at the end must be one that the worked solution really uses.
WALK = {
    'a-q1': [('a', dict(data='states'))], 'a-barak': [('a', dict(data='states'))], 'a-q2': [('a', dict(data='past'))], 'a-miss': [('a', dict(data='payoffs'))], 'a-q1b': [('a', dict(data='states'))], 'a-loss': [('a', dict(data='states'))],
    'x-lim': [('a', dict(data='debt'))], 'b-q1': [('b', dict(overlap='yes', who='averse'))], 'b-dom': [('b', dict(overlap='no'))], 'b-rng': [('b', dict(overlap='no'))], 'b-state': [('b', dict(overlap='state'))], 'b-state2': [('b', dict(overlap='state'))], 'b-dom2': [('b', dict(overlap='yes', who='neutral')), ('b', dict(overlap='yes', who='averse'))], 'b-pairs': [('b', dict(overlap='yes', who='averse'))], 'b-q3': [('b', dict(overlap='yes', who=w)) for w in ('averse', 'neutral', 'seeker')], 'b-crit': [('b', dict(overlap='yes', who=w)) for w in ('neutral', 'averse')],
    'x-reinv': [('a', dict(data='prices'))], 'a-ret': [('a', dict(data='prices'))], 'x-tree': [('c', dict(risky=2, rho='table'))], 'x-tree2': [('c', dict(risky=2, rho='table'))], 'x-n': [('c', dict(risky='n'))],
    'c-short': [('c', dict(risky=2, rho=r)) for r in (1, 0, -1)], 'e-chk': [('e', dict(given='check'))],
    'c-sig': [('c', dict(risky=2, rho='other'))], 'c-sig2': [('c', dict(risky=2, rho='other'))], 'c-cov': [('c', dict(risky=2, rho='table'))], 'c-cov2': [('c', dict(risky=2, rho='table'))], 'c-rf': [('c', dict(risky=1))], 'c-q8': [('c', dict(risky=2, rho='other'))], 'c-three': [('c', dict(risky=3))], 'c-q4': [('c', dict(risky=1))],
    'd-eff': [('c', dict(risky=2, rho=0))], 'd-min': [('d', dict(find='min', rho=0))], 'd-min2': [('d', dict(find='min', rho=.25))], 'd-min2b': [('c', dict(risky=2, rho='other'))], 'd-neg2': [('c', dict(risky=2, rho=-1))], 'd-neg': [('d', dict(find='min', rho=-1)), ('c', dict(risky=2, rho=-1))], 'd-cond': [('d', dict(find='limit'))], 'd-rev': [('d', dict(find='missing', have='minmix'))], 'd-q7': [('d', dict(find='min', rho=-.4))],
    'd-edge': [('d', dict(find='min', rho=.8))], 'd-short1b': [('c', dict(risky=2, rho=0))], 'd-short2b': [('c', dict(risky=2, rho=0))], 'd-short1': [('c', dict(risky=2, rho=0))], 'd-short2': [('d', dict(find='goal')), ('c', dict(risky=2, rho=0))], 'x-joint': [('c', dict(risky=2, rho='table'))], 'x-joint2': [('d', dict(find='min', rho=-1))], 'x-rho': [('d', dict(find='missing', have='risk'))], 'x-same': [('d', dict(find='min', rho='?'))], 'x-shares': [('c', dict(risky=2, rho='other'))],
    'e-wow': [('e', dict(given='return'))], 'e-cml': [('e', dict(given='risk'))], 'e-lever': [('e', dict(given='money'))], 'e-lever2': [('e', dict(given='money'))], 'e-two': [('e', dict(given='risk'))], 'e-two2': [('e', dict(given='risk'))], 'e-q10': [('e', dict(given='nomarket', have='two'))], 'x-lev': [('e', dict(given='money'))], 'x-funds': [('e', dict(given='nomarket', have='one')), ('f', dict(ask='beta', have='eff'))],
    'f-calc': [('f', dict(ask='beta', have='cov'))], 'f-port': [('f', dict(ask='beta', have='mix'))], 'f-sml': [('f', dict(ask='required', market='yes'))], 'f-sml2': [('f', dict(ask='required', market='yes'))], 'f-q6': [('f', dict(ask='required', market='yes'))], 'f-q9': [('f', dict(ask='required', market='yes'))], 'f-q5': [('f', dict(ask='required', market='yes'))],
    'f-rf2': [('f', dict(ask='required', market='no'))], 'f-hist': [('f', dict(ask='beta', have='past'))], 'f-dec': [('f', dict(ask='split'))],
    'g-alpha': [('g', dict(ask='price'))], 'g-fair': [('g', dict(ask='fair', pay='once'))], 'g-below': [('g', dict(ask='price')), ('g', dict(ask='gain'))], 'g-below2': [('g', dict(ask='gain'))], 'g-four': [('g', dict(ask='price'))], 'x-mirror': [('f', dict(ask='split')), ('f', dict(ask='required', market='yes'))], 'x-add': [('f', dict(ask='beta', have='rho')), ('g', dict(ask='price'))],
    'h-1a': [('f', dict(ask='required', market='makam'))], 'h-1b': [('f', dict(ask='beta', have='cov')), ('f', dict(ask='required', market='yes'))], 'h-1c': [('f', dict(ask='beta', have='mix'))], 'h-1c2': [('c', dict(risky=3))], 'h-1d': [('d', dict(find='min', rho=.25))], 'h-1e': [('g', dict(ask='efficient'))], 'h-2a': [('g', dict(ask='efficient')), ('g', dict(ask='price'))], 'h-2b': [('g', dict(ask='gain'))],
    'h-3a2': [('f', dict(ask='beta', have='rho')), ('f', dict(ask='required', market='yes'))], 'h-3a': [('f', dict(ask='beta', have='rho')), ('f', dict(ask='required', market='yes'))], 'h-3b': [('e', dict(given='money'))], 'x-perp': [('f', dict(ask='required', market='yes')), ('g', dict(ask='fair', pay='perp'))],
}


class _Facts(dict):
    def __missing__(s, k): raise KeyError(k)


def walk(fid, facts):
    """The path of a question through a chart: the ids it passes and the formulas it ends with."""
    path, kids, F = [], FLOWS[fid]['kids'], _Facts(facts)
    while True:
        hit = [k for k in kids if eval(k[2], {'__builtins__': {}}, F)]
        assert len(hit) == 1, f'chart {fid}: {len(hit)} branches fit {facts} after {path}'
        k = hit[0]; path.append(k[0])
        if isinstance(k[4], list): kids = k[4]; continue
        return path, k[3] if isinstance(k[3], list) else [k[3]]


def test_flows():
    """Every numbered question goes through a chart, every leaf is reached by a question, and the ending formula is one the solution uses."""
    miss = [q for q in QREG if q not in WALK and q not in ('c-w', 'd-short', 'f-split')]  # one-line definitions, no choice to make
    assert not miss, 'questions without a chart: ' + str(miss)
    seen, n = set(), 0
    for sid, ws in WALK.items():
        for fid, facts in ws:
            path, keys = walk(fid, facts); n += 1; seen.add(path[-1])
            keys = [x for x in keys if x in FORM]
            assert not keys or set(keys) & set(FX.get(sid, [])), f'{sid}: chart {fid} ends in {keys}, the solution uses {FX.get(sid)}'
    leaves = {k[0] for f in FLOWS.values() for t in f['kids'] for k in (t[4] if isinstance(t[4], list) else [t])}
    print('chart walks', n, 'over', len(WALK), 'slides; leaves without a question:', sorted(leaves - seen))


def _leaf(keys, note, name=True):
    src = lambda k: k if k not in FORM else FORM[k][2].split(' // ')[0] if k in ('var', 'cov', 'wm', 'slopeb') else FORM[k][2]  # one form is enough here, the sheet has both
    o = ''.join('<div class="ff fbx">' + (f'<small>{TX(FORM[k][1])}</small>' if k in FORM and name else '') + fml(src(k), len(keys) == 1) + '</div>' for k in keys if k)
    k0 = next((k for k in keys if k in FORM), None)
    return f'<i class="ar">←</i><div class="ffs n{len(keys)}">{o}</div><p>{TX(note) if note else ""}</p>' + (f'<button class="go" data-go="{FORM[k0][5]}" title="לשקף שבו לומדים את הנוסחה"><b data-hq="{FORM[k0][5]}"></b></button>' if k0 else '<i></i>')


def chart(s, fid, only=None, more=''):
    """Draw a chart on slide s: the question is there from the start, every branch grows on a click, and a branch that asks another question grows leaf by leaf."""
    f = FLOWS[fid]
    s.now(f'<div class="asm"><b>הנחות העבודה</b><span>{TX(f["asm"])}</span></div>')
    h = ''
    for id_, ans, cond, x, y in f['kids']:
        if only and id_ not in only: continue
        n = s.tick(); sub = isinstance(y, list)
        h += f'<div class="fk{" wide" if sub else ""} st" data-n="{n}" data-l="{id_}"><div class="fa"><span>{TX(ans)}</span>' + (f'<span class="fq2">{TX(x)}</span>' if sub else '') + '</div>'
        if sub:
            h += '<div class="fs">'
            for i2, a2, c2, k2, nt in y:
                m = s.tick()
                h += f'<div class="fw st" data-n="{m}" data-l="{i2}"><span class="fa2">{TX(a2)}</span>{_leaf([k2], nt, False)}</div>'
            h += '</div>'
        else: h += f'<div class="fw">{_leaf(x, y)}</div>'
        h += '</div>'
    s.now(f'<div class="fc2"><div class="fq">{TX(f["q"])}</div><div class="fks">{h}{more}</div></div>'); return s
