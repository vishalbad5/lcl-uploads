exec(open('render.py').read().split('def frame')[0])
t=0.5; arr=np.zeros((H,W,3),np.float32)
paper(arr,t,540,1150,1.0)
shadow(arr,560,1560,380)
ink(arr,lambda d,s,c: chicken(d,s,560,1550,1.75,c),INK,(120,80,40),40,0.3)
sx,sy=560-150*1.75,1550-560*1.75
arr[:]=screen(arr,glow_img(lambda d,s:d.ellipse(PP((sx-50,sy-35,sx+50,sy+35),s),fill=PRED),30,4)*0.8)
arr*=VIG; base=Image.fromarray(np.clip(arr,0,255).astype(np.uint8)).convert("RGBA"); d=ImageDraw.Draw(base)
def c(y,s,f,col,st=(0,0,0)):
    b=d.textbbox((0,0),s,font=f); d.text(((W-(b[2]-b[0]))//2,y),s,font=f,fill=col,stroke_width=10,stroke_fill=st)
c(90,"NO HEAD.",font(FONT_BIG,210),PRED,(255,240,210))
c(340,"18 MONTHS",font(FONT_BIG,170),INK,(255,240,210))
c(1545,"ALIVE",font(FONT_BIG,150),(255,240,210))
fs=font(FONT_SMB,44); s="EP 028 · MIKE THE HEADLESS CHICKEN"; b=d.textbbox((0,0),s,font=fs); w=b[2]-b[0]
d.rounded_rectangle(((W-w)//2-30,1765,(W+w)//2+30,1845),radius=14,fill=AMBER+(255,)); d.text(((W-w)//2,1777),s,font=fs,fill=(10,10,10))
base.convert("RGB").save("thumb_ep028_9x16.jpg",quality=90)
