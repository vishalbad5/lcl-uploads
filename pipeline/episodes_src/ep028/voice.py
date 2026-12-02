import json, numpy as np, soundfile as sf, subprocess
from kokoro_onnx import Kokoro
SR=24000
k=Kokoro("models/kokoro.onnx","models/voices.bin")
S=[
 ("This chicken has no head.",0.9,0.45,-0.2,0.5,"hook"),
 ("And he will live for eighteen more months.",0.94,0.35,-0.2,0,""),
 ("Fruita, Colorado. September tenth, nineteen forty-five.",0.98,0.3,0,0,"breath"),
 ("Farmer Lloyd Olsen swings his axe... for dinner.",0.96,0.3,0,0,""),
 ("But the rooster gets back up.",0.88,0.5,-0.3,0.5,"hit"),
 ("He walks. He tries to peck. He even tries to crow... through a hole in his neck.",1.0,0.35,0,0,"breath"),
 ("The axe missed his jugular vein... and left most of his brain stem.",0.98,0.3,0,0,""),
 ("So Olsen keeps him alive, dripping food and water straight into his throat.",1.02,0.35,0,0,""),
 ("Scientists at the University of Utah check him. It's real.",0.98,0.45,0,0.5,"hit"),
 ("He tours the country as Miracle Mike. Magazines print his photo.",1.02,0.3,0,0,"breath"),
 ("Miracle... or cruelty? Comment one word.",0.92,0.5,0.2,0.5,""),
 ("He grows from two and a half pounds... to almost eight.",0.98,0.35,0,0,""),
 ("Then, one night in a Phoenix motel, he starts to choke.",0.94,0.3,-0.2,0,"breath"),
 ("The syringe they used to clear his throat... was left behind at the show.",0.98,0.45,0,0,""),
 ("Mike dies. Eighteen months... without a head.",0.86,0.5,-0.4,0.5,"hit"),
 ("His town still throws him a festival every year. Because once, in Colorado...",0.92,0.1,-0.3,-1,"whisper"),
]
TAIL=2.2
def trim(a,th=0.012):
    idx=np.where(np.abs(a)>th)[0]
    if len(idx)==0: return a
    return a[max(0,idx[0]-int(0.02*SR)):min(len(a),idx[-1]+int(0.06*SR))]
def proc(a,pitch,gain,wh):
    sf.write("tmp_in.wav",a,SR); f=[]
    if abs(pitch)>0.01: f.append(f"rubberband=pitch={2**(pitch/12):.5f}:formant=preserved")
    if wh: f.append("highpass=f=180,treble=g=3")
    f.append(f"volume={gain}dB")
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i","tmp_in.wav","-af",",".join(f),"-ar",str(SR),"tmp_out.wav"],check=True)
    return sf.read("tmp_out.wav")[0]
rng=np.random.default_rng(7)
def breath(dur=0.42,level=0.022):
    n=int(dur*SR); x=rng.standard_normal(n); X=np.fft.rfft(x); f=np.fft.rfftfreq(n,1/SR); X/=np.maximum(f,30)**0.5
    x=np.fft.irfft(X*((f>350)&(f<3200)),n); x/=np.abs(x).max()+1e-9
    return x*np.sin(np.pi*np.linspace(0,1,n)**0.7)**1.6*level
out=[np.zeros(int(0.2*SR))]; meta=[]; t=0.2
for i,(txt,sp,pause,pitch,gain,fl) in enumerate(S):
    if "breath" in fl: b=breath(); out.append(b); t+=len(b)/SR
    a,_=k.create(txt,voice="bm_george",speed=min(1.15,sp+0.12),lang="en-gb")
    a=proc(trim(a),pitch,gain,"whisper" in fl)
    meta.append(dict(i=i,text=txt,start=round(t,3),end=round(t+len(a)/SR,3),flags=fl))
    out.append(a); t+=len(a)/SR; p=pause*0.66; out.append(np.zeros(int(p*SR))); t+=p
out.append(np.zeros(int(TAIL*SR))); t+=TAIL
v=np.concatenate(out).astype(np.float32); v=v/np.abs(v).max()*0.89
sf.write("voice_raw.wav",v,SR)
rep={"nineteen forty-five":"1945","tenth":"10th","eighteen more months":"18 more months","Eighteen months":"18 months","two and a half pounds":"2.5 pounds"}
for m in meta:
    for a,b in rep.items(): m["text"]=m["text"].replace(a,b)
json.dump(dict(total=round(t,3),phrases=meta),open("voice_meta.json","w"),indent=1)
print("total",round(t,2))
for m in meta: print(f'{m["start"]:5.1f}-{m["end"]:5.1f} {m["text"][:40]}')
