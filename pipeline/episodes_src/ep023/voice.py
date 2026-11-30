import json, numpy as np, soundfile as sf, subprocess
from kokoro_onnx import Kokoro
SR=24000
k=Kokoro("models/kokoro.onnx","models/voices.bin")
S=[
 ("Radio signals are coming up, out of the ice.",0.94,0.25,0.0,0.5,"hook"),
 ("From inside the Earth.",0.84,0.70,-0.6,1,"hit"),
 ("Antarctica. A NASA balloon drifts thirty-seven kilometres up,",1.02,0.15,0,0,"breath"),
 ("listening for flashes from ghost particles out of space.",0.98,0.45,0,0,""),
 ("Normally, they come from the sky, and bounce off the ice.",1.0,0.40,0.2,0,""),
 ("But twice...",0.84,0.35,0,0,""),
 ("a flash came from below.",0.82,0.70,-0.5,1,"hit"),
 ("Steeply. Up through the ice. As if it came out of the planet.",0.96,0.40,0.3,0.5,"breath"),
 ("To do that, a particle would have to cross thousands of kilometres of solid rock.",1.02,0.30,0,0,""),
 ("At that energy, every particle we know would be stopped.",0.94,0.60,-0.3,0,""),
 ("In twenty twenty-five, a giant observatory in Argentina hunted for the same signal.",1.04,0.30,0,0,"breath"),
 ("Nothing.",0.80,0.70,-0.6,1,"hit"),
 ("So is it strange ice? Or a particle no one has ever seen?",0.94,0.30,0.4,0.5,""),
 ("Ice or particle? Comment one word.",0.96,0.60,0.2,0.5,""),
 ("Some physicists suspect the ice itself is bending the signal.",1.0,0.30,0,0,"breath"),
 ("Others think it's something brand new.",0.92,0.50,-0.2,0,""),
 ("A new balloon, called Poo-ay-oh, was built to find out.",0.98,0.50,0,0,""),
 ("Until then, no one can explain why...",0.80,0.10,-0.6,-2,"whisper"),
]
TAIL=2.3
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
rep={"Poo-ay-oh":"PUEO","thirty-seven":"37","twenty twenty-five":"2025"}
for m in meta:
    for a,b in rep.items(): m["text"]=m["text"].replace(a,b)
json.dump(dict(total=round(t,3),phrases=meta),open("voice_meta.json","w"),indent=1)
print("total",round(t,2))
for m in meta: print(f'{m["start"]:5.1f}-{m["end"]:5.1f} {m["text"][:40]}')
