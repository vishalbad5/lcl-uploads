import json, numpy as np, soundfile as sf, subprocess
from kokoro_onnx import Kokoro
SR=24000
k=Kokoro("models/kokoro.onnx","models/voices.bin")
S=[
 ("This radio has buzzed twenty-five times a minute... for over forty years.",0.96,0.25,-0.2,0.5,"hook"),
 ("Shortwave four six two five. U V B seventy-six. The Buzzer.",1.0,0.3,-0.2,0.4,"hit"),
 ("Recorded since at least nineteen eighty-two.",1.02,0.25,0,0,""),
 ("Then, the buzzing stops...",0.93,0.4,-0.2,0.3,"hit"),
 ("Em. Deh. Zheh. Beh.",0.85,0.35,-1.5,0,"char"),
 ("A voice reads strange words. Then the buzz returns.",1.02,0.3,0,0,""),
 ("In two thousand and one, voices were heard behind it... like an open microphone.",1.0,0.35,-0.2,0.4,"breath hit"),
 ("Channel marker... or doomsday signal? Comment one word.",0.94,0.4,0.2,0.5,"hit"),
 ("Most experts think it's Russian military radio.",1.03,0.25,0,0,""),
 ("But this November, it suddenly went silent. For two hours.",0.95,0.35,-0.2,0.5,"breath hit"),
 ("Then it came back. And right now...",0.9,0.1,-0.3,-1,"whisper"),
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
    if wh=="char": f.append("highpass=f=450,lowpass=f=2600,acrusher=bits=7:mix=0.35,aecho=0.8:0.5:60:0.3,volume=3dB")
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
    a,_=k.create(txt,voice=("am_onyx" if "char" in fl else "bm_george"),speed=min(1.18,sp+SPD),lang=("en-us" if "char" in fl else "en-gb"))
    a=proc(trim(a),pitch,gain,("char" if "char" in fl else ("whisper" in fl)))
    meta.append(dict(i=i,text=txt,start=round(t,3),end=round(t+len(a)/SR,3),flags=fl))
    out.append(a); t+=len(a)/SR; p=pause*0.66; out.append(np.zeros(int(p*SR))); t+=p
out.append(np.zeros(int(TAIL*SR))); t+=TAIL
v=np.concatenate(out).astype(np.float32); v=v/np.abs(v).max()*0.89
sf.write("voice_raw.wav",v,SR)
rep={"twenty-five":"25","forty years":"40 years","twenty-five times":"25 times","four six two five":"4625","U V B seventy-six":"UVB-76","nineteen eighty-two":"1982","two thousand and one":"2001","twenty twenty-six":"2026","Em. Deh. Zheh. Beh.":"M. D. ZH. B."}
for m in meta:
    for a,b in rep.items(): m["text"]=m["text"].replace(a,b)
json.dump(dict(total=round(t,3),phrases=meta),open("voice_meta.json","w"),indent=1)
print("total",round(t,2))
