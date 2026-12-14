# Lesson 7 (14.12.2026): strategies only, with intensive practice (his rule of 7.12.2026). Spreads (Bull, Bear) and the stock family
# (Protective Put, Covered Call, Collar). Sources: his coursebook "Coursebook - Options - 2025A.xlsx", sheets Lecture 8 New (bull spread intro,
# exercises 22 to 26), Lecture 10 New (bear spread, exercises 27 to 30), Lecture 11 New (May, Eden and Boni), Lecture 4 (protection with a Put).
# Files: content_l7.py (opening), content_l7a.py (part 1), content_l7b.py (part 2), content_l7c.py (part 3), content_l7h.py (part 4, self practice).
SL.append(dict(id='s-title', title='פתיחה', kind='title', part=None, h='אסטרטגיות: מרווח עולה, מרווח יורד והגנה על מניה', body='', cls='', kick=None))


def _lines(W, H, xr, yr, series, marks=(), zones=(), step=10, ytick=10):
    """A payoff chart drawn by hand: series = [(fn, colour, width, n)], one deck click each; marks = [(x, y, text, n)]; zones = [(x0, x1, colour, n)]."""
    x0, x1 = xr; lo, hi = yr; ml, mr, mt, mb = 38, 12, 12, 24
    X = lambda S: ml + (S - x0) / (x1 - x0) * (W - ml - mr); Y = lambda v: mt + (hi - max(lo, min(hi, v))) / (hi - lo) * (H - mt - mb)
    g = []
    for a, b, col, n in zones:
        g.append(f'<g class="st" data-n="{n * 10}"><rect x="{X(a):.1f}" y="{mt}" width="{X(b) - X(a):.1f}" height="{H - mt - mb}" fill="{col}" opacity=".55"/></g>')
    for v in range(lo, hi + 1, ytick):
        g.append(f'<line x1="{ml}" x2="{W - mr}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" class="{"z0" if v == 0 else "zg"}"/><text x="{ml - 5}" y="{Y(v) + 4:.1f}" text-anchor="end" class="zk">{str(v).replace("-", "−")}</text>')
    for S in range(x0, x1 + 1, step): g.append(f'<text x="{X(S):.1f}" y="{H - 7}" text-anchor="middle" class="zk">{S}</text>')
    xs = [x0 + i * (x1 - x0) / 120 for i in range(121)]
    for fn, col, w, n in series:
        pts = ' '.join(f'{X(S):.1f},{Y(fn(S)):.1f}' for S in xs)
        g.append(f'<g class="st" data-n="{n * 10}"><polyline class="zc-t zd" style="stroke:{col};stroke-width:{w};stroke-dasharray:none" points="{pts}"/></g>')
    for x, y, t, n in marks:
        up = Y(y) > mt + 34
        tw = len(t) * 7.6 + 14
        g.append(f'<g class="st" data-n="{n * 10}"><circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="5" class="zm"/><g class="zl"><rect x="{X(x) - tw / 2:.1f}" y="{Y(y) + (-30 if up else 9):.1f}" width="{tw:.1f}" height="20" rx="5"/><text x="{X(x):.1f}" y="{Y(y) + (-15 if up else 24):.1f}" text-anchor="middle">{t}</text></g></g>')
    return f'<svg viewBox="0 0 {W} {H}" dir="ltr" class="zsvg" style="width:100%;height:auto">' + ''.join(g) + '</svg>'


def _lg(items): return '<div class="zlg2">' + ''.join(f'<span><i style="border-color:{c}"></i>{TX(t)}</span>' for t, c in items) + '</div>'


_C = lambda S, k: max(S - k, 0)
_P = lambda S, k: max(k - S, 0)
_SHP = {'str': '8,6 30,40 60,40 82,6', 'V': '8,6 45,44 82,6', 'A': '8,44 45,6 82,44', 'bull': '8,40 34,40 56,10 82,10', 'bear': '8,10 34,10 56,40 82,40'}
def _shp(k, col='#16213a'):
    return f'<svg viewBox="0 0 90 50" class="shp6"><line x1="4" y1="25" x2="86" y2="25" stroke="#c8cfdd" stroke-width="2"/><polyline points="{_SHP[k]}" fill="none" stroke="{col}" stroke-width="5" stroke-linejoin="round"/></svg>'


# ---------------------------------------------------------------- where lesson 6 stopped (recording of 7.12.2026, the last minutes)
_SS = lambda S: -(_C(S, 100) - 8) - (_P(S, 100) - 7)
_STP7 = ['מתחת לשינוי של 15% במחיר המניה, לכל כיוון: הכותבת מרוויחה.',
         'שינוי של 15% בדיוק, 85 או 115: נקודת איזון, רווח אפס.',
         'שינוי של יותר מ-15%: הכותבת מפסידה, וההפסד גדל עם התנועה.']
_STD7 = TABLE(['רכיב', 'מחיר מימוש', 'פרמיה'], [('Call כתוב', '100', '8'), ('Put כתוב', '100', '7'), ('סך הפרמיות', '', '15')])
if MODE == 'pdf':
    S('s-stop6', 'איפה עצרנו', 'איפה עצרנו: כתיבת אוכף, הילה וקקמייקה',
      '<p>' + TX('המפגש הקודם הסתיים בשאלה האחרונה שפתרנו באקסל: הילה כותבת אוכף על מניית ״קקמייקה״, במחיר 100. נקודות האיזון: $100 − 15 = 85$ ו-$100 + 15 = 115$.') + '</p>'
      + _STD7 + '<ul>' + ''.join(f'<li>{TX(x)}</li>' for x in _STP7) + '</ul>')
else:
    S('s-stop6', 'איפה עצרנו', 'איפה עצרנו: כתיבת אוכף, הילה וקקמייקה',
      '<div class="card gst">' + TX('<b>המפגש הקודם הסתיים כאן,</b> בשאלה האחרונה שפתרנו באקסל. הילה מאמינה שמניית ״קקמייקה״ תהיה יציבה, וכותבת אוכף במחיר 100.') + '</div>'
      + '<div class="row top stp-r"><div class="col" style="flex:1.3">' + ST(1, _STD7, cls='card')
      + ST(2, _lines(640, 190, (70, 130), (-20, 20), [(_SS, '#16213a', 5, 2)], [(85, 0, '85', 3), (115, 0, '115', 3), (100, 15, 'רווח מרבי: 15', 2)], step=10), cls='card') + '</div>'
      + '<div class="stp" style="flex:1">' + ''.join(ST(i + 3, f'<b>{i + 1}</b><span>{TX(x)}</span>', cls='si') for i, x in enumerate(_STP7)) + '</div></div>'
      + ST(6, TX('<b>היום ממשיכים מכאן:</b> אותה טבלה ואותן נוסחאות, עם אסטרטגיות חדשות. קודם סיכום קצר של מפגש 6.'), cls='band note'),
      kick='מפגש 7 · איפה עצרנו', cls='pfs')


# ---------------------------------------------------------------- a soft landing: lesson 6 in five steps
_R7 = [('V', 'קניית אוכף', 'קונים Call וגם Put, באותו מחיר מימוש. מרוויחים מתנועה חדה, לכל כיוון. ההפסד המרבי: שתי הפרמיות.', '=MAX(A9-B$2,0)-B$3', 'רכיב קנוי'),
       ('A', 'כתיבת אוכף', 'כותבים את שתיהן. מרוויחים מיציבות. הרווח המרבי: שתי הפרמיות, במחיר המימוש.', '=-(MAX(A9-B$2,0)-B$3)', 'רכיב כתוב'),
       (None, 'נקודות האיזון', 'בשני סוגי האוכף: מחיר המימוש, פחות ועוד סך הפרמיות.', '=B2-E2', 'איזון תחתון'),
       (None, 'הקונה מול הכותב', 'אותה עסקה משני הצדדים. מה שהקונה מרוויח, הכותב מפסיד, שקל מול שקל.', '=B9+C9', 'טור מסכם'),
       (None, 'מה נשאר זהה היום', 'טור לכל רכיב, MAX, מינוס לפני הסוגריים לרכיב כתוב, וטור מסכם. רק הרכיבים מתחלפים.', '=B9+C9', 'Total')]
if MODE == 'pdf':
    S('s-rec7', 'מה עשינו במפגש 6', 'סיכום מפגש 6: האוכף משני הצדדים, בחמש שורות',
      TABLE(['מה', 'במילים', 'באקסל'], [(a, b, F(c)) for _, a, b, c, _ in _R7]))
else:
    S('s-rec7', 'מה עשינו במפגש 6', 'סיכום מפגש 6: האוכף משני הצדדים, בחמש שורות',
      '<div class="r6g">' + ''.join(ST(i + 1, f'<b class="r6n">{_shp(s, "#ff6a4d" if s == "V" else "#16213a") if s else i + 1}</b><div class="r6t"><strong>{TX(a)}</strong><span>{TX(b)}</span></div><div class="r6x">{F(c)}<em>{TX(d)}</em></div>', cls='r6c' + (' r7s' if s else '')) for i, (s, a, b, c, d) in enumerate(_R7)) + '</div>'
      + ST(6, TX('<b>במפגש 6</b> שילבנו שתי אופציות <b>מסוגים שונים</b>, Call ו-Put, באותו מחיר מימוש. <b>היום</b> קודם קניית שוקת: שוב Call ו-Put, אבל במחירי מימוש שונים. אחר כך שתי אופציות <b>מאותו סוג</b>, במחירי מימוש שונים (מרווחים), ומניה עם אופציה (הגנה על מניה). הנוסחאות נשארות אותן נוסחאות.'), cls='band dg'),
      kick='מפגש 7 · סיכום מפגש 6', cls='rec6')

# ---------------------------------------------------------------- warm-up: two numbers from lesson 6, before anything new
_NQ7 = [NUMQ('n7a', 'קניית אוכף: מהי נקודת האיזון העליונה?', 110, 0.001, 'ש״ח', '$100 + (6 + 4) = 110$.', 'מחיר המימוש ועוד סך הפרמיות.'),
        NUMQ('n7b', 'קניית אוכף: מהו ההפסד המרבי?', -10, 0.001, 'ש״ח', 'שתי הפרמיות: $−(6 + 4) = −10$, במחיר 100 בדיוק.', 'כמה שולם היום?'),
        NUMQ('n7c', 'כתיבת אוכף, אותן אופציות: מה הרווח, אם המניה מסיימת ב-104?', 6, 0.001, 'ש״ח', 'ה-Call ממומש נגד הכותב: $−(4 − 6) = 2$. ה-Put פוקע: $+4$. סך הכול $6$.', 'טור לכל רכיב: Call כתוב, ואז Put כתוב.')]
_SPW = lambda S: -(_C(S, 100) - 6) - (_P(S, 100) - 4)
if MODE == 'pdf':
    S('s-warm7', 'חימום', 'חימום: שלושה מספרים מהמפגש הקודם', '<p>' + TX('Call 100 בפרמיה 6, ו-Put 100 בפרמיה 4. מכפיל 1.') + '</p>' + ''.join(_NQ7))
else:
    S('s-warm7', 'חימום', 'חימום: שלושה מספרים מהמפגש הקודם, לפני שממשיכים',
      '<div class="card gst">' + TX('<b>הנתונים:</b> Call 100 בפרמיה 6, ו-Put 100 בפרמיה 4. מכפיל 1. שני הסעיפים הראשונים: קניית אוכף. השלישי: כתיבת אוכף.') + '</div>'
      + '<div class="row n8g"><div class="col n8q">' + ''.join(ST(i + 1, q, cls='n8c') for i, q in enumerate(_NQ7)) + '</div>'
      + ST(4, '<b class="gt">' + TX('בדיקה בתרשים, אחרי שעניתם') + '</b>'
           + _lines(500, 300, (80, 120), (-20, 20), [(lambda S: -_SPW(S), '#ff6a4d', 5, 4), (_SPW, '#16213a', 5, 4)], [(110, 0, 'איזון: 110', 5), (100, -10, 'הפסד מרבי: 10−', 5), (104, 6, 'ב-104: 6', 6)], step=10)
           + _lg([('קניית אוכף', '#ff6a4d'), ('כתיבת אוכף', '#16213a')]), cls='card n8ch') + '</div>',
      kick='מפגש 7 · חימום', cls='s5 n8s')

_IC7 = {1: _shp('str'), 2: _shp('bull'), 3: _shp('bear'), 4: '<svg viewBox="0 0 90 50" class="shp6"><line x1="4" y1="25" x2="86" y2="25" stroke="#c8cfdd" stroke-width="2"/><polyline points="8,40 40,40 64,12 82,12" fill="none" stroke="#0f9d90" stroke-width="5" stroke-linejoin="round"/><path d="M14 46h22" stroke="#e0454f" stroke-width="3"/></svg>',
        5: '<svg viewBox="0 0 120 70"><rect x="10" y="6" width="100" height="58" rx="4" fill="#fff" stroke="#217346" stroke-width="3"/><rect x="10" y="6" width="100" height="12" fill="#217346"/><path d="M10 30h100M10 42h100M10 54h100M40 18v46M70 18v46" stroke="#c6dfcf" stroke-width="2"/><rect x="72" y="32" width="36" height="9" fill="#fff4c2" stroke="#e8b400" stroke-width="1.5"/></svg>'}
ROUTE7 = [(1, 'קניית שוקת', 'כ-45 דקות', ['ממשיכים מהאוכף', 'Call ו-Put מחוץ לכסף', 'טבלה ותרשים באקסל', 'שוקת מול אוכף']),
          (2, 'מרווח עולה', 'כ-60 דקות', ['בתוך הכסף, בכסף, מחוץ לכסף', 'קונים Call נמוך, כותבים Call גבוה', 'טבלה ותרשים באקסל', 'מול Call עירום: מה מרוויחים']),
          (3, 'מרווח יורד', 'כ-50 דקות', ['קונים Put גבוה, כותבים Put נמוך', 'ארבע נקודות בתרשים', 'עולה או יורד? תרגול', 'נסו לבד, באקסל']),
          (4, 'הגנה על מניה', 'כ-50 דקות', ['מניה ו-Put: רצפה', 'מניה ו-Call כתוב: תקרה והכנסה', 'גידור זול: רצפה ותקרה', 'לכל אחת: נוסחאות ותרגיל באקסל']),
          (5, 'תרגול עצמי', 'עבודה עצמית', ['ארבע שאלות על המפגש', 'בכל גיליון: רמז ושלב אחר שלב', 'אקסל ריק, לבנייה מאפס', 'קבצי אקסל עם פתרונות'])]
if MODE == 'pdf':
    S('s-route', 'מסלול המפגש', 'המסלול: שוקת, מרווחים, ואז הגנה על מניה',
      TABLE(['חלק', 'מה עושים', 'זמן'], [(f'{n}. {t}', ' · '.join(it), m) for n, t, m, it in ROUTE7]))
else:
    _cards = ''.join(ST(n, f'<div class="r6i">{_IC7[n]}</div><div class="r6h"><b>{n}</b><strong>{TX(t)}</strong></div><ul>' + ''.join(f'<li>{TX(x)}</li>' for x in it)
                     + f'</ul><div class="r6f"><em>{TX(m)}</em><button class="r6go" data-go="p-{n}">למעבר לחלק ◀</button></div>', cls='r6card') for n, t, m, it in ROUTE7)
    S('s-route', 'מסלול המפגש', 'המסלול: שוקת, מרווחים, ואז הגנה על מניה',
      '<div class="r6route r7route">' + _cards + '</div>'
      + ST(5, TX('<b>הכלל של המפגשים האלה:</b> אסטרטגיה אחר אסטרטגיה, ולכל אחת: שקף כותרת, רציונל עסקי, צורה, נוסחאות, בנייה באקסל ותרגול. קריאת נתונים כלכליים וקטעי עיתונות תגיע רק בהמשך הקורס.'), cls='band note'),
      kick='מפגש 7 · המסלול')
