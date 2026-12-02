import json, numpy as np, soundfile as sf
SR=48000; M=json.load(open("voice_meta.json")); P=M["phrases"]; T=M["total"]; N=int(T*SR); t=np.arange(N)/SR
rng=np.random.default_rng(27); W=json.load(open("words.json"))
def ps(i): return P[i]["start"]
def w(i,k): return W[str(i)][k][0]
def lp(x,fc):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X/(1+(f/fc)**4),len(x))
def bp(x,lo,hi):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X*((f>lo)&(f<hi)),len(x))
L=np.zeros(N); R=np.zeros(N)
def add(x,pan=0,g=1.0,start=0):
    s=int(start*SR)
    if s>=N or s<0: return
    x=x[:N-s]; L[s:s+len(x)]+=x*g*np.sqrt(0.5*(1-pan)); R[s:s+len(x)]+=x*g*np.sqrt(0.5*(1+pan))
end=T
# low drone (D minor, detuned organ-ish), level matched at both ends for loop
end=T
# dark low drone (A minor) under a wonky sideshow waltz; same level at both ends for the loop
root=55.0; dr=np.zeros(N)
for f,g in [(root,1),(root*1.005,.8),(root*1.5,.4),(root*2,.3)]: dr+=g*np.sin(2*np.pi*f*t+rng.random()*6)
dr=lp(dr,260); dr/=np.abs(dr).max()
ten=np.interp(t,[0,5,12,15,20,29,33,38,41,45,49,53,56,end-2.2,end],[.8,.7,.85,.9,.8,.8,.7,.9,.7,.9,1,1,.6,.8,.8])
add(dr*ten,0,0.2)
def note(f,at,g=0.04,d=0.5,det=1.0):
    n=int(d*SR); tt=np.arange(n)/SR; ff=f*det*(1+0.004*np.sin(2*np.pi*5*tt))
    y=(np.sign(np.sin(2*np.pi*ff*tt))*0.35+np.sin(2*np.pi*ff*tt)+.3*np.sin(4*np.pi*ff*tt))*np.exp(-tt*3); add(lp(y,2500),rng.uniform(-.3,.3),g,at)
# waltz: oom-pah-pah bass + melody, original, slightly detuned (calliope feel)
beat=0.42; mel=[659,622,659,494,587,523,440,0,523,659,880,831,659,0,494,523]
bass=[110,110,82.4,82.4]
def waltz(a,b,g=1.0):
    x=a; i=0
    while x<b-0.3:
        bar=i//3; pos=i%3
        bf=bass[bar%4]
        note(bf if pos==0 else bf*2*1.5 if pos==1 else bf*2*1.5,x,0.035*g,0.35,0.99)
        m=mel[i%len(mel)]
        if m and pos!=2: note(m,x,0.03*g,0.5,1.012)
        x+=beat; i+=1
waltz(0.15,ps(3),1.0); waltz(ps(9),ps(11)-0.2,1.2); waltz(ps(15),end-0.3,0.8)
def impact(at,g=0.45):
    n=int(1.6*SR); tt=np.arange(n)/SR; y=np.sin(2*np.pi*(52*np.exp(-tt*2)+30)*tt)*np.exp(-tt*3.2); add(y+lp(rng.standard_normal(n),900)*np.exp(-tt*14)*.25,0,g,at)
def chop(at):
    n=int(.5*SR); tt=np.arange(n)/SR; add(lp(rng.standard_normal(n),2500)*np.exp(-tt*30)+np.sin(2*np.pi*(160*np.exp(-tt*20)+70)*tt)*np.exp(-tt*12),0,0.5,at)
def flap(at,k=5,g=0.05):
    for j in range(k):
        n=int(.12*SR); tt=np.arange(n)/SR; add(bp(rng.standard_normal(n),300,2500)*np.sin(np.pi*tt/.12),rng.uniform(-.5,.5),g,at+j*0.11)
def tap(at,g=0.08):
    n=int(.06*SR); tt=np.arange(n)/SR; add(bp(rng.standard_normal(n),800,4000)*np.exp(-tt*80),rng.uniform(-.3,.3),g,at)
def gurgle(at,d=1.0,g=0.06):
    n=int(d*SR); tt=np.arange(n)/SR; y=bp(rng.standard_normal(n),200,1200)*(0.5+0.5*np.sin(2*np.pi*11*tt))*np.sin(np.pi*tt/d); add(y,0,g,at)
def drip(at,g=0.06):
    n=int(.15*SR); tt=np.arange(n)/SR; add(np.sin(2*np.pi*(900+1400*tt/.15)*tt)*np.exp(-tt*35),0.2,g,at)
def thump(at,g):
    n=int(.3*SR); tt=np.arange(n)/SR; add(np.sin(2*np.pi*(55*np.exp(-tt*6)+38)*tt)*np.exp(-tt*14),0,g,at)
def riser(a,b,g=0.05):
    n=int((b-a)*SR); tt=np.arange(n)/SR; k=tt/tt[-1]; nz=bp(rng.standard_normal(n),300,6000); nz/=np.abs(nz).max()
    add((nz*0.6+np.sin(2*np.pi*(180+800*k**2)*tt)*0.4)*k**2.2,0,g,a)
def buzz(a,b,g=0.012):
    n=int((b-a)*SR); tt=np.arange(n)/SR; add(np.sign(np.sin(2*np.pi*120*tt))*(np.sin(2*np.pi*3.3*tt)>-0.7),0.3,g,a)
impact(w(0,3),0.35); riser(ps(3),w(3,5),0.05); chop(w(3,5)); impact(w(3,5),0.4)
flap(w(4,4),6,0.06); impact(w(4,5),0.3)
x=ps(5)
while x<w(5,6): tap(x); x+=0.33
gurgle(w(5,10),1.2,0.05)
for j in range(5): drip(ps(7)+0.6+j*0.8)
chop(w(8,9)); impact(w(8,9),0.3)
buzz(ps(12),ps(13)); impact(w(12,10),0.4)
x=ps(14)
while x<ps(15)-.3: thump(x,.2); thump(x+.24,.11); x+=1.0
bt=end-2.2; n=int(2.2*SR); tt=np.arange(n)/SR
add(sum(np.sin(2*np.pi*f*tt)*g for f,g in [(440,1),(880,.35),(1320,.15)])*np.exp(-tt*1.6),0,0.05,bt)
out=np.stack([L,R],1); c=int(1.0*SR); k=np.linspace(0,1,c)[:,None]; out[-c:]=out[-c:]*(1-k)+out[:c]*k
out/=np.abs(out).max()/0.8; sf.write("music.wav",out.astype(np.float32),SR); print("music ok",T)
