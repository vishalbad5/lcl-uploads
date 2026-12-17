import bpy, bmesh, math, sys, random
from mathutils import Vector, noise
import time
LOW=sys.argv[1]=="low"; WANT=sys.argv[2:]
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=24 if LOW else 28
    s.cycles.use_denoising=True; s.cycles.max_bounces=5; s.cycles.use_adaptive_sampling=True
    s.render.resolution_x=324 if LOW else 864; s.render.resolution_y=576 if LOW else 1536
    s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'
    w=bpy.data.worlds.new("w"); s.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']; bg.inputs[0].default_value=SKY; bg.inputs[1].default_value=SKYE
    return s

def mat(name,col,rough=0.6,sss=0,bump=0.3,bscale=8,var=0.3,fog=0.09,spec=0.5,emit=0,metal=0,coat=0,col2=None,transl=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; L=nt.links; p=N['Principled BSDF']; out=N['Material Output']
    tc=N.new('ShaderNodeTexCoord'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=bscale*0.35; n.inputs['Detail'].default_value=9; L.new(tc.outputs['Object'],n.inputs['Vector'])
    r=N.new('ShaderNodeValToRGB'); c2=col2 or tuple(c*(1-var) for c in col); r.color_ramp.elements[0].position=0.35; r.color_ramp.elements[1].position=0.68
    r.color_ramp.elements[0].color=(*c2,1); r.color_ramp.elements[1].color=(*col,1); L.new(n.outputs[0],r.inputs[0]); L.new(r.outputs[0],p.inputs['Base Color'])
    n2=N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=bscale; n2.inputs['Detail'].default_value=12; L.new(tc.outputs['Object'],n2.inputs['Vector'])
    b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bump; b.inputs['Distance'].default_value=0.05; L.new(n2.outputs[0],b.inputs['Height']); L.new(b.outputs[0],p.inputs['Normal'])
    p.inputs['Roughness'].default_value=rough; p.inputs['Metallic'].default_value=metal; p.inputs['Coat Weight'].default_value=coat; p.inputs['Coat Roughness'].default_value=0.2
    if sss: p.inputs['Subsurface Weight'].default_value=sss; p.inputs['Subsurface Radius'].default_value=(0.25,0.1,0.03); p.inputs['Subsurface Scale'].default_value=0.35
    if emit: p.inputs['Emission Color'].default_value=(*col,1); p.inputs['Emission Strength'].default_value=emit
    if fog:
        cd=N.new('ShaderNodeCameraData'); mt=N.new('ShaderNodeMath'); mt.operation='MULTIPLY'; mt.inputs[1].default_value=-fog; L.new(cd.outputs['View Distance'],mt.inputs[0])
        ex=N.new('ShaderNodeMath'); ex.operation='EXPONENT'; L.new(mt.outputs[0],ex.inputs[0]); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=FOG; e.inputs[1].default_value=1.0
        mx=N.new('ShaderNodeMixShader'); L.new(ex.outputs[0],mx.inputs[0]); L.new(e.outputs[0],mx.inputs[1]); L.new(p.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],out.inputs[0])
    return m
def obj(me,m,loc=(0,0,0),smooth=True):
    o=bpy.data.objects.new(me.name,me); bpy.context.collection.objects.link(o); o.location=loc; me.materials.append(m)
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return o
def blob(loc,sc,m,seed,amp=0.25):
    me=bpy.data.meshes.new("b"); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=5,radius=1)
    for v in bm.verts: d=v.co.normalized(); v.co=d*(1+amp*noise.fractal(d*1.8+Vector((seed,0,0)),1,2,4))
    bm.to_mesh(me); o=obj(me,m,loc); o.scale=sc; return o
def light(loc,tgt,E,col=(1,0.95,0.86),size=0.5,spot=None,blend=0.7):
    l=bpy.data.lights.new("l",'SPOT' if spot else 'AREA'); l.energy=E; l.color=col
    if spot: l.spot_size=math.radians(spot); l.spot_blend=blend; l.shadow_soft_size=size
    else: l.size=size
    o=bpy.data.objects.new("l",l); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def cam(loc,tgt,lens=50,f=None):
    c=bpy.data.cameras.new("c"); c.lens=lens; c.sensor_fit='VERTICAL'; c.sensor_height=36; o=bpy.data.objects.new("c",c); bpy.context.collection.objects.link(o); o.location=loc
    o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.camera=o
    if f: c.dof.use_dof=True; c.dof.focus_distance=(Vector(tgt)-Vector(loc)).length-0.5; c.dof.aperture_fstop=f
def tube(pts,rad,m,taper=None):
    c=bpy.data.curves.new("t",'CURVE'); c.dimensions='3D'; c.bevel_depth=rad; c.bevel_resolution=6; c.use_fill_caps=True; s=c.splines.new('NURBS'); s.points.add(len(pts)-1); s.use_endpoint_u=True; s.order_u=4; s.resolution_u=8
    for i,p in enumerate(pts): s.points[i].co=(*p,1); s.points[i].radius=1 if not taper else taper(i/(len(pts)-1))
    o=bpy.data.objects.new("t",c); bpy.context.collection.objects.link(o); c.materials.append(m); return o
def box(loc,sc,m,rot=(0,0,0),bev=0.04):
    me=bpy.data.meshes.new("bx"); bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bm.to_mesh(me); o=obj(me,m,loc,False); o.scale=sc; o.rotation_euler=rot; b=o.modifiers.new("b",'BEVEL'); b.width=bev; b.segments=3; return o
def render(n):
    s=bpy.context.scene; s.render.filepath=f"/home/claude/ep045/{'low' if LOW else 'pl'}_{n}.png"; t=time.time(); bpy.ops.render.render(write_still=True); print("PLATE",n,round(time.time()-t,1),flush=True)


FOG=(0.30,0.135,0.06,1); SKY=(0.34,0.175,0.095,1); SKYE=0.5
def clampf(v,a=0,b=1): return max(a,min(b,v))
DX0,DX1,DZ0,DZ1=-0.80,0.80,0.12,1.50
random.seed(5); LAY=[]; z_=-1.0
while z_<9: th=random.choice([0.10,0.16,0.22,0.34,0.5]); LAY.append((z_,z_+th,random.uniform(-0.16,0.16))); z_+=th
def inside(x,z):
    return DX0<x<DX1 and DZ0<z<DZ1
def cliffy(x,z,door=True):
    zz=z+0.10*x+0.05*noise.noise(Vector((x*0.8,3,z*0.4)))
    ly=0; 
    for a,b,o in LAY:
        if a<=zz<b:
            u=(zz-a)/(b-a); ly=o+0.07*math.exp(-u*9)+0.04*math.exp(-(1-u)*9); ly+=0.09*noise.noise(Vector((x*1.5,a*17,0))); break
    near=clampf((math.hypot(x,(z-0.8))-1.0)/1.2); 
    y=0.30*z+ly*(0.35+0.65*near)+0.7*near*noise.fractal(Vector((x*0.35,z*0.35,2)),1,2,4)+0.03*noise.fractal(Vector((x*3,z*5,9)),1,2,4)
    # straight vertical joints
    for jx,w_ in ((-2.35,0.03),(-1.5,0.02),(1.35,0.025),(2.6,0.035),(4.1,0.03),(-4.0,0.03)):
        d=abs(x-jx-0.12*noise.noise(Vector((jx,z*0.8,0)))); 
        if d<w_*1.6: y+=0.30*(1-d/(w_*1.6))
    if door and inside(x,z): y=0.30*z+0.35+1.9*clampf((x-DX0)/1.0)**0.8
    return y
TOP=4.3
def cliff(door=True,fog=0.02,size=16,nx=520,nz=420):
    if LOW: nx,nz=360,300
    me=bpy.data.meshes.new("cliff"); vs=[]; fs=[]
    def wp(u): return math.copysign(abs(u)**2.0,u)*size*0.86+u*size*0.14
    xs=[wp(-1+2*i/nx) for i in range(nx+1)]; n1=int(nz*0.8)
    for k in range(nz+1):
        for x in xs:
            top=TOP+0.9*noise.noise(Vector((x*0.22,1,1)))-0.03*x*x*0.35
            top=max(0.3,top)
            if k<=n1: u=k/n1; z=-0.6+2.9*u/0.62 if u<0.62 else 2.3+(max(2.6,top)-2.3)*((u-0.62)/0.38)**1.5; y=cliffy(x,z,door); wk=math.exp(-((x/1.6)**2+((z-.8)/1.5)**2)**2); dz=wk*(0.05*noise.noise(Vector((x*2.2,7,2)))+0.015*noise.noise(Vector((x*9,7,2)))+0.05*x); x0=x; x=x+wk*(0.07*noise.noise(Vector((z*2.0,1,4)))+0.018*noise.noise(Vector((z*9,1,4)))+(0.10*(z-.8) if x<0 else -0.04*(z-.8))); z+=dz
            else: q=(k-n1)/(nz-n1); y=cliffy(x,top,False)+q*9; z=top+0.25*q*8*0.35+0.25*noise.fractal(Vector((x*0.8,y*0.8,0)),1,2,4)*min(1,q*6)
            vs.append((x,y,z))
    w=nx+1
    for k in range(nz):
        for i in range(nx): a=k*w+i; fs.append((a,a+1,a+w+1,a+w))
    me.from_pydata(vs,[],fs); me.update()
    m=mat("cl",(0.47,0.235,0.115),0.93,bump=0.9,bscale=9,col2=(0.20,0.085,0.042),fog=fog); o=obj(me,m,smooth=False); return o
def gz(x,y): return -0.02+0.10*noise.noise(Vector((x*0.5,y*0.5,0)))+0.018*math.sin(y*7+3*noise.noise(Vector((x*0.6,y*0.6,3))))*clampf(-y-0.6)
def ground(fog=0.02):
    me=bpy.data.meshes.new("gr"); n=380; vs=[]; fs=[]
    def wp(u,s): return math.copysign(abs(u)**2,u)*s*0.85+u*s*0.15
    for j in range(n+1):
        for i in range(n+1): x=wp(-1+2*i/n,40); y=-2+wp(-1+2*j/n,38); vs.append((x,y,gz(x,y)))
    for j in range(n):
        for i in range(n): a=j*(n+1)+i; fs.append((a,a+1,a+n+2,a+n+1))
    me.from_pydata(vs,[],fs); me.update(); obj(me,mat("sand",(0.42,0.20,0.095),0.97,bump=0.5,bscale=30,col2=(0.27,0.12,0.055),fog=fog))
def rk(loc,s,m,seed,sq=1.0):
    me=bpy.data.meshes.new("rk"); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=5,radius=1); R=random.Random(seed)
    pl=[(Vector((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1))).normalized(),R.uniform(0.55,0.85)) for _ in range(11)]
    for v in bm.verts:
        d=v.co.normalized(); r=min([1.0]+[p[1]/max(1e-3,d.dot(p[0])) for p in pl if d.dot(p[0])>0.05]); v.co=d*r*(1+0.04*noise.fractal(d*4+Vector((seed,0,0)),1,2,4))
    bm.to_mesh(me); o=obj(me,m,loc,False); o.scale=(s,s*R.uniform(.7,1),s*R.uniform(.5,.8)*sq); o.rotation_euler=(0,0,R.uniform(0,6)); return o
def rocks(n=70,fog=0.02,seed=2):
    R=random.Random(seed); m=mat("rk",(0.40,0.20,0.10),0.9,bump=0.8,bscale=9,col2=(0.15,0.07,0.038),fog=fog)
    for i in range(n):
        x=R.uniform(-7,7); y=-0.5-9*R.random()**1.6; s=0.04+0.30*R.random()**3
        if abs(x)<1.0 and y>-0.9: s=min(s,0.08)
        rk((x,y,gz(x,y)+s*0.2),s,m,i)
    rk((1.35,-0.55,gz(1.35,-.55)+0.16),0.46,m,101)      # the fallen rock beside the opening
def sun(tgt,d,E,col=(1,0.72,0.45),ang=0.6):
    l=bpy.data.lights.new("s",'SUN'); l.energy=E; l.color=col; l.angle=math.radians(ang); o=bpy.data.objects.new("s",l); bpy.context.collection.objects.link(o); o.rotation_euler=(-Vector(d)).to_track_quat('-Z','Y').to_euler()
def world(door=True,fog=0.02): reset(); cliff(door,fog); ground(fog); rocks(fog=fog)
SUNA=(-0.9,-0.95,0.75); SUNB=(0.55,-1.0,0.5)
HC=((-2.3,-4.9,1.15),(0.02,0.35,0.80),50)
def wheel(x,y,z,m,m2,r=0.25):
    for rr,w_,mm in ((r,0.30,m),(r*0.55,0.31,m2)):
        me=bpy.data.meshes.new("wh"); bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=40,radius1=rr,radius2=rr,depth=w_); bm.to_mesh(me); o=obj(me,mm,(x,y,z),False); o.rotation_euler=(0,math.radians(90),0)
    for k in range(20): a=6.283*k/20; box((x,y+r*math.cos(a),z+r*math.sin(a)),(0.30,0.02,0.03),m,(-a,0,0),0.004)
def rover(cx,cy,yaw=0,s=1.0,fog=0.02):
    before=set(bpy.data.objects)
    w=mat("wht",(0.62,0.54,0.46),0.5,bump=0.06,fog=fog,var=0.25); k=mat("blk",(0.035,0.032,0.03),0.5,bump=0.05,fog=fog); g=mat("mt",(0.45,0.42,0.40),0.4,metal=0.8,bump=0.05,fog=fog); ln=mat("ln",(0.01,0.015,0.03),0.04,bump=0,coat=1,fog=0); gd=mat("gd",(0.6,0.36,0.12),0.35,metal=0.8,bump=0.2,fog=fog)
    box((0,0,0.85),(1.1,1.5,0.38),w,bev=0.05); box((0,0,1.06),(1.2,1.6,0.05),w,bev=0.02); box((0,-0.78,0.82),(0.8,0.1,0.26),gd); 
    for i in range(6): box((-0.4+0.16*i,-0.2+0.12*(i%3),1.12),(0.12,0.2,0.1),[k,g,gd][i%3],bev=0.01)
    for sx in (-1,1):
        for y in (-0.95,0.0,0.95): wheel(sx*0.95,y,0.25,g,k)
        tube([(sx*0.6,0.1,0.85),(sx*0.8,-0.3,0.75),(sx*0.86,-0.95,0.62),(sx*0.9,-0.95,0.28)],0.035,g); tube([(sx*0.8,-0.1,0.75),(sx*0.84,0.4,0.6),(sx*0.86,0.95,0.55),(sx*0.9,0.95,0.28)],0.035,g)
        for y in (-0.5,): box((sx*0.3,y-0.35,0.95),(0.1,0.06,0.07),k,bev=0.01)
    tube([(0.38,-0.6,1.05),(0.38,-0.6,1.4),(0.38,-0.6,1.9)],0.055,w); tube([(0.43,-0.56,1.05),(0.44,-0.55,1.5),(0.4,-0.55,1.9)],0.015,k)
    box((0.38,-0.66,2.02),(0.46,0.28,0.26),w,bev=0.03)
    for x_,z_,r_ in ((0.23,1.96,0.042),(0.53,1.96,0.036),(0.38,2.05,0.085)):
        me=bpy.data.meshes.new("c"); bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=40,radius1=r_*1.35,radius2=r_*1.35,depth=0.1); bm.to_mesh(me); o=obj(me,k,(x_,-0.82,z_),False); o.rotation_euler=(math.radians(90),0,0); blob((x_,-0.865,z_),(r_,0.02,r_),ln,1,0)
    tube([(-0.35,-0.8,0.85),(-0.5,-1.15,1.15),(-0.2,-1.45,1.05),(0.05,-1.5,0.75)],0.05,g); box((0.08,-1.5,0.68),(0.26,0.24,0.24),k,bev=0.02)
    e=bpy.data.objects.new("rv",None); bpy.context.collection.objects.link(e)
    for o in set(bpy.data.objects)-before-{e}: o.parent=e
    e.location=(cx,cy,gz(cx,cy)); e.rotation_euler=(0,0,yaw); e.scale=(s,s,s)
def hero(tag,d): world(); sun(0,d,5.0); cam(*HC); render(tag)
def close(tag,_): world(); sun(0,SUNA,5.0); cam((-1.2,-2.6,0.95),(0.12,0.4,0.85),42); render(tag)
def mids(tag,_): world(); sun(0,SUNB,4.5); cam((1.6,-10.5,1.3),(0.1,0,1.9),50); render(tag)
def wide(tag,_): world(fog=0.03); rover(-7.6,-6.5,math.radians(150),4.6,0.02); sun(0,SUNB,4.5); cam((1.2,-31,4.2),(-1.6,0,3.9),46); render(tag)
def rovr(tag,_):
    reset(); ground(0.03); rocks(60,0.03); rover(0,-4,0.35,1.0,0.02); sun(0,(-0.8,-1,0.55),4.5); light((3,2,3),(0,-4,1.5),250,(1,0.5,0.2),1.5); cam((1.1,-9.2,0.75),(0.1,-4,1.15),46); render(tag)
def head(tag,_):
    reset(); ground(0.03); rover(0,-4,0.35,1.0,0.02); sun(0,(-0.8,-1,0.55),4.5); cam((1.05,-6.6,1.75),(0.56,-4.6,1.95),50); render(tag)
def inner(tag,_):
    world(); rover(-3.0,-17,math.radians(12),4.6); sun(0,SUNA,5); cam((0.50,1.55,0.62),(-0.35,-3.2,0.62),22); light((0.4,0.9,1.2),(0,0.5,0.2),2.5,(1,0.5,0.25),0.2); render(tag)
def portal(tag,_):
    global FOG,SKY,SKYE; o=(FOG,SKY,SKYE); FOG=(0.006,0.009,0.02,1); SKY=(0.008,0.012,0.03,1); SKYE=0.5
    world(); light((0.35,1.35,0.75),(-0.6,-2,0.5),260,(1,0.38,0.07),0.4); light((0.0,0.75,1.3),(0.2,0.8,0.2),25,(1,0.42,0.1),0.3); sun(0,(1,-0.4,1.2),0.35,(0.45,0.6,1)); cam(*HC); render(tag); FOG,SKY,SKYE=o
def dog(tag,_):
    reset(); bpy.context.scene.world.node_tree.nodes['Background'].inputs[0].default_value=(0.01,0.012,0.018,1)
    w=mat("dw",(0.16,0.19,0.20),0.5,bump=0.12,bscale=20,fog=0); t=mat("dt",(0.10,0.12,0.13),0.45,bump=0.1,fog=0); fl=mat("fl",(0.22,0.12,0.06),0.6,bump=0.15,bscale=25,fog=0); k=mat("dk",(0.01,0.01,0.01),0.5,bump=0,fog=0); wl=mat("wl",(0.30,0.25,0.21),0.9,bump=0.1,fog=0); br=mat("br",(0.6,0.4,0.15),0.3,metal=1,bump=0.02,fog=0)
    box((0,0.2,4),(3.1,0.12,8.2),w); box((-2.4,0.2,4),(1.6,0.3,9),wl); box((2.4,0.2,4),(1.6,0.3,9),wl); box((-1.65,0.1,4),(0.16,0.3,8.6),t); box((1.65,0.1,4),(0.16,0.3,8.6),t); box((0,-3,-0.1),(12,9,0.1),fl)
    for x in (-0.72,0.72): box((x,0.12,5.6),(1.1,0.06,3.4),t,bev=0.03)
    box((0,0.11,1.28),(1.9,0.08,1.65),t,bev=0.03); box((0,0.07,1.28),(1.6,0.06,1.38),k,bev=0.01); box((0,-0.14,1.36),(1.5,0.03,1.25),mat("fp",(0.05,0.05,0.055),0.25,bump=0.05,coat=.6,fog=0),(math.radians(-17),0,0),0.02); blob((1.25,-0.02,4.0),(0.12,0.12,0.12),br,1,0)
    light((-3,-4,4),(0,0,1.2),260,(1,0.62,0.32),0.8); light((3,-5,2),(0,0,2),70,(0.3,0.5,0.9),1.5); cam((-1.6,-7.0,1.5),(0,0,1.95),46); render(tag)
def block(tag,k):  # k 0 = still in place, 1 = sliding, 2 = on the sand
    world(k==2); m=mat("bl",(0.50,0.25,0.12),0.9,bump=0.8,bscale=9,col2=(0.24,0.10,0.05),fog=0.02)
    if k<2:
        if k==1:
            for o in list(bpy.data.objects):
                if o.name.startswith("cliff"): bpy.data.objects.remove(o)
            cliff(True)
        y={0:0.80,1:0.05}[k]; o=box((0.02,y,0.80),(1.46,1.1,1.36),m,(math.radians(-14 if k else -16),0,0),0.03)
    else: box((0.1,-1.25,0.42),(1.35,1.0,1.05),m,(math.radians(28),math.radians(-9),0.3),0.05)
    sun(0,SUNA,5); cam(*HC); render(tag)
def strata(tag,_): world(); sun(0,(-1.5,-0.35,0.5),5.5); cam((3.6,-3.9,1.5),(3.0,0.6,1.9),50); render(tag)
def fallen(tag,_): world(); sun(0,SUNA,5); cam((0.1,-3.4,0.75),(0.95,-0.2,0.42),42); render(tag)
def planet(tag,_):
    global FOG; reset(); bpy.context.scene.world.node_tree.nodes['Background'].inputs[0].default_value=(0.001,0.001,0.002,1)
    o=blob((0,0,0),(1,1,1),mat("pl",(0.55,0.22,0.08),0.95,bump=0.5,bscale=7,col2=(0.13,0.05,0.025),fog=0),3,0.0); o.data.materials[0].node_tree.nodes
    sun(0,(-1,-0.75,0.35),4.2,(1,0.85,0.7)); cam((0,-4.6,0),(0,0,0),50); render(tag)
ALL=dict(heroa=(hero,SUNA),herob=(hero,SUNB),close=(close,0),mids=(mids,0),wide=(wide,0),rovr=(rovr,0),head=(head,0),inner=(inner,0),portal=(portal,0),dog=(dog,0),blk0=(block,0),blk1=(block,1),blk2=(block,2),strata=(strata,0),fallen=(fallen,0),planet=(planet,0))
for n in (WANT or ALL): f,a=ALL[n]; f(n,a)
