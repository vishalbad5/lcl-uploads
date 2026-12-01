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
# low drone in C# minor, wavering like an old reed organ; same level at both ends so it loops
root=69.3; dr=np.zeros(N)
for f,g in [(root,1),(root*1.006,.8),(root*1.498,.45),(root*2.002,.3),(root*2.378,.2)]: dr+=g*saw(f*(1+0.003*np.sin(2*np.pi*0.17*t)),rng.random())
dr=lp(dr,240); dr/=np.abs(dr).max()
ten=np.interp(t,[0,5,11,14,22,32,41,45,51,55,end-2.3,end],[.8,.7,.75,.85,.9,.95,.55,.85,1,.9,.8,.8])
add(dr*ten,0,0.17)
# wind through the fields
wd=bp(rng.standard_normal(N),250,1800); wd/=np.abs(wd).max(); add(wd*(0.5+0.5*np.sin(2*np.pi*t*0.07)**2),0.2,0.03)
# out-of-tune music-box hymn fragments (eerie) during hymns + loop
def note(f,at,g=0.05,d=1.6):
    n=int(d*SR); tt=np.arange(n)/SR; y=(np.sin(2*np.pi*f*tt)+.3*np.sin(2*np.pi*f*2.01*tt)+.1*np.sin(2*np.pi*f*3.03*tt))*np.exp(-tt*2.5); add(y,rng.uniform(-.3,.3),g,at)
hymn=[392,440,392,349.2,329.6,349.2,392,293.7]
for j,f in enumerate(hymn): note(f*0.985,ps(9)+0.1+j*0.62,0.05)
for j,f in enumerate(hymn[:4]): note(f*0.985,0.4+j*0.9,0.03)
# heartbeat pulse in the middle and before the reveal
def thump(at,g):
    n=int(.3*SR); tt=np.arange(n)/SR; add(np.sin(2*np.pi*(55*np.exp(-tt*6)+38)*tt)*np.exp(-tt*14),0,g,at)
x=ps(5)
while x<ps(8)-.3: thump(x,.18); thump(x+.24,.11); x+=0.86
x=ps(12)
while x<ps(14)-.4: thump(x,.2); thump(x+.22,.12); x+=0.72
# SFX
def gun(at):
    n=int(2.0*SR); tt=np.arange(n)/SR
    y=lp(rng.standard_normal(n),3000)*np.exp(-tt*22)+np.sin(2*np.pi*(70*np.exp(-tt*5)+40)*tt)*np.exp(-tt*4)*0.8
    y+=lp(rng.standard_normal(n),700)*np.exp(-tt*2.2)*0.3; add(y,0,0.55,at)
def knock(at,g=0.5):
    n=int(.35*SR); tt=np.arange(n)/SR; y=np.sin(2*np.pi*(180*np.exp(-tt*30)+95)*tt)*np.exp(-tt*28)+lp(rng.standard_normal(n),1500)*np.exp(-tt*60)*.5; add(y,-.2,g,at)
def scratch(a,b,g=0.05):
    n=int((b-a)*SR); tt=np.arange(n)/SR; y=bp(rng.standard_normal(n),1800,7000)*(0.5+0.5*np.sign(np.sin(2*np.pi*3.3*tt)))*(0.6+0.4*rng.random(n)); add(y,.4,g,a)
def chain(at,g=0.06):
    for j in range(14):
        n=int(.09*SR); tt=np.arange(n)/SR; f=rng.uniform(2500,5200)
        add(np.sin(2*np.pi*f*tt)*np.exp(-tt*40)+bp(rng.standard_normal(n),3000,9000)*np.exp(-tt*80),rng.uniform(-.5,.5),g,at+j*rng.uniform(.05,.13))
def slap(at):
    n=int(.25*SR); tt=np.arange(n)/SR; add(bp(rng.standard_normal(n),600,6000)*np.exp(-tt*45),0,0.45,at)
def riser(a,b,g=0.05):
    n=int((b-a)*SR); tt=np.arange(n)/SR; k=tt/tt[-1]; nz=bp(rng.standard_normal(n),300,6000); nz/=np.abs(nz).max()
    add((nz*0.6+np.sin(2*np.pi*(180+800*k**2)*tt)*0.4)*k**2.2,0,g,a)
def impact(at,g=0.45):
    n=int(1.6*SR); tt=np.arange(n)/SR; y=np.sin(2*np.pi*(52*np.exp(-tt*2)+30)*tt)*np.exp(-tt*3.2); add(y+lp(rng.standard_normal(n),900)*np.exp(-tt*14)*.25,0,g,at)
gun(w(2,7)); riser(ps(2)+.3,w(2,7))
for j,dt in enumerate([0,.45,.9]): knock(w(4,3)+dt,0.55)
knock(ps(5)-.4,.4)
scratch(w(5,0),w(5,4),0.05); chain(w(5,8),0.05)
slap(w(7,9)); impact(ps(3),0.3); impact(w(11,6),0.45); impact(w(13,8),0.5); riser(ps(13),w(13,8))
# whisper-ish breath of a voice under "it speaks"
n=int(1.5*SR); tt=np.arange(n)/SR; add(bp(rng.standard_normal(n),900,3500)*np.sin(np.pi*tt/1.5)**2,0,0.05,w(8,3))
# candle bell under end text
bt=end-2.2; n=int(2.2*SR); tt=np.arange(n)/SR
add(sum(np.sin(2*np.pi*f*tt)*g for f,g in [(554.4,1),(1108.7,.35),(1663,.15)])*np.exp(-tt*1.6),0,0.05,bt)
out=np.stack([L,R],1); c=int(1.0*SR); k=np.linspace(0,1,c)[:,None]; out[-c:]=out[-c:]*(1-k)+out[:c]*k
out/=np.abs(out).max()/0.8; sf.write("music.wav",out.astype(np.float32),SR); print("music ok",T)
