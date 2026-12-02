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
root=73.4; dr=np.zeros(N)
for f,g in [(root,1),(root*1.007,.8),(root*1.5,.4),(root*2.0,.3),(root*2.38,.18)]: dr+=g*np.sin(2*np.pi*f*t+rng.random()*6)+0.3*g*np.sign(np.sin(2*np.pi*f*t))
dr=lp(dr,300); dr/=np.abs(dr).max()
ten=np.interp(t,[0,6,13,19,25,31,34,36,41,42,46,51,56,60,end-2.2,end],[.8,.7,.75,.8,.9,.95,1,1,.95,.6,.9,.6,.7,.85,.8,.8])
add(dr*ten,0,0.16)
# theremin-like melody (original), sine with wide vibrato and glides
def theremin(notes,at,g=0.05):
    tot=sum(d for _,d in notes); n=sum(int(d*SR) for _,d in notes); tt=np.arange(n)/SR
    fr=np.zeros(n); i0=0; prev=notes[0][0]
    for f,d in notes:
        m=int(d*SR); k=np.minimum(1,np.arange(m)/(0.12*SR)); fr[i0:i0+m]=prev+(f-prev)*k; prev=f; i0+=m
    fr*=1+0.012*np.sin(2*np.pi*6.2*tt)
    y=np.sin(2*np.pi*np.cumsum(fr)/SR)+0.15*np.sin(4*np.pi*np.cumsum(fr)/SR)
    env=np.minimum(1,tt/0.3)*np.minimum(1,(tot-tt)/0.5); add(y*env,0.15,g,at)
mel=[(587,0.9),(554,0.5),(698,1.2),(659,0.8),(440,1.6)]
theremin(mel,0.2,0.035)
theremin([(440,1.0),(523,0.7),(494,1.4),(392,1.8)],ps(2)+0.2,0.03)
theremin([(880,0.8),(830,0.6),(1046,1.4),(988,1.6)],ps(7),0.03)
theremin([(587,1.2),(523,0.8),(466,1.0),(440,1.6)],ps(13),0.03)
# crickets ambience
cr=np.zeros(N)
for ph in range(3):
    c=np.sin(2*np.pi*(4200+300*ph)*t)*(np.sin(2*np.pi*(18+ph*3)*t)>0.3)*(np.sin(2*np.pi*(0.9+0.2*ph)*t+ph)>0.2); cr+=c
add(cr,0.3,0.006)
# SFX
def hiss(at,d=1.4,g=0.12):
    n=int(d*SR); tt=np.arange(n)/SR; add(bp(rng.standard_normal(n),3000,9000)*np.sin(np.pi*tt/d)**0.7,-.2,g,at)
def whoosh(a,b,g=0.18):
    n=int((b-a)*SR); tt=np.arange(n)/SR; k=tt/tt[-1]; y=bp(rng.standard_normal(n),200,3000)*k**1.5; y/=np.abs(y).max(); add(y,0,g,a)
def impact(at,g=0.45):
    n=int(1.6*SR); tt=np.arange(n)/SR; y=np.sin(2*np.pi*(52*np.exp(-tt*2)+30)*tt)*np.exp(-tt*3.2); add(y+lp(rng.standard_normal(n),900)*np.exp(-tt*14)*.25,0,g,at)
def beep(at,f=880,g=0.05,d=0.18):
    n=int(d*SR); tt=np.arange(n)/SR; add(np.sin(2*np.pi*f*tt)*np.exp(-tt*12),0.3,g,at)
def thump(at,g):
    n=int(.3*SR); tt=np.arange(n)/SR; add(np.sin(2*np.pi*(55*np.exp(-tt*6)+38)*tt)*np.exp(-tt*14),0,g,at)
def click(at,g=0.25):
    n=int(.05*SR); tt=np.arange(n)/SR; add(bp(rng.standard_normal(n),1500,8000)*np.exp(-tt*120),0,g,at)
def riser(a,b,g=0.05):
    n=int((b-a)*SR); tt=np.arange(n)/SR; k=tt/tt[-1]; nz=bp(rng.standard_normal(n),300,6000); nz/=np.abs(nz).max()
    add((nz*0.6+np.sin(2*np.pi*(180+800*k**2)*tt)*0.4)*k**2.2,0,g,a)
def hoot(at,g=0.06):
    for j,(d,o) in enumerate([(0.35,0),(0.6,0.5)]):
        n=int(d*SR); tt=np.arange(n)/SR; add(np.sin(2*np.pi*(390-30*tt/d)*tt)*np.sin(np.pi*tt/d),-.4,g,at+o)
def step(at,g=0.08):
    n=int(.12*SR); tt=np.arange(n)/SR; add(lp(rng.standard_normal(n),600)*np.exp(-tt*40),rng.uniform(-.4,.4),g,at)
hiss(w(1,3),1.5,0.12); whoosh(ps(3),w(3,10)); impact(w(3,10),0.4)
x=ps(5)
while x<ps(6)-.2: beep(x,660,0.05); x+=0.5
click(w(6,2),0.3); riser(ps(6),w(7,1),0.06); impact(w(7,1),0.55); hiss(w(7,1)+0.3,1.2,0.07)
x=ps(8)
while x<ps(9)-.3: thump(x,.2); thump(x+.22,.12); x+=0.7
impact(w(9,2),0.3)
x=ps(10)
while x<w(10,3): step(x); x+=0.16
x=w(11,9)
while x<ps(12)-.2: beep(x,1320,0.035,0.1); x+=0.5
hoot(w(12,4)); impact(w(12,5),0.3); impact(w(13,1),0.35)
bt=end-2.2; n=int(2.2*SR); tt=np.arange(n)/SR
add(sum(np.sin(2*np.pi*f*tt)*g for f,g in [(587.3,1),(1174.7,.35),(1761,.15)])*np.exp(-tt*1.6),0,0.05,bt)
out=np.stack([L,R],1); c=int(1.0*SR); k=np.linspace(0,1,c)[:,None]; out[-c:]=out[-c:]*(1-k)+out[:c]*k
out/=np.abs(out).max()/0.8; sf.write("music.wav",out.astype(np.float32),SR); print("music ok",T)
