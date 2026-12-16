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
