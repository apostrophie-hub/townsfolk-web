"""Thursday: a drawn church hall at night with the pink runway down the aisle. It is nobody's real church.
PYTHONPATH=../lib python3 church.py OUT.exr WIDTH HEIGHT SAMPLES"""
import bpy,math,sys,random
from mathutils import Vector
OUT,W,H,SPP=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; col=sc.collection
def mat(n,c,rough=.5,emit=None,es=1,metal=0,coat=0):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if coat: b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.08
    if emit: b.inputs['Emission Color'].default_value=(*emit,1); b.inputs['Emission Strength'].default_value=es
    return m
def noise(m,scale,lo,hi,stretch=(1,1,1),bump=.0,rough=None):
    t=m.node_tree; b=t.nodes['Principled BSDF']; tc=t.nodes.new('ShaderNodeTexCoord'); mp=t.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=stretch; n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=6; r=t.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.3; r.color_ramp.elements[1].position=.72; r.color_ramp.elements[0].color=(*lo,1); r.color_ramp.elements[1].color=(*hi,1)
    t.links.new(tc.outputs['Object'],mp.inputs[0]); t.links.new(mp.outputs[0],n.inputs['Vector']); t.links.new(n.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],b.inputs['Base Color'])
    if bump: u=t.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value=bump; u.inputs['Distance'].default_value=.02; t.links.new(n.outputs[0],u.inputs['Height']); t.links.new(u.outputs[0],b.inputs['Normal'])
    return m
def mesh(n,v,f,m,uv=None,smooth=False):
    d=bpy.data.meshes.new(n); d.from_pydata(v,[],f); d.update(); o=bpy.data.objects.new(n,d); col.objects.link(o); d.materials.append(m)
    if uv: l=d.uv_layers.new(); [setattr(l.data[i],'uv',uv[i]) for i in range(len(uv))]
    return o
def box(x0,x1,y0,y1,z0,z1,m,bev=0):
    o=mesh('b',[(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m)
    if bev: k=o.modifiers.new('v','BEVEL'); k.width=bev; k.segments=3
    return o
def beam(a,b,w,h,m):
    a,b=Vector(a),Vector(b); d=(b-a); L=d.length; o=box(-w/2,w/2,0,L,-h/2,h/2,m,.02); o.location=a; o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Y','Z'); return o
wall=noise(mat('wall',(.2,.1,.2),.85),1.3,(.085,.030,.075),(.16,.060,.125),bump=.25)
wood=noise(mat('wood',(.1,.04,.02),.42,coat=.25),3.2,(.030,.010,.008),(.105,.036,.020),(1,.12,1),bump=.08)
pewm=noise(mat('pew',(.1,.04,.02),.30,coat=.5),4,(.050,.014,.010),(.150,.050,.024),(.15,1,1),bump=.05)
floor=noise(mat('floor',(.05,.02,.02),.22,coat=.4),2.5,(.022,.008,.010),(.060,.022,.020),(1,.08,1),bump=.05)
XW,Y0,Y1,ZW,ZR=7.4,-6,35,6.6,12.2; BAY=5.0; N=8
box(-XW,XW,Y0,Y1,-.2,0,floor)
def img(n,strength,name):
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); o=t.nodes.new('ShaderNodeOutputMaterial'); i=t.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load('/home/user/bl/work/'+n); e=t.nodes.new('ShaderNodeEmission'); e.inputs[1].default_value=strength; tr=t.nodes.new('ShaderNodeBsdfTransparent'); mx=t.nodes.new('ShaderNodeMixShader'); t.links.new(i.outputs[0],e.inputs[0]); t.links.new(i.outputs[1],mx.inputs[0]); t.links.new(tr.outputs[0],mx.inputs[1]); t.links.new(e.outputs[0],mx.inputs[2]); t.links.new(mx.outputs[0],o.inputs[0]); return m
sg=img('side.png',2.3,'sg'); fg=img('front.png',1.75,'fg')
# side walls: plain wall, with the windows set on deep stone frames
stone=noise(mat('stone',(.3,.2,.22),.8),3,(.17,.085,.11),(.30,.16,.17),bump=.2)
WW,WZ0,WZ1=1.75,1.75,6.0
def arch(w,z0,z1,n=14):
    """outline of a pointed arch, left foot to right foot"""
    s=w*1.12; hh=math.sqrt(s*s-(s-w/2)**2); zt=z1-hh; P=[(-w/2,z0)]; a1=math.asin(hh/s)
    L=[(-w/2+s-s*math.cos(a1*i/n),zt+s*math.sin(a1*i/n)) for i in range(n+1)]; R=[(-x,z) for x,z in L[::-1][1:]]
    return P+L+R+[(w/2,z0)]
def frame(side,yc,w=WW,z0=WZ0,z1=WZ1,t=.22,dep=.34):
    A=arch(w,z0,z1); B=arch(w+2*t,z0-t,z1+t*1.35); n=len(A); X=XW*side; v=[]
    for P,dx in((A,0),(B,0),(A,dep),(B,dep)): v+=[(X-side*(dx+.01),yc+p,q) for p,q in P]
    f=[]
    for i in range(n):
        j=(i+1)%n; f+=[(2*n+i,2*n+j,3*n+j,3*n+i),(i,j,2*n+j,2*n+i),(n+i,n+j,3*n+j,3*n+i)]
    mesh('fr',v,f,stone)
for s in(-1,1):
    mesh('w',[(XW*s,Y0,0),(XW*s,Y1,0),(XW*s,Y1,ZW),(XW*s,Y0,ZW)],[(0,1,2,3)],wall); box(min(XW*s,XW*s-.16*s),max(XW*s,XW*s-.16*s),Y0,Y1,0,1.15,wood,.02)
    for i in range(N):
        y=1.2+i*BAY
        if y>Y1-1: break
        a,b=y-WW/2,y+WW/2; q=[(XW*s-.05*s,a,WZ0),(XW*s-.05*s,b,WZ0),(XW*s-.05*s,b,WZ1),(XW*s-.05*s,a,WZ1)]; mesh('g',q,[(0,1,2,3)],sg,[(0,0),(1,0),(1,1),(0,1)]); frame(s,y)
# far wall and the big window
mesh('e',[(-XW,Y1,0),(XW,Y1,0),(XW,Y1,ZW),(0,Y1,ZR),(-XW,Y1,ZW)],[(0,1,2,3,4)],wall)
FW,FZ0,FZ1=6.6,1.9,11.2; mesh('fg',[(-FW/2,Y1-.06,FZ0),(FW/2,Y1-.06,FZ0),(FW/2,Y1-.06,FZ1),(-FW/2,Y1-.06,FZ1)],[(0,1,2,3)],fg,[(0,0),(1,0),(1,1),(0,1)])
A=arch(FW,FZ0,FZ1,22); B=arch(FW+.7,FZ0-.35,FZ1+.45,22); n=len(A); v=[]
for P,dy in((A,0),(A,.5),(B,.5)): v+=[(p,Y1-.02-dy,q) for p,q in P]
mesh('ff',v,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[(n+i,n+(i+1)%n,2*n+(i+1)%n,2*n+i) for i in range(n)],stone)
# roof and trusses
for s in(-1,1): mesh('r',[(XW*s,Y0,ZW),(XW*s,Y1,ZW),(0,Y1,ZR),(0,Y0,ZR)],[(0,1,2,3)],wood)
for i in range(N+1):
    y=-1.3+i*BAY
    if y>Y1: break
    for s in(-1,1):
        beam((XW*s,y,ZW-.15),(0,y,ZR-.2),.30,.42,wood); beam((XW*s*.985,y,3.9),(XW*s*.985,y,ZW),.30,.36,wood); P=[(XW*s*(.06+.90*math.cos(k/14*math.pi/2)),y,4.1+5.75*math.sin(k/14*math.pi/2)) for k in range(15)]
        for a,b in zip(P,P[1:]): beam(a,b,.24,.26,wood)
    beam((-XW*.33,y,ZR-2.45),(XW*.33,y,ZR-2.45),.24,.3,wood); beam((0,y,ZR-2.45),(0,y,ZR-.3),.22,.22,wood)
for z,x in((8.4,4.9),(10.2,2.65)):
    for s in(-1,1): beam((x*s,Y0,z),(x*s,Y1,z),.18,.24,wood)
# pews, both sides of the aisle
def pew(x0,x1,y):
    box(x0,x1,y,y+.50,.44,.50,pewm,.02); o=box(x0,x1,-.035,.035,0,.62,pewm,.02); o.location=(0,y+.50,.46); o.rotation_euler=(-.16,0,0); r=box(x0,x1,-.06,.05,0,.05,pewm,.02); r.location=(0,y+.60,1.06)
    for x in(x0,x1): box(x-.045,x+.045,y-.04,y+.62,0,.70,pewm,.03); box(x-.05,x+.05,y+.42,y+.68,.0,1.13,pewm,.035)
random.seed(4); card=mat('card',(.95,.86,.72),.6,(1,.86,.68),.10); pinkc=mat('pinkc',(.9,.02,.25),.5,(1,.02,.25),.25)
for i in range(27):
    y=1.6+i*1.12
    if y>Y1-4: break
    for s in(-1,1):
        a,b=sorted((1.95*s,6.55*s)); pew(a,b,y)
        for k in range(6): x=a+.42+k*.76+random.uniform(-.05,.05); o=box(-.085,.085,-.12,.12,0,.012,card if (i+k)%4 else pinkc); o.location=(x,y+.24,.505); o.rotation_euler=(0,0,random.uniform(-.3,.3))
# the runway
RW=1.32; L=30.0; m=bpy.data.materials.new('run'); m.use_nodes=True; t=m.node_tree; b=t.nodes['Principled BSDF']; i=t.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load('/home/user/bl/work/run.png'); i.image.colorspace_settings.name='Non-Color'; x=t.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.inputs[6].default_value=(.80,.002,.150,1); x.inputs[7].default_value=(1,.86,.68,1); t.links.new(i.outputs[0],x.inputs[0]); t.links.new(x.outputs[2],b.inputs['Base Color']); t.links.new(x.outputs[2],b.inputs['Emission Color']); mr=t.nodes.new('ShaderNodeMapRange'); mr.inputs[3].default_value=.46; mr.inputs[4].default_value=.85; t.links.new(i.outputs[0],mr.inputs[0]); t.links.new(mr.outputs[0],b.inputs['Emission Strength']); b.inputs['Roughness'].default_value=.30; b.inputs['Specular IOR Level'].default_value=.35; b.inputs['Coat Weight'].default_value=.22; b.inputs['Coat Roughness'].default_value=.10
RY=-2.2; Z=.26; wd=2*RW
mesh('run',[(-RW,RY,Z),(RW,RY,Z),(RW,RY+wd*12.4,Z),(-RW,RY+wd*12.4,Z)],[(0,1,2,3)],m,[(0,0),(1,0),(1,12.4/L),(0,12.4/L)])
side=mat('sidep',(.55,.005,.09),.3,(.9,.01,.2),.25); [box(min(RW*s,RW*s-.03*s),max(RW*s,RW*s-.03*s),RY,RY+wd*12.4,0,Z-.004,side) for s in(-1,1)]
bulb=mat('bulb',(1,1,1),.3,(1,.66,.30),20); me=None
for k in range(48):
    y=RY+.3+k*.68
    for s in(-1,1):
        if me is None: bpy.ops.mesh.primitive_uv_sphere_add(radius=.052,segments=18,ring_count=10); o=bpy.context.object; o.data.materials.append(bulb); bpy.ops.object.shade_smooth(); me=o.data
        else: o=bpy.data.objects.new('bu',me); col.objects.link(o)
        o.location=((RW+.075)*s,y,Z+.03)
# hanging lamps in two rows
glow=mat('lamp',(1,.8,.5),.4,(1,.52,.18),30); brass=mat('brass',(.6,.32,.1),.3,metal=1)
for i in range(7):
    y=1.2+i*BAY-0+0
    for s in(-1,1):
        x=4.55*s; box(x-.008,x+.008,y-.008,y+.008,4.72,9,brass); bpy.ops.mesh.primitive_uv_sphere_add(radius=.17,location=(x,y,4.5),segments=24,ring_count=14); bpy.context.object.data.materials.append(glow); bpy.ops.object.shade_smooth(); bpy.ops.mesh.primitive_cone_add(radius1=.24,radius2=.05,depth=.2,location=(x,y,4.70)); bpy.context.object.data.materials.append(brass)
def point(loc,e,c,r=.2):
    l=bpy.data.lights.new('p','POINT'); l.energy=e; l.color=c; l.shadow_soft_size=r; o=bpy.data.objects.new('p',l); col.objects.link(o); o.location=loc; o.visible_camera=False; o.visible_glossy=False
for i in range(7): [point((4.55*s,1.2+i*BAY,5.05),150,(1,.55,.20)) for s in(-1,1)]
def spot(loc,to,e,c,size,blend=.5,r=.12):
    l=bpy.data.lights.new('s','SPOT'); l.energy=e; l.color=c; l.spot_size=size; l.spot_blend=blend; l.shadow_soft_size=r; o=bpy.data.objects.new('s',l); col.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
for i in range(6):
    y=3.7+i*BAY
    for s in(-1,1): spot((2.4*s,y,9.6),(-.3*s,y-2.4,.2),420,(1,.30,.46) if i%2 else (1,.42,.50),math.radians(26))
def shaft(a,b,r0,r1,c,e):
    a,b=Vector(a),Vector(b); d=b-a; bpy.ops.mesh.primitive_cone_add(radius1=r0,radius2=r1,depth=d.length,vertices=64,end_fill_type='NOTHING',location=(a+b)/2); o=bpy.context.object; o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y'); bpy.ops.object.shade_smooth(); m=bpy.data.materials.new('sh'); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); u=t.nodes.new('ShaderNodeOutputMaterial'); em=t.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value=(*c,1); tr=t.nodes.new('ShaderNodeBsdfTransparent'); ad=t.nodes.new('ShaderNodeAddShader'); lw=t.nodes.new('ShaderNodeLayerWeight'); iv=t.nodes.new('ShaderNodeMath'); iv.operation='SUBTRACT'; iv.inputs[0].default_value=1; pw=t.nodes.new('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=2.2; tc=t.nodes.new('ShaderNodeTexCoord'); sx=t.nodes.new('ShaderNodeSeparateXYZ'); mp=t.nodes.new('ShaderNodeMapRange'); mp.inputs[1].default_value=0; mp.inputs[2].default_value=1; mp.inputs[3].default_value=e; mp.inputs[4].default_value=0; ml=t.nodes.new('ShaderNodeMath'); ml.operation='MULTIPLY'
    t.links.new(lw.outputs['Facing'],iv.inputs[1]); t.links.new(iv.outputs[0],pw.inputs[0]); t.links.new(tc.outputs['Generated'],sx.inputs[0]); t.links.new(sx.outputs[2],mp.inputs[0]); t.links.new(pw.outputs[0],ml.inputs[0]); t.links.new(mp.outputs[0],ml.inputs[1]); t.links.new(ml.outputs[0],em.inputs[1]); t.links.new(em.outputs[0],ad.inputs[0]); t.links.new(tr.outputs[0],ad.inputs[1]); t.links.new(ad.outputs[0],u.inputs[0]); o.data.materials.append(m); o.visible_shadow=False; o.visible_diffuse=False; o.visible_glossy=False
for i in range(6):
    y=3.7+i*BAY
    for s in(-1,1): shaft((2.4*s,y,9.6),(-.3*s,y-2.4,.3),.06,1.45,(1,.30,.50) if i%2 else (1,.60,.34),.06)
spot((0,-3,8.8),(0,3.4,.2),520,(1,.62,.62),math.radians(34))
def area(loc,to,e,c,sx,sy):
    l=bpy.data.lights.new('a','AREA'); l.shape='RECTANGLE'; l.size=sx; l.size_y=sy; l.energy=e; l.color=c; o=bpy.data.objects.new('a',l); col.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False
area((0,Y1-1,6.5),(0,8,0),620,(1,.30,.42),6,8)
for i in range(0,7): [area((s*(XW-.45),1.2+i*BAY,4),(0,1.2+i*BAY,1.4),55,(1,.34,.40),1.5,3.6) for s in(-1,1)]
sc.world=bpy.data.worlds.new('w'); sc.world.use_nodes=True; sc.world.node_tree.nodes['Background'].inputs[0].default_value=(.05,.012,.06,1); sc.world.node_tree.nodes['Background'].inputs[1].default_value=.35
c=bpy.data.cameras.new('c'); c.lens=23; c.sensor_width=36; o=bpy.data.objects.new('c',c); col.objects.link(o); o.location=(0,-3.9,2.55); o.rotation_euler=(Vector((0,30,3.7))-Vector(o.location)).to_track_quat('-Z','Y').to_euler(); sc.camera=o
sc.render.engine='CYCLES'; y=sc.cycles; y.device='CPU'; y.samples=SPP; y.use_adaptive_sampling=True; y.adaptive_threshold=.02; y.use_denoising=True; y.max_bounces=6; y.diffuse_bounces=3; y.glossy_bounces=4; y.transparent_max_bounces=40; y.sample_clamp_indirect=4; y.caustics_reflective=False; y.caustics_refractive=False
sc.render.resolution_x=W; sc.render.resolution_y=H; sc.render.threads_mode='AUTO'; sc.view_settings.view_transform='Raw'; sc.render.image_settings.file_format='OPEN_EXR'; sc.render.image_settings.color_depth='16'; sc.render.filepath=OUT
bpy.ops.render.render(write_still=True)
import numpy as np
q=bpy.data.images.load(OUT); p=np.empty(len(q.pixels),np.float32); q.pixels.foreach_get(p); np.save(OUT.replace('.exr','.npy'),p.reshape(q.size[1],q.size[0],-1)[::-1,:,:3].astype(np.float16))
