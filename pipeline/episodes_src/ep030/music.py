import json, numpy as np, soundfile as sf
SR=48000; M=json.load(open("voice_meta.json")); P=M["phrases"]; T=M["total"]; N=int(T*SR); t=np.arange(N)/SR
rng=np.random.default_rng(30); W=json.load(open("words.json"))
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
root=82.4; dr=np.zeros(N)
for f,g in [(root,1),(root*1.006,.8),(root*1.498,.45),(root*2.0,.3),(root*2.38,.2)]: dr+=g*np.sin(2*np.pi*f*t+rng.random()*6)+0.25*g*np.sign(np.sin(2*np.pi*f*t))
dr=lp(dr,280); dr/=np.abs(dr).max()
ten=np.interp(t,[0,6,14,18,21,26,30,34,40,44,50,57,62,end-2.2,end],[.85,.75,.8,.95,1,.8,.85,.9,.6,.85,.9,.7,.85,.9,.85])
add(dr*ten,0,0.17)
# original pluck motif (Karplus-Strong), slow dark Americana
def pluck(f,d=2.2,g=0.06,at=0,pan=0.0):
    n=int(d*SR); p=int(SR/f); buf=rng.uniform(-1,1,p); y=np.zeros(n)
    for i in range(n): y[i]=buf[i%p]; buf[i%p]=0.5*(buf[i%p]+buf[(i+1)%p])*0.996
    add(y*np.exp(-np.arange(n)/SR*1.2),pan,g,at)
mot=[(329.6,0),(311.1,0.55),(293.7,1.1),(220,1.65),(246.9,2.75),(196,3.3)]
for base in [6.0,14.0,26.8,33.9,44.0,53.2,57.9]:
    for f,o in mot: pluck(f,1.8,0.05,base+o,0.25)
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
# cues
creak(0.0,1.0,0.06); impact(w(0,3),0.5); crash(w(0,3)+0.05,0.2)
impact(w(1,5),0.4)
engine(ps(2),ps(3)-0.1,0.10); screech(w(2,7),0.7,0.04)
x=w(3,0)
while x<w(3,2)+0.6: click(x); x+=0.11
engine(ps(4),ps(5),0.05)
creak(ps(5)+0.3,1.4,0.08); riser(ps(5),w(5,5),0.06); crash(w(5,5),0.4)
impact(w(6,4),0.35)
x=w(7,2)
while x<w(7,8)+0.3: click(x,0.25); x+=0.2
riser(ps(8),w(8,12),0.05); screech(w(8,10),0.8,0.035)
impact(w(9,13),0.3)
impact(w(10,0),0.3)
impact(w(11,10),0.4)
creak(ps(12),2.0,0.06)
impact(w(14,2),0.3)
riser(ps(15)+1,end-2.3,0.05)
bt=end-2.2; n=int(2.2*SR); tt=np.arange(n)/SR
add(sum(np.sin(2*np.pi*f*tt)*g for f,g in [(659.3,1),(1318.5,.35),(1977,.15)])*np.exp(-tt*1.6),0,0.05,bt)
out=np.stack([L,R],1); c=int(1.0*SR); k=np.linspace(0,1,c)[:,None]; out[-c:]=out[-c:]*(1-k)+out[:c]*k
out/=np.abs(out).max()/0.8; sf.write("music.wav",out.astype(np.float32),SR); print("music ok",T)
