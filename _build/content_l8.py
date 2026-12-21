# Lesson 8 (21.12.2026): the rest of the strategies planned for lesson 7, which was taught to slide 31 (the bear spread against a Put alone).
# Files: content_l7k.py (chart helpers), content_l8.py (opening), content_l7s.py (part 1, the strangle), content_l7c.py (part 2, stock and option),
# content_l8h.py (part 3, self practice). Sources as in lesson 7: his coursebook "Coursebook - Options - 2025A.xlsx".
SL.append(dict(id='s-title', title='פתיחה', kind='title', part=None, h='אסטרטגיות: שוקת, פרפר והגנה על מניה', body='', cls='', kick=None))


# ---------------------------------------------------------------- where lesson 7 stopped: the bear spread against a Put alone (Ronit, XPS)
_PA8 = lambda S: _P(S, 150) - 80
_BS8 = lambda S: _P(S, 150) - 80 - (_P(S, 100) - 45)
_STP8 = ['ירידה מתונה, ל-100: Put לבד מפסיד 30. המרווח מרוויח 15.',
         'נקודת איזון: Put לבד רק מתחת ל-70. המרווח כבר מתחת ל-115.',
         'ירידה חדה, מתחת ל-55: Put לבד מרוויח יותר, עד 70 אם המניה מגיעה ל-0. למרווח תקרה של 15.']
_STD8 = TABLE(['רכיב', 'מחיר מימוש', 'פרמיה'], [('Put קנוי', '150', '80'), ('Put כתוב', '100', '45'), ('עלות נטו', '', '35')])
if MODE == 'pdf':
    S('s-stop7', 'איפה עצרנו', 'איפה עצרנו: מרווח יורד, או Put לבד?',
      '<p>' + TX('המפגש הקודם הסתיים בשיקול הדעת על מרווח יורד. רונית צופה ירידה של מניית ״XPS״, ואומרת: ״למה מרווח? אקנה Put 150 ב-80 וזהו.״') + '</p>'
      + _STD8 + '<ul>' + ''.join(f'<li>{TX(x)}</li>' for x in _STP8) + '</ul>')
else:
    S('s-stop7', 'איפה עצרנו', 'איפה עצרנו: מרווח יורד, או Put לבד?',
      '<div class="card gst">' + TX('<b>המפגש הקודם הסתיים כאן,</b> בשיקול הדעת על מרווח יורד. רונית צופה ירידה של מניית ״XPS״, ואומרת: ״למה מרווח? אקנה Put 150 ב-80 וזהו.״') + '</div>'
      + '<div class="row top stp-r"><div class="col" style="flex:1.3">' + ST(1, _STD8, cls='card')
      + ST(2, _lines(640, 158, (30, 180), (-80, 40), [(_PA8, '#ff6a4d', 4, 2, 'Put 150 קנוי לבד, פרמיה 80. איזון ב-70. בירידה חדה הרווח ממשיך לגדול, עד 70 אם המניה מגיעה ל-0.'), (_BS8, '#16213a', 5, 2, 'מרווח יורד: Put 150 קנוי, Put 100 כתוב. עלות נטו 35, איזון ב-115, רווח מרבי 15.')], [(115, 0, 'איזון: 115', 3), (70, 0, 'איזון: 70', 4)], step=20, ytick=20)
           + _lg([('המרווח', '#16213a'), ('Put לבד', '#ff6a4d')]), cls='card') + '</div>'
      + '<div class="stp" style="flex:1">' + ''.join(ST(i + 3, f'<b>{i + 1}</b><span>{TX(x)}</span>', cls='si') for i, x in enumerate(_STP8)) + '</div></div>'
      + ST(6, TX('<b>ההכרעה:</b> לפי גודל הירידה הצפויה. <b>היום ממשיכים</b> מכאן, באותה טבלה ובאותן נוסחאות.'), cls='band note'),
      kick='מפגש 8 · איפה עצרנו', cls='pfs')


# ---------------------------------------------------------------- a soft landing: lesson 7 in five steps
_R8 = [('bull', 'מרווח עולה', 'קונים Call נמוך, כותבים Call גבוה. מרוויחים מעלייה מתונה, ומשלמים פחות מ-Call לבד.', '=MAX(A9-B$2,0)-B$3', 'רכיב קנוי'),
       ('bear', 'מרווח יורד', 'קונים Put גבוה, כותבים Put נמוך. מרוויחים מירידה מתונה.', '=-(MAX(B$4-A9,0)-B$5)', 'רכיב כתוב'),
       (None, 'עלות והפסד מרבי', 'בשני המרווחים: הפרמיה ששולמה, פחות הפרמיה שהתקבלה. זה גם ההפסד המרבי.', '=B3-B5', 'עלות נטו'),
       (None, 'רווח מרבי', 'בשני המרווחים: ההפרש בין מחירי המימוש, פחות העלות.', '=(B4-B2)-(B3-B5)', 'מרווח עולה'),
       (None, 'נקודת איזון', 'מרווח עולה: המחיר הנמוך ועוד העלות. מרווח יורד: המחיר הגבוה, פחות העלות.', '=B2+(B3-B5)', 'מרווח עולה')]
if MODE == 'pdf':
    S('s-rec8', 'מה עשינו במפגש 7', 'סיכום מפגש 7: שני המרווחים, בחמש שורות',
      TABLE(['מה', 'במילים', 'באקסל'], [(a, b, F(c)) for _, a, b, c, _ in _R8]))
else:
    S('s-rec8', 'מה עשינו במפגש 7', 'סיכום מפגש 7: שני המרווחים, בחמש שורות',
      '<div class="r6g">' + ''.join(ST(i + 1, f'<b class="r6n">{_shp(s, "#ff6a4d" if s == "bull" else "#16213a") if s else i + 1}</b><div class="r6t"><strong>{TX(a)}</strong><span>{TX(b)}</span></div><div class="r6x">{F(c)}<em>{TX(d)}</em></div>', cls='r6c' + (' r7s' if s else '')) for i, (s, a, b, c, d) in enumerate(_R8)) + '</div>'
      + ST(6, TX('<b>במפגש 7</b> שילבנו שתי אופציות <b>מאותו סוג</b>, במחירי מימוש שונים. <b>היום</b> חוזרים ל-Call ו-Put יחד, מחוץ לכסף (קניית שוקת), אחר כך קניית פרפר, ולבסוף מניה עם אופציה: רצפה, תקרה, ושתיהן.'), cls='band note'),
      kick='מפגש 8 · סיכום מפגש 7', cls='rec6')

# ---------------------------------------------------------------- warm-up: three numbers from lesson 7
def GUIDE8(items):
    """One floating panel per quick-check slide: a hint and a short guide for every question, opened on demand."""
    if MODE == 'pdf': return ''
    body = ''.join('<div class="gdq"><b>' + TX(t) + '</b><ol>' + ''.join('<li>' + TX(x) + '</li>' for x in st) + '</ol></div>' for t, st in items)
    return '<details class="more act gdh"><summary>🔎 רמזים ותדריך לפתרון: לחצו לפתיחה</summary><div class="more-b">' + body + '</div></details>'


_GW8 = GUIDE8([('1. הרווח המרבי של המרווח העולה', ['קנינו Call 40 ב-7, וכתבנו Call 50 ב-2. עלות נטו: 7 פחות 2.', 'רווח מרבי: ההפרש בין מחירי המימוש, 50 פחות 40.', 'פחות העלות נטו.']),
               ('2. נקודת האיזון של המרווח העולה', ['הרווח מתחיל מעל המחיר הנמוך, 40.', 'קודם צריך להחזיר את העלות נטו.', '40 ועוד העלות.']),
               ('3. נקודת האיזון של המרווח היורד', ['קנינו Put 60 ב-9, וכתבנו Put 50 ב-4. עלות נטו: 9 פחות 4.', 'הרווח מתחיל מתחת למחיר הגבוה, 60.', '60 פחות העלות נטו.'])])
_RM8 = ('<div class="rms7"><b>📐 תזכורת:</b> ' + ' · '.join(TX(x) for x in ['עלות נטו: ששולם פחות שהתקבל', 'רווח מרבי: הפרש המימושים פחות העלות', 'איזון עולה: נמוך ועוד עלות', 'איזון יורד: גבוה פחות עלות']) + '</div>') if MODE != 'pdf' else ''
_NQ8 = [NUMQ('n8a', 'מרווח עולה: מהו הרווח המרבי?', 5, 0.001, 'ש״ח', '$(50 − 40) − (7 − 2) = 5$, מעל 50.', 'ההפרש בין מחירי המימוש, פחות העלות נטו.'),
        NUMQ('n8b', 'אותו מרווח עולה: מהי נקודת האיזון?', 45, 0.001, 'ש״ח', '$40 + 5 = 45$.', 'המחיר הנמוך, ועוד העלות נטו.'),
        NUMQ('n8c', 'מרווח יורד: מהי נקודת האיזון?', 55, 0.001, 'ש״ח', '$60 − (9 − 4) = 55$.', 'המחיר הגבוה, פחות העלות נטו.')]
_BU8 = lambda S: _C(S, 40) - 7 - (_C(S, 50) - 2)
_BE8 = lambda S: _P(S, 60) - 9 - (_P(S, 50) - 4)
if MODE == 'pdf':
    S('s-warm8', 'חימום', 'חימום: שלושה מספרים מהמפגש הקודם', '<p>' + TX('מרווח עולה: קונים Call 40 ב-7, כותבים Call 50 ב-2. מרווח יורד: קונים Put 60 ב-9, כותבים Put 50 ב-4. מכפיל 1.') + '</p>' + ''.join(_NQ8))
else:
    S('s-warm8', 'חימום', 'חימום: שלושה מספרים מהמפגש הקודם, לפני שממשיכים',
      '<div class="card gst">' + TX('<b>הנתונים:</b> מרווח עולה: קונים Call 40 ב-7, כותבים Call 50 ב-2. מרווח יורד: קונים Put 60 ב-9, כותבים Put 50 ב-4. מכפיל 1.') + _RM8 + _GW8 + '</div>'
      + '<div class="row n8g"><div class="col n8q">' + ''.join(ST(i + 1, q, cls='n8c') for i, q in enumerate(_NQ8)) + '</div>'
      + ST(4, '<b class="gt">' + TX('בדיקה בתרשים, אחרי שעניתם') + '</b>'
           + _lines(500, 300, (30, 70), (-10, 10), [(_BU8, '#ff6a4d', 5, 4, 'מרווח עולה: Call 40 קנוי, Call 50 כתוב. עלות נטו 5, איזון ב-45, רווח מרבי 5 מעל 50.'), (_BE8, '#16213a', 5, 4, 'מרווח יורד: Put 60 קנוי, Put 50 כתוב. עלות נטו 5, איזון ב-55, רווח מרבי 5 מתחת ל-50.')], [(45, 0, 'איזון: 45', 5), (55, 0, 'איזון: 55', 5), (62, 5, 'רווח מרבי: 5', 6)], step=10, ytick=5)
           + _lg([('מרווח עולה', '#ff6a4d'), ('מרווח יורד', '#16213a')]), cls='card n8ch') + '</div>',
      kick='מפגש 8 · חימום', cls='s5 n8s')

_IC8 = {1: _shp('str'), 2: '<svg viewBox="0 0 90 50" class="shp6"><line x1="4" y1="25" x2="86" y2="25" stroke="#c8cfdd" stroke-width="2"/><polyline points="8,38 28,38 45,8 62,38 82,38" fill="none" stroke="#16213a" stroke-width="5" stroke-linejoin="round"/></svg>', 3: '<svg viewBox="0 0 90 50" class="shp6"><line x1="4" y1="25" x2="86" y2="25" stroke="#c8cfdd" stroke-width="2"/><polyline points="8,40 40,40 64,12 82,12" fill="none" stroke="#0f9d90" stroke-width="5" stroke-linejoin="round"/><path d="M14 46h22" stroke="#e0454f" stroke-width="3"/></svg>',
        4: '<svg viewBox="0 0 120 70"><rect x="10" y="6" width="100" height="58" rx="4" fill="#fff" stroke="#217346" stroke-width="3"/><rect x="10" y="6" width="100" height="12" fill="#217346"/><path d="M10 30h100M10 42h100M10 54h100M40 18v46M70 18v46" stroke="#c6dfcf" stroke-width="2"/><rect x="72" y="32" width="36" height="9" fill="#fff4c2" stroke="#e8b400" stroke-width="1.5"/></svg>'}
ROUTE8 = [(1, 'קניית שוקת', 'כ-40 דקות', ['חוזרים לאוכף', 'Call ו-Put מחוץ לכסף', 'טבלה ותרשים באקסל', 'שוקת מול אוכף']),
          (2, 'קניית פרפר', 'כ-50 דקות', ['צפי ליציבות', 'קונים קצוות, כותבים מרכז', 'טבלה ותרשים באקסל', 'מול כתיבת אוכף']),
          (3, 'הגנה על מניה', 'כ-75 דקות', ['מניה ו-Put: רצפה', 'מניה ו-Call כתוב: תקרה והכנסה', 'גידור זול: רצפה ותקרה', 'לכל אחת: נוסחאות ותרגיל באקסל']),
          (4, 'תרגול עצמי', 'עבודה עצמית', ['שתי שאלות נוספות', 'בגיליון: רמז ושלב אחר שלב', 'אקסל ריק, לבנייה מאפס', 'קבצי אקסל עם פתרונות'])]
if MODE == 'pdf':
    S('s-route', 'מסלול המפגש', 'המסלול: שוקת, פרפר, ואז הגנה על מניה',
      TABLE(['חלק', 'מה עושים', 'זמן'], [(f'{n}. {t}', ' · '.join(it), m) for n, t, m, it in ROUTE8]))
else:
    _cards = ''.join(ST(n, f'<div class="r6i">{_IC8[n]}</div><div class="r6h"><b>{n}</b><strong>{TX(t)}</strong></div><ul>' + ''.join(f'<li>{TX(x)}</li>' for x in it)
                     + f'</ul><div class="r6f"><em>{TX(m)}</em><button class="r6go" data-go="p-{n}">למעבר לחלק ◀</button></div>', cls='r6card') for n, t, m, it in ROUTE8)
    S('s-route', 'מסלול המפגש', 'המסלול: שוקת, פרפר, ואז הגנה על מניה',
      '<div class="r6route r7route">' + _cards + '</div>'
      + ST(5, TX('<b>הכלל של המפגשים האלה:</b> אסטרטגיה אחר אסטרטגיה, ולכל אחת: שקף כותרת, רציונל עסקי, צורה, נוסחאות, בנייה באקסל ותרגול. קריאת נתונים כלכליים וקטעי עיתונות תגיע רק בהמשך הקורס. <b>ההנחות:</b> אופציות אירופיות, אותו מועד פקיעה, מכפיל 1, בלי עמלות ובלי דיבידנדים. הרווח מחושב בפקיעה.'), cls='band note'),
      kick='מפגש 8 · המסלול')


# retrieval first: the warm-up comes before the recap (the recap then corrects what was recalled wrongly)
_i = [x['id'] for x in SL]
_a, _b = _i.index('s-rec8'), _i.index('s-warm8')
if _a < _b:
    SL[_a], SL[_b] = SL[_b], SL[_a]
