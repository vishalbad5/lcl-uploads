exec(open('render.py').read().split('def frame')[0])
t=0.5; arr=np.zeros((H,W,3),np.float32); img=Image.new("RGBA",(W,H),(0,0,0,0))
night(arr,t); x,y=540,900
arr[:]=screen(arr,glow_img(lambda d,s:airliner(d,s,x,y,860,(90,110,150),-0.05),40)*0.5)
arr[:]=screen(arr,sharp_img(lambda d,s:airliner(d,s,x,y,860,(225,230,240),-0.05)))
arr[:]=screen(arr,glow_img(lambda d,s:crosshair(d,s,x+20,y,170,(255,60,50)),14,2)*1.2)
arr[:]=screen(arr,sharp_img(lambda d,s:crosshair(d,s,x+20,y,170,(255,80,70))))
arr*=VIG; base=Image.fromarray(np.clip(arr,0,255).astype(np.uint8)).convert("RGBA"); d=ImageDraw.Draw(base)
def c(y,s,f,col):
    b=d.textbbox((0,0),s,font=f); d.text(((W-(b[2]-b[0]))//2,y),s,font=f,fill=col,stroke_width=9,stroke_fill=(0,0,0))
c(150,"THE U.S. PLANNED",font(FONT_BIG,120),WHITE)
c(300,"TO FAKE THIS",font(FONT_BIG,190),AMBER)
stamp(base,1,0,"TOP SECRET",540,1330,120,-8)
c(1450,"THEN BLAME CUBA",font(FONT_BIG,130),(255,70,60))
fs=font(FONT_SMB,46); s="EP 024 · OPERATION NORTHWOODS"; b=d.textbbox((0,0),s,font=fs); w=b[2]-b[0]
d.rounded_rectangle(((W-w)//2-30,1760,(W+w)//2+30,1840),radius=14,fill=AMBER+(255,)); d.text(((W-w)//2,1772),s,font=fs,fill=(10,10,10))
base.convert("RGB").save("thumb_ep024_9x16.jpg",quality=90)
S=Image.new("RGB",(540,480)); S.paste(base.convert("RGB").resize((270,480)),(0,0)); S.paste(Image.open("f.jpg"),(270,0)); S.save("chk.jpg")
