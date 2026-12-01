import json, numpy as np, soundfile as sf
SR=48000; M=json.load(open("voice_meta.json")); P=M["phrases"]; T=M["total"]; N=int(T*SR); t=np.arange(N)/SR
rng=np.random.default_rng(25); W=json.load(open("words.json"))
def ps(i): return P[i]["start"]
def w(i,k): return W[str(i)][k][0]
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
end=T
# low drone in D minor (colder, wintry), cyclic tension
root=73.42; dr=np.zeros(N)
for f,g in [(root,1),(root*1.005,.8),(root*1.5,.45),(root*2.003,.3),(root*2.38,.22)]: dr+=g*saw(f*(1+0.003*np.sin(2*np.pi*0.13*t)),rng.random())
dr=lp(dr,230); dr/=np.abs(dr).max()
ten=np.interp(t,[0,4,12,16,24,26,29.6,33,38,41,51,56,end-2.3,end],[.8,.65,.75,.85,.95,.6,.9,.7,.6,.8,.85,.7,.8,.8])
add(dr*ten,0,0.17)
wd=bp(rng.standard_normal(N),300,2200); wd/=np.abs(wd).max(); add(wd*(0.5+0.5*np.sin(2*np.pi*t*0.06)**2),-0.2,0.03)
def note(f,at,g=0.05,d=1.4):
    n=int(d*SR); tt=np.arange(n)/SR; y=(np.sin(2*np.pi*f*tt)+.3*np.sin(2*np.pi*f*2.01*tt)+.1*np.sin(2*np.pi*f*3.03*tt))*np.exp(-tt*2.8); add(y,rng.uniform(-.3,.3),g,at)
for j,f in enumerate([293.7,349.2,329.6,293.7]): note(f*0.985,0.3+j*0.85,0.03)
tav=[392,392,440,392,349.2,329.6,349.2,392,440,466.2,440,392]
for j,f in enumerate(tav): note(f*0.97*(1+0.01*np.sin(j)),w(10,9)-0.2+j*0.3,0.045,0.8)
def thump(at,g):
    n=int(.3*SR); tt=np.arange(n)/SR; add(np.sin(2*np.pi*(55*np.exp(-tt*6)+38)*tt)*np.exp(-tt*14),0,g,at)
x=ps(3)
while x<ps(7)-.3: thump(x,.18); thump(x+.24,.11); x+=0.9
x=ps(12)
while x<ps(14)-.4: thump(x,.14); thump(x+.24,.08); x+=0.8
def clink(at,g=0.12):
    for f in (2350,3720,5110):
        n=int(1.2*SR); tt=np.arange(n)/SR; add(np.sin(2*np.pi*f*tt)*np.exp(-tt*6),0.2,g/3,at)
def toll(at,g=0.16):
    n=int(4*SR); tt=np.arange(n)/SR; add(sum(np.sin(2*np.pi*f*tt)*gg*np.exp(-tt*dd) for f,gg,dd in [(146.8,1,.7),(293.6,.5,1),(352,.35,1.4),(440,.25,1.8),(587,.15,2.5)]),0,g,at)
def riser(a,b,g=0.05):
    n=int((b-a)*SR); tt=np.arange(n)/SR; k=tt/tt[-1]; nz=bp(rng.standard_normal(n),300,6000); nz/=np.abs(nz).max()
    add((nz*0.6+np.sin(2*np.pi*(180+800*k**2)*tt)*0.4)*k**2.2,0,g,a)
def impact(at,g=0.45):
    n=int(1.6*SR); tt=np.arange(n)/SR; y=np.sin(2*np.pi*(52*np.exp(-tt*2)+30)*tt)*np.exp(-tt*3.2); add(y+lp(rng.standard_normal(n),900)*np.exp(-tt*14)*.25,0,g,at)
def whoosh(at,d=1.5,g=0.08):
    n=int(d*SR); tt=np.arange(n)/SR; add(bp(rng.standard_normal(n),400,4000)*np.sin(np.pi*tt/d)**2,0,g,at)
impact(w(0,9),0.35); clink(w(4,9)); riser(ps(6),w(7,2)); impact(w(7,2),0.5); impact(w(9,6),0.5)
n=int(1.5*SR); tt=np.arange(n)/SR; add(bp(rng.standard_normal(n),900,3500)*np.sin(np.pi*tt/1.5)**2,0,0.05,w(8,3))
toll(ps(10)-0.3); toll(ps(10)+2.2,0.12); whoosh(w(13,5),1.8); riser(ps(15),ps(16)); impact(ps(16),0.3)
# candle bell under end text
bt=end-2.2; n=int(2.2*SR); tt=np.arange(n)/SR
add(sum(np.sin(2*np.pi*f*tt)*g for f,g in [(587.3,1),(1174.7,.35),(1762,.15)])*np.exp(-tt*1.6),0,0.05,bt)
out=np.stack([L,R],1); c=int(1.0*SR); k=np.linspace(0,1,c)[:,None]; out[-c:]=out[-c:]*(1-k)+out[:c]*k
out/=np.abs(out).max()/0.8; sf.write("music.wav",out.astype(np.float32),SR); print("music ok",T)
