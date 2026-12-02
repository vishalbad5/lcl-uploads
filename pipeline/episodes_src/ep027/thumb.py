exec(open('render.py').read().split('def frame')[0])
t=0.5; arr=np.zeros((H,W,3),np.float32)
forest_bg(arr,t,0.5); beam(arr,100,H+80,540,1000,320,1.0)
draw_monster(arr,t,540,1900,1.05)
arr*=VIG; base=Image.fromarray(np.clip(arr,0,255).astype(np.uint8)).convert("RGBA"); d=ImageDraw.Draw(base)
def c(y,s,f,col):
    b=d.textbbox((0,0),s,font=f); d.text(((W-(b[2]-b[0]))//2,y),s,font=f,fill=col,stroke_width=10,stroke_fill=(0,0,0))
c(110,"10 FEET TALL",font(FONT_BIG,150),WHITE)
c(1380,"7 PEOPLE",font(FONT_BIG,170),AMBER)
c(1570,"SAW IT",font(FONT_BIG,130),(255,70,60))
fs=font(FONT_SMB,44); s="EP 027 · THE FLATWOODS MONSTER"; b=d.textbbox((0,0),s,font=fs); w=b[2]-b[0]
d.rounded_rectangle(((W-w)//2-30,1765,(W+w)//2+30,1845),radius=14,fill=AMBER+(255,)); d.text(((W-w)//2,1777),s,font=fs,fill=(10,10,10))
base.convert("RGB").save("thumb_ep027_9x16.jpg",quality=90)
