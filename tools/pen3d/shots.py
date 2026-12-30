"""Renders of the pen for the site and the pack. Usage: shots.py <textures> <out> <shot> [args]
Textures: label.png, label-uk.png, scale.png, and for the box: front.png, side.png (see make.sh)."""
import sys,json;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from pen import *
TEX,OUT,SHOT=sys.argv[1:4];A=sys.argv[4:]
s=reset();MID=8.0975
def soft(k=1):
    """even studio light: a broad key from above-front, a low fill"""
    world(.72);area((8,-14,16),(8,0,0),14,900*k,sy=5);area((8,-22,3),(8,0,0),18,260*k,sy=6)
def flat(lang='en'):
    P=build(TEX if lang=='en' else TEX+'/uk');soft();return P
if SHOT in('top-en','top-uk'):          # upper half of the pen for the carton front: 81.3 x 19.2 mm
    flat(SHOT[-2:]);camera((12.13,-60,0),(12.13,0,0),ortho=8.13);render(f'{OUT}/{SHOT}.png',2160,510,40)
elif SHOT=='capped':                    # 170 x 28.5 mm at 16 px/mm
    flat();camera((MID,-60,0),(MID,0,0),ortho=17.0);render(f'{OUT}/capped.png',2720,456,40)
elif SHOT=='uncapped':
    P=flat()
    for o in P['cap'].children: o.hide_render=True
    camera((MID+.126,-60,0),(MID+.126,0,0),ortho=16.7375);render(f'{OUT}/uncapped.png',2678,456,40)
elif SHOT=='dial':                      # macro of the dose window, knob and button on a grey table
    build(TEX);world(.42,(.93,.96,1));area((4,-9,16),(13,0,0),7,900,sy=5);area((22,-16,5),(14,0,0),8,240,sy=5);s.render.film_transparent=False
    f=floor(-.955,400);f.is_shadow_catcher=False;f.data.materials.append(mat('table',(206,209,214),.55,bevel=0))
    camera((17.6,-16.5,6.6),(13.2,0,-.05),lens=72);render(f'{OUT}/dial.png',2016,1128,40)
elif SHOT=='anim':                      # frames of the pen coming apart; the page scrubs them by scroll
    P=flat();floor(-1.16);n,step,smp=int(A[0]),int(A[1]),int(A[2])
    G=.75;w=dict(cap=(0,6.0),holder=(.29,6.805),cartridge=(1.09,6.94),body=(6.14,16.195))
    x=0;end={}
    for k,(a,b) in w.items(): end[k]=x-a;x+=b-a+G
    W=x-G;mid=W/2
    for k in end: end[k]+=MID-mid
    json.dump({k:round(50+100*((end[k]+(w[k][0]+w[k][1])/2)-MID)/(W*1.035),2) for k in end},open(f'{OUT}/labels.json','w'))
    c=camera((MID,-62,5.5),(MID,0,-.12),lens=36/(W*1.035)*62.2);s.render.resolution_x,s.render.resolution_y=2206,416
    ease=lambda t:t*t*(3-2*t)
    # every part starts in turn from the cap end, all stop together; no part passes through another
    start=dict(cap=0,holder=.16,cartridge=.34,body=0)
    for i in range(0,61,step):
        if i%n!=int(A[3]): continue
        t=i/60
        for k in P: u=max(0,(t-start[k])/(1-start[k]));P[k].location.x=end[k]*ease(u)
        render(f'{OUT}/f{i+1:03d}.png',2206,416,smp)
elif SHOT=='studio':                    # carton (171 x 48.5 x 26) and the pen in front of it, glossy white table
    P=build(TEX);world(.60)
    def panel(name,pts,tex):
        m=mat(name,None,.5,tex=tex,bevel=0);return mesh(name,pts,[(0,1,2,3)],m,smooth=False,uvs=[(0,0),(1,0),(1,1),(0,1)])
    w,d,h=48.5,26,171;e=bpy.data.objects.new('box',None);bpy.context.collection.objects.link(e)
    white=mat('board',(250,250,250),.5,bevel=0)
    for o in (panel('front',[(0,0,0),(w,0,0),(w,0,h),(0,0,h)],TEX+'/front.png'),panel('side',[(w,0,0),(w,d,0),(w,d,h),(w,0,h)],TEX+'/side.png'),panel('top',[(0,0,h),(w,0,h),(w,d,h),(0,d,h)],TEX+'/top.png'),
        mesh('rest',[(0,0,0),(0,d,0),(0,d,h),(0,0,h),(w,d,0),(w,d,h),(w,0,0)],[(0,3,2,1),(1,2,5,4),(0,1,4,6)],white,smooth=False)): o.parent=e
    e.location=(-7.4,1.5,-.93);e.rotation_euler=(0,0,math.radians(-24))
    for k in P: P[k].location=(.4,-3.2,0)
    area((-9,-15,22),(3,0,4),16,1500,sy=8);area((14,-20,8),(4,0,3),14,330,sy=8)
    t=floor(-.93);camera((4.2,-64,10.5),(4.2,0,7.3),lens=36/37.5*64.1);render(f'{OUT}/studio.png',2400,1357,int(A[0]) if A else 96)
    # mirror image on the glossy table
    t.hide_render=True
    m=bpy.data.objects.new('mirror',None);bpy.context.collection.objects.link(m);m.location=(0,0,-.93)
    for o in list(P.values())+[e]:
        z=o.location.z;o.parent=m;o.location.z=z+.93
    m.scale=(1,1,-1);render(f'{OUT}/studio-mirror.png',2400,1357,32)
elif SHOT=='pose':                      # pose: name, w, h, pen rotation about Z, camera xyz, target xyz, lens
    name,w,h=A[0],int(A[1]),int(A[2]);v=[float(q) for q in A[3:]]
    P=build(TEX);world(.7);area((2,-12,18),(8,0,0),12,1100,sy=6);floor(-.95)
    camera(v[1:4],v[4:7],lens=v[7]);render(f'{OUT}/pose-{name}.png',w,h,64)
