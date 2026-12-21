src=open('render.py').read().split('def frame')[0]; exec(src)
arr=np.zeros((H,W,3),np.float32); floor(arr,Cam(57.5,80,46,44,6,3),1.0,"hero",0,1.4,(540,1000,820)); arr*=np.clip(VIG+.15,0,1)
base=Image.fromarray(np.clip(arr*1.08,0,255).astype(np.uint8)).convert("RGBA"); d=ImageDraw.Draw(base)
def c(y,s,f,col):
    b=d.textbbox((0,0),s,font=f); d.text(((W-(b[2]-b[0]))//2,y),s,font=f,fill=col,stroke_width=11,stroke_fill=(0,0,0))
c(110,"WHAT",font(FONT_BIG,270),WHITE); c(390,"DUG THIS?",font(FONT_BIG,250),AMBER); c(1480,"1.6 MILES DOWN",font(FONT_BIG,150),CYAN)
fs=font(FONT_SMB,38); s="EP 047 · NOAA 2022 · VISUAL RECREATION"; b=d.textbbox((0,0),s,font=fs); w=b[2]-b[0]
d.rounded_rectangle(((W-w)//2-30,1745,(W+w)//2+30,1825),radius=14,fill=(0,0,0,255)); d.text(((W-w)//2,1760),s,font=fs,fill=WHITE)
im=base.convert("RGB"); im.save("thumb_ep047_9x16.jpg",quality=90); im.resize((360,640)).save("thumb_small.jpg")
