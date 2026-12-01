import sys
exec(open('render.py').read().split('def frame')[0])
def make(out, lines, pill):
    arr = np.zeros((H, W, 3), np.float32); img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    s_hook(0.5, arr, img, 0.5); arr *= VIG
    base = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA"); d = ImageDraw.Draw(base)
    for y, s, sz, col in lines:
        f = font(FONT_BIG, sz); b = d.textbbox((0, 0), s, font=f); d.text(((W - (b[2] - b[0])) // 2, y), s, font=f, fill=col, stroke_width=10, stroke_fill=(0, 0, 0))
    fs = font(FONT_SMB, 46); b = d.textbbox((0, 0), pill, font=fs); w = b[2] - b[0]
    d.rounded_rectangle(((W - w) // 2 - 30, 1760, (W + w) // 2 + 30, 1840), radius=14, fill=AMBER + (255,)); d.text(((W - w) // 2, 1772), pill, font=fs, fill=(10, 10, 10))
    base.convert("RGB").save(out, quality=90)
