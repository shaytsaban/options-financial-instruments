# Chart and shape helpers shared by lessons 7 and 8 (spreads, strangle, stock strategies).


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


def HAND(sid, title, h, xr, yr, steps, kick, step=10, ytick=10, W=560, H=400, band=None):
    """A payoff chart drawn by hand, click by click, beside one card per click: what is drawn, what the table says, the formula, and why it is so.
    steps: dict(seg=[(x, y)], dots=[(x, y)], guide=[(x, y)], call=(x, y, text), head, tbl, eq, why)."""
    if MODE == 'pdf':
        S(sid, title, h, '<ul>' + ''.join(f'<li><b>{TX(s["head"])}:</b> {TX(s.get("tbl", ""))} {TX(s["why"])} <span dir="ltr">{s.get("eq", "")}</span></li>' for s in steps) + '</ul>')
        return
    x0, x1 = xr; lo, hi = yr; ml, mr, mt, mb = 40, 14, 14, 26
    X = lambda v: ml + (v - x0) / (x1 - x0) * (W - ml - mr); Y = lambda v: mt + (hi - v) / (hi - lo) * (H - mt - mb)
    g = []
    for v in range(lo, hi + 1, ytick):
        g.append(f'<line x1="{ml}" x2="{W - mr}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" class="{"z0" if v == 0 else "zg"}"/><text x="{ml - 6}" y="{Y(v) + 5:.1f}" text-anchor="end" class="zk">{str(v).replace("-", "−")}</text>')
    for v in range(x0, x1 + 1, step): g.append(f'<text x="{X(v):.1f}" y="{H - 7}" text-anchor="middle" class="zk">{v}</text>')
    for i, s in enumerate(steps):
        n = (i + 1) * 10; o = []
        for x, y in s.get('guide', []):
            o.append(f'<line x1="{X(x):.1f}" x2="{X(x):.1f}" y1="{Y(0):.1f}" y2="{Y(-0.001 if y == 0 else y):.1f}" stroke="#e63946" stroke-width="2" stroke-dasharray="5 5"/>')
        seg = s.get('seg')
        if seg: o.append('<polyline fill="none" stroke="#e63946" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" points="' + ' '.join(f'{X(a):.1f},{Y(b):.1f}' for a, b in seg) + '"/>')
        for x, y in s.get('dots', []): o.append(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="8" fill="#fff" stroke="#e63946" stroke-width="4"/>')
        if s.get('call'):
            cx, cy, t = s['call']; tw = len(t) * 8.4 + 18
            o.append(f'<rect x="{X(cx) - tw / 2:.1f}" y="{Y(cy) - 14:.1f}" width="{tw:.1f}" height="28" rx="8" fill="#fff7d6" stroke="#e0a100" stroke-width="2"/><text x="{X(cx):.1f}" y="{Y(cy) + 6:.1f}" text-anchor="middle" style="font:700 16px Roboto,sans-serif;fill:#16213a">{t}</text>')
        g.append(f'<g class="st" data-n="{n}">' + ''.join(o) + '</g>')
    svg = f'<svg viewBox="0 0 {W} {H}" dir="ltr" class="zsvg" style="width:100%;height:auto">' + ''.join(g) + '</svg>'
    cards = ''.join(ST(i + 1, f'<b class="hn">{i + 1}</b><div class="hb"><strong>{TX(s["head"])}</strong>' + (f' <span class="heq">{TX("$" + s["eq"] + "$")}</span>' if s.get('eq') else '')
                    + (f'<em>{TX(s["tbl"])}</em>' if s.get('tbl') else '') + f'<p>{TX(s["why"])}</p></div>', cls='card hsc') for i, s in enumerate(steps))
    S(sid, title, h, '<div class="row ggrid hs"><div class="col gside">' + cards + '</div><div class="card gch">' + svg + '</div></div>'
      + (ST(len(steps) + 1, TX(band), cls='band dg') if band else ''), kick=kick, cls='s5 game why7 hsl')
