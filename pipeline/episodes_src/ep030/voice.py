import json, numpy as np, soundfile as sf, subprocess
from kokoro_onnx import Kokoro
SR=24000
k=Kokoro("models/kokoro.onnx","models/voices.bin")
S=[
 ("One steel link snapped. Forty-six people died.",0.92,0.3,-0.2,0.5,"hook"),
 ("And a town blamed... a monster.",0.88,0.45,-0.3,0.5,"hit"),
 ("Part one: a red-eyed giant with wings, chasing cars.",1.02,0.35,0,0,""),
 ("December fifteenth, nineteen sixty-seven. Rush hour.",0.96,0.3,0,0,"breath"),
 ("The Silver Bridge over the Ohio River is packed with cars.",1.0,0.3,0,0,""),
 ("At about five p.m... it gives way, and folds into the river.",0.94,0.45,-0.2,0.5,"hit"),
 ("Thirty-one vehicles go down. Forty-six people never come home.",0.9,0.5,-0.3,0,""),
 ("The Mothman sightings had gone on for thirteen months.",1.0,0.3,0,0,"breath"),
 ("Now, some said they had seen it near the bridge... before it fell.",0.96,0.4,-0.2,0,""),
 ("In nineteen seventy-five, John Keel's book made it a legend: a creature that appears before disasters.",1.04,0.4,0,0,""),
 ("Warning... or coincidence? Comment one word.",0.92,0.5,0.2,0.5,"hit"),
 ("Investigators found the real cause: one steel eye-bar, with a tiny hidden flaw.",1.0,0.35,0,0,"breath"),
 ("Over the years it cracked and corroded... until it gave way.",0.96,0.35,-0.2,0,""),
 ("The disaster changed how bridges across America are inspected.",1.02,0.35,0,0,""),
 ("Today, a twelve-foot steel Mothman stands in town. Red eyes and all.",0.98,0.4,0,0,"breath"),
 ("The town says it was a warning. Engineers say it was a crack no one could see... until...",0.92,0.1,-0.3,-1,"whisper"),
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
out=[np.zeros(int(0.2*SR))]; meta=[]; t=0.2
for i,(txt,sp,pause,pitch,gain,fl) in enumerate(S):
    if "breath" in fl: b=breath(); out.append(b); t+=len(b)/SR
    a,_=k.create(txt,voice="bm_george",speed=min(1.18,sp+0.15),lang="en-gb")
    a=proc(trim(a),pitch,gain,"whisper" in fl)
    meta.append(dict(i=i,text=txt,start=round(t,3),end=round(t+len(a)/SR,3),flags=fl))
    out.append(a); t+=len(a)/SR; p=pause*0.66; out.append(np.zeros(int(p*SR))); t+=p
out.append(np.zeros(int(TAIL*SR))); t+=TAIL
v=np.concatenate(out).astype(np.float32); v=v/np.abs(v).max()*0.89
sf.write("voice_raw.wav",v,SR)
rep={"Forty-six":"46","nineteen sixty-seven":"1967","fifteenth":"15th","Thirty-one":"31","thirteen":"13","nineteen seventy-five":"1975","twelve-foot":"12-foot","eye-bar":"eyebar","five p.m":"5 p.m"}
for m in meta:
    for a,b in rep.items(): m["text"]=m["text"].replace(a,b)
json.dump(dict(total=round(t,3),phrases=meta),open("voice_meta.json","w"),indent=1)
print("total",round(t,2))
for m in meta: print(f'{m["start"]:5.1f}-{m["end"]:5.1f} {m["text"][:40]}')
