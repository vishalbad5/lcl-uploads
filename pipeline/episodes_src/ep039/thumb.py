exec(open('render.py').read().split('def frame')[0])
t=0.4; arr=np.zeros((H,W,3),np.float32); fog(arr,t,(14,14,20),(34,24,20)); trees(arr,[(160,1900,1500,7),(930,1900,1400,8)],rim=0.4); face(arr,t,540,1050,3.2,1.0)
arr*=VIG; base=Image.fromarray(np.clip(arr,0,255).astype(np.uint8)).convert("RGBA"); d=ImageDraw.Draw(base)
def c(y,s,f,col,st=(0,0,0)):
    b=d.textbbox((0,0),s,font=f); d.text(((W-(b[2]-b[0]))//2,y),s,font=f,fill=col,stroke_width=10,stroke_fill=st)
c(110,"ISLAND OF",font(FONT_BIG,200),WHITE)
c(1450,"THE DOLLS",font(FONT_BIG,210),RED)
fs=font(FONT_SMB,44); s="EP 039 · MEXICO CITY · TRUE STORY"; b=d.textbbox((0,0),s,font=fs); w=b[2]-b[0]
d.rounded_rectangle(((W-w)//2-30,1765,(W+w)//2+30,1845),radius=14,fill=(0,0,0,255)); d.text(((W-w)//2,1777),s,font=fs,fill=WHITE)
im=base.convert("RGB"); im.save("thumb_ep039_9x16.jpg",quality=90)
ig=Image.new("RGB",(1080,1350),(0,0,0)); ig.paste(im.resize((759,1350)),(160,0)); ig.save("thumb_ep039_ig_4x5.jpg",quality=90)
