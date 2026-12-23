# Lesson 9 drawings: the investor, the stock as a character, the house (floor and ceiling), comic panels, mini payoff charts, the shape equation.
# One colour per component in the whole lesson: stock blue, Put orange, Call purple, total navy.
CST, CPU, CCA, CTT = '#1f5fd6', '#e8960c', '#8e44ad', '#16213a'


def HG(c, t):
    """A figure of the story, in the colour of its component: s stock, p Put, c Call."""
    return f'<u class="hg {c}">{t}</u>'


def _face(mood, y=0, k=1.0, ink='#16213a'):
    e = f'<g transform="translate(0 {y}) scale({k})">'
    if mood == 'cool':
        e += f'<path d="M-15 -4h12q1 9-6 9t-6-9zM3 -4h12q1 9-6 9t-6-9z" fill="{ink}"/><path d="M-4 -3h8" stroke="{ink}" stroke-width="2.5"/><path d="M-6 11q6 6 13 0" fill="none" stroke="{ink}" stroke-width="2.6" stroke-linecap="round"/>'
    elif mood == 'scared':
        e += f'<circle cx="-7" cy="-2" r="6" fill="#fff" stroke="{ink}" stroke-width="1.8"/><circle cx="7" cy="-2" r="6" fill="#fff" stroke="{ink}" stroke-width="1.8"/><circle cx="-7" cy="-1" r="2.2" fill="{ink}"/><circle cx="7" cy="-1" r="2.2" fill="{ink}"/><ellipse cx="0" cy="12" rx="5" ry="6" fill="{ink}"/>'
    elif mood == 'dizzy':
        e += f'<path d="M-11 -6l8 8m0-8l-8 8M3 -6l8 8m0-8l-8 8" stroke="{ink}" stroke-width="2.6" stroke-linecap="round"/><path d="M-7 13q3.500 -5 7 0t7 0" fill="none" stroke="{ink}" stroke-width="2.4" stroke-linecap="round"/>'
    elif mood == 'sleep':
        e += f'<path d="M-12 -1q5 5 9 0M3 -1q5 5 9 0" fill="none" stroke="{ink}" stroke-width="2.4" stroke-linecap="round"/><path d="M-3 10h6" stroke="{ink}" stroke-width="2.4" stroke-linecap="round"/>'
    else:
        e += f'<circle cx="-7" cy="-2" r="3.2" fill="{ink}"/><circle cx="7" cy="-2" r="3.2" fill="{ink}"/><path d="M-8 7q8 9 16 0" fill="none" stroke="{ink}" stroke-width="2.8" stroke-linecap="round"/>'
    return e + '</g>'


def STK(x, y, s=1.0, mood='happy', up=True, rot=0, cls=''):
    """The stock: an arrow with a face. It points up when it rises, and down when it falls."""
    p = 'M0 -58L38 -16H22V34Q22 44 12 44H-12Q-22 44 -22 34V-16H-38Z' if up else 'M0 58L38 16H22V-34Q22 -44 12 -44H-12Q-22 -44 -22 -34V16H-38Z'
    legs = '<path d="M-10 44v14h-7M10 44v14h7" fill="none" stroke="#0f3a8f" stroke-width="4" stroke-linecap="round"/>' if up else '<path d="M-10 -44v-13M10 -44v-13" stroke="#0f3a8f" stroke-width="4" stroke-linecap="round"/>'
    arms = '<path d="M-22 14q-16 2-20 -12M22 14q16 2 20 -12" fill="none" stroke="#0f3a8f" stroke-width="4" stroke-linecap="round"/>' if mood != 'scared' else '<path d="M-22 6q-18 -8-16 -30M22 6q18 -8 16 -30" fill="none" stroke="#0f3a8f" stroke-width="4" stroke-linecap="round"/>'
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><g class="{cls}">{legs}{arms}<path d="{p}" fill="{CST}" stroke="#0f3a8f" stroke-width="3" stroke-linejoin="round"/>'
            f'<ellipse cx="0" cy="{8 if up else -8}" rx="19" ry="21" fill="#dbe8ff"/>{_face(mood, 6 if up else -10)}</g></g>')


def MAN(x, y, s=1.0, mood='happy', shirt='#0f9d90', hair='#5b3a1a', acc=''):
    """An investor: round head, a shirt in the colour of the strategy."""
    a = {'': '', 'helmet': '<path d="M-31 -8a31 31 0 0 1 62 0z" fill="#ffc233" stroke="#b37a00" stroke-width="2.5"/><path d="M-36 -8h72" stroke="#b37a00" stroke-width="5" stroke-linecap="round"/>',
         'cap': '<path d="M-29 -12a29 29 0 0 1 58 0z" fill="#ff6a4d"/><path d="M10 -13h34" stroke="#c4421f" stroke-width="6" stroke-linecap="round"/>'}[acc]
    h = '' if acc == 'helmet' else (f'<path d="M-29 -4q-4 -30 29 -31t29 31q-10 -16 -29 -16t-29 16z" fill="{hair}"/>' if acc == '' else '')
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-36 74q0 -44 36 -44t36 44z" fill="{shirt}"/><path d="M-9 31l9 12 9-12" fill="#fff"/>'
            f'<circle r="28" fill="#ffdcb8" stroke="#d9a877" stroke-width="2"/>{_face(mood, 3)}{h}{a}</g>')


def _panel(bg, inner, W=360, H=300):
    g = {'sky': ('#cfe8ff', '#f4faff'), 'night': ('#1b2d55', '#3d5fae'), 'pit': ('#ffe3d6', '#b45a3c'), 'sun': ('#ffe9b0', '#fff8e6')}[bg]
    return (f'<svg viewBox="0 0 {W} {H}" dir="ltr" class="cmx" role="img" aria-hidden="true"><defs><linearGradient id="g-{bg}" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{g[0]}"/><stop offset="1" stop-color="{g[1]}"/></linearGradient></defs>'
            f'<rect width="{W}" height="{H}" fill="url(#g-{bg})"/>{inner}</svg>')


_cl = lambda x, y, s=1: f'<g transform="translate({x} {y}) scale({s})" fill="#fff" opacity=".95"><ellipse rx="30" ry="15"/><ellipse cx="22" cy="5" rx="24" ry="12"/><ellipse cx="-22" cy="6" rx="22" ry="11"/></g>'
_tag = lambda x, y, t, col='#16213a', w=74: f'<g transform="translate({x} {y})"><rect x="{-w / 2}" y="-16" width="{w}" height="31" rx="9" fill="#fff" stroke="{col}" stroke-width="3"/><text y="6" text-anchor="middle" style="font:800 18px Roboto,sans-serif;fill:{col}">{t}</text></g>'


def SCENE(k):
    """The comic scenes. Every scene is drawn here, nothing is copied."""
    if k == 'fall':
        return _panel('pit', '<path d="M0 60h110v240H0z" fill="#8a5a2b"/><path d="M0 60h110v12H0z" fill="#5fae57"/>' + ''.join(f'<path d="M110 {y}h22" stroke="#5b3a1a" stroke-width="3"/><text x="140" y="{y + 6}" style="font:700 17px Roboto,sans-serif;fill:#5b2a16">{v}</text>' for y, v in ((110, 90), (170, 80), (230, 70)))
                      + '<path d="M215 20v56M245 8v60M275 20v56" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".8"/>' + STK(245, 160, 1.15, 'scared', False, -8, 'wob'))
    if k == 'tramp':
        return _panel('sky', _cl(70, 50) + _cl(290, 36, .8) + f'<path d="M80 232q100 30 200 0" fill="none" stroke="{CPU}" stroke-width="11" stroke-linecap="round"/><path d="M84 232v46M276 232v46M130 243v35M230 243v35" stroke="#7a4d00" stroke-width="6" stroke-linecap="round"/>'
                      '<path d="M120 200q10 -60 26 -84M240 200q-10 -60 -26 -84" fill="none" stroke="#7aa7e8" stroke-width="3.500" stroke-dasharray="6 7"/>' + STK(180, 150, 1.05, 'happy', True, 0, 'bnc') + _tag(180, 272, 'Put 95', '#a86400', 86))
    if k == 'fly':
        return _panel('sky', _cl(60, 210) + _cl(300, 90, .9) + _cl(80, 60, .7) + '<path d="M150 292q24 -30 30 -60" stroke="#7aa7e8" stroke-width="4" fill="none" stroke-dasharray="7 7"/>' + STK(180, 150, 1.25, 'cool', True, 8, 'flo')
                      + '<g transform="translate(272 190) rotate(10)"><path d="M-32 -38h64v70l-8 -6-8 6-8 -6-8 6-8 -6-8 6-8 -6-8 6z" fill="#fff" stroke="#8a93aa" stroke-width="2"/><path d="M-22 -24h44M-22 -13h30" stroke="#c8cfdd" stroke-width="4"/><text y="14" text-anchor="middle" style="font:800 20px Roboto,sans-serif;fill:#a86400">3</text></g>')
    if k == 'coins':
        return _panel('sun', '<circle cx="300" cy="54" r="30" fill="#ffc233"/>' + MAN(150, 150, 1.45, 'happy', CCA) + ''.join(f'<g transform="translate({250 + dx} {y})"><ellipse rx="26" ry="10" fill="#ffd45c" stroke="#b37a00" stroke-width="3"/></g>' for dx, y in ((0, 250), (3, 238), (-2, 226))) + _tag(252, 188, '+3', '#8e44ad', 62))
    if k == 'bump':
        return _panel('sky', f'<rect x="20" y="62" width="320" height="26" rx="6" fill="{CCA}"/><rect x="20" y="62" width="320" height="8" rx="4" fill="#b77fd1"/>' + _tag(82, 40, 'Call 110', '#8e44ad', 96) + STK(190, 158, 1.15, 'dizzy', True, 0, 'bmp')
                      + '<g fill="#ffc233" stroke="#b37a00" stroke-width="1.500"><path d="M254 112l5 11 12 1-9 8 3 12-11 -6-11 6 3 -12-9 -8 12 -1z"/><path d="M118 116l4 9 10 1-8 7 3 10-9 -5-9 5 3 -10-8 -7 10 -1z"/></g><path d="M170 286v-46M190 292v-56M210 286v-46" stroke="#7aa7e8" stroke-width="4" stroke-linecap="round"/>')
    if k == 'roof':
        return _panel('night', ''.join(f'<circle cx="{x}" cy="{y}" r="2.600" fill="#fff"/>' for x, y in ((40, 40), (90, 24), (150, 52), (230, 28), (300, 60), (330, 24))) + f'<rect x="20" y="206" width="320" height="26" rx="6" fill="{CCA}"/>' + MAN(140, 130, 1.0, 'cool', '#ff6a4d', '#16213a')
                      + '<g transform="translate(232 160)"><path d="M-14 -20h28l-10 22v18h8v5h-24v-5h8v-18z" fill="#bfe9ff" stroke="#fff" stroke-width="2"/><circle cx="12" cy="-24" r="6" fill="#ff6a4d"/></g>' + STK(180, 280, .8, 'dizzy', True) + _tag(290, 190, '110+', '#8e44ad', 70))
    if k == 'beach':
        return _panel('sun', '<circle cx="300" cy="60" r="34" fill="#ffc233"/><path d="M0 230q90 -26 180 0t180 0v70H0z" fill="#f0cf8a"/><path d="M0 214q60 -12 120 0t120 0 120 0v22H0z" fill="#7cc7ea"/>' + MAN(150, 150, 1.35, 'cool', '#ff6a4d') + _tag(262, 160, '+18', '#0f7a4a', 72))
    if k == 'storm':
        return _panel('night', '<g transform="translate(180 52)" fill="#8fa0c8"><ellipse rx="96" ry="30"/><ellipse cx="60" cy="10" rx="60" ry="24"/><ellipse cx="-62" cy="10" rx="58" ry="24"/></g><path d="M250 76l-26 50h22l-16 46 48 -62h-24l18 -34z" fill="#ffc233"/>' + MAN(140, 180, 1.3, 'scared', '#ff6a4d') + _tag(284, 226, '−32', '#c4301f', 76))
    if k == 'helmet':
        return _panel('night', '<g transform="translate(180 40)" fill="#8fa0c8"><ellipse rx="96" ry="26"/><ellipse cx="60" cy="8" rx="60" ry="20"/><ellipse cx="-62" cy="8" rx="58" ry="20"/></g><path d="M76 66l-18 38h16l-12 36 36 -48H80l14 -26z" fill="#ffc233"/>' + MAN(180, 170, 1.35, 'sleep', '#0f9d90', acc='helmet')
                      + f'<path d="M112 210q-52 -8 -66 26M248 210q52 -8 66 26" fill="none" stroke="#7fe3d6" stroke-width="9" stroke-linecap="round"/>' + _tag(300, 160, '−6', '#0b7a70', 66) + '<text x="236" y="112" style="font:800 24px Roboto,sans-serif;fill:#fff">Z</text><text x="256" y="92" style="font:800 18px Roboto,sans-serif;fill:#fff">z</text>')
    return ''


def COMIC(sid, title, h, panels, n0=1):
    """A comic strip of three panels, one click each. For the screen only."""
    if MODE == 'pdf': return
    S(sid, title, h, '<div class="cm9">' + ''.join(ST(i + n0, f'<b>{TX(a)}</b>{SCENE(k)}<p>{TX(b)}</p>', cls='cm9p') for i, (k, a, b) in enumerate(panels)) + '</div>', kick='רגע של צבע', cls='cms9')


def HOUSE(floor=True, roof=True, W=340, H=236, labs=('95', '110')):
    """A floor for the losses (the bought Put), a ceiling for the gains (the written Call), and the stock moving inside."""
    g = f'<rect width="{W}" height="{H}" rx="14" fill="#eaf4ff"/>' + _cl(56, 30, .7) + _cl(W - 50, 44, .6)
    fy, ry = H - 46, 74
    if not floor: g += f'<path d="M50 {fy + 4}h{W - 100}v{H - fy}H50z" fill="#f3b8a4"/><path d="M50 {fy + 4}l18 14 20 -10 22 16 24 -14 24 12 26 -14 22 14 24 -12 22 12 {W - 100 - 202} -18" fill="none" stroke="#c4421f" stroke-width="3"/>'
    g += f'<path d="M50 {ry}V{fy}M{W - 50} {ry}V{fy}" stroke="#8a93aa" stroke-width="7"/>'
    if roof: g += f'<path d="M26 {ry}L{W / 2} 16L{W - 26} {ry}z" fill="{CCA}"/><rect x="34" y="{ry - 5}" width="{W - 68}" height="11" rx="4" fill="#6c2f8a"/><text x="{W / 2}" y="{ry - 15}" text-anchor="middle" style="font:800 17px Roboto,sans-serif;fill:#fff">Call {labs[1]}</text>'
    if floor: g += f'<rect x="34" y="{fy - 4}" width="{W - 68}" height="26" rx="6" fill="{CPU}"/><text x="{W / 2}" y="{fy + 15}" text-anchor="middle" style="font:800 17px Roboto,sans-serif;fill:#fff">Put {labs[0]}</text>'
    top, bot = (ry + 12 if roof else 18), (fy - 10 if floor else H - 12)
    up = f'{W - 92},{top}' if not roof else f'{W - 112},{top} {W - 62},{top}'
    dn = f'104,{bot}' if not floor else f'62,{bot} 112,{bot}'
    mid = (ry + fy) / 2 + 4
    g += f'<polyline points="{dn} {W / 2 - 10},{mid:.0f} {up}" fill="none" stroke="{CST}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round" class="hs-l"/>'
    if not roof: g += f'<path d="M{W - 104} {top + 14}L{W - 90} {top - 6}L{W - 74} {top + 12}" fill="none" stroke="{CST}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
    if not floor: g += f'<path d="M90 {bot - 16}L103 {bot + 2}L120 {bot - 10}" fill="none" stroke="{CST}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<circle cx="{W / 2 - 10}" cy="{mid:.0f}" r="9" fill="#fff" stroke="{CST}" stroke-width="5"/>'
    return f'<svg viewBox="0 0 {W} {H}" dir="ltr" class="hs9" role="img" aria-hidden="true">{g}</svg>'


def STAIRS(W=340, H=236, n=6):
    cs = ['#2fae66', '#7bbf3f', '#f0b429', '#f08a24', '#ee5f34', '#c4301f']; w = (W - 40) / n
    g = f'<rect width="{W}" height="{H}" rx="14" fill="#eaf4ff"/>' + _cl(60, 44, .8)
    for i in range(n):
        h = 30 + i * 26; x = W - 20 - (i + 1) * w
        g += f'<rect x="{x:.1f}" y="{H - 18 - h}" width="{w - 4:.1f}" height="{h}" rx="5" fill="{cs[i]}"/><text x="{x + w / 2 - 2:.1f}" y="{H - 27}" text-anchor="middle" style="font:800 18px Roboto,sans-serif;fill:#fff">{i + 1}</text>'
    return f'<svg viewBox="0 0 {W} {H}" dir="ltr" class="hs9" role="img" aria-hidden="true">{g}{STK(W - 20 - w / 2 - 2, H - 88, .62, "happy")}</svg>'


def BUTTER(W=340, H=236):
    g = f'<rect width="{W}" height="{H}" rx="14" fill="#eaf4ff"/>' + _cl(60, 40, .7) + f'<line x1="24" x2="{W - 24}" y1="150" y2="150" stroke="#8a93aa" stroke-width="3"/>'
    g += f'<path d="M170 60q-60 -60 -104 -14q-22 40 40 62q-46 14 -30 44q34 22 94 -40zM170 60q60 -60 104 -14q22 40 -40 62q46 14 30 44q-34 22 -94 -40z" fill="#ffd9c9" stroke="#ff6a4d" stroke-width="3" opacity=".9"/>'
    g += f'<polyline points="34,186 100,186 170,52 240,186 306,186" fill="none" stroke="{CTT}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"/><circle cx="170" cy="52" r="9" fill="#fff" stroke="{CTT}" stroke-width="5"/>'
    return f'<svg viewBox="0 0 {W} {H}" dir="ltr" class="hs9" role="img" aria-hidden="true">{g}</svg>'


def SHEETI(W=340, H=236):
    g = f'<rect width="{W}" height="{H}" rx="14" fill="#eaf4ff"/><rect x="60" y="34" width="220" height="168" rx="9" fill="#fff" stroke="#217346" stroke-width="5"/><rect x="60" y="34" width="220" height="30" rx="7" fill="#217346"/>'
    g += '<path d="M60 98h220M60 132h220M60 166h220M130 64v138M204 64v138" stroke="#c6dfcf" stroke-width="3"/><rect x="207" y="101" width="70" height="28" fill="#fff4c2" stroke="#e8b400" stroke-width="3"/><path d="M222 114l9 9 18 -19" fill="none" stroke="#217346" stroke-width="5" stroke-linecap="round"/>'
    return f'<svg viewBox="0 0 {W} {H}" dir="ltr" class="hs9" role="img" aria-hidden="true">{g}</svg>'


def TITLE9():
    """The opening picture: the stock bouncing between a floor and a ceiling."""
    W, H = 520, 330
    g = f'<path d="M20 96L260 14L500 96z" fill="{CCA}" opacity=".95"/><rect x="34" y="90" width="452" height="14" rx="5" fill="#6c2f8a"/><text x="260" y="76" text-anchor="middle" style="font:800 26px Roboto,sans-serif;fill:#fff">Call</text>'
    g += f'<path d="M62 104v170M458 104v170" stroke="#5f77ad" stroke-width="9"/><rect x="34" y="272" width="452" height="36" rx="9" fill="{CPU}"/><text x="260" y="297" text-anchor="middle" style="font:800 24px Roboto,sans-serif;fill:#fff">Put</text>'
    g += '<polyline points="84,258 128,256 176,206 214,226 262,160 300,186 352,122 436,118" fill="none" stroke="#7fb0ff" stroke-width="7" stroke-linejoin="round" stroke-linecap="round" class="t9l"/>'
    return f'<svg viewBox="0 0 {W} {H}" dir="ltr" class="ttl9" role="img" aria-hidden="true">{g}{STK(300, 214, .78, "happy", True, 0, "bnc")}</svg>'


def MC9(fn, col, W=300, H=196, xr=(70, 130), yr=(-34, 34), ks=(), w=6, dots=(), fs=16):
    """A small payoff chart on the same scale in every picture, so that charts can be added by eye."""
    X = lambda s: 10 + (s - xr[0]) / (xr[1] - xr[0]) * (W - 20); Y = lambda v: 8 + (yr[1] - v) / (yr[1] - yr[0]) * (H - 34)
    g = f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="12" fill="#fff" stroke="#e2dccd" stroke-width="2"/><line x1="10" x2="{W - 10}" y1="{Y(0):.1f}" y2="{Y(0):.1f}" stroke="#8a93aa" stroke-width="2"/>'
    for k in (xr[0],) + ((100,) if not ks else ()) + (xr[1],) + tuple(ks):
        g += f'<line x1="{X(k):.1f}" x2="{X(k):.1f}" y1="{Y(0) - 4:.1f}" y2="{Y(0) + 4:.1f}" stroke="#8a93aa" stroke-width="2"/><text x="{min(max(X(k), 24), W - 24):.1f}" y="{H - 8}" text-anchor="middle" style="font:700 {fs}px Roboto,sans-serif;fill:{col if k in ks else "#55607a"}">{k}</text>'
    pts = [xr[0]] + sorted(set(ks)) + [xr[1]]
    if 100 not in pts: pts = sorted(pts + [100])
    g += f'<polyline points="{" ".join(f"{X(s):.1f},{Y(fn(s)):.1f}" for s in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" class="dr9" pathLength="100"/>'
    for s in dots: g += f'<circle cx="{X(s):.1f}" cy="{Y(fn(s)):.1f}" r="6" fill="#fff" stroke="{col}" stroke-width="4"/>'
    return f'<svg viewBox="0 0 {W} {H}" dir="ltr" class="mc9" role="img" aria-hidden="true">{g}</svg>'


_sg = lambda v: '0' if v == 0 else (f'+{v}' if v > 0 else f'−{-v}')


def EQ9(terms, n0, ends=(70, 130)):
    """The shape equation: chart + chart = chart. terms: (name, structure, fn, colour, strikes). Under each chart: its value at the two ends."""
    out = ''
    for i, (nm, sub, fn, col, ks) in enumerate(terms):
        last = i == len(terms) - 1
        sign = '' if i == 0 else f'<i class="eqs">{"=" if last else "+"}</i>'
        cells = ''.join(f'<span><em>ב-{e}</em><b dir="ltr">{_sg(fn(e))}</b></span>' for e in ends)
        out += ST(n0 + i, sign + f'<div class="eqc{" tot" if last else ""}" style="--cc:{col}"><strong>{TX(nm)}</strong><small>{TX(sub)}</small>{MC9(fn, col, ks=ks) if len(terms) < 4 else MC9(fn, col, H=300, ks=ks, w=8, fs=22)}<div class="eqv">{cells}</div></div>', cls='eqt')
    return f'<div class="eq9 k{len(terms)}">{out}</div>'
