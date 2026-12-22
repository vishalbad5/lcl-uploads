import numpy as np, cv2, shapefile, math
def coast():
    r=shapefile.Reader("/home/claude/dl/geopandas/datasets/naturalearth_lowres/naturalearth_lowres.shp"); o=[]
    for s in r.shapes():
        p=s.parts[:]+[len(s.points)] if isinstance(s.parts,list) else list(s.parts)+[len(s.points)]
        for a,b in zip(p[:-1],p[1:]): o.append(np.array(s.points[a:b]))
    return o
def noise(h,w,cells,rng,wrap=True):
    g=rng.random((cells[0],cells[1])).astype(np.float32)
    if wrap: g=np.concatenate([g[:,-2:],g,g[:,:2]],1); k=w/cells[1]; im=cv2.resize(g,(int(round(w+4*k)),h),interpolation=cv2.INTER_CUBIC); x=int(round(2*k)); return im[:,x:x+w]
    return cv2.resize(g,(w,h),interpolation=cv2.INTER_CUBIC)
def earth_tex():
    r=np.random.default_rng(4); w,h=2048,1024; m=np.zeros((h,w),np.uint8)
    for p in coast(): cv2.fillPoly(m,[np.stack([(p[:,0]+180)/360*w,(90-p[:,1])/180*h],1).astype(np.int32)],255)
    m=cv2.GaussianBlur(m,(0,0),.8).astype(np.float32)[...,None]/255
    n=sum(noise(h,w,(8*2**k,16*2**k),r)*.55**k for k in range(5)); n=(n-n.min())/np.ptp(n)
    lat=np.abs(np.linspace(90,-90,h))[:,None]
    land=np.array([70,105,50])*(1-n[...,None])+np.array([190,160,105])*n[...,None]; land=np.where((lat>66)[...,None],np.array([225,232,238.]),land)
    t=np.array([14,52,110.])*(1-m)+land*m
    c=sum(noise(h,w,(14*2**k,18*2**k),r)*.6**k for k in range(6)); c=(c-c.mean())/c.std(); c=np.clip((c-.35)*.75,0,.95)[...,None]
    return (t*(1-c)+245*c).astype(np.float32)
_E=None
def earth(arr,cx,cy,R,lon=-40,lat=15,light=(-.6,-.45,.66)):
    global _E
    if _E is None: _E=earth_tex()
    H,W=arr.shape[:2]; m=int(R*1.12)+2
    x0,x1,y0,y1=max(0,int(cx-m)),min(W,int(cx+m)),max(0,int(cy-m)),min(H,int(cy+m))
    if x1<=x0 or y1<=y0: return
    yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32); x=(xx-cx)/R; y=(yy-cy)/R; r2=x*x+y*y; z=np.sqrt(np.clip(1-r2,0,1))
    la=math.radians(lat); Y=-y*math.cos(la)+z*math.sin(la); Z=y*math.sin(la)+z*math.cos(la)
    lo=np.arctan2(x,Z)+math.radians(lon)
    c=cv2.remap(_E,((lo/(2*np.pi)+.5)%1*2048).astype(np.float32),((.5-np.arcsin(np.clip(Y,-1,1))/np.pi)*1024).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
    d=np.clip(x*light[0]+y*light[1]+z*light[2],0,1)[...,None]; rim=((1-z)**2.5)[...,None]
    c=c*(d*1.15+.03)+rim*d*np.array([90,150,230.])
    a=np.clip((1-np.sqrt(r2))*R+.5,0,1)[...,None]; h=np.exp(-np.clip(np.sqrt(r2)-1,0,1)*30)[...,None]*(1-a)*np.clip(-x*.6-y*.45+.5,0,1)[...,None]
    s=arr[y0:y1,x0:x1]; arr[y0:y1,x0:x1]=s*(1-a)*(1-.5*h)+c*a+h*np.array([60,120,210.])
