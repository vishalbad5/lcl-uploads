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
    s=bpy.context.scene; s.render.filepath=f"/home/claude/ep043/{'low' if LOW else 'pl'}_{n}.png"; t=time.time(); bpy.ops.render.render(write_still=True); print("PLATE",n,round(time.time()-t,1),flush=True)
OZ=h(0,0)+0.08
def base(sp=26): s=reset(); rock(); sponges(sp); return s
def hero(tag,which):
    base(); orb(); cam((0.5,-3.7,OZ+0.85),(0.02,0,OZ+0.18),45)
    if which=='a': light((-2.4,-2.6,OZ+2.4),(0,0,OZ),210,size=0.5)
    else: light((2.8,-2.2,OZ+1.6),(0,0,OZ),190,(1,0.72,0.42),0.4)
    light((0.5,3,OZ+2.5),(0,0,OZ+0.4),90,(0.25,0.6,0.9),1.0); render(tag)
def macro(tag,which):
    base(8); o=orb(); p=Vector((0,0,OZ))+HD*0.75; cam(p+HD*1.25+Vector((0.25,-0.1,0.12)),p,60,None)
    if which=='a': light(p+Vector((-1.4,-1.3,1.2)),p,45,size=0.25)
    else: light(p+Vector((1.5,-1.2,0.5)),p,45,(1,0.62,0.35),0.2)
    render(tag)
def top(tag,_): base(40); orb(); cam((-1.6,-2.2,OZ+3.3),(0,0,OZ),48); light((-1.2,-2.4,OZ+3.2),(0,0,OZ),330,size=0.5); light((3,2,OZ+2),(0,0,OZ),60,(0.25,0.6,0.9),1); render(tag)
def wide(tag,_): base(60); orb(); cam((1.2,-9.5,OZ+2.0),(0,0,OZ+0.9),50); light((-1.5,-4.5,OZ+5.5),(0,0,OZ),1500,spot=34,size=0.2); light((2,6,OZ+4),(0,0,OZ),250,(0.2,0.55,0.85),3); render(tag)
def rovb(cx,cy,cz):
    y=mat("y",(0.85,0.42,0.03),0.45,bump=0.05,fog=0.06,var=0.15); k=mat("k",(0.03,0.03,0.035),0.5,bump=0.05,fog=0.06); g=mat("g",(0.4,0.42,0.45),0.35,metal=0.9,bump=0.03,fog=0.06); w=mat("w",(1,0.95,0.85),0.3,emit=28,fog=0)
    box((cx,cy+0.6,cz+0.95),(2.5,2.6,0.7),y,bev=0.12); box((cx,cy+0.6,cz+0.1),(2.3,2.3,1.0),k,bev=0.03)
    for sx in (-1,1):
        tube([(cx+sx*1.2,cy-0.75,cz-0.6),(cx+sx*1.2,cy-0.75,cz+0.6),(cx+sx*1.2,cy-0.7,cz+0.9)],0.05,g); tube([(cx+sx*1.2,cy-0.75,cz-0.6),(cx+sx*1.2,cy,cz-0.6),(cx+sx*1.2,cy+1.9,cz-0.6)],0.06,g)
        for dz,dx in ((0.42,0.95),(0.1,0.98),(-0.28,0.8)):
            me=bpy.data.meshes.new("l"); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=24,v_segments=16,radius=0.10); bm.to_mesh(me); obj(me,w,(cx+sx*dx,cy-0.85,cz+dz)); o=blob((cx+sx*dx,cy-0.72,cz+dz),(0.15,0.15,0.15),g,1,0)
    blob((cx,cy-0.72,cz+0.2),(0.24,0.24,0.24),mat("lens",(0.02,0.04,0.06),0.05,bump=0,coat=1,fog=0.03),1,0)
    tube([(cx-0.6,cy-0.7,cz-0.45),(cx-0.8,cy-1.4,cz-0.2),(cx-0.45,cy-2.0,cz-0.7),(cx-0.25,cy-2.2,cz-1.0)],0.07,g)
def rov(tag,_):
    base(50); orb(loc=(0,0,None)); rovb(0.1,3.6,OZ+1.75); cam((0.7,-4.6,OZ+0.75),(0.1,1.0,OZ+1.0),42)
    light((-0.8,2.6,OZ+1.9),(0,0,OZ),260,size=0.25); light((1.0,2.6,OZ+1.9),(0,0,OZ),260,size=0.25); light((-3,-3.5,OZ+2.5),(0,0,OZ),70,(1,0.7,0.4),0.6); light((3,-1,OZ+5),(0,3.5,OZ+2),160,(0.3,0.6,0.9),2); render(tag)
def suck(tag,_):
    base(30); orb(); m=mat("hose",(0.10,0.10,0.11),0.35,bump=0.1,coat=0.3,fog=0.03); r=mat("ring",(0.9,0.35,0.04),0.4,bump=0.03,fog=0.03)
    P=[(0.12,-0.1,OZ+1.02),(0.2,-0.12,OZ+1.6),(0.7,0.1,OZ+2.6),(2.0,0.8,OZ+3.4)]; tube(P,0.36,m)
    for q,z in ((0.125,1.05),(0.16,1.38),(0.2,1.7)): 
        me=bpy.data.meshes.new("rg"); bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=False,segments=48,radius1=0.41,radius2=0.40,depth=0.09); bm.to_mesh(me); o=obj(me,r,(q,-0.1,OZ+z)); o.modifiers.new("s",'SOLIDIFY').thickness=0.04; o.rotation_euler=(0,0.12,0)
    cam((-0.9,-4.3,OZ+1.0),(0.15,0,OZ+0.75),50); light((-2.6,-2.4,OZ+2.4),(0,0,OZ+0.4),260,size=0.4); light((2.6,1.5,OZ+1.5),(0,0,OZ+0.6),140,(1,0.6,0.3),0.6); light((0.5,3,OZ+3),(0,0,OZ+0.8),90,(0.25,0.6,0.9),1); render(tag)
def lab(tag,_):
    reset(); t=mat("table",(0.05,0.06,0.07),0.25,bump=0.02,fog=0); box((0,0,-0.55),(14,14,0.2),t)
    orb(mat("gold2",(0.92,0.42,0.08),0.4,sss=0.4,bump=0.3,bscale=7,col2=(0.55,0.18,0.02),coat=0.3,fog=0),loc=(0,0,-0.22)); w=mat("steel",(0.6,0.62,0.65),0.25,metal=1,bump=0.02,fog=0)
    me=bpy.data.meshes.new("tray"); bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=96,radius1=1.35,radius2=1.35,depth=0.06); bm.to_mesh(me); obj(me,w,(0,0,-0.42),False)
    tube([(1.3*math.cos(a*0.1309),1.3*math.sin(a*0.1309),-0.3) for a in range(50)],0.05,w)
    tube([(0.9,-0.4,0.55),(1.6,-0.7,1.3),(2.6,-1.2,2.3)],0.045,w,lambda u:0.3+u)
    cam((-0.8,-3.9,2.0),(0.05,0,0.12),52); light((-2,-1,3.4),(0,0,0),190,(0.85,0.95,1),1.2); light((2.6,1.6,1.5),(0,0,0.2),110,(1,0.62,0.3),0.7); render(tag)
def anem(tag,_):
    base(30); random.seed(9); body=mat("an",(0.62,0.25,0.30),0.4,sss=0.5,bump=0.3,bscale=6,col2=(0.36,0.10,0.16),coat=0.4,fog=0.045); ten=mat("te",(0.85,0.52,0.50),0.35,sss=0.5,bump=0.1,bscale=5,col2=(0.62,0.24,0.28),coat=0.4,fog=0.045)
    blob((0,0,OZ+0.25),(0.72,0.72,0.75),body,3,0.12); blob((0,0,OZ+0.85),(0.85,0.85,0.25),body,5,0.1)
    for i in range(46):
        a=i*2.39996; ring=0.35+0.45*((i%3)/2); L_=random.uniform(2.6,4.6); up=random.uniform(0.5,1.7)*(1.25-ring*0.6); pts=[]; sw=random.uniform(-0.6,0.6)
        for j in range(9):
            u=j/8; aa=a+sw*u*u+0.2*math.sin(u*5+i); rr=ring+L_*u*0.85; x=rr*math.cos(aa); y=rr*math.sin(aa)*0.9; z=OZ+0.9+up*math.sin(u*2.6)*1.3-u*u*0.9+0.12*math.sin(u*8+i); z=max(z,h(x,y)+0.08) if u>0.3 else z; pts.append((x,y,z))
        tube(pts,0.075,ten,lambda u:1.05-0.78*u)
    cam((1.0,-9.3,OZ+2.9),(0,0,OZ+1.1),46); light((-3.5,-4.5,OZ+5),(0,0,OZ+0.8),950,size=0.8); light((4,2.5,OZ+2.5),(0,0,OZ+1),420,(1,0.55,0.25),1); light((0,6,OZ+4),(0,0,OZ+1),350,(0.25,0.6,0.9),2); render(tag)
def empty(tag,_): base(40); cam((0.5,-4.2,OZ+1.3),(0.02,0,OZ+0.2),46); light((-2.2,-2.6,OZ+2.8),(0,0,OZ),230,size=0.4); light((0.5,4,OZ+2.5),(0,0,OZ+0.4),110,(0.25,0.6,0.9),1); render(tag)
ALL=dict(heroa=(hero,'a'),herob=(hero,'b'),maca=(macro,'a'),macb=(macro,'b'),top=(top,0),wide=(wide,0),rov=(rov,0),suck=(suck,0),lab=(lab,0),anem=(anem,0),empty=(empty,0))
for n in (WANT or ALL): f,a=ALL[n]; f(n,a)
