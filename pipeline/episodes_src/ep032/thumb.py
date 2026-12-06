exec(open('render.py').read().split('def frame')[0])
t=0.4; arr=np.zeros((H,W,3),np.float32); shot_mary(t,arr,0.4); finish(arr,t)
arr*=VIG; base=Image.fromarray(np.clip(arr,0,255).astype(np.uint8)).convert("RGBA"); d=ImageDraw.Draw(base)
def c(y,s,f,col,st=(0,0,0)):
    b=d.textbbox((0,0),s,font=f); d.text(((W-(b[2]-b[0]))//2,y),s,font=f,fill=col,stroke_width=10,stroke_fill=st)
c(110,"SHE GAVE BIRTH",font(FONT_BIG,150),INK,PAPERC)
c(300,"TO RABBITS?",font(FONT_BIG,190),PRED,INK)
fs=font(FONT_SMB,44); s="EP 032 · MARY TOFT · 1726"; b=d.textbbox((0,0),s,font=fs); w=b[2]-b[0]
d.rounded_rectangle(((W-w)//2-30,1765,(W+w)//2+30,1845),radius=14,fill=INK+(255,)); d.text(((W-w)//2,1777),s,font=fs,fill=PAPERC)
base.convert("RGB").save("thumb_ep032_9x16.jpg",quality=90)
