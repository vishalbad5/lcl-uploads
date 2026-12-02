import json, numpy as np, soundfile as sf
SR=48000; v,_=sf.read("full.wav")
S=[0,6.347755,9.508571,13.635918,19.356735,25.155918,30.641633,33.645714,36.153469,41.482449,46.811429,50.520816,55.849796,59.637551,62.406531,66.612245]
L=[(S[i],S[i+1]-S[i]) for i in range(15)]
TXT=["Ten feet tall. A glowing red face. A hood shaped like the ace of spades.","And it was hissing at seven people in the dark.","West Virginia. September 12th, 1952.","A fireball streaks over the town of Flatwoods... and comes down on a hilltop farm.","Five boys, a young guardsman, and a mother named Kathleen May climb up to find it.","A pulsing red light. A sharp, metallic mist that burns their noses.","Then a flashlight swings up into a tree...","and something is standing there.","Glowing eyes. Claw-like hands. And it glides toward them.","They run. Later, the boys feel sick. Their throats swell.","Alien... or owl? Comment one word.","Skeptics say the fireball was a meteor. The red light, an aircraft beacon.","And the monster? A barn owl, sitting on a branch.","But seven people swore they saw it.","And to this day, Flatwoods remembers what came down that night."]
ORDER=[0,1,2,3,4,5,6,7,8,10,9,11,12,13,14]
GAP={0:0.25,1:0.15,2:0.15,3:0.15,4:0.15,5:0.2,6:0.1,7:0.35,8:0.3,10:0.35,9:0.2,11:0.15,12:0.35,13:0.2,14:0}
FL={0:"hook",1:"hit",7:"hit",10:"hit",12:"hit",13:"hit",14:"whisper"}
def trim(a,th=0.01):
    i=np.where(np.abs(a)>th)[0]; return a[max(0,i[0]-int(.02*SR)):min(len(a),i[-1]+int(.08*SR))]
TAIL=2.2; out=[np.zeros(int(.1*SR))]; t=.1; meta=[]
for j,k in enumerate(ORDER):
    s,d=L[k]; a=trim(v[int(s*SR):int((s+d)*SR)])
    meta.append(dict(i=j,text=TXT[k],start=round(t,3),end=round(t+len(a)/SR,3),flags=FL.get(k,"")))
    out.append(a); t+=len(a)/SR; g=GAP[k]; out.append(np.zeros(int(g*SR))); t+=g
out.append(np.zeros(int(TAIL*SR))); t+=TAIL
x=np.concatenate(out).astype(np.float32); x=x/np.abs(x).max()*0.89; sf.write("voice_raw.wav",x,SR)
json.dump(dict(total=round(t,3),phrases=meta),open("voice_meta.json","w"),indent=1)
print("total",round(t,2)); [print(m["i"],m["start"],m["end"],m["text"][:30]) for m in meta]
