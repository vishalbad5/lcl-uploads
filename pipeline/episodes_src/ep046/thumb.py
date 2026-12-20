exec(open('render.py').read().split('def frame')[0])
arr = np.zeros((H, W, 3), np.float32); arr[:] = grad((6, 8, 18), (0, 0, 4), 0.8); snow(arr, 1.0, 0.03, bright=0.5)
SY0_ = SY0
spectro(arr, 2.6, gain=1.6, zoom=1.1)
arr *= np.clip(VIG + 0.15, 0, 1)
base = Image.fromarray(np.clip(arr * 1.1, 0, 255).astype(np.uint8)).convert("RGBA"); d = ImageDraw.Draw(base)
def c(y, s, f, col):
    b = d.textbbox((0, 0), s, font=f); d.text(((W - (b[2] - b[0])) // 2, y), s, font=f, fill=col, stroke_width=10, stroke_fill=(0, 0, 0))
c(120, "A VOICE", font(FONT_BIG, 230), AMBER); c(1230, "UNDER THE SEA?", font(FONT_BIG, 150), WHITE); c(1430, "2 MIN 43 SEC", font(FONT_BIG, 120), CYAN)
fs = font(FONT_SMB, 40); s = "EP 046 · NOAA 1999 · SOUND RECREATED"; b = d.textbbox((0, 0), s, font=fs); w = b[2] - b[0]
d.rounded_rectangle(((W - w) // 2 - 30, 1765, (W + w) // 2 + 30, 1845), radius=14, fill=(0, 0, 0, 255)); d.text(((W - w) // 2, 1777), s, font=fs, fill=WHITE)
im = base.convert("RGB"); im.save("thumb_ep046_9x16.jpg", quality=90)
ig = Image.new("RGB", (1080, 1350), (0, 0, 0)); ig.paste(im.resize((759, 1350)), (160, 0)); ig.save("thumb_ep046_ig_4x5.jpg", quality=90)
im.resize((360, 640)).save("thumb_small.jpg")
