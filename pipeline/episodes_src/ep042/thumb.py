exec(open('render.py').read().split('def frame')[0])
t=0.4; arr=np.zeros((H,W,3),np.float32); night_bg(arr,t,1500,fog=0.4,houses=False); orb(arr,540,1150,120,PALE,1.1,t); sweep(arr,540,1150,460,t,ORG,0.6)
arr*=VIG; base=Image.fromarray(np.clip(arr,0,255).astype(np.uint8)).convert("RGBA"); d=ImageDraw.Draw(base)
def c(y,s,f,col,st=(0,0,0)):
    b=d.textbbox((0,0),s,font=f); d.text(((W-(b[2]-b[0]))//2,y),s,font=f,fill=col,stroke_width=10,stroke_fill=st)
c(90,"RADAR CLOCKED",font(FONT_BIG,180),WHITE)
c(310,"30,000 KM/H",font(FONT_BIG,210),RED)
fs=font(FONT_SMB,44); s="EP 042 · HESSDALEN LIGHTS · NORWAY"; b=d.textbbox((0,0),s,font=fs); w=b[2]-b[0]
d.rounded_rectangle(((W-w)//2-30,1765,(W+w)//2+30,1845),radius=14,fill=(0,0,0,255)); d.text(((W-w)//2,1777),s,font=fs,fill=WHITE)
im=base.convert("RGB"); im.save("thumb_ep042_9x16.jpg",quality=90)
ig=Image.new("RGB",(1080,1350),(0,0,0)); ig.paste(im.resize((759,1350)),(160,0)); ig.save("thumb_ep042_ig_4x5.jpg",quality=90)
