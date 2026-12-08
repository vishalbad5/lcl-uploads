import json, numpy as np, soundfile as sf, subprocess
from kokoro_onnx import Kokoro
SR=24000
k=Kokoro("models/kokoro.onnx","models/voices.bin")
S=[
 ("A silver sea serpent, five metres long, washes up on a beach.",0.94,0.3,-0.2,0.5,"hook"),
 ("And people start to panic.",0.92,0.45,0,0.5,"hit"),
 ("This is the oarfish. They call it the doomsday fish.",0.96,0.35,0,0,"breath"),
 ("It lives in the dark, hundreds of metres down.",1.0,0.3,-0.2,0,""),
 ("In Japan, legend says it is a messenger from the palace of the sea god.",1.02,0.35,0,0,""),
 ("When it rises... an earthquake follows.",0.9,0.5,-0.3,0.5,"hit"),
 ("Before the twenty eleven tsunami, people later claimed they were washing ashore.",1.02,0.4,0,0,"breath"),
 ("Omen... or coincidence? Comment one word.",0.9,0.5,0.2,0.5,"hit"),
 ("Scientists checked over eighty years of sightings in Japan.",1.02,0.3,0,0,""),
 ("They found just one match.",0.94,0.45,-0.2,0,"hit"),
 ("But this year, they keep surfacing. Mexico. The Philippines. Chile.",1.0,0.4,0,0,"breath"),
 ("And every time, it starts the same way...",0.86,0.1,-0.3,-1,"whisper"),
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
SPD=float(__import__("sys").argv[1]) if len(__import__("sys").argv)>1 else 0.15
out=[np.zeros(int(0.2*SR))]; meta=[]; t=0.2
for i,(txt,sp,pause,pitch,gain,fl) in enumerate(S):
    if "breath" in fl: b=breath(); out.append(b); t+=len(b)/SR
    a,_=k.create(txt,voice="bm_george",speed=min(1.18,sp+SPD),lang="en-gb")
    a=proc(trim(a),pitch,gain,"whisper" in fl)
    meta.append(dict(i=i,text=txt,start=round(t,3),end=round(t+len(a)/SR,3),flags=fl))
    out.append(a); t+=len(a)/SR; p=pause*0.66; out.append(np.zeros(int(p*SR))); t+=p
out.append(np.zeros(int(TAIL*SR))); t+=TAIL
v=np.concatenate(out).astype(np.float32); v=v/np.abs(v).max()*0.89
sf.write("voice_raw.wav",v,SR)
rep={"five metres":"5 metres","twenty eleven":"2011","eighty years":"80 years"}
for m in meta:
    for a,b in rep.items(): m["text"]=m["text"].replace(a,b)
json.dump(dict(total=round(t,3),phrases=meta),open("voice_meta.json","w"),indent=1)
print("total",round(t,2))
