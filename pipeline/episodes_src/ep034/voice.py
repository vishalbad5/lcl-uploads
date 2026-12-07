import json, numpy as np, soundfile as sf, subprocess
from kokoro_onnx import Kokoro
SR=24000
k=Kokoro("models/kokoro.onnx","models/voices.bin")
S=[
 ("A woman in a surgical mask stops you on the way home.",0.92,0.3,-0.2,0.5,"hook"),
 ("She asks one question. Am I pretty?",0.9,0.45,0,0.5,"hit"),
 ("Japan. Nineteen seventy-nine.",0.92,0.3,0,0,"breath"),
 ("Children in Gifu swear she is real.",1.0,0.3,0,0,""),
 ("Say yes... and she pulls the mask down.",0.94,0.4,-0.2,0,"hit"),
 ("Her mouth, they say, is slit from ear to ear.",0.92,0.45,-0.3,0,""),
 ("The rumor says she runs a hundred metres in six seconds.",1.02,0.3,0,0,"breath"),
 ("In months, the story spreads across the whole country.",1.0,0.3,0,0,""),
 ("Parents patrol the streets. Kids are sent home in groups.",1.0,0.35,0,0,""),
 ("Rumor... or real? Comment one word.",0.9,0.5,0.2,0.5,"hit"),
 ("Children carry hard candy, to throw at her feet and run.",1.02,0.3,0,0,"breath"),
 ("By summer, the panic fades.",0.95,0.35,0,0,""),
 ("But the legend never died.",0.9,0.4,-0.3,0.5,"hit"),
 ("And tonight, somewhere...",0.88,0.1,-0.3,-1,"whisper"),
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
rep={"Nineteen seventy-nine":"1979","a hundred metres":"100 metres","six seconds":"6 seconds"}
for m in meta:
    for a,b in rep.items(): m["text"]=m["text"].replace(a,b)
json.dump(dict(total=round(t,3),phrases=meta),open("voice_meta.json","w"),indent=1)
print("total",round(t,2))
