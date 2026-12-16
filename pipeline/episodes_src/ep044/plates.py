import bpy, bmesh, math, sys, random
from mathutils import Vector, noise
import time
LOW=sys.argv[1]=="low"; WANT=sys.argv[2:]
def h(x,y):
    v=Vector((x,y,0.3)); r=math.hypot(x,y)
    a=0.55*noise.fractal(v*0.55,1.0,2.1,6)+0.20*abs(noise.noise(v*1.9))+0.05*noise.noise(v*6)
    b=0.9*math.exp(-(r/2.6)**2)          # bulge carrying the orb
    k=min(1,max(0,(r-0.7)/1.0)); return b+a*k*1.0+0.05*(1-k)*noise.noise(v*3)-0.06*y*0
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=24 if LOW else 40
    s.cycles.use_denoising=True; s.cycles.max_bounces=5; s.cycles.use_adaptive_sampling=True
    s.render.resolution_x=324 if LOW else 864; s.render.resolution_y=576 if LOW else 1536
    s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'
    w=bpy.data.worlds.new("w"); s.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']; bg.inputs[0].default_value=(0.006,0.02,0.032,1); bg.inputs[1].default_value=0.5
    return s
FOG=(0.004,0.016,0.026,1)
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
def rock(size=9,n=260):
    me=bpy.data.meshes.new("rock"); bm=bmesh.new(); bmesh.ops.create_grid(bm,x_segments=n,y_segments=n,size=size)
    for v in bm.verts:
        # denser near the middle
        x,y=v.co.x,v.co.y; r=max(abs(x),abs(y))/size; k=0.25+0.75*r*r; v.co.x=x*k; v.co.y=y*k; v.co.z=h(v.co.x,v.co.y)
    bm.to_mesh(me); return obj(me,mat("rock",(0.17,0.15,0.13),0.85,bump=1.0,bscale=5,col2=(0.035,0.04,0.045)))
HD=Vector((0.42,-0.86,0.30)).normalized()
def orb(m=None,loc=(0,0,None),scale=1.0):
    me=bpy.data.meshes.new("orb"); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=200,v_segments=130,radius=1.0)
    kill=[]
    for v in bm.verts:
        d=v.co.normalized(); e=math.atan2(d.z,math.hypot(d.x,d.y)); az=math.atan2(d.y,d.x)
        T1=HD.cross(Vector((0,0,1))).normalized(); T2=HD.cross(T1); ca,sa=math.cos(0.9),math.sin(0.9); pu=d.dot(T1); pw=d.dot(T2); U=(pu*ca+pw*sa)/0.25; V_=(-pu*sa+pw*ca)/0.115
        lim=0.16; ang=lim*math.hypot(U,V_)/(1+0.35*noise.noise(d*7+Vector((3,1,2)))) if d.dot(HD)>0 else 3.0
        if ang<lim or d.z<-0.35:
            kill.append(v); continue
        r=0.74+0.05*noise.noise(d*1.3)+0.03*noise.noise(d*3.1)
        low=max(0,0.30-d.z); r+=low*low*0.75+low*0.10*noise.noise(Vector((math.cos(az)*3.2,math.sin(az)*3.2,d.z*1.2)))*2.2
        lip=math.exp(-((ang-lim)/0.09)**2); r+=0.05*lip
        fold=abs(noise.noise(Vector((math.cos(az)*2.6,math.sin(az)*2.6,d.z*2.0)))); r-=0.035*math.exp(-(fold/0.06)**2)*(1-abs(d.z))
        v.co=d*r; v.co.z=max(v.co.z*1.0,-0.2)
    bmesh.ops.delete(bm,geom=kill,context='VERTS')
    hv=[v for v in bm.verts if v.co.normalized().angle(HD)<0.33]
    for _ in range(8): bmesh.ops.smooth_vert(bm,verts=hv,factor=0.5,use_axis_x=True,use_axis_y=True,use_axis_z=True)
    bm.to_mesh(me)
    m=m or mat("gold",(1.0,0.46,0.09),0.33,sss=0.45,bump=0.22,bscale=7,col2=(0.70,0.22,0.03),coat=0.45,fog=0.05)
    z=h(0,0)+0.08 if loc[2] is None else loc[2]
    o=obj(me,m,(loc[0],loc[1],z)); o.scale=(scale,)*3
    s=o.modifiers.new("s",'SOLIDIFY'); s.thickness=0.05; s.offset=-1
    # dark floor inside
    return o
def blob(loc,sc,m,seed,amp=0.25):
    me=bpy.data.meshes.new("b"); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=5,radius=1)
    for v in bm.verts: d=v.co.normalized(); v.co=d*(1+amp*noise.fractal(d*1.8+Vector((seed,0,0)),1,2,4))
    bm.to_mesh(me); o=obj(me,m,loc); o.scale=sc; return o
def sponges(n=26,rmin=1.5,rmax=6,seed=4):
    random.seed(seed); m=mat("sponge",(0.75,0.72,0.64),0.8,sss=0.3,bump=0.9,bscale=14,fog=0.10,var=0.35)
    for i in range(n):
        a=random.uniform(0,6.28); r=rmin+(rmax-rmin)*random.random()**0.8; x,y=r*math.cos(a),r*math.sin(a)
        if y<-1.2 and abs(x)<1.3: continue
        s=random.uniform(0.10,0.30)
        for j in range(random.randint(1,4)): blob((x+random.uniform(-s,s)*1.6,y+random.uniform(-s,s)*1.6,h(x,y)+s*0.5),(s*random.uniform(.5,.8),s*random.uniform(.5,.8),s*random.uniform(.9,1.9)),m,i*7+j)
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
    s=bpy.context.scene; s.render.filepath=f"/home/claude/ep044/{'low' if LOW else 'pl'}_{n}.png"; t=time.time(); bpy.ops.render.render(write_still=True); print("PLATE",n,round(time.time()-t,1),flush=True)

def rovb(cx,cy,cz):
    y=mat("y",(0.85,0.42,0.03),0.45,bump=0.05,fog=0.06,var=0.15); k=mat("k",(0.03,0.03,0.035),0.5,bump=0.05,fog=0.06); g=mat("g",(0.4,0.42,0.45),0.35,metal=0.9,bump=0.03,fog=0.06); w=mat("w",(1,0.95,0.85),0.3,emit=28,fog=0)
    box((cx,cy+0.6,cz+0.95),(2.5,2.6,0.7),y,bev=0.12); box((cx,cy+0.6,cz+0.1),(2.3,2.3,1.0),k,bev=0.03)
    for sx in (-1,1):
        tube([(cx+sx*1.2,cy-0.75,cz-0.6),(cx+sx*1.2,cy-0.75,cz+0.6),(cx+sx*1.2,cy-0.7,cz+0.9)],0.05,g); tube([(cx+sx*1.2,cy-0.75,cz-0.6),(cx+sx*1.2,cy,cz-0.6),(cx+sx*1.2,cy+1.9,cz-0.6)],0.06,g)
        for dz,dx in ((0.42,0.95),(0.1,0.98),(-0.28,0.8)):
            me=bpy.data.meshes.new("l"); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=24,v_segments=16,radius=0.10); bm.to_mesh(me); obj(me,w,(cx+sx*dx,cy-0.85,cz+dz)); o=blob((cx+sx*dx,cy-0.72,cz+dz),(0.15,0.15,0.15),g,1,0)
    blob((cx,cy-0.72,cz+0.2),(0.24,0.24,0.24),mat("lens",(0.02,0.04,0.06),0.05,bump=0,coat=1,fog=0.03),1,0)
    tube([(cx-0.6,cy-0.7,cz-0.45),(cx-0.8,cy-1.4,cz-0.2),(cx-0.45,cy-2.0,cz-0.7),(cx-0.25,cy-2.2,cz-1.0)],0.07,g)
# ---- bigfin squid (Magnapinna) ----
def hp(x,y): return h(x,y)
SK=dict(fog=0.035)
def skin(): return mat("skin",(0.86,0.50,0.38),0.38,sss=0.5,bump=0.25,bscale=9,col2=(0.50,0.17,0.12),coat=0.5,fog=0.035)
def squid(L=11,seed=1,loc=Vector((0,0,0)),span=1.15,floor=None,thick=1.0,sc=1.0):
    random.seed(seed); m=skin(); fm=mat("fin",(0.72,0.36,0.28),0.35,sss=0.6,bump=0.12,bscale=6,col2=(0.60,0.25,0.20),coat=0.4,fog=0.035)
    Q=lambda x,y,z:(loc[0]+x*sc,loc[1]+y*sc,loc[2]+z*sc)
    # mantle lathe
    me=bpy.data.meshes.new("mantle"); bm=bmesh.new(); n,k=64,60; rows=[]
    for i in range(k+1):
        u=i/k; r=0.235*(math.sin(math.pi*min(1,(u*0.80+0.20)))**0.75)*(1-0.25*u)+0.004; z=0.12+1.15*u
        if u<0.06: r*=0.90+0.10*u/0.06
        rows.append([bm.verts.new(Q(r*math.cos(a)*(1+0.03*noise.noise(Vector((a,u*4,1)))),r*math.sin(a),z)) for a in [6.28318*j/n for j in range(n)]])
    for i in range(k):
        for j in range(n): bm.faces.new((rows[i][j],rows[i][(j+1)%n],rows[i+1][(j+1)%n],rows[i+1][j]))
    bm.to_mesh(me); obj(me,m)
    # fins: two big wavy paddles
    for sx in (-1,1):
        me=bpy.data.meshes.new("fin"); bm=bmesh.new(); A,B=40,60; g=[]
        for i in range(A+1):
            u=i/A; row=[]
            for j in range(B+1):
                v=j/B; w_=0.95*math.sin(math.pi*v**0.8)**0.62*(1-0.12*v); x=0.10+u*w_; z=0.32+0.98*v+0.16*u*w_
                y=0.16*u*u*math.sin(v*7+seed+sx)+0.05*u*math.sin(v*19+2*sx)-0.18*u*u
                row.append(bm.verts.new(Q(sx*x,y,z)))
            g.append(row)
        for i in range(A):
            for j in range(B): bm.faces.new((g[i][j],g[i+1][j],g[i+1][j+1],g[i][j+1]))
        bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); o=obj(me,fm); s=o.modifiers.new("s",'SOLIDIFY'); s.thickness=0.022*sc; s.offset=0
    o=blob(Q(0,0,0.02),(0.19*sc,0.18*sc,0.21*sc),m,seed,0.05)
    blob(Q(0,0,-0.14),(0.14*sc,0.14*sc,0.13*sc),m,seed+3,0.05)
    em=mat("eye",(0.01,0.012,0.015),0.04,bump=0,coat=1,fog=0.01); er=mat("eyer",(0.42,0.20,0.14),0.25,bump=0.05,coat=0.6,fog=0.02)
    for sx in (-1,1): blob(Q(sx*0.155,-0.085,0.03),(0.068*sc,)*3,er,1,0); blob(Q(sx*0.176,-0.118,0.032),(0.056*sc,)*3,em,1,0)
    for i in range(10):
        a=6.28318*(i+0.5)/10+random.uniform(-0.12,0.12); R=span*random.uniform(0.85,1.15); up=random.uniform(-0.05,0.28); ll=L*random.uniform(0.85,1.1)
        ca,sa=math.cos(a),math.sin(a); ph=random.uniform(0,6.28); pts=[]; 
        for u,z in ((0.06,-0.16),(0.25,-0.24),(0.5,-0.20+up*0.5),(0.75,-0.14+up*0.8),(0.93,-0.10+up),(1.02,-0.16+up),(1.06,-0.34+up)): pts.append((R*u*ca,R*u*sa,z))
        N_=26
        for j in range(1,N_+1):
            v=j/N_; z=-0.34+up-ll*v; w_=0.10*ll*0.12*math.sin(v*5+ph)*v**0.6; rr=R*(1.06-0.10*v)+0.0
            x,y=rr*ca+w_,rr*sa+w_*math.sin(ph); X,Y,Z=Q(x,y,z)
            if floor is not None:
                fz=hp(X,Y)+0.05
                if Z<fz: over=(fz-Z); X+=over*0.85; Z=hp(X,Y)+0.05+0.02*math.sin(j)
            pts.append(((X-loc[0])/sc,(Y-loc[1])/sc,(Z-loc[2])/sc))
        tube([Q(*p) for p in pts],0.046*sc*thick,m,lambda u:max(0.20,1.0-0.25*min(1,u/0.18)-0.75*min(1,max(0,u-0.16)/0.45)))
def sq(**k): s=reset(); squid(**k); return s
def rim(z=0.3): light((0.8,3.6,z+1.8),(0,0,z),230,(0.22,0.58,0.95),1.4)
def hero(tag,which):
    sq(); cam((0.9,-7.6,-1.1),(0.0,0,-0.42),50)
    if which=='a': light((-2.6,-3.4,0.8),(0,0,0.1),330,size=0.5)
    else: light((2.9,-3.0,0.2),(0,0,0.1),300,(1,0.72,0.42),0.4)
    rim(); render(tag)
def eye(tag,_): sq(); cam((0.85,-2.3,0.0),(0.03,0,0.12),50); light((-1.3,-2.0,0.9),(0,0,0.1),75,size=0.3); rim(0.2); render(tag)
def elbow(tag,_): sq(); cam((2.9,-3.3,0.45),(0.75,-0.45,-0.22),52); light((0.6,-3.2,0.9),(0.8,-0.4,-0.1),110,(1,0.85,0.65),0.3); rim(0.1); render(tag)
def under(tag,_): sq(L=7); cam((0.35,-0.5,-4.6),(0.0,0.05,0.0),40); light((1.3,-1.6,-3.0),(0,0,0),150,size=0.4); light((-2.2,1.5,-0.8),(0,0,0),70,(1,0.6,0.3),0.6); light((0,0.6,3.5),(0,0,0.5),160,(0.25,0.6,0.95),1.5); render(tag)
def full(tag,_): sq(L=9.5,span=1.05,thick=1.5); cam((2.5,-17.5,-4.6),(0,0,-3.9),50); light((-4,-7,0),(0,0,-2),1500,size=1); light((-3,-7,-6),(0,0,-6),900,size=1); light((2,6,1),(0,0,-3),900,(0.22,0.58,0.95),3); render(tag)
def rov(tag,_): sq(L=8); rovb(-0.2,7.2,-0.6); cam((0.9,-7.4,-0.9),(0.0,0,-0.45),46); light((-0.9,6.0,-0.2),(0,0,0),900,size=0.25); light((0.7,6.0,-0.4),(0,0,0),900,size=0.25); light((-3,-3.5,1.5),(0,0,0),110,(1,0.7,0.4),0.6); light((3,2,6),(0,7,0),500,(0.3,0.6,0.9),2); render(tag)
def rovo(tag,_): reset(); rovb(0,0,0); cam((2.6,-9.2,-1.0),(0,0,0.15),46); light((-3.5,-3.5,3),(0,0,0.3),240,(1,0.75,0.5),0.8); light((3,3,4),(0,0,0.5),380,(0.3,0.6,0.95),2); render(tag)
def drag(tag,_): reset(); rock(); sponges(34,rmin=2.0); squid(L=4.6,seed=5,loc=Vector((-0.4,0.2,h(0,0)+2.7)),floor=True,sc=0.85,span=1.0,thick=1.3); cam((1.6,-9.6,h(0,0)+2.0),(0.55,0,h(0,0)+1.75),50); light((-3,-5,h(0,0)+5),(0,0,h(0,0)+1.2),950,size=0.5); light((2,5,h(0,0)+4),(0,0,h(0,0)+1.5),380,(0.22,0.58,0.95),2); render(tag)
def young(tag,_): reset(); rock(); sponges(50,rmin=1.8); squid(L=2.6,seed=8,loc=Vector((0.1,0.4,h(0,0)+2.6)),sc=0.75,span=0.8,thick=1.1); cam((-1.2,-8.4,h(0,0)+1.2),(0,0,h(0,0)+1.75),46); light((-2,-4.5,h(0,0)+3.8),(0,0,h(0,0)+1.8),520,(0.9,0.97,1),0.5); light((2,5,h(0,0)+4),(0,0,h(0,0)+1.5),420,(0.22,0.58,0.95),2); render(tag)
def stick(tag,_):
    reset(); m=skin(); random.seed(3)
    for i in range(7):
        x=-1.5+i*0.5+random.uniform(-.1,.1); y=random.uniform(-0.3,1.6) if i!=3 else 0; ph=random.uniform(0,6)
        tube([(x+0.10*math.sin(j*0.7+ph),y,3-j*0.35) for j in range(19)],0.05,m,lambda u:1)
    r=mat("crus",(0.95,0.26,0.08),0.3,sss=0.5,bump=0.2,bscale=8,col2=(0.6,0.08,0.03),coat=0.6,fog=0.02); e=mat("ce",(0.01,0.01,0.01),0.05,bump=0,coat=1,fog=0)
    cx=0.16
    for j in range(16): q=j/15; blob((cx+0.10+0.34*q,-0.10,0.10-0.42*q*q+0.05*math.sin(q*3)),(0.135*(1-0.55*q),0.12*(1-0.5*q),0.12*(1-0.45*q)),r,j,0.06)
    blob((cx+0.02,-0.2,0.18),(0.03,)*3,e,1,0)
    for j in range(9): a=j/8; tube([(cx+0.1+0.3*a,-0.12,0.02-0.3*a),(cx+0.02+0.3*a,-0.24,-0.18-0.3*a),(cx-0.06+0.28*a,-0.16,-0.34-0.26*a)],0.010,r)
    for sx in (-1,1): tube([(cx,-0.12,0.2),(cx-0.25,-0.2+0.1*sx,0.55),(cx+0.1*sx,-0.2,0.95),(cx+0.55*sx,-0.1,1.15)],0.009,r)
    cam((0.5,-3.3,0.2),(0.12,0,0.02),50); light((-1.6,-2.2,1.2),(0.1,0,0),95,size=0.3); light((1,2.8,1),(0,0,0),90,(0.25,0.6,0.95),1); light((2,-1,-0.6),(0.2,0,0),30,(1,0.6,0.3),0.4); render(tag)
ALL=dict(heroa=(hero,'a'),herob=(hero,'b'),eye=(eye,0),elbow=(elbow,0),under=(under,0),full=(full,0),rov=(rov,0),rovo=(rovo,0),drag=(drag,0),young=(young,0),stick=(stick,0))
for n in (WANT or ALL): f,a=ALL[n]; f(n,a)
