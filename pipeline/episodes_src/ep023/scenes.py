# ---------------- Ep 023 scenes: polar radio-telemetry look (ice cross-sections, scopes, globe) ----------------
WJ = json.load(open("words.json"))
def wt(i, k): return WJ[str(i)][k][0]
HL = set("radio ice earth antarctica nasa balloon 37 ghost particles sky twice below steeply planet thousands rock energy stopped 2025 argentina nothing strange particle comment one word bending new pueo why".split())
REDW = {"below", "earth", "nothing", "stopped", "why", "planet"}
ICEC = (170, 220, 245); RDC = (255, 70, 60); GRNC = (120, 255, 170)
XH = H + 420
_k = np.linspace(0, 1, XH)[:, None]
_x = np.linspace(0, 1, W)[None, :]
_tex = np.asarray(Image.fromarray((rng.random((XH // 6, W // 6)) * 255).astype(np.uint8)).resize((W, XH), Image.BICUBIC), np.float32) / 255
def _build_xs():
    a = np.zeros((XH, W, 3), np.float32)
    SKY, ICE, ROCK = 900, 1400, XH
    y = np.arange(XH)[:, None]
    sk = np.clip(y / SKY, 0, 1)
    for c, (t0, b0) in enumerate([(3, 14), (6, 34), (16, 58)]): a[..., c] = t0 + (b0 - t0) * sk
    ic = np.clip((y - SKY) / (ICE - SKY), 0, 1)
    strata = 0.92 + 0.08 * np.sin((y - SKY) * 0.09 + _x * 3) * np.sin((y - SKY) * 0.021)
    for c, (t0, b0) in enumerate([(175, 40), (215, 90), (240, 140)]):
        a[..., c] = np.where((y >= SKY) & (y < ICE), (t0 + (b0 - t0) * ic) * strata, a[..., c])
    rk = np.clip((y - ICE) / (ROCK - ICE), 0, 1)
    for c, (t0, b0) in enumerate([(62, 60), (40, 18), (30, 10)]):
        a[..., c] = np.where(y >= ICE, (t0 + (b0 - t0) * rk) * (0.65 + 0.55 * _tex), a[..., c])
    a[SKY - 2:SKY + 3] = (235, 248, 255); a[ICE - 2:ICE + 2] *= 0.5
    return a
XS = _build_xs(); SKYY, ICEY = 900, 1400

def xsec(arr, off, t, aur=1.0):
    arr[:] = XS[int(off):int(off) + H]
    # aurora
    top = SKYY - int(off)
    if top > 50 and aur > 0:
        yy2 = yy[:top]; xx2 = xx[:top]
        band = np.exp(-((yy2 - (top * 0.35 + 60 * np.sin(xx2 / 170 + t * 0.6))) / (top * 0.12)) ** 2) * (0.5 + 0.5 * np.sin(xx2 / 90 - t * 1.3)) ** 2
        arr[:top] += band[..., None] * np.array([40, 160, 110], np.float32) * 0.55 * aur

def beam(arr, pts, t, col=RDC, w=18, waves=True, alpha=1.0):
    def dl(d, s):
        d.line([(x * s, y * s) for x, y in pts], fill=col, width=max(1, int(w * s)))
    arr[:] = screen(arr, glow_img(dl, 46, 4) * 1.6 * alpha)
    arr[:] = screen(arr, glow_img(dl, 12, 2) * 1.1 * alpha)
    arr[:] = screen(arr, sharp_img(lambda d, s: d.line([(x * s, y * s) for x, y in pts], fill=tuple(min(255, c + 40) for c in col), width=max(1, int(w * 0.6)))) * 0.8 * alpha)
    arr[:] = screen(arr, sharp_img(lambda d, s: d.line([(x * s, y * s) for x, y in pts], fill=(255, 235, 225), width=max(1, int(w * 0.18)))) * alpha)
    if waves:
        P0 = np.array(pts[0], float); P1 = np.array(pts[-1], float); v = P1 - P0; L = np.hypot(*v); u = v / L; n = np.array([-u[1], u[0]])
        def arcs(d, s):
            for k in range(4):
                ph = (t * 0.7 + k / 4) % 1
                c = P0 + v * ph; r = 40 + 80 * ph
                for j in range(-6, 7):
                    q = c + n * (j / 6) * r - u * (abs(j) / 6) ** 2 * r * 0.5
                    if j > -6:
                        d.line([(qp[0] * s, qp[1] * s), (q[0] * s, q[1] * s)], fill=col, width=max(1, int(6 * s)))
                    qp = q
        arr[:] = screen(arr, glow_img(arcs, 10, 2) * 0.9 * alpha)

def s_hook(t, arr, img, u):
    off = 230 + 18 * math.sin(u * 0.6)
    xsec(arr, off, u)
    y0 = XH - 60 - off; ys = SKYY - off
    x0 = 300 + 10 * math.sin(u * 0.4); x1 = 620
    pts = [(x0, y0), (x1 + (x0 - x1) * 0, ys)]
    beam(arr, [(x0, y0), (x1 + (x1 - x0) * 0.35, ys - (y0 - ys) * 0.35)], u)
    # glowing exit point on the ice surface
    pul = 0.6 + 0.4 * math.sin(u * 6)
    arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse(((x1 - 90) * s, (ys - 40) * s, (x1 + 90) * s, (ys + 40) * s), fill=RDC), 50, 4) * pul * 1.8)
    return [lambda: label(img, t, 0.0, "SIGNAL FROM BELOW", 250, 118, WHITE, "ANTARCTICA  ·  RADIO PULSE  ·  RECREATION", AMBER),
            lambda: tag(img, t, -1.0, "ICE SHEET", (70, ys + 40), ICEC, 34),
            lambda: tag(img, t, -1.0, "BEDROCK", (70, ICEY - off + 40), (230, 160, 130), 34)]

def balloon(d, s, x, y, sc=1.0, col=(240, 244, 250)):
    R = 150 * sc
    d.ellipse(((x - R) * s, (y - R * 1.05) * s, (x + R) * s, (y + R * 0.8) * s), fill=col)
    d.polygon([((x - R * 0.82) * s, (y + R * 0.3) * s), ((x + R * 0.82) * s, (y + R * 0.3) * s), (x * s, (y + R * 1.7) * s)], fill=col)
    d.line([(x * s, (y + R * 1.7) * s), (x * s, (y + R * 3.2) * s)], fill=col, width=max(1, int(3 * s)))
    gy = y + R * 3.2
    d.rectangle(((x - 34 * sc) * s, gy * s, (x + 34 * sc) * s, (gy + 70 * sc) * s), fill=(200, 205, 215))
    for k in range(5):
        hx = x - 80 * sc + k * 40 * sc; hy = gy + 75 * sc
        d.polygon([((hx - 16 * sc) * s, hy * s), ((hx + 16 * sc) * s, hy * s), ((hx + 10 * sc) * s, (hy + 34 * sc) * s), ((hx - 10 * sc) * s, (hy + 34 * sc) * s)], fill=(180, 190, 205))

def s_balloon(t, arr, img, t0):
    lt = t - t0
    arr[:] = grad((2, 6, 18), (14, 40, 70), 1.2)
    # curved white horizon
    hz = 1500 - 30 * ease(lt / 8)
    curve = hz + ((xx[0] - 540) / 540) ** 2 * 120
    m = (yy >= curve[None, :]).astype(np.float32)[..., None]
    arr[:] = arr * (1 - m) + m * (np.array([200, 225, 240], np.float32) * (1 - 0.35 * np.clip((yy - hz) / 420, 0, 1))[..., None])
    arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse((-200 * s, (hz - 90) * s, 1280 * s, (hz + 160) * s), fill=(120, 170, 220)), 60) * 0.35)
    bx = 540 + 40 * math.sin(lt * 0.5); by = 560 - 10 * lt
    arr[:] = screen(arr, sharp_img(lambda d, s: balloon(d, s, bx, by, 1.0)) * 0.92)
    if t >= ps(3) - 0.2:  # ghost particles streaking past
        k = t - ps(3)
        def streaks(d, s):
            r = np.random.default_rng(3)
            for j in range(16):
                x = r.uniform(0, W); sp = r.uniform(900, 1600); y = ((k * sp + r.uniform(0, 2400)) % 2400) - 300
                d.line([(x * s, y * s), ((x - 40) * s, (y - 260) * s)], fill=(150, 255, 210), width=max(1, int(4 * s)))
        arr[:] = screen(arr, glow_img(streaks, 8, 2) * 1.2)
    alt = min(37.0, 37.0 * eout(lt / 2.2))
    return [lambda: tag(img, t, t0 + 0.2, "ANITA  ·  NASA BALLOON", (70, 230), AMBER, 44),
            lambda: tag(img, t, t0 + 0.6, f"ALT {alt:04.1f} KM", (70, 290), ICEC, 40),
            lambda: tag(img, t, ps(3), "LISTENING: RADIO 200-1200 MHz", (70, 345), GRNC, 34)]

def s_normal(t, arr, img, t0):
    lt = t - t0; off = 130
    xsec(arr, off, t)
    ys = SKYY - off
    bx, by = 860, 330
    arr[:] = screen(arr, sharp_img(lambda d, s: balloon(d, s, bx, by - 120, 0.45)) * 0.9)
    hitx = 360
    k = eout(lt / 1.2)
    beam(arr, [(140, -40), (140 + (hitx - 140) * k, -40 + (ys + 40) * k)], t, GRNC, 8, False)
    if lt > 1.1:
        k2 = eout((lt - 1.1) / 1.2)
        beam(arr, [(hitx, ys), (hitx + (bx - hitx) * k2, ys + (by - ys) * k2)], t, GRNC, 8, True, 0.9)
    return [lambda: label(img, t, t0 + 0.1, "NORMAL EVENT", 230, 100, GRNC, "FROM THE SKY  →  OFF THE ICE  →  BALLOON", WHITE)]

def scope(d, s, x, y, w, h, t, flip, col, ph):
    d.rectangle((x * s, y * s, (x + w) * s, (y + h) * s), outline=(90, 140, 160), width=max(1, int(3 * s)))
    for g in range(1, 8): d.line(((x + g * w / 8) * s, y * s, (x + g * w / 8) * s, (y + h) * s), fill=(30, 55, 65), width=1)
    for g in range(1, 4): d.line((x * s, (y + g * h / 4) * s, (x + w) * s, (y + g * h / 4) * s), fill=(30, 55, 65), width=1)
    pts = []
    for j in range(240):
        u = j / 239; xx_ = x + u * w; c = (u - 0.5) * 22
        v = math.exp(-c * c * 0.08) * math.sin(c * 2.2) * (-1 if flip else 1) * min(1, ph) + 0.04 * math.sin(j * 1.7 + t * 30)
        pts.append((xx_ * s, (y + h / 2 - v * h * 0.42) * s))
    d.line(pts, fill=col, width=max(1, int(5 * s)))

def s_scope(t, arr, img, t0):
    lt = t - t0
    arr[:] = grad((2, 10, 14), (0, 0, 0), 1)
    below = wt(6, 4)
    redk = ease((t - below + 0.2) / 0.3)
    c1 = tuple(int(GRNC[i] * (1 - redk) + RDC[i] * redk) for i in range(3))
    arr[:] = screen(arr, glow_img(lambda d, s: (scope(d, s, 90, 460, 900, 280, t, t > below - 0.1, c1, lt / 0.8), scope(d, s, 90, 800, 900, 280, t, t > below - 0.1, c1, (lt - 0.4) / 0.8)), 16, 2) * 0.8)
    arr[:] = screen(arr, sharp_img(lambda d, s: (scope(d, s, 90, 460, 900, 280, t, t > below - 0.1, c1, lt / 0.8), scope(d, s, 90, 800, 900, 280, t, t > below - 0.1, c1, (lt - 0.4) / 0.8))))
    return [lambda: tag(img, t, t0 + 0.1, "EVENT 1  ·  2006 FLIGHT", (95, 410), AMBER, 38),
            lambda: tag(img, t, t0 + 0.5, "EVENT 2  ·  2014 FLIGHT", (95, 750), AMBER, 38),
            lambda: label(img, t, below, "FROM BELOW", 120, 120, RDC, None)]

def s_steep(t, arr, img, t0):
    lt = t - t0; off = 330 - 60 * ease(lt / 3.5)
    xsec(arr, off, t, 0.6)
    ys = SKYY - off; x1 = 600; x0 = 260; y0 = XH - 40 - off
    k = eout(lt / 1.4)
    beam(arr, [(x0, y0), (x0 + (x1 - x0) * k, y0 + (ys - y0) * k)], t)
    def ang(d, s):
        d.line(((x1 - 330) * s, ys * s, (x1 + 330) * s, ys * s), fill=(255, 255, 255), width=max(1, int(3 * s)))
        d.arc(((x1 - 170) * s, (ys - 170) * s, (x1 + 170) * s, (ys + 170) * s), 90 + 35, 180, fill=AMBER, width=max(1, int(6 * s)))
    if lt > 0.9: arr[:] = screen(arr, sharp_img(ang) * ease((lt - 0.9) / 0.4))
    return [lambda: tag(img, t, t0 + 1.0, "STEEP ANGLE  ·  UP OUT OF THE ICE", (70, ys - 120), AMBER, 40),
            lambda: tag(img, t, t0 + 0.2, "RECREATION", (850, 120), (200, 200, 200), 30)]

def s_globe(t, arr, img, t0):
    lt = t - t0
    arr[:] = grad((2, 4, 10), (0, 0, 0), 1)
    cx, cy, R = 540, 900, 400 + 20 * ease(lt / 5)
    def g(d, s):
        for rr, col in [(1.0, (120, 70, 45)), (0.85, (180, 80, 30)), (0.55, (230, 140, 40)), (0.3, (255, 220, 120))]:
            d.ellipse(((cx - R * rr) * s, (cy - R * rr) * s, (cx + R * rr) * s, (cy + R * rr) * s), fill=col)
        d.ellipse(((cx - R * 0.42) * s, (cy + R * 0.86) * s, (cx + R * 0.42) * s, (cy + R * 1.03) * s), fill=(225, 240, 255))  # Antarctic ice cap
    arr[:] = screen(arr, glow_img(g, 60) * 0.25); 
    gi = sharp_img(g); m = gi.sum(2, keepdims=True) > 0
    shade = np.clip(1.05 - np.hypot(xx - cx + 120, yy - cy + 120)[..., None] / (R * 2.1), 0.25, 1)
    arr[:] = np.where(m, gi * shade, arr)
    a0 = np.array([cx - R * 0.93, cy - R * 0.36]); a1 = np.array([cx + R * 0.12, cy + R * 0.99])
    stop = ps(9) + 0.2
    prog = min(eout(lt / 2.5), 1) if t < stop else min(eout((stop - t0) / 2.5), 1)
    pt = a0 + (a1 - a0) * prog * 0.62
    beam(arr, [tuple(a0), tuple(pt)], t, RDC, 7, False, 1.0 if t < stop else max(0.2, 1 - (t - stop)))
    if t > stop:
        def X(d, s):
            r = 50; d.line(((pt[0] - r) * s, (pt[1] - r) * s, (pt[0] + r) * s, (pt[1] + r) * s), fill=WHITE, width=max(1, int(12 * s))); d.line(((pt[0] - r) * s, (pt[1] + r) * s, (pt[0] + r) * s, (pt[1] - r) * s), fill=WHITE, width=max(1, int(12 * s)))
        arr[:] = screen(arr, sharp_img(X) * ease((t - stop) / 0.2))
    return [lambda: label(img, t, t0 + 0.3, "THOUSANDS OF KM", 210, 120, AMBER, "OF SOLID ROCK  ·  ILLUSTRATION", WHITE),
            lambda: label(img, t, stop, "STOPPED", 1480, 130, RDC, None)]

def s_auger(t, arr, img, t0):
    lt = t - t0
    arr[:] = grad((6, 8, 24), (40, 30, 30), 0.9)
    hz = 900
    arr[hz:] = (np.array([45, 38, 28], np.float32) * (0.6 + 0.4 * _tex[hz:H][..., None]))
    camx = 60 * lt
    def tanks(d, s):
        for row in range(12):
            z = 1 + row * 0.9; yv = hz + 900 / z ** 1.25
            for c in range(-8, 9):
                x = 540 + (c * 330 - camx + (row % 2) * 165) / z; r = 52 / z
                d.ellipse(((x - r) * s, (yv - r * 0.35) * s, (x + r) * s, (yv + r * 0.35) * s), fill=(210, 215, 220))
                d.rectangle(((x - r) * s, (yv - r * 0.8) * s, (x + r) * s, yv * s), fill=(185, 190, 196))
                d.ellipse(((x - r) * s, (yv - r * 1.15) * s, (x + r) * s, (yv - r * 0.45) * s), fill=(235, 238, 242))
    arr[:] = np.maximum(arr, sharp_img(tanks) * 0.85)
    sx = (lt * 420) % 1400 - 160
    arr[:] = screen(arr, glow_img(lambda d, s: d.rectangle(((sx - 30) * s, hz * s, (sx + 30) * s, H * s), fill=(60, 255, 160)), 40) * 0.6)
    nt = ps(11)
    return [lambda: tag(img, t, t0 + 0.2, "PIERRE AUGER OBSERVATORY", (70, 230), AMBER, 44),
            lambda: tag(img, t, t0 + 0.6, "ARGENTINA  ·  1,600+ DETECTORS", (70, 290), ICEC, 36),
            lambda: label(img, t, nt, "0 MATCHES", 450, 170, RDC, "SAME SEARCH, 2025", WHITE)]

def s_question(t, arr, img, t0):
    lt = t - t0
    arr[:] = grad((4, 10, 20), (0, 0, 0), 1)
    arr[:, 540:] = grad((20, 4, 4), (0, 0, 0), 1)[:, 540:]
    def crystal(d, s):
        cx, cy = 270, 860
        for k in range(6):
            a = k * math.pi / 3 + lt * 0.3
            d.line((cx * s, cy * s, (cx + 170 * math.cos(a)) * s, (cy + 170 * math.sin(a)) * s), fill=ICEC, width=max(1, int(12 * s)))
            for b in (0.5, 0.75):
                bx, by = cx + 170 * b * math.cos(a), cy + 170 * b * math.sin(a)
                for sg in (-1, 1):
                    d.line((bx * s, by * s, (bx + 55 * math.cos(a + sg * 0.8)) * s, (by + 55 * math.sin(a + sg * 0.8)) * s), fill=ICEC, width=max(1, int(8 * s)))
    def part(d, s):
        cx, cy = 810, 860; r = 70 + 12 * math.sin(lt * 5)
        d.ellipse(((cx - r) * s, (cy - r) * s, (cx + r) * s, (cy + r) * s), fill=RDC)
        for k in range(3):
            a = lt * 2 + k * 2.1
            d.arc(((cx - 170) * s, (cy - 60) * s, (cx + 170) * s, (cy + 60) * s), 0, 360, fill=(255, 140, 120), width=max(1, int(4 * s))) if k == 0 else None
            d.ellipse(((cx + 170 * math.cos(a) - 12) * s, (cy + 60 * math.sin(a) - 12) * s, (cx + 170 * math.cos(a) + 12) * s, (cy + 60 * math.sin(a) + 12) * s), fill=WHITE)
    arr[:] = screen(arr, glow_img(crystal, 24) * 0.8); arr[:] = screen(arr, sharp_img(crystal))
    ka = ease((t - wt(12, 6)) / 0.3)
    arr[:] = screen(arr, glow_img(part, 40) * ka); arr[:] = screen(arr, sharp_img(part) * ka)
    arr[:, 536:544] = 200
    return [lambda: label(img, t, t0 + 0.1, "ICE?", 1040, 120, ICEC, None) if False else tag(img, t, t0 + 0.1, "STRANGE ICE?", (80, 560), ICEC, 52),
            lambda: tag(img, t, wt(12, 6), "NEW PARTICLE?", (590, 560), RDC, 52),
            lambda: label(img, t, ps(13), "COMMENT ONE WORD", 230, 110, AMBER, "ICE  or  PARTICLE", WHITE)]

def s_theory(t, arr, img, t0):
    lt = t - t0; off = 260
    xsec(arr, off, t, 0.5)
    ys = SKYY - off
    # ice layers bending a ray (reflection theory)
    pts = []
    for j in range(60):
        u = j / 59; pts.append((150 + u * 800, ys + 260 - 300 * math.sin(u * math.pi) * 0.9 + 40 * u))
    n = max(2, int(60 * eout(lt / 1.6)))
    beam(arr, pts[:n], t, ICEC, 12, False)
    nw = ps(15)
    if t > nw - 0.1:
        k = ease((t - nw + 0.1) / 0.4); r = 60 + 10 * math.sin(lt * 6)
        arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse(((540 - r) * s, (ICEY - off + 200 - r) * s, (540 + r) * s, (ICEY - off + 200 + r) * s), fill=RDC), 60) * 1.5 * k)
    return [lambda: tag(img, t, t0 + 0.2, "THEORY 1: ICE BENDS THE SIGNAL", (70, 230), ICEC, 40),
            lambda: tag(img, t, nw, "THEORY 2: SOMETHING NEW", (70, 290), RDC, 40)]

def s_pueo(t, arr, img, t0):
    lt = t - t0
    arr[:] = grad((4, 10, 30), (40, 60, 90), 1.1)
    arr[1450:] = np.array([215, 232, 245], np.float32) * (1 - 0.3 * np.linspace(0, 1, H - 1450))[:, None, None]
    by = 1000 - 90 * lt
    arr[:] = screen(arr, glow_img(lambda d, s: balloon(d, s, 540, by, 1.25, (255, 200, 120)), 40) * 0.3)
    arr[:] = screen(arr, sharp_img(lambda d, s: balloon(d, s, 540, by, 1.25)) * 0.95)
    return [lambda: label(img, t, t0 + 0.2, "PUEO", 230, 160, AMBER, "NEW NASA BALLOON  ·  BUILT TO FIND OUT", WHITE)]

def s_why(t, arr, img, t0):
    lt = t - t0; off = 300 + 120 * ease(lt / 3.5)
    xsec(arr, off, t, 0.3)
    arr *= 0.55
    glow = 0.3 + 0.7 * ease(lt / 3)
    arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse((200 * s, (H - 300) * s, 880 * s, (H + 300) * s), fill=RDC), 120) * glow)
    return []

def s_loop(t, arr, img, t0):
    u = t - TOTAL  # runs up to 0 = the first frame
    out = s_hook(t, arr, img, u)
    a = 1 - ease((t - (TOTAL - 0.35)) / 0.3)
    def endtxt():
        if t < t0 + 0.2: return
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        k = eout((t - t0 - 0.2) / 0.3)
        def c(y, s, f, col):
            b = d.textbbox((0, 0), s, font=f); d.text(((W - (b[2] - b[0])) // 2, y), s, font=f, fill=col + (int(255 * k),), stroke_width=6, stroke_fill=(0, 0, 0, int(220 * k)))
        d.rounded_rectangle((90, 1440, 990, 1700), radius=30, fill=(0, 0, 0, int(150 * k)))
        c(1470, "FOLLOW FOR EPISODE 024", font(FONT_BIG, 100), AMBER)
        c(1610, "REAL STORIES. UNANSWERED QUESTIONS.", font(FONT_SMB, 40), WHITE)
        lay.putalpha(lay.split()[3].point(lambda v: int(v * a)))
        img.alpha_composite(lay)
    return out + [endtxt]

def ZOOM(t, a, b, lt, si):
    if si == 0: return 1.005 + 0.05 * ease(t / 5.5)
    if si == len(SC) - 1: return 1.005 + 0.03 * (1 - ease((t - a) / (b - a)))
    return 1.005 + 0.06 * ease(lt / max(1, b - a)) + 0.004 * math.sin(t * 1.3)

LOOP0 = TOTAL - 2.3
SC = [
    (0.0, ps(2) - 0.2, lambda t, a, i: s_hook(t, a, i, t)),
    (ps(2) - 0.2, ps(4) - 0.2, lambda t, a, i: s_balloon(t, a, i, ps(2) - 0.2)),
    (ps(4) - 0.2, ps(5) - 0.2, lambda t, a, i: s_normal(t, a, i, ps(4) - 0.2)),
    (ps(5) - 0.2, ps(7) - 0.2, lambda t, a, i: s_scope(t, a, i, ps(5) - 0.2)),
    (ps(7) - 0.2, ps(8) - 0.2, lambda t, a, i: s_steep(t, a, i, ps(7) - 0.2)),
    (ps(8) - 0.2, ps(10) - 0.2, lambda t, a, i: s_globe(t, a, i, ps(8) - 0.2)),
    (ps(10) - 0.2, ps(12) - 0.2, lambda t, a, i: s_auger(t, a, i, ps(10) - 0.2)),
    (ps(12) - 0.2, ps(14) - 0.2, lambda t, a, i: s_question(t, a, i, ps(12) - 0.2)),
    (ps(14) - 0.2, ps(16) - 0.2, lambda t, a, i: s_theory(t, a, i, ps(14) - 0.2)),
    (ps(16) - 0.2, ps(17) - 0.2, lambda t, a, i: s_pueo(t, a, i, ps(16) - 0.2)),
    (ps(17) - 0.2, LOOP0, lambda t, a, i: s_why(t, a, i, ps(17) - 0.2)),
    (LOOP0, TOTAL, lambda t, a, i: s_loop(t, a, i, LOOP0)),
]
IMPACTS = [wt(1, 0), wt(6, 4), wt(11, 0), ps(13)]
