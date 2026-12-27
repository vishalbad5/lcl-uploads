HL = set("glowing spiral filmed deep sea australia 45 metres long longer blue whale thin broomstick twist isn't one animal tiny part job eat swim sting siphonophore thousands clones joined".split())
REDW = {"isn't", "sting"}
SIPH = (255, 200, 150); BEAD = (255, 170, 110)

def spts(cx, cy, R, rot, tilt, turns=1.6, n=260, wob=0.0, t=0.0):
    th = np.linspace(0, turns * 2 * math.pi, n); r = R * (0.38 + 0.62 * th / th[-1])
    x = cx + r * np.cos(th + rot) + wob * np.sin(th * 3 + t); y = cy + r * np.sin(th + rot) * tilt + wob * np.cos(th * 2 + t * 1.3)
    return list(zip(x, y)), th

def siph(arr, cx, cy, R, t, rot=0.0, tilt=0.45, k=1.0, turns=1.6, tent=1.0):
    pts, th = spts(cx, cy, R, rot + 0.12 * t, tilt, turns, wob=R * .02, t=t)
    def ten(d, s):
        for i in range(0, len(pts), 3):
            x, y = pts[i]; L = 60 + 120 * (i % 7) / 7
            d.line([((x + 6 * math.sin(t * 1.5 + i + j / 4)) * s, (y + j * L / 8) * s) for j in range(9)], fill=(150, 120, 100), width=max(1, int(2 * s)))
    if tent: add(arr, ten, 3, .5 * k * tent)
    add(arr, lambda d, s: d.line([(x * s, y * s) for x, y in pts], fill=(255, 150, 70), width=max(1, int(26 * s))), 22, .9 * k)
    add(arr, lambda d, s: d.line([(x * s, y * s) for x, y in pts], fill=SIPH, width=max(1, int(7 * s))), 0, k)
    def beads(d, s):
        for i in range(0, len(pts), 4):
            x, y = pts[i]; r = 5 + 4 * ((i // 4) % 3)
            d.ellipse(((x - r) * s, (y - r) * s, (x + r) * s, (y + r) * s), fill=(255, 225, 190))
    add(arr, beads, 2, .8 * k)

def deep(arr, t, a=(2, 10, 20), b=(0, 1, 4)): arr[:] = grad(a, b, .8); snow(arr, t, .03, bright=.45)

def chain(arr, t, x0, y, n, s0, k=1.0, cols=None, dy=0.0):
    def f(d, s):
        for i in range(n):
            x = x0 + i * s0 * 1.6; yy = y + 30 * math.sin(i * .7 + t * 1.5) + dy * i
            c = cols[i % len(cols)] if cols else BEAD
            d.ellipse(((x - s0) * s, (yy - s0 * .8) * s, (x + s0) * s, (yy + s0 * .8) * s), fill=c)
            d.line([(x * s, (yy + s0 * .7) * s), ((x + 10 * math.sin(t + i)) * s, (yy + s0 * 2.6) * s)], fill=(200, 150, 110), width=max(1, int(4 * s)))
    add(arr, f, 14, .8 * k); add(arr, f, 0, .8 * k)

def whale(arr, x, y, L, k=1.0):
    pts = [(x + L * a, y + L * b) for a, b in [(0, 0), (.08, -.07), (.35, -.1), (.7, -.07), (.88, -.02), (.97, -.08), (1, -.02), (.97, .04), (.88, .02), (.6, .07), (.25, .08), (.05, .05)]]
    over(arr, lambda d: d.polygon(pts, fill=(60, 80, 100, int(230 * k))))

def s_hook(t, arr, img, t0, u=None):
    u = t if u is None else u
    deep(arr, u); siph(arr, 540, 960, 460 + 12 * u, u, tilt=.42 + .02 * u)
    return [lambda: big(img, t, -1, "FILMED", 250, 150, AMBER), lambda: big(img, t, -1, "GLOWING SPIRAL", 420, 200), lambda: REC(img, t)]

def s_len(t, arr, img, t0):
    c = [t0, wt(1, 5) - .06]; j, v = shots(t, c)
    if j == 0:
        p = ease(v / 1.2); deep(arr, t)
        pts = [(80 + 920 * i / 40, 980 + 40 * math.sin(i / 3 + t)) for i in range(41)]
        add(arr, lambda d, s: d.line([(x * s, y * s) for x, y in pts[:max(2, int(41 * p))]], fill=(255, 150, 70), width=max(1, int(22 * s))), 18, .9)
        add(arr, lambda d, s: d.line([(x * s, y * s) for x, y in pts[:max(2, int(41 * p))]], fill=SIPH, width=max(1, int(6 * s))), 0, 1)
        add(arr, lambda d, s: d.line([(80 * s, 1120 * s), ((80 + 920 * p) * s, 1120 * s)], fill=(240, 240, 230), width=max(1, int(4 * s))), 0, .9)
        return [lambda: big(img, t, wt(1, 2) - .1, "45 METRES", 330, 260, AMBER), lambda: tg(img, t, t0 + .2, "ESTIMATED LENGTH · RECREATION", 1660)]
    deep(arr, t); p = ease(v / .5)
    pts = [(60 + 960 * i / 40, 760 + 20 * math.sin(i / 3 + t)) for i in range(41)]
    add(arr, lambda d, s: d.line([(x * s, y * s) for x, y in pts], fill=(255, 150, 70), width=max(1, int(18 * s))), 14, .9)
    add(arr, lambda d, s: d.line([(x * s, y * s) for x, y in pts], fill=SIPH, width=max(1, int(5 * s))), 0, 1)
    whale(arr, 60 + 40 * (1 - p), 1080, 640, p)
    return [lambda: tg(img, t, c[1] + .1, "BLUE WHALE ~30 M", 1180, (200, 220, 240), 80, 38), lambda: tg(img, t, -1, "SIPHONOPHORE ~45 M", 680, AMBER, 80, 38),
            lambda: big(img, t, wt(1, 8) - .1, "BLUE WHALE", 1450, 200, CYAN)]

def s_thin(t, arr, img, t0):
    v = t - t0; deep(arr, t, (4, 14, 24)); z = 1 + .15 * v
    add(arr, lambda d, s: d.line([(-50 * s, (900 - 60 * z) * s), (1130 * s, (980 + 60 * z) * s)], fill=(255, 150, 70), width=max(1, int(40 * z * s))), 24, .8)
    add(arr, lambda d, s: d.line([(-50 * s, (900 - 60 * z) * s), (1130 * s, (980 + 60 * z) * s)], fill=SIPH, width=max(1, int(14 * z * s))), 0, 1)
    chain(arr, t, 120 - 60 * v, 900, 14, 26 * z, .7, dy=8.6)
    return [lambda: big(img, t, wt(2, 2) - .1, "THIN AS A", 330, 200), lambda: big(img, t, wt(2, 5) - .1, "BROOMSTICK", 520, 230, AMBER), lambda: REC(img, t)]

def s_twist(t, arr, img, t0):
    c = [t0, wt(3, 4) - .06]; j, v = shots(t, c)
    if j == 0:
        deep(arr, t); siph(arr, 540, 1000, 330 + 40 * v, t, 1.0, .5)
        return [lambda: big(img, t, wt(3, 3) - .1, "THE TWIST", 330, 240, AMBER), lambda: REC(img, t)]
    deep(arr, t, (1, 5, 10)); siph(arr, 380, 1150, 900, t, 2.0, .55, k=1.0, tent=.6)
    fl = max(0, 1 - v / .25); arr[:] = arr + fl * 120
    return [lambda: big(img, t, c[1], "NOT ONE", 300, 260, RED), lambda: big(img, t, wt(3, 7) - .1, "ANIMAL", 520, 260, RED), lambda: tg(img, t, c[1] + .2, "ONE ANIMAL OR MANY? COMMENT ONE WORD", 1560, WHITE, 540, 40, True)]

def s_parts(t, arr, img, t0):
    v = t - t0; deep(arr, t, (3, 12, 22)); cols = [(255, 200, 140), (140, 220, 255), (255, 120, 90)]
    chain(arr, t, 140 - 90 * v, 980, 10, 52, 1.0, cols)
    out = [lambda: big(img, t, wt(4, 3) - .1, "ONE JOB EACH", 300, 210), lambda: tg(img, t, t0 + .2, "ZOOIDS · RECREATION", 1660)]
    for k_, (w_, col) in enumerate([("EAT", cols[0]), ("SWIM", cols[1]), ("STING", RED)]):
        out.append((lambda w_, col, k_: lambda: big(img, t, wt(4, 6 + k_ + (1 if k_ == 2 else 0)) - .1, w_, 1300, 170, col, x=220 + 320 * k_, mx=300))(w_, col, k_))
    return out

def s_name(t, arr, img, t0):
    v = t - t0; deep(arr, t); siph(arr, 540, 900, 300 + 30 * v, t, 3.0, .7, turns=2.2)
    return [lambda: big(img, t, wt(5, 4) - .1, "SIPHONOPHORE", 330, 220, AMBER), lambda: tg(img, t, t0 + .2, "APOLEMIA · NINGALOO CANYONS, 2020 · RECREATION", 1660)]

def s_end(t, arr, img, t0):
    if t < TOTAL - LOOPCUT:
        v = t - t0; p = ease((t - wt(6, 5)) / 0.7); u = t - TOTAL
        deep(arr, t)
        if p <= 0:
            n = int(3 + 14 * ease(v / 1.2)); chain(arr, t, 540 - n * 30, 980, n, 30, 1.0)
        else:
            chain(arr, t, 540 - 17 * 30, 980, 17, 30, 1 - p)
            siph(arr, 540, 960, (460 + 12 * u) * p + 10, u, tilt=.42 + .02 * u, k=p)
        return [lambda: big(img, t, wt(6, 1) - .1, "THOUSANDS OF", 300, 180, t1=wt(6, 5) - .05), lambda: big(img, t, wt(6, 4) - .1, "CLONES", 480, 300, AMBER, t1=wt(6, 5) + .4), lambda: endtext(img, t)]
    o = s_hook(t, arr, img, 0, t - TOTAL); return o[:3] + [lambda: endtext(img, t)]

SC = build([s_hook, s_len, s_thin, s_twist, s_parts, s_name, s_end], None)
IMPACTS = [wt(1, 2), wt(1, 5), wt(2, 5), wt(3, 4), wt(4, 6), wt(4, 9), wt(5, 4), wt(6, 4)]
