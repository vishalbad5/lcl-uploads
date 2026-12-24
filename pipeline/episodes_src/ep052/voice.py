import json, numpy as np, soundfile as sf, subprocess
from kokoro_onnx import Kokoro
SR=24000
k=Kokoro("models/kokoro.onnx","models/voices.bin")
S=[("This fish has a see-through head.", 0.92, 0.3, -0.2, 0.5, 'hook'),
 ("And those two dots? They're not its eyes.", 0.95, 0.45, 0, 0, 'hit'),
 ("A robot filmed it six hundred metres down, off California.", 1.0, 0.35, 0, 0, ''),
 ("It's called the barreleye.", 0.95, 0.4, 0, 0, ''),
 ("Those dots... are nostrils.", 0.9, 0.45, -0.2, 0.5, 'hit'),
 ("Its real eyes are inside the clear dome.", 0.97, 0.3, 0, 0, ''),
 ("Two bright green barrels, staring straight up, through its own forehead.", 0.98, 0.45, 0, 0, 'breath'),
 ("Up there, the sunlight is almost gone. It hunts for shadows, and tiny flashes of light.", 1.0, 0.35, 0, 0, ''),
 ("When it finds one, its eyes roll forward, inside its head,", 0.97, 0.15, 0, 0, ''),
 ("and it tilts up to strike.", 0.95, 0.45, -0.1, 0.3, 'hit'),
 ("So... cute, or creepy? Comment one word.", 0.95, 0.45, 0.2, 0.5, 'hit'),
 ("Scientists think the dome may shield its eyes from the stinging tentacles it feeds among.", 1.0, 0.35, 0, 0, 'breath'),
 ("I post one real, strange find like this every day. Follow for tomorrow's.", 1.02, 0.4, 0.1, 0, ''),
 ("But here's the strangest part. Scientists named it in nineteen thirty-nine.", 0.97, 0.3, 0, 0, ''),
 ("Yet for seventy years, nets kept destroying the dome. So nobody knew that...", 0.93, 0.1, -0.3, -1, 'whisper')]
TAIL=1.8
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
rep={'six hundred metres': '600 metres', 'nineteen thirty-nine': '1939', 'seventy years': '70 years'}
for m in meta:
    for a,b in rep.items(): m["text"]=m["text"].replace(a,b)
json.dump(dict(total=round(t,3),phrases=meta),open("voice_meta.json","w"),indent=1)
print("total",round(t,2))
