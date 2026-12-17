# ---------------- Ep 045 scenes: the doorway on Mars - Blender (Cycles) plates from plates.py + moving light, marine snow, ROV HUD ----------------
WJ = json.load(open("words.json"))
def wt(i, k): return WJ[str(i)][k][0]
HL = set('doorway mars 12 inches tall 2022 curiosity mount sharp photographs cut rock straight flat darkness portal tomb measured dog door cracked lines block fell crack comment one word 4 billion wind carving fallen beside second brain'.split())
REDW = {"darkness","tomb","fell","cut","brain"}
ORG = (255, 140, 40); GRN = (90, 255, 140)
def PP(pts, s):
    if isinstance(pts[0], (int, float, np.floating)): return [v * s for v in pts]
    return [(x * s, y * s) for x, y in pts]
def BB(a, b): return (min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1]))
def glow(arr, fn, col, blur=40, k=1.0):
    g = glow_img(lambda d, s: fn(d, s, (255, 255, 255)), blur)[..., :1] / 255
    arr[:] = screen(arr, g * np.array(col, np.float32) * k)
def big(img, t, t0, text, x, y, size, col, t1=None, stroke=(0, 0, 0)):
    if t < t0 or (t1 is not None and t > t1): return
    k = 1.0 if t0 < 0 else eout((t - t0) / 0.15); sc = 1.4 - 0.4 * k
    f = font(FONT_BIG, size); b = f.getbbox(text); lay = Image.new("RGBA", (b[2] + 40, b[3] + 40), (0, 0, 0, 0))
    ImageDraw.Draw(lay).text((20, 10), text, font=f, fill=col + (255,), stroke_width=8, stroke_fill=stroke + (235,))
    lay = lay.resize((int(lay.width * sc), int(lay.height * sc)))
    lay.putalpha(lay.split()[3].point(lambda v: int(v * min(1, k * 1.4))))
    img.alpha_composite(lay, (int(x - lay.width / 2), int(y - lay.height / 2)))
def tg(img, t, t0, text, y=170, col=AMBER):
    if t < t0: return
    n = int(len(text) * min(1, (t - t0) / 0.45)); ImageDraw.Draw(img).text((96, y), text[:n], font=font(FONT_SMB, 36), fill=col + (255,), stroke_width=3, stroke_fill=(0, 0, 0, 220))



_pl = {}
def plate(n):
    if n not in _pl:
        im = Image.open(f"pl_{n}.png").convert("RGB"); _pl[n] = im
    return _pl[n]
def crop(n, z, cx, cy, t):
    """z = zoom, cx/cy = centre (0-1) of the plate; slow handheld drift added, then graded"""
    im = plate(n); w, h = im.size; z = max(1.0, z)
    cx += 0.004 * math.sin(t * 0.9); cy += 0.003 * math.sin(t * 1.23 + 1)
    cw, ch = w / z, h / z; x = min(max(cx * w - cw / 2, 0), w - cw); y = min(max(cy * h - ch / 2, 0), h - ch)
    a = np.asarray(im.resize((W, H), Image.BICUBIC, box=(x, y, x + cw, y + ch)), np.float32) / 255
    l = a.mean(2, keepdims=True); a = l + (a - l) * 0.86; a = np.clip(a, 0, 1); a = a * a * (3 - 2 * a) * 0.50 + a ** 1.05 * 0.72
    sh = np.clip(1 - l * 3.2, 0, 1); a = a + sh * np.array([-0.004, 0.006, 0.018], np.float32)
    return 255 * np.clip(a, 0, 1)
def two(a, b, z, cx, cy, t, k):  # blend two light set-ups = a lamp that moves
    A = crop(a, z, cx, cy, t) / 255; B = crop(b, z, cx, cy, t) / 255
    return 255 * np.clip((1.15 * (1 - k) * A ** 2.2 + 1.15 * k * B ** 2.2), 0, 1) ** (1 / 2.2)
def lamp(t): return 0.5 + 0.5 * math.sin(t * 2 * math.pi / 4.0 - 0.9)
_gx, _gy = np.meshgrid((np.arange(W) + .5) / W, (np.arange(H) + .5) / H); _gx = _gx.astype(np.float32); _gy = _gy.astype(np.float32)
import cv2
_r = np.random.default_rng(4)
_hz = sum(cv2.resize(np.tile(_r.random((n, n)).astype(np.float32), (1, 2)), (2160, 960), interpolation=cv2.INTER_CUBIC) * w_ for n, w_ in ((4, .5), (9, .3), (20, .2)))
_hz = np.clip((_hz - 0.42) * 2.4, 0, 1); _e = np.linspace(0, 1, 200)[None]; _hz[:, :200] = _hz[:, :200] * _e + _hz[:, 1080:1280] * (1 - _e)
def sea(arr, t, b=0.45, haze=0.16):   # blowing Martian dust: haze sheets + grains
    for sp, k, yy in ((210, 1.0, 0), (430, 0.6, 300)):
        x = int(t * sp) % 1080; lay = np.roll(_hz, yy, 0)[:, x:x + 1080]
        g = cv2.resize(lay, (W, H))[..., None] * (0.35 + 0.65 * _gy[..., None]); arr[:] = screen(arr, g * np.array([200, 120, 72], np.float32) / 255 * haze * k * (255 if arr.max() > 1.5 else 1))
    snow(arr, t, speed=0.05, drift=(0.9, 0.05), bright=b, color=(235, 170, 115))
def lerp(a, b, k): return a + (b - a) * k
def hud(img, t, place="MARS", depth="SOL 3466 · 7 MAY 2022"):
    d = ImageDraw.Draw(img); f = font(FONT_SMB, 32)
    if int(t * 2) % 2 == 0: d.ellipse((92, 112, 116, 136), fill=RED + (255,))
    d.text((130, 106), "RECREATION · " + place, font=f, fill=WHITE + (230,), stroke_width=3, stroke_fill=(0, 0, 0, 200))
    if True:
        for (x, y), (dx, dy) in zip(((70, 230), (1010, 230), (70, 1690), (1010, 1690)), ((1, 1), (-1, 1), (1, -1), (-1, -1))):
            d.line((x, y, x + 60 * dx, y), fill=WHITE + (130,), width=4); d.line((x, y, x, y + 60 * dy), fill=WHITE + (130,), width=4)
        d.text((92, 1630), depth, font=f, fill=AMBER + (220,), stroke_width=3, stroke_fill=(0, 0, 0, 200))


import cv2

def pt(nx, ny, z, cx, cy):
    x = min(max(cx - .5 / z, 0), 1 - 1 / z); y = min(max(cy - .5 / z, 0), 1 - 1 / z); return ((nx - x) * z * W, (ny - y) * z * H)
def ring(img, x, y, r, k, col=AMBER):
    if k <= 0: return
    d = ImageDraw.Draw(img); rr = r * (1.6 - .6 * eout(k))
    for w_, c in ((20, (0, 0, 0, 160)), (10, col + (255,))): d.ellipse((x - rr, y - rr, x + rr, y + rr), outline=c, width=w_)
def shake(arr, t, a=8): arr[:] = np.roll(np.roll(arr, int(a * math.sin(t * 95)), 1), int(a * math.cos(t * 81)), 0)
def burst(arr, u, k=0.9):   # dust cloud kicked up
    if 0 <= u < 1.2: glow(arr, lambda d, s, c: [d.ellipse(PP((x - r * (1 + u), y - r * .6 * (1 + u), x + r * (1 + u), y + r * .6 * (1 + u)), s), fill=c) for x, y, r in ((250, 1330, 170), (560, 1400, 230), (860, 1320, 190))], (215, 130, 75), 70, k * (1 - u / 1.2))
def s_hook(t, arr, img, u):
    c, c2 = wt(0, 5) - 0.05, wt(0, 8) - 0.05
    if u < c: arr[:] = two("herob", "heroa", 1.12 + 0.07 * u, 0.5, 0.50, u, 0.25 + 0.2 * u)
    elif u < c2: arr[:] = crop("close", 1.05 + 0.10 * (u - c), 0.48, 0.45, u)
    else: arr[:] = crop("wide", 1.45 + 0.25 * (u - c2), 0.60, 0.75, u)
    sea(arr, u + 10)
    def rg():
        if u >= c2: z = 1.45 + 0.25 * (u - c2); x, y = pt(*DOORW, z, 0.60, 0.75); ring(img, x, y, 115, (u - c2) / 0.3)
    return [lambda: hud(img, u + 10), rg, lambda: big(img, t, -1, "DOOR ON MARS?", 540, 320, 162, AMBER, t1=c if u >= 0 else None), lambda: big(img, t, c2, "12 INCHES TALL", 540, 320, 170, WHITE) if u >= c2 else None]
DOORW = (0.628, 0.616)
def s_rover(t, arr, img, t0):
    lt = t - t0; a, b = wt(1, 2) - .05, wt(1, 6) - .1
    if t < a: arr[:] = crop("planet", 1.0 + 0.25 * lt, 0.5, 0.5, t); snow(arr, t, speed=0.02, drift=(0.02, 0), bright=0.3, color=(220, 220, 230))
    elif t < b: arr[:] = crop("rovr", 1.05 + 0.08 * (t - a), 0.52, 0.5, t); sea(arr, t, .7)
    else: arr[:] = crop("head", 1.25 - 0.10 * (t - b), 0.55 - 0.02 * (t - b), 0.5, t); sea(arr, t, .7)
    return [lambda: hud(img, t), lambda: big(img, t, t0 + .1, "MAY 2022", 540, 330, 230, WHITE, t1=a), lambda: big(img, t, wt(1, 3), "CURIOSITY", 540, 330, 230, AMBER, t1=b), lambda: big(img, t, wt(1, 7), "MOUNT SHARP", 540, 330, 190, WHITE)]
def s_cliff(t, arr, img, t0):
    lt = t - t0; a, b = wt(2, 4) - .05, wt(2, 6) - .05
    if t < a: arr[:] = crop("mids", 1.0 + 0.05 * lt, 0.5, 0.5, t); f = math.exp(-max(0, t - wt(2, 1)) * 7) if t > wt(2, 1) else 0; arr[:] = arr + 230 * f
    elif t < b: arr[:] = crop("mids", 1.5 + 0.9 * ease((t - a) / max(.3, b - a)), 0.5, 0.66, t)
    else: arr[:] = crop("herob", 1.18 + 0.08 * (t - b), 0.5, 0.50, t)
    sea(arr, t, .7)
    def vf():
        if t < a:
            d = ImageDraw.Draw(img); k = 1 - ease(lt / 1.2); m = 120 + 200 * k; d.rectangle((m, m + 320, W - m, H - m - 420), outline=WHITE + (200,), width=5)
    return [lambda: hud(img, t), vf, lambda: big(img, t, wt(2, 5), "AND THERE...", 540, 330, 190, WHITE, t1=b), lambda: big(img, t, b, "CUT INTO THE ROCK", 540, 330, 145, AMBER)]
DH = [(.154, .338), (.77, .33), (.87, .66), (.185, .70)]
def lines(img, pts, k, z, cx, cy, col=AMBER, closed=True):
    P = [pt(x, y, z, cx, cy) for x, y in pts]; d = ImageDraw.Draw(img); segs = list(zip(P, P[1:] + P[:1] if closed else P[1:])); n = len(segs)
    for i, (p, q) in enumerate(segs):
        u = min(1, max(0, k * n - i))
        if u > 0:
            e = (p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u)
            for w_, c in ((18, (0, 0, 0, 170)), (9, col + (255,))): d.line((p, e), fill=c, width=w_)
def s_shape(t, arr, img, t0):
    lt = t - t0; a, b = wt(3, 2) - .05, wt(3, 5) - .05
    if t < b: z = 1.02 + 0.04 * lt; arr[:] = crop("herob" if t < a else "heroa", z, 0.5, 0.5, t)
    else: z = 1; arr[:] = crop("close", 1.2 + 0.55 * (t - b), 0.30, 0.45, t) * max(.35, 1 - .35 * (t - b))
    sea(arr, t, .6)
    def ln():
        if t < a: lines(img, [DH[3], DH[0]], (lt - .1) / .4, z, .5, .5, closed=False); lines(img, [DH[2], DH[1]], (lt - .1) / .4, z, .5, .5, closed=False)
        elif t < b: lines(img, [DH[0], DH[1]], (t - a) / .35, z, .5, .5, RED, closed=False)
    return [lambda: hud(img, t), ln, lambda: big(img, t, t0 + .1, "STRAIGHT SIDES", 540, 330, 165, WHITE, t1=a), lambda: big(img, t, a, "FLAT TOP", 540, 330, 230, AMBER, t1=b), lambda: big(img, t, b, "DARKNESS", 540, 330, 230, RED)]
def s_portal(t, arr, img, t0):
    lt = t - t0; a, b = wt(4, 4) - .05, wt(4, 6) - .05
    if t < a: arr[:] = crop("inner", 1.02 + 0.10 * lt, 0.5, 0.5, t); sea(arr, t, .7)
    elif t < b: arr[:] = crop("portal", 1.05 + 0.12 * (t - a), 0.5, 0.5, t) * (1 + .12 * math.sin(t * 17) * math.sin(t * 5)); sea(arr, t, .9, .10)
    else: arr[:] = crop("portal", 1.7 + 0.2 * (t - b), 0.45, 0.5, t) * max(.12, 1 - .75 * (t - b)) * np.array([.75, .95, 1.25], np.float32); sea(arr, t, .9, .10)
    return [lambda: hud(img, t), lambda: big(img, t, t0 + .1, "THE INTERNET:", 540, 330, 180, WHITE, t1=a), lambda: big(img, t, wt(4, 5), "PORTAL?", 540, 330, 270, AMBER, t1=b), lambda: big(img, t, wt(4, 8), "TOMB?", 540, 330, 290, RED), lambda: tg(img, t, t0, "ONLINE CLAIMS · NO EVIDENCE", 170, WHITE)]
def s_measure(t, arr, img, t0):
    lt = t - t0; a, b = wt(5, 4) - .05, wt(5, 7) - .05
    if t < a: arr[:] = crop("wide", 1.42 + 0.10 * lt, 0.58, 0.75, t); sea(arr, t, .6)
    elif t < b: arr[:] = crop("herob", 1.0 + .03 * (t - a), 0.5, 0.5, t); sea(arr, t, .6)
    else: arr[:] = crop("dog", 1.0 + 0.16 * (t - b), 0.5, 0.64, t) * 1.25
    def ms():
        if t < a: z = 1.42 + 0.10 * lt; x, y = pt(*DOORW, z, .58, .75); ring(img, x, y, 110, (lt - .3) / .3)
        elif t < b:
            z = 1.0 + .03 * (t - a); k = eout((t - a) / .45); d = ImageDraw.Draw(img); x0, y0 = pt(.10, .70, z, .5, .5); x1, y1 = pt(.10, .338, z, .5, .5); y1 = y0 + (y1 - y0) * k
            for w_, c in ((20, (0, 0, 0, 200)), (10, AMBER + (255,))):
                d.line((x0, y0, x1, y1), fill=c, width=w_); d.line((x0 - 35, y0, x0 + 35, y0), fill=c, width=w_); d.line((x1 - 35, y1, x1 + 35, y1), fill=c, width=w_)
    return [lambda: hud(img, t) if t < b else None, ms, lambda: big(img, t, wt(5, 2), "MEASURED", 540, 330, 230, WHITE, t1=a), lambda: big(img, t, a, "12 INCHES", 540, 330, 250, AMBER, t1=b), lambda: big(img, t, wt(5, 12), "DOG DOOR", 540, 330, 240, AMBER)]
BK = [(.175, .31), (.75, .326), (.81, .616), (.237, .642)]
def s_block(t, arr, img, t0):
    lt = t - t0; a, b, c, e = wt(6, 3) - .05, wt(6, 8) - .05, wt(6, 11) - .05, wt(6, 12) + .02
    if t < a: arr[:] = crop("strata", 1.05 + 0.08 * lt, 0.5, 0.5, t)
    elif t < c: arr[:] = crop("blk0", 1.02 + (0.10 * (t - a) if t < b else .25 + .1 * (t - b)), 0.5, 0.48, t)
    elif t < e: arr[:] = crop("blk1", 1.2, 0.5, 0.48, t)
    else: arr[:] = crop("blk2", 1.02 + .05 * (t - e), 0.5, 0.52, t)
    if b < t < e: shake(arr, t, 5 + 6 * (t - b))
    if t >= e: shake(arr, t, max(0, 22 * (1 - (t - e) / .5)))
    burst(arr, t - e); sea(arr, t, .7)
    return [lambda: hud(img, t), lambda: lines(img, BK, (t - wt(6, 4)) / .9, 1.02 + 0.10 * (t - a), .5, .48, AMBER) if wt(6, 4) < t < b else None, lambda: big(img, t, t0 + .1, "GEOLOGISTS:", 540, 330, 200, WHITE, t1=a), lambda: big(img, t, wt(6, 4), "IT CRACKED", 540, 330, 215, AMBER, t1=b), lambda: big(img, t, wt(6, 9), "ONE BLOCK", 540, 330, 220, WHITE, t1=e), lambda: big(img, t, e, "FELL OUT", 540, 330, 250, RED)]
def s_question(t, arr, img, t0):
    lt = t - t0; c2 = t >= wt(7, 3) - .05
    if not c2: A = crop("blk0", 1.1 + .06 * lt, .5, .5, t); B = crop("portal", 1.1 + .06 * lt, .5, .5, t) * 1.15; arr[:, :W // 2] = A[:, :W // 2] * np.array([.8, .95, 1.15], np.float32); arr[:, W // 2:] = B[:, W // 2:]
    else: A = crop("herob", 1.1 + .05 * lt, .5, .5, t); arr[:] = A; arr[:, :W // 2] *= np.array([.6, .85, 1.15], np.float32); arr[:, W // 2:] *= np.array([1.25, .85, .6], np.float32)
    sea(arr, t); arr[:, W // 2 - 4:W // 2 + 4] = 235
    return [lambda: hud(img, t), lambda: big(img, t, wt(7, 0), "CRACK", 270, 420, 190, CYAN), lambda: big(img, t, wt(7, 2), "DOORWAY", 808, 420, 150, AMBER), lambda: big(img, t, wt(7, 3), "COMMENT ONE WORD", 540, 1500, 115, WHITE)]
def s_old(t, arr, img, t0):
    lt = t - t0; a, b, c = wt(8, 4) - .05, wt(8, 8) - .05, wt(8, 11) + .1
    if t < a: arr[:] = crop("strata", 1.5 - .1 * lt, 0.6, 0.35 + .08 * lt, t); sea(arr, t, .6)
    elif t < b: arr[:] = crop("strata", 1.05 + .05 * (t - a), 0.5, 0.6, t); sea(arr, t, .6)
    elif t < c: arr[:] = crop("mids", 1.05 + .08 * (t - b), 0.5, 0.5, t); sea(arr, t * 3, 1.0, .42)
    else: arr[:] = crop("close", 1.45 - .1 * (t - c), 0.62, 0.42, t); sea(arr, t * 3, 1.0, .40)
    n = 4 * ease((t - a) / .7)
    return [lambda: hud(img, t), lambda: big(img, t, wt(8, 1), "THE LAYERS", 540, 330, 220, WHITE, t1=a), lambda: big(img, t, a, f"~{n:.1f} BILLION", 540, 330, 205, AMBER, t1=b), lambda: tg(img, t, a + .2, "YEARS OLD (ESTIMATE)", 460, WHITE) if t < b else None, lambda: big(img, t, b, "WIND", 540, 330, 290, WHITE, t1=c), lambda: big(img, t, c, "STILL CARVING", 540, 330, 180, AMBER)]
def s_rock(t, arr, img, t0):
    lt = t - t0; a = wt(9, 4) - .05
    if t < a: arr[:] = crop("fallen", 1.7 - .05 * lt, 0.78, 0.60, t)
    else: arr[:] = crop("fallen", 1.02 + .06 * (t - a), 0.5, 0.5, t)
    sea(arr, t, .6)
    def rg():
        if t >= a: z = 1.02 + .06 * (t - a); x, y = pt(.74, .60, z, .5, .5); ring(img, x, y, 250, (t - a) / .35)
    return [lambda: hud(img, t), rg, lambda: big(img, t, wt(9, 2), "FALLEN ROCK", 540, 330, 200, WHITE, t1=a), lambda: big(img, t, a, "RIGHT BESIDE IT", 540, 330, 165, AMBER)]
LOOPCUT = 1.6
def s_loop(t, arr, img, t0):
    u = t - TOTAL
    if t < TOTAL - LOOPCUT:
        l2 = t - t0; a = wt(10, 5) - .05; b = wt(10, 8) - .05
        if t < a: arr[:] = crop("wide", 1.45 + .22 * l2, 0.60, 0.75, t); sea(arr, t, .6)
        elif t < b: arr[:] = crop("close", 1.0 + .15 * (t - a), 0.45, 0.5, t); arr[:] = arr + 220 * math.exp(-(t - a) * 8); sea(arr, t, .6)
        else: arr[:] = crop("portal", 1.0 + .10 * (t - b), 0.5, 0.5, t) * (.8 + .2 * math.sin(t * 13)); sea(arr, t, .8, .1)
        return [lambda: hud(img, t), lambda: big(img, t, wt(10, 1), "LOOK AGAIN", 540, 330, 220, WHITE, t1=a), lambda: big(img, t, wt(10, 6), "ONE SECOND", 540, 330, 220, AMBER, t1=b), lambda: big(img, t, wt(10, 10), "YOUR BRAIN:", 540, 330, 220, RED)]
    out = s_hook(t, arr, img, u); a = 1 - ease((t - (TOTAL - 0.35)) / 0.3)
    def endtxt():
        if t < TOTAL - 2.15: return
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); k = eout((t - TOTAL + 2.15) / 0.3)
        def c(y, s, f, col):
            b = d.textbbox((0, 0), s, font=f); d.text(((W - (b[2] - b[0])) // 2, y), s, font=f, fill=col + (int(255 * k),), stroke_width=6, stroke_fill=(0, 0, 0, int(220 * k)))
        d.rounded_rectangle((40, 1560, 1040, 1830), radius=30, fill=(0, 0, 0, int(190 * k)))
        d.rectangle((530, 1600, 550, 1640), fill=(230, 215, 190, int(255 * k))); d.ellipse((533, 1576, 547, 1600), fill=(255, 190, 90, int(255 * k)))
        c(1650, "FOLLOW", font(FONT_BIG, 90), AMBER)
        c(1760, "NEW DECLASSIFIED CASE EVERY DAY", font(FONT_SMB, 42), WHITE)
        lay.putalpha(lay.split()[3].point(lambda v: int(v * a))); img.alpha_composite(lay)
    return out + [endtxt]
def ZOOM(t, a, b, lt, si): return 1.0
_F = [lambda t, a, i: s_hook(t, a, i, t), s_rover, s_cliff, s_shape, s_portal, s_measure, s_block, s_question, s_old, s_rock, s_loop]
_B = [0.0] + [ps(i) - 0.12 for i in range(1, len(_F))] + [TOTAL]
SC = [(_B[j], _B[j + 1], (_F[0] if j == 0 else (lambda f, t0: (lambda t, a, i: f(t, a, i, t0)))(_F[j], _B[j]))) for j in range(len(_F))]
IMPACTS = [wt(0, 8), wt(2, 6), wt(3, 5), wt(4, 8), wt(5, 4), wt(6, 12), wt(9, 4)]
