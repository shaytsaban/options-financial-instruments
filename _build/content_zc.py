# The chart helpers of content_s5.py (_xf, _spec, _ZC, _TIPK, _tipc, _zv, _zsvg), loaded without its lesson 6 slides.
# Lesson 7 onward: the code is read from content_s5.py itself, so the two lessons draw with one source and lesson 6 stays untouched.
_src = R('content_s5.py')
exec(_src[_src.index('def _xf('):_src.index('_FAMS = [')], globals())
exec(_src[_src.index('_COLN = '):_src.index('for _sid, _t, _h, _lead, _specs in _FAMS:')], globals())
