# bakes seafloor textures (top-down) with rows of slot holes: two light directions each, cast shadows, AO
import numpy as np, cv2
rng=np.random.default_rng(47)
def noise(h,w,cell):
    n=rng.standard_normal((max(2,int(h/cell)+3),max(2,int(w/cell)+3))).astype(np.float32); return cv2.resize(n,(w,h),interpolation=cv2.INTER_CUBIC)
def bake(name,wcm,hcm,s,lines,pits=60):
    h,w=int(hcm*s),int(wcm*s); H=np.zeros((h,w),np.float32)      # height in cm
    for c,a in [(60,1.1),(22,.45),(8,.16),(3,.06),(1.0,.035),(0.35,.022),(0.14,.012)]:
        if c*s>=1.3: H+=a*noise(h,w,c*s)
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32)/s; hole=np.zeros((h,w),np.float32)
    def local(cx,cy,r):
        a,b,c,d=[int(max(0,v)) for v in ((cy-r)*s,(cy+r)*s,(cx-r)*s,(cx+r)*s)]; return slice(a,b),slice(c,d)
    for (x0,y0,ang,n,bend) in lines:
        x,y,a=x0,y0,ang
        for i in range(n):
            jx,jy=x+rng.normal(0,.22),y+rng.normal(0,.22); ja=a+rng.normal(0,.06)
            sl=local(jx,jy,13)
            if xx[sl].size:
                u=(xx[sl]-jx)*np.cos(ja)+(yy[sl]-jy)*np.sin(ja); v=-(xx[sl]-jx)*np.sin(ja)+(yy[sl]-jy)*np.cos(ja)
                wob=noise(u.shape[0],u.shape[1],1.1*s)*.13
                L=3.0*rng.uniform(.88,1.08); q=np.sqrt(np.maximum(np.abs(u)-(L-.85),0)**2+v**2)+wob      # capsule distance, 6 x ~1.7 cm
                m=1/(1+np.exp((q-.85)*9)); hole[sl]=np.maximum(hole[sl],m)
                H[sl]+=.24*np.exp(-((q-1.5)/.55)**2)                                   # rim
                side=1 if rng.random()<.8 else -1
                for k in range(9):                                                      # excavated piles
                    pu,pv=rng.normal(0,1.7),side*rng.uniform(2.3,4.6); r=rng.uniform(.45,1.0)
                    H[sl]+=rng.uniform(.35,.8)*np.exp(-(((u-pu)**2+(v-pv)**2)/r**2))
            x+=12*np.cos(a); y+=12*np.sin(a); a+=bend
    for _ in range(pits):
        cx,cy,r=rng.uniform(0,wcm),rng.uniform(0,hcm),rng.uniform(.3,1.1); sl=local(cx,cy,5)
        if xx[sl].size: H[sl]+=rng.choice([-.5,.5,.8])*r*np.exp(-((xx[sl]-cx)**2+(yy[sl]-cy)**2)/r**2)
    H-=hole*3.6
    gy,gx=np.gradient(cv2.GaussianBlur(H,(0,0),max(.6,.03*s)),1/s)
    ao=np.clip(1+(H-cv2.GaussianBlur(H,(0,0),1.6*s))*.42,.25,1.35)
    alb=np.clip(1+.10*noise(h,w,14*s)+.08*noise(h,w,2*s)+.10*rng.standard_normal((h,w)),.5,1.6)
    col=np.array([196,182,150],np.float32); out=[]
    for lx,ly in [(-.75,-.45),(.65,-.6)]:
        lz=.62; nl=np.sqrt(lx*lx+ly*ly+lz*lz); N=np.sqrt(gx*gx+gy*gy+1)
        d=np.clip((-gx*lx-gy*ly+lz)/N/nl,0,1)
        sh=np.zeros((h,w),np.float32); hl=np.hypot(lx,ly)
        for k in range(1,26):                                                           # cast shadow
            dist=k*.22; dx,dy=int(round(-lx/hl*dist*s)),int(round(-ly/hl*dist*s))
            M=np.float32([[1,0,dx],[0,1,dy]]); Hs=cv2.warpAffine(H,M,(w,h),borderMode=cv2.BORDER_REFLECT)
            sh=np.maximum(sh,np.clip((Hs-H-dist*lz/hl)*3,0,1))
        L=(d*1.15*(1-.8*cv2.GaussianBlur(sh,(0,0),.05*s+.5))+.10)*ao*alb*(1-.93*cv2.GaussianBlur(hole,(0,0),.08*s+.3)**1.3)
        out.append(np.clip(L[...,None]*col*1.05,0,255).astype(np.uint8))
    np.savez(name,a=out[0],b=out[1]); print(name,h,w)
    return out
P=np.pi
A=bake("hero.npz",110,150,30,[(58,12,P/2+.03,12,.004),(20,-4,P/2+.10,13,-.01),(96,20,P/2-.05,11,.0)],90)
B=bake("wide.npz",330,460,12,[(165,10,P/2+.02,38,.002),(110,0,P/2-.06,39,.004),(230,30,P/2+.09,36,-.006),(40,60,P/2-.2,30,.012),(20,250,-.12,26,.004),(300,0,P/2+.05,40,0)],260)
cv2.imwrite("tex.jpg",np.hstack([cv2.resize(A[0],(700,955)),cv2.resize(B[1],(685,955))])[...,::-1])
