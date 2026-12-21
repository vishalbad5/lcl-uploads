# ---------------- Ep 047 scenes: lines of holes on the Mid-Atlantic Ridge - textured seafloor + free camera (cv2 homography) ----------------
import cv2
cv2.setNumThreads(1)
WJ = json.load(open("words.json"))
def wt(i, k): return WJ[str(i)][k][0]
HL = set('punched holes bottom ocean perfect lines 2022 noaa robot 16 miles azores rows slots evenly spaced stitches piles dug strange 18 years earlier same ridge straight curve cross digger life traces what vacuumed sand clues below above comment one word bering sea shrimplike animal different real follow every day dark'.split())
REDW = {"strange", "digger", "dark"}
ORG = (255, 140, 40)
def _tex(n):
    z = np.load(n + ".npz"); a, b = z["a"], z["b"]; return [(a, cv2.GaussianBlur(a, (0, 0), 2.2)), (b, cv2.GaussianBlur(b, (0, 0), 2.2))]
TEX = {"hero": (30, _tex("hero")), "wide": (12, _tex("wide"))}
def path(x, y, a, n, bend):
    o = []
    for _ in range(n): o.append((x, y)); x += 12 * math.cos(a); y += 12 * math.sin(a); a += bend
    return o
MID = path(58, 12, math.pi / 2 + .03, 12, .004)

QX, QY = np.meshgrid(np.arange(2, W, 4, np.float32), np.arange(2, H, 4, np.float32))
class Cam:
    def __init__(s, tx, ty, D, pitch, yaw=0, roll=0, f=1500, cy=H / 2):
        th, ya, ro = map(math.radians, (pitch, yaw, roll))
        Rz = np.array([[math.cos(ya), -math.sin(ya), 0], [math.sin(ya), math.cos(ya), 0], [0, 0, 1]])
        r, d, fw = Rz @ [1, 0, 0], Rz @ [0, math.cos(th), -math.sin(th)], Rz @ [0, -math.sin(th), -math.cos(th)]
        r, d = r * math.cos(ro) + d * math.sin(ro), d * math.cos(ro) - r * math.sin(ro)
        s.R = np.stack([r, d, fw]); s.C = np.array([tx, ty, 0.0]) - D * fw; s.K = np.array([[f, 0, W / 2], [0, f, cy], [0, 0, 1.0]]); s.D = D
        s.M = s.K @ np.column_stack([s.R[:, 0], s.R[:, 1], -s.R @ s.C])
    def pt(s, x, y, z=0):
        q = s.K @ (s.R @ (np.array([x, y, z]) - s.C)); return q[0] / q[2], q[1] / q[2]
    def px(s, cm): return cm * s.K[0, 0] / s.D
def floor(arr, cam, t, tex="hero", light=0, gain=1.0, pool=(540, 980, 900), tint=(1.0, .93, .80), fog=(6, 26, 36), lam=1.0, look=None):
    sc, L = TEX[tex]; a, b = L[light]
    M = cam.M @ np.diag([1 / sc, 1 / sc, 1.0])
    # depth per pixel (quarter res)
    k = np.linalg.inv(cam.K); dx, dy = QX * k[0, 0] + k[0, 2], QY * k[1, 1] + k[1, 2]
    dz = dx * cam.R[0, 2] + dy * cam.R[1, 2] + cam.R[2, 2]
    dep = np.where(dz < -1e-3, -cam.C[2] / np.minimum(dz, -1e-3), 1e5).astype(np.float32)
    im = cv2.warpPerspective(a, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    if dep.max() > cam.D * 1.25:
        im2 = cv2.warpPerspective(b, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT).astype(np.float32)
        m = cv2.resize(np.clip((dep / cam.D - 1.1) / .6, 0, 1), (W, H))[..., None]; im = im * (1 - m) + im2 * m
    px, py, pr = pool; px += 40 * math.sin(t * .9); py += 30 * math.sin(t * 1.3)
    q = np.exp(-(((QX - px) / pr) ** 2 + ((QY - py) / (pr * 1.15)) ** 2) * 1.5) * 1.25 + .07
    x = np.maximum(dep / cam.D - .8, 0) * lam
    att = np.stack([q * np.exp(-x * 1.5) * tint[0], q * np.exp(-x * 1.15) * tint[1], q * np.exp(-x * 1.0) * tint[2]], 2) * gain
    fg = (1 - np.exp(-x * .9))[..., None] * np.array(fog, np.float32) * min(1.2, gain + .15)
    arr[:] = im * cv2.resize(att.astype(np.float32), (W, H)) * 1.12 + cv2.resize(fg.astype(np.float32), (W, H))
    snow(arr, t, .05, bright=.55 * min(1, gain))

def big(img, t, t0, text, x, y, size, col, t1=None, stroke=(0, 0, 0)):
    if t < t0 or (t1 is not None and t > t1): return
    k = 1.0 if t0 < 0 else eout((t - t0) / 0.15); sc = 1.4 - 0.4 * k
    f = font(FONT_BIG, size); b = f.getbbox(text); mx = 500 if x in (270, 810) else 990
    if b[2] > mx: f = font(FONT_BIG, int(size * mx / b[2])); b = f.getbbox(text)
    lay = Image.new("RGBA", (b[2] + 40, b[3] + 40), (0, 0, 0, 0))
    ImageDraw.Draw(lay).text((20, 10), text, font=f, fill=col + (255,), stroke_width=8, stroke_fill=stroke + (235,))
    lay = lay.resize((max(1, int(lay.width * sc)), max(1, int(lay.height * sc))))
    lay.putalpha(lay.split()[3].point(lambda v: int(v * min(1, k * 1.4))))
    img.alpha_composite(lay, (max(0, int(x - lay.width / 2)), max(0, int(y - lay.height / 2))))
def tg(img, t, t0, text, y=170, col=AMBER, x=90, size=34):
    if t < t0: return
    n = int(len(text) * min(1, (t - t0) / 0.45)); ImageDraw.Draw(img).text((x, y), text[:n], font=font(FONT_SMB, size), fill=col + (255,), stroke_width=3, stroke_fill=(0, 0, 0, 220))
REC = lambda img, t: tg(img, t, -1, "VISUAL RECREATION", 1650, (190, 190, 180), 70, 28)

def rov(arr, x, y, s, t, beam=1.0):
    """work-class robot, front three-quarter; s = scale"""
    def b(d, k):
        for sx in (-1, 1):
            d.polygon([((x + sx * 95 * s) * k, (y + 95 * s) * k), ((x + sx * 95 * s - 330 * s + sx * 60 * s) * k, (y + 1250 * s) * k), ((x + sx * 95 * s + 330 * s + sx * 60 * s) * k, (y + 1250 * s) * k)], fill=(120, 105, 70))
    fall = np.clip(1 - (yy - y) / (1250 * s), 0, 1)[..., None] ** 1.4
    arr[:] = screen(arr, glow_img(b, 34) * fall * .75 * beam)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    R_ = lambda x0, y0, x1, y1, c, r=8, o=None: d.rounded_rectangle((x + x0 * s, y + y0 * s, x + x1 * s, y + y1 * s), radius=r * s, fill=c, outline=o, width=max(1, int(3 * s)))
    d.line([(x + 20 * math.sin(t), 0), (x, y - 150 * s)], fill=(200, 150, 40), width=max(2, int(7 * s)))
    R_(-190, -150, 190, -40, (196, 120, 22), 26); R_(-190, -150, 190, -118, (240, 170, 60), 22); R_(-190, -66, 190, -40, (120, 66, 10), 14)
    R_(-176, -40, 176, 110, (20, 24, 28), 6, (84, 92, 98))
    for a in (-168, -60, 60, 160): R_(a - 7, -40, a + 7, 120, (92, 100, 106), 3)
    R_(-200, 112, 200, 128, (120, 128, 132), 6)
    for a in (-110, 110): d.ellipse((x + (a - 44) * s, y - 26 * s, x + (a + 44) * s, y + 62 * s), fill=(34, 40, 46), outline=(110, 118, 122), width=max(1, int(5 * s))); [d.line([(x + a * s, y + 18 * s), (x + (a + 38 * math.cos(t * 9 + j * 2.1)) * s, y + (18 + 38 * math.sin(t * 9 + j * 2.1)) * s)], fill=(140, 150, 155), width=max(2, int(9 * s))) for j in range(3)]
    d.ellipse((x - 34 * s, y + 10 * s, x + 34 * s, y + 78 * s), fill=(8, 12, 16), outline=(150, 160, 165), width=max(1, int(6 * s))); d.ellipse((x - 14 * s, y + 26 * s, x + 4 * s, y + 44 * s), fill=(90, 150, 190))
    d.line([(x - 120 * s, y + 90 * s), (x - 190 * s, y + 190 * s), (x - 120 * s, y + 250 * s)], fill=(150, 156, 160), width=max(2, int(15 * s))); d.ellipse((x - 204 * s, y + 176 * s, x - 176 * s, y + 204 * s), fill=(220, 130, 30))
    m = np.asarray(im, np.float32); al = m[..., 3:] / 255; arr[:] = arr * (1 - al) + m[..., :3] * al
    lamp = lambda d, k: [d.ellipse(((x + a * s - 17 * s) * k, (y + 80 * s) * k, (x + a * s + 17 * s) * k, (y + 114 * s) * k), fill=(255, 236, 190)) for a in (-140, -70, 70, 140)]
    arr[:] = screen(arr, glow_img(lamp, 40) * 2.2 * beam); arr[:] = screen(arr, sharp_img(lambda d, k: lamp(d, k)) * beam)

def water(arr, t, a=(6, 34, 50), b=(0, 4, 9)): arr[:] = grad(a, b, .8); snow(arr, t, .05, bright=.7)

def s_hook(t, arr, img, u, first=True):
    a1, a2 = wt(0, 5) - .05, wt(0, 11) - .05
    if not first or u < a1:
        floor(arr, Cam(57.5, 92 - 7 * u, 46, 40, 6 + 1.5 * u, 3), t if first else t - TOTAL, "hero", 0, 1.25, (540, 960, 760))
        return [lambda: big(img, t, -1, "WHAT", 540, 270, 250, WHITE), lambda: big(img, t, -1, "DUG THIS?", 540, 500, 250, AMBER), lambda: REC(img, t)]
    if u < a2:
        v = u - a1; floor(arr, Cam(175, 330 - 40 * v, 150, 62, -4 + 2 * v), t, "wide", 1, 1.25, (540, 1100, 900), lam=.7)
        return [lambda: big(img, t, a1, "BOTTOM OF", 540, 270, 190, WHITE), lambda: big(img, t, a1, "THE OCEAN", 540, 460, 190, WHITE), lambda: REC(img, t)]
    v = u - a2; floor(arr, Cam(165, 160, 190 - 25 * v, 8, 14 * v - 6), t, "wide", 0, 1.3, (540, 960, 850))
    return [lambda: big(img, t, a2, "PERFECT LINES", 540, 320, 190, AMBER), lambda: REC(img, t)]

def s_date(t, arr, img, t0):
    lt = t - t0; c1, c2 = wt(1, 2) - .05, wt(1, 9) - .05
    if t < c1:
        floor(arr, Cam(175, 250, 230, 70, 5 * lt), t, "wide", 0, .22 + .1 * lt, lam=.5)
        return [lambda: big(img, t, t0 + .02, "JULY", 540, 640, 250, WHITE), lambda: big(img, t, wt(1, 1), "2022", 540, 900, 330, AMBER)]
    if t < c2:
        v = t - c1; water(arr, -t * 2.5); rov(arr, 540 + 26 * math.sin(v * 1.2), 700 + 60 * v / 3, 1.25 - .06 * v, t)
        dep = int(2540 * ease(v / max(.5, wt(1, 7) - c1)))
        return [lambda: big(img, t, c1, f"{dep:,} M", 540, 300, 230, AMBER), lambda: big(img, t, wt(1, 6), "1.6 MILES DOWN", 540, 1560, 130, WHITE), lambda: REC(img, t)]
    v = t - c2; z = 1 + .10 * v
    arr[:] = grad((8, 30, 44), (3, 12, 20), 1)
    X = lambda lon: 540 + (lon + 28.6) * 88 * z; Y = lambda lat: 760 - (lat - 40.6) * 115 * z
    def m(d, k):
        for lo in range(-40, -16, 2): d.line([(X(lo), 0), (X(lo), H)], fill=(20, 52, 68), width=2)
        for la in range(28, 54, 2): d.line([(0, Y(la)), (W, Y(la))], fill=(20, 52, 68), width=2)
        rg = [(-33.5, 36), (-32, 37.4), (-30.5, 38.6), (-29.7, 39.8), (-29.3, 41), (-29.2, 42), (-28.6, 43.2), (-28.1, 44.6), (-28, 46), (-27.8, 49)]
        d.line([(X(a), Y(b_)) for a, b_ in rg], fill=(60, 120, 140), width=30, joint="curve"); d.line([(X(a), Y(b_)) for a, b_ in rg], fill=(8, 30, 40), width=8, joint="curve")
        for a, b_, r in [(-31.2, 39.45, 9), (-31.1, 39.7, 5), (-28.7, 38.58, 10), (-28.3, 38.47, 15), (-28, 38.65, 13), (-28, 39.05, 7), (-27.2, 38.72, 12), (-25.5, 37.78, 20), (-25.1, 36.97, 7)]: d.ellipse((X(a) - r * 1.5, Y(b_) - r, X(a) + r * 1.5, Y(b_) + r), fill=(205, 190, 140))
    arr[:] = np.maximum(arr * 1.5, sharp_img(m) * 1.25)
    x, y = X(-29.2), Y(41.9); pr = (v * 1.3) % 1
    arr[:] = screen(arr, glow_img(lambda d, k: d.ellipse(((x - 30) * k, (y - 30) * k, (x + 30) * k, (y + 30) * k), fill=ORG), 40) * 1.6)
    arr[:] = screen(arr, sharp_img(lambda d, k: (d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=(255, 220, 160)), d.ellipse((x - 180 * pr, y - 180 * pr, x + 180 * pr, y + 180 * pr), outline=tuple(int(c * (1 - pr)) for c in ORG), width=6))))
    return [lambda: big(img, t, c2, "NORTH OF THE AZORES", 540, 300, 130, WHITE), lambda: tg(img, t, c2 + .1, "MID-ATLANTIC RIDGE", int(y) - 190, CYAN, 600, 34), lambda: tg(img, t, c2 + .1, "APPROX. LOCATION", int(y) + 40, (200, 200, 190), 600, 28), lambda: tg(img, t, c2 + .3, "AZORES", int(Y(37.6)), (225, 205, 150), int(X(-29.4)), 34)]

def s_rows(t, arr, img, t0):
    lt = t - t0; c1, c2 = wt(2, 10) - .05, wt(2, 12) - .05
    if t < c1:
        on = ease((lt - .1) / .7) * (0.75 if .35 < lt < .45 else 1)
        floor(arr, Cam(140, 350 - 32 * lt, 125, 60, 8 - 2 * lt, 2), t, "wide", 1, .08 + 1.2 * on, (540, 1150, 800), lam=.75)
        return [lambda: big(img, t, wt(2, 3), "ROWS OF SLOTS", 540, 320, 180, WHITE), lambda: REC(img, t)]
    cam = Cam(57, 78 - 4 * (t - c1), 62 - 3 * (t - c1), 4, 90 if t < c2 else 60 + 8 * (t - c2)); floor(arr, cam, t, "hero", 0 if t < c2 else 1, 1.3, (540, 960, 760))
    if t < c2:
        def mk(d, k):
            for i, (a, b_) in enumerate(MID):
                if t < c1 + .06 * i: break
                p, q = cam.pt(a + 6, b_ - 3), cam.pt(a + 6, b_ + 3); d.line([p, q], fill=(255, 170, 60), width=7)
                for e in (p, q): d.line([(e[0], e[1] - 16), (e[0], e[1] + 16)], fill=(255, 170, 60), width=5)
        arr[:] = np.maximum(arr, sharp_img(mk))
        return [lambda: big(img, t, c1, "EVENLY SPACED", 540, 320, 190, AMBER), lambda: tg(img, t, c1 + .2, "SLOTS ABOUT 6 CM LONG (2004 SURVEY)", 1650, WHITE, 70, 30)]
    p = (t - c2) / .9; n = max(2, int(p * 12))
    pts = [cam.pt(a, b_) for a, b_ in MID][:min(12, n)]
    def th(d, k):
        for i in range(len(pts) - 1):
            x0, y0 = pts[i]; x1, y1 = pts[i + 1]; e = .27
            d.line([(x0 + (x1 - x0) * e, y0 + (y1 - y0) * e), (x1 - (x1 - x0) * e, y1 - (y1 - y0) * e)], fill=(255, 120, 30), width=26)
    m = sharp_img(th); arr[:] = np.where(m.sum(2, keepdims=True) > 0, m * (.8 + .2 * VIG), arr); arr[:] = screen(arr, cv2.GaussianBlur(m, (0, 0), 24) * .5)
    return [lambda: big(img, t, c2, "LIKE STITCHES", 540, 320, 190, ORG)]

def s_piles(t, arr, img, t0):
    lt = t - t0; c1 = wt(3, 6) - .05
    if t < c1:
        cam = Cam(55 + 1.5 * lt, 73, 30 - 2 * lt, 38, 24 + 5 * lt, -3); floor(arr, cam, t, "hero", 0, 1.35, (540, 960, 720))
        ps_ = [cam.pt(51.5, 70), cam.pt(61.5, 70)]
        dots = lambda d, k: [d.ellipse(((a - 17) * k, (b_ - 14) * k, (a + 17) * k, (b_ + 14) * k), fill=(255, 30, 30)) for a, b_ in ps_]
        g = np.clip(glow_img(dots, 22)[..., :1] / 60, 0, 1); arr[:] = arr * (1 - g * [0, .75, .75]) + g * [90, 0, 0]; m_ = sharp_img(dots); arr[:] = np.where(m_.sum(2, keepdims=True) > 0, np.array([255, 40, 30], np.float32), arr)
        return [lambda: big(img, t, t0 + .03, "TINY PILES", 540, 300, 210, WHITE), lambda: tg(img, t, t0 + .2, "RED LASER DOTS: 10 CM APART", 1650, (255, 90, 80), 70, 32)]
    v = t - c1; floor(arr, Cam(57, 50, 42 - 6 * v, 55, -30 + 6 * v, 4), t, "hero", 1, 1.3, (540, 1000, 760), lam=.8)
    return [lambda: big(img, t, wt(3, 8), "DUG OUT?", 540, 320, 240, AMBER), lambda: REC(img, t)]

def s_twist(t, arr, img, t0):
    lt = t - t0; c1, c2 = wt(4, 5) - .05, wt(4, 15) - .05
    if t < c1:
        floor(arr, Cam(58, 60, 30 - 6 * lt, 10, 40 + 12 * lt), t, "hero", 0, 1.1, (540, 960, 620), (1.25, .5, .32), (30, 6, 4))
        return [lambda: big(img, t, wt(4, 3), "STRANGE PART", 540, 330, 200, RED)]
    if t < c2:
        v = t - c1; a2 = np.zeros_like(arr); a3 = np.zeros_like(arr)
        floor(a2, Cam(165, 280 - 12 * v, 130, 45, 4, cy=520), t, "wide", 1, 1.25, (540, 560, 700)); on = t > wt(4, 11) - .05
        floor(a3, Cam(110, 150 + 12 * v, 130, 45, -5, cy=1440), t, "wide", 0, 1.35 if on else .10, (540, 1420, 700), (.75, 1.0, .72))
        g = a3.mean(2, keepdims=True); a3 = g * np.array([.72, 1.0, .74], np.float32) * (1 + .10 * np.sin(yy * 1.6)[..., None])
        arr[:] = np.where((yy < 960)[..., None], a2, a3); arr[952:968] = np.array(ORG)
        return [lambda: big(img, t, c1, "2022", 210, 230, 190, WHITE), lambda: big(img, t, wt(4, 11) - .05, "2004", 210, 1560, 190, AMBER), lambda: big(img, t, wt(4, 11), "18 YEARS EARLIER", 540, 830, 140, AMBER)]
    v = t - c2; floor(arr, Cam(170, 330 - 50 * v, 190, 66, -3 + 3 * v), t, "wide", 1, 1.25, (540, 1150, 950), lam=.55)
    return [lambda: big(img, t, c2, "SAME RIDGE", 540, 320, 230, WHITE), lambda: REC(img, t)]

def s_shapes(t, arr, img, t0):
    c1, c2 = wt(5, 3) - .05, wt(5, 5) - .05
    if t < c1: floor(arr, Cam(165, 150 - 30 * (t - t0), 95, 12, 0), t, "wide", 0, 1.3); return [lambda: big(img, t, t0 + .02, "STRAIGHT", 540, 320, 240, WHITE), lambda: REC(img, t)]
    if t < c2: v = t - c1; floor(arr, Cam(62, 150 + 14 * v, 170, 14, 34 + 8 * v), t, "wide", 1, 1.3); return [lambda: big(img, t, c1, "CURVED", 540, 320, 260, WHITE), lambda: REC(img, t)]
    v = t - c2; floor(arr, Cam(160, 238, 105 - 14 * v, 18, 30 + 18 * v), t, "wide", 0, 1.3); return [lambda: big(img, t, c2, "CROSSED", 540, 320, 260, AMBER), lambda: REC(img, t)]

def s_never(t, arr, img, t0):
    lt = t - t0; c1 = wt(6, 5) - .05
    if t < c1: floor(arr, Cam(120, 300 - 20 * lt, 140, 58, 10), t, "wide", 0, 1.1, (200 + 420 * lt, 1000, 300), lam=.5); return [lambda: big(img, t, wt(6, 1), "NO ONE", 540, 330, 270, WHITE)]
    v = t - c1; floor(arr, Cam(57, 64, 26 - 5 * v, 20, 70, 0), t, "hero", 0, 1.0, (540, 900, 420), (1.2, .55, .35), (20, 4, 2))
    return [lambda: big(img, t, c1, "NEVER SEEN", 540, 330, 250, RED)]

def s_traces(t, arr, img, t0):
    c1 = wt(7, 5) - .05
    hx, hy = MID[5]
    if t < c1: v = t - t0; floor(arr, Cam(57, 100 - 14 * v, 70, 50, -14 + 4 * v), t, "hero", 1, 1.25, (540, 1000, 800), lam=.7); return [lambda: big(img, t, wt(7, 3), "\"LIFE TRACES\"", 540, 330, 200, AMBER), lambda: tg(img, t, wt(7, 3), "SCIENTIFIC TERM: LEBENSSPUREN", 1650, WHITE, 70, 32)]
    v = t - c1; k = ease(v / 2.0); floor(arr, Cam(hx, hy, 26 * (1 - k) + 5.5, 6, 10 + 30 * k), t, "hero", 0, 1.3 - .5 * k, (540, 960, 640))
    return [lambda: big(img, t, c1, "OF WHAT?", 540, 330, 270, WHITE), lambda: REC(img, t)]

def s_vac(t, arr, img, t0):
    lt = t - t0; c1 = wt(8, 8) - .12; hx, hy = MID[6]
    cam = Cam(hx + 3, hy - 1, 34 - 2 * lt, 42, 20 + 3 * lt); floor(arr, cam, t, "hero", 0, 1.3 if t < c1 else .7, (540, 960, 740))
    x, y = cam.pt(hx, hy); k = ease(lt / .7); y -= 30 + 420 * (1 - k); x += 6 * math.sin(t * 30) + 200 * (1 - k)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); n = 70
    for i in range(n, 0, -1):
        q = i / n; cx, cy, r = x + 560 * q ** 1.5, y - 60 - 900 * q, 64 + 40 * q
        for j, c in ((1, 40), (.8, 95), (.45, 150), (.18, 190)): d.ellipse((cx - r * j - r * .15 * (1 - j), cy - r * .45 * j, cx + r * j - r * .15 * (1 - j), cy + r * .45 * j), fill=tuple(int(c * f_ * (1.0 if i % 5 else .55)) for f_ in (.95, 1.0, 1.02)) + (255,))
    d.ellipse((x - 74, y - 90, x + 74, y - 18), fill=(200, 120, 30, 255)); d.ellipse((x - 74, y - 70, x + 74, y + 2), fill=(235, 150, 50, 255)); d.ellipse((x - 54, y - 56, x + 54, y - 8), fill=(6, 8, 10, 255))
    m = np.asarray(im, np.float32); al = m[..., 3:] / 255; arr[:] = arr * (1 - al) + m[..., :3] * al * .9
    if lt > .5:
        def dust(d, kk):
            for j in range(90):
                ph = (lt * 1.5 + j * .137) % 1; an = j * 2.4; r = 300 * (1 - ph) ** 1.4 + 14; a, b_ = x + r * math.cos(an + ph * 2), y + 24 + r * .42 * math.sin(an + ph * 2) - 40 * ph; z = 3 + 7 * (j % 4) / 4
                c = int(210 * ph); d.ellipse(((a - z) * kk, (b_ - z) * kk, (a + z) * kk, (b_ + z) * kk), fill=(c, int(c * .92), int(c * .74)))
        arr[:] = screen(arr, glow_img(dust, 5, 2))
    return [lambda: big(img, t, wt(8, 3), "VACUUMED", 540, 330, 230, WHITE, t1=c1), lambda: big(img, t, c1 + .02, "NO CLUES", 540, 330, 270, RED), lambda: REC(img, t)]

SED = np.clip(1 + .16 * cv2.resize(rng.standard_normal((90, 30)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC) + .10 * rng.standard_normal((H, W)), .4, 1.6)[..., None]
def section(arr, t, x0, x1, mode, lit):
    """cut-away of the sea bed: slots seen from the side; mode 0 = digger below, 1 = feeder above"""
    gy = 880; a = np.zeros_like(arr); a[:] = grad((5, 30, 44), (4, 20, 30), 1)
    sed = np.array([112, 92, 62], np.float32) * SED * np.clip(1.15 - (yy - gy) / 900, .25, 1.2)[..., None]
    surf = gy + 10 * np.sin(xx / 60) + 5 * np.sin(xx / 19); a = np.where((yy > surf)[..., None], sed, a)
    hs = [x0 + (x1 - x0) * q for q in (.2, .5, .8)] if x1 - x0 < 700 else [x0 + (x1 - x0) * q for q in (.1, .3, .5, .7, .9)]
    def tun(d, k):
        for h_ in hs:
            d.polygon([(h_ - 34, gy - 16), (h_ + 34, gy - 16), (h_ + 22, gy + 140), (h_ - 22, gy + 140)], fill=(255, 255, 255))
        if mode == 0: d.rounded_rectangle((hs[0] - 40, gy + 120, hs[-1] + 40, gy + 205), radius=45, fill=(255, 255, 255))
    m = cv2.GaussianBlur(sharp_img(tun), (0, 0), 3) / 255; a = a * (1 - m) + m * np.array([5, 5, 6], np.float32)
    if mode == 0:
        p = hs[0] + (hs[-1] - hs[0]) * (.5 + .5 * math.sin(t * 2.2))
        def bug(d, k):
            for j in range(7): d.ellipse(((p + (j - 3) * 17 - 22) * k, (gy + 136 + 5 * math.sin(t * 14 + j)) * k, (p + (j - 3) * 17 + 22) * k, (gy + 190 + 5 * math.sin(t * 14 + j)) * k), fill=(255, 130, 50))
        a = screen(a, glow_img(bug, 22) * 1.2 + sharp_img(bug) * .5)
    else:
        j = int(t * 2.4) % len(hs); ph = (t * 2.4) % 1; tip = gy + 120 - 260 * abs(ph - .5) * 1.6
        bw = min(1.0, (x1 - x0) / 760)
        def feeder(d, k):
            c = (255, 255, 255); X = (x0 + x1) / 2 + 26 * math.sin(t); fl = 34 * math.sin(t * 3)
            d.polygon([((X + a_ * bw) * k, (b_ + (fl if abs(a_) > 300 else 0)) * k) for a_, b_ in [(-370, 610), (-250, 530), (-120, 470), (0, 450), (120, 470), (250, 530), (370, 610), (230, 612), (110, 640), (0, 655), (-110, 640), (-230, 612)]], fill=c)
            for w_, (ex, L) in enumerate([(-150, 120), (-75, 170), (75, 150), (150, 110)]):
                for q in range(14): u = q / 13; r = 11 * (1 - u) + 3; a_, b_ = X + ex * bw + 22 * math.sin(t * 3 + w_ + u * 4) * u, 620 + L * u; d.ellipse(((a_ - r) * k, (b_ - r) * k, (a_ + r) * k, (b_ + r) * k), fill=c)
            for q in range(40):
                u = q / 39; px_, py_ = X + (hs[j] - X) * ease(u) + 24 * math.sin(u * 7 + t * 5) * (1 - u), 630 + (tip - 630) * u; r = 20 * (1 - u) + 8
                d.ellipse(((px_ - r) * k, (py_ - r) * k, (px_ + r) * k, (py_ + r) * k), fill=c)
        g = sharp_img(feeder) / 255; e = np.clip(cv2.GaussianBlur(g, (0, 0), 22) - g * .8, 0, 1)
        a = a * (1 - g) + g * np.array([7, 12, 18], np.float32); a = screen(a, e * np.array([110, 235, 255], np.float32))
    mk = ((xx >= x0) & (xx < x1))[..., None]; arr[:] = np.where(mk, a * lit, arr)
def s_question(t, arr, img, t0):
    c1, c2 = wt(9, 4) - .05, wt(9, 7) - .05
    if t < c1: section(arr, t, 0, W, 0, 1.15); snow(arr, t, .04, bright=.4); return [lambda: big(img, t, wt(9, 1), "DUG FROM BELOW?", 540, 320, 170, ORG), lambda: tg(img, t, -1, "ILLUSTRATION OF TWO IDEAS", 1650, (190, 190, 180), 70, 28)]
    if t < c2: section(arr, t, 0, W, 1, 1.2); snow(arr, t, .04, bright=.4); return [lambda: big(img, t, c1, "POKED FROM ABOVE?", 540, 320, 155, CYAN), lambda: tg(img, t, -1, "ILLUSTRATION OF TWO IDEAS", 1650, (190, 190, 180), 70, 28)]
    section(arr, t, 0, 540, 0, 1.15); section(arr, t, 540, W, 1, 1.2); arr[:, 534:546] = 255
    return [lambda: big(img, t, c2, "BELOW", 270, 1560, 200, ORG), lambda: big(img, t, c2, "ABOVE", 810, 1560, 200, CYAN), lambda: big(img, t, c2, "COMMENT ONE WORD", 540, 320, 150, WHITE)]

def amphipod(arr, cx, cy, s, t):
    im = Image.new("RGB", (W, H), 0); d = ImageDraw.Draw(im); seg = []
    for i in range(12):
        u = i / 11; an = math.radians(200 - 205 * u) ; seg.append((cx + s * 250 * math.cos(an) * (1 - .15 * u), cy - s * 170 * math.sin(an) + s * 60 * u, s * (60 + 46 * math.sin(math.pi * min(1, u * 1.25 + .12))) * (1 - .45 * u)))
    for i, (x, y, r) in enumerate(seg):     # legs
        for q in range(2):
            if 1 <= i <= 9:
                w_ = 14 * math.sin(t * 9 + i * .8 + q * 1.5); fx = x + (i - 5) * 16 * s + w_; fy = y + r * .6 + 185 * s; d.line([(x, y + r * .5), (x + (i - 5) * 11 * s - 16 * s, y + r + 75 * s), (fx, fy + 30 * s)], fill=(150, 84, 50), width=max(3, int(13 * s)), joint="curve")
    hx, hy, hr = seg[0]
    for q, l in ((0, 330), (1, 220)):
        d.line([(hx - hr * .4 - l * s * v_, hy - hr * .2 - (60 + 80 * q) * s * math.sin(v_ * 2 + .1 * math.sin(t * 3)) ) for v_ in np.linspace(0, 1, 14)], fill=(200, 130, 80), width=max(3, int(9 * s)))
    for i, (x, y, r) in reversed(list(enumerate(seg))):
        for k_, c in ((1, .42), (.86, .72), (.6, 1.0), (.3, 1.22)): d.ellipse((x - r * k_, y - r * k_ - r * .12 * (1 - k_), x + r * k_, y + r * k_ - r * .3 * (1 - k_)), fill=tuple(min(255, int(v * c)) for v in (214, 128, 84)))
    d.ellipse((hx - hr * .55, hy - hr * .35, hx - hr * .15, hy + hr * .05), fill=(16, 8, 8)); d.ellipse((hx - hr * .46, hy - hr * .28, hx - hr * .34, hy - hr * .16), fill=(255, 240, 220))
    m = np.asarray(im.filter(ImageFilter.GaussianBlur(1.6)), np.float32); al = np.clip(m.sum(2, keepdims=True) / 60, 0, 1); arr[:] = arr * (1 - al) + m * al; arr[:] = screen(arr, cv2.GaussianBlur(m, (0, 0), 40) * .45)
def s_bering(t, arr, img, t0):
    lt = t - t0; c1, c2, c3 = wt(10, 4) - .05, wt(10, 12) - .05, wt(10, 16) - .05
    if t < c1: floor(arr, Cam(60, 220 - 30 * lt, 120, 55, -20), t, "wide", 1, 1.15, (540, 1050, 800), (.72, .92, 1.0), (8, 26, 48)); return [lambda: big(img, t, wt(10, 2), "BERING SEA", 540, 320, 230, CYAN), lambda: tg(img, t, wt(10, 2), "SURVEYED 2022 · ABOUT 3,500 M DEEP", 1650, WHITE, 70, 32)]
    if t < c2: v = t - c1; floor(arr, Cam(57, 80 - 8 * v, 44, 50, 30 - 5 * v), t, "hero", 0, 1.2, (540, 1000, 800), (.72, .92, 1.0), (8, 26, 48)); return [lambda: big(img, t, c1, "SIMILAR HOLES", 540, 320, 200, WHITE), lambda: REC(img, t)]
    if t < c3:
        v = t - c2; floor(arr, Cam(57, 60, 60, 60, 30 + 4 * v), t, "hero", 1, .45, (540, 1100, 800), (.72, .92, 1.0), (8, 26, 48)); amphipod(arr, 590 - 40 * v, 850 + 12 * math.sin(t * 2), 1.15 + .06 * v, t)
        return [lambda: big(img, t, c2, "SHRIMP-LIKE?", 540, 320, 230, ORG), lambda: tg(img, t, -1, "SUSPECTED AMPHIPOD · ILLUSTRATION", 1650, (200, 200, 190), 70, 30)]
    v = t - c3; a2 = np.zeros_like(arr); floor(arr, Cam(57, 70, 60, 20, 15 * v), t, "hero", 0, 1.25, (270, 960, 500), (.72, .92, 1.0)); floor(a2, Cam(165, 200, 120, 20, -12 * v), t, "wide", 1, 1.25, (810, 960, 500), (1.1, .9, .7)); arr[:] = np.where((xx < 540)[..., None], arr, a2); arr[:, 534:546] = 255
    return [lambda: big(img, t, c3, "BERING", 270, 620, 150, CYAN), lambda: big(img, t, c3, "ATLANTIC", 810, 620, 150, ORG), lambda: big(img, t, wt(10, 19), "DIFFERENT", 540, 320, 250, WHITE)]

def candle(arr, x, y, s, t):
    fl = 1 + .08 * math.sin(t * 17) + .05 * math.sin(t * 29); sw = 6 * math.sin(t * 5) * s
    arr[:] = np.maximum(arr, sharp_img(lambda d, k: (d.rounded_rectangle((x - 46 * s, y, x + 46 * s, y + 330 * s), radius=14 * s, fill=(206, 180, 140)), d.rectangle((x + 14 * s, y + 8, x + 46 * s, y + 330 * s), fill=(150, 116, 78)), d.ellipse((x - 46 * s, y - 12 * s, x + 46 * s, y + 14 * s), fill=(250, 222, 170)), d.line([(x, y), (x, y - 30 * s)], fill=(60, 40, 30), width=max(2, int(6 * s))))))
    fm = lambda c, q: (lambda d, k: d.polygon([((x + sw * v ** 2 + q * s * w_ * 34 * math.sin(math.pi * v ** .6)) * k, (y - 14 * s - 150 * s * q * fl * v) * k) for w_, vs in ((1, np.linspace(0, 1, 16)), (-1, np.linspace(1, 0, 16))) for v in vs], fill=c))
    arr[:] = screen(arr, glow_img(lambda d, k: d.ellipse(((x - 120 * s) * k, (y - 200 * s) * k, (x + 120 * s) * k, (y + 40 * s) * k), fill=(255, 130, 30)), 130) * .9 * fl)
    arr[:] = screen(arr, glow_img(fm((255, 150, 40), 1), 10, 2) * 1.3); arr[:] = screen(arr, sharp_img(fm((255, 230, 160), .66)))
def s_follow(t, arr, img, t0):
    lt = t - t0; c1, c2 = wt(11, 3) - .05, wt(11, 10) - .05
    if t < c1: floor(arr, Cam(165, 300 - 40 * lt, 120, 60, 5), t, "wide", 0, 1.1, (540, 1100, 750), lam=.7); rov(arr, 540 + 60 * math.sin(lt), 560, .62, t, .7); return [lambda: REC(img, t)]
    if t < c2:
        k = int((t - c1) / .55) % 4; v = (t - c1) % .55
        C = [Cam(57, 80, 40 - 6 * v, 42, 10), Cam(160, 238, 110, 20, 40 + 10 * v), Cam(62, 160, 150, 45, 30), Cam(57, 40, 30, 10, 80 + 10 * v)][k]
        floor(arr, C, t, ["hero", "wide", "wide", "hero"][k], k % 2, 1.2); return [lambda: big(img, t, c1, "ONE REAL FIND", 540, 290, 190, WHITE), lambda: big(img, t, wt(11, 8) - .05, "EVERY DAY", 540, 490, 220, AMBER)]
    floor(arr, Cam(57, 70, 60, 58, 8), t, "hero", 0, .4, (540, 1300, 800), (1.2, .8, .5), (16, 8, 4)); candle(arr, 540, 800, 1.15, t)
    return [lambda: big(img, t, c2, "FOLLOW", 540, 340, 300, AMBER)]

LOOPCUT = 1.75
def s_loop(t, arr, img, t0):
    u = t - TOTAL; lt = t - t0
    if u < -LOOPCUT:
        fl = .55 + .45 * math.sin(lt * 23) * (1 if lt > .8 else 0)
        floor(arr, Cam(170, 330 - 30 * lt, 160, 66, 4), t, "wide", 1, max(.1, .8 - .25 * lt) * (fl if lt > .8 else 1), (540 + 120 * math.sin(lt * 2), 1150, 520), lam=.6)
        return [lambda: big(img, t, wt(12, 1), "RIGHT NOW", 540, 330, 240, WHITE)]
    out = s_hook(t, arr, img, u, False)[:2]; a = 1 - ease((t - (TOTAL - 0.35)) / 0.3)
    def endtxt():
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); k = eout((t - TOTAL + LOOPCUT) / 0.3)
        def c(y, s, f, col):
            b = d.textbbox((0, 0), s, font=f); d.text(((W - (b[2] - b[0])) // 2, y), s, font=f, fill=col + (int(255 * k),), stroke_width=6, stroke_fill=(0, 0, 0, int(220 * k)))
        d.rounded_rectangle((40, 1380, 1040, 1650), radius=30, fill=(0, 0, 0, int(190 * k)))
        d.rectangle((530, 1420, 550, 1460), fill=(230, 215, 190, int(255 * k))); d.ellipse((533, 1396, 547, 1420), fill=(255, 190, 90, int(255 * k)))
        c(1470, "FOLLOW", font(FONT_BIG, 90), AMBER); c(1580, "NEW DECLASSIFIED CASE EVERY DAY", font(FONT_SMB, 42), WHITE)
        lay.putalpha(lay.split()[3].point(lambda v: int(v * a))); img.alpha_composite(lay)
    return out + [endtxt, lambda: REC(img, t)]

_F = [lambda t, a, i: s_hook(t, a, i, t), s_date, s_rows, s_piles, s_twist, s_shapes, s_never, s_traces, s_vac, s_question, s_bering, s_follow, s_loop]
_B = [0.0] + [ps(i) - 0.1 for i in range(1, len(_F))] + [TOTAL]
SC = [(_B[j], _B[j + 1], (_F[0] if j == 0 else (lambda f, t0: (lambda t, a, i: f(t, a, i, t0)))(_F[j], _B[j]))) for j in range(len(_F))]
IMPACTS = [wt(0, 11), wt(1, 6), wt(4, 3), wt(4, 11), wt(6, 5), wt(8, 8), wt(10, 19)]
