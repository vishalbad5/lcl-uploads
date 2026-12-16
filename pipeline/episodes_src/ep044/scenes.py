# ---------------- Ep 044 scenes: the bigfin squid - Blender (Cycles) plates from plates.py + moving light, marine snow, ROV HUD ----------------
WJ = json.load(open("words.json"))
def wt(i, k): return WJ[str(i)][k][0]
HL = set('elbows filmed 1.5 miles 2007 oil robot drifts hangs 10 arms bent special effect bigfin squid 20 feet drags stuck hunter trap comment one word 2021 4 deepest no adult caught look closely'.split())
REDW = {"elbows","no","caught","stuck","hangs","closely"}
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
    """z = zoom, cx/cy = centre (0-1) of the plate; slow underwater sway added"""
    im = plate(n); w, h = im.size; z = max(1.0, z)
    cx += 0.004 * math.sin(t * 0.9); cy += 0.003 * math.sin(t * 1.23 + 1)
    cw, ch = w / z, h / z; x = min(max(cx * w - cw / 2, 0), w - cw); y = min(max(cy * h - ch / 2, 0), h - ch)
    return np.asarray(im.resize((W, H), Image.BICUBIC, box=(x, y, x + cw, y + ch)), np.float32)
def two(a, b, z, cx, cy, t, k):  # blend two light set-ups = a lamp that moves
    A = crop(a, z, cx, cy, t) / 255; B = crop(b, z, cx, cy, t) / 255
    return 255 * np.clip((1.15 * (1 - k) * A ** 2.2 + 1.15 * k * B ** 2.2), 0, 1) ** (1 / 2.2)
def lamp(t): return 0.5 + 0.5 * math.sin(t * 2 * math.pi / 4.0 - 0.9)
def sea(arr, t, b=0.45):
    snow(arr, t, speed=0.10, drift=(0.06, 0.02), bright=b, color=(200, 220, 225))
    arr *= 1 + 0.02 * math.sin(t * 31) + 0.015 * math.sin(t * 13)
def lerp(a, b, k): return a + (b - a) * k
def hud(img, t, place="GULF OF MEXICO", depth="~2,400 M"):
    d = ImageDraw.Draw(img); f = font(FONT_SMB, 32)
    if int(t * 2) % 2 == 0: d.ellipse((92, 112, 116, 136), fill=RED + (255,))
    d.text((130, 106), "RECREATION · " + place, font=f, fill=WHITE + (230,), stroke_width=3, stroke_fill=(0, 0, 0, 200))
    if True:
        for (x, y), (dx, dy) in zip(((70, 230), (1010, 230), (70, 1690), (1010, 1690)), ((1, 1), (-1, 1), (1, -1), (-1, -1))):
            d.line((x, y, x + 60 * dx, y), fill=WHITE + (130,), width=4); d.line((x, y, x, y + 60 * dy), fill=WHITE + (130,), width=4)
        d.text((92, 1630), "DEPTH " + depth, font=f, fill=CYAN + (220,), stroke_width=3, stroke_fill=(0, 0, 0, 200))


import cv2
_gx, _gy = np.meshgrid((np.arange(W) + .5) / W, (np.arange(H) + .5) / H); _gx = _gx.astype(np.float32); _gy = _gy.astype(np.float32)
def sway(arr, t, y0=0.5, amp=0.022, fl=0.010, cx=0.5):
    """underwater motion: arms below y0 sway in a travelling wave, fins above y0 flap"""
    d = np.clip((_gy - y0) / 0.45, 0, 1.2)
    dx = amp * d * np.sin(_gy * 7.0 - t * 2.1 + _gx * 2.2) + 0.004 * np.sin(t * 1.3)
    up = np.clip((y0 - _gy) / 0.25, 0, 1); dy = fl * up * np.abs(_gx - cx) * 4 * np.sin(t * 4.2) + 0.004 * np.sin(t * 1.7)
    arr[:] = cv2.remap(arr, ((_gx + dx) * W - .5).astype(np.float32), ((_gy + dy) * H - .5).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def beam(arr, t, k=0.22):  # robot light cone from the top corner
    glow(arr, lambda d, s, c: d.polygon(PP([(-200, -100), (260, -100), (1250 + 40 * math.sin(t), 1500), (260 + 60 * math.sin(t * .8), 2000)], s), fill=c), (120, 190, 215), 130, k)
def hook_bg(arr, t, u):
    if u < 1.7: arr[:] = two("heroa", "herob", 1.30 + 0.05 * u, 0.5, 0.40, u, lamp(u)); sway(arr, u, 0.48)
    else: arr[:] = crop("elbow", 1.05 + 0.10 * (u - 1.7), 0.55, 0.45, u); sway(arr, u, 0.55, 0.015, 0.004)
    sea(arr, u + 10)
def s_hook(t, arr, img, u):
    hook_bg(arr, t, u)
    return [lambda: hud(img, u + 10), lambda: big(img, t, -1, "IT HAS ELBOWS", 540, 320, 182, AMBER, t1=1.7 if u >= 0 else None), lambda: big(img, t, 1.7, "FILMED", 540, 300, 230, WHITE) if u >= 1.7 else None, lambda: big(img, t, wt(0, 8), "1.5 MILES DOWN", 540, 520, 160, AMBER) if u >= 1.7 else None]
def s_robot(t, arr, img, t0):
    lt = t - t0; c = wt(1, 2) - 0.05; c2 = wt(1, 6) - 0.15
    if t < c:
        beam(arr, t, 0.35); sea(arr, t * 1.5, 1.0)
    elif t < c2: arr[:] = crop("rovo", 1.05 + 0.08 * (t - c), 0.5, 0.48, t); glow(arr, lambda d, s, c_: d.ellipse(PP((200, 700, 880, 1250), s), fill=c_), (255, 235, 190), 150, 0.16 + 0.03 * math.sin(t * 9)); sea(arr, t, 0.7)
    else: arr[:] = crop("rovo", 1.75 + 0.1 * (t - c2), 0.5, 0.47, t); sea(arr, t, 0.9)
    return [lambda: hud(img, t), lambda: big(img, t, t0 + 0.1, "NOVEMBER 2007", 540, 370, 158, WHITE, t1=c), lambda: big(img, t, c, "OIL ROBOT", 540, 370, 215, AMBER, t1=c2), lambda: big(img, t, c2, "OFF TEXAS", 540, 370, 215, WHITE)]
def s_drift(t, arr, img, t0):
    lt = t - t0; c = wt(2, 5) - 0.05
    if t < c:
        k = eout(lt / 1.7); im = plate("full"); arr[:] = crop("full", 1.0, 0.5, 0.5, t); sway(arr, t, 0.22, 0.03)
        M = np.float32([[1.25, 0, 900 * (1 - k) - 135], [0, 1.25, -60]]); arr[:] = cv2.warpAffine(arr, M, (W, H), borderMode=cv2.BORDER_REPLICATE) * (0.35 + 0.75 * k); beam(arr, t, 0.16)
    else: arr[:] = crop("rov", 1.1 + 0.06 * (t - c), 0.5, 0.45, t); sway(arr, t, 0.5); glow(arr, lambda d, s, c_: d.ellipse(PP((330, 820, 830, 1200), s), fill=c_), (255, 235, 190), 130, 0.22 + 0.03 * math.sin(t * 9))
    sea(arr, t, 0.8)
    return [lambda: hud(img, t), lambda: big(img, t, wt(2, 1), "THEN... THIS", 540, 1000, 190, WHITE, t1=c), lambda: big(img, t, wt(2, 7), "JUST HANGS THERE", 540, 330, 150, RED)]
def s_arms(t, arr, img, t0):
    lt = t - t0; c = wt(3, 3) - 0.05
    if t < c:
        arr[:] = crop("under", 1.15 + 0.1 * lt, 0.5, 0.5, t); arr[:] = cv2.warpAffine(arr, cv2.getRotationMatrix2D((W / 2, H / 2), -8 + 9 * lt, 1.22), (W, H), borderMode=cv2.BORDER_REPLICATE)
    else: arr[:] = crop("elbow", 1.5 + 0.10 * (t - c), 0.72, 0.42, t); sway(arr, t, 0.55, 0.018, 0.0)
    sea(arr, t, 0.6)
    return [lambda: hud(img, t), lambda: big(img, t, wt(3, 0), "10 ARMS", 540, 340, 240, AMBER, t1=c), lambda: big(img, t, c, "ALL BENT", 540, 340, 230, RED)]
def s_real(t, arr, img, t0):
    lt = t - t0; c = wt(4, 6) - 0.05
    if t < c: arr[:] = crop("eye", 1.05 + 0.10 * lt, 0.5, 0.5, t); sway(arr, t, 0.62, 0.012, 0.005)
    else:
        arr[:] = two("heroa", "herob", 1.05 + 0.10 * (t - c), 0.5, 0.45, t, lamp(t)); sway(arr, t, 0.48)
        if int(t * 12) % 9 == 0: arr[:] = np.roll(arr, 18, 1) * np.array([1.2, 0.9, 0.9], np.float32)
    sea(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(4, 1), "A SCIENTIST SAID:", 540, 330, 150, WHITE, t1=c), lambda: big(img, t, wt(4, 8), "NO SPECIAL EFFECT", 540, 330, 148, RED)]
def s_size(t, arr, img, t0):
    lt = t - t0; c = wt(5, 3) - 0.05
    if t < c: arr[:] = crop("eye", 1.5 - 0.06 * lt, 0.5, 0.40, t); sway(arr, t, 0.75, 0.0, 0.008)
    else: arr[:] = crop("full", 1.12 - 0.04 * (t - c), 0.5, 0.48, t); sway(arr, t, 0.24, 0.022)
    sea(arr, t, 0.6)
    def rule():
        if t < c: return
        k = eout((t - c) / 0.9); d = ImageDraw.Draw(img); x = 850; y0 = 175; y1 = 175 + 1480 * k
        for w_, col in ((16, (0, 0, 0, 200)), (8, AMBER + (255,))):
            d.line((x, y0, x, y1), fill=col, width=w_); d.line((x - 40, y0, x + 40, y0), fill=col, width=w_); d.line((x - 40, y1, x + 40, y1), fill=col, width=w_)
    return [lambda: hud(img, t), rule, lambda: big(img, t, wt(5, 1), "BIGFIN SQUID", 540, 330, 190, AMBER, t1=c), lambda: big(img, t, wt(5, 6), "20+ FEET", 540, 1000, 220, WHITE)]
def s_drag(t, arr, img, t0):
    lt = t - t0; c = wt(6, 5) - 0.05; c2 = wt(6, 9) - 0.1
    if t < c: arr[:] = crop("under", 1.6 - 0.10 * lt, 0.5, 0.5, t); sway(arr, t, 0.0, 0.008, 0)
    elif t < c2: arr[:] = crop("drag", 1.05 + 0.06 * (t - c), 0.45 + 0.02 * (t - c), 0.45, t)
    else: arr[:] = crop("drag", 1.9 + 0.08 * (t - c2), 0.42 + 0.05 * (t - c2), 0.66, t)
    sea(arr, t, 0.7)
    return [lambda: hud(img, t), lambda: big(img, t, wt(6, 2), "WHY?", 540, 330, 250, WHITE, t1=c), lambda: big(img, t, wt(6, 7), "DRAGS THEM?", 540, 330, 190, AMBER), lambda: tg(img, t, c, "THEORY 1 · UNPROVEN", 170, WHITE)]
def s_stick(t, arr, img, t0):
    lt = t - t0; c = wt(7, 5) - 0.05
    if t < c: arr[:] = crop("full", 1.5 + 0.06 * lt, 0.5, 0.30 + 0.06 * lt, t); sway(arr, t, 0.22, 0.025)
    else: arr[:] = crop("stick", 1.02 + 0.14 * (t - c), 0.55, 0.5, t); sway(arr, t * 1.5, 0.1, 0.012, 0)
    sea(arr, t, 0.8)
    return [lambda: hud(img, t), lambda: big(img, t, wt(7, 4), "JUST WAITS?", 540, 330, 200, WHITE, t1=c), lambda: big(img, t, wt(7, 8), "STUCK", 540, 330, 260, RED), lambda: tg(img, t, t0 + 0.1, "THEORY 2 · UNPROVEN", 170, WHITE)]
def s_question(t, arr, img, t0):
    lt = t - t0; c2 = t >= wt(8, 3) - 0.05
    if not c2: arr[:] = two("heroa", "herob", 1.15 + 0.06 * lt, 0.5, 0.44, t, 0.5); sway(arr, t, 0.48)
    else: arr[:] = crop("eye", 1.1 + 0.08 * lt, 0.5, 0.5, t); sway(arr, t, 0.62, 0.012, 0.005)
    arr[:, :W // 2] *= np.array([1.2, 0.65, 0.5], np.float32); arr[:, W // 2:] *= np.array([0.5, 0.95, 1.2], np.float32); arr[:, W // 2 - 4:W // 2 + 4] = 235
    sea(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(8, 0), "HUNTER", 275, 420, 175, AMBER), lambda: big(img, t, wt(8, 2), "TRAP", 805, 420, 200, CYAN), lambda: big(img, t, wt(8, 3), "COMMENT ONE WORD", 540, 1500, 115, WHITE)]
def s_deep(t, arr, img, t0):
    lt = t - t0; a_, b_ = wt(9, 6) - 0.1, wt(9, 11) - 0.05
    if t < a_: arr[:] = crop("young", 1.0 + 0.06 * lt, 0.5, 0.5, t)
    elif t < b_: beam(arr, t, 0.30); sea(arr, t * 3, 1.0)
    else: arr[:] = crop("young", 1.95 + 0.07 * (t - b_), 0.52, 0.42, t)
    sea(arr, t, 0.7); k = ease((t - a_) / 1.5); dep = 6212 * k if t > a_ else 0
    return [lambda: hud(img, t, "PHILIPPINE TRENCH", "6,212 M"), lambda: big(img, t, wt(9, 1), "FILMED 2021", 540, 330, 200, WHITE, t1=a_), lambda: big(img, t, a_, f"{int(dep):,} M", 540, 620, 270, AMBER, t1=b_), lambda: big(img, t, wt(9, 12), "DEEPEST SQUID", 540, 330, 185, AMBER), lambda: tg(img, t, b_ + .1, "6,212 M · 20,381 FT", 440, WHITE)]
def s_never(t, arr, img, t0):
    lt = t - t0; c = wt(10, 4) - 0.1
    if t < c: arr[:] = crop("full", 1.9 + 0.05 * lt, 0.5, 0.22, t); sway(arr, t, 0.38, 0.02)
    else:
        l2 = t - c; arr[:] = crop("heroa", 1.1 - 0.02 * l2, 0.5, 0.45 + 0.05 * l2, t) * max(0.10, 1 - l2 * 0.75); sway(arr, t, 0.48, 0.03); beam(arr, t, 0.12)
    sea(arr, t, 0.8)
    return [lambda: hud(img, t), lambda: big(img, t, wt(10, 1), "NO ADULT", 540, 330, 220, WHITE, t1=c), lambda: big(img, t, c, "EVER CAUGHT", 540, 330, 200, RED)]
LOOPCUT = 1.6
def s_loop(t, arr, img, t0):
    u = t - TOTAL
    if t < TOTAL - LOOPCUT:
        l2 = t - t0; arr[:] = crop("full", 1.0 + 0.25 * l2, 0.5, 0.42 - 0.04 * l2, t) * (0.12 + 0.30 * l2 * (0.6 if int(t * 13) % 8 == 0 else 1)); sway(arr, t, 0.24, 0.03); beam(arr, t, 0.22); sea(arr, t, 0.9)
        return [lambda: hud(img, t)]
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
_F = [lambda t, a, i: s_hook(t, a, i, t), s_robot, s_drift, s_arms, s_real, s_size, s_drag, s_stick, s_question, s_deep, s_never, s_loop]
_B = [0.0] + [ps(i) - 0.12 for i in range(1, len(_F))] + [TOTAL]
SC = [(_B[j], _B[j + 1], (_F[0] if j == 0 else (lambda f, t0: (lambda t, a, i: f(t, a, i, t0)))(_F[j], _B[j]))) for j in range(len(_F))]
IMPACTS = [wt(0, 8), wt(2, 7), wt(3, 3), wt(4, 8), wt(5, 6), wt(7, 8), wt(10, 4)]
