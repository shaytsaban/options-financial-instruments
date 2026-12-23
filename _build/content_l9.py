# Lesson 9 (28.12.2026, draft), rebuilt 23.12.2026: the butterfly practice that lesson 8 did not reach, then holding a share
# (Protective Put, Covered Call, Collar), with a ladder of six exercises from easy to hard, and self practice.
# art9.py: drawings. content_l9.py: opening and part 1. content_l9b.py: the part 1 sheet. content_l9s.py: part 2. content_l9x.py: parts 3 and 4. xw.js: the payoff lab.
def _take(f, ids=None, subs=()):
    """Slides of another lesson, with changed part numbers."""
    src = R(f)
    for a, b in subs: src = src.replace(a, b)
    n0 = len(SL)
    exec(compile(src, f, 'exec'), globals())
    if ids is not None: SL[n0:] = [x for x in SL[n0:] if x['id'] in ids]


_take('content_l8.py', [])          # helpers only
_take('content_l7s.py', [])
if MODE != 'pdf': LMETA.update(art=TITLE9(), endart='<div class="end9">' + ''.join(f'<div>{HOUSE(f, r)}<b>{t}</b></div>' for f, r, t in ((True, False, 'Protective Put: רצפה'), (False, True, 'Covered Call: תקרה'), (True, True, 'Collar: גם וגם'))) + '</div>')


def LAB(sid, title, h, kick, cfg, tasks, intro=None):
    """The payoff lab: guess first, move the price, then reveal the answer. tasks: (question, answer), one click each."""
    if MODE == 'pdf':
        S(sid, title, h, (f'<p>{TX(intro)}</p>' if intro else '') + TABLE(['שאלה', 'תשובה'], tasks))
        return
    NACT[0] += 1
    t = ''.join(f'<div class="lbq"><b>{i + 1}</b><span>{TX(q)}</span>' + ST(i + 1, TX(a), cls='lba') + '</div>' for i, (q, a) in enumerate(tasks))
    S(sid, title, h, f'<div class="lbt">{t}</div><div class="act plab" id="{sid}-w" data-cfg="{_cfg(cfg)}"></div>', kick=kick, cls='labs9')


def SHOPT(items):
    """Options of a sorter with the shape above the name, so that the shape and the name are learned together."""
    return [n if MODE == 'pdf' else f'{_shp(k, c)}<span>{n}</span>' for k, n, c in items]


_SHP.update({'pp': '8,40 40,40 82,6', 'cc': '8,44 50,10 82,10', 'col': '8,38 34,38 58,14 82,14', 'fly': '8,38 28,38 45,8 62,38 82,38'})
SL.append(dict(id='s-title', title='פתיחה', kind='title', part=None, h='אסטרטגיות: הגנה על מניה', body='', cls='', kick=None))
CUR[0] = None

# ---------------------------------------------------------------- where lesson 8 stopped: the butterfly against the written straddle, now with a slider
_L = lambda t, k, p, q: dict(t=t, k=k, p=p, q=q)
_STR9 = dict(lab='כתיבת אוכף', sub='גבינו 9 ועוד 9', col='#ff6a4d', legs=[_L('C', 100, 9, -1), _L('P', 100, 9, -1)])
_FLY9 = dict(lab='קניית פרפר', sub='שילמנו 6 נטו', col='#0f9d90', legs=[_L('C', 80, 21, 1), _L('C', 100, 9, -2), _L('C', 120, 3, 1)])
LAB('s-stop8', 'איפה עצרנו', 'איפה עצרנו: פרפר מול כתיבת אוכף. הזיזו את המחיר', 'מפגש 9 · איפה עצרנו',
    dict(xr=[50, 150], yr=[-40, 25], xt=10, yt=10, start=100, sum=False, series=[_STR9, _FLY9], presets=[[100, 'שקט: 100'], [120, 'תנועה: 120'], [150, 'זינוק: 150'], [60, 'צניחה: 60']],
         say='<b>המניה ב-100, הצפי: יציבות.</b> כתיבת אוכף: Call 100 ו-Put 100, כל אחת ב-9. קניית פרפר: Call 80 ב-21, פעמיים Call 100 ב-9, Call 120 ב-3.'),
    [('המניה לא זזה, 100. מי מרוויח יותר, ובכמה?', 'האוכף: 18 מול 14. ההפרש, 4, הוא מחיר שתי ההגנות של הפרפר.'),
     ('המניה מזנקת ל-150. מי במצב טוב יותר?', 'הפרפר: מפסיד 6. כותב האוכף מפסיד 32, ובלי גבול.'),
     ('אז מה בעצם קונים בפרפר?', 'שינה שקטה: מוותרים על 4 בשיא, וההפסד לא יעלה על 6.')],
    intro='המניה ב-100, הצפי: יציבות. כתיבת אוכף: Call 100 ו-Put 100, כל אחת ב-9. קניית פרפר: Call 80 ב-21, פעמיים Call 100 ב-9, Call 120 ב-3.')

# ---------------------------------------------------------------- warm-up: retrieval of the strangle and the butterfly
_NQ9 = [NUMQ('n91', 'שוקת: מהי נקודת האיזון העליונה?', 75, 0.001, 'ש״ח', 'עלות $3 + 2 = 5$, ולכן $70 + 5 = 75$.', 'מחיר המימוש של ה-Call ועוד העלות.'),
        NUMQ('n92', 'פרפר: מה העלות?', 3, 0.001, 'ש״ח', '$12 + 3 − 2 × 6 = 3$.', 'שני הקצוות, פחות פעמיים המרכז.'),
        NUMQ('n93', 'פרפר: מהו הרווח המרבי?', 7, 0.001, 'ש״ח', '$(60 − 50) − 3 = 7$, במחיר 60.', 'המרחק מהקצה למרכז, פחות העלות.')]
_D9 = [('שוקת', '#ff6a4d', 'str', 'קונים Call 70 ב-3, וקונים Put 50 ב-2.'), ('פרפר', '#16213a', 'fly', 'קונים Call 50 ב-12, כותבים שתי Call 60 ב-6 כל אחת, וקונים Call 70 ב-3.')]
_SG9 = lambda S: _C(S, 70) - 3 + _P(S, 50) - 2
_FL9 = lambda S: _C(S, 50) - 12 + 12 - 2 * _C(S, 60) + _C(S, 70) - 3
if MODE == 'pdf':
    S('s-warm8', 'חימום', 'חימום: שלושה מספרים מהמפגש הקודם', ''.join(f'<p><b>{a}:</b> {TX(d)}</p>' for a, _, _, d in _D9) + ''.join(_NQ9))
else:
    S('s-warm8', 'חימום', 'חימום: שלושה מספרים, לפני שממשיכים',
      '<div class="wd9">' + ''.join(f'<div class="card" style="--cc:{c}">{_shp(k, c)}<p><b>{a}:</b> {TX(d)}</p></div>' for a, c, k, d in _D9) + '</div>'
      + _RMS('שוקת: איזון עליון = K של ה-Call ועוד העלות<br>פרפר: עלות = שני הקצוות פחות פעמיים המרכז<br>פרפר: רווח מרבי = המרחק למרכז פחות העלות')
      + '<div class="row n8g"><div class="col n8q">' + ''.join(ST(i + 1, q, cls='n8c') for i, q in enumerate(_NQ9)) + '</div>'
      + ST(4, '<b class="gt">' + TX('בדיקה בתרשים, אחרי שעניתם') + '</b>'
           + _lines(500, 300, (30, 90), (-10, 15), [(_SG9, '#ff6a4d', 5, 4, 'שוקת: איזון ב-45 וב-75.'), (_FL9, '#16213a', 5, 4, 'פרפר: שיא 7 במחיר 60, הפסד מרבי 3.')], [(75, 0, 'איזון: 75', 5), (60, 7, 'שיא: 7', 6)], step=10, ytick=5)
           + _lg([('שוקת', '#ff6a4d'), ('פרפר', '#16213a')]), cls='card n8ch') + '</div>',
      kick='מפגש 9 · חימום', cls='s5 n8s')

# ---------------------------------------------------------------- the route: four parts, and the ladder of exercises
_R9 = [(1, 'פרפר: שיקול דעת', 'כ-25 דקות', ['איזו אסטרטגיה למי', 'שלושה מספרים לבד', 'מתי הפרפר עדיף על אוכף'], BUTTER),
       (2, 'הגנה על מניה', 'כ-75 דקות', ['Put קנוי: רצפה', 'Call כתוב: תקרה והכנסה', 'שניהם יחד: Collar', 'מדרגות 1 עד 3 בסולם'], HOUSE),
       (3, 'שאלות משולבות', 'כ-35 דקות', ['איפה הטעות', 'מדרגות 4 עד 6 בסולם', 'סיכום שבע האסטרטגיות'], STAIRS),
       (4, 'תרגול עצמי', 'עבודה עצמית', ['קל, בינוני, מאתגר', 'רמז, שלב אחר שלב, בדיקה', 'קבצי אקסל עם פתרונות'], SHEETI)]
_NTE9 = '<b>ההנחות בכל המפגש:</b> אופציות אירופיות, אותו מועד פקיעה, מכפיל 1 (אלא אם כתוב אחרת), בלי עמלות ובלי דיבידנדים. הרווח מחושב בפקיעה.'
if MODE == 'pdf':
    S('s-route', 'מסלול המפגש', 'המסלול: פרפר, הגנה על מניה, ושאלות משולבות', TABLE(['חלק', 'מה עושים', 'זמן'], [(f'{n}. {t}', ' · '.join(it), m) for n, t, m, it, _ in _R9]) + '<p>' + TX(_NTE9) + '</p>')
else:
    S('s-route', 'מסלול המפגש', 'המסלול: פרפר, הגנה על מניה, ושאלות משולבות',
      '<div class="rt9">' + ''.join(ST(n, f'{art()}<div class="rt9h"><b>{n}</b><strong>{TX(t)}</strong></div><ul>' + ''.join(f'<li>{TX(x)}</li>' for x in it)
                                       + f'</ul><div class="rt9f"><em>{TX(m)}</em><button class="r6go" data-go="p-{n}">למעבר לחלק ◀</button></div>', cls='card rt9c') for n, t, m, it, art in _R9) + '</div>'
      + ST(5, TX(_NTE9), cls='band note'), kick='מפגש 9 · המסלול', cls='rts9')

LADDER = [('e91', 'קל', 'מניה אחת, שני תרחישים', 'Protective Put'), ('e92', 'קל', 'טבלה, תרשים ושקלים', 'Covered Call'), ('x11', 'בינוני', '1,000 מניות, מתחילתו ועד סופו', 'Collar'),
          ('e94', 'בינוני', 'איזו הגנה קונים', 'שלוש חלופות'), ('e95', 'מאתגר', 'מהטבלה חזרה אל הנתונים', 'אסטרטגיה עלומה'), ('e96', 'מאתגר', 'החלטת הנהלה', 'שלוש חלופות, שלושה תרחישים')]
_LCOL = ['#2fae66', '#6cab35', '#d99a00', '#e8791a', '#dd5226', '#b82d1c']
RUNG = lambda n: f'סולם התרגילים · מדרגה {n} מתוך 6 · {LADDER[n - 1][1]}'
if MODE == 'pdf':
    S('s-lad', 'סולם התרגילים', 'סולם התרגילים: שש מדרגות, מהקל אל הכבד', TABLE(['מדרגה', 'רמה', 'מה עושים', 'נושא'], [(str(i + 1), a, b, c) for i, (_, a, b, c) in enumerate(LADDER)]))
else:
    S('s-lad', 'סולם התרגילים', 'סולם התרגילים: שש מדרגות, מהקל אל הכבד',
      '<div class="ld9">' + ''.join(ST(i + 1, f'<button data-go="{k}"><b>{i + 1}</b><em>{lv}</em><strong>{TX(a)}</strong><small>{TX(b)}</small></button>', cls='ld9s').replace('class="st ld9s"', f'class="st ld9s" style="--h:{192 + i * 47}px;--cc:{_LCOL[i]}"') for i, (k, lv, a, b) in enumerate(LADDER)) + '</div>'
      + ST(7, TX('<b>איך עובדים בכל מדרגה:</b> קודם לבד. נתקעתם? ״רמז״. עדיין תקועים? ״שלב אחר שלב״. בסוף ״בדיקה״. מדרגות 1 עד 3 באות מיד אחרי האסטרטגיה שלהן, ומדרגות 4 עד 6 בחלק 3.'), cls='band note'), kick='מפגש 9 · סולם התרגילים', cls='lds9')

# ---------------------------------------------------------------- part 1: the butterfly, judgement and practice
opener(1, 'פרפר: שיקול דעת', 'שאלת החלק: למי מתאימה כל אסטרטגיה, ומה משלמים על הגנה?', ['התאמת אסטרטגיה למשקיע, לפי הצפי ולפי הסיכון', 'שלושה מספרים, לבד', 'באקסל: מאיזה מחיר הפרפר עדיף על כתיבת אוכף', 'המענה לסעיף התיאורטי'], '25')
SL[-1]['meme'] = ('sleep', 'קונה הפרפר, בוקר אחרי', 'המניה לא זזה. בדיוק כמו שהזמנתי')
SORTER('a-sortf', 'איזו אסטרטגיה?', 'לכל משקיע, איזו אסטרטגיה מתאימה?', 'שואלים שתי שאלות: האם הוא צופה תנועה או יציבות? והאם הוא מוכן להפסד לא מוגבל?',
       SHOPT([('V', 'קניית אוכף', '#ff6a4d'), ('str', 'קניית שוקת', '#ff6a4d'), ('A', 'כתיבת אוכף', '#0f9d90'), ('fly', 'קניית פרפר', '#0f9d90')]),
       [('צופה תנועה חדה, לכל כיוון, ומוכן לשלם פרמיה גבוהה.', 0, 'תנועה, ואופציות בכסף: כל שינוי מוסיף ערך מיד.'),
        ('לפני פסק דין שיקפיץ את המניה או יפיל אותה, עם תקציב קטן לפרמיות.', 1, 'תנועה, בתקציב קטן: אופציות מחוץ לכסף.'),
        ('צופה יציבות, ומוכן להפסד לא מוגבל תמורת פרמיה גבוהה היום.', 2, 'יציבות, בלי הגנה: כותבים Call ו-Put, וגובים.'),
        ('קרן שאסור לה להפסיד סכום לא מוגבל, וצופה שהמניה לא תזוז.', 3, 'יציבות, עם הגנה: בפרפר ההפסד המרבי הוא העלות.')])
_take('content_l8f.py', ['s-numf'], [("'חלק 2", "'חלק 1"), ('opener(2,', 'opener(1,'), ('_lines(500, 215, (30, 70)', '_lines(500, 330, (30, 70)')])
