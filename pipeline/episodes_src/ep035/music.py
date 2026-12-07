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
# E-minor drone, tension curve, equal level at both ends for the loop
root=55.0; dr=np.zeros(N)
for f,g in [(root,1),(root*1.006,.8),(root*1.498,.45),(root*2.0,.3),(root*2.38,.2)]: dr+=g*np.sin(2*np.pi*f*t+rng.random()*6)+0.25*g*np.sign(np.sin(2*np.pi*f*t))
dr=lp(dr,280); dr/=np.abs(dr).max()
ten=np.interp(t,[0,4,6,9,13,16,21,26,29,32,35,37,41,end-2.2,end],[.85,.7,.85,.75,1,.85,.75,.8,.95,.8,.75,.95,.85,.85,.85])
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


# original minor-key plucked ostinato (rainforest marimba feel)
for base in np.arange(6.4,end-3,3.2):
    for f,o in [(110.0,0),(130.8,0.4),(164.8,0.8),(146.8,1.6),(130.8,2.4)]: pluck(f,1.2,0.04,base+o,0.15)
mot=[(659.3,0),(587.3,0.4),(523.3,0.8),(493.9,1.4)]
for base in [9.2,16.0,22.0,31.9,37.6]:
    for f,o in mot: pluck(f,1.2,0.035,base+o,-0.25)
def wind(a,b,g=0.06):
    n=int((b-a)*SR); tt=np.arange(n)/SR; y=lp(rng.standard_normal(n),700)*(0.6+0.4*np.sin(2*np.pi*0.7*tt)); y/=np.abs(y).max(); add(y*np.minimum(1,np.minimum(tt,(b-a)-tt)/0.3),0,g,a)
def rain(a,b,g=0.03):
    n=int((b-a)*SR); tt=np.arange(n)/SR; y=bp(rng.standard_normal(n),2000,9000); y/=np.abs(y).max(); add(y*np.minimum(1,np.minimum(tt,(b-a)-tt)/0.4),0.2,g,a)
def thunder(at,g=0.4):
    n=int(2.5*SR); tt=np.arange(n)/SR; y=lp(rng.standard_normal(n),300)*np.exp(-tt*1.4)*(1+np.sin(2*np.pi*3*tt)); add(y/np.abs(y).max(),0,g,at); click(at,0.4)
def birds(a,b,g=0.02):
    x=a
    while x<b:
        n=int(0.15*SR); tt=np.arange(n)/SR; add(np.sin(2*np.pi*(2500+1500*tt/0.15)*tt)*np.sin(np.pi*tt/0.15),np.sin(x*3)*0.7,g,x); x+=0.7+0.5*np.sin(x*7)**2
def splash(at,d,g=0.04):
    n=int(d*SR); tt=np.arange(n)/SR; y=bp(rng.standard_normal(n),300,3000)*(0.5+0.5*np.sin(2*np.pi*1.3*tt)); add(y*np.sin(np.pi*tt/d),-0.2,g,at)
wind(0,ps(1),0.12); riser(0.2,w(0,6),0.04); impact(w(0,11),0.25); birds(ps(1),ps(2)); impact(w(1,4),0.35)
rain(ps(2),ps(5)); thunder(w(2,0),0.35); wind(ps(4),ps(5),0.1); thunder(w(4,0),0.5); crash(w(4,5),0.4)
birds(ps(5),ps(6)); impact(w(5,13),0.35); birds(ps(6),ps(7)); splash(w(6,10),3.5,0.05)
riser(ps(7),w(7,1),0.04); impact(w(7,1),0.3); impact(w(8,0),0.25); impact(w(8,2),0.35)
creak(w(9,3),1.0,0.05); splash(w(9,6),0.8,0.06); splash(ps(10),2.4,0.05); impact(w(10,3),0.35)
riser(ps(11),w(11,2),0.05); impact(w(11,2),0.45); bell(w(11,9),0.05,440)
wind(ps(12)-0.1,end,0.12); whoosh(end-2.4,0.8,0.1)
bt=end-2.2; n=int(2.2*SR); tt=np.arange(n)/SR
add(sum(np.sin(2*np.pi*f*tt)*g for f,g in [(523.3,1),(1046.5,.35),(1569.8,.15)])*np.exp(-tt*1.6),0,0.05,bt)
out=np.stack([L,R],1); c=int(1.0*SR); k=np.linspace(0,1,c)[:,None]; out[-c:]=out[-c:]*(1-k)+out[:c]*k
out/=np.abs(out).max()/0.8; sf.write("music.wav",out.astype(np.float32),SR); print("music ok",T)
