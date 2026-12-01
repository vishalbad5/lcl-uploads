import json, numpy as np, soundfile as sf, subprocess
from kokoro_onnx import Kokoro
SR=24000
k=Kokoro("models/kokoro.onnx","models/voices.bin")
S=[
 ("A voice no one could see... claimed it had poisoned him.",0.92,0.45,-0.2,0.5,"hook"),
 ("Previously: a spirit called Kate haunted the Bell family of Tennessee.",1.02,0.3,0,0,"breath"),
 ("And Kate hated one man. John Bell.",0.94,0.4,-0.2,0,""),
 ("December, eighteen twenty. John Bell lies dying in his bed.",0.96,0.3,0,0,"breath"),
 ("In his cabinet, the family finds a strange little vial.",0.98,0.25,0,0,""),
 ("Nobody knows where it came from.",0.94,0.35,0,0,""),
 ("They test one drop on the cat.",0.96,0.3,0,0,""),
 ("The cat dies.",0.84,0.6,-0.5,1,"hit"),
 ("And the voice of Kate says she gave him the dose.",0.92,0.5,-0.3,0,"breath"),
 ("On December twentieth, John Bell is dead.",0.9,0.5,-0.4,0.5,"hit"),
 ("At his funeral, as the grave is filled... a voice sings drinking songs.",0.96,0.45,0,0,"breath"),
 ("Ghost... or murder? Comment one word.",0.92,0.55,0.2,0.5,""),
 ("Then Kate turns on his daughter Betsy, until she breaks off her engagement.",1.02,0.3,0,0,""),
 ("In eighteen twenty-one, the voice says goodbye... and promises to come back in seven years.",1.0,0.4,0,0,"breath"),
 ("But here's the catch. The full story was only printed in eighteen ninety-four.",1.0,0.2,0,0,""),
 ("Seventy years later. Many historians think much of it was invented.",0.98,0.45,0,0,""),
 ("Still, every version keeps the same ending.",0.86,0.1,-0.4,-2,"whisper"),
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
rep={"eighteen twenty-one":"1821","eighteen ninety-four":"1894","eighteen twenty":"1820","twentieth":"20th","Seventy":"70"}
for m in meta:
    for a,b in rep.items(): m["text"]=m["text"].replace(a,b)
json.dump(dict(total=round(t,3),phrases=meta),open("voice_meta.json","w"),indent=1)
print("total",round(t,2))
for m in meta: print(f'{m["start"]:5.1f}-{m["end"]:5.1f} {m["text"][:40]}')
