import json, numpy as np, soundfile as sf, subprocess
SR=24000
a,_=sf.read("vo.wav")
ST=[0,5.642449,12.329796,18.677551,23.04,25.155918,31.268571,34.821224,40.228571,42.736327,47.986939,50.756]
TX=["A road... paved with yellow bricks. One kilometre under the Pacific.", "In 2022, the ship Nautilus sent a robot down an undersea mountain, north of Hawaii.", "Its camera found bricks. Flat blocks, straight edges, lined up like a path.", "The crew joked: the road to Atlantis? The yellow brick road?", "Then it got stranger.", "Right beside it, the seabed looked like a dried-up lake bed... a baked crust you could peel.", "Built road, or natural? Comment one word.", "I post one real, strange find like this every day. Follow for tomorrow's.", "The answer? Volcanic rock.", "Old eruptions heated it, cooled it, and cracked it... at right angles.", "So on camera, it still looks like"]
GAP=[.8*g for g in [.15,.12,.2,.3,.12,.3,.3,.3,.12,.12,0]]
FL=['hook','','','','hit','','','','hit','hit','']
TEMPO=1.19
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
rep={'One kilometre':'1 kilometre'}
for m in meta:
    for x,y in rep.items(): m["text"]=m["text"].replace(x,y)
json.dump(dict(total=round(t,3),phrases=meta),open("voice_meta.json","w"),indent=1)
print("total",round(t,2),[m['start'] for m in meta])
