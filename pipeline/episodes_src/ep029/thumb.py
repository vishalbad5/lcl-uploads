exec(open('render.py').read().split('def frame')[0])
t=1.4; arr=np.zeros((H,W,3),np.float32)
night(arr,t,1.0); sil(arr,lambda d,s,c: trees(d,s,t,1900,14,520,c,3),(8,12,16))
beam(arr,540,H+200,540,900,520,0.5); draw_moth(arr,t,540,1900,1.25,1.0,1.3,0.7)
arr*=VIG; base=Image.fromarray(np.clip(arr,0,255).astype(np.uint8)).convert("RGBA"); d=ImageDraw.Draw(base)
def c(y,s,f,col):
    b=d.textbbox((0,0),s,font=f); d.text(((W-(b[2]-b[0]))//2,y),s,font=f,fill=col,stroke_width=10,stroke_fill=(0,0,0))
c(90,"RED EYES",font(FONT_BIG,170),(255,70,60))
c(1380,"10-FOOT",font(FONT_BIG,170),WHITE)
c(1570,"WINGS",font(FONT_BIG,150),AMBER)
fs=font(FONT_SMB,44); s="EP 029 · THE MOTHMAN · PART 1"; b=d.textbbox((0,0),s,font=fs); w=b[2]-b[0]
d.rounded_rectangle(((W-w)//2-30,1765,(W+w)//2+30,1845),radius=14,fill=AMBER+(255,)); d.text(((W-w)//2,1777),s,font=fs,fill=(10,10,10))
base.convert("RGB").save("thumb_ep029_9x16.jpg",quality=90)
