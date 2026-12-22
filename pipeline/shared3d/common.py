import cv2, sys
sys.path.insert(0, "/home/claude"); cv2.setNumThreads(1)
WJ = json.load(open("words.json"))
def wt(i, k): return WJ[str(i)][k][0]
ORG = (255, 140, 40); BLU = (120, 200, 255)
def big(img, t, t0, text, y=320, size=200, col=WHITE, t1=None, x=540, stroke=(0, 0, 0), mx=990):
    if t < t0 or (t1 is not None and t > t1): return
    k = 1.0 if t0 < 0 else eout((t - t0) / 0.15); sc = 1.4 - 0.4 * k
    f = font(FONT_BIG, size); b = f.getbbox(text)
    if b[2] > mx: f = font(FONT_BIG, int(size * mx / b[2])); b = f.getbbox(text)
    lay = Image.new("RGBA", (b[2] + 40, b[3] + 40), (0, 0, 0, 0))
    ImageDraw.Draw(lay).text((20, 10), text, font=f, fill=col + (255,), stroke_width=8, stroke_fill=stroke + (235,))
    if sc != 1: lay = lay.resize((max(1, int(lay.width * sc)), max(1, int(lay.height * sc))))
    lay.putalpha(lay.split()[3].point(lambda v: int(v * min(1, k * 1.4))))
    img.alpha_composite(lay, (max(0, int(x - lay.width / 2)), max(0, int(y - lay.height / 2))))
def tg(img, t, t0, text, y=1650, col=(200, 200, 190), x=70, size=30, center=False):
    if t < t0: return
    f = font(FONT_SMB, size); n = int(len(text) * min(1, (t - t0) / 0.4)) if t0 >= 0 else len(text)
    if center: x = x - f.getbbox(text)[2] / 2
    ImageDraw.Draw(img).text((x, y), text[:n], font=f, fill=col + (255,), stroke_width=3, stroke_fill=(0, 0, 0, 220))
REC = lambda img, t: tg(img, t, -1, "VISUAL RECREATION", 1660, (190, 190, 180), 70, 28)
def shots(t, cuts):
    j = max(i for i, c in enumerate(cuts) if t >= c or i == 0); return j, t - cuts[j]
def add(arr, fn, blur=0, k=1.0):
    arr[:] = screen(arr, (glow_img(fn, blur) if blur else sharp_img(fn)) * k)
def over(arr, fn):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); fn(ImageDraw.Draw(im)); m = np.asarray(im, np.float32); a = m[..., 3:] / 255; arr[:] = arr * (1 - a) + m[..., :3] * a
LOOPCUT = 1.6
def endtext(img, t):
    if t < TOTAL - 2.15: return
    a = 1 - ease((t - (TOTAL - 0.35)) / 0.3)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); k = eout((t - TOTAL + 2.15) / 0.3)
    def c(y, s, f, col):
        b = d.textbbox((0, 0), s, font=f); d.text(((W - (b[2] - b[0])) // 2, y), s, font=f, fill=col + (int(255 * k),), stroke_width=6, stroke_fill=(0, 0, 0, int(220 * k)))
    d.rounded_rectangle((40, 1470, 1040, 1740), radius=30, fill=(0, 0, 0, int(190 * k)))
    d.rectangle((530, 1510, 550, 1550), fill=(230, 215, 190, int(255 * k))); d.ellipse((533, 1486, 547, 1510), fill=(255, 190, 90, int(255 * k)))
    c(1560, "FOLLOW", font(FONT_BIG, 90), AMBER); c(1672, "NEW DECLASSIFIED CASE EVERY DAY", font(FONT_SMB, 42), WHITE)
    lay.putalpha(lay.split()[3].point(lambda v: int(v * a))); img.alpha_composite(lay)
def build(F, hook):
    B = [0.0] + [ps(i) - 0.10 for i in range(1, len(F))] + [TOTAL]
    return [(B[j], B[j + 1], (lambda f, t0: (lambda t, a, i: f(t, a, i, t0)))(F[j], B[j])) for j in range(len(F))]
