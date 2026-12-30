"""3D model of the Yezret pen (Blender's bpy, Cycles). Lengths in mm from the manufacturer drawing of
2026-01-05; shape details, window position and colours from photos of the real pen (2026-12-30).
Axis = X, cap tip at x=0, dose knob at x=161.95; the dose window faces -Y (the camera), +Z is up.
1 Blender unit = 10 mm."""
import bpy,math,os
from mathutils import Vector
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.abspath(HERE+'/../..')
U=0.1;R=9.25
BLUE,GREY=(0x6c,0x9f,0xe0),(0xc4,0xc5,0xc5)
def lin(c): return tuple((v/255/12.92 if v/255<=.04045 else ((v/255+.055)/1.055)**2.4) for v in c)+(1,)
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=64;c.use_denoising=True;c.max_bounces=10;c.transmission_bounces=10;c.transparent_max_bounces=16
    s.render.use_persistent_data=True;s.render.film_transparent=True;s.view_settings.view_transform='Standard';s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA'
    return s
_m={}
def mat(name,color=None,rough=.42,tex=None,bevel=.02,metal=0,trans=0,ior=1.46,alpha=None):
    if name in bpy.data.materials: return bpy.data.materials[name]
    m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree;b=n.nodes['Principled BSDF']
    if color: b.inputs['Base Color'].default_value=lin(color)
    b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal;b.inputs['Transmission Weight'].default_value=trans;b.inputs['IOR'].default_value=ior
    if tex:
        t=n.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(tex);t.interpolation='Cubic';n.links.new(t.outputs['Color'],b.inputs['Base Color'])
    if bevel:
        v=n.nodes.new('ShaderNodeBevel');v.inputs['Radius'].default_value=bevel;v.samples=4;n.links.new(v.outputs['Normal'],b.inputs['Normal'])
    return m
def mesh(name,verts,faces,material,smooth=True,uvs=None):
    me=bpy.data.meshes.new(name);me.from_pydata([tuple(c*U for c in v) for v in verts],[],faces);me.validate();me.update()
    if uvs:
        l=me.uv_layers.new(name='uv')
        for p in me.polygons:
            for li,vi in zip(p.loop_indices,p.vertices): l.data[li].uv=uvs[vi]
    o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o);me.materials.append(material)
    if smooth:
        for p in me.polygons: p.use_smooth=True
        me.set_sharp_from_angle(angle=math.radians(32))
    return o
def revolve(name,prof,material,n=192,rad=None):
    """prof: closed list of (x,r); rad(x,r,a) may modulate the radius"""
    v=[];f=[];k=len(prof)
    for i in range(n):
        a=2*math.pi*i/n
        for x,r in prof:
            q=rad(x,r,a) if rad else r;v.append((x,-q*math.cos(a),q*math.sin(a)))
    for i in range(n):
        for j in range(k):
            a,b,c,d=i*k+j,i*k+(j+1)%k,((i+1)%n)*k+(j+1)%k,((i+1)%n)*k+j
            if prof[j][1]<1e-6 and prof[(j+1)%k][1]<1e-6: continue
            f.append((a,b,c,d))
    o=mesh(name,v,f,material)
    import bmesh
    bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(o.data);bm.free();return o
def arc(cx,cr,rad,a0,a1,n=8): return [(cx+rad*math.cos(math.radians(a0+(a1-a0)*i/n)),cr+rad*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
def wrap_solid(name,x0,x1,s0,s1,rc,r1,r2,material,n=48):
    """rounded rectangle (x along the pen, s = arc length up the front) thickened from r1 to r2 around the axis"""
    v=[];f=[];ss=[]
    for i in range(n+1):
        t=i/n;ss.append(s0+(s1-s0)*(1-math.cos(math.pi*t))/2)
    for s in ss:
        d=min(s-s0,s1-s);ins=rc-math.sqrt(max(0,rc*rc-(rc-d)**2)) if d<rc else 0;ins=min(ins,rc*.999)
        a=s/R
        for r in (r1,r2):
            for x in (x0+ins,x1-ins): v.append((x,-r*math.cos(a),r*math.sin(a)))
    for i in range(n):
        a=i*4;b=a+4
        f+=[(a,a+1,b+1,b),(a+2,b+2,b+3,a+3),(a,b,b+2,a+2),(a+1,a+3,b+3,b+1)]
    f+=[(0,2,3,1),(n*4,n*4+1,n*4+3,n*4+2)]
    o=mesh(name,v,f,material,smooth=False)
    import bmesh
    bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(o.data);bm.free();return o
def cut(o,cutters):
    for c in cutters:
        m=o.modifiers.new('b','BOOLEAN');m.object=c;m.operation='DIFFERENCE';m.solver='EXACT'
        bpy.context.view_layer.objects.active=o;bpy.ops.object.modifier_apply(modifier='b');bpy.data.objects.remove(c)
    for p in o.data.polygons: p.use_smooth=True
    o.data.set_sharp_from_angle(angle=math.radians(32))
def sheet(name,x0,x1,s0,s1,r,material,n=128):
    v=[];f=[];uv=[]
    for i in range(n+1):
        s=s0+(s1-s0)*i/n;a=s/R
        for k,x in enumerate((x0,x1)): v.append((x,-r*math.cos(a),r*math.sin(a)));uv.append((k,i/n))
    for i in range(n): f.append((2*i,2*i+1,2*i+3,2*i+2))
    return mesh(name,v,f,material,uvs=uv)
def group(name,objs):
    e=bpy.data.objects.new(name,None);bpy.context.collection.objects.link(e)
    for o in objs: o.parent=e
    return e
def build(tex,label=True):
    """returns the parts as empties that can be moved apart: cap, holder, cartridge, body"""
    blue=mat('blue',BLUE,.40);grey=mat('grey',GREY,.45);dark=mat('dark',(30,32,38),.5);scale=mat('scale',None,.45,tex=tex+'/scale.png',bevel=0)
    # --- cap 60 mm: closed rounded tip, open at the ring, small raised bar on the front
    prof=[(0,0)]+[(.0,3.0)]+[(0,R-2.3)]+arc(2.3,R-2.3,2.3,180,90)[1:]+[(60,R),(60,7.9),(3,7.9),(3,0)]
    cap=revolve('cap',prof,blue);bar=wrap_solid('bar',3.4,7.9,-.85,.85,.84,R-.3,R+.42,blue)
    ring_t=revolve('tipring',[(-.12,1.0),(-.12,1.5),(.3,1.5),(.3,1.0)],blue,64)
    CAP=group('CAP',[cap,bar,ring_t])
    # --- cartridge holder with its grey ring (60.0-61.4) and the tab that keys into the body
    h0=61.4-58.9
    ring=revolve('ring',[(60,7),(60,9.3),(61.4,9.3),(61.4,7)],grey);tab=wrap_solid('tab',60.05,63.0,-1.5,1.5,.5,8.2,9.42,grey)
    tube=revolve('tube',[(h0+7.4,5.0),(h0+7.4,5.6),(h0+9.1,6.8),(61.2,6.8),(61.2,6.0),(h0+10,6.0),(h0+9.4,5.0)],grey)
    rear=revolve('rear',[(61.0,5.95),(61.0,6.7),(68.05,6.7),(68.05,5.95)],grey)
    cut(tube,[wrap_solid('hw',h0+12.75,h0+51.75,-5.1,5.1,2.2,2,9,grey),])
    wall=mat('clear',(235,240,245),.03,trans=1,ior=1.05,bevel=0)
    thr=[]
    for i in range(9):
        x=h0+.4+i*.78;thr+=[(x,4.05),(x+.3,4.5),(x+.48,4.5),(x+.78,4.05)]
    thread=revolve('thread',[(h0+.1,2.6)]+thr+[(h0+7.6,4.1),(h0+7.6,2.6)],grey,96)
    HOLD=group('HOLDER',[ring,tab,tube,rear,thread])
    # --- 3 mL glass cartridge: crimp cap to the left, stopper to the right
    c0=h0+8.4
    glass=mat('glass',(250,253,255),.0,trans=1,ior=1.47,bevel=0);liquid=mat('liquid',(247,251,255),0,trans=1,ior=1.335,bevel=0);alu=mat('alu',(205,207,210),.32,metal=1);rub=mat('rubber',(62,66,74),.6)
    g=revolve('gl',[(c0+2.6,1.8),(c0+2.6,3.4),(c0+5.4,3.4),(c0+8.2,5.8),(c0+57.5,5.8),(c0+57.5,4.85),(c0+8.6,4.85),(c0+5.9,2.2)],glass)
    crimp=revolve('crimp',[(c0,0),(c0,3.4),(c0+.3,3.75),(c0+4.6,3.75),(c0+4.8,3.4),(c0+4.8,0)],alu)
    stop=revolve('stop',[(c0+42,0),(c0+42,3.8)]+arc(c0+43,3.8,1.0,180,90)[1:]+[(c0+44.2,4.8),(c0+44.6,4.45),(c0+45.4,4.45),(c0+45.8,4.8),(c0+46.9,4.8),(c0+47.3,4.45),(c0+48.1,4.45),(c0+48.5,4.8),(c0+50,4.8),(c0+50,0)],rub)
    liq=revolve('liq',[(c0+6.1,0),(c0+6.1,2.15),(c0+8.7,4.82),(c0+41.9,4.82),(c0+41.9,0)],liquid)
    CART=group('CARTRIDGE',[g,crimp,stop,liq])
    # --- body 77.6 mm, window frame, scale drum, pointer groove
    b0=61.4
    shell=revolve('shell',[(b0,7.9),(b0,R),(b0+77.45,R),(b0+77.45,7.9)],blue)
    cut(shell,[wrap_solid('fr',b0+51.2,b0+59.6,-5.5,5.5,1.7,R-.75,12,blue),wrap_solid('gr',b0+59.0,b0+66.7,-1.15,1.15,.35,R-.6,12,blue),
        wrap_solid('op',b0+52.7,b0+58.2,-3.9,3.9,.7,5,12,blue),wrap_solid('no',b0-1,b0+1.75,-1.65,1.65,.5,7,12,blue)])
    drum=sheet('drum',b0+52.2,b0+58.7,-6.5,6.5,7.85,scale)
    inner=revolve('inner',[(b0+.2,0),(b0+.2,7.7),(b0+77,7.7),(b0+77,0)],dark)
    parts=[shell,drum,inner]
    if label: parts.append(sheet('label',b0+2.6,b0+46.6,-26,26,R+.035,mat('label',None,.38,tex=tex+'/label.png',bevel=0),256))
    # --- knob: smooth collar, ribs, then the grey push button with rings on its end
    def ribs(x,r,a):
        if x<b0+82.3 or r<9.2: return r
        k=(a*40/(2*math.pi))%1;w=min(1,max(0,(abs(k-.5)-.17)/.10));t=min(1,(x-b0-82.3)/.5)
        return r-.55*t*(1-w)
    kp=[(b0+77.75,7.5),(b0+77.75,9.35),(b0+77.95,9.5),(b0+81.6,9.55),(b0+82.3,9.75),(b0+82.8,9.75),(b0+88,9.75),(b0+93.9,9.75)]+arc(b0+94.3,8.65,1.1,90,0)+[(b0+95.4,8.45),(b0+90,8.45),(b0+90,7.5)]
    knob=revolve('knob',kp,blue,40*20,rad=ribs)
    e=b0+100.55
    face=[(e,7.0-.3)]
    for rr in (5.3,3.8,2.4): face+=[(e,rr+.35),(e-.28,rr+.12),(e-.28,rr-.12),(e,rr-.35)]
    face+=[(e,1.25),(e-.45,.7),(e-.5,0)]
    btn=revolve('button',[(b0+90.5,0),(b0+90.5,8.25),(e-1.5,8.25)]+arc(e-1.55,6.7,1.55,90,0)[1:]+face[1:],grey)
    BODY=group('BODY',parts+[knob,btn])
    return dict(cap=CAP,holder=HOLD,cartridge=CART,body=BODY)
def area(loc,to,size,power,color=(1,1,1),sy=None):
    l=bpy.data.lights.new('a','AREA');l.energy=power;l.size=size;l.color=color
    if sy: l.shape='RECTANGLE';l.size_y=sy
    o=bpy.data.objects.new('a',l);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
def world(v,color=(1,1,1)):
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(*color,1);b.inputs[1].default_value=v
def camera(loc,to,lens=85,ortho=None,roll=0):
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);o.location=loc
    q=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y');o.rotation_euler=q.to_euler()
    if roll: o.rotation_euler.rotate_axis('Z',roll)
    if ortho: c.type='ORTHO';c.ortho_scale=ortho
    else: c.lens=lens
    bpy.context.scene.camera=o;return c
def floor(z,size=200):
    bpy.ops.mesh.primitive_plane_add(size=size,location=(8,0,z));o=bpy.context.object;o.is_shadow_catcher=True;return o
def render(path,w,h,samples=64):
    s=bpy.context.scene;s.render.resolution_x,s.render.resolution_y=w,h;s.cycles.samples=samples;s.render.filepath=path;bpy.ops.render.render(write_still=True)
