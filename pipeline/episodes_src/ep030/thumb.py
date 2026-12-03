exec(open('render.py').read().split('def frame')[0])
t=0.5; arr=np.zeros((H,W,3),np.float32)
river_town(arr,t); sil(arr,lambda d,s,c: silver_bridge(d,s,c,700,300),(14,14,20))
draw_moth(arr,t,540,1500,1.0,0.9,1.4,0.8)
arr*=VIG; base=Image.fromarray(np.clip(arr,0,255).astype(np.uint8)).convert("RGBA"); d=ImageDraw.Draw(base)
def c(y,s,f,col):
    b=d.textbbox((0,0),s,font=f); d.text(((W-(b[2]-b[0]))//2,y),s,font=f,fill=col,stroke_width=10,stroke_fill=(0,0,0))
c(90,"46 DEAD",font(FONT_BIG,190),(255,70,60))
c(1400,"A WARNING?",font(FONT_BIG,160),WHITE)
c(1590,"OR A CRACK",font(FONT_BIG,120),CYAN)
fs=font(FONT_SMB,44); s="EP 030 · THE MOTHMAN · PART 2"; b=d.textbbox((0,0),s,font=fs); w=b[2]-b[0]
d.rounded_rectangle(((W-w)//2-30,1765,(W+w)//2+30,1845),radius=14,fill=AMBER+(255,)); d.text(((W-w)//2,1777),s,font=fs,fill=(10,10,10))
base.convert("RGB").save("thumb_ep030_9x16.jpg",quality=90)
