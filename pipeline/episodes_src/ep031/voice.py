import json, numpy as np, soundfile as sf, subprocess
SR=48000; v,_=sf.read("full.wav")
S=[0, 7.88898, 11.441633, 15.882449, 19.2, 23.797551, 31.764898, 36.597551, 40.724898, 50.12898, 54.569796, 59.324082, 64.574694, 67.657143, 69.694694]
TXT=["A boy stumbles into a city square. He can barely walk. He repeats one sentence, over and over.", "Nuremberg, Germany. 1828.", "In his hand, a letter: keep him... or hang him.", "His name, it says, is Kaspar Hauser.", "Ask him anything: I don't know. Horse! Horse!", "His story? Years in a dark cell. Bread and water every morning. A man who never showed his face.", "Then a rumor: he's a stolen prince, swapped at birth.", "Lost prince... or liar? Comment one word.", "1833. He staggers home, stabbed in the chest. A stranger, he says, handed him a purse... then struck.", "Inside it, a note. Written backwards, like in a mirror.", "Three days later, he's dead. Some believed he did it himself.", "In 2024, DNA from his hair proved it: no prince.", "So who was he? Nobody knows.", "Because it all began the day..."]
GAP=[0.35,0.2,0.35,0.3,0.35,0.3,0.3,0.45,0.3,0.35,0.35,0.4,0.3,0]
FL={0:"hook",2:"hit",7:"hit",8:"hit",11:"hit",13:"whisper"}
def trim(a,th=0.01):
    i=np.where(np.abs(a)>th)[0]; return a[max(0,i[0]-int(.02*SR)):min(len(a),i[-1]+int(.06*SR))]
segs=[trim(v[int(S[k]*SR):int(S[k+1]*SR)]) for k in range(14)]
raw=sum(len(s) for s in segs)/SR+sum(GAP)+0.1+2.2
TARGET=69.5; tempo=max(1.0,(raw-2.3-sum(GAP))/(TARGET-2.3-sum(GAP)))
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
