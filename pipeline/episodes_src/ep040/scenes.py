# ---------------- Ep 040 scenes: UVB-76 "The Buzzer" - dark storm room, Soviet shortwave receiver with candle-orange dial, oscilloscope buzz, antenna masts in fog ----------------
WJ = json.load(open("words.json"))
def wt(i, k): return WJ[str(i)][k][0]
HL = set("radio buzzed 25 times minute 40 years shortwave 4625 uvb76 buzzer recorded 1982 buzzing stops voice strange words buzz returns 2001 voices behind open microphone channel marker doomsday signal comment one word experts russian military november silent two hours came back right now".split())
REDW = {"stops", "doomsday", "silent", "military"}
ORG = (255, 140, 40); MET = (34, 31, 28)
def PP(pts, s):
    if isinstance(pts[0], (int, float, np.floating)): return [v * s for v in pts]
    return [(x * s, y * s) for x, y in pts]
def paint(arr, fn, col, a=1.0):
    m = sharp_img(lambda d, s: fn(d, s, (255, 255, 255)))[..., :1] / 255 * a
    arr[:] = arr * (1 - m) + m * np.array(col, np.float32)
def glow(arr, fn, col, blur=40, k=1.0):
    g = glow_img(lambda d, s: fn(d, s, (255, 255, 255)), blur)[..., :1] / 255
    arr[:] = screen(arr, g * np.array(col, np.float32) * k)
def fin_(arr, t):
    r = np.random.default_rng(int(t * 30)); arr += r.normal(0, 2.0, (1, 1, 1))
def big(img, t, t0, text, x, y, size, col, t1=None, stroke=(0, 0, 0)):
    if t < t0 or (t1 is not None and t > t1): return
    k = 1.0 if t0 < 0 else eout((t - t0) / 0.15); sc = 1.4 - 0.4 * k
    f = font(FONT_BIG, size); b = f.getbbox(text); lay = Image.new("RGBA", (b[2] + 40, b[3] + 40), (0, 0, 0, 0))
    ImageDraw.Draw(lay).text((20, 10), text, font=f, fill=col + (255,), stroke_width=8, stroke_fill=stroke + (235,))
    lay = lay.resize((int(lay.width * sc), int(lay.height * sc)))
    lay.putalpha(lay.split()[3].point(lambda v: int(v * min(1, k * 1.4))))
    img.alpha_composite(lay, (int(x - lay.width / 2), int(y - lay.height / 2)))
def hud(img, t):
    d = ImageDraw.Draw(img); f = font(FONT_SMB, 32)
    if int(t * 2) % 2 == 0: d.ellipse((92, 112, 116, 136), fill=RED + (255,))
    d.text((130, 106), "CASE FILE · XOCHIMILCO · RECREATION", font=f, fill=WHITE + (230,), stroke_width=3, stroke_fill=(0, 0, 0, 200))
def tg(img, t, t0, text, y=170, col=AMBER):
    if t < t0: return
    n = int(len(text) * min(1, (t - t0) / 0.45)); ImageDraw.Draw(img).text((96, y), text[:n], font=font(FONT_SMB, 36), fill=col + (255,), stroke_width=3, stroke_fill=(0, 0, 0, 220))

def fin_(arr, t):
    r = np.random.default_rng(int(t * 30)); arr += r.normal(0, 2.2, (1, 1, 1))
OFF = [(wt(3, 2), wt(5, 6) + 0.1), (wt(9, 5), ps(10) + 0.5)]
BP = TOTAL / round(TOTAL / 2.4)
def BUZZ(t):
    for a, b in OFF:
        if a <= t < b: return 0.0
    ph = (t % BP)
    return 1.0 if ph < BP / 2 else 0.0
def room(arr, t, top=(10, 11, 16), bot=(26, 20, 18)):
    arr[:] = grad(top, bot)
    if int(t * 7) % 53 == 0: arr[:] = screen(arr, np.full((1, 1, 3), 60, np.float32))  # lightning flicker
    for j in range(2):
        x = ((t * (30 + j * 14) + j * 500) % 1700) - 320
        glow(arr, lambda d, s, c, x=x, j=j: d.ellipse(PP((x, 1350 + j * 200, x + 800, 1650 + j * 200), s), fill=c), (60, 60, 70), 90, 0.45)
    snow(arr, t, speed=0.2, drift=(0.05, 0.25), bright=0.25, color=(170, 160, 150))
def radio(arr, t, cx=540, cy=870, sc=0.8, f=4625, lit=1.0):
    def P(x, y): return (cx + x * sc, cy + y * sc)
    def body(d, s, c): d.rounded_rectangle(PP((*P(-480, -330), *P(480, 330)), s), radius=int(40 * sc * s), fill=c)
    glow(arr, body, ORG, 50, 0.25 * lit); paint(arr, body, MET)
    def win(d, s, c): d.rectangle(PP((*P(-420, -270), *P(420, -40)), s), fill=c)
    paint(arr, win, (int(120 * lit) + 20, int(60 * lit) + 12, 14)); glow(arr, win, ORG, 30, 0.5 * lit)
    def ticks(d, s, c):
        fs = font(FONT_SMB, max(8, int(30 * sc * s)))
        for k in range(41):
            x = -400 + k * 20; L = 40 if k % 5 == 0 else 20
            d.line(PP([P(x, -250), P(x, -250 + L)], s), fill=c, width=max(1, int(3 * s)))
            if k % 10 == 0: d.text(PP(P(x - 36, -190), s), str(4000 + k * 25), font=fs, fill=c)
    paint(arr, ticks, (40, 20, 8), 0.9)
    nx = -400 + (f - 4000) / 1000 * 800
    def needle(d, s, c): d.line(PP([P(nx, -275), P(nx, -35)], s), fill=c, width=max(1, int(8 * sc * s)))
    glow(arr, needle, (255, 60, 40), 16, 1.0); paint(arr, needle, (255, 70, 50))
    def grille(d, s, c):
        for k in range(9): d.line(PP([P(-140, 20 + k * 30), P(140, 20 + k * 30)], s), fill=c, width=max(1, int(8 * sc * s)))
    paint(arr, grille, (14, 12, 11))
    for kx, rot in ((-300, t * 0.4), (300, -t * 0.25)):
        def knob(d, s, c, kx=kx): d.ellipse(PP((*P(kx - 95, 60), *P(kx + 95, 250)), s), fill=c)
        paint(arr, knob, (20, 18, 16)); glow(arr, knob, ORG, 20, 0.2 * lit)
        def mark(d, s, c, kx=kx, rot=rot): d.line(PP([P(kx, 155), P(kx + 80 * math.sin(rot), 155 - 80 * math.cos(rot))], s), fill=c, width=max(1, int(8 * sc * s)))
        paint(arr, mark, (230, 200, 160))
    lamp = BUZZ(t)
    def led(d, s, c): d.ellipse(PP((*P(400, 260), *P(440, 300)), s), fill=c)
    glow(arr, led, (255, 40, 30), 18, 1.2 * lamp); paint(arr, led, (90 + 165 * lamp, 20, 20))
def scope(arr, t, x0=90, y0=1400, w=900, h=260, mode="buzz", col=(255, 160, 60)):
    def frame_(d, s, c): d.rounded_rectangle(PP((x0, y0, x0 + w, y0 + h), s), radius=int(18 * s), fill=c)
    paint(arr, frame_, (6, 10, 8), 0.85)
    def grid(d, s, c):
        for k in range(1, 6): d.line(PP([(x0 + k * w / 6, y0), (x0 + k * w / 6, y0 + h)], s), fill=c, width=1)
        d.line(PP([(x0, y0 + h / 2), (x0 + w, y0 + h / 2)], s), fill=c, width=1)
    paint(arr, grid, (40, 60, 50), 0.6)
    n = 160; pts = []
    for k in range(n + 1):
        x = x0 + k * w / n; tt = t - (n - k) * 0.004
        if mode == "flat": a = 0.03 * math.sin(k * 0.9 + t * 40)
        elif mode == "voice": a = 0.8 * math.sin(k * 0.45 + t * 25) * abs(math.sin(k * 0.08 + t * 6)) * (0.4 + 0.6 * abs(math.sin(t * 9)))
        else:
            b = BUZZ(t); a = b * (0.85 * (((k * 0.37 + t * 60) % 2) - 1) + 0.15 * math.sin(k * 3.1)) + 0.03 * math.sin(k + t * 30)
        pts.append((x, y0 + h / 2 - a * h * 0.42))
    def line(d, s, c): d.line(PP(pts, s), fill=c, width=max(1, int(5 * s)))
    glow(arr, line, col, 14, 1.0); paint(arr, line, tuple(min(255, v + 60) for v in col))
def mast(arr, t, x, base, h, k=1.0):
    def m(d, s, c):
        d.line(PP([(x - 60, base), (x, base - h), (x + 60, base)], s), fill=c, width=int(6 * s) + 1)
        for j in range(1, 10):
            y = base - h * j / 10; ww = 60 * (1 - j / 10)
            d.line(PP([(x - ww, y), (x + ww, y - h / 10)], s), fill=c, width=int(3 * s) + 1); d.line(PP([(x + ww, y), (x - ww, y - h / 10)], s), fill=c, width=int(3 * s) + 1)
    paint(arr, m, (8, 8, 10))
    if int(t * 1.5 + x) % 2 == 0:
        glow(arr, lambda d, s, c: d.ellipse(PP((x - 14, base - h - 14, x + 14, base - h + 14), s), fill=c), (255, 40, 30), 24, 1.4 * k)
def hud(img, t):
    d = ImageDraw.Draw(img); f = font(FONT_SMB, 32)
    if int(t * 2) % 2 == 0: d.ellipse((92, 112, 116, 136), fill=RED + (255,))
    d.text((130, 106), "4625 kHz · SOUND RECREATED", font=f, fill=WHITE + (230,), stroke_width=3, stroke_fill=(0, 0, 0, 200))
def tg(img, t, t0, text, y=170, col=AMBER):
    if t < t0: return
    n = int(len(text) * min(1, (t - t0) / 0.45)); ImageDraw.Draw(img).text((96, y), text[:n], font=font(FONT_SMB, 36), fill=col + (255,), stroke_width=3, stroke_fill=(0, 0, 0, 220))

# ---------------- hook / loop target: close-up of the receiver, buzzing ----------------
def s_hook(t, arr, img, u):
    room(arr, t); radio(arr, t, 540, 900, 1.0 + 0.04 * max(u, 0)); scope(arr, t, 90, 1420, 900, 260)
    fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, -1, "25 BUZZES", 540, 260, 190, WHITE), lambda: big(img, t, -1, "A MINUTE", 540, 450, 170, AMBER)]
def s_freq(t, arr, img, t0):
    lt = t - t0; f = 4100 + 525 * eout(lt / 1.6)
    room(arr, t); radio(arr, t, 540 - 220 * ease(lt / 3), 930, 1.55, f); fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, t0 + 0.2, f"{int(f)} kHz", 540, 300, 170, AMBER, t1=wt(1, 2)),
            lambda: big(img, t, wt(1, 2), "UVB-76", 540, 300, 210, WHITE), lambda: big(img, t, wt(1, 4), "THE BUZZER", 540, 1500, 150, RED)]
def reel(arr, t, cx, cy, r, sp):
    def rr(d, s, c):
        d.ellipse(PP((cx - r, cy - r, cx + r, cy + r), s), outline=c, width=int(16 * s) + 1)
        for k in range(3):
            a = t * sp + k * 2.094; d.line(PP([(cx, cy), (cx + r * 0.9 * math.cos(a), cy + r * 0.9 * math.sin(a))], s), fill=c, width=int(14 * s) + 1)
    glow(arr, rr, ORG, 25, 0.5); paint(arr, rr, (150, 120, 90))
def s_1982(t, arr, img, t0):
    lt = t - t0; room(arr, t, (14, 12, 12), (30, 22, 16))
    paint(arr, lambda d, s, c: d.rounded_rectangle(PP((90, 560, 990, 1150), s), radius=int(30 * s), fill=c), MET)
    reel(arr, t, 320, 830, 190, 3.0); reel(arr, t, 760, 830, 190, 3.0)
    paint(arr, lambda d, s, c: d.line(PP([(320, 1020), (540, 1080), (760, 1020)], s), fill=c, width=int(6 * s) + 1), (60, 40, 30))
    scope(arr, t, 90, 1420, 900, 220); fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(2, 4), "1982", 540, 330, 260, AMBER), lambda: tg(img, t, t0 + 0.2, "EARLIEST KNOWN RECORDING", 1700, WHITE)]
def s_stop(t, arr, img, t0):
    lt = t - t0; room(arr, t, (6, 6, 9), (14, 12, 12)); radio(arr, t, 540, 900, 1.0 + 0.08 * lt, lit=max(0.15, 1 - lt * 0.6) if t > wt(3, 2) else 1.0)
    scope(arr, t, 90, 1420, 900, 260, "buzz", (255, 70, 50)); fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(3, 2), "SILENCE", 540, 330, 220, RED)]
def s_voice(t, arr, img, t0):
    lt = t - t0; room(arr, t, (6, 8, 12), (12, 16, 22))
    def spk(d, s, c): d.ellipse(PP((240, 520, 840, 1120), s), fill=c)
    paint(arr, spk, (20, 18, 16)); glow(arr, spk, (90, 230, 255), 40, 0.3 + 0.3 * abs(math.sin(t * 9)))
    def gr(d, s, c):
        for k in range(15): d.line(PP([(280, 560 + k * 37), (800, 560 + k * 37)], s), fill=c, width=int(10 * s) + 1)
    paint(arr, gr, (8, 8, 8), 0.8)
    scope(arr, t, 90, 1420, 900, 260, "voice", (90, 230, 255)); fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(4, 0), "M-D-ZH-B", 540, 330, 200, CYAN), lambda: tg(img, t, t0, "— RADIO OPERATOR (VOICE RECREATED) —", 1720, CYAN)]
WORDS = ["MDZhB 48 445 ZHUBOSHIP", "MDZhB 89 135 VADLAMRIS", "MDZhB 21 470 NEZHDOKOT", "MDZhB 63 818 PUTOLETKA"]
def s_words(t, arr, img, t0):
    lt = t - t0; room(arr, t, (14, 12, 10), (34, 26, 18))
    def paper(d, s, c): d.polygon(PP([(160, 500), (940, 540), (900, 1160), (130, 1120)], s), fill=c)
    paint(arr, paper, (190, 175, 145)); glow(arr, paper, ORG, 60, 0.25)
    def txt(d, s, c):
        fs = font(FONT_SMB, int(40 * s)); n = int(lt / 0.6) + 1
        for k, w_ in enumerate(WORDS[:n]): d.text(PP((200, 600 + k * 120 + k * 6), s), w_, font=fs, fill=c)
    paint(arr, txt, (30, 22, 18)); scope(arr, t, 90, 1420, 900, 220, "buzz" if t > wt(5, 6) else "flat"); fin_(arr, t)
    return [lambda: hud(img, t), lambda: tg(img, t, t0, "RECREATION · EXAMPLE WORDS, NOT REAL LOGS", 1700, WHITE),
            lambda: big(img, t, wt(5, 6), "BUZZ IS BACK", 540, 330, 160, AMBER)]
def s_mic(t, arr, img, t0):
    lt = t - t0; room(arr, t, (8, 8, 12), (20, 16, 14))
    def mic(d, s, c):
        d.rounded_rectangle(PP((420, 520, 660, 960), s), radius=int(120 * s), fill=c)
        d.rectangle(PP((525, 960, 555, 1300), s), fill=c); d.rectangle(PP((380, 1300, 700, 1340), s), fill=c)
    glow(arr, mic, ORG, 40, 0.7); paint(arr, mic, (40, 36, 34))
    paint(arr, lambda d, s, c: [d.line(PP([(440, 580 + k * 40), (640, 580 + k * 40)], s), fill=c, width=int(5 * s) + 1) for k in range(9)], (90, 80, 70))
    if int(t * 2) % 2 == 0: glow(arr, lambda d, s, c: d.ellipse(PP((600, 470, 640, 510), s), fill=c), (255, 40, 30), 20, 1.5)
    fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(6, 1), "2001", 540, 300, 240, AMBER, t1=wt(6, 9)), lambda: big(img, t, wt(6, 9), "OPEN MIC?", 540, 300, 200, RED)]
def s_question(t, arr, img, t0):
    lt = t - t0; room(arr, t); radio(arr, t, 540, 900, 1.0 + 0.04 * lt)
    arr[:, :W // 2] *= np.array([1.35, 0.85, 0.55], np.float32); arr[:, W // 2:] *= np.array([0.6, 0.85, 1.4], np.float32)
    fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(7, 0), "MARKER", 540, 260, 200, AMBER), lambda: big(img, t, wt(7, 2), "OR DOOMSDAY?", 540, 450, 170, CYAN),
            lambda: big(img, t, wt(7, 4), "COMMENT ONE WORD", 540, 1720, 110, AMBER)]
def s_military(t, arr, img, t0):
    lt = t - t0; room(arr, t, (12, 14, 20), (40, 30, 26))
    for x, h in ((200, 900), (540, 1200), (880, 1000)): mast(arr, t, x + 30 * math.sin(lt * 0.3), 1900, h)
    fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(8, 4), "RUSSIAN", 540, 300, 210, WHITE), lambda: big(img, t, wt(8, 5), "MILITARY?", 540, 500, 200, RED),
            lambda: tg(img, t, t0, "BELIEVED SITE: NEAR MOSCOW", 1700, AMBER)]
def s_silent(t, arr, img, t0):
    lt = t - t0; room(arr, t, (5, 5, 8), (12, 10, 10)); radio(arr, t, 540, 900, 1.0 + 0.06 * lt, lit=0.25 if t > wt(9, 5) else 1.0)
    scope(arr, t, 90, 1420, 900, 260, "buzz", (255, 70, 50)); fin_(arr, t)
    return [lambda: hud(img, t), lambda: big(img, t, wt(9, 2), "NOV 2026", 540, 300, 200, AMBER, t1=wt(9, 5)), lambda: big(img, t, wt(9, 5), "SILENT", 540, 300, 230, RED),
            lambda: big(img, t, wt(9, 8), "2 HOURS", 540, 490, 170, WHITE)]
LOOPCUT = 1.4
def s_loop(t, arr, img, t0):
    u = t - TOTAL
    if t < TOTAL - LOOPCUT:
        lt = t - t0; room(arr, t); radio(arr, t, 540, 900, 1.12 - 0.08 * ease(lt / 1.5)); scope(arr, t, 90, 1420, 900, 260); fin_(arr, t)
        return [lambda: hud(img, t), lambda: big(img, t, wt(10, 0), "IT CAME BACK", 540, 330, 170, AMBER)]
    out = s_hook(t, arr, img, u)
    a = 1 - ease((t - (TOTAL - 0.35)) / 0.3)
    def endtxt():
        if t < TOTAL - 2.1: return
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); k = eout((t - TOTAL + 2.1) / 0.3)
        def c(y, s, f, col):
            b = d.textbbox((0, 0), s, font=f); d.text(((W - (b[2] - b[0])) // 2, y), s, font=f, fill=col + (int(255 * k),), stroke_width=6, stroke_fill=(0, 0, 0, int(220 * k)))
        d.rounded_rectangle((40, 1560, 1040, 1830), radius=30, fill=(0, 0, 0, int(190 * k)))
        d.rectangle((530, 1600, 550, 1640), fill=(230, 215, 190, int(255 * k))); d.ellipse((533, 1576, 547, 1600), fill=(255, 190, 90, int(255 * k)))
        c(1650, "FOLLOW", font(FONT_BIG, 90), AMBER)
        c(1760, "NEW DECLASSIFIED CASE EVERY DAY", font(FONT_SMB, 42), WHITE)
        lay.putalpha(lay.split()[3].point(lambda v: int(v * a))); img.alpha_composite(lay)
    return out + [endtxt]
def ZOOM(t, a, b, lt, si):
    if si == 0: return 1.045 + 0.04 * ease(t / 5)
    if si == len(SC) - 1: return 1.005 + 0.04 * ease((t - TOTAL + 5) / 5)
    punch = 0.12 if int(lt / 1.5) % 2 else 0.0
    return 1.005 + punch + 0.04 * ease(lt / max(1, b - a))
_B = [0.0, ps(1) - 0.1, ps(2) - 0.1, ps(3) - 0.1, ps(4) - 0.15, ps(5) - 0.1, ps(6) - 0.15, ps(7) - 0.1, ps(8) - 0.1, ps(9) - 0.15, ps(10) - 0.1, TOTAL]
_F = [lambda t, a, i: s_hook(t, a, i, t), s_freq, s_1982, s_stop, s_voice, s_words, s_mic, s_question, s_military, s_silent, s_loop]
SC = [(_B[j], _B[j + 1], (_F[0] if j == 0 else (lambda f, t0: (lambda t, a, i: f(t, a, i, t0)))(_F[j], _B[j]))) for j in range(len(_F))]
IMPACTS = [wt(1, 4), wt(3, 2), wt(4, 0), wt(6, 9), wt(7, 2), wt(9, 5)]
