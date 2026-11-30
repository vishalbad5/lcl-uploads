# ---------------- Ep 024 scenes: declassified Cold War dossier (paper, typewriter, stamps, map, silhouettes) ----------------
WJ = json.load(open("words.json"))
def wt(i, k): return WJ[str(i)][k][0]
HL = set("military fake plane college students blame cuba real northwoods 1962 secret memo joint chiefs lemnitzer invade ship guantanamo terror miami washington drone agents names mayday radio yes no comment word funerals mock rejected 35 years jfk 1997 read black white".split())
REDW = {"fake", "blame", "terror", "mayday", "rejected", "mock"}
MONO = "/usr/share/texmf/fonts/opentype/public/lm/lmmono12-regular.otf"
MONOB = "/usr/share/texmf/fonts/opentype/public/lm/lmmonolt10-bold.otf"
PAPER = (226, 216, 190); INK = (38, 34, 30); STAMP = (200, 40, 36)
_ptex = np.asarray(Image.fromarray((rng.random((160, 120)) * 255).astype(np.uint8)).resize((900, 1200), Image.BICUBIC), np.float32) / 255

def make_doc(lines, w=900, h=1200, seed=1):
    a = np.array(PAPER, np.float32)[None, None] * (0.9 + 0.12 * _ptex[:h, :w, None])
    yv, xv = np.mgrid[0:h, 0:w]; a *= (1 - 0.25 * (((xv - w / 2) / w) ** 2 + ((yv - h / 2) / h) ** 2))[..., None]
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA"); d = ImageDraw.Draw(im)
    y = 70
    for ln in lines:
        if ln == "": y += 26; continue
        if ln.startswith("#"):  # redaction bar
            n = int(ln[1:]); d.rectangle((70, y + 6, 70 + n * 19, y + 36), fill=(15, 14, 13)); y += 46; continue
        f = font(MONOB if ln.startswith("!") else MONO, 34); ln = ln.lstrip("!")
        d.text((70, y), ln, font=f, fill=INK + (255,)); y += 46
    return im

MEMO = make_doc(["!             TOP SECRET", "", "     THE JOINT CHIEFS OF STAFF", "        WASHINGTON 25, D.C.", "", "                        13 March 1962", "",
                 "MEMORANDUM FOR THE SECRETARY OF DEFENSE", "", "Subject: Justification for US Military", "         Intervention in Cuba (TS)", "",
                 "#38", "#30", "...We could blow up a US ship in", "Guantanamo Bay and blame Cuba.", "#34", "...conduct funerals for mock-victims.", "#22", "",
                 "        For the Joint Chiefs of Staff:", "", "        L. L. LEMNITZER", "        Chairman, Joint Chiefs of Staff"])
MANIFEST = make_doc(["!   PASSENGER MANIFEST - CHARTER", "", "  1. ALIAS  ##########", "  2. ALIAS  ##########", "  3. ALIAS  ##########", "  4. ALIAS  ##########",
                     "  5. ALIAS  ##########", "  6. ALIAS  ##########", "  7. ALIAS  ##########", "", "  'college students off on", "   a holiday' (cover story)"], 900, 760)

def desk(arr, t, warm=1.0):
    arr[:] = grad((26, 20, 16), (8, 6, 5), 1.0)
    arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse((-100 * s, -300 * s, 1180 * s, 1300 * s), fill=(120, 80, 40)), 200, 8) * 0.5 * warm)

def place(img, doc, cx, cy, scale, rot, alpha=1.0, dy=0):
    dd = doc.resize((int(doc.width * scale), int(doc.height * scale)), Image.BILINEAR).rotate(rot, Image.BILINEAR, expand=True)
    sh = Image.new("RGBA", dd.size, (0, 0, 0, 0)); sh.putalpha(dd.split()[3].point(lambda v: int(v * 0.55 * alpha)).filter(ImageFilter.GaussianBlur(18)))
    img.alpha_composite(sh, (int(cx - dd.width / 2 + 16), int(cy - dd.height / 2 + 24 + dy)))
    if alpha < 1: dd.putalpha(dd.split()[3].point(lambda v: int(v * alpha)))
    img.alpha_composite(dd, (int(cx - dd.width / 2), int(cy - dd.height / 2 + dy)))

def stamp(img, t, t0, text, cx, cy, size=110, rot=-12, col=STAMP):
    if t < t0: return
    k = eout((t - t0) / 0.18); sc = 1.6 - 0.6 * k
    f = font(FONT_BIG, int(size)); b = f.getbbox(text); w, h = b[2] - b[0] + 60, b[3] - b[1] + 60
    lay = Image.new("RGBA", (w, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rectangle((4, 4, w - 4, h + 12), outline=col + (230,), width=8); d.text((30, 18 - b[1] + 10), text, font=f, fill=col + (230,))
    m = np.asarray(lay.split()[3], np.float32) * (0.75 + 0.25 * np.asarray(Image.fromarray((rng.random((h + 20, w)) * 255).astype(np.uint8)), np.float32) / 255)
    lay.putalpha(Image.fromarray(m.astype(np.uint8)))
    lay = lay.resize((int(w * sc), int((h + 20) * sc))).rotate(rot, Image.BILINEAR, expand=True)
    lay.putalpha(lay.split()[3].point(lambda v: int(v * min(1, k * 1.5))))
    img.alpha_composite(lay, (int(cx - lay.width / 2), int(cy - lay.height / 2)))

def airliner(d, s, x, y, L, col, ang=0):
    ca, sa = math.cos(ang), math.sin(ang)
    def P(px, py): return ((x + px * ca - py * sa) * s, (y + px * sa + py * ca) * s)
    d.polygon([P(-L * .5, -L * .035), P(L * .42, -L * .04), P(L * .5, 0), P(L * .42, L * .04), P(-L * .5, L * .035)], fill=col)
    d.polygon([P(-L * .02, 0), P(-L * .2, -L * .42), P(-L * .1, -L * .42), P(L * .16, 0)], fill=col)
    d.polygon([P(-L * .02, 0), P(-L * .2, L * .42), P(-L * .1, L * .42), P(L * .16, 0)], fill=col)
    d.polygon([P(-L * .5, 0), P(-L * .44, -L * .16), P(-L * .38, -L * .16), P(-L * .34, 0)], fill=col)
    d.polygon([P(-L * .5, 0), P(-L * .44, L * .16), P(-L * .38, L * .16), P(-L * .34, 0)], fill=col)

def night(arr, t, tint=(10, 14, 30)):
    arr[:] = grad(tint, (2, 2, 6), 1.0)
    r = np.random.default_rng(9)
    def stars(d, s):
        for _ in range(90):
            x, y = r.uniform(0, W), r.uniform(0, H * 0.7); d.ellipse(((x - 2) * s, (y - 2) * s, (x + 2) * s, (y + 2) * s), fill=(200, 200, 220))
    arr[:] = screen(arr, sharp_img(stars) * 0.5)

def crosshair(d, s, x, y, r, col):
    d.ellipse(((x - r) * s, (y - r) * s, (x + r) * s, (y + r) * s), outline=col, width=max(1, int(5 * s)))
    for a, b in [((x - r * 1.4, y), (x - r * 0.5, y)), ((x + r * 0.5, y), (x + r * 1.4, y)), ((x, y - r * 1.4), (x, y - r * 0.5)), ((x, y + r * 0.5), (x, y + r * 1.4))]:
        d.line([(a[0] * s, a[1] * s), (b[0] * s, b[1] * s)], fill=col, width=max(1, int(5 * s)))

def s_hook(t, arr, img, u):
    night(arr, u)
    x = 540 + 30 * math.sin(u * 0.5); y = 820 + 14 * math.sin(u * 0.9)
    arr[:] = screen(arr, glow_img(lambda d, s: airliner(d, s, x, y, 760, (90, 110, 150), -0.05), 40) * 0.5)
    arr[:] = screen(arr, sharp_img(lambda d, s: airliner(d, s, x, y, 760, (225, 230, 240), -0.05)))
    arr[:] = screen(arr, glow_img(lambda d, s: crosshair(d, s, x + 20, y, 150, (255, 60, 50)), 14, 2) * 1.2)
    arr[:] = screen(arr, sharp_img(lambda d, s: crosshair(d, s, x + 20, y, 150, (255, 80, 70))))
    out = [lambda: label(img, t, 0.0, "OPERATION NORTHWOODS", 210, 112, WHITE, "A REAL 1962 U.S. MILITARY PLAN  ·  RECREATION", AMBER),
           lambda: stamp(img, 0, -1, "TOP SECRET", 540, 1480, 90, -8)]
    if 0 < t < TOTAL - 5: out.append(lambda: stamp(img, t, wt(1, 1), "BLAME: CUBA", 540, 1650, 80, 6))
    return out

def s_real(t, arr, img, t0):
    lt = t - t0; desk(arr, t)
    k = eout(lt / 0.6)
    return [lambda: place(img, MEMO, 540, 860 + (1 - k) * 700, 0.82, 3 - 2 * k),
            lambda: stamp(img, t, wt(2, 1), "DECLASSIFIED", 560, 640, 100, -14)]

def s_memo(t, arr, img, t0):
    lt = t - t0; desk(arr, t)
    sc = 1.25 + 0.2 * ease(lt / 7); cy = 1150 - 380 * ease(lt / 7)
    def strip():
        lay = Image.new("RGBA", (W, 160), (0, 0, 0, 185)); img.alpha_composite(lay, (0, 160))
    out = [lambda: place(img, MEMO, 560, cy, sc, 1.5), strip]
    out.append(lambda: tag(img, t, ps(4), "SIGNED: GEN. L. L. LEMNITZER", (70, 240), AMBER, 42))
    out.append(lambda: tag(img, t, t0 + 0.3, "13 MARCH 1962  ·  TO: SECRETARY OF DEFENSE", (70, 180), WHITE, 32))
    return out

CUBA = [(300, 1020), (380, 990), (470, 985), (560, 1000), (650, 1030), (730, 1060), (800, 1095), (860, 1110), (840, 1130), (760, 1125), (690, 1110), (600, 1080), (520, 1060), (430, 1050), (350, 1050), (290, 1040)]
FLA = [(430, 360), (560, 360), (585, 420), (610, 520), (640, 620), (660, 720), (650, 800), (610, 830), (575, 790), (545, 700), (510, 620), (470, 560), (440, 470)]
def s_map(t, arr, img, t0):
    lt = t - t0
    arr[:] = grad((24, 40, 52), (10, 20, 30), 1)
    g = ((np.sin(xx / 40) > 0.97) | (np.sin(yy / 40) > 0.97))[..., None] * 18.0; arr += g
    land = sharp_img(lambda d, s: (d.polygon([(x * s, y * s) for x, y in CUBA], fill=(190, 170, 130)), d.polygon([(x * s, y * s) for x, y in FLA], fill=(160, 150, 120))))
    m = land.sum(2, keepdims=True) > 0; arr[:] = np.where(m, land * (0.85 + 0.15 * _tex_m), arr)
    k = eout((lt - 0.3) / 1.2)
    def arrow(d, s):
        x0, y0, x1, y1 = 600, 820, 590, 990; xe, ye = x0 + (x1 - x0) * k, y0 + (y1 - y0) * k
        d.line((x0 * s, y0 * s, xe * s, ye * s), fill=STAMP, width=max(1, int(16 * s)))
        d.polygon([((xe - 30) * s, (ye - 30) * s), ((xe + 30) * s, (ye - 30) * s), (xe * s, (ye + 20) * s)], fill=STAMP)
    arr[:] = screen(arr, glow_img(arrow, 20) * 0.8); arr[:] = np.where(sharp_img(arrow).sum(2, keepdims=True) > 0, sharp_img(arrow), arr)
    return [lambda: tag(img, t, t0 + 0.1, "FLORIDA", (680, 560), WHITE, 40), lambda: tag(img, t, t0 + 0.1, "CUBA", (420, 1140), WHITE, 44),
            lambda: label(img, t, wt(5, 4), "GOAL: INVADE", 180, 120, STAMP, "ILLUSTRATIVE MAP", WHITE)]
_tex_m = np.asarray(Image.fromarray((rng.random((H // 8, W // 8)) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), np.float32)[..., None] / 255

def ship(d, s, x, y, L, col):
    d.polygon([((x - L / 2) * s, y * s), ((x + L / 2) * s, y * s), ((x + L * 0.42) * s, (y + L * 0.1) * s), ((x - L * 0.45) * s, (y + L * 0.1) * s)], fill=col)
    d.rectangle(((x - L * 0.15) * s, (y - L * 0.12) * s, (x + L * 0.12) * s, y * s), fill=col)
    d.rectangle(((x - L * 0.04) * s, (y - L * 0.25) * s, (x + L * 0.0) * s, (y - L * 0.12) * s), fill=col)
def boom(arr, t, t0, x, y, R=420):
    if t < t0: return
    k = (t - t0); a = math.exp(-k * 0.9)
    arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse(((x - R * (0.4 + k)) * s, (y - R * (0.3 + k * 0.7)) * s, (x + R * (0.4 + k)) * s, (y + R * 0.2) * s), fill=(255, 140, 40)), 80) * 1.6 * a)
    arr[:] = screen(arr, glow_img(lambda d, s: d.ellipse(((x - R * 0.25) * s, (y - R * 0.3) * s, (x + R * 0.25) * s, (y + R * 0.1) * s), fill=(255, 230, 160)), 30) * 1.4 * a)
def s_ship(t, arr, img, t0):
    lt = t - t0; night(arr, t, (14, 18, 34))
    sea = 1000; arr[sea:] = np.array([8, 14, 24], np.float32) * (0.8 + 0.4 * np.sin(yy[sea:, :, None] * 0.15 + xx[sea:, :, None] * 0.01 + t * 2) ** 2)
    sx = 520 + 20 * lt
    arr[:] = np.where(sharp_img(lambda d, s: ship(d, s, sx, sea - 10, 700, (255, 255, 255))).sum(2, keepdims=True) > 0, 12.0, arr)
    boom(arr, t, wt(6, 1), sx, sea - 60)
    return [lambda: tag(img, t, t0 + 0.2, "GUANTANAMO BAY  ·  PROPOSED", (70, 240), AMBER, 42), lambda: stamp(img, t, wt(6, 9), "BLAME CUBA", 540, 1560, 80, -6)]

def s_city(t, arr, img, t0):
    lt = t - t0; arr[:] = grad((50, 14, 14), (6, 2, 2), 1)
    r = np.random.default_rng(4)
    def sky(d, s):
        x = -20
        while x < W + 40:
            w = r.uniform(50, 120); h = r.uniform(160, 560); d.rectangle(((x - 20 * lt) * s, (1150 - h) * s, (x - 20 * lt + w) * s, 1150 * s), fill=(255, 255, 255)); x += w + r.uniform(2, 14)
    m = sharp_img(sky).sum(2, keepdims=True) > 0; arr[:] = np.where(m, np.array([12, 8, 8], np.float32), arr)
    arr[1150:] = 6
    def pin(d, s, x, y):
        d.ellipse(((x - 30) * s, (y - 30) * s, (x + 30) * s, (y + 30) * s), fill=STAMP); d.polygon([((x - 22) * s, (y + 16) * s), ((x + 22) * s, (y + 16) * s), (x * s, (y + 70) * s)], fill=STAMP)
    k2 = wt(7, 7)
    arr[:] = screen(arr, glow_img(lambda d, s: (pin(d, s, 300, 560), pin(d, s, 780, 470) if t > k2 else None), 20) * 0.9)
    arr[:] = screen(arr, sharp_img(lambda d, s: (pin(d, s, 300, 560), pin(d, s, 780, 470) if t > k2 else None)))
    return [lambda: tag(img, t, t0 + 0.1, "MIAMI", (240, 650), WHITE, 44), lambda: tag(img, t, k2, "WASHINGTON", (650, 560), WHITE, 44),
            lambda: label(img, t, t0 + 0.2, "FAKE TERROR CAMPAIGN", 180, 104, STAMP, "PROPOSED IN THE MEMO", WHITE)]

def s_swap(t, arr, img, t0):
    lt = t - t0; desk(arr, t, 0.6)
    pp = ps(9)
    if t < pp - 0.1:
        k = ease((lt - 0.9) / 0.8)
        arr[:] = screen(arr, sharp_img(lambda d, s: airliner(d, s, 540, 620, 600, (230, 230, 235))) * (1 - k))
        def wire(d, s):
            airliner(d, s, 540, 620, 600, (90, 230, 255)); airliner(d, s, 540, 620, 560, (0, 0, 0))
        arr[:] = screen(arr, glow_img(wire, 10, 2) * k + sharp_img(wire) * k)
        return [lambda: tag(img, t, t0 + 0.1, "CHARTER FLIGHT", (70, 240), WHITE, 44),
                lambda: tag(img, t, t0 + 1.0, "→ SWAPPED FOR A REMOTE-CONTROLLED DUPLICATE", (70, 300), CYAN, 32)]
    return [lambda: place(img, MANIFEST, 540, 720, 1.0, -2 + 1.5 * ease((t - pp) / 2)),
            lambda: stamp(img, t, wt(9, 3), "FAKE NAMES", 560, 1480, 80, 8)]

def s_drone(t, arr, img, t0):
    lt = t - t0
    arr[:] = grad((10, 22, 32), (2, 6, 10), 1)
    land = sharp_img(lambda d, s: d.polygon([((x - 300) * 1.4 * s + 120 * s, (y - 800) * 1.4 * s) for x, y in CUBA], fill=(90, 80, 60)))
    arr[:] = np.where(land.sum(2, keepdims=True) > 0, land, arr)
    bl = wt(10, 8); k = min(1, lt / max(0.5, bl - t0))
    x = -100 + 760 * k; y = 520 + 140 * k
    if t < bl:
        def wire(d, s):
            airliner(d, s, x, y, 360, (90, 230, 255), 0.2); airliner(d, s, x, y, 330, (0, 0, 0), 0.2)
        arr[:] = screen(arr, glow_img(wire, 10, 2) + sharp_img(wire))
    boom(arr, t, bl, x, y + 40, 300)
    return [lambda: tag(img, t, wt(10, 5), "MAYDAY  MAYDAY  MAYDAY", (70, 240), STAMP, 48),
            lambda: tag(img, t, t0 + 0.1, "DRONE OVER CUBA  ·  RECREATION", (70, 180), CYAN, 32)]

def s_question(t, arr, img, t0):
    lt = t - t0
    arr[:] = grad((14, 30, 16), (2, 4, 2), 1); arr[:, 540:] = grad((40, 8, 8), (4, 1, 1), 1)[:, 540:]
    arr[:, 536:544] = 210
    yk = wt(11, 7)
    return [lambda: label(img, t, yk - 0.05, "YES", 560, 200, (120, 255, 140), None) if False else stamp(img, t, yk, "YES", 280, 760, 170, -6, (90, 220, 110)),
            lambda: stamp(img, t, yk + 0.4, "NO", 810, 760, 170, 6, (230, 60, 50)),
            lambda: label(img, t, wt(11, 9), "COMMENT ONE WORD", 210, 110, AMBER, "WOULD THEY HAVE DONE IT?", WHITE)]

def s_funeral(t, arr, img, t0):
    lt = t - t0; desk(arr, t)
    sc = 1.7; cx = 560 - 0; cy = 520 + 40 * ease(lt / 3)
    def hl():
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        k = ease((lt - 0.6) / 0.6); d.rectangle((60, 940, 60 + int(960 * k), 1010), fill=AMBER + (110,)); img.alpha_composite(lay)
    return [lambda: place(img, MEMO, cx, cy, sc, 0.8, dy=-0), hl, lambda: tag(img, t, t0 + 0.1, "FROM THE MEMO (RECREATED)", (70, 180), WHITE, 32)]

def s_reject(t, arr, img, t0):
    desk(arr, t)
    return [lambda: place(img, MEMO, 540, 820, 0.8, -2), lambda: stamp(img, t, wt(13, 2), "REJECTED", 540, 700, 140, -14)]

def s_archive(t, arr, img, t0):
    lt = t - t0; desk(arr, t, 0.4)
    def boxes(d, s):
        for r_ in range(4):
            for c in range(4):
                x = 90 + c * 230 - 30 * lt; y = 380 + r_ * 200
                d.rectangle((x * s, y * s, (x + 210) * s, (y + 180) * s), fill=(150, 120, 80)); d.rectangle(((x + 70) * s, (y + 70) * s, (x + 140) * s, (y + 100) * s), fill=(230, 220, 190))
    arr[:] = np.where(sharp_img(boxes).sum(2, keepdims=True) > 0, sharp_img(boxes) * 0.7, arr)
    yr = int(1962 + 35 * eout((t - ps(14)) / 2.5)) if t > ps(14) else 1962
    return [lambda: label(img, t, t0 + 0.1, str(yr), 1330, 180, AMBER, "35 YEARS SECRET", WHITE),
            lambda: tag(img, t, ps(15), "RELEASED 1997  ·  JFK ASSASSINATION RECORDS", (70, 240), WHITE, 34)]

def s_end(t, arr, img, t0):
    lt = t - t0; desk(arr, t, 1 - 0.6 * ease(lt / 3))
    return [lambda: place(img, MEMO, 540, 900 - 200 * ease(lt / 3), 1.1 + 0.6 * ease(lt / 3.5), 0.5)]

def s_loop(t, arr, img, t0):
    u = t - TOTAL
    out = s_hook(t, arr, img, u)
    a = 1 - ease((t - (TOTAL - 0.35)) / 0.3)
    def endtxt():
        if t < t0 + 0.2: return
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); k = eout((t - t0 - 0.2) / 0.3)
        def c(y, s, f, col):
            b = d.textbbox((0, 0), s, font=f); d.text(((W - (b[2] - b[0])) // 2, y), s, font=f, fill=col + (int(255 * k),), stroke_width=6, stroke_fill=(0, 0, 0, int(220 * k)))
        d.rounded_rectangle((90, 1580, 990, 1840), radius=30, fill=(0, 0, 0, int(170 * k)))
        c(1610, "FOLLOW FOR EPISODE 025", font(FONT_BIG, 100), AMBER)
        c(1750, "REAL STORIES. UNANSWERED QUESTIONS.", font(FONT_SMB, 40), WHITE)
        lay.putalpha(lay.split()[3].point(lambda v: int(v * a))); img.alpha_composite(lay)
    return out + [endtxt]

def ZOOM(t, a, b, lt, si):
    if si == 0: return 1.005 + 0.05 * ease(t / 7)
    if si == len(SC) - 1: return 1.005 + 0.03 * (1 - ease((t - a) / (b - a)))
    return 1.005 + 0.06 * ease(lt / max(1, b - a)) + 0.004 * math.sin(t * 1.3)

LOOP0 = TOTAL - 2.3
_B = [0.0, ps(2) - 0.2, ps(3) - 0.2, ps(5) - 0.2, ps(6) - 0.2, ps(7) - 0.2, ps(8) - 0.2, ps(10) - 0.2, ps(11) - 0.2, ps(12) - 0.2, ps(13) - 0.2, ps(14) - 0.2, ps(16) - 0.2, LOOP0, TOTAL]
_F = [lambda t, a, i: s_hook(t, a, i, t), s_real, s_memo, s_map, s_ship, s_city, s_swap, s_drone, s_question, s_funeral, s_reject, s_archive, s_end, s_loop]
SC = [(_B[j], _B[j + 1], (_F[0] if j == 0 else (lambda f, t0: (lambda t, a, i: f(t, a, i, t0)))(_F[j], _B[j]))) for j in range(len(_F))]
IMPACTS = [wt(1, 1), wt(2, 1), wt(6, 1), wt(10, 8), wt(13, 2)]
