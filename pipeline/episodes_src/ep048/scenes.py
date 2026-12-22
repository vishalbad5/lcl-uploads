from whale3d import whale, caustic
from earth import coast
HL = set('12 whale never saw 1989 navy submarines song 52 hertz blue lower voice 7000 miles changed deeper growing lonely different comment word 2010 california again more than real strange follow photo species dark'.split())
REDW = {"never", "changed", "dark"}
V3 = lambda *a: np.array(a, float)
def water(arr, t, top=(16, 84, 116), bot=(1, 8, 16), rays=1.0, sn=.6, p=.8):
    arr[:] = grad(top, bot, p); k = .75 + .25 * math.sin(t * .8); arr += np.roll(RAYS, int(26 * math.sin(t * .35)), 1)[..., None] * np.array([70, 150, 170], np.float32) * rays * k; snow(arr, t, .05, bright=sn)
def front(arr, t, b=.35): arr *= 1.38; snow(arr, t * 1.7 + 5, .09, bright=b)
def sonar(arr, x, y, t, col=(90, 230, 255), n=3, R=700, sp=300, sq=1.0):
    def f(d, s):
        for k in range(n):
            r = (t * sp + k * R / n) % R; a = (1 - r / R) ** 1.2; d.ellipse((x - r, y - r * sq, x + r, y + r * sq), outline=tuple(int(c * a) for c in col), width=5)
    add(arr, f)
# spectrogram of a pulsed 52 Hz call
SY0, SY1 = 620, 1130; _SN = np.random.default_rng(2).random((SY1 - SY0, 2200)).astype(np.float32)
PAL = np.array([[2, 6, 16], [10, 30, 70], [20, 110, 140], [250, 150, 50], [255, 215, 120], [255, 252, 235]], np.float32)
def palette(v):
    v = np.clip(v, 0, 1) * (len(PAL) - 1); i = np.minimum(v.astype(int), len(PAL) - 2); f = (v - i)[..., None]; return PAL[i] * (1 - f) + PAL[i + 1] * f
def spec(arr, t, speed=300, fr=lambda tau: .56 + 0 * tau, low=True, second=False):
    h = SY1 - SY0; tau = t - (W - np.arange(W, dtype=np.float32)) / speed; ph = tau % 1.0; env = np.where(ph < .62, np.maximum(0, np.sin(np.pi * np.clip(ph / .62, 0, 1))) ** .5, 0) * (((np.floor(tau) % 5) != 4))
    yb = (h - np.arange(h, dtype=np.float32))[:, None] / h; f = fr(tau) + .012 * np.sin(tau * 9)
    v = 1.05 * np.exp(-((yb - f) / .020) ** 2) * env + .20 * np.exp(-((yb - f) / .06) ** 2) * env
    if second: e2 = np.where(((tau + .45) % 1) < .55, .8, 0); v += e2 * np.exp(-((yb - f - .16) / .018) ** 2)
    if low: v += .32 * np.exp(-((yb - .19) / .03) ** 2) * (.6 + .4 * np.sin(tau * 1.1))
    sh = int(t * speed) % 1100; v = v + _SN[:, sh:sh + W] * .20 * (.5 + .7 * (1 - yb)); arr[SY0:SY1] = arr[SY0:SY1] * .15 + palette(v)
    add(arr, lambda d, s: [d.line([(0, y), (W, y)], fill=(70, 130, 150), width=4) for y in (SY0, SY1)])
def sub(arr, x, y, L, t, k=.93):
    h = L * .115
    def f(d, s, c=(255, 255, 255)):
        q = [(x - L / 2, y)] + [(x - L / 2 + L * u, y - h / 2 * min(1, (u / .30)) ** .6 * (1 if u < .86 else math.sqrt(max(0, 1 - ((u - .86) / .14) ** 2)))) for u in np.linspace(.02, 1, 60)]
        q += [(x - L / 2 + L * u, y + h / 2 * min(1, (u / .30)) ** .6 * (1 if u < .86 else math.sqrt(max(0, 1 - ((u - .86) / .14) ** 2)))) for u in np.linspace(1, .02, 60)]
        d.polygon([(a * s, b * s) for a, b in q], fill=c); d.polygon([(a * s, b * s) for a, b in [(x + L * .12, y - h * .4), (x + L * .13, y - h * 1.15), (x + L * .235, y - h * 1.15), (x + L * .26, y - h * .4)]], fill=c)
        d.polygon([(a * s, b * s) for a, b in [(x - L * .47, y), (x - L * .455, y - h * .85), (x - L * .42, y - h * .85), (x - L * .38, y), (x - L * .42, y + h * .75), (x - L * .455, y + h * .75)]], fill=c); d.rectangle(((x + L * .10) * s, (y - h * .78) * s, (x + L * .27) * s, (y - h * .70) * s), fill=c)
    m = sharp_img(f) / 255; sh = np.clip(.25 + .9 * (y - yy) / h, 0, 1)[..., None]; arr[:] = arr * (1 - m * k) + m * k * (np.array([6, 20, 28], np.float32) + sh * np.array([34, 70, 84], np.float32))
def hydro(arr, hx, hy, t, s=1.0):
    def f(d):
        L = lambda a, b, c, w: d.line([(hx + a[0] * s, hy + a[1] * s), (hx + b[0] * s, hy + b[1] * s)], fill=c, width=int(w * s))
        for a in (-120, 0, 120): L((0, -20), (a, 170), (86, 104, 110, 255), 12); L((a - 26, 172), (a + 26, 172), (70, 86, 92, 255), 12)
        d.rounded_rectangle((hx - 46 * s, hy - 230 * s, hx + 46 * s, hy + 10 * s), radius=40 * s, fill=(126, 148, 154, 255)); d.rounded_rectangle((hx - 40 * s, hy - 224 * s, hx - 12 * s, hy), radius=14 * s, fill=(176, 198, 202, 255))
        for i in range(5): L((-44, -190 + i * 34), (44, -190 + i * 34), (70, 88, 94, 255), 5)
        L((40, 0), (420, 190), (50, 62, 66, 255), 9)
    over(arr, f); b = .5 + .5 * math.sin(t * 8); add(arr, lambda d, k: d.ellipse(((hx - 16 * s) * k, (hy - 262 * s) * k, (hx + 16 * s) * k, (hy - 230 * s) * k), fill=(255, 150, 50)), 26, .8 + b)
def seabed(arr, y0=1560):
    bed = (yy > y0 + 22 * np.sin(xx / 150) + 9 * np.sin(xx / 47)).astype(np.float32); bed = cv2.GaussianBlur(bed, (0, 0), 3)[..., None]; n = cv2.resize(_SN[:240, :540], (W, H), interpolation=cv2.INTER_CUBIC)[..., None]; arr[:] = arr * (1 - bed) + bed * (np.array([20, 44, 50], np.float32) * (.7 + .6 * n)) * np.clip(1.5 - (yy - y0) / 330, .15, 1.4)[..., None]
# North Pacific map (0-360 lon)
CO = []
for p in coast():
    q = p.copy(); q[:, 0] = np.where(q[:, 0] < 0, q[:, 0] + 360, q[:, 0])
    if np.ptp(q[:, 0]) < 200 and q[:, 1].max() > 5: CO.append(q)
def pmap(arr, lon0, lat0, z, t):
    arr[:] = grad((8, 34, 50), (3, 14, 24)); k = math.cos(math.radians(45)); X = lambda lo: 540 + (lo - lon0) * z * k; Y = lambda la: 830 - (la - lat0) * z
    def g(d, s):
        for lo in range(120, 260, 5): d.line([(X(lo), 0), (X(lo), H)], fill=(18, 54, 70), width=2)
        for la in range(0, 90, 5): d.line([(0, Y(la)), (W, Y(la))], fill=(18, 54, 70), width=2)
    arr[:] = np.maximum(arr, sharp_img(g)); L = Image.new("L", (W, H)); d = ImageDraw.Draw(L)
    for q in CO: d.polygon([(X(a), Y(b)) for a, b in q], fill=255)
    m = np.asarray(L.filter(ImageFilter.GaussianBlur(1)), np.float32)[..., None] / 255; e = np.asarray(L.filter(ImageFilter.GaussianBlur(16)), np.float32)[..., None] / 255
    arr[:] = arr * (1 - m) + m * np.array([96, 116, 100], np.float32) * (.55 + .6 * e) + (1 - m) * e * np.array([20, 80, 90], np.float32); return X, Y
def dot(arr, x, y, r=26, col=ORG, k=1.5): add(arr, lambda d, s: d.ellipse(((x - r) * s, (y - r) * s, (x + r) * s, (y + r) * s), fill=col), 34, k); add(arr, lambda d, s: d.ellipse((x - r * .45, y - r * .45, x + r * .45, y + r * .45), fill=(255, 235, 200)))
def fout(img, t, t0, texts): pass

def s_hook(t, arr, img, t0, u=None):
    u = t if u is None else u; c1, c2 = wt(0, 3) - .06, wt(0, 7) - .08
    if u < c1:
        water(arr, u, (22, 104, 136), (1, 10, 18)); whale(arr, u, V3(.0, -.02 + .05 * u, 0), -52, ((.30, -.66, -.10), (.045, 0, .085), 1380, 16), roll=8, fog=.42, sun=1.7, phase=.6); front(arr, u)
        return [lambda: big(img, t, -1, "HEARD FOR 12 YEARS", 270, 150), lambda: big(img, t, -1, "NEVER SEEN", 460, 250, AMBER), lambda: REC(img, t)]
    if u < c2:
        v = u - c1; water(arr, u, (30, 126, 156), (4, 30, 44), 1.4); whale(arr, u, V3(-.12 + .10 * v, 0, .30), 62, ((.04, -.12, -.62), (0, .0, .3), 1050), fog=.55, sun=.8, amb=.04, water=(14, 70, 94)); front(arr, u)
        return [lambda: big(img, t, c1, "TRACKED BY SOUND", 290, 190), lambda: REC(img, t)]
    v = u - c2; water(arr, u, (8, 38, 54), (0, 2, 5), .5 * max(0, 1 - v)); whale(arr, u, V3(0, .45 * v, 0), 100, ((.05, -.85, .06), (0, 0, 0), 1400), fog=.9 + 3.2 * v, water=(3, 14, 22), alpha=max(0, 1 - v / 1.1)); front(arr, u, .5)
    return [lambda: big(img, t, c2, "NEVER ONCE SAW IT", 300, 200, RED), lambda: REC(img, t)]

def s_navy(t, arr, img, t0):
    c = [t0, wt(1, 1) - .06, wt(1, 5) - .08, wt(1, 7) - .1]; j, v = shots(t, c)
    if j == 0:
        water(arr, t, (10, 46, 62), (0, 4, 8), .5); seabed(arr); hydro(arr, 540, 1390, t, 1.0); return [lambda: big(img, t, t0 + .02, "1989", 340, 380, AMBER)]
    if j == 1:
        water(arr, t, (12, 56, 74), (0, 6, 10), .6); seabed(arr, 1500 + 30 * v); hydro(arr, 470 - 20 * v, 1220 + 20 * v, t, 1.75 + .12 * v); sonar(arr, 470, 830, v, n=4, R=900, sp=420); return [lambda: big(img, t, c[1], "NAVY MICROPHONES", 300, 190), lambda: REC(img, t)]
    if j == 2:
        water(arr, t, (34, 124, 148), (2, 18, 28), 1.3); sub(arr, 330 + 170 * v, 830, 960, t); sonar(arr, 540, 1700, v + .4, n=3, R=1200, sp=700); front(arr, t); return [lambda: big(img, t, c[2], "HUNTING SUBMARINES", 300, 180), lambda: REC(img, t)]
    arr[:] = grad((4, 16, 24), (0, 3, 6)); spec(arr, t, 420); return [lambda: big(img, t, c[3], "THEY HEAR A SONG", 300, 200, AMBER), lambda: tg(img, t, -1, "SOUND AND CHART RECREATED")]

def s_52(t, arr, img, t0):
    c = [t0, wt(2, 5) - .1]; j, v = shots(t, c)
    if j == 0:
        water(arr, t, (18, 92, 122), (1, 9, 16)); whale(arr, t, V3(.05, 0, .02), -8, ((.42 - .05 * v, -.34, -.05), (.25, 0, -.01), 1250, -10), fog=.6, sun=1.3); front(arr, t); return [lambda: big(img, t, t0 + .1, "A WHALE?", 300, 280), lambda: REC(img, t)]
    arr[:] = grad((4, 16, 24), (0, 3, 6)); spec(arr, t, 420); add(arr, lambda d, s: d.ellipse((260 * s, 700 * s, 820 * s, 1000 * s), fill=ORG), 120, .22 * (1 + .4 * math.sin(v * 20)))
    return [lambda: big(img, t, c[1], "52 HERTZ", 330, 330, AMBER), lambda: tg(img, t, -1, "SOUND AND CHART RECREATED")]

def s_lower(t, arr, img, t0):
    c = [t0, wt(3, 2) - .3, wt(3, 5) - .08, wt(3, 8) - .1]; j, v = shots(t, c)
    if j == 0: water(arr, t, (24, 110, 146), (2, 16, 26), 1.1); whale(arr, t, V3(0, 0, 0), 84 - 6 * v, ((.10, -.80, .42), (0, .02, 0), 1500, 8), fog=.45, sun=1.3); front(arr, t); return [lambda: big(img, t, t0 + .1, "BLUE WHALE", 300, 260, BLU), lambda: REC(img, t)]
    if j == 1:
        arr[:] = grad((6, 24, 36), (1, 6, 10)); y = lambda hz: 1125 - hz * 11; k = eout(v / .4); k2 = eout((v - .5) / .4)
        def b(d):
            for hz in range(0, 61, 10): d.line([(150, y(hz)), (1000, y(hz))], fill=(40, 80, 96, 255), width=3); d.text((60, y(hz) - 22), str(hz), font=font(FONT_SMB, 40), fill=(150, 180, 190, 255))
            for x, a, bb, col, kk in [(200, 10, 39, (90, 180, 250), k), (470, 18, 24, (110, 210, 220), k), (740, 50.4, 53.6, (255, 160, 50), k2)]: 
                if kk > 0: m = (a + bb) / 2; hh = (bb - a) / 2 * kk; d.rounded_rectangle((x, y(m + hh), x + 210, y(m - hh)), radius=14, fill=col + (255,))
            for x, s_, yl in [(305, "BLUE", y(39) - 62), (575, "FIN", y(24) - 62)]: f = font(FONT_SMB, 44); d.text((x - f.getbbox(s_)[2] / 2, yl), s_, font=f, fill=(230, 240, 240, 255))
            if k2 > 0: f = font(FONT_SMB, 44); d.text((845 - f.getbbox("THIS ONE")[2] / 2, y(53.6) - 62), "THIS ONE", font=f, fill=(255, 190, 90, 255))
        over(arr, b); return [lambda: big(img, t, c[1], "FAR LOWER", 290, 230, BLU), lambda: tg(img, t, -1, "CALL PITCH IN HERTZ", 1640)]
    if j == 2: water(arr, t, (14, 70, 96), (0, 6, 12)); whale(arr, t, V3(0, 0, 0), 20 + 5 * v, ((.38, -.50, .16), (.1, 0, 0), 1400, -22), fog=.7, sun=1.2); front(arr, t); return [lambda: big(img, t, c[2], "NO OTHER WHALE", 300, 210), lambda: REC(img, t)]
    water(arr, t, (10, 50, 70), (0, 3, 7), .7); whale(arr, t, V3(0, .1 * v, 0), 80, ((.0, -1.05 - .2 * v, -.25), (0, 0, .03), 1500), fog=.55, sun=1.0); sonar(arr, 540, 980, v, ORG, 4, 900, 500); front(arr, t); return [lambda: big(img, t, c[3], "SOUNDED LIKE THIS", 300, 190, AMBER), lambda: REC(img, t)]

TRK = [(233, 41), (229, 46), (222, 50), (213, 54), (204, 52), (196, 49.5), (203, 45), (212, 41), (219, 36), (226, 33), (222, 28), (212, 30), (205, 35), (214, 38), (225, 38)]
_tk = np.array(TRK, float); _d = np.linspace(0, len(TRK) - 1, 400)
def _cr(P, x):
    i = np.clip(x.astype(int), 0, len(P) - 2); f = (x - i)[:, None]; p = np.pad(P, ((1, 1), (0, 0)), mode="edge"); a, b, c, d = p[i], p[i + 1], p[i + 2], p[i + 3]
    return .5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3)
TK = _cr(_tk, _d)
def s_track(t, arr, img, t0):
    c = [t0, wt(4, 5) - .1]; j, v = shots(t, c)
    if j == 0:
        water(arr, t, (20, 98, 128), (1, 10, 18)); whale(arr, t, V3(.1 * v, 0, 0), 48, ((.02, -.78, .30), (.03, 0, .0), 1350, 6), fog=.55, sun=1.3); front(arr, t); return [lambda: big(img, t, t0 + .1, "FOLLOW THE VOICE", 300, 200), lambda: REC(img, t)]
    X, Y = pmap(arr, 215, 42.5, 27 + 1.2 * v, t); p = ease(v / max(.6, pe(4) - c[1] - .25)); n = max(2, int(400 * p)); q = [(X(a), Y(b)) for a, b in TK[:n]]
    add(arr, lambda d, s: d.line([(a * s, b * s) for a, b in q], fill=ORG, width=max(1, int(24 * s))), 18); add(arr, lambda d, s: d.line(q, fill=(255, 215, 150), width=7)); dot(arr, *q[-1]); sonar(arr, *q[-1], v, ORG, 2, 170, 240)
    return [lambda: big(img, t, -1, f"{int(6874 * p):,} MILES", 290, 230, AMBER), lambda: tg(img, t, c[1], "NORTH PACIFIC · 2002-03 SEASON · PATH ILLUSTRATIVE")]

def s_deep(t, arr, img, t0):
    c = [t0, wt(5, 3) - .1, wt(5, 9) - .1]; j, v = shots(t, c)
    if j == 0: water(arr, t, (100, 34, 26), (10, 1, 1), .5); whale(arr, t, V3(0, 0, 0), -30, ((.36, -.46, -.10), (.12, 0, 0), 1300, 14), fog=.7, sun=1.2, tint=(1.0, .55, .45), water=(60, 14, 10)); front(arr, t); return [lambda: big(img, t, t0 + .1, "SOMETHING CHANGED", 300, 190, RED), lambda: REC(img, t)]
    if j == 1:
        arr[:] = grad((4, 16, 24), (0, 3, 6)); ce = c[2]; spec(arr, t, 300, fr=lambda tau: .70 - .34 * np.clip((tau - c[1] + 1.2) / (ce - c[1] + 1.2), 0, 1), low=False)
        p = min(1, v / (ce - c[1] - .2)); return [lambda: big(img, t, -1, f"{52 - 2 * p:.1f} HZ", 320, 280, AMBER), lambda: big(img, t, wt(5, 8) - .05, "GETTING DEEPER", 1420, 170, RED), lambda: tg(img, t, -1, "CHART RECREATED · 1992-2004 · NOT TO SCALE")]
    water(arr, t, (22, 104, 136), (1, 12, 20), 1.1); whale(arr, t, V3(0, 0, 0), 64, ((.04, -.60 - .10 * v, -.34), (0, .02, .02), 1300), fog=.5, sun=1.2, size=.75 + .13 * v); front(arr, t); return [lambda: big(img, t, c[2], "GROWING UP?", 300, 240, AMBER), lambda: REC(img, t)]

def s_q(t, arr, img, t0):
    v = t - t0; c1 = wt(6, 4) - .08; a = np.zeros_like(arr); water(a, t, (16, 76, 110), (1, 8, 16)); b = np.zeros_like(arr); water(b, t, (120, 62, 18), (14, 4, 1))
    for q, tint, wc in ((a, (.55, .85, 1.0), (8, 46, 66)), (b, (1.0, .8, .55), (66, 32, 10))): whale(q, t, V3(0, 0, -.06), 90, ((0, -.95 + .05 * v, .42), (0, .02, 0), 1650), fog=.55, sun=1.3, tint=tint, water=wc)
    sp = 540 + 10 * math.sin(v * 3); arr[:] = np.where((xx < sp)[..., None], a, b); add(arr, lambda d, s: d.line([(sp * s, 0), (sp * s, H * s)], fill=(255, 255, 255), width=max(1, int(8 * s))), 18)
    return [lambda: big(img, t, t0 + .1, "LONELY", 530, 190, BLU, x=270, mx=470), lambda: big(img, t, wt(6, 3) - .1, "DIFFERENT", 530, 190, AMBER, x=810, mx=490), lambda: big(img, t, c1, "COMMENT ONE WORD", 280, 150)]

def s_2010(t, arr, img, t0):
    c = [t0, wt(7, 3) - .1, wt(7, 6) - .1]; j, v = shots(t, c)
    if j == 0: water(arr, t, (10, 46, 62), (0, 4, 8), .5); seabed(arr); hydro(arr, 560, 1330, t, 1.35); return [lambda: big(img, t, wt(7, 2) - .1, "2010", 340, 380, AMBER)]
    if j == 1:
        X, Y = pmap(arr, 236, 36.5, 52 + 8 * v, t); x, y = X(238.2), Y(35.0); dot(arr, x, y); sonar(arr, x, y, v, (90, 230, 255), 3, 420, 420); return [lambda: big(img, t, c[1], "OFF CALIFORNIA", 290, 210, BLU), lambda: tg(img, t, c[1], "APPROXIMATE AREA")]
    arr[:] = grad((4, 16, 24), (0, 3, 6)); spec(arr, t, 420, second=t > wt(7, 11) - .1); return [lambda: big(img, t, c[2], "THE CALL. AGAIN.", 300, 210, AMBER), lambda: tg(img, t, -1, "SOUND AND CHART RECREATED")]

def s_two(t, arr, img, t0):
    v = t - t0; c1 = wt(8, 7) - .1; k = ease((t - c1 + .25) / .7); water(arr, t, (24, 108, 138), (1, 12, 22), 1.2)
    if k > 0: whale(arr, t, V3(.16, .42, .17 - .05 * (1 - k)), 58, ((.06, -.88, -.12), (0, 0, .03), 1350, 4), fog=.62, sun=1.2, phase=2, size=.86, alpha=k)
    whale(arr, t, V3(-.04, 0, -.10), 52, ((.06, -.88, -.12), (0, 0, .03), 1350, 4), fog=.5, sun=1.25); front(arr, t)
    return [lambda: big(img, t, t0 + .1, "THIS TIME…", 300, 230, WHITE, t1=c1 - .05), lambda: big(img, t, c1, "MORE THAN ONE?", 300, 220, AMBER), lambda: REC(img, t)]

def s_follow(t, arr, img, t0):
    c = [t0, wt(9, 4) - .08, wt(9, 10) - .1]; j, v = shots(t, c)
    if j == 0: water(arr, t, (40, 146, 172), (3, 30, 44), 1.5); whale(arr, t, V3(.1 * v, 0, .34), 74, ((.0, -.10, -.55), (0, .04, .34), 1000), fog=.5, sun=.7, amb=.03, water=(16, 80, 104)); front(arr, t); return [lambda: big(img, t, t0 + .1, "ONE REAL FIND", 310, 220), lambda: REC(img, t)]
    if j == 1: water(arr, t, (16, 80, 110), (1, 8, 15)); whale(arr, t, V3(0, 0, 0), 96, ((.06, -.86 + .05 * v, .20), (0, 0, 0), 1500, -8), fog=.55, sun=1.25); front(arr, t); return [lambda: big(img, t, c[1], "EVERY DAY", 310, 270, AMBER), lambda: REC(img, t)]
    water(arr, t, (20, 96, 128), (1, 10, 18)); whale(arr, t, V3(.03 * v, 0, 0), -4, ((.40, -.29, -.03), (.28, 0, .01), 1300, 6), fog=.55, sun=1.3); front(arr, t); return [lambda: big(img, t, c[2], "FOLLOW", 320, 330, AMBER), lambda: REC(img, t)]

def s_loop(t, arr, img, t0):
    c1, c2 = wt(10, 2) - .06, wt(10, 5) - .06
    if t < TOTAL - LOOPCUT:
        v = t - t0; k = 1 if t < c2 else max(0, 1 - (t - c2) / .5); water(arr, t, (6, 34, 48), (0, 2, 5), .5 * k + .1); whale(arr, t, V3(0, .18 * v, 0), 104, ((.08, -.95, .02), (0, 0, 0), 1500), fog=1.1 + .7 * v, water=(3, 16, 24), sun=1.1 * k + .1); front(arr, t, .5)
        if t > c2:
            env = abs(math.sin((t - c2) * 7)); pts = [(x, 900 + 120 * env * math.sin(math.pi * x / W) * math.sin(x / 34 - t * 14)) for x in range(0, W + 6, 6)]; add(arr, lambda d, s: d.line([(a * s, b * s) for a, b in pts], fill=ORG, width=max(1, int(30 * s))), 24); add(arr, lambda d, s: d.line(pts, fill=(255, 230, 190), width=6))
        return [lambda: big(img, t, t0 + .05, "NO PHOTO", 310, 270, WHITE, t1=c1 - .05), lambda: big(img, t, c1, "NO KNOWN SPECIES", 310, 200, WHITE, t1=c2 - .05), lambda: big(img, t, c2, "JUST A VOICE", 310, 250, AMBER), lambda: REC(img, t), lambda: endtext(img, t)]
    o = s_hook(t, arr, img, 0, t - TOTAL); return o[:2] + [lambda: endtext(img, t)]

SC = build([s_hook, s_navy, s_52, s_lower, s_track, s_deep, s_q, s_2010, s_two, s_follow, s_loop], None)
IMPACTS = [wt(0, 7), wt(1, 5), wt(2, 5), wt(5, 2), wt(6, 4), wt(8, 7)]
