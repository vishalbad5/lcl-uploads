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
ten=np.interp(t,[0,4,9,12,14,19,24,28,32,35,end-2.2,end],[.85,.75,.8,.95,.6,.8,.95,.85,.9,.5,.85,.85])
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
rain(0,end,0.02)
impact(w(0,3),0.35); clang(w(0,3),0.08,330); creak(0.6,1.4,0.05)
# ---- Ep 040 cues: recreated UVB-76 style buzz (gated, period matches visuals), static, impacts ----
OFF=[(w(3,2),w(5,6)+0.1),(w(9,5),ps(10)+0.5)]
BP=T/round(T/2.4)
gate=((t%BP)<BP/2).astype(float)
for a,b in OFF: gate[(t>=a)&(t<b)]=0
k=int(0.015*SR); gate=np.convolve(gate,np.ones(k)/k,"same")
bz=np.zeros(N)
for h in range(1,14): bz+=np.sin(2*np.pi*76*h*t+h)/h**0.8
bz=np.tanh(bz*1.5); bz=bp(bz,120,3500); bz/=np.abs(bz).max()
add(bz*gate,0,0.11)
st=bp(rng.standard_normal(N),800,5000); st/=np.abs(st).max()
add(st*(0.25+0.75*(1-gate)),0,0.025)
impact(w(1,4),0.35); whoosh(ps(1)-0.3,0.6,0.12)
for j in range(4): click(ps(2)+0.3+0.6*j,0.08)
riser(ps(2)+0.5,w(3,2),0.05); impact(w(3,2),0.45)
add(bp(rng.standard_normal(int(1.6*SR)),300,2600)*0.6,0,0.05,ps(4))
impact(w(4,0),0.3)
for j in range(5): click(ps(5)+0.5*j,0.06)
whoosh(ps(6)-0.2,0.8,0.1); heart(ps(6)+0.3,ps(7),0.14,74); impact(w(6,9),0.3)
impact(w(7,2),0.35); riser(ps(7)+0.6,ps(8),0.04)
heart(ps(8),ps(9),0.12,84)
riser(ps(9),w(9,5),0.05); impact(w(9,5),0.5)
impact(ps(10)+0.5,0.3); riser(ps(10)+0.6,end-1.4,0.04)
bt=end-2.2; n=int(2.2*SR); tt=np.arange(n)/SR
add(sum(np.sin(2*np.pi*f*tt)*g for f,g in [(523.3,1),(1046.5,.35),(1569.8,.15)])*np.exp(-tt*1.6),0,0.05,bt)
out=np.stack([L,R],1); c=int(1.0*SR); kk=np.linspace(0,1,c)[:,None]; out[-c:]=out[-c:]*(1-kk)+out[:c]*kk
out/=np.abs(out).max()/0.8; sf.write("music.wav",out.astype(np.float32),SR); print("music ok",T)
