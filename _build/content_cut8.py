# Lesson 8 as taught on 21.12.2026: the class reached slide 29 (the butterfly against the written straddle). Slides 30 to 35 were only flipped through
# and the stock family was not reached, so they are dropped here and built into lesson 9 (content_l9.py).
_DROP = {'a-sortf', 'tf', 's-numf', 'm-b4', 'p-3', 's-t11', 's-pp11', 's-k11p', 'd11p', 's-cc11', 's-k11c', 'd11c', 's-col11', 's-k11l', 'd11l', 't11', 'a-sort11',
         'x11', 'a-spot', 'a-sortall', 's-stop3', 'm-b5', 's-sum7', 'hp17'}
_keep = [x for x in SL if x['id'] not in _DROP]
_self = [x for x in _keep if x['id'] in ('xg', 'xf')]                # the "try alone" sheets were not solved in class: they open the self practice
_keep = [x for x in _keep if x['id'] not in ('xg', 'xf')]
_i = [x['id'] for x in _keep].index('p-4')
_keep[_i + 1:_i + 1] = _self
for _s in _keep:
    if _s['id'] == 'p-4':
        _s.update(id='p-3', title='פתיחת חלק 3: תרגול עצמי', part=3, learn=['נסו לבד: קניית שוקת, קניית פרפר', 'שתי שאלות נוספות: בחירת מרווח בפרפר, ושוקת לפני הכרזה', 'בגיליון: רמז, ״שלב אחר שלב״ עם פתרון מפורט, ובדיקה', 'אותן שאלות בקובץ האקסל של המפגש'])
    if _s['part'] == 4: _s['part'] = 3
    if _s.get('kick'): _s['kick'] = _s['kick'].replace('חלק 4 · תרגול עצמי', 'חלק 3 · תרגול עצמי')
SL[:] = [x for x in _keep if not (MODE == 'pdf' and x['id'].startswith('m-b'))]      # meme breaks are for the screen only
