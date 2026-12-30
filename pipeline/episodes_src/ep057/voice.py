import json, numpy as np, soundfile as sf, subprocess
from kokoro_onnx import Kokoro
SR=24000
k=Kokoro("models/kokoro.onnx","models/voices.bin")
S=[("NASA photographed this black object... orbiting Earth.", 0.92, 0.4, -0.1, 0.5, 'hook'),
 ("December, nineteen ninety-eight.", 1.0, 0.2, 0, 0, ''),
 ("Space shuttle Endeavour was starting to build the space station.", 1.02, 0.2, 0, 0, ''),
 ("The crew's cameras caught it drifting past.", 1.0, 0.3, 0, 0, 'hit'),
 ("Then the internet found the photos.", 0.98, 0.5, -0.1, 0, ''),
 ("Some believe it's the Black Knight.", 0.92, 0.25, -0.2, 0.4, 'hit'),
 ("An alien probe, they claim, circling Earth for thirteen thousand years.", 0.98, 0.3, 0, 0, 'hit'),
 ("Silent. Watching.", 0.85, 0.5, -0.3, 0, 'whisper'),
 ("Alien probe, or space junk? Comment one word.", 1.0, 0.4, 0, 0, ''),
 ("I post one real, strange find like this every day. Follow for tomorrow's.", 1.05, 0.4, 0, -1, ''),
 ("Here's the twist.", 0.92, 0.2, -0.1, 0.3, 'breath'),
 ("On that same mission, astronaut Jerry Ross lost a thermal blanket on a spacewalk.", 1.02, 0.25, 0, 0, 'hit'),
 ("NASA says that's what's in the photo.", 0.98, 0.35, 0, 0, ''),
 ("And believers still ask why", 0.95, 0.0, -0.1, 0.3, '')]
TAIL=1.5
def trim(a,th=0.012):
    idx=np.where(np.abs(a)>th)[0]
    if len(idx)==0: return a
    return a[max(0,idx[0]-int(0.02*SR)):min(len(a),idx[-1]+int(0.06*SR))]
def proc(a,pitch,gain,wh):
    sf.write("tmp_in.wav",a,SR); f=[]
    if abs(pitch)>0.01: f.append(f"rubberband=pitch={2**(pitch/12):.5f}:formant=preserved")
    if wh: f.append("highpass=f=180,treble=g=3")
    if wh=="char": f.append("aecho=0.8:0.6:90|160:0.35|0.2,lowpass=f=3800")
    f.append(f"volume={gain}dB")
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i","tmp_in.wav","-af",",".join(f),"-ar",str(SR),"tmp_out.wav"],check=True)
    return sf.read("tmp_out.wav")[0]
rng=np.random.default_rng(7)
def breath(dur=0.42,level=0.022):
    n=int(dur*SR); x=rng.standard_normal(n); X=np.fft.rfft(x); f=np.fft.rfftfreq(n,1/SR); X/=np.maximum(f,30)**0.5
    x=np.fft.irfft(X*((f>350)&(f<3200)),n); x/=np.abs(x).max()+1e-9
    return x*np.sin(np.pi*np.linspace(0,1,n)**0.7)**1.6*level
SPD=float(__import__("sys").argv[1]) if len(__import__("sys").argv)>1 else 0.22
out=[np.zeros(int(0.2*SR))]; meta=[]; t=0.2
for i,(txt,sp,pause,pitch,gain,fl) in enumerate(S):
    if "breath" in fl: b=breath(); out.append(b); t+=len(b)/SR
    a,_=k.create(txt,voice=("bm_lewis" if "char" in fl else "bm_george"),speed=min(1.22,sp+SPD),lang="en-gb")
    a=proc(trim(a),pitch,gain,("char" if "char" in fl else ("whisper" in fl)))
    meta.append(dict(i=i,text=txt,start=round(t,3),end=round(t+len(a)/SR,3),flags=fl))
    out.append(a); t+=len(a)/SR; p=pause*0.3; out.append(np.zeros(int(p*SR))); t+=p
out.append(np.zeros(int(TAIL*SR))); t+=TAIL
v=np.concatenate(out).astype(np.float32); v=v/np.abs(v).max()*0.89
sf.write("voice_raw.wav",v,SR)
rep={'nineteen ninety-eight': '1998', 'thirteen thousand': '13,000'}
for m in meta:
    for a,b in rep.items(): m["text"]=m["text"].replace(a,b)
json.dump(dict(total=round(t,3),phrases=meta),open("voice_meta.json","w"),indent=1)
print("total",round(t,2))
