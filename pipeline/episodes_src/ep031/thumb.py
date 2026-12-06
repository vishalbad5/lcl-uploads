exec(open('render.py').read().split('def frame')[0])
t=1.0; arr=np.zeros((H,W,3),np.float32); shot_close(t,arr,0.0); finish(arr,t)
arr*=VIG; base=Image.fromarray(np.clip(arr*1.25,0,255).astype(np.uint8)).convert("RGBA"); d=ImageDraw.Draw(base)
def c(y,s,f,col):
    b=d.textbbox((0,0),s,font=f); d.text(((W-(b[2]-b[0]))//2,y),s,font=f,fill=col,stroke_width=10,stroke_fill=(0,0,0))
c(110,"THE BOY",font(FONT_BIG,190),PAPER)
c(330,"FROM NOWHERE",font(FONT_BIG,150),AMBER)
c(1500,"\"KEEP HIM... OR HANG HIM\"",font(FONT_BIG,80),(255,80,70))
fs=font(FONT_SMB,44); s="EP 031 · KASPAR HAUSER · 1828"; b=d.textbbox((0,0),s,font=fs); w=b[2]-b[0]
d.rounded_rectangle(((W-w)//2-30,1765,(W+w)//2+30,1845),radius=14,fill=AMBER+(255,)); d.text(((W-w)//2,1777),s,font=fs,fill=(10,10,10))
base.convert("RGB").save("thumb_ep031_9x16.jpg",quality=90)
