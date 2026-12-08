exec(open('render.py').read().split('def frame')[0])
t=0.4; arr=np.zeros((H,W,3),np.float32); deep(arr,t); motes(arr,t)
oarfish(arr,path(900,420,120,1650,110,0.6,80,1.6),80,0.8); fin_(arr,t)
arr*=VIG; base=Image.fromarray(np.clip(arr,0,255).astype(np.uint8)).convert("RGBA"); d=ImageDraw.Draw(base)
def c(y,s,f,col,st=(0,0,0)):
    b=d.textbbox((0,0),s,font=f); d.text(((W-(b[2]-b[0]))//2,y),s,font=f,fill=col,stroke_width=10,stroke_fill=st)
c(120,"DOOMSDAY",font(FONT_BIG,220),WHITE)
c(1380,"FISH?",font(FONT_BIG,260),RED)
fs=font(FONT_SMB,44); s="EP 036 · OARFISH · EARTHQUAKE OMEN"; b=d.textbbox((0,0),s,font=fs); w=b[2]-b[0]
d.rounded_rectangle(((W-w)//2-30,1765,(W+w)//2+30,1845),radius=14,fill=(0,0,0,255)); d.text(((W-w)//2,1777),s,font=fs,fill=WHITE)
base.convert("RGB").save("thumb_ep036_9x16.jpg",quality=90)
