exec(open('render.py').read().split('\ndef frame(')[0])
t=0.4; arr=np.zeros((H,W,3),np.float32); room(arr,t); radio(arr,t,540,1000,1.12); scope(arr,t,90,1500,900,240)
arr*=VIG; base=Image.fromarray(np.clip(arr,0,255).astype(np.uint8)).convert("RGBA"); d=ImageDraw.Draw(base)
def c(y,s,f,col,st=(0,0,0)):
    b=d.textbbox((0,0),s,font=f); d.text(((W-(b[2]-b[0]))//2,y),s,font=f,fill=col,stroke_width=10,stroke_fill=st)
c(110,"THE BUZZER",font(FONT_BIG,190),WHITE)
c(330,"SINCE 1982",font(FONT_BIG,150),AMBER)
fs=font(FONT_SMB,44); s="EP 040 · UVB-76 · 4625 kHz"; b=d.textbbox((0,0),s,font=fs); w=b[2]-b[0]
d.rounded_rectangle(((W-w)//2-30,1785,(W+w)//2+30,1865),radius=14,fill=(0,0,0,255)); d.text(((W-w)//2,1797),s,font=fs,fill=WHITE)
im=base.convert("RGB"); im.save("thumb_ep040_9x16.jpg",quality=90)
ig=Image.new("RGB",(1080,1350),(0,0,0)); ig.paste(im.resize((759,1350)),(160,0)); ig.save("thumb_ep040_ig_4x5.jpg",quality=90)
