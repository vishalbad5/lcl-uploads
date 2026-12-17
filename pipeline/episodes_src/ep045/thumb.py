exec(open('render.py').read().split('def frame')[0])
arr=two("herob","heroa",1.10,0.5,0.5,0,0.30); sea(arr,0.4,0.4,0.10); arr*=np.clip(VIG+0.1,0,1); base=Image.fromarray(np.clip(arr*1.05,0,255).astype(np.uint8)).convert("RGBA"); d=ImageDraw.Draw(base)
def c(y,s,f,col):
    b=d.textbbox((0,0),s,font=f); d.text(((W-(b[2]-b[0]))//2,y),s,font=f,fill=col,stroke_width=10,stroke_fill=(0,0,0))
c(100,"DOOR ON MARS?",font(FONT_BIG,165),AMBER); c(1530,"12 INCHES TALL",font(FONT_BIG,170),WHITE)
fs=font(FONT_SMB,44); s="EP 045 · PHOTOGRAPHED 2022 · RECREATION"; b=d.textbbox((0,0),s,font=fs); w=b[2]-b[0]
d.rounded_rectangle(((W-w)//2-30,1765,(W+w)//2+30,1845),radius=14,fill=(0,0,0,255)); d.text(((W-w)//2,1777),s,font=fs,fill=WHITE)
im=base.convert("RGB"); im.save("thumb_ep045_9x16.jpg",quality=90)
ig=Image.new("RGB",(1080,1350),(0,0,0)); ig.paste(im.resize((759,1350)),(160,0)); ig.save("thumb_ep045_ig_4x5.jpg",quality=90)
