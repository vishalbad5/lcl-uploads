import numpy as np, cv2, math, os
import sys; sys.path.insert(0,"/home/claude")
from earth import noise
TH,TW=2048,4096; HEX=.249
def bake():
    r=np.random.default_rng(9)
    v=(np.arange(TH)+.5)/TH; col=v**2*np.pi                       # colatitude (hex-normalised)
    warp=sum((noise(TH,TW,(int(22*2**k),int(10*2**k)),r)-.5)*.55**k for k in range(4))
    v0=(np.arange(TH)+.5)/TH; c0=(v0**2*np.pi)[:,None]; calm=1-.80*np.exp(-((c0-.249)/.03)**2); calm=calm*np.clip((c0-.004)/.05,.10,1); warp=warp*calm; amp=np.where(c0<.24,.30,np.where(c0<.30,.22,.20))*(1-.45*np.exp(-((c0-.249)/.02)**2))*np.clip((c0-.0)/.04,.35,1)
    tur=sum((noise(TH,TW,(int(90*2**k),int(9*2**k)),r)-.5)*.66**k for k in range(6))
    fine=sum((noise(TH,TW,(int(240*2**k),int(170*2**k)),r)-.5)*.8**k for k in range(3))
    band1=np.interp(np.arange(8192)/8192,np.linspace(0,1,150),r.random(150)); band2=np.interp(np.arange(8192)/8192,np.linspace(0,1,420),r.random(420))
    yy,xx=np.mgrid[0:TH,0:TW].astype(np.float32); y=yy+warp*34
    # ovals (vortices)
    for (c_,th,sz,s) in [(.17,.6,20,1),(.13,2.3,15,-1),(.185,3.5,17,1),(.10,4.6,13,1),(.15,5.4,14,-1),(.12,1.4,12,1),(.31,1.0,22,-1),(.36,3.0,26,1),(.33,4.9,18,1),(.45,.2,24,1),(.075,3.2,10,1)]:
        c=c_; cy=math.sqrt(c/np.pi)*TH; cx=th/(2*np.pi)*TW; asp=(TW/(2*np.pi*max(c,.02)))/(TH/(2*math.sqrt(c*np.pi)))
        dx=((xx-cx+TW/2)%TW-TW/2)/asp/1.5; dy=yy-cy; q=np.exp(-(dx*dx+dy*dy)/(2*sz*sz)); y=y+q*s*sz*1.1*np.sin(np.hypot(dx,dy)/sz*2.2+np.arctan2(dy,dx)); tur+=q*.9*s
    vi=np.clip(y/TH,0,.9999)*8191; b=band1[vi.astype(int)]*.6+band2[vi.astype(int)]*.4
    c=(np.clip(y/TH,0,1)**2*np.pi)
    L=.50+.50*(b-.5)+amp*tur+.10*fine
    def g(m,w): return np.exp(-((c-m)/w)**2)
    L+=.34*g(.249,.006)-.40*g(.236,.007)+.16*g(.262,.006)-.22*g(.275,.006)+.12*g(.222,.006)
    th=xx/TW*2*np.pi; sp=np.cos(3*th+9*np.log(np.maximum(c,1e-4)))*np.exp(-((c-.05)/.03)**2); L+=.16*sp
    L+=.55*g(.0225,.0045)+.2*g(.034,.004)-.18*g(.044,.006); eye=1/(1+np.exp(((c-.017)/.0012).clip(-50,50))); L=L*(1-eye)+eye*(.10+.12*fine)
    gy=cv2.Sobel(cv2.GaussianBlur(L.astype(np.float32),(0,0),1.6),cv2.CV_32F,0,1); gx=cv2.Sobel(cv2.GaussianBlur(L.astype(np.float32),(0,0),1.6),cv2.CV_32F,1,0)
    L=np.clip(L-np.clip(gy*.10+gx*.05,-.16,.16),0,1).astype(np.float32)
    def pal(L,P): P=np.array(P,np.float32); x=L*(len(P)-1); i=np.minimum(x.astype(int),len(P)-2); f=(x-i)[...,None]; return P[i]*(1-f)+P[i+1]*f
    gold=pal(L,[(38,20,8),(120,76,34),(190,140,76),(228,190,124),(255,236,190)]); blue=pal(L,[(4,12,26),(18,58,96),(52,118,156),(126,186,204),(226,244,246)])
    k=1/(1+np.exp(((c-.30)/.022).clip(-50,50))); k=k[...,None]
    np.savez("/home/claude/saturn_tex.npz",gold=gold.astype(np.uint8),blue=(blue*k+gold*(1-k)).astype(np.uint8))
if not os.path.exists("/home/claude/saturn_tex.npz"): bake()
_z=np.load("/home/claude/saturn_tex.npz"); GOLD,BLUE=_z["gold"],_z["blue"]; GRAY=cv2.cvtColor(cv2.cvtColor(BLUE,cv2.COLOR_RGB2GRAY),cv2.COLOR_GRAY2RGB)
_r=np.random.default_rng(3); STAR=[(_r.random(),_r.random(),_r.random()**3) for _ in range(420)]
_rr=np.linspace(1.1,2.35,2048); _p=np.interp(_rr,[1.1,1.235,1.24,1.52,1.525,1.95,1.955,2.025,2.03,2.21,2.215,2.226,2.23,2.268,2.27,2.35],[0,0,.22,.35,.85,.92,.05,.05,.62,.58,.03,.03,.5,.45,0,0])
RP=(_p*(.78+.22*np.interp(_rr,np.linspace(1.1,2.35,260),_r.random(260)))).astype(np.float32)
def hexr(th): return math.cos(math.pi/6)/np.cos((th%(np.pi/3))-np.pi/6)
def project(P,cam):
    q=(np.array(P)-cam["C"])@cam["R"].T; return cam["cx"]+cam["f"]*q[0]/q[2],cam["cy"]+cam["f"]*q[1]/q[2]
def camera(dist,elev,az=0,look=(0,0,.97),roll=0,f=1500,W=1080,H=1920,cx=None,cy=None):
    e,a=math.radians(elev),math.radians(az); L=np.array(look,float)
    C=L+dist*np.array([math.cos(e)*math.cos(a),math.cos(e)*math.sin(a),math.sin(e)]); fw=(L-C)/np.linalg.norm(L-C)
    up=np.array([-math.sin(e)*math.cos(a),-math.sin(e)*math.sin(a),math.cos(e)]); r=np.cross(fw,up); d=-up
    c,s=math.cos(math.radians(roll)),math.sin(math.radians(roll)); r,d=r*c+d*s,d*c-r*s
    return dict(C=C,R=np.stack([r,d,fw]),f=f,cx=W/2 if cx is None else cx,cy=H/2 if cy is None else cy)
def saturn(arr,cam,t,tex=BLUE,tex2=None,mix=0,light=(.75,-.35,.56),spin=.05,gain=1.25,rings=True,flow=1.0,amb=.03):
    H,W=arr.shape[:2]; C,R,f=cam["C"],cam["R"],cam["f"]
    yy,xx=np.mgrid[0:H:2,0:W:2].astype(np.float32); a=(xx+.5-cam["cx"])/f; b=(yy+.5-cam["cy"])/f
    D=a[...,None]*R[0].astype(np.float32)+b[...,None]*R[1].astype(np.float32)+R[2].astype(np.float32); D/=np.sqrt((D*D).sum(2,keepdims=True))
    B=(D*C.astype(np.float32)).sum(2); c0=float(C@C)-1; disc=B*B-c0; lam=-B-np.sqrt(np.maximum(disc,0)); l=np.array(light,np.float32); l/=np.linalg.norm(l)
    for i,(x,y,m) in enumerate(STAR):
        X,Y=int((x*1.2-.1)*W),int(y*H); 
        if 0<=X<W-3 and 0<=Y<H-3: arr[Y:Y+(3 if m>.5 else 2),X:X+(3 if m>.5 else 2)]=60+190*m
    N=C.astype(np.float32)+lam[...,None]*D
    e=np.sqrt(np.maximum(0,1-(B*B-disc-0)*0-0)) if False else None
    miss=np.sqrt(np.maximum(0,float(C@C)-B*B)); al=np.clip((1-miss)*f/np.maximum(-B,1e-3)/2+.5,0,1)*(B<0)
    al=cv2.resize(al.astype(np.float32),(W,H))[...,None]
    N=cv2.resize(N,(W,H)); rh=np.sqrt(N[...,0]**2+N[...,1]**2); col=np.arctan2(rh,N[...,2]); th=np.arctan2(N[...,1],N[...,0])
    A=np.clip((col-.05)/.09,0,1)*np.clip((.42-col)/.13,0,1); A=A*A*(3-2*A)
    hx=np.minimum(hexr(th-spin*t),.985); s=col/(1+A*(hx-1))
    om=(.05+.05*np.exp(-((s-.245)/.03)**2)+.16*np.exp(-s/.05))*flow
    u=((th-spin*t*.9-om*t)/(2*np.pi)%1*TW).astype(np.float32); v=(np.sqrt(np.clip(s,0,np.pi)/np.pi)*TH-.5).astype(np.float32)
    # avoid seam blending: wrap border
    im=cv2.remap(tex,u,v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP).astype(np.float32)
    if tex2 is not None and mix>0: im=im*(1-mix)+cv2.remap(tex2,u,v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP).astype(np.float32)*mix
    dif=N[...,0]*l[0]+N[...,1]*l[1]+N[...,2]*l[2]; dif=np.clip((dif+.06)/1.06,0,1)**.8
    nv=cv2.resize(np.clip(-(N[::2,::2]*D).sum(2),0,1),(W,H)); lim=.35+.65*nv**.5
    im*=(dif*lim*gain+amb)[...,None]; arr[:]=arr*(1-al)+im*al
    if rings:
        lz=np.where(np.abs(D[...,2])<1e-5,-1e-5,D[...,2]); lr=-C[2]/lz; P=C.astype(np.float32)+lr[...,None]*D; rr=np.hypot(P[...,0],P[...,1])
        o=np.interp(rr,_rr,RP,0,0).astype(np.float32)*(lr>0)*((lr<lam)|(disc<0))
        # planet shadow on rings
        k=(P*l).sum(2); q=np.sqrt(np.maximum(0,(P*P).sum(2)-k*k)); sh=np.where((k<0)&(q<1),.06,1)
        o=cv2.resize(o,(W,H))[...,None]; sh=cv2.resize(sh.astype(np.float32),(W,H))[...,None]
        arr[:]=arr*(1-o)+o*np.array([226,200,160],np.float32)*sh*1.0
