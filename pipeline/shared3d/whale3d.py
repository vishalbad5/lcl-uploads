# swimming baleen whale: lofted mesh + undulation, C rasteriser, underwater shading
import numpy as np, cv2, math, ctypes, sys
sys.path.insert(0,"/home/claude"); from earth import noise
LIB=ctypes.CDLL("/home/claude/wr.so"); FP=ctypes.POINTER(ctypes.c_float); IP=ctypes.POINTER(ctypes.c_int)
U=[0,.008,.03,.07,.13,.2,.3,.4,.5,.6,.7,.8,.88,.95,1]
HW=[0,.014,.027,.040,.050,.056,.060,.058,.052,.043,.031,.019,.011,.007,.005]
HT=[0,.005,.010,.016,.025,.036,.043,.046,.046,.042,.035,.026,.019,.012,.007]
HB=[0,.010,.022,.035,.047,.055,.057,.052,.045,.037,.029,.021,.016,.011,.007]
def smooth(x,X,Y):
    y=np.interp(x,X,Y); k=np.ones(9)/9; return np.convolve(np.pad(y,4,mode="edge"),k,"valid")*(x>.012)+y*(x<=.012)
NU,NV=260,128
def grid_tri(nu,nv,wrap):
    i,j=np.meshgrid(np.arange(nu-1),np.arange(nv if wrap else nv-1),indexing="ij"); a=i*nv+j; b=i*nv+(j+1)%nv; c=a+nv; d=b+nv
    return np.stack([np.stack([a,b,c],-1),np.stack([b,d,c],-1)],2).reshape(-1,3).astype(np.int32)
def bend(P,ph,amp):  # P in body coords, x from nose(0) to tail(1)
    x=P[...,0]; A=.003+.075*np.clip((x-.30)/.75,0,1.2)**1.9; P=P.copy(); P[...,2]+=amp*A*np.sin(ph-5.2*x); return P
def normals(G,wrap):
    du=np.gradient(G,axis=0); dv=(np.roll(G,-1,1)-np.roll(G,1,1)) if wrap else np.gradient(G,axis=1); n=np.cross(du,dv); return n/(np.linalg.norm(n,axis=2,keepdims=True)+1e-12)
def fin(root,tip,chord0,chord1,sweep,thick,ns=40,nc=24,flip=1):
    s=np.linspace(0,1,ns)[:,None]; a=np.linspace(0,2*np.pi,nc,endpoint=False)[None]
    ch=(chord0*(1-s)+chord1*s)*np.sqrt(np.clip(1-s**6,0,1))+.0004; c=(root[None,None]*(1-s[...,None])+tip[None,None]*s[...,None])
    x=np.cos(a)*.5*ch+sweep*s**1.7; z=np.sin(a)*thick*ch*(.55-.45*np.cos(a+np.pi))
    G=np.repeat(c,nc,1); G=G.copy(); G[...,0]+=x; G[...,2]+=z; return G
def mesh(ph,amp=1.0):
    u=np.linspace(0,1,NU)**1.15; hw,ht,hb=smooth(u,U,HW),smooth(u,U,HT),smooth(u,U,HB)
    a=np.linspace(0,2*np.pi,NV,endpoint=False); ca,sa=np.cos(a),np.sin(a)
    y=hw[:,None]*np.sign(ca)*np.abs(ca)**.92; z=np.where(sa>0,ht[:,None],hb[:,None])*np.sign(sa)*np.abs(sa)**.95
    z=z+(.010*np.exp(-((u-.17)/.022)**2)[:,None])*np.exp(-((a-np.pi/2)/.28)**2)       # splash guard
    z=z+(.016*np.clip(1-np.abs(u-.765)/.03,0,1)**1.2)[:,None]*np.exp(-((a-np.pi/2)/.16)**2) # dorsal fin
    B=np.stack([np.repeat(u[:,None],NV,1),y,z],-1); parts=[(B,True,0)]
    for s in (1,-1):
        parts.append((fin(np.array([.965,0,0]),np.array([.985,s*.125,.004]),.062,.012,.055,.10),True,1))
        parts.append((fin(np.array([.285,s*.048,-.030]),np.array([.335,s*.125,-.062]),.040,.012,.050,.13),True,2))
    V,N,UV,T=[],[],[],[]; off=0; ctr=None
    for G,w,kind in parts:
        g=bend(G,ph,amp); n=normals(g,w); c=g.mean(1,keepdims=True)
        if (n*(g-c)).sum()<0: n=-n
        nu,nv=g.shape[:2]; T.append(grid_tri(nu,nv,w)+off); off+=nu*nv; V.append(g.reshape(-1,3)); N.append(n.reshape(-1,3))
        uu=np.repeat(np.linspace(0,1,nu)[:,None],nv,1) if kind else np.repeat(u[:,None],nv,1); vv=np.repeat(np.linspace(0,1,nv,endpoint=False)[None],nu,0)
        UV.append(np.stack([uu+(10*kind if kind else 0),vv],-1).reshape(-1,2))
    return [np.concatenate(x) for x in (V,N,UV,T)]
_r=np.random.default_rng(8); SK=sum((noise(1024,1024,(12*2**k,12*2**k),_r)-.5)*.75**k for k in range(6)); SK=(SK/SK.std()).astype(np.float32)
SPOT=(cv2.GaussianBlur((_r.random((1024,1024))>.9965).astype(np.float32),(0,0),2.6)*26).clip(0,1).astype(np.float32)
_c=[noise(1024,1024,(18,18),_r),noise(1024,1024,(18,18),_r),noise(1024,1024,(36,36),_r)]
def caustic(X,Y,t):
    q=0
    for i,(n,sx,sy) in enumerate(zip(_c,(.3,-.24,.17),(.21,.3,-.26))):
        v=cv2.remap(n,((X*900+sx*t*60)%1024).astype(np.float32),((Y*900+sy*t*60)%1024).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP); q=q+(1-np.abs(v-.5)*4).clip(0,1)**3
    return q/1.6
def whale(arr,t,pos,yaw,cam,pitch=0,roll=0,size=1.0,speed=1.7,amp=1.0,fog=.9,water=(8,46,66),sun=1.0,tint=(.55,.85,1.0),amb=.18,phase=0,ca=.6,SS=2,alpha=1.0):
    """cam: (C, look, f). world z up. pos = whale centre. yaw 0 = swims toward +x"""
    H,W=arr.shape[:2]; V,N,UV,T=mesh(-(t*speed)+phase,amp); V=V-[.45,0,0]; V[:,0]*=-1; N=N*[-1,1,1]
    y,p,r=map(math.radians,(yaw,pitch,roll))
    M=np.array([[math.cos(y),-math.sin(y),0],[math.sin(y),math.cos(y),0],[0,0,1]])@np.array([[math.cos(p),0,-math.sin(p)],[0,1,0],[math.sin(p),0,math.cos(p)]])@np.array([[1,0,0],[0,math.cos(r),-math.sin(r)],[0,math.sin(r),math.cos(r)]])
    Vb=V; V=V*size@M.T+pos; N=N@M.T
    C,L,f=np.array(cam[0],float),np.array(cam[1],float),cam[2]*SS; fw=(L-C)/np.linalg.norm(L-C); rt=np.cross(fw,[0,0,1.]); rt/=np.linalg.norm(rt)+1e-9; dn=np.cross(fw,rt)
    if len(cam)>3: k=math.radians(cam[3]); rt,dn=rt*math.cos(k)+dn*math.sin(k),dn*math.cos(k)-rt*math.sin(k)
    q=(V-C)@np.stack([rt,dn,fw]).T; P=np.stack([W*SS/2+f*q[:,0]/np.maximum(q[:,2],.02),H*SS/2+f*q[:,1]/np.maximum(q[:,2],.02),q[:,2]],1).astype(np.float32)
    zb=np.full((H*SS,W*SS),1e9,np.float32); G=np.zeros((H*SS,W*SS,8),np.float32); c=lambda a:a.ctypes.data_as(FP)
    N=np.ascontiguousarray(N.astype(np.float32)); UV=np.ascontiguousarray(UV.astype(np.float32)); wv=np.ascontiguousarray(V.astype(np.float32)); T=np.ascontiguousarray(T.astype(np.int32)); P=np.ascontiguousarray(P)
    LIB.raster(len(P),c(P),c(N),c(UV),c(wv),len(T),T.ctypes.data_as(IP),W*SS,H*SS,c(zb),c(G))
    m=zb<1e8; ys,xs=np.where(m)
    if len(ys)==0: return
    y0,y1,x0,x1=ys.min()//SS*SS,(ys.max()//SS+1)*SS,xs.min()//SS*SS,(xs.max()//SS+1)*SS
    g=G[y0:y1,x0:x1]; z=zb[y0:y1,x0:x1]; m=m[y0:y1,x0:x1]; n=g[...,:3]/(np.linalg.norm(g[...,:3],axis=2,keepdims=True)+1e-9); u,v=g[...,3],g[...,4]; X=g[...,5:]
    body=u<5; ang=v*2*np.pi
    sk=cv2.remap(SK,(u*1700%1024).astype(np.float32),(v*760%1024).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP); sp=cv2.remap(SPOT,(u*2100%1024).astype(np.float32),(v*900%1024).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
    alb=.50+.050*sk+.16*sp; low=(np.sin(ang)<-.12)&body
    gro=np.sin(v*2*np.pi*46); gm=(np.clip((.56-u)/.06,0,1)*np.clip((u-.015)/.03,0,1)*np.clip((-.12-np.sin(ang))/.12,0,1))*body
    alb=alb*(1-.42*gm*np.clip(gro,0,1)**2)+gm*.05
    # mouth line, eye
    side=np.where(np.cos(ang)>0,ang,np.pi-ang); side=(side+np.pi)%(2*np.pi)-np.pi; ml=-.10+.30*np.clip((u-.12)/.08,0,1)**2*-1.6
    mo=np.exp(-((side-ml)/.035)**2)*np.clip((.205-u)/.01,0,1)*body; alb*=1-.72*mo
    ey=((u-.212)/.0042)**2+((side+.50)/.075)**2; alb=np.where((ey<2.6)&body,alb*.6,alb); alb=np.where((ey<1)&body,.04,alb)
    up=n[...,2]*.5+.5; vw=C-X; vw/=np.linalg.norm(vw,axis=2,keepdims=True); fr=(1-np.clip(np.abs((n*vw).sum(2)),0,1))**3
    cs=caustic(X[...,0],X[...,1],t)*np.clip(n[...,2],0,1)*ca
    lit=(amb+sun*(up**2.2)*(.85+cs))*alb; h=n+0; spec=np.clip(n[...,2],0,1)**12*.10*sun
    col=(lit+spec)[...,None]*np.array(tint,np.float32)*235+fr[...,None]*np.array(water,np.float32)*.8
    fg=(1-np.exp(-fog*np.maximum(0,z-.15)))[...,None]; wc=np.array(water,np.float32)
    col=col*(1-fg)+wc*fg; a=m.astype(np.float32)[...,None]*alpha; out=cv2.resize(np.concatenate([col*a,a],2),((x1-x0)//SS,(y1-y0)//SS),interpolation=cv2.INTER_AREA)
    s=arr[y0//SS:y1//SS,x0//SS:x1//SS]; s[:]=s*(1-out[...,3:])+out[...,:3]
