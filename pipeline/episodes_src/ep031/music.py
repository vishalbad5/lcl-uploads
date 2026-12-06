import json, numpy as np, soundfile as sf
SR=48000; M=json.load(open("voice_meta.json")); P=M["phrases"]; T=M["total"]; N=int(T*SR); t=np.arange(N)/SR
rng=np.random.default_rng(31); W=json.load(open("words.json"))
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
# E-minor drone, tension curve, equal level at both ends for the loop
root=73.4; dr=np.zeros(N)
for f,g in [(root,1),(root*1.006,.8),(root*1.498,.45),(root*2.0,.3),(root*2.38,.2)]: dr+=g*np.sin(2*np.pi*f*t+rng.random()*6)+0.25*g*np.sign(np.sin(2*np.pi*f*t))
dr=lp(dr,280); dr/=np.abs(dr).max()
ten=np.interp(t,[0,7,11,15,23,30,35,39,43,48,52,57,62,65,end-2.2,end],[.85,.7,.8,.9,1,.85,.7,.9,1,.85,.7,.8,.75,.85,.85,.85])
add(dr*ten,0,0.17)
# original pluck motif (Karplus-Strong), slow dark Americana
def pluck(f,d=2.2,g=0.06,at=0,pan=0.0):
    n=int(d*SR); p=int(SR/f); buf=rng.uniform(-1,1,p); y=np.zeros(n)
    for i in range(n): y[i]=buf[i%p]; buf[i%p]=0.5*(buf[i%p]+buf[(i+1)%p])*0.996
    add(y*np.exp(-np.arange(n)/SR*1.2),pan,g,at)
# music-box waltz motif in D minor (original)
mot=[(587.3,0),(698.5,0.4),(880,0.8),(830.6,1.6),(659.3,2.0),(587.3,2.4)]
for base in [7.5,15.4,23.1,30.7,52.8,57.4,62.5]:
    for f,o in mot: pluck(f,1.4,0.04,base+o,-0.2)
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

def bell(at,g=0.06,f=587.3):
    n=int(2.5*SR); tt=np.arange(n)/SR; add(sum(np.sin(2*np.pi*f*m*tt)*a for m,a in [(1,1),(2.76,.4),(5.4,.15)])*np.exp(-tt*1.8),0,g,at)
def steps(a,b,g=0.12,dt=0.62):
    x=a
    while x<b:
        n=int(.12*SR); tt=np.arange(n)/SR; add(lp(rng.standard_normal(n),600)*np.exp(-tt*40),0.1*np.sign(np.sin(x*7)),g,x); x+=dt*(0.9+0.25*rng.random())
def scratch(a,d,g=0.05):
    n=int(d*SR); tt=np.arange(n)/SR; y=bp(rng.standard_normal(n),2000,7000)*(0.5+0.5*np.sign(np.sin(2*np.pi*7*tt))); add(y*np.sin(np.pi*tt/d),0.2,g,a)
def drip(at,g=0.08):
    n=int(.3*SR); tt=np.arange(n)/SR; add(np.sin(2*np.pi*(1200-800*tt/0.3)*tt)*np.exp(-tt*18),-.3,g,at)
steps(0.2,ps(1)-0.3,0.13,0.7); whoosh(w(0,7)-0.2,0.7,0.12); bell(w(0,11),0.05)
bell(w(1,0),0.06,440); whoosh(ps(2)-0.3,0.6,0.15); scratch(ps(2)+0.3,1.6,0.05); riser(w(2,4),w(2,7),0.05); impact(w(2,7),0.45)
impact(w(3,5),0.22); bell(w(4,3),0.05,349.2)
for j in range(2): impact(w(4,6+j),0.2)
drip(w(5,5)); drip(w(5,8)+0.4); drip(w(5,11)); creak(w(5,12),1.3,0.06); impact(w(5,15),0.3)
bell(w(6,5),0.06,880); whoosh(w(6,7),0.9,0.15)
impact(w(7,0),0.25); impact(w(7,3),0.35)
steps(ps(8)+0.8,w(8,4),0.12,0.45); impact(w(8,4),0.45); whoosh(w(8,9),0.7,0.12); riser(w(8,12),w(8,16),0.06); impact(w(8,16),0.5)
scratch(w(9,4),1.2,0.05); whoosh(w(9,6),0.6,0.15)
x=w(10,4); impact(x,0.3); whoosh(x-0.1,0.5,0.1)
riser(ps(11),w(11,8),0.05); impact(w(11,8),0.45)
bell(w(12,4),0.05,293.7)
steps(ps(13)+0.2,end-2.2,0.11,0.7)
bt=end-2.2; n=int(2.2*SR); tt=np.arange(n)/SR
add(sum(np.sin(2*np.pi*f*tt)*g for f,g in [(587.3,1),(1174.7,.35),(1761,.15)])*np.exp(-tt*1.6),0,0.05,bt)
out=np.stack([L,R],1); c=int(1.0*SR); k=np.linspace(0,1,c)[:,None]; out[-c:]=out[-c:]*(1-k)+out[:c]*k
out/=np.abs(out).max()/0.8; sf.write("music.wav",out.astype(np.float32),SR); print("music ok",T)
