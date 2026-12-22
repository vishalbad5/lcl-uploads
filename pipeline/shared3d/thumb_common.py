def finish(arr, lines, pill, out):
    arr *= np.clip(VIG + .15, 0, 1); base = Image.fromarray(np.clip(arr * 1.08, 0, 255).astype(np.uint8)).convert("RGBA"); d = ImageDraw.Draw(base)
    for y, s, sz, col in lines:
        f = font(FONT_BIG, sz); b = d.textbbox((0, 0), s, font=f)
        if b[2] - b[0] > 1000: f = font(FONT_BIG, int(sz * 1000 / (b[2] - b[0]))); b = d.textbbox((0, 0), s, font=f)
        d.text(((W - (b[2] - b[0])) // 2, y), s, font=f, fill=col, stroke_width=11, stroke_fill=(0, 0, 0))
    fs = font(FONT_SMB, 38); b = d.textbbox((0, 0), pill, font=fs); w = b[2] - b[0]
    d.rounded_rectangle(((W - w) // 2 - 30, 1745, (W + w) // 2 + 30, 1825), radius=14, fill=(0, 0, 0, 255)); d.text(((W - w) // 2, 1760), pill, font=fs, fill=WHITE)
    base.convert("RGB").save(out, quality=90)
