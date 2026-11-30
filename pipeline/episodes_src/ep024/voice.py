import json, numpy as np, soundfile as sf, subprocess
from kokoro_onnx import Kokoro
SR=24000
k=Kokoro("models/kokoro.onnx","models/voices.bin")
S=[
 ("The US military once planned to fake the shootdown of a plane... full of college students.",0.96,0.25,0.0,0.5,"hook"),
 ("Then blame Cuba.",0.84,0.65,-0.6,1,"hit"),
 ("This is real. It was called Operation Northwoods.",0.94,0.45,0,0.5,""),
 ("March, nineteen sixty-two. A top secret memo from the Joint Chiefs of Staff,",1.02,0.15,0,0,"breath"),
 ("signed by its chairman, General Lyman Lemnitzer.",0.98,0.35,0,0,""),
 ("The goal? A reason to invade Cuba.",0.94,0.40,-0.2,0,""),
 ("Blow up a US ship in Guantanamo Bay, and blame Cuba.",1.0,0.25,0,0,"breath"),
 ("Run a fake terror campaign in Miami... even in Washington.",0.98,0.25,0,0,""),
 ("And the plane? Swap a charter flight for a remote controlled drone.",1.0,0.15,0.2,0,"breath"),
 ("The passengers? Agents with fake names.",0.94,0.15,0,0,""),
 ("Fly it over Cuba, call mayday, and blow it up by radio.",1.0,0.35,0.3,0.5,""),
 ("Would they have gone through with it? Yes or no? Comment one word.",0.98,0.55,0.3,0.5,""),
 ("It even suggests funerals for mock victims.",0.92,0.55,-0.3,0,""),
 ("Kennedy's government rejected it.",0.92,0.30,0,0.5,"hit"),
 ("The memo stayed secret for thirty-five years,",0.94,0.20,0,0,"breath"),
 ("until the JFK files released it, in nineteen ninety-seven.",1.02,0.45,0,0,""),
 ("You can read it today. In black and white, it says...",0.84,0.10,-0.5,-2,"whisper"),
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
rep={"nineteen sixty-two":"1962","thirty-five":"35","nineteen ninety-seven":"1997","US":"U.S."}
for m in meta:
    for a,b in rep.items(): m["text"]=m["text"].replace(a,b)
json.dump(dict(total=round(t,3),phrases=meta),open("voice_meta.json","w"),indent=1)
print("total",round(t,2))
for m in meta: print(f'{m["start"]:5.1f}-{m["end"]:5.1f} {m["text"][:40]}')
