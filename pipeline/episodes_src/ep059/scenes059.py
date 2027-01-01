HL = set("red snowman floating 6.5 billion km sun eight nasa spacecraft new horizons distant flyby history first photos two balls ice stuck looked back round flat pancake walnut comment follow halves join drifted bicycle billions holding".split())
REDW = {"flat", "stuck"}

# ---------- Arrokoth: sphere-traced two-lobe body (ep050 rock() adapted) ----------
_r = np.random.default_rng(59)
_F = _r.normal(size=(14, 3)) * np.array([5, 5, 5]); _F[6:] *= 2.8; _PH = _r.random(14) * 6.3; _AM = np.r_[np.full(6, .006), np.full(8, .0022)]
LOBES = {"big": (np.array([-.37, 0, 0], np.float32), np.array([.63, .57, .2], np.float32)),
         "small": (np.array([.62, 0, 0], np.float32), np.array([.40, .40, .29], np.float32))}
MODE = ["both"]; OFF = {"big": np.zeros(3, np.float32), "small": np.zeros(3, np.float32)}
def _ell(p, c, ax):
    q = (p - c) / ax; k0 = np.sqrt((q * q).sum(1)); k1 = np.sqrt((((p - c) / ax ** 2) ** 2).sum(1)); return k0 * (k0 - 1) / np.maximum(k1, 1e-6)
def _sdf(p, ax=None, lump=1.0):
    ds = [_ell(p, LOBES[n][0] + OFF[n], LOBES[n][1]) for n in ("big", "small") if MODE[0] in ("both", n)]
    if len(ds) == 2:
        a, b = ds; k = .07; h = np.clip(.5 + .5 * (b - a) / k, 0, 1); d = b * (1 - h) + a * h - k * h * (1 - h)
    else: d = ds[0]
    if lump: d = d + lump * (np.sin(p @ _F.T + _PH) * _AM).sum(1)
    return d
def rot(a, b, c):
    ca, sa, cb, sb, cc, sc = math.cos(a), math.sin(a), math.cos(b), math.sin(b), math.cos(c), math.sin(c)
    Rz = np.array([[ca, -sa, 0], [sa, ca, 0], [0, 0, 1]]); Ry = np.array([[cb, 0, sb], [0, 1, 0], [-sb, 0, cb]]); Rx = np.array([[1, 0, 0], [0, cc, -sc], [0, sc, cc]])
    return Rz @ Ry @ Rx
def face(t, k=.12, o=0.0): return rot(-.5 + o + k * t, .15 * math.sin(.4 * t), .12)          # snowman view
def edge(t, k=.12, o=0.0): return rot(.05 * math.sin(.5 * t) + o * 0, .35 * math.sin(k * t + o), 1.3)                             # flat edge-on view
ROCK = (178, 78, 52)
def rock(arr, R, cx, cy, scale, light=(-.55, -.45, -.7), gain=1.3, col=ROCK, lump=1.0, spec=.08, amb=.045, ss=2, mode="both", ext=1.0):
    MODE[0] = mode; h = 1.25 * scale * ext
    x0, x1, y0, y1 = int(max(0, cx - h)), int(min(W, cx + h)), int(max(0, cy - h)), int(min(H, cy + h))
    if x1 - x0 < 4 or y1 - y0 < 4: return
    gy, gx = np.mgrid[y0:y1:ss, x0:x1:ss].astype(np.float32); sh = gx.shape
    X = ((gx.ravel() + ss / 2 - cx) / scale); Y = ((gy.ravel() + ss / 2 - cy) / scale)
    Rt = np.array(R, np.float32).T
    O = np.stack([X, Y, np.full_like(X, -2.0)], 1) @ Rt.T; D = np.array([0, 0, 1], np.float32) @ Rt.T
    tt = np.zeros(len(X), np.float32); act = np.arange(len(X)); hit = np.zeros(len(X), bool)
    for _ in range(64):
        if len(act) == 0: break
        p = O[act] + tt[act, None] * D; d = _sdf(p, None, lump) * .75
        tt[act] += d; done = d < 4e-4; hit[act[done]] = True; act = act[(~done) & (tt[act] < 4.0)]
    idx = np.where(hit)[0]; img = np.zeros((len(X), 3), np.float32); al = hit.astype(np.float32)
    if len(idx):
        p = O[idx] + tt[idx, None] * D; e = 2e-3; n = np.zeros_like(p)
        for j in range(3):
            dv = np.zeros(3, np.float32); dv[j] = e; n[:, j] = _sdf(p + dv, None, lump) - _sdf(p - dv, None, lump)
        n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-9; nw = n @ Rt
        l = np.array(light, np.float32); l /= np.linalg.norm(l); dif = np.clip(nw @ l, 0, 1) ** .9
        hv = l + np.array([0, 0, -1], np.float32); hv /= np.linalg.norm(hv); sp = np.clip(nw @ hv, 0, 1) ** 20 * spec
        mot = .84 + .16 * np.sin(p @ np.array([11, 27, 6], np.float32) + 1.3 * np.sin(p @ np.array([-5, 19, 33], np.float32)))
        neck = 1 + .55 * np.exp(-((p[:, 0] - OFF["small"][0] * 0 - .2) / .09) ** 2) * (MODE[0] == "both")
        img[idx] = np.array(col, np.float32) * (mot * neck)[:, None] * (dif * gain + amb)[:, None] + 255 * sp[:, None]
    img = cv2.resize(img.reshape(sh + (3,)), (x1 - x0, y1 - y0)); a = cv2.resize(cv2.GaussianBlur(al.reshape(sh), (3, 3), .6), (x1 - x0, y1 - y0))[..., None]
    arr[y0:y1, x0:x1] = arr[y0:y1, x0:x1] * (1 - a) + img * a

_S = np.random.default_rng(3); STARS = [(_S.random(), _S.random(), _S.random() ** 3) for _ in range(480)]
def stars(arr, t=0, dx=0, dy=0, k=1.0):
    for x, y, m in STARS:
        X, Y = int(((x * 1.3 - .15) * W + dx * (.4 + m)) % W), int(((y) * H + dy * (.4 + m)) % H); s = 3 if m > .5 else 2
        if Y < H - 3 and X < W - 3: arr[Y:Y + s, X:X + s] = (50 + 200 * m) * k
def sun(arr, x, y, r=14, k=1.0):
    add(arr, lambda d, s: d.ellipse(((x - r * 4) * s, (y - r * 4) * s, (x + r * 4) * s, (y + r * 4) * s), fill=(255, 170, 80)), 40, .6 * k)
    add(arr, lambda d, s: d.ellipse(((x - r) * s, (y - r) * s, (x + r) * s, (y + r) * s), fill=(255, 240, 200)), 6, 1.2 * k)
def space(arr, t, dx=0, dy=0, k=1.0): arr[:] = grad((6, 6, 14), (2, 1, 5)); stars(arr, t, dx, dy, k)
def probe(arr, x, y, sc=1.0, ang=0.0):
    ca, sa = math.cos(ang), math.sin(ang); R_ = lambda px, py: (x + (px * ca - py * sa) * sc, y + (px * sa + py * ca) * sc)
    def f(d):
        d.polygon([R_(-70, -40), R_(70, -40), R_(70, 60), R_(-70, 60)], fill=(205, 190, 140, 255))          # gold-foil body
        d.polygon([R_(-60, -40), R_(0, -150), R_(60, -40)], fill=(60, 60, 64, 255))
        d.ellipse([min(R_(-130, -150)[0], R_(130, -110)[0]), min(R_(-130, -150)[1], R_(130, -110)[1]), max(R_(-130, -150)[0], R_(130, -110)[0]), max(R_(-130, -150)[1], R_(130, -110)[1])], fill=(235, 235, 230, 255))
        d.line([R_(70, 20), R_(190, 60)], fill=(60, 60, 60, 255), width=max(1, int(14 * sc)))
        d.ellipse([R_(170, 40)[0] - 24 * sc, R_(170, 40)[1] - 24 * sc, R_(170, 40)[0] + 24 * sc, R_(170, 40)[1] + 24 * sc], fill=(40, 40, 40, 255))
    over(arr, f)
def orbits(arr, cx, cy, rs, tilt=.42, col=(90, 110, 140), w=3):
    def f(d, s):
        for r in rs: d.ellipse(((cx - r) * s, (cy - r * tilt) * s, (cx + r) * s, (cy + r * tilt) * s), outline=col, width=max(1, int(w * s)))
    add(arr, f)
def pix(arr, b):
    if b > 1: arr[:] = cv2.resize(cv2.resize(arr, (W // b, H // b), interpolation=cv2.INTER_AREA), (W, H), interpolation=cv2.INTER_NEAREST)

# ---------- scenes ----------
def s_hook(t, arr, img, t0, u=None):
    u = t if u is None else u; c1 = wt(0, 4) - .06
    space(arr, u, -4 * u); sun(arr, 980, 250, 9, .8)
    if t < c1 or u < 0: rock(arr, face(u), 540, 960, 470 + 6 * u)
    else: rock(arr, face(u, .12, .3), 560, 1000, 540 + 10 * (t - c1), light=(-.7, -.3, -.6))
    return [lambda: big(img, t, -1, "RED SNOWMAN", 300, 200, AMBER), lambda: big(img, t, wt(0, 7) - .1 if u >= 0 else -1, "6.5 BILLION KM", 1560, 160, WHITE), lambda: REC(img, t)]

def s_flyby(t, arr, img, t0):
    c = [t0, wt(1, 5) - .06]; j, v = shots(t, c); space(arr, t, -30 * t)
    if j == 0:
        rock(arr, face(t), 760, 760, 200); probe(arr, 150 + 260 * v, 1350 - 200 * v, .9, -.3)
        return [lambda: big(img, t, t0 + .05, "8 YEARS AGO", 300, 190, AMBER), lambda: tg(img, t, t0 + .15, "1 JANUARY 2019 · NASA", 1620, CYAN, 70, 36)]
    probe(arr, 540 + 40 * v, 980, 2.3, -.15 + .05 * v); rock(arr, face(t), 1000 - 80 * v, 420, 120)
    return [lambda: big(img, t, c[1], "RIGHT PAST IT", 300, 170, WHITE), lambda: tg(img, t, c[1] + .1, "3,500 KM AWAY · 50,000+ KM/H", 1620, CYAN, 70, 36), lambda: REC(img, t)]

def s_dist(t, arr, img, t0):
    v = t - t0; space(arr, t); cx, cy = 190, 1250; sc = 1 - .35 * ease(v / 3)
    orbits(arr, cx, cy, [r * sc for r in (18, 30, 44, 70, 210, 380, 560, 700)], .42); sun(arr, cx, cy, 10)
    p = ease(v / 2.6); x, y = cx + 820 * sc * p, cy - 520 * sc * p
    add(arr, lambda d, s: d.line([(cx * s, cy * s), (x * s, y * s)], fill=ORG, width=max(1, int(8 * s))), 8, .9)
    add(arr, lambda d, s: d.ellipse(((x - 14) * s, (y - 14) * s, (x + 14) * s, (y + 14) * s), fill=(255, 200, 120)), 10, 1.3)
    return [lambda: big(img, t, t0 + .05, "NEW HORIZONS", 300, 180, WHITE), lambda: big(img, t, wt(2, 4) - .1, "MOST DISTANT", 1480, 170, AMBER), lambda: big(img, t, wt(2, 5) - .1, "FLYBY EVER", 1640, 150, WHITE), lambda: tg(img, t, t0 + .2, "PAST PLUTO · KUIPER BELT", 380 + 60, CYAN, 70, 34)]

def s_first(t, arr, img, t0):
    c = [t0, wt(3, 5) - .06]; j, v = shots(t, c); space(arr, t, 0, 0, .5)
    a = np.zeros_like(arr); rock(a, face(0, 0, .1), 540, 950, 430, light=(-.3, -.3, -.9), col=(150, 130, 120)); g = a.mean(2, keepdims=True); a = g * np.array([1, .97, .92])
    pix(a, int(max(1, (26 if j == 0 else 8) - 8 * v))); arr[:] = np.maximum(arr, a)
    def fr(d, s):
        for (x, y, q, r) in [(110, 450, 1, 1), (970, 450, -1, 1), (110, 1450, 1, -1), (970, 1450, -1, -1)]:
            d.line([(x * s, y * s), ((x + 80 * q) * s, y * s)], fill=(230, 230, 220), width=max(1, int(5 * s))); d.line([(x * s, y * s), (x * s, (y + 80 * r) * s)], fill=(230, 230, 220), width=max(1, int(5 * s)))
    add(arr, fr, 0, .8)
    return [lambda: big(img, t, t0 + .05, "FIRST PHOTOS", 300, 180, WHITE), lambda: big(img, t, wt(3, 5) - .1, "2 BALLS OF ICE", 1560, 160, AMBER), lambda: tg(img, t, t0 + .1, "JAN 2019 · APPROACH VIEW", 1700, (220, 220, 210), 70, 32)]

def s_back(t, arr, img, t0):
    c = [t0, ps(5) - .06]; j, v = shots(t, c); space(arr, t, 0, 0, .8)
    if j == 0:
        probe(arr, 540, 1150 - 20 * v, 1.9, math.pi - .2 * v); rock(arr, face(t), 540, 420, 110 + 20 * v, light=(.6, .3, .7), amb=.02)
        return [lambda: big(img, t, t0 + .05, "IT LOOKED BACK", 300, 180, AMBER)]
    k = ease(v / 1.4); R = rot(-.5 + .5 * k, .1, 1.3 * k)
    rock(arr, R, 540, 960, 470, light=(.5 - 1.0 * k, -.5, .5 - 1.1 * k), gain=1.6, amb=.07)
    return [lambda: big(img, t, c[1], "NOT ROUND", 300, 220, RED), lambda: REC(img, t)]

def s_flat(t, arr, img, t0):
    c = [t0, wt(6, 2) - .06]; j, v = shots(t, c); space(arr, t, 10 * t)
    if j == 0:
        rock(arr, edge(t), 540, 960, 500, light=(.2, -.8, -.5), gain=1.45)
        return [lambda: big(img, t, t0 + .05, "FLAT", 330, 320, RED)]
    rock(arr, edge(t, .2, .5), 540, 960, 430, light=(-.3, -.8, -.5), gain=1.45)
    return [lambda: big(img, t, wt(6, 4) - .1, "PANCAKE", 420, 190, AMBER, x=380), lambda: big(img, t, wt(6, 9) - .1, "+ WALNUT", 1500, 180, WHITE, x=700), lambda: tg(img, t, c[1] + .1, "NASA'S OWN WORDS · FEB 2019", 1700, CYAN, 70, 32)]

def s_q(t, arr, img, t0):
    v = t - t0; a = np.zeros_like(arr); space(a, t); b = a.copy()
    rock(a, face(t), 290, 980, 270); rock(b, edge(t, .2), 800, 980, 280, light=(.2, -.8, -.5))
    sp = 540 + 10 * math.sin(v * 3); arr[:] = np.where((xx < sp)[..., None], a, b)
    add(arr, lambda d, s: d.line([(sp * s, 0), (sp * s, H * s)], fill=(255, 255, 255), width=max(1, int(8 * s))), 18)
    return [lambda: big(img, t, t0 + .05, "SNOWMAN", 560, 140, AMBER, x=280, mx=480), lambda: big(img, t, wt(7, 1) - .1, "PANCAKE", 560, 140, WHITE, x=800, mx=480),
            lambda: big(img, t, wt(7, 3) - .1, "COMMENT ONE WORD", 1500, 110), lambda: REC(img, t)]

def s_follow(t, arr, img, t0):
    c = [t0, wt(8, 6) - .08, wt(8, 11) - .08]; j, v = shots(t, c)
    if j == 0: space(arr, t, 40 * v); rock(arr, rot(.3 * t, .6 * t, .8 + .3 * t), 540, 1000, 330 - 40 * v); return [lambda: big(img, t, t0 + .1, "1 REAL FIND", 330, 200)]
    if j == 1: space(arr, t, -40 * v); rock(arr, face(t, .3, 1), 600, 1050, 260, light=(.6, -.5, -.6)); return [lambda: big(img, t, c[1], "EVERY DAY", 330, 250, AMBER)]
    space(arr, t, 10 * v); rock(arr, edge(t, .4, 2), 540, 1000, 240 - 30 * v); return [lambda: big(img, t, c[2], "FOLLOW", 330, 300, AMBER), lambda: REC(img, t)]

def pair(arr, sep, cx, cy, sc, R):
    OFF["big"][:] = (-sep, 0, 0); OFF["small"][:] = (sep, 0, 0)
    rock(arr, R, cx, cy, sc, ext=1 + sep, mode="both"); OFF["big"][:] = 0; OFF["small"][:] = 0

def s_how(t, arr, img, t0):
    v = t - t0; space(arr, t, -8 * v); pair(arr, .75, 540, 980, 270, face(0, 0, .0))
    return [lambda: big(img, t, t0 + .05, "2 HALVES", 300, 220, WHITE), lambda: big(img, t, wt(9, 4) - .1, "HOW?", 1560, 240, AMBER)]

def s_join(t, arr, img, t0):
    v = t - t0; tc = wt(10, 8); p = min(1, ease(v / max(.1, tc - t0)))
    space(arr, t); pair(arr, .75 * (1 - p), 540, 980, 270 + 60 * p, face(0, 0, 0))
    fl = max(0, 1 - (t - tc) / .25) if t > tc else 0; arr[:] = arr + fl * 70
    return [lambda: big(img, t, t0 + .05, "SLOWER THAN", 300, 170, WHITE), lambda: big(img, t, wt(10, 4) - .1, "A BICYCLE", 470, 190, AMBER),
            lambda: big(img, t, tc - .05, "STUCK.", 1560, 260, RED), lambda: tg(img, t, t0 + .2, "NASA MODELS: 15 KM/H AT MOST · RECREATION", 1700, CYAN, 70, 30)]

def s_end(t, arr, img, t0):
    if t < TOTAL - LOOPCUT:
        v = t - t0; space(arr, t, -4 * (t - TOTAL)); sun(arr, 980, 250, 9, .8)
        p = ease((v - .8) / 1.6); rock(arr, face(t), 540 + 0 * p, 960, 330 + (470 - 330) * p)
        return [lambda: big(img, t, t0 + .05, "BILLIONS OF YEARS", 300, 150, WHITE), lambda: big(img, t, wt(11, 6) - .1, "STILL HOLDING ON", 1560, 140, AMBER), lambda: endtext(img, t)]
    o = s_hook(t, arr, img, 0, t - TOTAL); return o[:1] + [lambda: endtext(img, t)]

def build2(F, idx):
    B = [0.0] + [ps(i) - 0.10 for i in idx] + [TOTAL]
    return [(B[j], B[j + 1], (lambda f, t0: (lambda t, a, i: f(t, a, i, t0)))(F[j], B[j])) for j in range(len(F))]
SC = build2([s_hook, s_flyby, s_dist, s_first, s_back, s_flat, s_q, s_follow, s_how, s_join, s_end], [1, 2, 3, 4, 6, 7, 8, 9, 10, 11])
IMPACTS = [wt(0, 3), wt(4, 2), ps(5), wt(6, 1), wt(10, 8)]
