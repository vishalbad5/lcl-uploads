# ---------------- Ep 028 scenes: Mike the Headless Chicken - 1940s sideshow poster (cream paper, black ink, red + mustard, spotlight, sunburst) ----------------
WJ = json.load(open("words.json"))
def wt(i, k): return WJ[str(i)][k][0]
HL = set("chicken head 18 months fruita colorado 1945 lloyd olsen axe dinner rooster up walks peck crow neck jugular brain stem alive throat scientists utah real miracle mike magazines cruelty comment one word grows 2.5 pounds eight phoenix motel choke syringe left show dies festival".split())
REDW = {"head", "axe", "choke", "dies", "cruelty", "neck"}
PAPER = (226, 206, 166); INK = (26, 19, 14); PRED = (186, 38, 28); MUST = (222, 160, 40)
def PP(pts, s):
    if isinstance(pts[0], (int, float, np.floating)): return [v * s for v in pts]
    return [(x * s, y * s) for x, y in pts]
_n = np.asarray(Image.fromarray((rng.random((480, 270)) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), np.float32)[..., None] / 255
FIBER = 0.88 + 0.12 * _n
ANG = np.arctan2(yy - 1250, xx - 540)

def paper(arr, t, cx=540, cy=1250, rays=0.0, col=PAPER, dark=0.0, rot=0.0):
    f = np.clip(1 - np.sqrt(((xx - cx) / 900) ** 2 + ((yy - cy) / 1200) ** 2), 0, 1)[..., None]
    arr[:] = np.array(col, np.float32) * (0.35 + 0.65 * f ** 0.8) * (1 - dark) * FIBER
    if rays > 0:
        r = (np.sin(ANG * 14 + rot) > 0)[..., None].astype(np.float32)
        arr[:] = arr * (1 - 0.13 * rays * r)

def finish(arr, t):
    arr *= 1 + 0.03 * math.sin(t * 21) + 0.02 * math.sin(t * 33.1)
    r = np.random.default_rng(int(abs(t) * 30) + (7 if t < 0 else 0))
    x = int(r.uniform(20, W - 20)); arr[:, x:x + 2] *= 0.75
    for _ in range(5):
        x, y = int(r.uniform(0, W - 6)), int(r.uniform(0, H - 6)); arr[y:y + 4, x:x + 4] *= 0.4

def ink(arr, fn, col=INK, glowcol=None, blur=30, ga=0.5):
    if glowcol: arr[:] = screen(arr, glow_img(lambda d, s: fn(d, s, glowcol), blur) * ga)
    m = sharp_img(lambda d, s: fn(d, s, (255, 255, 255)))[..., :1] / 255
    arr[:] = arr * (1 - m) + m * np.array(col, np.float32)

def shadow(arr, x, y, w, k=0.35):
    m = glow_img(lambda d, s: d.ellipse(PP((x - w, y - 30, x + w, y + 30), s), fill=(255, 255, 255)), 30, 4)[..., :1] / 255
    arr[:] = arr * (1 - k * m)

def chicken(d, s, x, y, sc, col, step=0.0, peck=0.0, head=False, stretch=0.0):
    def S(pts): return [((x + px * sc) * s, (y + py * sc) * s) for px, py in pts]
    # legs
    for k, ph in ((-1, 0), (1, math.pi)):
        st = 40 * math.sin(step * 2 * math.pi + ph)
        kx = k * 40 + st
        d.line(S([(k * 40, -260), (kx, -120), (kx + 10, 0)]), fill=col, width=max(1, int(16 * s * sc)))
        for toe in (-50, 0, 50): d.line(S([(kx + 10, 0), (kx + 10 + toe, 8)]), fill=col, width=max(1, int(10 * s * sc)))
    # body + tail
    d.ellipse(S([(-200, -470), (190, -220)]), fill=col)
    d.polygon(S([(120, -420), (300, -640), (330, -600), (250, -470), (340, -560), (360, -510), (200, -300)]), fill=col)
    d.polygon(S([(-60, -400), (110, -380), (160, -300), (0, -300)]), fill=(min(255, col[0] + 30), min(255, col[1] + 30), min(255, col[2] + 30)) if col != (255, 255, 255) else col)
    # neck (stump), tilts down with peck
    nx, ny = -150 - 70 * peck, -560 - 120 * stretch + 140 * peck
    d.polygon(S([(-200, -400), (-110, -440), (nx + 45, ny), (nx - 45, ny + 10)]), fill=col)
    d.ellipse(S([(nx - 48, ny - 22), (nx + 48, ny + 26)]), fill=col)
    if head:
        d.ellipse(S([(nx - 70, ny - 120), (nx + 60, ny + 10)]), fill=col)
        d.polygon(S([(nx - 70, ny - 60), (nx - 140, ny - 40), (nx - 70, ny - 20)]), fill=col)
        for j in range(3): d.ellipse(S([(nx - 50 + j * 35, ny - 165), (nx - 10 + j * 35, ny - 100)]), fill=col)
    return (x + nx * sc, y + ny * sc)

def stump(arr, x, y, sc):
    def st(d, s, c):
        d.ellipse(PP((x - 75 * sc, y - 20 * sc, x + 1 * sc + 4 * sc, y + 20 * sc), s), fill=c)
    arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse(PP((x - 50 * sc, y - 30 * sc, x + 50 * sc, y + 30 * sc), s), fill=PRED), 20, 4) * 0.5)

def big(img, t, t0, text, x, y, size, col, rot=0, t1=None, stroke=(0, 0, 0)):
    if t < t0 or (t1 is not None and t > t1): return
    k = eout((t - t0) / 0.15); sc = 1.5 - 0.5 * k
    f = font(FONT_BIG, size); b = f.getbbox(text); lay = Image.new("RGBA", (b[2] + 40, b[3] + 40), (0, 0, 0, 0))
    ImageDraw.Draw(lay).text((20, 10), text, font=f, fill=col + (255,), stroke_width=6, stroke_fill=stroke + (230,))
    lay = lay.resize((int(lay.width * sc), int(lay.height * sc))).rotate(rot, Image.BILINEAR, expand=True)
    lay.putalpha(lay.split()[3].point(lambda v: int(v * min(1, k * 1.4))))
    img.alpha_composite(lay, (int(x - lay.width / 2), int(y - lay.height / 2)))

def stamp(img, t, t0, text, x, y, size, rot=-8, col=PRED):
    if t < t0: return
    k = eout((t - t0) / 0.12); sc = 2.0 - k
    f = font(FONT_BIG, size); b = f.getbbox(text); lay = Image.new("RGBA", (b[2] + 80, b[3] + 70), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((8, 8, lay.width - 8, lay.height - 8), radius=16, outline=col + (255,), width=10); d.text((40, 22), text, font=f, fill=col + (255,))
    lay = lay.resize((int(lay.width * sc), int(lay.height * sc))).rotate(rot, Image.BILINEAR, expand=True)
    lay.putalpha(lay.split()[3].point(lambda v: int(v * 0.9 * min(1, k * 1.5))))
    img.alpha_composite(lay, (int(x - lay.width / 2), int(y - lay.height / 2)))

CX, CY, CS = 560, 1540, 1.55
def s_hook(t, arr, img, u):
    paper(arr, u, 540, 1150, 1.0, rot=u * 0.15)
    shadow(arr, CX, CY + 10, 340)
    sx, sy = chicken(None, 1, CX, CY, CS, INK, 0, 0) if False else (CX - 150 * CS, CY - 560 * CS)
    ink(arr, lambda d, s, c: chicken(d, s, CX, CY, CS, c, 0.03 * math.sin(u * 2), 0.05 * math.sin(u * 1.3)), INK, (120, 80, 40), 40, 0.3)
    arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse(PP((sx - 40, sy - 30, sx + 40, sy + 30), s), fill=PRED), 30, 4) * 0.6)
    finish(arr, u)
    out = [lambda: tag(img, 1, 0, "REAL BUT IMPOSSIBLE #1", (70, 110), PRED, 38)]
    if u >= -0.01:
        out.append(lambda: label(img, t, 0.0, "MIKE THE HEADLESS CHICKEN", 150, 86, WHITE, "COLORADO  ·  RECREATION", MUST))
        out.append(lambda: big(img, t, wt(0, 3), "NO HEAD", 540, 620, 190, PRED, -4))
    return out

def s_months(t, arr, img, t0):
    lt = t - t0; paper(arr, t, rays=0.6, rot=t * 0.3)
    x = 1250 - 330 * lt
    ink(arr, lambda d, s, c: chicken(d, s, x, 1720, 0.7, c, lt * 2.2), INK)
    n = min(18, int(lt / 1.6 * 18) + 1)
    return [lambda: big(img, t, t0 + 0.05, f"{n}", 540, 820, 380, PRED), lambda: big(img, t, t0 + 0.05, "MONTHS", 540, 1110, 150, INK, stroke=PAPER)]

def barn(d, s, x, y, sc, c):
    d.polygon(PP([(x - 300 * sc, y), (x - 300 * sc, y - 380 * sc), (x - 380 * sc, y - 380 * sc), (x, y - 650 * sc), (x + 380 * sc, y - 380 * sc), (x + 300 * sc, y - 380 * sc), (x + 300 * sc, y)], s), fill=c)

def s_date(t, arr, img, t0):
    lt = t - t0; paper(arr, t, 540, 900, 0.0, col=(236, 190, 120))
    arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse(PP((340, 700, 740, 1100), s), fill=(255, 150, 60)), 60, 4) * 0.6)
    ink(arr, lambda d, s, c: (barn(d, s, 560 - 25 * lt, 1450, 1.0, c), d.rectangle(PP((0, 1440, W, H), s), fill=c)), INK)
    ink(arr, lambda d, s, c: d.rectangle(PP((560 - 25 * lt - 60, 1250, 560 - 25 * lt + 60, 1440), s), fill=c), (120, 60, 30))
    finish(arr, t)
    return [lambda: label(img, t, t0 + 0.05, "SEPT 10, 1945", 300, 140, PRED, "FRUITA, COLORADO", WHITE)]

def axe(d, s, x, y, ang, c):
    ca, sa = math.cos(ang), math.sin(ang)
    def R(px, py): return ((x + px * ca - py * sa) * s, (y + px * sa + py * ca) * s)
    d.polygon([R(-12, 0), R(12, 0), R(12, -560), R(-12, -560)], fill=c)
    d.polygon([R(-10, -560), R(-150, -620), R(-170, -470), R(-10, -500)], fill=c)

def s_axe(t, arr, img, t0):
    lt = t - t0; paper(arr, t, 540, 1300, 0.5, rot=t * 0.2)
    ta = wt(3, 5)
    ink(arr, lambda d, s, c: (d.rectangle(PP((330, 1500, 750, 1760), s), fill=c), d.ellipse(PP((330, 1450, 750, 1550), s), fill=c)), (70, 46, 28))
    ink(arr, lambda d, s, c: chicken(d, s, 760, 1480, 0.75, c, head=True, peck=0.6), INK)
    a = -1.7 + 1.5 * ease((t - (ta - 0.35)) / 0.35)
    ink(arr, lambda d, s, c: axe(d, s, 900, 1700, a, c), (40, 30, 24))
    finish(arr, t)
    return [lambda: big(img, t, ta, "CHOP", 540, 600, 220, PRED, -6)]

def s_up(t, arr, img, t0):
    lt = t - t0; paper(arr, t, 540, 1200, 1.0, rot=-t * 0.3)
    k = ease(lt / 0.9)
    def ch(d, s, c):
        x, y = 540, 1650
        chicken(d, s, x, y, 1.2 * (0.6 + 0.4 * k), c, 0, 0.6 * (1 - k))
    shadow(arr, 540, 1660, 300)
    ink(arr, ch, INK)
    finish(arr, t)
    return [lambda: big(img, t, wt(4, 3), "IT GOT UP", 540, 560, 190, PRED, 3)]

def s_walk(t, arr, img, t0):
    lt = t - t0; paper(arr, t, 540, 1300, 0.4, rot=t * 0.2)
    x = 980 - 130 * lt; pk = max(0, math.sin((t - wt(5, 5)) * 5)) if t > wt(5, 5) else 0
    shadow(arr, x, 1690, 230)
    ink(arr, lambda d, s, c: chicken(d, s, x, 1680, 1.0, c, lt * 1.6, pk), INK)
    finish(arr, t)
    return [lambda: big(img, t, wt(5, 1), "WALKS", 300, 560, 160, INK, -4, stroke=PAPER), lambda: big(img, t, wt(5, 5), "PECKS", 760, 760, 160, PRED, 4)]

def s_crow(t, arr, img, t0):
    lt = t - t0; paper(arr, t, 540, 1200, 1.0, rot=t * 0.4)
    nx, ny = 540 - 150 * 1.3, 1700 - (560 + 120) * 1.3
    ink(arr, lambda d, s, c: chicken(d, s, 540, 1700, 1.3, c, 0, 0, stretch=1.0), INK)
    for j in range(3):
        r = 60 + ((lt * 300 + j * 90) % 270)
        a = 1 - ((lt * 300 + j * 90) % 270) / 270
        arr[:] = arr * (1 - sharp_img(lambda d, s, r=r: d.arc(PP((nx - r, ny - r, nx + r, ny + r), s), 200, 340, fill=(255, 255, 255), width=max(1, int(12 * s))))[..., :1] / 255 * a * 0.8)
    finish(arr, t)
    return [lambda: big(img, t, wt(5, 10), "CROW?", 540, 480, 200, PRED, -3), lambda: tag(img, t, wt(5, 11), "THROUGH A HOLE IN HIS NECK", (70, 240), INK, 38)]

def s_anat(t, arr, img, t0):
    lt = t - t0; paper(arr, t, 540, 1000, 0.0, col=(214, 220, 214))
    def grid(d, s):
        for g in range(0, W, 60): d.line(PP([(g, 0), (g, H)], s), fill=(255, 255, 255), width=1)
        for g in range(0, H, 60): d.line(PP([(0, g), (W, g)], s), fill=(255, 255, 255), width=1)
    arr[:] = arr * (1 - sharp_img(grid)[..., :1] / 255 * 0.12)
    def neck(d, s, c):
        d.polygon(PP([(380, 1700), (700, 1700), (640, 900), (440, 900)], s), outline=c, width=max(1, int(8 * s)))
        d.ellipse(PP((420, 560, 700, 900), s), outline=c, width=max(1, int(6 * s)))
    ink(arr, neck, INK)
    p = ease((t - wt(6, 1)) / 0.5)
    for xd in range(330, int(330 + 420 * p), 40):
        arr[:] = arr * (1 - sharp_img(lambda d, s, xd=xd: d.line(PP([(xd, 880), (xd + 22, 880)], s), fill=(255, 255, 255), width=max(1, int(10 * s))))[..., :1] / 255)
    if t > wt(6, 4) - 0.1:
        arr[:] = screen(arr, glow_img(lambda d, s: d.line(PP([(470, 1700), (470, 700)], s), fill=PRED, width=max(1, int(22 * s))), 14, 2) * 0.9)
    if t > wt(6, 11) - 0.1:
        arr[:] = screen(arr, glow_img(lambda d, s: d.rounded_rectangle(PP((520, 760, 600, 1300), s), radius=int(30 * s), fill=MUST), 20, 2) * 0.9)
    finish(arr, t)
    return [lambda: tag(img, t, wt(6, 4), "JUGULAR VEIN: MISSED", (70, 260), PRED, 44),
            lambda: tag(img, t, wt(6, 11), "MOST OF THE BRAIN STEM: LEFT", (70, 330), (150, 100, 10), 44),
            lambda: tag(img, t, t0 + 0.1, "DIAGRAM  ·  NOT TO SCALE", (70, 1840), INK, 30)]

def dropper(d, s, x, y, c):
    d.rectangle(PP((x - 22, y - 380, x + 22, y - 60), s), fill=c); d.polygon(PP([(x - 22, y - 60), (x + 22, y - 60), (x + 4, y), (x - 4, y)], s), fill=c)
    d.ellipse(PP((x - 45, y - 500, x + 45, y - 360), s), fill=c)

def s_feed(t, arr, img, t0):
    lt = t - t0; paper(arr, t, 540, 1400, 0.4, rot=t * 0.2)
    sx, sy = chicken(None, 1, 0, 0, 1, INK) if False else (600 - 150 * 1.4, 1780 - 560 * 1.4)
    ink(arr, lambda d, s, c: chicken(d, s, 600, 1780, 1.4, c), INK)
    ink(arr, lambda d, s, c: dropper(d, s, sx + 10, sy - 120 + 15 * math.sin(t * 3), c), (60, 90, 110))
    for j in range(3):
        q = (lt * 1.4 + j / 3) % 1
        ink(arr, lambda d, s, c, q=q: d.ellipse(PP((sx - 10, sy - 110 + 100 * q, sx + 30, sy - 60 + 100 * q), s), fill=c), (90, 150, 200))
    finish(arr, t)
    return [lambda: big(img, t, wt(7, 5), "DRIP-FED", 540, 520, 180, PRED, -3), lambda: tag(img, t, t0 + 0.1, "FOOD AND WATER, BY EYEDROPPER", (70, 240), INK, 38)]

def s_utah(t, arr, img, t0):
    lt = t - t0; paper(arr, t, 540, 1100, 0.0, col=(240, 232, 214))
    def lines(d, s):
        for j in range(16): d.line(PP([(150, 520 + j * 70), (930 - (j % 3) * 120, 520 + j * 70)], s), fill=(255, 255, 255), width=max(1, int(8 * s)))
    arr[:] = arr * (1 - sharp_img(lines)[..., :1] / 255 * 0.35)
    finish(arr, t)
    return [lambda: label(img, t, t0 + 0.05, "UNIVERSITY OF UTAH", 260, 100, INK, "SCIENTISTS EXAMINED HIM", PRED),
            lambda: stamp(img, t, wt(8, 9), "REAL", 540, 1150, 260, -10)]

def bulbs(arr, t, x0, y0, x1, y1):
    def b(d, s):
        for j, x in enumerate(range(int(x0), int(x1) + 1, 70)):
            if (j + int(t * 6)) % 2 == 0:
                for yv in (y0, y1): d.ellipse(PP((x - 12, yv - 12, x + 12, yv + 12), s), fill=(255, 220, 130))
    arr[:] = screen(arr, glow_img(b, 16, 4) * 1.2); arr[:] = screen(arr, sharp_img(b))

def s_tour(t, arr, img, t0):
    lt = t - t0; paper(arr, t, 540, 1200, 1.0, col=(200, 60, 40), rot=t * 0.5)
    ink(arr, lambda d, s, c: d.rectangle(PP((90, 560, 990, 1500), s), fill=c), (235, 215, 170))
    bulbs(arr, t, 90, 560, 990, 1500)
    ink(arr, lambda d, s, c: chicken(d, s, 560, 1430, 1.0, c), INK)
    outs = [lambda: big(img, t, wt(9, 5), "MIRACLE MIKE", 540, 420, 170, MUST, -2)]
    if t > wt(9, 7):
        for j, (x, y, r) in enumerate([(250, 1640, -8), (820, 1660, 7)]):
            def mag(j=j, x=x, y=y, r=r):
                tj = wt(9, 7) + j * 0.3
                if t < tj: return
                k = eout((t - tj) / 0.25)
                lay = Image.new("RGBA", (330, 420), (240, 236, 226, 255)); d = ImageDraw.Draw(lay)
                d.rectangle((0, 0, 329, 80), fill=PRED + (255,)); d.rectangle((25, 110, 305, 360), fill=(40, 34, 30, 255))
                d.text((22, 8), "MAGAZINE", font=font(FONT_BIG, 56), fill=(255, 255, 255, 255))
                d.text((25, 368), "1945 · ILLUSTRATIVE", font=font(FONT_SMB, 26), fill=(30, 30, 30, 255))
                lay = lay.rotate(r, Image.BILINEAR, expand=True)
                img.alpha_composite(lay, (int(x - lay.width / 2), int(y - lay.height / 2 + 300 * (1 - k))))
            outs.append(mag)
    finish(arr, t)
    return outs

def s_question(t, arr, img, t0):
    lt = t - t0
    L_ = grad((240, 205, 120), (150, 110, 50), 1); R_ = grad((150, 30, 24), (40, 8, 6), 1)
    m = (xx < 540 + 30 * math.sin(lt * 2))[..., None]
    arr[:] = np.where(m, L_, R_) * FIBER
    arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse(PP((150, 1000, 400, 1080), s), outline=(255, 240, 180), width=max(1, int(14 * s))), 14, 4))
    ink(arr, lambda d, s, c: chicken(d, s, 300, 1550, 0.85, c), INK)
    ink(arr, lambda d, s, c: chicken(d, s, 800, 1550, 0.85, c), (20, 6, 4))
    finish(arr, t)
    return [lambda: big(img, t, wt(10, 0), "MIRACLE?", 280, 420, 140, (255, 240, 190)), lambda: big(img, t, wt(10, 2), "CRUELTY?", 800, 420, 140, (255, 90, 70)),
            lambda: big(img, t, wt(10, 3), "COMMENT ONE WORD", 540, 1700, 100, WHITE)]

def s_scale(t, arr, img, t0):
    lt = t - t0; paper(arr, t, 540, 1100, 0.5, rot=t * 0.2)
    cx, cy = 540, 1050
    def dial(d, s, c):
        d.ellipse(PP((cx - 330, cy - 330, cx + 330, cy + 330), s), outline=c, width=max(1, int(16 * s)))
        for j in range(11):
            a = math.radians(-210 + 240 * j / 10)
            d.line(PP([(cx + 270 * math.cos(a), cy + 270 * math.sin(a)), (cx + 310 * math.cos(a), cy + 310 * math.sin(a))], s), fill=c, width=max(1, int(10 * s)))
    ink(arr, dial, INK)
    v = 2.5 + 5.4 * ease((t - wt(11, 6)) / 0.9)
    a = math.radians(-210 + 240 * v / 10)
    ink(arr, lambda d, s, c: d.line(PP([(cx, cy), (cx + 260 * math.cos(a), cy + 260 * math.sin(a))], s), fill=c, width=max(1, int(14 * s))), PRED)
    ink(arr, lambda d, s, c: chicken(d, s, cx + 20, cy + 900, 0.55, c), INK)
    finish(arr, t)
    return [lambda: big(img, t, t0 + 0.1, f"{v:.1f} LB", 540, 520, 150, PRED)]

def s_motel(t, arr, img, t0):
    lt = t - t0; paper(arr, t, 540, 900, 0.0, col=(60, 70, 110), dark=0.3)
    fl = 1.0 if (t * 3.3) % 1 > 0.15 else 0.2
    def sign(d, s):
        f = font(FONT_BIG, int(220 * s)); d.text((180 * s, 380 * s), "MOTEL", font=f, fill=(255, 80, 60))
    arr[:] = screen(arr, glow_img(sign, 30, 4) * fl * 1.2); arr[:] = screen(arr, sharp_img(sign) * fl)
    ink(arr, lambda d, s, c: d.rectangle(PP((0, 1000, W, H), s), fill=c), (14, 14, 22))
    arr[:] = screen(arr, glow_img(lambda d, s: d.rectangle(PP((360, 1180, 720, 1520), s), fill=(255, 190, 110)), 30, 4) * 0.6)
    ink(arr, lambda d, s, c: d.rectangle(PP((380, 1200, 700, 1500), s), fill=c), (240, 190, 120))
    ink(arr, lambda d, s, c: chicken(d, s, 560, 1490, 0.45, c, 0, 0.3 * math.sin(t * 9) if t > wt(12, 10) else 0), INK)
    finish(arr, t)
    return [lambda: tag(img, t, t0 + 0.1, "PHOENIX, ARIZONA  ·  MARCH 1947", (70, 240), MUST, 40), lambda: big(img, t, wt(12, 10), "CHOKING", 540, 1700, 160, (255, 90, 70))]

def syringe(d, s, x, y, sc, c):
    d.rectangle(PP((x - 250 * sc, y - 40 * sc, x + 150 * sc, y + 40 * sc), s), outline=c, width=max(1, int(10 * s)))
    d.rectangle(PP((x - 330 * sc, y - 10 * sc, x - 250 * sc, y + 10 * sc), s), fill=c); d.rectangle(PP((x - 350 * sc, y - 50 * sc, x - 330 * sc, y + 50 * sc), s), fill=c)
    d.line(PP([(x + 150 * sc, y), (x + 330 * sc, y)], s), fill=c, width=max(1, int(6 * s)))

def s_syringe(t, arr, img, t0):
    lt = t - t0; paper(arr, t, 540, 1150, 0.0, dark=0.55)
    arr[:] = screen(arr, glow_img(lambda d, s: d.polygon(PP([(540, 0), (240, 1450), (840, 1450)], s), fill=(200, 180, 140)), 60, 8) * 0.5)
    ink(arr, lambda d, s, c: d.rectangle(PP((240, 1450, 840, 1500), s), fill=c), (60, 40, 26))
    ink(arr, lambda d, s, c: syringe(d, s, 540, 1410, 0.75 + 0.05 * lt, c), (200, 210, 220))
    finish(arr, t)
    return [lambda: big(img, t, wt(13, 1), "THE SYRINGE", 540, 520, 160, MUST), lambda: big(img, t, wt(13, 9), "LEFT BEHIND", 540, 1680, 150, PRED, -3)]

def s_dies(t, arr, img, t0):
    lt = t - t0; paper(arr, t, 540, 1150, 0.0, dark=0.65)
    arr[:] = screen(arr, glow_img(lambda d, s: d.polygon(PP([(540, 0), (290, 1550), (790, 1550)], s), fill=(190, 170, 130)), 60, 8) * 0.45 * max(0.3, 1 - lt / 3))
    fy = 600 + 260 * lt; fx = 540 + 90 * math.sin(lt * 2.2)
    def feather(d, s, c):
        ang = 0.5 * math.sin(lt * 2.2)
        pts = [(0, -110), (32, -40), (24, 70), (0, 110), (-24, 70), (-32, -40)]
        d.polygon(PP([(fx + px * math.cos(ang) - py * math.sin(ang), fy + px * math.sin(ang) + py * math.cos(ang)) for px, py in pts], s), fill=c)
    ink(arr, feather, (230, 220, 200))
    finish(arr, t)
    return [lambda: big(img, t, wt(14, 2), "18 MONTHS", 540, 1600, 170, MUST)]

def s_fest(t, arr, img, t0):
    lt = t - t0; paper(arr, t, 540, 1100, 1.0, col=(240, 200, 120), rot=t * 0.4)
    def bunt(d, s, c, y0, ph):
        for j in range(12):
            x = j * 100 - 40 + (lt * 40 + ph) % 100; y = y0 + 40 * math.sin(j * 0.6)
            d.polygon(PP([(x, y), (x + 80, y), (x + 40, y + 90)], s), fill=c)
    ink(arr, lambda d, s, c: bunt(d, s, c, 330, 0), PRED); ink(arr, lambda d, s, c: bunt(d, s, c, 520, 50), (40, 90, 140))
    ink(arr, lambda d, s, c: (d.rectangle(PP((380, 1600, 740, 1700), s), fill=c)), (90, 80, 70))
    ink(arr, lambda d, s, c: chicken(d, s, 560, 1600, 1.05, c), (70, 70, 74), (255, 230, 160), 30, 0.4)
    finish(arr, t)
    return [lambda: tag(img, t, t0 + 0.1, "FRUITA STILL HOLDS A FESTIVAL FOR HIM", (70, 240), INK, 36)]

def s_loop(t, arr, img, t0):
    u = t - TOTAL
    out = s_hook(t, arr, img, u)
    a = 1 - ease((t - (TOTAL - 0.35)) / 0.3)
    def endtxt():
        if t < t0 + 0.2: return
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); k = eout((t - t0 - 0.2) / 0.3)
        def c(y, s, f, col):
            b = d.textbbox((0, 0), s, font=f); d.text(((W - (b[2] - b[0])) // 2, y), s, font=f, fill=col + (int(255 * k),), stroke_width=6, stroke_fill=(0, 0, 0, int(220 * k)))
        d.rounded_rectangle((60, 1540, 1020, 1850), radius=30, fill=(0, 0, 0, int(170 * k)))
        d.rectangle((530, 1580, 550, 1622), fill=(230, 215, 190, int(255 * k))); d.ellipse((533, 1556, 547, 1580), fill=(255, 190, 90, int(255 * k)))
        c(1630, "FOLLOW FOR EPISODE 029", font(FONT_BIG, 84), AMBER)
        c(1760, "REAL STORIES. UNANSWERED QUESTIONS.", font(FONT_SMB, 40), WHITE)
        lay.putalpha(lay.split()[3].point(lambda v: int(v * a))); img.alpha_composite(lay)
    return out + [endtxt]

def ZOOM(t, a, b, lt, si):
    if si == 0: return 1.005 + 0.05 * ease(t / 5)
    if si == len(SC) - 1: return 1.005 + 0.03 * (1 - ease((t - a) / (b - a)))
    return 1.005 + 0.06 * ease(lt / max(1, b - a)) + 0.004 * math.sin(t * 1.3)

LOOP0 = TOTAL - 2.2
_B = [0.0, ps(1) - 0.1, ps(2) - 0.1, ps(3) - 0.1, ps(4) - 0.1, ps(5) - 0.1, wt(5, 6) - 0.1, ps(6) - 0.1, ps(7) - 0.1, ps(8) - 0.1, ps(9) - 0.1, ps(10) - 0.15, ps(11) - 0.15, ps(12) - 0.1, ps(13) - 0.1, ps(14) - 0.1, ps(15) - 0.1, LOOP0, TOTAL]
_F = [lambda t, a, i: s_hook(t, a, i, t), s_months, s_date, s_axe, s_up, s_walk, s_crow, s_anat, s_feed, s_utah, s_tour, s_question, s_scale, s_motel, s_syringe, s_dies, s_fest, s_loop]
SC = [(_B[j], _B[j + 1], (_F[0] if j == 0 else (lambda f, t0: (lambda t, a, i: f(t, a, i, t0)))(_F[j], _B[j]))) for j in range(len(_F))]
IMPACTS = [wt(0, 3), wt(3, 5), wt(4, 5), wt(8, 9), wt(12, 10), wt(14, 1)]
