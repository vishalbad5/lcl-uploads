from saturn import *; from earth import earth
HL = set('storm saturn 6 straight sides 2 earths 1981 voyager hexagon longer planet hurricane 50 bigger stranger 4 changed color blue gold weather weirder comment word lab spinning same shape physics proven stop real strange follow 40'.split())
REDW = {"stranger", "weirder", "stop"}
hexpt = lambda th, r=HEX, spin=0: (math.sin(r * float(hexr(np.float64(th)))) * math.cos(th + spin), math.sin(r * float(hexr(np.float64(th)))) * math.sin(th + spin), math.cos(r * float(hexr(np.float64(th)))))
def hexline(arr, cam, t, p=1.0, spin=.05, col=ORG, w=9, r=HEX):
    q = [project(hexpt(a, r, spin * t), cam) for a in np.linspace(0, 2 * math.pi * p, max(2, int(180 * p)))]
    add(arr, lambda d, s: d.line([(x * s, y * s) for x, y in q], fill=col, width=max(1, int(26 * s))), 22, 1.0); add(arr, lambda d, s: d.line(q, fill=(255, 220, 170), width=w))
def probe(arr, x, y, s, rot=0):
    c, k = math.cos(rot), math.sin(rot); P = lambda a, b: (x + (a * c - b * k) * s, y + (a * k + b * c) * s)
    def f(d):
        L = lambda a, b, col, w: d.line([P(*a), P(*b)], fill=col + (255,), width=max(1, int(w * s)))
        for off in (-7, 7): L((0, 30 + off), (430, 120 + off), (150, 140, 120), 4)
        for i in range(12): a = i / 12; L((430 * a, 30 + 90 * a - 7), (430 * (a + 1 / 12), 30 + 90 * (a + 1 / 12) + 7), (120, 112, 96), 3)
        L((0, 40), (-240, 130), (130, 122, 104), 9); L((-90, 74), (-240, 130), (70, 66, 62), 40); L((-100, 64), (-236, 116), (128, 122, 114), 8)
        L((0, 40), (150, -190), (140, 132, 116), 7); d.polygon([P(130, -230), P(200, -200), (P(184, -150)), P(114, -180)], fill=(176, 150, 90, 255)); d.ellipse((*[v - 13 * s for v in P(150, -204)], *[v + 13 * s for v in P(150, -204)]), fill=(20, 24, 32, 255))
        d.polygon([P(-70, 14), P(70, 14), P(82, 62), P(-82, 62)], fill=(150, 116, 52, 255)); [d.polygon([P(-70 + 28 * i, 16), P(-46 + 28 * i, 16), P(-48 + 30 * i, 60), P(-74 + 30 * i, 60)], fill=(196, 158, 80, 255)) for i in (0, 2, 4)]
        n = 60; rim = [P(170 * math.cos(a), -34 + 58 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, n)]; bowl = [P(170 * math.cos(a), -34 + 100 * max(0, math.sin(a))) for a in np.linspace(0, math.pi, n)]
        d.polygon(bowl, fill=(150, 150, 152, 255)); d.polygon(rim, fill=(226, 226, 222, 255)); d.polygon([P(130 * math.cos(a) + 12, -30 + 42 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, n)], fill=(196, 197, 200, 255))
        for a in (-90, 0, 90): L((a, -30), (0, -150), (90, 90, 92), 4)
        d.ellipse((*P(0, -152), *P(0, -152)), fill=(255, 255, 255, 255)); d.polygon([P(-26, -146), P(26, -146), P(16, -170), P(-16, -170)], fill=(238, 238, 234, 255))
    over(arr, f)

def s_hook(t, arr, img, t0, u=None):
    u = t if u is None else u; c1 = wt(0, 9) - .06; c2 = wt(0, 5) - .06
    if u < c2:
        saturn(arr, camera(1.30 - .06 * u, 60 + 2 * u, 0, (0, 0, .95), 0, cy=1000), u, BLUE, gain=1.35)
        return [lambda: big(img, t, -1, "WHY DOES IT HAVE", 260, 150), lambda: big(img, t, -1, "6 SIDES?", 470, 300, AMBER), lambda: REC(img, t)]
    if u < c1:
        cam = camera(.92 - .05 * (u - c2), 88, 0, (0, 0, .97), 8 * (u - c2)); saturn(arr, cam, u, BLUE, gain=1.35); hexline(arr, cam, u, ease((u - c2) / .7))
        return [lambda: big(img, t, c2, "STRAIGHT SIDES", 270, 200, AMBER), lambda: REC(img, t)]
    v = u - c1; cam = camera(.86, 89, 0, (0, 0, .97), 0); saturn(arr, cam, u, BLUE, gain=1.2); k = eout(v / .35); k2 = eout((v - .25) / .35); R = .1094 * 1500 / .86 * .98
    earth(arr, 540 - R * 1.02 - 700 * (1 - k), 960, R, -60 + 12 * v)
    if v > .25: earth(arr, 540 + R * 1.02 + 700 * (1 - k2), 960, R, 80 + 12 * v)
    return [lambda: big(img, t, c1, "2 EARTHS WIDE", 300, 220, BLU), lambda: tg(img, t, c1 + .2, "SIZES TO SCALE · RECREATION")]

def s_voy(t, arr, img, t0):
    c = [t0, wt(1, 1) + .55, wt(1, 6) - .06]; j, v = shots(t, c)
    if j == 0:
        saturn(arr, camera(7.6 - .35 * v, 14, 30 + 4 * v, (0, 0, 0), -14, cy=1050), t, GOLD, gain=1.35)
        return [lambda: big(img, t, t0 + .02, "1981", 330, 360, AMBER)]
    if j == 1:
        saturn(arr, camera(4.0, 18, 60 + 5 * v, (0, 0, 0), 10, cx=820, cy=1350), t, GOLD, gain=1.3); probe(arr, 430 + 60 * v, 800 - 26 * v, 1.12, -.18 + .05 * v)
        return [lambda: big(img, t, c[1], "VOYAGER 2", 330, 230), lambda: REC(img, t)]
    fl = max(0, 1 - ((v % .55) / .18)); k = int(v / .55)
    saturn(arr, camera(3.0 - .55 * k, 30 + 14 * k, 60 + 25 * k, (0, 0, .2 * k), 0), t, GRAY, gain=1.3, amb=.05); arr += 190 * fl
    over(arr, lambda d: [d.line([(a, b), (a + sx * 90, b)], fill=(255, 255, 255, 255), width=7) or d.line([(a, b), (a, b + sy * 90)], fill=(255, 255, 255, 255), width=7) for a, b, sx, sy in [(90, 480, 1, 1), (990, 480, -1, 1), (90, 1500, 1, -1), (990, 1500, -1, -1)]])
    return [lambda: big(img, t, c[2], "TAKING PICTURES", 330, 190), lambda: REC(img, t)]

_ST = np.random.default_rng(5)
def s_strips(t, arr, img, t0):
    hx = wt(2, 9) - .06; lt = t - t0; cam = camera(.95, 89, 0, (0, 0, .97), 0)
    if t < hx:
        a = np.zeros_like(arr); saturn(a, cam, 0, GRAY, gain=1.35, amb=.05); arr[:] = grad((16, 16, 20), (4, 4, 6)); n = 12
        ang = (np.arctan2(yy - 960, xx - 540) / (2 * math.pi) % 1 * n).astype(int); inside = np.hypot(xx - 540, yy - 960) < 530
        for i in range(n):
            o = (i * 5) % n; k = eout((lt - .15 - o * .16) / .4)
            if k <= 0: continue
            th = (i + .5) / n * 2 * math.pi; dx, dy = [(1 - k) * 900 * f(th) for f in (math.cos, math.sin)]
            m = ((ang == i) & inside).astype(np.float32); M = np.float32([[1, 0, dx], [0, 1, dy]]); g = .84 + .16 * ((i * 7) % 5) / 4
            mm = cv2.warpAffine(m, M, (W, H))[..., None]; arr[:] = arr * (1 - mm) + cv2.warpAffine(a * m[..., None] * g, M, (W, H))
        def ed(d, s):
            for i in range(n):
                if lt > .5 + ((i * 5) % n) * .16: th = i / n * 2 * math.pi; d.line([(540, 960), (540 + 530 * math.cos(th), 960 + 530 * math.sin(th))], fill=(60, 60, 60), width=3)
        add(arr, ed)
        return [lambda: big(img, t, t0 + .1, "PIECE BY PIECE", 270, 200), lambda: tg(img, t, t0 + .2, "DAVID GODFREY, 1980s · RECREATION")]
    v = t - hx; cam = camera(.95 - .05 * v, 89, 0, (0, 0, .97), 5 * v); saturn(arr, cam, v, GRAY, BLUE, ease(v / .8), gain=1.35); hexline(arr, cam, v, ease(v / .6), w=12)
    return [lambda: big(img, t, hx, "A HEXAGON", 270, 260, AMBER), lambda: REC(img, t)]

def s_side(t, arr, img, t0):
    c = [t0, wt(3, 5) - .1]; j, v = shots(t, c)
    if j == 0:
        cam = camera(.80 - .10 * v, 70, -90, (0, 0, .97), 0); saturn(arr, cam, 0, BLUE, spin=0, gain=1.35)
        k = min(5, int((v) / .25)); pts = [project(hexpt(math.pi / 3 * i), cam) for i in range(7)]
        q = pts[:k + 2]; add(arr, lambda d, s: d.line([(x * s, y * s) for x, y in q], fill=ORG, width=max(1, int(30 * s))), 22); add(arr, lambda d, s: d.line(q, fill=(255, 220, 170), width=11))
        return [lambda: big(img, t, t0 + .02, "EVERY SIDE", 280, 240), lambda: REC(img, t)]
    D = .50; cam = camera(D, 89, -90, (0, -.2157, .976), 0, cy=760); saturn(arr, cam, 0, BLUE, spin=0, gain=1.25)
    # bottom side of the hexagon lies between angles -120 and -60 deg
    a, b = project(hexpt(-2 * math.pi / 3 + 1e-4), cam), project(hexpt(-math.pi / 3 - 1e-4), cam); L = abs(b[0] - a[0]); yl = (a[1] + b[1]) / 2; k = ease(v / .5)
    R = L * 12742 / 14500 / 2; ex = min(a[0], b[0]) + R
    earth(arr, ex, yl + R + 70 + 500 * (1 - eout(v / .4)), R, -20 + 14 * v)
    x0 = min(a[0], b[0]); add(arr, lambda d, s: (d.line([(x0, yl), (x0 + L * k, yl)], fill=(255, 200, 120), width=12), d.line([(x0, yl - 34), (x0, yl + 34)], fill=(255, 200, 120), width=10), d.line([(x0 + L * k, yl - 34), (x0 + L * k, yl + 34)], fill=(255, 200, 120), width=10)))
    return [lambda: big(img, t, c[1], "9,000 MILES", 300, 240, AMBER), lambda: tg(img, t, c[1] + .2, "ONE SIDE VS. EARTH · TO SCALE")]

def s_eye(t, arr, img, t0):
    c = [t0, wt(4, 4) - .08, wt(4, 8) - .1]; j, v = shots(t, c)
    if j == 0:
        saturn(arr, camera(.80 * math.exp(-1.0 * v), 84, 20 * v, (0, 0, .99), 0), t, BLUE, gain=1.3, flow=2)
        return [lambda: big(img, t, wt(4, 3) - .05, "A HURRICANE", 300, 230), lambda: REC(img, t)]
    if j == 1:
        saturn(arr, camera(.115 - .012 * v, 52 + 5 * v, 40 + 14 * v, (0, 0, 1), 0, cy=900), t, BLUE, gain=1.35, flow=3)
        return [lambda: big(img, t, c[1], "THE EYE", 300, 270, AMBER), lambda: REC(img, t)]
    saturn(arr, camera(.075, 88, 60 + 8 * v, (0, 0, 1), 0), t, BLUE, gain=1.25, flow=3)
    r = .017 * 1500 / .075; 
    def ring(d, s): d.ellipse(((540 - r) * s, (960 - r) * s, (540 + r) * s, (960 + r) * s), outline=(255, 200, 120), width=max(1, int(8 * s)))
    add(arr, ring); e = r / 50; pul = 1 + .5 * abs(math.sin(v * 5))
    add(arr, lambda d, s: d.ellipse(((540 - 26 * pul) * s, (960 - 26 * pul) * s, (540 + 26 * pul) * s, (960 + 26 * pul) * s), fill=(120, 60, 20)), 14); add(arr, lambda d, s: d.ellipse((540 - e, 960 - e, 540 + e, 960 + e), fill=(255, 255, 255)))
    add(arr, lambda d, s: d.line([(552, 948), (660, 850)], fill=(255, 255, 255), width=4))
    return [lambda: big(img, t, c[2], "50x BIGGER", 300, 270, ORG), lambda: tg(img, t, c[2] + .1, "EARTH HURRICANE EYE", 806, WHITE, 610, 34), lambda: REC(img, t)]

def s_color(t, arr, img, t0):
    c = [t0, wt(5, 5) - .08, wt(5, 13) - .1, wt(5, 15) - .06]; j, v = shots(t, c)
    if j == 0:
        saturn(arr, camera(1.5 - .2 * v, 50, 40 * v, (0, 0, .93), -10), t, BLUE, gain=1.1); arr *= np.array([1.25, .55, .5], np.float32)
        return [lambda: big(img, t, wt(5, 3) - .05, "STRANGER", 300, 270, RED)]
    if j == 1:
        p = ease((v - .3) / (c[2] - c[1] - .5)); yr = 2012 + int(4 * p + .02)
        saturn(arr, camera(.95 - .03 * v, 87, 10 * v, (0, 0, .97), 0), t + v * 2, BLUE, GOLD, p, gain=1.3)
        return [lambda: big(img, t, -1, str(yr), 300, 340, tuple(int(a * (1 - p) + b * p) for a, b in zip(BLU, AMBER))), lambda: REC(img, t)]
    if j == 2:
        saturn(arr, camera(1.05 - .1 * v, 62, 0, (0, 0, .95), 0), t, BLUE, gain=1.35); return [lambda: big(img, t, c[2], "BLUE", 300, 340, BLU), lambda: REC(img, t)]
    saturn(arr, camera(1.05 - .1 * v, 62, 0, (0, 0, .95), 0), t, GOLD, gain=1.4); return [lambda: big(img, t, c[3], "GOLD", 300, 340, AMBER), lambda: REC(img, t)]

def s_q(t, arr, img, t0):
    v = t - t0; c1 = wt(6, 5) - .08
    cam = camera(.98 - .03 * v, 88, 6 * v, (0, 0, .97), 0); a = np.zeros_like(arr); saturn(a, cam, t, BLUE, gain=1.3); b = np.zeros_like(arr); saturn(b, cam, t, GOLD, gain=1.0); b *= np.array([1.2, .5, .42], np.float32)
    sp = 540 + 12 * math.sin(v * 3); arr[:] = np.where((xx < sp)[..., None], a, b); add(arr, lambda d, s: d.line([(sp * s, 0), (sp * s, H * s)], fill=(255, 255, 255), width=max(1, int(8 * s))), 18)
    return [lambda: big(img, t, t0 + .1, "WEATHER", 520, 150, BLU, x=270, mx=480), lambda: big(img, t, wt(6, 4) - .1, "WEIRDER", 520, 150, RED, x=810, mx=480), lambda: big(img, t, c1, "COMMENT ONE WORD", 280, 150)]

_a2 = {}
def s_lab(t, arr, img, t0):
    c = [t0, wt(7, 3) - .05, wt(7, 11) - .1]; j, v = shots(t, c)
    if j < 2:
        arr[:] = grad((30, 34, 40), (8, 9, 12)); top = np.zeros((1080, 1080, 3), np.float32); cam = camera(.62, 89.9, 0, (0, 0, .97), 0, W=1080, H=1080)
        saturn(top, cam, t * 2.2, GRAY, gain=1.5, rings=False, flow=2.5, light=(.2, -.2, 1), amb=.08, spin=.7)
        g = top.mean(2, keepdims=True) / 255; top = np.array([8, 40, 26], np.float32) * (1 - g) + np.array([120, 255, 170], np.float32) * g * 1.05
        q = .30 + .02 * v if j == 0 else .62 + .03 * v; cy = 830 if j == 0 else 960; R = 420 if j == 0 else 500; dep = 420 * (1 - q)
        src = np.float32([[90, 90], [990, 90], [990, 990], [90, 990]]); p = .06
        dst = np.float32([[540 - R * (1 - p), cy - R * q], [540 + R * (1 - p), cy - R * q], [540 + R * (1 + p), cy + R * q], [540 - R * (1 + p), cy + R * q]])
        def body(d):
            d.ellipse((540 - R - 60, cy + dep - R * q - 10, 540 + R + 60, cy + dep + R * q + 60), fill=(16, 18, 22, 255)); d.ellipse((540 - R - 60, cy + dep - R * q - 30, 540 + R + 60, cy + dep + R * q + 40), fill=(70, 76, 84, 255))
            for i in range(24): f = i / 24; sh = int(20 + 60 * (1 - f)); d.ellipse((540 - R, cy - R * q + dep * (1 - f), 540 + R, cy + R * q + dep * (1 - f)), fill=(int(sh * .25), int(sh * .8), int(sh * .5), 255))
        over(arr, body); mk = np.zeros((1080, 1080), np.float32); cv2.circle(mk, (540, 540), 449, 1, -1, cv2.LINE_AA); M = cv2.getPerspectiveTransform(src, dst)
        m = cv2.warpPerspective(mk, M, (W, H), flags=cv2.INTER_LINEAR)[..., None]; arr[:] = arr * (1 - m) + cv2.warpPerspective(top, M, (W, H), flags=cv2.INTER_LINEAR) * m
        add(arr, lambda d, s: d.ellipse((540 - R - 4, cy - R * q - 4, 540 + R + 4, cy + R * q + 4), outline=(190, 230, 215), width=7)); add(arr, lambda d, s: d.arc((540 - R - 4, cy + dep - R * q, 540 + R + 4, cy + dep + R * q), 0, 180, fill=(70, 110, 95), width=5))
        return [lambda: big(img, t, t0 + .1, "IN THE LAB", 290, 230) if j == 0 else big(img, t, c[1], "SPINNING WATER", 290, 200, (120, 255, 170)), lambda: REC(img, t)]
    saturn(arr, camera(1.0 - .06 * v, 80, 14 * v, (0, 0, .97), 0), t, GOLD, gain=1.3); return [lambda: big(img, t, wt(7, 13) - .1, "PHYSICS?", 300, 280, AMBER), lambda: REC(img, t)]

def s_why(t, arr, img, t0):
    c = [t0, wt(8, 6) - .06, wt(8, 10) - .08]; j, v = shots(t, c)
    if j == 0: saturn(arr, camera(2.6 - .5 * v, 40, -30 + 10 * v, (0, 0, .5), 12), t, BLUE, gain=1.3); return [lambda: big(img, t, t0 + .1, "NOT PROVEN", 300, 240), lambda: REC(img, t)]
    if j == 1: saturn(arr, camera(.45 - .06 * v, 35, 80 + 16 * v, (0, 0, .975), -8), t, BLUE, gain=1.4, flow=2); return [lambda: big(img, t, c[1], "WHY IS IT THERE?", 300, 200, AMBER), lambda: REC(img, t)]
    saturn(arr, camera(.92, 88, 0, (0, 0, .97), 80 * v), t * 3, BLUE, gain=1.3, flow=2); return [lambda: big(img, t, c[2], "IT WON'T STOP", 300, 230, RED), lambda: REC(img, t)]

def s_follow(t, arr, img, t0):
    c = [t0, wt(9, 4) - .08, wt(9, 9) - .1]; j, v = shots(t, c)
    if j == 0: saturn(arr, camera(6.2 - .5 * v, 8, 100 + 7 * v, (0, 0, 0), 20, cy=980), t, GOLD, gain=1.4); return [lambda: big(img, t, t0 + .1, "ONE REAL FIND", 330, 200)]
    if j == 1: saturn(arr, camera(3.2, -22 + 6 * v, 150 + 8 * v, (0, 0, 0), -16, light=None) if False else camera(3.4, 32 - 4 * v, 150 + 8 * v, (0, 0, .1), -16), t, GOLD, gain=1.35, light=(-.8, .5, .35)); return [lambda: big(img, t, c[1], "EVERY DAY", 330, 270, AMBER)]
    saturn(arr, camera(1.9 - .2 * v, 55, 10 * v, (0, 0, .8), 0), t, BLUE, gain=1.35); return [lambda: big(img, t, c[2], "FOLLOW", 330, 330, AMBER), lambda: REC(img, t)]

def s_loop(t, arr, img, t0):
    if t < TOTAL - LOOPCUT:
        v = t - t0; p = min(1, v / 1.5); yr = 1981 + int(45 * p); saturn(arr, camera(1.0 - .05 * v, 86, 0, (0, 0, .97), 60 * v), t * 3, BLUE, gain=1.3, flow=2)
        return [lambda: big(img, t, -1, str(yr), 300, 340, AMBER), lambda: big(img, t, t0 + .3, "STILL SPINNING", 520, 150), lambda: REC(img, t), lambda: endtext(img, t)]
    o = s_hook(t, arr, img, 0, t - TOTAL); return o[:2] + [lambda: endtext(img, t)]

SC = build([s_hook, s_voy, s_strips, s_side, s_eye, s_color, s_q, s_lab, s_why, s_follow, s_loop], None)
IMPACTS = [wt(0, 9), wt(2, 9), wt(4, 8), wt(5, 3), wt(5, 15), wt(6, 5), wt(8, 10)]
