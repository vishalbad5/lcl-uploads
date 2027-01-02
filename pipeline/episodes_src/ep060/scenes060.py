HL = set("road paved yellow bricks kilometre pacific 2022 nautilus robot undersea mountain hawaii camera flat blocks straight edges path atlantis stranger seabed dried-up lake baked crust peel built natural volcanic rock eruptions heated cooled cracked right angles".split())
REDW = {"stranger", "cracked"}
OCH = np.array([178, 140, 62], np.float32)
yy0, xx0 = np.mgrid[0:H, 0:W].astype(np.float32)
_r = np.random.default_rng(60)
_n1 = cv2.GaussianBlur(_r.standard_normal((H, W)).astype(np.float32), (0, 0), 2)
_n2 = cv2.GaussianBlur(_r.standard_normal((H, W)).astype(np.float32), (0, 0), 14)
FT = 0.5 * _n1 / (_n1.std() + 1e-6) + 0.8 * _n2 / (_n2.std() + 1e-6)

def hsh(a, b): return np.modf(np.abs(np.sin(a * 12.9898 + b * 78.233) * 43758.5453))[0]

def deep(arr, t, a=(4, 14, 26), b=(0, 3, 8)): arr[:] = grad(a, b, .8); snow(arr, t, .03, bright=.45)

def ground(arr, t, hy=900, cx=540, camz=0.0, mode="road", lamp=(540, 1250, 720), heat=0.0, crk=1.0, roadw=1.5, k=1.0, yaw=0.0):
    """perspective seafloor. mode road: brick road band + cracked crust; lake: cracked crust only; tiles: bricks everywhere"""
    dy = np.maximum(yy0 - hy, 1.0); z = 700.0 / dy; X = (xx0 - cx) * z / 900 + yaw * z; Z = z + camz
    pix = z / 900 * 1.6
    # bricks
    row = np.floor(Z / 1.05); u = X / 1.35 + hsh(row, 3.1) * .7; col = np.floor(u)
    du = np.minimum(u - col, 1 - u + col) * 1.35; dv = np.minimum(Z / 1.05 - row, 1 - Z / 1.05 + row) * 1.05
    # split some bricks in half (short right-angle fractures)
    sp = hsh(row, col) > .55; uh = np.abs(u - col - .5) * 1.35
    dv2 = np.where(sp & (np.abs(Z / 1.05 - row - .5) < .5), np.minimum(dv, uh + 9 * (hsh(col, row) > .5)), dv)
    d = np.minimum(du, dv2)
    wdt = .035 * crk
    cb = np.clip((wdt - d) / pix + .5, 0, 1)
    tone = .78 + .38 * hsh(row * 1.7, col * 2.3)
    brick = OCH[None, None] * tone[..., None] * (1 + .16 * FT[..., None])
    # cracked lake-bed crust (irregular polygons)
    q1 = X / .55 + .35 * np.sin(Z * 2.3 + X * .7); q2 = Z / .5 + .35 * np.sin(X * 2.9 - Z * .4)
    dl = np.minimum(np.abs(q1 - np.round(q1)) * .55, np.abs(q2 - np.round(q2)) * .5)
    cl = np.clip((.022 - dl) / pix + .5, 0, 1) * .85
    crust = np.array([120, 104, 76], np.float32)[None, None] * (.85 + .25 * hsh(np.round(q1), np.round(q2)))[..., None] * (1 + .12 * FT[..., None])
    if mode == "road": m = np.clip((roadw - np.abs(X)) / (pix * 3 + .05), 0, 1)
    elif mode == "lake": m = np.zeros_like(X)
    else: m = np.ones_like(X)
    c = np.where(m[..., None] > .5, brick * (1 - .8 * cb[..., None]), crust * (1 - .8 * cl[..., None]))
    if heat > 0:
        glow = np.clip(1 - d / (.12 + .0 * pix), 0, 1) ** 2 * heat
        c = c * (1 - .3 * heat) + np.array([255, 90, 20], np.float32)[None, None] * glow[..., None] * 1.2
    lx, ly, lr = lamp
    pool = np.exp(-(((xx0 - lx) / lr) ** 2 + ((yy0 - ly) / (lr * .6)) ** 2))
    fog = np.exp(-z / 9.0)
    c = c * (.2 + 1.25 * pool[..., None]) * fog[..., None] + np.array([4, 14, 26], np.float32)[None, None] * (1 - fog[..., None])
    mm = (np.clip((yy0 - hy) / 40, 0, 1) * k)[..., None]
    arr[:] = arr * (1 - mm) + c * mm

def rov(arr, x, y, s0=1.0, hose=None):
    if hose: over(arr, lambda d: d.line([(x, y - 90 * s0), hose], fill=(220, 220, 210, 255), width=max(2, int(18 * s0))))
    over(arr, lambda d: (d.rectangle((x - 140 * s0, y - 90 * s0, x + 140 * s0, y + 80 * s0), fill=(215, 175, 40, 255)), d.rectangle((x - 140 * s0, y + 50 * s0, x + 140 * s0, y + 80 * s0), fill=(55, 55, 55, 255))))
    for ox in (-90, 90):
        add(arr, lambda d, s, ox=ox: d.ellipse(((x + ox * s0 - 30 * s0) * s, (y + 40 * s0) * s, (x + ox * s0 + 30 * s0) * s, (y + 100 * s0) * s), fill=(255, 250, 225)), 26, .9)

def ship(arr, x, y):
    over(arr, lambda d: (d.polygon([(x - 330, y), (x + 330, y), (x + 280, y + 70), (x - 290, y + 70)], fill=(10, 14, 20, 255)), d.rectangle((x - 120, y - 90, x + 80, y), fill=(14, 18, 26, 255)), d.rectangle((x - 60, y - 160, x - 40, y - 90), fill=(14, 18, 26, 255))))

def LIVE(img, t):
    if (t * 2) % 2 < 1.4: ImageDraw.Draw(img).ellipse((70, 132, 100, 162), fill=(255, 50, 50, 255))
    tg(img, t, -1, "LIVE", 128, WHITE, 112, 34)

def HUD(img, t, dep="DEPTH ~1,000 M"):
    tg(img, t, -1, dep, 110, CYAN, 70, 34); tg(img, t, -1, "ROV CAM · NOOTKA SEAMOUNT", 155, (190, 190, 180), 70, 28)

def s_hook(t, arr, img, t0, u=None):
    u = t if u is None else u
    deep(arr, u); ground(arr, u, 820, 540, 1.2 + .35 * u, "road", (540, 1350, 760))
    return [lambda: big(img, t, -1, "YELLOW BRICK ROAD", 250, 190, AMBER), lambda: big(img, t, -1, "1 KM DOWN", 470, 130, WHITE),
            lambda: tg(img, t, -1, "E/V NAUTILUS · NORTH OF HAWAII · 2022", 1560, CYAN, 70, 34), lambda: REC(img, t)]

def s_dive(t, arr, img, t0):
    c = [t0, wt(1, 7) - .06]; j, v = shots(t, c)
    if j == 0:
        arr[:] = grad((30, 70, 110), (4, 16, 34), .9); snow(arr, t, .02, bright=.3)
        ship(arr, 540 - 20 * v, 330); rov(arr, 540, 560 + 260 * v, .8, (540, 360))
        return [lambda: big(img, t, -1, "NAUTILUS", 330, 170, WHITE), lambda: REC(img, t)]
    deep(arr, t); ground(arr, t, 1250 - 120 * v, 540, 2 + v, "road", (540, 1500, 600), k=min(1, v))
    rov(arr, 540, 500 + 120 * v, 1.1, (540, -50))
    return [lambda: big(img, t, -1, "UNDERSEA MOUNTAIN", 250, 130, AMBER), lambda: tg(img, t, -1, "PAPAHANAUMOKUAKEA MARINE NATIONAL MONUMENT", 1560, CYAN, 70, 30)]

def s_found(t, arr, img, t0):
    c = [t0, wt(2, 4) - .06, wt(2, 9) - .06]; j, v = shots(t, c)
    deep(arr, t)
    if j == 0:
        ground(arr, t, 700, 540 + 30 * v, 3 + .5 * v, "tiles", (540, 1300, 900))
        return [lambda: big(img, t, wt(2, 3) - .1, "BRICKS?", 330, 230, AMBER), lambda: HUD(img, t)]
    if j == 1:
        ground(arr, t, 300, 540, 6 + .2 * v, "tiles", (540, 1100, 1000))
        return [lambda: big(img, t, -1, "STRAIGHT EDGES", 330, 160, WHITE), lambda: big(img, t, -1, "90°", 1480, 240, AMBER), lambda: HUD(img, t)]
    ground(arr, t, 760, 540 - 60 * v, 2 + .8 * v, "road", (540, 1300, 800))
    return [lambda: big(img, t, -1, "A PATH", 330, 230, AMBER), lambda: REC(img, t)]

def s_crew(t, arr, img, t0):
    c = [t0, wt(3, 7) - .06]; j, v = shots(t, c)
    arr[:] = grad((14, 16, 22), (4, 4, 8), 1)
    sub = np.zeros_like(arr); deep(sub, t); ground(sub, t, 760, 540, 1 + .6 * t, "road", (540, 1300, 800))
    sm = cv2.resize(sub, (820, 1458)); x0, y0 = 130, 200 + int(10 * v)
    arr[y0:y0 + 1458, x0:x0 + 820] = sm * .95
    over(arr, lambda d: d.rectangle((x0 - 14, y0 - 14, x0 + 834, y0 + 1472), outline=(70, 70, 75, 255), width=14))
    q = '"THE ROAD TO ATLANTIS?"' if j == 0 else '"THE YELLOW BRICK ROAD?"'
    return [lambda: LIVE(img, t), lambda: big(img, t, -1, q, 420, 110, WHITE), lambda: tg(img, t, t0 + .1, "REAL REMARKS FROM THE SHIP'S LIVE STREAM", 1690, (220, 220, 210), 540, 32, True)]

def s_strange(t, arr, img, t0):
    v = t - t0; deep(arr, t); ground(arr, t, 640 + 60 * v, 540, 4 - 1.2 * v, "road", (540, 1250, 800), roadw=1.2)
    return [lambda: big(img, t, wt(4, 3) - .1, "STRANGER", 330, 250, RED), lambda: REC(img, t)]

def s_lake(t, arr, img, t0):
    c = [t0, wt(5, 9) - .06]; j, v = shots(t, c)
    deep(arr, t)
    if j == 0:
        ground(arr, t, 700, 540 - 40 * v, 2 + .5 * v, "lake", (540, 1300, 850))
        return [lambda: big(img, t, -1, "DRIED LAKE BED?", 330, 170, AMBER), lambda: tg(img, t, -1, "1 KM UNDER THE OCEAN", 1560, CYAN, 70, 34), lambda: HUD(img, t)]
    ground(arr, t, 300, 540, 5 + .3 * v, "lake", (540, 1100, 1000))
    return [lambda: big(img, t, -1, "BAKED CRUST", 330, 200, WHITE), lambda: big(img, t, wt(5, 15) - .1, "PEEL", 1480, 220, AMBER), lambda: REC(img, t)]

def s_q(t, arr, img, t0):
    v = t - t0
    a = np.zeros_like(arr); deep(a, t); ground(a, t, 700, 540, 2 + .4 * v, "tiles", (540, 1300, 900))
    b = np.zeros_like(arr); deep(b, t); ground(b, t, 700, 540, 2 + .4 * v, "lake", (540, 1300, 900))
    arr[:, :540] = a[:, 270:810]; arr[:, 540:] = b[:, 270:810]
    over(arr, lambda d: d.rectangle((532, 0, 548, H), fill=(255, 140, 40, 255)))
    return [lambda: big(img, t, -1, "BUILT", 330, 170, AMBER, x=270, mx=480), lambda: big(img, t, wt(6, 1) + .1, "NATURAL", 330, 170, WHITE, x=810, mx=480),
            lambda: tg(img, t, t0 + .1, "BUILT OR NATURAL? COMMENT ONE WORD", 1560, WHITE, 540, 40, True)]

def s_follow(t, arr, img, t0):
    v = t - t0; deep(arr, t); ground(arr, t, 820, 540 + 80 * math.sin(v * .5), 1 + .9 * v, "road", (540, 1350, 760))
    rov(arr, 540, 300 - 10 * v, .6, (540, -50))
    return [lambda: tg(img, t, t0 + .1, "ONE REAL, STRANGE FIND EVERY DAY", 1560, AMBER, 540, 40, True), lambda: REC(img, t)]

def s_answer(t, arr, img, t0):
    v = t - t0; deep(arr, t, (30, 10, 6), (4, 2, 2))
    ground(arr, t, 760, 540, 1.5 + .5 * v, "tiles", (540, 1300, 900), heat=min(1, .4 + v))
    return [lambda: big(img, t, wt(8, 2) - .1, "VOLCANIC ROCK", 330, 190, AMBER), lambda: tg(img, t, -1, "HYALOCLASTITE · FRACTURED VOLCANIC ROCK", 1560, CYAN, 70, 30), lambda: REC(img, t)]

def s_crack(t, arr, img, t0):
    c = [t0, wt(9, 4) - .06, wt(9, 7) - .06]; j, v = shots(t, c)
    if j == 0:
        deep(arr, t, (40, 12, 6), (6, 2, 2)); ground(arr, t, 700, 540, 2, "tiles", (540, 1250, 900), heat=1.0, crk=.2)
        return [lambda: big(img, t, -1, "HEATED", 330, 220, RED)]
    if j == 1:
        deep(arr, t); ground(arr, t, 700, 540, 2.2, "tiles", (540, 1250, 900), heat=.25, crk=.3)
        return [lambda: big(img, t, -1, "COOLED", 330, 220, CYAN)]
    p = ease(v / .9)
    deep(arr, t); ground(arr, t, 700, 540, 2.4 + .3 * v, "tiles", (540, 1250, 900), crk=.2 + .8 * p)
    return [lambda: big(img, t, -1, "CRACKED", 330, 220, AMBER), lambda: big(img, t, wt(9, 10) - .1, "90°", 1480, 260, WHITE), lambda: REC(img, t)]

def s_end(t, arr, img, t0):
    if t < TOTAL - LOOPCUT:
        v = t - t0; u = t - TOTAL
        deep(arr, u); ground(arr, u, 820, 540, 1.2 + .35 * u, "road", (540, 1350, 760))
        return [lambda: big(img, t, t0 + .2, "STILL A ROAD?", 300, 170, AMBER, t1=TOTAL - LOOPCUT), lambda: endtext(img, t)]
    o = s_hook(t, arr, img, 0, t - TOTAL); return o[:1] + [lambda: endtext(img, t)]

SC = build([s_hook, s_dive, s_found, s_crew, s_strange, s_lake, s_q, s_follow, s_answer, s_crack, s_end], None)
IMPACTS = [wt(0, 6), wt(2, 3), wt(4, 3), wt(6, 1), wt(8, 2), wt(9, 10)]
