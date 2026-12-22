HL = set("another star solar system 2017 telescope hawaii leaving 'oumuamua messenger afar flickered 10x 10 longer wide stranger sped up tail gas shape picture guess ice craft comment word scientists faint harvard alien light sail real strange follow neptune second look".split())
REDW = {"stranger", "guess", "alien"}
# ---------- 'Oumuamua rock: sphere-traced lumpy ellipsoid ----------
_r = np.random.default_rng(11)
_F = _r.normal(size=(14, 3)) * np.array([2.2, 9, 9]); _F[6:] *= 3.2; _PH = _r.random(14) * 6.3; _AM = np.r_[np.full(6, .022), np.full(8, .006)]
def _sdf(p, ax, lump):
    q = p / ax; k0 = np.sqrt((q * q).sum(1)); k1 = np.sqrt(((p / ax ** 2) ** 2).sum(1)); d = k0 * (k0 - 1) / np.maximum(k1, 1e-6)
    if lump: d = d + lump * (np.sin(p @ _F.T + _PH) * _AM).sum(1) / .022 * .022
    return d
def rot(a, b, c):
    ca, sa, cb, sb, cc, sc = math.cos(a), math.sin(a), math.cos(b), math.sin(b), math.cos(c), math.sin(c)
    Rz = np.array([[ca, -sa, 0], [sa, ca, 0], [0, 0, 1]]); Ry = np.array([[cb, 0, sb], [0, 1, 0], [-sb, 0, cb]]); Rx = np.array([[1, 0, 0], [0, cc, -sc], [0, sc, cc]])
    return Rz @ Ry @ Rx
def tumble(t, k=1.0, o=0.0): return rot(.35 + .55 * k * t + o, .5 + .18 * k * t, 1.3 * k * t + o)
ROCK = (150, 92, 66); ICE = (150, 175, 200); SAIL = (205, 210, 220)
def rock(arr, R, cx, cy, scale, light=(-.55, -.45, -.7), gain=1.25, col=ROCK, ax=(1, .15, .12), lump=1.0, spec=.15, amb=.05, ss=2):
    ax = np.array(ax, np.float32); h = 1.15 * scale * ax.max()
    x0, x1, y0, y1 = int(max(0, cx - h)), int(min(W, cx + h)), int(max(0, cy - h)), int(min(H, cy + h))
    if x1 - x0 < 4 or y1 - y0 < 4: return
    gy, gx = np.mgrid[y0:y1:ss, x0:x1:ss].astype(np.float32); sh = gx.shape
    X = ((gx.ravel() + ss / 2 - cx) / scale); Y = ((gy.ravel() + ss / 2 - cy) / scale)
    Rt = np.array(R, np.float32).T
    O = np.stack([X, Y, np.full_like(X, -2.0)], 1) @ Rt.T; D = np.array([0, 0, 1], np.float32) @ Rt.T
    tt = np.zeros(len(X), np.float32); act = np.arange(len(X)); hit = np.zeros(len(X), bool)
    for _ in range(64):
        if len(act) == 0: break
        p = O[act] + tt[act, None] * D; d = _sdf(p, ax, lump) * .75
        tt[act] += d; done = d < 4e-4; hit[act[done]] = True; act = act[(~done) & (tt[act] < 4.0)]
    idx = np.where(hit)[0]; img = np.zeros((len(X), 3), np.float32); al = hit.astype(np.float32)
    if len(idx):
        p = O[idx] + tt[idx, None] * D; e = 2e-3; n = np.zeros_like(p)
        for j in range(3):
            dv = np.zeros(3, np.float32); dv[j] = e; n[:, j] = _sdf(p + dv, ax, lump) - _sdf(p - dv, ax, lump)
        n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-9; nw = n @ Rt  # back to camera space
        l = np.array(light, np.float32); l /= np.linalg.norm(l); dif = np.clip(nw @ l, 0, 1) ** .9
        hv = l + np.array([0, 0, -1], np.float32); hv /= np.linalg.norm(hv); sp = np.clip(nw @ hv, 0, 1) ** 24 * spec
        mot = (.86 + .14 * np.sin(p @ np.array([9, 23, 5], np.float32) + 1.3 * np.sin(p @ np.array([-4, 17, 31], np.float32)))) if lump else (.96 + .04 * np.sin(p[:, 0] * 40))
        img[idx] = np.array(col, np.float32) * mot[:, None] * (dif * gain + amb)[:, None] + 255 * sp[:, None]
    img = cv2.resize(img.reshape(sh + (3,)), (x1 - x0, y1 - y0)); a = cv2.resize(cv2.GaussianBlur(al.reshape(sh), (3, 3), .6), (x1 - x0, y1 - y0))[..., None]
    arr[y0:y1, x0:x1] = arr[y0:y1, x0:x1] * (1 - a) + img * a
_S = np.random.default_rng(3); STARS = [(_S.random(), _S.random(), _S.random() ** 3) for _ in range(480)]
def stars(arr, t=0, dx=0, dy=0, k=1.0, trail=0):
    for x, y, m in STARS:
        X, Y = int(((x * 1.3 - .15) * W + dx * (.4 + m)) % W), int(((y) * H + dy * (.4 + m)) % H); s = 3 if m > .5 else 2; v = (50 + 200 * m) * k
        if trail: arr[Y:Y + s, X:min(W, X + int(trail * (.5 + m)))] = v * .8
        elif Y < H - 3 and X < W - 3: arr[Y:Y + s, X:X + s] = v
def sun(arr, x, y, r=60, k=1.0):
    add(arr, lambda d, s: d.ellipse(((x - r * 2.6) * s, (y - r * 2.6) * s, (x + r * 2.6) * s, (y + r * 2.6) * s), fill=(255, 150, 50)), 60, .7 * k)
    add(arr, lambda d, s: d.ellipse(((x - r) * s, (y - r) * s, (x + r) * s, (y + r) * s), fill=(255, 230, 170)), 14, 1.0 * k)
def space(arr, t, dx=0, dy=0): arr[:] = grad((6, 7, 14), (2, 2, 5)); stars(arr, t, dx, dy)
def orbits(arr, cx, cy, rs, tilt=.42, col=(90, 110, 140), w=3, labels=()):
    def f(d, s):
        for r in rs: d.ellipse(((cx - r) * s, (cy - r * tilt) * s, (cx + r) * s, (cy + r * tilt) * s), outline=col, width=max(1, int(w * s)))
    add(arr, f)
def path_pts(cx, cy, sc, tilt=.42, n=80, u0=-2.2, u1=2.2):
    out = []
    for u in np.linspace(u0, u1, n):
        x, y = -(math.cosh(u) - 1.4) * .55, math.sinh(u) * .6  # hyperbola, Sun at origin
        a = .7; X, Y = x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a); out.append((cx + X * sc, cy + Y * sc * tilt * 1.6))
    return out
def dotline(arr, pts, p, col=ORG):
    k = max(2, int(len(pts) * p)); q = pts[:k]
    add(arr, lambda d, s: d.line([(x * s, y * s) for x, y in q], fill=col, width=max(1, int(18 * s))), 16, .8); add(arr, lambda d, s: d.line(q, fill=(255, 220, 170), width=6))
    x, y = q[-1]; add(arr, lambda d, s: d.ellipse(((x - 16) * s, (y - 16) * s, (x + 16) * s, (y + 16) * s), fill=(255, 200, 120)), 12, 1.2)
def tail_glow(arr, x, y, ang, L, k=1.0, col=(150, 200, 255)):
    ex, ey = x + L * math.cos(ang), y + L * math.sin(ang); px, py = -math.sin(ang), math.cos(ang)
    add(arr, lambda d, s: d.polygon([(x * s, y * s), ((ex + px * L * .18) * s, (ey + py * L * .18) * s), ((ex - px * L * .18) * s, (ey - py * L * .18) * s)], fill=col), 30, .9 * k)
    add(arr, lambda d, s: d.ellipse(((x - 70) * s, (y - 70) * s, (x + 70) * s, (y + 70) * s), fill=col), 30, .8 * k)
def jets(arr, x, y, t, k=.5):
    for i, a in enumerate((-2.4, -1.9, -2.9)):
        L = 260 + 40 * math.sin(t * 6 + i); add(arr, lambda d, s, a=a, L=L: d.line([(x * s, y * s), ((x + L * math.cos(a)) * s, (y + L * math.sin(a)) * s)], fill=(170, 210, 255), width=max(1, int(40 * s))), 26, k)

# ---------- scenes ----------
def s_hook(t, arr, img, t0, u=None):
    u = t if u is None else u; c1 = wt(0, 4) - .06
    if u < c1:
        space(arr, u, -20 * u); sun(arr, -40, 300, 50, .6); rock(arr, tumble(u, .8), 540, 1000, 470 - 15 * u, light=(-.8, -.35, -.5), gain=1.45)
        return [lambda: big(img, t, -1, "FROM", 250, 150), lambda: big(img, t, -1, "ANOTHER STAR", 420, 230, AMBER), lambda: REC(img, t)]
    v = u - c1; space(arr, u, 30 * v); cx, cy = 540, 1000; orbits(arr, cx, cy, [70, 110, 150, 230, 400], .42); sun(arr, cx, cy, 26)
    dotline(arr, path_pts(cx, cy, 420), .25 + .5 * ease(v / 2.2))
    return [lambda: big(img, t, c1, "OUR SOLAR SYSTEM", 330, 190), lambda: tg(img, t, c1 + .2, "PATH ROUGHLY TO SCALE · RECREATION")]

def s_2017(t, arr, img, t0):
    c = [t0, wt(1, 5) - .06, wt(1, 7) - .06]; j, v = shots(t, c)
    if j == 0:
        arr[:] = grad((8, 12, 30), (30, 22, 30)); stars(arr, t, 40 * v, 0, .9)
        def f(d):
            d.polygon([(0, 1720), (300, 1560), (560, 1520), (800, 1570), (1080, 1680), (1080, 1920), (0, 1920)], fill=(10, 9, 12, 255))
            d.rectangle((430, 1410, 650, 1530), fill=(200, 200, 205, 255)); d.pieslice((430, 1300, 650, 1520), 180, 360, fill=(222, 222, 228, 255)); d.rectangle((525, 1300, 555, 1410), fill=(30, 30, 40, 255))
        over(arr, f); add(arr, lambda d, s: d.line([(540 * s, 1310 * s), ((540 + 700 * v) * s, (380 - 60 * v) * s)], fill=(120, 160, 255), width=max(1, int(10 * s))), 20, .5)
        return [lambda: big(img, t, t0 + .02, "2017", 330, 360, AMBER), lambda: tg(img, t, t0 + .3, "HAWAII · PAN-STARRS TELESCOPE · RECREATION", 1660)]
    if j == 1:
        arr[:] = 4; stars(arr, t, 0, 0, .8, trail=60 + 20 * v); x, y = 560, 960; add(arr, lambda d, s: d.ellipse(((x - 7) * s, (y - 7) * s, (x + 7) * s, (y + 7) * s), fill=(255, 255, 240)), 6, 1.4)
        r = 130 - 40 * ease(v / .4); add(arr, lambda d, s: d.ellipse(((x - r) * s, (y - r) * s, (x + r) * s, (y + r) * s), outline=(255, 170, 60), width=max(1, int(7 * s))))
        return [lambda: big(img, t, c[1], "CAUGHT", 330, 300), lambda: tg(img, t, c[1] + .1, "IT WAS ONLY EVER A DOT · RECREATION", 1660)]
    space(arr, t, -40 * v); cx, cy = 400, 1150; orbits(arr, cx, cy, [70, 110, 150, 230], .42); sun(arr, cx, cy, 26); dotline(arr, path_pts(cx, cy, 420), .55 + .35 * ease(v / 1.2))
    return [lambda: big(img, t, c[2], "ALREADY LEAVING", 330, 200, AMBER), lambda: REC(img, t)]

def s_name(t, arr, img, t0):
    c = [t0, wt(2, 4) - .06]; j, v = shots(t, c)
    if j == 0:
        space(arr, t, 15 * v); sun(arr, 1150, 250, 60, .5); rock(arr, tumble(t, .6, 1.0), 540, 1050, 380 + 20 * v, light=(.7, -.4, -.5), gain=1.4)
        return [lambda: big(img, t, wt(2, 3) - .25, "'OUMUAMUA", 330, 220, AMBER), lambda: REC(img, t)]
    space(arr, t, -25 * v); rock(arr, tumble(t, .6, 2.3), 540 + 40 * v, 1050, 300 - 20 * v, light=(-.3, -.6, -.6), gain=1.4)
    return [lambda: big(img, t, -1, "'OUMUAMUA", 260, 170, AMBER), lambda: big(img, t, c[1], "MESSENGER FROM AFAR", 430, 150), lambda: tg(img, t, c[1] + .2, "HAWAIIAN NAME · VISUAL RECREATION", 1660)]

def s_flick(t, arr, img, t0):
    c = [t0, wt(3, 5) - .08]; j, v = shots(t, c)
    if j == 0:
        space(arr, t); a = 3.2 * v; R = rot(a, .2, 1.4); rock(arr, R, 540, 820, 330, light=(-.9, 0, -.4), gain=1.5)
        br = .18 + .82 * abs(math.cos(a)) ** 3
        def g(d, s):
            d.rectangle((90 * s, 1240 * s, 990 * s, 1560 * s), outline=(80, 90, 110), width=max(1, int(3 * s)))
            pts = [(100 + 880 * x, 1540 - 280 * (.1 + .9 * abs(math.cos(3.2 * x * 2.2)) ** 3)) for x in np.linspace(0, min(1, v / 2.2), 90)]
            if len(pts) > 1: d.line([(x * s, y * s) for x, y in pts], fill=(255, 190, 90), width=max(1, int(7 * s)))
        add(arr, g); arr[:1200] *= .55 + .45 * br
        return [lambda: big(img, t, wt(3, 2) - .1, "FLICKERING", 300, 200), lambda: big(img, t, wt(3, 3) - .1, "10x", 1120, 170, AMBER), lambda: tg(img, t, t0 + .2, "BRIGHTNESS · EVERY 7.3 HOURS", 1580, (230, 200, 160), 100, 32)]
    space(arr, t, 0, 20 * v); rock(arr, rot(0, 0, 1.5 + .2 * v), 540, 980, 430, light=(-.4, -.7, -.5), gain=1.4)
    def m(d, s):
        y = 1080; L = 430 * ease(v / .5); d.line([((540 - L) * s, y * s), ((540 + L) * s, y * s)], fill=(255, 200, 120), width=max(1, int(8 * s)))
        for x in (540 - L, 540 + L): d.line([(x * s, (y - 30) * s), (x * s, (y + 30) * s)], fill=(255, 200, 120), width=max(1, int(8 * s)))
        d.line([(1000 * s, 925 * s), (1000 * s, 1035 * s)], fill=(120, 200, 255), width=max(1, int(8 * s)))
    add(arr, m)
    return [lambda: big(img, t, c[1], "10x LONGER", 300, 250, AMBER), lambda: big(img, t, wt(3, 13) - .1, "THAN WIDE", 470, 150), lambda: tg(img, t, c[1] + .2, "MAYBE · SHAPE ESTIMATED FROM LIGHT · RECREATION", 1660)]

def s_twist(t, arr, img, t0):
    c = [t0, wt(4, 4) - .08, wt(4, 11) - .08]; j, v = shots(t, c)
    if j == 0:
        space(arr, t, 60 * v); rock(arr, tumble(t, 1.2, .5), 540, 1000, 520 + 60 * v, light=(-.6, -.2, -.7), gain=1.4); arr *= np.array([1.3, .55, .45], np.float32)
        return [lambda: big(img, t, wt(4, 2) - .1, "STRANGER", 330, 300, RED)]
    if j == 1:
        sp = 1 + 2.5 * ease((t - wt(4, 9) + .3) / .8); space(arr, t, -120 * v * sp); sun(arr, 90, 1700, 110)
        x, y = 470 + 120 * v * sp, 1120 - 160 * v * sp; rock(arr, tumble(t, .8), x, y, 210, light=(-.5, .6, -.5), gain=1.5)
        if t > wt(4, 9) - .2:
            for k_ in range(3): add(arr, lambda d, s, k_=k_: d.line([((x + 90 + 60 * k_) * s, (y - 120 - 80 * k_) * s), ((x + 170 + 60 * k_) * s, (y - 230 - 80 * k_) * s)], fill=(255, 200, 120), width=max(1, int(12 * s))), 10, 1.0)
        return [lambda: big(img, t, c[1], "LEAVING THE SUN", 300, 180), lambda: big(img, t, wt(4, 9) - .1, "IT SPED UP", 470, 240, AMBER), lambda: REC(img, t)]
    space(arr, t, 20 * v); tail_glow(arr, 300, 640, -2.6, 700, .9); rock(arr, tumble(t, .7), 300, 640, 120, col=ICE, gain=1.6, ax=(.6, .45, .4))
    rock(arr, tumble(t, .7, 1), 640, 1330, 260, gain=1.5)
    return [lambda: tg(img, t, -1, "A COMET", 420, (170, 210, 255), 640, 42), lambda: tg(img, t, -1, "'OUMUAMUA", 1500, (255, 190, 110), 470, 42),
            lambda: big(img, t, c[2], "NO TAIL", 250, 260, AMBER), lambda: big(img, t, wt(4, 13) - .1, "NO GAS SEEN", 960, 150, WHITE, x=760, mx=560), lambda: REC(img, t)]

def s_shape(t, arr, img, t0):
    c = [t0, wt(5, 7) - .08]; j, v = shots(t, c)
    if j == 0:
        space(arr, t); a = np.zeros_like(arr); rock(a, tumble(t, .5, 2), 540, 1000, 420, gain=1.4); g = ease((v - .4) / 1.0); b = int(1 + 60 * g)
        a = cv2.resize(cv2.resize(a, (W // b, H // b), interpolation=cv2.INTER_AREA), (W, H), interpolation=cv2.INTER_NEAREST) if b > 1 else a
        arr[:] = np.maximum(arr, a * (1 - .3 * g)); x, y = 540, 1000
        if g > .6: add(arr, lambda d, s: d.ellipse(((x - 8) * s, (y - 8) * s, (x + 8) * s, (y + 8) * s), fill=(255, 245, 230)), 6, 1.2)
        return [lambda: big(img, t, t0 + .1, "NO ONE SAW", 300, 230), lambda: big(img, t, wt(5, 5) - .1, "ITS SHAPE", 470, 230, AMBER)]
    space(arr, t); shapes = [((1, .13, .11), 260, 700, "CIGAR?"), ((.6, .6, .1), 820, 700, "PANCAKE?"), ((.6, .4, .3), 540, 1350, "SHARD?")]
    for i, (ax_, x, y, lab) in enumerate(shapes):
        if v > .25 * i: rock(arr, tumble(t, .7, i), x, y, 210 if i else 220, ax=ax_, gain=1.45, col=(ROCK, (140, 110, 90), (160, 100, 80))[i])
    return [lambda: big(img, t, wt(5, 11) - .1, "ALL GUESSES", 300, 250, RED)] + [(lambda x=x, y=y, lab=lab, i=i: tg(img, t, c[1] + .25 * i, lab, y + 250, (230, 200, 160), x, 40, True)) for i, (_, x, y, lab) in enumerate(shapes)] + [lambda: tg(img, t, c[1] + .1, "EVEN THIS ONE · ARTIST'S RECREATION", 1700)]

def s_q(t, arr, img, t0):
    v = t - t0; c1 = wt(6, 4) - .08; a = np.zeros_like(arr); space(a, t); b = a.copy()
    rock(a, tumble(t, .6), 300, 1000, 300, col=ICE, gain=1.5); jets(a, 300, 1000, t, .35)
    rock(b, rot(.4 + .2 * v, .9, .3 + .3 * v), 790, 1000, 330, ax=(.7, .7, .012), lump=0, col=SAIL, gain=1.4, spec=.6)
    sp = 540 + 10 * math.sin(v * 3); arr[:] = np.where((xx < sp)[..., None], a, b); add(arr, lambda d, s: d.line([(sp * s, 0), (sp * s, H * s)], fill=(255, 255, 255), width=max(1, int(8 * s))), 18)
    return [lambda: big(img, t, t0 + .05, "ICE", 560, 200, BLU, x=270, mx=480), lambda: big(img, t, wt(6, 3) - .1, "CRAFT", 560, 200, RED, x=810, mx=480), lambda: big(img, t, c1, "COMMENT ONE WORD", 280, 150), lambda: REC(img, t)]

def s_expl(t, arr, img, t0):
    c = [t0, wt(7, 4) - .08, wt(7, 10) - .08]; j, v = shots(t, c)
    if j < 2:
        space(arr, t, -20 * v); sun(arr, 1100, 1800, 90, .7); rock(arr, tumble(t, .6, 3), 540, 1000, 380, col=(160, 120, 100), gain=1.45)
        if j == 1: jets(arr, 540, 1000, t, .25 + .2 * ease(v / .6))
        return [lambda: big(img, t, t0 + .05, "MOST SCIENTISTS", 300, 180), lambda: big(img, t, wt(7, 3) - .1, "ICE", 470, 240, BLU)] if j == 0 else \
               [lambda: big(img, t, c[1], "LEAKING GAS", 300, 220), lambda: tg(img, t, c[1] + .15, "TOO FAINT TO SEE · LEADING IDEA", 1660), lambda: REC(img, t)]
    space(arr, t, 30 * v); sun(arr, -60, 1750, 120); rock(arr, rot(.5 + .15 * v, 1.0, .35), 560, 1000, 420, ax=(.7, .7, .012), lump=0, col=SAIL, gain=1.5, spec=.7, light=(.5, -.6, -.6))
    return [lambda: big(img, t, c[2], "ALIEN", 290, 260, RED), lambda: big(img, t, wt(7, 16) - .1, "LIGHT SAIL?", 470, 220, AMBER), lambda: tg(img, t, c[2] + .2, "ONE HARVARD ASTRONOMER'S IDEA · RECREATION", 1660)]

def s_follow(t, arr, img, t0):
    c = [t0, wt(8, 6) - .08, wt(8, 11) - .08]; j, v = shots(t, c)
    if j == 0: space(arr, t, 40 * v); rock(arr, tumble(t, .9, 4), 540, 1000, 330 - 60 * v, gain=1.4); return [lambda: big(img, t, t0 + .1, "ONE REAL FIND", 330, 200)]
    if j == 1: space(arr, t, -40 * v); rock(arr, tumble(t, .9, 5), 600, 1050, 250 - 50 * v, gain=1.4, light=(.6, -.5, -.6)); return [lambda: big(img, t, c[1], "EVERY DAY", 330, 270, AMBER)]
    space(arr, t, 10 * v); rock(arr, tumble(t, .9, 6), 540, 1000, 200 - 40 * v, gain=1.4); return [lambda: big(img, t, c[2], "FOLLOW", 330, 330, AMBER), lambda: REC(img, t)]

def s_loop(t, arr, img, t0):
    if t < TOTAL - LOOPCUT:
        v = t - t0; space(arr, t); cx, cy = 300, 1300; sc = 1 - .4 * ease(v / 2.5)
        orbits(arr, cx, cy, [20 * sc, 35 * sc, 50 * sc, 90 * sc, 260 * sc, 420 * sc, 560 * sc, 700 * sc], .42); sun(arr, cx, cy, 12)
        x, y = cx + 760 * sc + 120 * v, cy - 420 * sc - 90 * v; add(arr, lambda d, s: d.ellipse(((x - 12) * s, (y - 12) * s, (x + 12) * s, (y + 12) * s), fill=(255, 200, 120)), 10, 1.3)
        return [lambda: big(img, t, t0 + .1, "PAST NEPTUNE", 330, 230, AMBER), lambda: tg(img, t, -1, "NEPTUNE'S ORBIT", int(cy + 700 * sc * .42 + 20), (140, 160, 190), cx + 200, 32), lambda: big(img, t, wt(9, 6) - .1, "NEVER AGAIN", 520, 170), lambda: endtext(img, t)]
    o = s_hook(t, arr, img, 0, t - TOTAL); return o[:3] + [lambda: endtext(img, t)]

SC = build([s_hook, s_2017, s_name, s_flick, s_twist, s_shape, s_q, s_expl, s_follow, s_loop], None)
IMPACTS = [wt(1, 0), wt(2, 3), wt(4, 2), wt(4, 10), wt(5, 11), wt(6, 0), wt(7, 15)]
