# Opening. Everything stands on two stocks and one market whose figures hold together from unit 7 to the SML:
# Agam (A): E 8%, σ 15%, β 0.5. Barak (B): E 16%, σ 20%, β 1.5. Deposit 4%. Market: E 12%, σ 10%.
LESSON = dict(title='סיכון ותשואה: מאי ודאות ועד CAPM')


def raw(sid, html, title):
    s = Slide(sid, title); s.kind = 'raw'; s.html = html; return s


raw('s-title', '<section class="slide dark s1 on" id="s-title" data-title="פתיחה"><div style="position:absolute;left:44px;top:120px;width:560px">' + growing(5, 560, 440).svg().replace('class="map"', 'class="map" style="background:none;border:0"')
    + '</div><div style="position:absolute;right:64px;top:96px;width:590px"><div class="kick" style="color:#ffb199;font-size:19px"><span>' + TX('מימון למנהלות ומנהלים · קורס 13005 · מפגש 5') + '</span></div>'
    + '<h1 style="font-size:66px;font-weight:900;line-height:1.05;margin-top:14px">סיכון ותשואה<br><span style="color:#7fe3d6;font-size:44px">מאי ודאות ועד מודל ה-<span class="m" dir="ltr">CAPM</span></span></h1>'
    + '<p style="font-size:24px;line-height:1.5;color:#c8d4f2;margin-top:22px">' + TX('יחידות 7 עד 9. שתי מניות, פיקדון אחד ותיק שוק, ומפה אחת שגדלה מחלק לחלק.') + '</p>'
    + '<p style="font-size:20px;line-height:1.5;color:#ffd37a;margin-top:18px;font-weight:700">' + TX('לחיצה אחת היא צעד אחד. כל מונח מסומן נפתח בלחיצה.') + '</p></div>'
    + '<div style="position:absolute;right:64px;bottom:44px;font-size:21px;color:#c8d4f2"><b style="color:#fff">ד״ר שי צבאן</b> · ' + TX('האוניברסיטה הפתוחה · סמסטר 2027א') + '</div></section>', 'פתיחה')

s = Slide('s-wow', 'אותה תשואה, שליש מהסיכון. איך זה אפשרי?', 'חידה לפתיחה', '1fr 1.15fr')
s.pn('נועה ירשה 100,000 ש״ח. היא שוקלת לקנות מניה אחת, של חברת המזון **אגם**.', 'lead')
s.tiles([('', '8%', 'תשואה צפויה לשנה', 'A'), ('', '15%', 'סיכון', 'A')])
s.pn('סיכון של 15%: בשנה טיפוסית התוצאה רחוקה מ-8% בכ-15%, למעלה או למטה. בחלק 1 נחשב את זה בדיוק.')
k1 = s.p('בלי לוותר על אגורה מהתשואה הצפויה, אפשר להגיע לסיכון של 5% בלבד.')
k2 = s.p('איך? נסו לנחש: מה צריך להחזיק ליד המניה, או במקומה?')
s.band('key', 'בסוף חלק 5 תדעו לבנות את הנקודה הזו בעצמכם, בשתי שורות.')
s.col(1)
m = s.map(h=440)
m.pt(15, 8, 'אגם', 'A', dy=-16)
m.arrow(14, 8, 6.2, 8, 'G', k1, 'אותה תשואה, פחות סיכון', 6, 30, say='זזים שמאלה בקו ישר: אותה תוחלת, פחות סיכון.')
m.pt(5, 8, 'התיק של נועה', 'P', k1, dx=0, dy=-20, a='middle', star=True)
m.txt_(5, 12, 'איך?', 'R', k2, fs=30, say='מה צריך להחזיק כדי לזוז שמאלה בלי לרדת?')

s = Slide('s-three', 'שלוש שאלות, שלוש יחידות', 'מה נדע בסוף המפגש', '1fr')
s.now('<div class="cards" style="grid-template-columns:repeat(3,1fr)">' + ''.join(
    f'<div class="kd st" data-n="{s.tick()}" style="border-top:8px solid {c}"><h4 style="color:{c};font-size:1.25em">{TX(t)}</h4><p style="font-weight:700;margin-bottom:.4em">{TX(q)}</p><p>{TX(b)}</p></div>' for c, t, q, b in (
        ('#0f9d90', 'יחידה 7', 'כמה אני צפויה להרוויח, וכמה אני מסתכנת?', 'שני מספרים שמתארים כל השקעה, וכללים שעוזרים לבחור ביניהן.'),
        ('#2563eb', 'יחידה 8', 'מה קורה כשמחזיקים כמה נכסים יחד?', 'שתי מניות יחד יכולות להיות מסוכנות פחות מכל אחת לבד. נבין למה, ונחשב בכמה.'),
        ('#be185d', 'יחידה 9', 'כמה תשואה מגיעה לי על הסיכון?', 'השוק משלם רק על חלק מהסיכון. נמצא את החלק הזה, ונזהה מניה זולה ומניה יקרה.'))) + '</div>')
s.band('note', 'הסדר חשוב. כל חלק נשען על המספרים של החלק שלפניו: אותן שתי מניות, אגם וברק, מלוות אותנו מהשקף הראשון ועד האחרון.')
s.band('trap', 'המטלה אינה מייצגת את כל החומר. יש ללמוד את כל חלקי המצגת.')


def rcard(n, t, d): return f'<button class="rc" data-go="p-{n}" style="--rc:{PC[n]}"><i>{n}</i><b>{TX(t)}</b><span>{TX(d)}</span><em><b data-sc="{n}"></b> {TX("שקפים")}</em></button>'


ROUTE = [(1, 'מודדים', 'תשואה, תוחלת, סטיית תקן'), (2, 'בוחרים', 'סוגי משקיעים, תוחלת שונות, דומיננטיות'), (3, 'שתי מניות יחד', 'מתאם, והסיכון של תיק'), (4, 'איזה תמהיל', 'החזית היעילה, סיכון מינימלי, מכירה בחסר'),
         (5, 'מוסיפים פיקדון', 'תיק השוק והקו CML'), (6, 'המחיר של סיכון', 'סיכון שיטתי, ביטא וה-SML'), (7, 'זול או יקר', 'אלפא, קנייה, מכירה וחזרה לקו'), (8, 'סיכום', 'תרשימים, נוסחאות, טעויות, מפה למטלה 03')]
s = Slide('s-route', 'תוכן העניינים', 'לחצו על חלק כדי לקפוץ אליו. מכל שקף חוזרים לכאן בכפתור ״תוכן עניינים״', '1fr')
s.now('<div class="toc"><div class="th1"><b>' + TX('החלק הראשון: הוראה') + '</b><span>' + TX('לומדים יחד, צעד אחר צעד') + '</span></div><div class="th1 h"><b>' + TX('אחרי השיעור: תרגול לבית') + '</b><span>' + TX('עם פתרון מלא') + '</span></div>'
      + '<div class="route">' + ''.join(rcard(n, t, d) for n, t, d in ROUTE) + '</div>'
      + '<div class="hroute">' + ''.join(f'<button data-go="{g}"><b>{TX(t)}</b><span>{TX(d)}</span><em><b data-hc="{k}"></b> {TX("שאלות")}</em></button>' for k, g, t, d in ((7, 'a-q1', 'יחידה 7', 'תוחלת, סיכון ובחירה'), (8, 'c-cov2', 'יחידה 8', 'תיקים, מתאם וה-CML'), (9, 'f-q6', 'יחידה 9', 'ביטא, SML ותמחור'), (0, 'h-1a', 'שאלות מסכמות', 'כל היחידות יחד'))) + '</div></div>')
s.now('<div class="prog"><b>📍 ' + TX('עד איפה הגענו במפגש 5, 23.12.2026') + '</b><span>' + TX('חלקים 1 ו-2 במלואם, ובחלק 3 עד ') + '<button data-go="c-sig">' + TX('שקף ') + '<b data-sn="c-sig"></b>' + TX(', הסיכון של תיק') + '</button></span><button class="pg" data-go="c-sig2">▶ ' + TX('ממשיכים משקף ') + '<b data-sn="c-sig2"></b></button><span class="ph">' + TX('שאלות לבית שאפשר לפתור כבר עכשיו: ')
      + ''.join(f'<button data-go="{x}"><b data-qn="{x}"></b></button>' for x in 'a-q1 x-reinv a-loss b-pairs b-dom2 b-q3 x-rho x-joint'.split()) + '</span></div>')
s.now('<div class="tools4">' + ''.join(f'<button data-go="{g}"><i>{i}</i><span>{TX(t)}</span></button>' for i, t, g in (('🧭', 'איזו נוסחה מתאימה? תרשימי הזרימה', 'z-choose'), ('🧮', 'דף הנוסחאות המלא', 'z-f1'), ('🗺️', 'מטלה 03: איפה כל שאלה', 'z-map1'), ('📌', 'מה חובה לדעת מעבר למטלה', 'z-know'))) + '</div>')
