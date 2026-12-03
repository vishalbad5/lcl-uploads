import json, numpy as np, soundfile as sf, subprocess
SR=48000; v,_=sf.read("full.wav")
S=[0,6.530612,11.781224,18.390204,22.752653,27.663673,30.82449,36.466939,43.702857,47.490612,50.808163,58.200816,60.708571,64.261224,69.746939,74.109388]
TXT=["Two red eyes. Ten-foot wings. And it's chasing your car at 100 miles an hour.","Point Pleasant, West Virginia. November 15th, 1966.","Two young couples drive past an old wartime explosives site the locals call the TNT area.","Near an empty power plant, something stands up in the headlights.","Taller than a man. Grey. Wings folded behind its back.","And those eyes... glowing red.","They floor it. They claim it follows them, right over the car, all the way to town.","The next day, the local paper calls it a man-sized bird. An editor gives it a name: Mothman.","Over the next year, people report it again and again.","Monster... or bird? Comment one word.","A wildlife biologist says it was a sandhill crane: almost as tall as a man, with a red patch on its head.","The sheriff blames a giant heron.","But the couples insisted: that was no bird.","And 13 months later, the town's bridge fell. Part two is next.","Because some say, right before it fell, people saw..."]
GAP=[0.3,0.15,0.1,0.25,0.15,0.3,0.15,0.15,0.2,0.35,0.15,0.2,0.3,0.25,0]
FL={0:"hook",5:"hit",9:"hit",12:"hit",13:"hit",14:"whisper"}
def trim(a,th=0.01):
    i=np.where(np.abs(a)>th)[0]; return a[max(0,i[0]-int(.02*SR)):min(len(a),i[-1]+int(.06*SR))]
segs=[trim(v[int(S[k]*SR):int(S[k+1]*SR)]) for k in range(15)]
raw=sum(len(s) for s in segs)/SR+sum(GAP)+0.1+2.2
TARGET=69.4; tempo=max(1.0,(raw-2.3-sum(GAP))/(TARGET-2.3-sum(GAP)))
print("raw",round(raw,2),"tempo",round(tempo,3))
def st(a):
    if tempo<=1.001: return a
    sf.write("t_in.wav",a,SR); subprocess.run(["ffmpeg","-y","-loglevel","error","-i","t_in.wav","-af",f"rubberband=tempo={tempo:.4f}:pitchq=quality","t_out.wav"],check=True); return sf.read("t_out.wav")[0]
out=[np.zeros(int(.1*SR))]; t=.1; meta=[]
for k,a in enumerate(segs):
    a=st(a); meta.append(dict(i=k,text=TXT[k],start=round(t,3),end=round(t+len(a)/SR,3),flags=FL.get(k,"")))
    out.append(a); t+=len(a)/SR; out.append(np.zeros(int(GAP[k]*SR))); t+=GAP[k]
out.append(np.zeros(int(2.2*SR))); t+=2.2
x=np.concatenate(out).astype(np.float32); x=x/np.abs(x).max()*0.89; sf.write("voice_raw.wav",x,SR)
json.dump(dict(total=round(t,3),phrases=meta),open("voice_meta.json","w"),indent=1)
print("total",round(t,2)); [print(m["i"],m["start"],m["end"],m["text"][:28]) for m in meta]
