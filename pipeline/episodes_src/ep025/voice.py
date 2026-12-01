import json, numpy as np, soundfile as sf
SR=48000; v,_=sf.read("full.wav")
L=[(0,4.832653),(4.832653,2.586122),(7.418776,3.970612),(11.389388,1.724082),(13.113469,2.586122),(15.699592,6.347755),(22.047347,2.847347),(24.894694,7.314286),(32.20898,2.429388),(34.638367,5.720816),(40.359184,2.847347),(43.206531,3.63102),(46.837551,3.160816),(49.998367,3.787755),(53.786122,3.787755)]
TXT=["A dog... with the head of a rabbit. Staring at him from the corn.","Tennessee. 1817.","Farmer John Bell raises his gun... and fires.","The creature vanishes.","That night, the knocking starts.","Scratching on the walls. Gnawing in the dark. Chains, dragging across the floor.","Then it goes after his daughter, Betsy.","Her covers torn off. Her hair pulled. Her face slapped... by hands no one can see.","And then... it speaks.","It sings hymns. It repeats two sermons, preached 13 miles apart.","And it gives itself a name. Kate.","Spirit... or trick? Comment one word.","Because Kate hated one man in that house.","And the legend says... she wanted John Bell dead.","Part two is next. And it all started with..."]
ORDER=[0,1,2,3,4,5,6,7,8,9,11,10,12,13,14]
GAP={0:0.35,1:0.15,2:0.2,3:0.35,4:0.2,5:0.15,6:0.15,7:0.35,8:0.2,9:0.3,11:0.45,10:0.3,12:0.15,13:0.45,14:0}
FL={0:"hook",3:"hit",4:"hit",8:"hit",10:"hit",13:"hit",14:"whisper"}
def trim(a,th=0.01):
    i=np.where(np.abs(a)>th)[0]; return a[max(0,i[0]-int(.02*SR)):min(len(a),i[-1]+int(.08*SR))]
TAIL=2.3; out=[np.zeros(int(.15*SR))]; t=.15; meta=[]
for j,k in enumerate(ORDER):
    s,d=L[k]; a=trim(v[int(s*SR):int((s+d)*SR)])
    meta.append(dict(i=j,text=TXT[k],start=round(t,3),end=round(t+len(a)/SR,3),flags=FL.get(k,"")))
    out.append(a); t+=len(a)/SR; g=GAP[k]; out.append(np.zeros(int(g*SR))); t+=g
out.append(np.zeros(int(TAIL*SR))); t+=TAIL
x=np.concatenate(out).astype(np.float32); x=x/np.abs(x).max()*0.89; sf.write("voice_raw.wav",x,SR)
json.dump(dict(total=round(t,3),phrases=meta),open("voice_meta.json","w"),indent=1)
print("total",round(t,2)); [print(m["i"],m["start"],m["text"][:30]) for m in meta]
