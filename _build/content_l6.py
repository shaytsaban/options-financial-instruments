# Lesson 6 (7.12.2026): a short summary of lesson 5, the introduction to strategies and the long straddle (content_s5.py, taught to slide 26, s-next),
# the short straddle from his class sheet Book2.xlsx (content_l6w.py), and self practice (content_l6h.py). Live data and the full question (content_l6b.py) are parked for meeting 12.
SL.append(dict(id='s-title', title='פתיחה', kind='title', part=None, h='אסטרטגיות מובנות: קניית אוכף וכתיבת אוכף', body='', cls='', kick=None))
_R5 = [('העיקרון', 'בכל מחיר, הרווח הכולל הוא סכום הרכיבים. הקו הכולל הוא סכום הקווים.', '=B2+C2', 'טור מסכם'),
       ('רכיב קנוי', 'כמות × (תזרים − פרמיה). Call: התזרים הוא MAX של המחיר פחות K, לבין 0.', '=MAX(A2-100,0)-6', 'Long Call 100'),
       ('רכיב כתוב', 'אותה נוסחה של הקונה, עם מינוס לפני הסוגריים.', '=-(MAX(A2-110,0)-2)', 'Short Call 110'),
       ('פרמיה נטו ותקרה', 'שולמה פחות התקבלה. כתיבה מוזילה, ומגבילה את הרווח.', '=6-2', 'פרמיה נטו: 4'),
       ('שיפוע ונקודת איזון', 'איפה הסימן מתחלף? השינוי הנדרש ברווח, חלקי השיפוע.', '=80+7.5/1', 'מהמפגש: 87.5'),
       ('חילוץ על מדד', 'קודם מחלקים את היעד במכפיל ובכמות, ואז מחלצים.', '=9000/(50*5)', '36 נקודות')]
if MODE == 'pdf':
    S('s-rec6', 'מה עשינו במפגש 5', 'סיכום מפגש 5: שילובים שבנינו בעצמנו, בשש שורות',
      TABLE(['מה', 'במילים', 'באקסל'], [(a, b, F(c)) for a, b, c, _ in _R5]))
else:
    S('s-rec6', 'מה עשינו במפגש 5', 'סיכום מפגש 5: שילובים שבנינו בעצמנו, בשש שורות',
      '<div class="r6g">' + ''.join(ST(i + 1, f'<b class="r6n">{i + 1}</b><div class="r6t"><strong>{TX(a)}</strong><span>{TX(b)}</span></div><div class="r6x">{F(c)}<em>{TX(d)}</em></div>', cls='r6c') for i, (a, b, c, d) in enumerate(_R5)) + '</div>'
      + ST(7, TX('<b>במפגש 5</b> בנינו שילובים בעצמנו, מהמכשירים עצמם: Call ו-Put, קנויים וכתובים. <b>היום</b> עוברים לאסטרטגיות מובנות: שילובים מוכרים, שלכל אחד מהם תפקיד מוגדר. הנוסחאות נשארות אותן נוסחאות: טור לכל רכיב, MAX, וטור מסכם.'), cls='band dg'),
      kick='מפגש 6 · סיכום מפגש 5', cls='rec6')
_IC = {1: '<svg viewBox="0 0 120 70"><line x1="6" y1="40" x2="114" y2="40" stroke="#c8cfdd" stroke-width="2"/><polyline points="8,58 45,58 75,18 112,18" fill="none" stroke="#16213a" stroke-width="5" stroke-linejoin="round"/><polyline points="8,10 60,52 112,10" fill="none" stroke="#ff6a4d" stroke-width="3" stroke-dasharray="6 4"/></svg>',
       2: '<svg viewBox="0 0 120 70"><rect x="14" y="6" width="92" height="58" rx="6" fill="#fffdf6" stroke="#1b2d55" stroke-width="3"/><rect x="24" y="15" width="40" height="8" rx="2" fill="#1b2d55"/><rect x="24" y="30" width="72" height="5" rx="2" fill="#ffe1d9"/><rect x="24" y="40" width="72" height="5" rx="2" fill="#d9eefb"/><rect x="24" y="50" width="50" height="5" rx="2" fill="#dff3e6"/><rect x="70" y="14" width="26" height="12" rx="2" fill="#c8cfdd"/></svg>',
       3: '<svg viewBox="0 0 120 70"><rect x="28" y="4" width="64" height="62" rx="6" fill="#fff" stroke="#1b2d55" stroke-width="3"/><path d="M38 20l5 5 9-10M38 38l5 5 9-10M38 56l5 5 9-10" fill="none" stroke="#0f9d90" stroke-width="3.5" stroke-linecap="round"/><rect x="58" y="19" width="26" height="5" rx="2" fill="#c8cfdd"/><rect x="58" y="37" width="26" height="5" rx="2" fill="#c8cfdd"/><rect x="58" y="55" width="26" height="5" rx="2" fill="#c8cfdd"/></svg>',
       4: '<svg viewBox="0 0 120 70"><rect x="10" y="6" width="100" height="58" rx="4" fill="#fff" stroke="#217346" stroke-width="3"/><rect x="10" y="6" width="100" height="12" fill="#217346"/><path d="M10 30h100M10 42h100M10 54h100M40 18v46M70 18v46" stroke="#c6dfcf" stroke-width="2"/><rect x="72" y="32" width="36" height="9" fill="#fff4c2" stroke="#e8b400" stroke-width="1.5"/></svg>'}
ROUTE6 = [(1, 'אסטרטגיות מובנות', 'כ-90 דקות', ['המשפך ומפת האסטרטגיות', 'רצפה, תקרה, עלות הגידור', 'שלוש משפחות, בונים באקסל', 'קניית אוכף עד הסוף']),
          (2, 'כתיבת אוכף', 'כ-60 דקות', ['האסטרטגיה ההפוכה', 'הילה וקקמייקה: טבלה מ-0 עד 200', 'נקודות איזון ושינוי מרבי', 'הקונה מול הכותב']),
          (3, 'תרגול עצמי', 'עבודה עצמית', ['קניית אוכף', 'כתיבת אוכף', 'קונה וכותב, אותה עסקה', 'קבצי אקסל עם פתרונות'])]
if MODE == 'pdf':
    S('s-route', 'מסלול המפגש', 'המסלול: אסטרטגיות מובנות, והאוכף משני הצדדים',
      TABLE(['חלק', 'מה עושים', 'זמן'], [(f'{n}. {t}', ' · '.join(it), m) for n, t, m, it in ROUTE6]))
else:
    _cards = ''.join(ST(n, f'<div class="r6i">{_IC[n]}</div><div class="r6h"><b>{n}</b><strong>{TX(t)}</strong></div><ul>' + ''.join(f'<li>{TX(x)}</li>' for x in it)
                     + f'</ul><div class="r6f"><em>{TX(m)}</em><button class="r6go" data-go="p-{n}">למעבר לחלק ◀</button></div>', cls='r6card') for n, t, m, it in ROUTE6)
    S('s-route', 'מסלול המפגש', 'המסלול: אסטרטגיות מובנות, והאוכף משני הצדדים',
      '<div class="r6route">' + _cards + '</div>'
      + ST(4, TX('<b>הסדר:</b> קודם קניית אוכף, ואחריה האסטרטגיה ההפוכה: כתיבת אוכף. במפגשים הבאים: אסטרטגיה אחר אסטרטגיה, עם תרגול רב. קריאת נתונים כלכליים וקטעי עיתונות תגיע רק בהמשך הקורס.'), cls='band note'),
      kick='מפגש 6 · המסלול')
