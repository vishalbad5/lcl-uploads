import json, numpy as np, soundfile as sf, subprocess
from kokoro_onnx import Kokoro
SR=24000
k=Kokoro("models/kokoro.onnx","models/voices.bin")
S=[("There's a storm on Saturn with six straight sides. And two Earths would fit across it.", 0.97, 0.45, -0.2, 0.5, 'hook'),
 ('Nineteen eighty-one. The Voyager probe flies past, taking pictures.', 1.0, 0.35, 0, 0, ''),
 ('Years later, one scientist pieces them together... and sees a hexagon.', 0.97, 0.45, -0.2, 0.5, 'hit'),
 ('Every side is longer than our whole planet is wide.', 0.97, 0.4, 0, 0, 'breath'),
 ('In the middle, a hurricane. Its eye is fifty times bigger than one on Earth.', 1.0, 0.4, -0.1, 0.5, 'hit'),
 ('Then it got stranger. In just four years, the whole thing changed color. From blue... to gold.', 0.95, 0.45, -0.2, 0.5, 'hit'),
 ('Just weather, or something weirder? Comment one word.', 0.95, 0.45, 0.2, 0.5, 'hit'),
 ("In the lab, spinning water can make the same shape. So it's probably physics.", 1.0, 0.35, 0, 0, 'breath'),
 ("But no one has fully proven why it's there, or why it won't stop.", 0.95, 0.45, -0.2, 0, ''),
 ("I post one real, strange find like this every day. Follow for tomorrow's.", 1.02, 0.35, 0.1, 0, ''),
 ('Four decades of watching. And right now...', 0.93, 0.1, -0.3, -1, 'whisper')]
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
    a,_=k.create(txt,voice=("bm_lewis" if "char" in fl else "bm_george"),speed=min(1.18,sp+SPD),lang="en-gb")
    a=proc(trim(a),pitch,gain,("char" if "char" in fl else ("whisper" in fl)))
    meta.append(dict(i=i,text=txt,start=round(t,3),end=round(t+len(a)/SR,3),flags=fl))
    out.append(a); t+=len(a)/SR; p=pause*0.5; out.append(np.zeros(int(p*SR))); t+=p
out.append(np.zeros(int(TAIL*SR))); t+=TAIL
v=np.concatenate(out).astype(np.float32); v=v/np.abs(v).max()*0.89
sf.write("voice_raw.wav",v,SR)
rep={'six straight': '6 straight', 'two Earths': '2 Earths', 'Nineteen eighty-one': '1981', 'fifty times': '50 times', 'four years': '4 years', 'Four decades': '4 decades'}
for m in meta:
    for a,b in rep.items(): m["text"]=m["text"].replace(a,b)
json.dump(dict(total=round(t,3),phrases=meta),open("voice_meta.json","w"),indent=1)
print("total",round(t,2))
