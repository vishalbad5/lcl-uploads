import json, numpy as np, soundfile as sf
SR=48000; M=json.load(open("voice_meta.json")); P=M["phrases"]; T=M["total"]; N=int(T*SR); t=np.arange(N)/SR
rng=np.random.default_rng(32); W=json.load(open("words.json"))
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
LOOPCUT_=1.6
# E-minor drone, tension curve, equal level at both ends for the loop
root=55.0; dr=np.zeros(N)
for f,g in [(root,1),(root*1.006,.8),(root*1.498,.45),(root*2.0,.3),(root*2.38,.2)]: dr+=g*np.sin(2*np.pi*f*t+rng.random()*6)+0.25*g*np.sign(np.sin(2*np.pi*f*t))
dr=lp(dr,280); dr/=np.abs(dr).max()
ten=np.interp(t,[0,4,6,9,12,15,18,21,24,27,30,34,39,end-2.2,end],[.85,.7,.85,.75,1,.85,.75,.8,.95,.8,.75,.95,.85,.85,.85])
add(dr*ten,0,0.17)
def pluck(f,d=2.2,g=0.06,at=0,pan=0.0):
    n=int(d*SR); p=int(SR/f); buf=rng.uniform(-1,1,p); y=np.zeros(n)
    for i in range(n): y[i]=buf[i%p]; buf[i%p]=0.5*(buf[i%p]+buf[(i+1)%p])*0.996
    add(y*np.exp(-np.arange(n)/SR*1.2),pan,g,at)
# SFX
def whoosh(a,d,g=0.18,pan=0):
    n=int(d*SR); tt=np.arange(n)/SR; k=np.sin(np.pi*tt/d)**2; y=bp(rng.standard_normal(n),150,2500)*k; y/=np.abs(y).max(); add(y,pan,g,a)
def impact(at,g=0.45):
    n=int(1.6*SR); tt=np.arange(n)/SR; y=np.sin(2*np.pi*(50*np.exp(-tt*2)+30)*tt)*np.exp(-tt*3.2); add(y+lp(rng.standard_normal(n),900)*np.exp(-tt*14)*.25,0,g,at)
def screech(at,d=0.9,g=0.05):
    n=int(d*SR); tt=np.arange(n)/SR; fr=2600+900*np.sin(2*np.pi*11*tt)+600*tt/d; y=np.sin(2*np.pi*np.cumsum(fr)/SR)*np.sin(np.pi*tt/d)**0.6
    add(y+0.3*bp(rng.standard_normal(n),3000,8000)*np.sin(np.pi*tt/d),0.2,g,at)
def engine(a,b,g=0.10):
    n=int((b-a)*SR); tt=np.arange(n)/SR; f=38+10*np.minimum(1,tt/1.5); y=np.sin(2*np.pi*np.cumsum(f)/SR)+0.5*np.sign(np.sin(2*np.pi*np.cumsum(f*2)/SR))
    y=lp(y,400)*np.minimum(1,tt/0.3)*np.minimum(1,(b-a-tt)/0.4); add(y,0,g,a)
def click(at,g=0.2):
    n=int(.04*SR); tt=np.arange(n)/SR; add(bp(rng.standard_normal(n),1500,8000)*np.exp(-tt*120),0.1,g,at)
def riser(a,b,g=0.05):
    n=int((b-a)*SR); tt=np.arange(n)/SR; k=tt/tt[-1]; nz=bp(rng.standard_normal(n),300,6000); nz/=np.abs(nz).max()
    add((nz*0.6+np.sin(2*np.pi*(180+800*k**2)*tt)*0.4)*k**2.2,0,g,a)
def creak(at,d=1.2,g=0.07):
    n=int(d*SR); tt=np.arange(n)/SR; fr=90+40*np.sin(2*np.pi*3*tt); y=np.sign(np.sin(2*np.pi*np.cumsum(fr)/SR))*np.sin(np.pi*tt/d); add(lp(y,1200),-.3,g,at)
def crash(at,g=0.35):
    n=int(2.5*SR); tt=np.arange(n)/SR; y=lp(rng.standard_normal(n),2500)*np.exp(-tt*1.6); add(y,0,g,at); impact(at,0.5)


def bell(at,g=0.06,f=523.3):
    n=int(2.5*SR); tt=np.arange(n)/SR; add(sum(np.sin(2*np.pi*f*m*tt)*a for m,a in [(1,1),(2.76,.4),(5.4,.15)])*np.exp(-tt*1.8),0,g,at)
def hop(at,g=0.07):
    n=int(.08*SR); tt=np.arange(n)/SR; add(lp(rng.standard_normal(n),900)*np.exp(-tt*60),0.3*np.sin(at*5),g,at)
def press(at,g=0.35):
    impact(at,g); n=int(.25*SR); tt=np.arange(n)/SR; add(bp(rng.standard_normal(n),200,3000)*np.exp(-tt*25),0,g*0.5,at)
def quill(a,d,g=0.05):
    n=int(d*SR); tt=np.arange(n)/SR; y=bp(rng.standard_normal(n),2500,8000)*(0.4+0.6*np.abs(np.sin(2*np.pi*3*tt))); add(y*np.sin(np.pi*tt/d),0.2,g,a)


def clang(at,g=0.12,f=410):
    n=int(2.0*SR); tt=np.arange(n)/SR; add(sum(np.sin(2*np.pi*f*r*tt)*a_*np.exp(-tt*(2+3*r)) for r,a_ in [(1,1),(2.31,.6),(3.9,.4),(5.6,.25)]),0.2,g,at)
def heart(a,b,g=0.22,bpm=72):
    x=a
    while x<b:
        for o,gg in [(0,1),(0.18,0.7)]:
            n=int(.18*SR); tt=np.arange(n)/SR; add(np.sin(2*np.pi*48*tt)*np.exp(-tt*22),0,g*gg,x+o)
        x+=60/bpm
def rain(a,b,g=0.035):
    n=int((b-a)*SR); tt=np.arange(n)/SR; y=bp(rng.standard_normal(n),900,7000); y/=np.abs(y).max(); add(y*np.minimum(1,np.minimum(tt,(b-a)-tt)/0.5),0,g,a)
# sparse low piano-like plucks, minor
for i_,base in enumerate(np.arange(1.0,end-3,3.2)):
    for j,f in enumerate([110.0,130.8,164.8] if i_%2==0 else [98.0,123.5,146.8]): pluck(f,1.6,0.05,base+j*0.5,0.3*np.sin(j))
def wind(a,b,g=0.03):
    n=int((b-a)*SR); tt=np.arange(n)/SR; y=bp(rng.standard_normal(n),120,1400); y/=np.abs(y).max(); y*=0.6+0.4*np.sin(2*np.pi*0.13*tt+1)
    add(y*np.minimum(1,np.minimum(tt,(b-a)-tt)/0.5),0,g,a)
def bubble(a,b,g=0.03):
    x=a
    while x<b:
        n=int(.06*SR); tt=np.arange(n)/SR; f=300+500*rng.random(); add(np.sin(2*np.pi*f*(1+3*tt)*tt)*np.exp(-tt*50),rng.uniform(-.6,.6),g,x); x+=rng.uniform(0.08,0.35)
def honk(at,g=0.03,f=620):
    n=int(.22*SR); tt=np.arange(n)/SR; y=np.sign(np.sin(2*np.pi*(f-120*tt/0.22)*tt))*np.sin(np.pi*tt/0.22); add(lp(y,2200),rng.uniform(-.7,.7),g,at)
def crack(at,g=0.12):
    n=int(.12*SR); tt=np.arange(n)/SR; add(bp(rng.standard_normal(n),800,7000)*np.exp(-tt*45),0.1,g,at)
def ping(at,g=0.06,f=1250):
    n=int(.9*SR); tt=np.arange(n)/SR; add(np.sin(2*np.pi*f*tt)*np.exp(-tt*6)+0.3*np.sin(2*np.pi*f*2.01*tt)*np.exp(-tt*9),0.2,g,at)
def hum(a,b,g=0.03):
    n=int((b-a)*SR); tt=np.arange(n)/SR; y=np.sin(2*np.pi*100*tt)+0.5*np.sign(np.sin(2*np.pi*150*tt))*0.3+0.3*np.sin(2*np.pi*(300+20*np.sin(2*np.pi*0.7*tt))*tt)
    y=lp(y,1500)*(0.7+0.3*np.sin(2*np.pi*5*tt))*np.minimum(1,np.minimum(tt,(b-a)-tt)/0.3); add(y,0,g,a)
def low(a,b,g=0.05):
    n=int((b-a)*SR); tt=np.arange(n)/SR; y=lp(rng.standard_normal(n),160); y/=np.abs(y).max(); add(y*np.minimum(1,np.minimum(tt,(b-a)-tt)/0.4),0,g,a)
def suck(a,d=1.1,g=0.2):
    n=int(d*SR); tt=np.arange(n)/SR; y=bp(rng.standard_normal(n),250,3500); y/=np.abs(y).max(); add(y*np.minimum(1,tt/0.15)*np.exp(-np.maximum(0,tt-0.7)*9),0,g,a)
    f=120+500*(tt/d)**2; add(np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*tt/d),0,g*0.35,a)
J=np.zeros(N)
def julia(a,d,g=0.12,f0=300):
    n=int(d*SR); tt=np.arange(n)/SR; u=tt/d
    f=f0*(1+0.55*np.sin(np.pi*u)**1.3-0.12*u)+6*np.sin(2*np.pi*5.2*tt)
    ph=2*np.pi*np.cumsum(f)/SR; y=sum(np.sin(k*ph)*a_ for k,a_ in [(1,1),(2,.55),(3,.35),(4,.2),(5,.12),(6,.07)])
    y=bp(y,180,2400)+0.15*bp(rng.standard_normal(n),250,1200)*np.sin(np.pi*u)
    y*=np.sin(np.pi*u)**0.8; y/=np.abs(y).max()+1e-9
    s_=int(a*SR); m=min(n,N-s_); J[s_:s_+m]+=y[:m]*g; add(y,0.1*np.sin(a),g,a)
def scrape(a,d,g=0.06):
    n=int(d*SR); tt=np.arange(n)/SR; y=bp(rng.standard_normal(n),400,3500)*(0.35+0.65*np.abs(np.sin(2*np.pi*3.1*tt))**3); y/=np.abs(y).max(); add(y*np.minimum(1,np.minimum(tt,d-tt)/0.1),0.2,g,a)
def whirr(a,b,g=0.03):
    n=int((b-a)*SR); tt=np.arange(n)/SR; f=170+25*np.sin(2*np.pi*.5*tt); y=np.sin(2*np.pi*np.cumsum(f)/SR)+.4*np.sin(2*np.pi*np.cumsum(f*2.01)/SR); add(y*np.minimum(1,np.minimum(tt,(b-a)-tt)/0.3),-.2,g,a)
low(0,end,0.07); bubble(0,end,0.010); impact(0.05,0.4); scrape(0.3,1.5,0.07); ping(0.1,0.05,900)
whoosh(w(0,5)-0.2,0.5,0.14); riser(w(0,6),w(0,11),0.06); impact(w(0,11),0.45)
for q in range(5): click(w(0,11)+q*0.12,0.16)
whoosh(ps(1)-0.2,0.5,0.12); click(w(1,1),0.2); whirr(w(1,2),w(1,9),0.045); [ping(w(1,2)+q*0.75,0.05,1250) for q in range(4)]; impact(w(1,6),0.35); ping(w(1,9),0.06,1500); ping(w(1,12),0.04,1500)
clang(ps(2),0.07,520); whoosh(w(2,3)-0.2,0.5,0.12); [click(w(2,10)+q*0.13,0.22) for q in range(9)]; [press(w(2,12)+q*0.16,0.10) for q in range(6)]
whoosh(ps(3)-0.2,0.4,0.1); ping(w(3,1),0.04,1800); scrape(w(3,6),1.3,0.08); impact(w(3,8),0.3)
riser(ps(4)-0.9,w(4,3),0.07); impact(w(4,3),0.5); low(w(4,3),w(4,11),0.12); whoosh(w(4,5)-0.2,0.5,0.12); click(w(4,11),0.3); impact(w(4,12),0.45); whoosh(w(4,15)-0.2,0.5,0.12)
for q,k_ in ((0,2),(1,3),(2,5)): whoosh(w(5,k_)-0.18,0.4,0.13,(-1)**q*.4); 
click(w(5,2),0.25); click(w(5,4),0.25); impact(w(5,5),0.3)
heart(ps(6),ps(7),0.24,84); riser(ps(6),w(6,5),0.06); impact(w(6,5),0.5)
bell(w(7,3),0.05,392.0); suck(w(7,5)-0.1,1.3,0.10)
suck(ps(8)+0.3,1.2,0.16); suck(ps(8)+1.4,1.2,0.16); whirr(ps(8),w(8,8),0.05); impact(w(8,8),0.5)
scrape(w(9,1),1.0,0.10); whoosh(w(9,4)-0.2,0.5,0.12); [press(w(9,5)+q*0.42,0.14) for q in range(3)]; impact(w(9,7),0.3); heart(w(9,7),ps(10),0.2,90)
wind(ps(10),w(10,12),0.05); ping(w(10,2),0.05,1100); whoosh(w(10,4)-0.2,0.5,0.1); [click(w(10,12)+q*0.09,0.10) for q in range(10)]; whoosh(w(10,16)-0.2,0.4,0.12); impact(w(10,20),0.35)
whirr(ps(11),w(11,3),0.03); [whoosh(w(11,3)-0.15+q*0.55,0.35,0.10,(-1)**q*.4) for q in range(4)]; bell(w(11,10),0.06,523.3)
heart(ps(12),end-1.75,0.2,76); riser(ps(12),end-1.75,0.07); impact(end-1.75,0.35)
bt=end-2.2; n=int(2.2*SR); tt=np.arange(n)/SR
add(sum(np.sin(2*np.pi*f*tt)*g for f,g in [(523.3,1),(1046.5,.35),(1569.8,.15)])*np.exp(-tt*1.6),0,0.05,bt)
out=np.stack([L,R],1); c=int(1.0*SR); k=np.linspace(0,1,c)[:,None]; out[-c:]=out[-c:]*(1-k)+out[:c]*k
out/=np.abs(out).max()/0.8; sf.write("music.wav",out.astype(np.float32),SR); print("music ok",T)
