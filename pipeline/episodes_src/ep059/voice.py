import json, numpy as np, soundfile as sf, subprocess
SR=24000
a,_=sf.read("vo.wav")
ST=[0,5.407347,9.926531,14.210612,18.181224,20.140408,22.021224,26.77551,30.484898,35.892245,39.209796,43.41551,47.856]
TX=["This red snowman... is floating six and a half billion kilometres from the Sun.", "Eight years ago this week, a NASA spacecraft flew right past it.", "New Horizons. The most distant flyby in history.", "The first photos showed two balls of ice, stuck together.", "Then the probe looked back.", "It isn't round at all.", "It's flat. Like a pancake... glued to a dented walnut.", "Snowman, or pancake? Comment one word.", "I post one real, strange find like this every day. Follow for tomorrow's.", "So how did two halves join, out here?", "They drifted together slower than a bicycle... and stuck.", "Billions of years later, they're still holding on. And"]
GAP=[.8*g for g in [.15,.12,.2,.35,.12,.15,.35,.3,.3,.15,.3,0]]
FL=['hook','','','','','hit','hit','','','','hit','']
TEMPO=1.14
def trim(x,th=0.01):
    i=np.where(np.abs(x)>th)[0]; return x[max(0,i[0]-int(.02*SR)):min(len(x),i[-1]+int(.05*SR))]
out=[np.zeros(int(.12*SR))]; t=.12; meta=[]
for i,txt in enumerate(TX):
    seg=trim(a[int(ST[i]*SR):int(ST[i+1]*SR)])
    sf.write("tmp.wav",seg,SR); subprocess.run(["ffmpeg","-y","-loglevel","error","-i","tmp.wav","-af",f"silenceremove=stop_periods=-1:stop_duration=0.32:stop_threshold=-42dB:stop_silence=0.26,atempo={TEMPO}","tmp2.wav"],check=True); seg=sf.read("tmp2.wav")[0]
    meta.append(dict(i=i,text=txt,start=round(t,3),end=round(t+len(seg)/SR,3),flags=FL[i])); out.append(seg); t+=len(seg)/SR
    out.append(np.zeros(int(GAP[i]*SR))); t+=GAP[i]
out.append(np.zeros(int(1.4*SR))); t+=1.4
v=np.concatenate(out).astype(np.float32); v=v/np.abs(v).max()*0.89; sf.write("voice_raw.wav",v,SR)
rep={'six and a half billion kilometres':'6.5 billion km'}
for m in meta:
    for x,y in rep.items(): m["text"]=m["text"].replace(x,y)
json.dump(dict(total=round(t,3),phrases=meta),open("voice_meta.json","w"),indent=1)
print("total",round(t,2),[m['start'] for m in meta])
