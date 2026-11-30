exec(open('render.py').read().split('def frame')[0])
t=0.5; arr=np.zeros((H,W,3),np.float32); img=Image.new("RGBA",(W,H),(0,0,0,0))
xsec(arr,180,t); ys=SKYY-180; y0=XH-60-180
beam(arr,[(300,y0),(620+112,ys-(y0-ys)*0.35)],t)
arr[:]=screen(arr,glow_img(lambda d,s:d.ellipse(((620-120)*s,(ys-50)*s,(620+120)*s,(ys+50)*s),fill=RDC),50,4)*1.8)
arr*=VIG; base=Image.fromarray(np.clip(arr,0,255).astype(np.uint8)).convert("RGBA"); d=ImageDraw.Draw(base)
def c(y,s,f,col):
    b=d.textbbox((0,0),s,font=f); d.text(((W-(b[2]-b[0]))//2,y),s,font=f,fill=col,stroke_width=9,stroke_fill=(0,0,0))
c(170,"RADIO SIGNALS",font(FONT_BIG,130),WHITE)
c(320,"FROM INSIDE",font(FONT_BIG,170),AMBER)
c(1320,"THE EARTH",font(FONT_BIG,200),RDC)
fs=font(FONT_SMB,46); s="EP 023 · ANTARCTICA · UNEXPLAINED"; b=d.textbbox((0,0),s,font=fs); w=b[2]-b[0]
d.rounded_rectangle(((W-w)//2-30,1760,(W+w)//2+30,1840),radius=14,fill=AMBER+(255,)); d.text(((W-w)//2,1772),s,font=fs,fill=(10,10,10))
base.convert("RGB").save("thumb_ep023_9x16.jpg",quality=90)
base.convert("RGB").resize((270,480)).save("thumb_small.jpg")
