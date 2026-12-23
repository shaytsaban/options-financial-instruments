# Chart and shape helpers shared by lessons 7 and 8 (spreads, strangle, stock strategies).


import html as _h
def _tipa(t): return f' data-tip="{_h.escape(t, quote=True)}"' if t else ''
def _TIPD(t):
    """A default explanation for a chart label, by what it says."""
    for key, tip in (('איזון', 'נקודת איזון: המחיר בפקיעה שבו הרווח הכולל הוא בדיוק אפס. מעבר אליה, בכיוון הנכון, מרוויחים.'), ('שיא', 'הרווח המרבי: הנקודה הגבוהה ביותר בגרף. אין מחיר שבו מרוויחים יותר.'),
                     ('רווח מרבי', 'הרווח הגדול ביותר האפשרי באסטרטגיה.'), ('רצפה', 'הרצפה: ההפסד לא יורד מתחת לנקודה הזאת, גם אם המניה צונחת.'), ('תקרה', 'התקרה: הרווח לא עולה מעל הנקודה הזאת, גם אם המניה מזנקת.'),
                     ('הפסד', 'ההפסד הגדול ביותר האפשרי. באסטרטגיות שקונים בהן אופציות, הוא העלות ששולמה.')):
        if key in t: return tip
    if t.endswith('−'): return 'ההפסד הגדול ביותר האפשרי: כל העלות ששולמה.'
    return ''


def _lines(W, H, xr, yr, series, marks=(), zones=(), step=10, ytick=10):
    """A payoff chart drawn by hand: series = [(fn, colour, width, n)], one deck click each; marks = [(x, y, text, n)]; zones = [(x0, x1, colour, n)]."""
    x0, x1 = xr; lo, hi = yr; AX = LESSON >= 8; ml, mr, mt, mb = (54, 12, 12, 42) if AX else (38, 12, 12, 24)
    X = lambda S: ml + (S - x0) / (x1 - x0) * (W - ml - mr); Y = lambda v: mt + (hi - max(lo, min(hi, v))) / (hi - lo) * (H - mt - mb)
    g = []
    for a, b, col, n in zones:
        g.append(f'<g class="st" data-n="{n * 10}"><rect x="{X(a):.1f}" y="{mt}" width="{X(b) - X(a):.1f}" height="{H - mt - mb}" fill="{col}" opacity=".55"/></g>')
    for v in range(lo, hi + 1, ytick):
        g.append(f'<line x1="{ml}" x2="{W - mr}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" class="{"z0" if v == 0 else "zg"}"/><text x="{ml - 5}" y="{Y(v) + 4:.1f}" text-anchor="end" class="zk">{str(v).replace("-", "−")}</text>')
    for S in range(x0, x1 + 1, step): g.append(f'<text x="{X(S):.1f}" y="{H - (24 if AX else 7)}" text-anchor="middle" class="zk">{S}</text>')
    xs = [x0 + i * (x1 - x0) / 120 for i in range(121)]
    for sr in series:
        fn, col, w, n = sr[:4]; tp = _tipa(sr[4]) if len(sr) > 4 and AX else ''
        pts = ' '.join(f'{X(S):.1f},{Y(fn(S)):.1f}' for S in xs)
        g.append(f'<g class="st{" tp" if tp else ""}" data-n="{n * 10}"{tp}><polyline class="zc-t zd" style="stroke:{col};stroke-width:{w};stroke-dasharray:none" points="{pts}"/></g>')
    for mk in marks:
        x, y, t, n = mk[:4]; tp = _tipa(mk[4] if len(mk) > 4 else _TIPD(t)) if AX else ''
        up = Y(y) > mt + 34
        tw = len(t) * 7.6 + 14
        g.append(f'<g class="st{" tp" if tp else ""}" data-n="{n * 10}"{tp}><circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="5" class="zm"/><g class="zl"><rect x="{X(x) - tw / 2:.1f}" y="{Y(y) + (-30 if up else 9):.1f}" width="{tw:.1f}" height="20" rx="5"/><text x="{X(x):.1f}" y="{Y(y) + (-15 if up else 24):.1f}" text-anchor="middle">{t}</text></g></g>')
    if AX: g.append(f'<text x="{(ml + W - mr) / 2:.0f}" y="{H - 2}" text-anchor="middle" class="zax">מחיר המניה בפקיעה</text><text transform="translate(13 {(mt + H - mb) / 2:.0f}) rotate(-90)" text-anchor="middle" class="zax">רווח / הפסד</text>')
    return f'<svg viewBox="0 0 {W} {H}" dir="ltr" class="zsvg" style="width:100%;height:auto">' + ''.join(g) + '</svg>'


def _lg(items): return '<div class="zlg2">' + ''.join(f'<span><i style="border-color:{c}"></i>{TX(t)}</span>' for t, c in items) + '</div>'


_C = lambda S, k: max(S - k, 0)
_P = lambda S, k: max(k - S, 0)
_SHP = {'str': '8,6 30,40 60,40 82,6', 'V': '8,6 45,44 82,6', 'A': '8,44 45,6 82,44', 'bull': '8,40 34,40 56,10 82,10', 'bear': '8,10 34,10 56,40 82,40'}
def _shp(k, col='#16213a'):
    return f'<svg viewBox="0 0 90 50" class="shp6"><line x1="4" y1="25" x2="86" y2="25" stroke="#c8cfdd" stroke-width="2"/><polyline points="{_SHP[k]}" fill="none" stroke="{col}" stroke-width="5" stroke-linejoin="round"/></svg>'


def HAND(sid, title, h, xr, yr, steps, kick, step=10, ytick=10, W=560, H=500, band=None, bg=()):
    """A payoff chart drawn by hand, click by click, beside one card per click: what is drawn, what the table says, the formula, and why it is so.
    steps: dict(seg=[(x, y)], dots=[(x, y)], guide=[(x, y)], call=(x, y, text), head, tbl, eq, why)."""
    if MODE == 'pdf':
        S(sid, title, h, '<ul>' + ''.join(f'<li><b>{TX(s["head"])}:</b> {" ".join(v + " (" + l + ")" for v, l in s.get("parts", ()))} {TX(s.get("tbl", ""))} {TX(s["why"])} <span dir="ltr">{s.get("eq", "")}</span></li>' for s in steps) + '</ul>')
        return
    x0, x1 = xr; lo, hi = yr; ml, mr, mt, mb = 56, 14, 14, 44
    X = lambda v: ml + (v - x0) / (x1 - x0) * (W - ml - mr); Y = lambda v: mt + (hi - v) / (hi - lo) * (H - mt - mb)
    g = []
    for v in range(lo, hi + 1, ytick):
        g.append(f'<line x1="{ml}" x2="{W - mr}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" class="{"z0" if v == 0 else "zg"}"/><text x="{ml - 6}" y="{Y(v) + 5:.1f}" text-anchor="end" class="zk">{str(v).replace("-", "−")}</text>')
    for v in range(x0, x1 + 1, step): g.append(f'<text x="{X(v):.1f}" y="{H - 26}" text-anchor="middle" class="zk">{v}</text>')
    for _pts, _col, _t, _tx, _ty in bg:
        g.append(f'<polyline points="' + ' '.join(f'{X(a):.1f},{Y(b):.1f}' for a, b in _pts) + f'" fill="none" stroke="{_col}" stroke-width="3" stroke-dasharray="8 7" opacity=".7"/><text x="{X(_tx):.1f}" y="{Y(_ty):.1f}" text-anchor="middle" style="font:700 15px Roboto,sans-serif;fill:{_col}">{_t}</text>')
    _clk = 0; _plan = []
    for s in steps:
        _a = _clk + 1; _clk += 1 + len(s.get('parts', ())) + (1 if s.get('parts') else 0)
        _plan.append((_a, _clk))
    for i, s in enumerate(steps):
        n = _plan[i][1] * 10; o = []
        for x, y in s.get('guide', []):
            o.append(f'<line x1="{X(x):.1f}" x2="{X(x):.1f}" y1="{Y(0):.1f}" y2="{Y(-0.001 if y == 0 else y):.1f}" stroke="#e63946" stroke-width="2" stroke-dasharray="5 5"/>')
        seg = s.get('seg')
        if seg: o.append('<polyline fill="none" stroke="#e63946" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" points="' + ' '.join(f'{X(a):.1f},{Y(b):.1f}' for a, b in seg) + '"/>')
        for x, y in s.get('dots', []): o.append(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="8" fill="#fff" stroke="#e63946" stroke-width="4"/>')
        if s.get('call'):
            cx, cy, t = s['call']; tw = len(t) * 8.4 + 18
            o.append(f'<rect x="{X(cx) - tw / 2:.1f}" y="{Y(cy) - 14:.1f}" width="{tw:.1f}" height="28" rx="8" fill="#fff7d6" stroke="#e0a100" stroke-width="2"/><text x="{X(cx):.1f}" y="{Y(cy) + 6:.1f}" text-anchor="middle" style="font:700 16px Roboto,sans-serif;fill:#16213a">{t}</text>')
        tip = s['head'] + ': ' + s['why']
        g.append(f'<g class="st tp" data-n="{n}"{_tipa(tip)}>' + ''.join(o) + '</g>')
    g.append(f'<text x="{(ml + W - mr) / 2:.0f}" y="{H - 2}" text-anchor="middle" class="zax">מחיר המניה בפקיעה</text><text transform="translate(14 {(mt + H - mb) / 2:.0f}) rotate(-90)" text-anchor="middle" class="zax">רווח / הפסד</text>')
    svg = f'<svg viewBox="0 0 {W} {H}" dir="ltr" class="zsvg" style="width:100%;height:auto">' + ''.join(g) + '</svg>'
    def _card(i, s):
        a0, a1 = _plan[i]; ps = s.get('parts')
        eq = (f' <span class="heq" dir="ltr">{s["eq"]}</span>' if ps else f' <span class="heq">{TX("$" + s["eq"] + "$")}</span>') if s.get('eq') else ''
        tail = (f'<em>{TX(s["tbl"])}</em>' if s.get('tbl') else '') + f'<p>{TX(s["why"])}</p>'
        if not ps:
            return ST(a0, f'<b class="hn">{i + 1}</b><div class="hb"><strong>{TX(s["head"])}</strong>{eq}{tail}</div>', cls='card hsc')
        row = ''.join(ST(a0 + 1 + j, f'<span class="hpt"><b dir="ltr">{v}</b><i>{TX(lab)}</i></span>', cls='hpw') for j, (v, lab) in enumerate(ps))
        return ST(a0, f'<b class="hn">{i + 1}</b><div class="hb"><strong>{TX(s["head"])}</strong><div class="hparts">{row}</div>' + ST(a1, eq + tail, cls='hfin') + '</div>', cls='card hsc')
    cards = ''.join(_card(i, s) for i, s in enumerate(steps))
    S(sid, title, h, '<div class="row ggrid hs"><div class="col gside">' + cards + '</div><div class="card gch">' + svg + '</div></div>'
      + (ST(_clk + 1, TX(band), cls='band dg') if band else ''), kick=kick, cls='s5 game why7 hsl')
