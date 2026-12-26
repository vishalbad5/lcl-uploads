import json, numpy as np, soundfile as sf, subprocess
from kokoro_onnx import Kokoro
SR=24000
k=Kokoro("models/kokoro.onnx","models/voices.bin")
S=[("This fish carries its own lamp...", 0.9, 0.3, -0.2, 0.5, 'hook'),
 ("in water no sunlight has ever reached.", 0.96, 0.45, 0, 0, ''),
 ("It's a black seadevil. A deep sea anglerfish.", 0.98, 0.4, 0, 0, 'hit'),
 ("The glow on its fishing rod comes from bacteria living inside it.", 1.0, 0.35, 0, 0, ''),
 ("Small fish swim to the light... and the jaws snap shut.", 0.95, 0.4, -0.1, 0.3, 'hit'),
 ("For a hundred and fifty years, scientists mostly knew it from dead fish in nets.", 1.02, 0.3, 0, 0, 'breath'),
 ("Then, in twenty fourteen, a robot filmed one alive, five hundred and eighty metres down.", 1.0, 0.45, 0, 0, 'hit'),
 ("But in twenty twenty-five, shark researchers off Tenerife found one where it should never be.", 1.0, 0.4, -0.1, 0, ''),
 ("Deep, or shallow? Comment one word.", 0.95, 0.45, 0.2, 0.5, 'hit'),
 ("I post one real, strange find like this every day. Follow for tomorrow's.", 1.04, 0.35, 0.1, 0, ''),
 ("It was at the surface. In broad daylight. Two kilometres from the beach.", 0.93, 0.4, -0.1, 0.4, 'hit'),
 ("It died within hours. Because down where it belongs...", 0.9, 0.1, -0.3, -1, 'whisper')]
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
rep={'a hundred and fifty': '150', 'twenty fourteen': '2014', 'five hundred and eighty metres': '580 metres', 'twenty twenty-five': '2025', 'Two kilometres': '2 kilometres'}
for m in meta:
    for a,b in rep.items(): m["text"]=m["text"].replace(a,b)
json.dump(dict(total=round(t,3),phrases=meta),open("voice_meta.json","w"),indent=1)
print("total",round(t,2))
