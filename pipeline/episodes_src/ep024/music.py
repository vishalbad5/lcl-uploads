import json, numpy as np, soundfile as sf
SR=48000; M=json.load(open("voice_meta.json")); P=M["phrases"]; T=M["total"]; N=int(T*SR); t=np.arange(N)/SR
rng=np.random.default_rng(23); W=json.load(open("words.json"))
def ps(i): return P[i]["start"]
def pe(i): return P[i]["end"]
def lp(x,fc):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X/(1+(f/fc)**4),len(x))
def bp(x,lo,hi):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X*((f>lo)&(f<hi)),len(x))
def saw(f,ph=0): return 2*((f*t+ph)%1)-1
L=np.zeros(N); R=np.zeros(N)
def add(x,pan=0,g=1.0,start=0):
    s=int(start*SR)
    if s>=N or s<0: return
    x=x[:N-s]; L[s:s+len(x)]+=x*g*np.sqrt(0.5*(1-pan)); R[s:s+len(x)]+=x*g*np.sqrt(0.5*(1+pan))
# icy drone D minor, cyclic tension curve (same level at both ends so it loops)
root=65.41; dr=np.zeros(N)
for f,g in [(root,1),(root*1.004,.9),(root*1.5,.5),(root*2.003,.3),(root*2.38,.18)]: dr+=g*saw(f,rng.random())
dr=lp(dr,260); dr/=np.abs(dr).max()
end=T
ten=np.interp(t,[0,6,12,22,30,37,41.4,42,48,49,55,end-2.3,end],[.75,.7,.75,.85,.9,1,1,.45,.8,.6,.8,.75,.75])
add(dr*ten,0,0.16)
# high glassy pad (ice)
pad=sum(np.sin(2*np.pi*f*t+rng.random()*6)*g for f,g in [(523.3,1),(622.3,.6),(784,.4),(1046.5,.2)])
pad*=0.5+0.5*np.sin(2*np.pi*t*0.11)**2; add(pad*ten,0.3,0.010); add(np.roll(pad,9000)*ten,-0.3,0.010)
# radio static bed
st=bp(rng.standard_normal(N),1800,7500); st/=np.abs(st).max()
add(st*(0.5+0.5*np.sin(2*np.pi*t*0.23)),0,0.012)
# typewriter clicks during the memo section + military snare roll
def click(g=0.06):
    n=int(0.03*SR); tt=np.arange(n)/SR; return bp(rng.standard_normal(n),1500,9000)*np.exp(-tt*180)
x=ps(3)
while x<ps(6):
    add(click(),rng.uniform(-.4,.4),0.10,x); x+=rng.uniform(0.07,0.16)
def snare(at,g):
    n=int(0.18*SR); tt=np.arange(n)/SR; add(bp(rng.standard_normal(n),180,6000)*np.exp(-tt*28),0,g,at)
x=ps(6)
while x<ps(11)-0.2:
    snare(x,0.05); snare(x+60/104*0.75,0.025); x+=60/104
# pulse bass in mid sections
def pulses(a,b,bpm=104,f=36.7,g=0.12):
    p=60/bpm; x=a; k=0
    while x<b:
        n=int(0.25*SR); tt=np.arange(n)/SR
        add(np.tanh(2.4*np.sin(2*np.pi*f*(2 if k%4==3 else 1)*tt))*np.exp(-tt*9),0,g,x); x+=p/2; k+=1
pulses(ps(6),ps(11)-0.3,104,32.7,0.12); pulses(ps(13),ps(16)-0.2,96,32.7,0.09)
# risers + impacts
def riser(a,b,g=0.05):
    n=int((b-a)*SR); tt=np.arange(n)/SR; k=tt/tt[-1]
    nz=bp(rng.standard_normal(n),300,6000); nz/=np.abs(nz).max()
    add((nz*0.6+np.sin(2*np.pi*(200+900*k**2)*tt)*0.4)*k**2.2,0,g,a)
def impact(at,g=0.5):
    n=int(1.6*SR); tt=np.arange(n)/SR
    y=np.sin(2*np.pi*(52*np.exp(-tt*2)+30)*tt)*np.exp(-tt*3.2)
    nz=lp(rng.standard_normal(n),900)*np.exp(-tt*14); add(y+nz*0.25,0,g,at)
def zap(at,g=0.10):  # radio burst
    n=int(0.5*SR); tt=np.arange(n)/SR
    y=np.sign(np.sin(2*np.pi*(900+3000*tt)*tt))*np.exp(-tt*8)*(rng.random(n)>0.3); add(bp(y,500,6000),0,g,at)
BLOW=W["10"][-3][0]; SHIP=W["6"][1][0]
hits=[W["1"][0][0], SHIP, BLOW, ps(13)]
riser(ps(10),BLOW); riser(ps(13)-1.2,ps(13))
for h in hits: impact(h,0.42)
for a in [W["10"][4][0]]: zap(a,0.08)
for h in [SHIP,BLOW]:
    n=int(2.5*SR); tt=np.arange(n)/SR; add(lp(rng.standard_normal(n),500)*np.exp(-tt*1.6),0,0.35,h)
# candle bell under end text
bt=end-2.2; n=int(2.2*SR); tt=np.arange(n)/SR
add(sum(np.sin(2*np.pi*f*tt)*g for f,g in [(523.3,1),(1046.5,.35),(1568,.15)])*np.exp(-tt*1.6),0,0.05,bt)
out=np.stack([L,R],1)
# seamless loop: crossfade last 1.0 s toward the first 1.0 s
c=int(1.0*SR); k=np.linspace(0,1,c)[:,None]; out[-c:]=out[-c:]*(1-k)+out[:c]*k
out/=np.abs(out).max()/0.8; sf.write("music.wav",out.astype(np.float32),SR); print("music ok",T)
