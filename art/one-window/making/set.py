import bpy, sys, os, math, random, numpy as np
from mathutils import Vector, Matrix, noise
a=sys.argv; view,light,W,spp,out=a[1],a[2],int(a[3]),int(a[4]),a[5]; ONE=os.path.dirname(os.path.abspath(__file__))+'/'
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; col=sc.collection; random.seed(4)
def mat(name,base=(.5,.5,.5),rough=.6,metal=0,**k):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree.nodes; p=n['Principled BSDF']; p.inputs['Base Color'].default_value=(*base,1); p.inputs['Roughness'].default_value=rough; p.inputs['Metallic'].default_value=metal
    for q,v in k.items(): p.inputs[q.replace('_',' ')].default_value=v
    return m
def nodes(m): t=m.node_tree; return t.nodes,t.links,t.nodes['Principled BSDF']
def aged(m,c1,c2,scale=2.,bump=.25,fine=28.,stain=None,stretch=(1,1,1)):   # two tones worn into each other, a fine grain, damp near the water
    N,L,p=nodes(m); co=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=stretch; L.new(co.outputs['Object'],mp.inputs[0]); v=mp.outputs[0]
    n1=N.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=scale; n1.inputs['Detail'].default_value=9; n1.inputs['Roughness'].default_value=.66; L.new(v,n1.inputs['Vector'])
    r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.36; r.color_ramp.elements[1].position=.66; r.color_ramp.elements[0].color=(*c1,1); r.color_ramp.elements[1].color=(*c2,1); L.new(n1.outputs[0],r.inputs[0]); c=r.outputs[0]
    if stain:
        g=N.new('ShaderNodeNewGeometry'); s=N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'],s.inputs[0]); mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.0; mr.inputs[2].default_value=stain; mr.inputs[3].default_value=.95; mr.inputs[4].default_value=0
        ad=N.new('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; ad.inputs[1].default_value=-1.3; L.new(n1.outputs[0],ad.inputs[0]); 
        ad.inputs[2].default_value=.65; a2=N.new('ShaderNodeMath'); L.new(s.outputs[2],a2.inputs[0]); L.new(ad.outputs[0],a2.inputs[1]); L.new(a2.outputs[0],mr.inputs[0])
        mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; L.new(mr.outputs[0],mx.inputs[0]); L.new(c,mx.inputs[6]); mx.inputs[7].default_value=(.022,.030,.026,1); c=mx.outputs[2]
    L.new(c,p.inputs['Base Color']); n2=N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=fine; n2.inputs['Detail'].default_value=6; L.new(v,n2.inputs['Vector']); b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bump; b.inputs['Distance'].default_value=.02; L.new(n2.outputs[0],b.inputs['Height']); b2=N.new('ShaderNodeBump'); b2.inputs['Strength'].default_value=bump*1.4; b2.inputs['Distance'].default_value=.05; L.new(n1.outputs[0],b2.inputs['Height']); L.new(b.outputs[0],b2.inputs['Normal']); L.new(b2.outputs[0],p.inputs['Normal']); return m
WALL=aged(mat('wall',rough=.92),(.20,.085,.045),(.50,.27,.13),1.1,.35,24,stain=1.0); STONE=aged(mat('stone',rough=.85),(.16,.145,.13),(.42,.38,.33),3.,.4,30,stain=.8)
WOOD=aged(mat('wood',rough=.5),(.045,.020,.010),(.17,.075,.032),3.,.18,50,stretch=(1,1,.10)); PAINT=aged(mat('paint',rough=.62),(.05,.10,.095),(.11,.20,.18),5.,.25,40,stretch=(1,1,.2)); PLASTER=aged(mat('plaster',rough=.9),(.42,.21,.10),(.66,.38,.19),1.6,.12,20); FLOOR=aged(mat('floor',rough=.4),(.07,.03,.013),(.20,.09,.04),2.,.1,30,stretch=(.2,3,1))
BRASS=mat('brass',(.60,.36,.12),.28,1); PORC=mat('porc',(.80,.78,.72),.15); DARK=mat('dark',(.012,.013,.02),.12); CLOTH=aged(mat('cloth',rough=.95,Sheen_Weight=.5),(.30,.05,.045),(.44,.10,.07),14.,.4,90); LINEN=mat('linen',(.86,.76,.60),.9,Transmission_Weight=.0); PAGE=mat('page',(.84,.74,.55),.85)
def glass(name,wave=.0,scale=2.,tint=(1,1,1)):
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; N,L=t.nodes,t.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); g=N.new('ShaderNodeBsdfGlass'); g.inputs['IOR'].default_value=1.12 if wave else 1.4; g.inputs['Roughness'].default_value=.0; g.inputs['Color'].default_value=(*tint,1); tr=N.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=(*[.97*c for c in tint],1); lp=N.new('ShaderNodeLightPath'); mx=N.new('ShaderNodeMixShader'); 
    mm=N.new('ShaderNodeMath'); mm.operation='MAXIMUM'; L.new(lp.outputs['Is Shadow Ray'],mm.inputs[0]); L.new(lp.outputs['Is Diffuse Ray'],mm.inputs[1]); L.new(mm.outputs[0],mx.inputs[0]); L.new(g.outputs[0],mx.inputs[1]); L.new(tr.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],o.inputs[0])
    if wave: c=N.new('ShaderNodeTexCoord'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=1.; b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=1.; b.inputs['Distance'].default_value=wave; L.new(c.outputs['Object'],n.inputs['Vector']); L.new(n.outputs[0],b.inputs['Height']); L.new(b.outputs[0],g.inputs['Normal'])
    return m
PANE=glass('pane',.012,5.,(.97,.99,.96)); CHIM=glass('chim')
def obj(name,me,m,M=None): o=bpy.data.objects.new(name,me); col.objects.link(o); 
def mesh(v,f,m,smooth=False,M=None,bev=0,sub=0):
    me=bpy.data.meshes.new('m'); me.from_pydata([tuple(x) for x in v],[],f); me.materials.append(m); me.validate(); o=bpy.data.objects.new('o',me); col.objects.link(o)
    if M is not None: o.matrix_world=M
    if smooth: me.shade_smooth()
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=2
    if sub: b=o.modifiers.new('s','SUBSURF'); b.levels=b.render_levels=sub
    return o
def box(x0,x1,y0,y1,z0,z1,m,M,bev=.008): return mesh([(x,y,z) for x in (x0,x1) for y in (y0,y1) for z in (z0,z1)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,M=M,bev=bev)
def lathe(prof,m,M,n=40): 
    v=[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),z) for r,z in prof for i in range(n)]; f=[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(len(prof)-1) for i in range(n)]; return mesh(v,f,m,True,M)
# ---- the house: u along the wall, v into it, z up. Window centre at u=0
ang=math.radians(33); O=Vector((2.05,0,0)); H=Matrix.Translation(O)@Matrix.Rotation(-ang,4,'Z')      # local x = along wall to the right, local y = into the house
T=lambda x,y,z:H@Matrix.Translation((x,y,z))
w,z0,z1,LEFT,TOP=.86,.95,3.35,-2.5,9.
for q in ((LEFT,-w,0,TOP),(w,9,0,TOP),(-w,w,0,z0),(-w,w,z1,TOP)): box(q[0],q[1],0,.34,q[2],q[3],WALL,H,0)
box(LEFT,LEFT+.34,.34,9,0,TOP,WALL,H,0)
for k in range(24): L_=.52 if k%2 else .34; box(LEFT-.03,LEFT+L_,-.035,.30 if k%2 else .5,k*.39,.37+k*.39,STONE,H,.018)
box(LEFT-.12,9,-.12,.2,0,.34,STONE,H,.03); box(LEFT-.08,9,-.07,.2,4.62,4.80,STONE,H,.02); box(LEFT-.12,9,-.12,.2,4.78,4.86,STONE,H,.02)
box(-w-.20,-w,-.055,.2,z0-.02,z1+.02,STONE,H,.015); box(w,w+.20,-.055,.2,z0-.02,z1+.02,STONE,H,.015); box(-w-.28,w+.28,-.075,.2,z1,z1+.24,STONE,H,.02); box(-w-.32,w+.32,-.13,.2,z1+.24,z1+.32,STONE,H,.02); box(-w-.30,w+.30,-.20,.2,z0-.13,z0,STONE,H,.02)
def shutter(x,turn):
    M=H@Matrix.Translation((x,-.05,0))@Matrix.Rotation(turn,4,'Z'); d=1 if x>0 else -1; W_=.84*d; A,B=sorted((0,W_)); 
    box(A,B,-.02,.02,z0,z0+.09,PAINT,M); box(A,B,-.02,.02,z1-.09,z1,PAINT,M); box(A,A+.08,-.02,.02,z0,z1,PAINT,M); box(B-.08,B,-.02,.02,z0,z1,PAINT,M); box(A,B,-.02,.02,2.1,2.18,PAINT,M)
    for i in range(44):
        z=z0+.11+i*.0505
        if 2.06<z<2.2: continue
        box(A+.08,B-.08,-.018,.018,-.004,.004,PAINT,M@Matrix.Translation((0,0,z))@Matrix.Rotation(.6,4,'X'),0)
shutter(-w-.22,math.radians(16)); shutter(w+.22,math.radians(-9))
for (cx,cz) in ((-.05,6.3),(3.6,2.15),(3.6,6.3),(7.0,2.15)):                                      # the other windows: dark
    box(cx-.7,cx+.7,-.004,.02,cz-1.,cz+1.,DARK,H,0); 
    for e in ((cx-.86,cx-.7,cz-1.1,cz+1.1),(cx+.7,cx+.86,cz-1.1,cz+1.1),(cx-.92,cx+.92,cz+1.,cz+1.2),(cx-.92,cx+.92,cz-1.14,cz-1.)): box(e[0],e[1],-.06,.05,e[2],e[3],STONE,H,.015)
    for x in (cx-.7,cx-.02,cx+.65): box(x,x+.05,-.03,.02,cz-1.,cz+1.,PAINT,H,0)
    for z in (cz-.35,cz+.3): box(cx-.7,cx+.7,-.025,.02,z,z+.03,PAINT,H,0)
# sashes and old glass, each pane set a little differently
yy=.17
for s in (-1,1):
    A,B=sorted((s*.02,s*w)); box(A,B,yy-.03,yy+.03,z0,z0+.09,PAINT,H); box(A,B,yy-.03,yy+.03,z1-.08,z1,PAINT,H); box(A,A+.065,yy-.03,yy+.03,z0,z1,PAINT,H); box(B-.065,B,yy-.03,yy+.03,z0,z1,PAINT,H); zs=np.linspace(z0+.09,z1-.08,5); xs=np.linspace(A+.065,B-.065,3)
    for z in zs[1:-1]: box(A+.06,B-.06,yy-.018,yy+.018,z-.013,z+.013,PAINT,H,.004)
    box(xs[1]-.012,xs[1]+.012,yy-.018,yy+.018,z0+.08,z1-.07,PAINT,H,.004)
    for i in range(2):
        for k in range(4):
            g=[(-1,0,-1),(1,0,-1),(1,0,1),(-1,0,1)]; hx,hz=(xs[i+1]-xs[i])/2,(zs[k+1]-zs[k])/2; mesh([(x*hx,0,z*hz) for x,_,z in g],[(0,1,2,3)],PANE,M=T((xs[i]+xs[i+1])/2,yy,(zs[k]+zs[k+1])/2)@Matrix.Rotation(random.uniform(-.02,.02),4,'X')@Matrix.Rotation(random.uniform(-.02,.02),4,'Z'))
# ---- somebody's evening
RX0,RX1,RY,RZ0,RZ1=-1.7,1.7,3.3,.35,3.75
box(RX0,RX1,RY,RY+.05,RZ0,RZ1,PLASTER,H,0); box(RX0-.05,RX0,.34,RY,RZ0,RZ1,PLASTER,H,0); box(RX1,RX1+.05,.34,RY,RZ0,RZ1,PLASTER,H,0); box(RX0,RX1,.34,RY,RZ0-.05,RZ0,FLOOR,H,0); box(RX0,RX1,.34,RY,RZ1,RZ1+.05,PLASTER,H,0); box(RX0,RX1,RY-.03,RY,RZ0,1.25,WOOD,H,.01)
for x in np.linspace(RX0,RX1,12): box(x-.006,x+.006,RY-.045,RY,RZ0,1.22,WOOD,H,.002)
tz=1.16; box(-.75,.80,.62,1.42,tz-.045,tz,WOOD,H,.012)
for x,y in ((-.68,.7),(.72,.7),(-.68,1.35),(.72,1.35)): box(x-.03,x+.03,y-.03,y+.03,RZ0,tz-.04,WOOD,H,.008)
LP=(-.18,.98); M=T(LP[0],LP[1],tz); lathe([(0,0),(.085,0),(.088,.012),(.05,.03),(.022,.055),(.020,.09),(.06,.115),(.082,.16),(.075,.20),(.03,.222),(.034,.245),(.0,.246)],BRASS,M); lathe([(.034,.245),(.052,.30),(.050,.35),(.028,.42),(.026,.52)],CHIM,M)
fl=mat('flame'); fl.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.50,.14,1); fl.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=60. if light=='lamp' else 0; lathe([(0,.255),(.012,.27),(.016,.292),(.009,.325),(0,.352)],fl,M,16)
for x,y in ((.22,.86),(.50,1.12)): M=T(x,y,tz); lathe([(0,.004),(.075,.006),(.082,.014),(.03,.012),(.028,.02),(.045,.05),(.052,.088),(.049,.088),(.040,.05),(.0,.022)],PORC,M)
for s in (-1,1): mesh([(s*.002,-.11,.02),(s*.06,-.11,.034),(s*.16,-.11,.018),(s*.16,.11,.018),(s*.06,.11,.034),(s*.002,.11,.02)],[(0,1,4,5),(1,2,3,4)],PAGE,True,T(-.52,.86,tz)@Matrix.Rotation(.35,4,'Z'))
def chair(M):
    for x in (-.2,.2):
        box(x-.018,x+.018,-.2,-.165,0,.46,WOOD,M,.006); box(x-.018,x+.018,.18,.215,0,1.02,WOOD,M,.006)
    box(-.23,.23,-.22,.22,.44,.475,WOOD,M,.01); 
    for z in (.66,.80,.95): box(-.2,.2,.185,.205,z,z+.05,WOOD,M,.006)
C=T(.38,1.75,RZ0)@Matrix.Rotation(.35,4,'Z')@Matrix.Scale(1.08,4); chair(C); chair(T(-1.05,1.15,RZ0)@Matrix.Rotation(1.9,4,'Z')@Matrix.Scale(1.08,4))
v=[];n=26                                                                                          # a shawl left over the chair
for i in range(n):
    for j in range(n):
        x=(i/(n-1)-.5)*.50; t=j/(n-1); d=(t-.42); y=.195+(.035 if d>0 else -.035)*min(1,abs(d)*14)+.018*math.sin(x*42+t*3)*abs(d)*2.2; z=1.045-abs(d)*(.85+.12*math.sin(x*9)); v.append((x+.05*d,y,z))
mesh(v,[(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j) for i in range(n-1) for j in range(n-1)],CLOTH,True,C,sub=1)
for sh in (1.95,2.42):                                                                             # shelves with a life on them
    box(.10,1.62,RY-.27,RY-.03,sh-.03,sh,WOOD,H,.006); x=.14
    while x<1.55:
        b=random.uniform(.022,.055); h=random.uniform(.18,.31)
        if random.random()<.13: x+=.09; continue
        c=random.choice([(.20,.035,.03),(.05,.10,.12),(.30,.18,.06),(.10,.12,.07),(.36,.29,.20),(.09,.045,.03)]); box(x,x+b,RY-.24,RY-.06,sh,sh+h,mat('b',c,.75),H,.004); x+=b+.003
box(-1.05,-.35,RY-.05,RY-.02,1.85,2.65,WOOD,H,.01); box(-.99,-.41,RY-.06,RY-.04,1.91,2.59,PAGE,H,0); mesh([(-.95,0,0),(-.80,0,.16),(-.72,0,.11),(-.60,0,.30),(-.45,0,0)],[(0,1,2,3,4)],mat('hill',(.10,.17,.22),.8),M=T(0,RY-.064,2.05))
v=[];n=40;m_=24                                                                                    # one curtain, drawn back
for j in range(m_):
    z=z1+.05-(j/(m_-1))*(2.45); pinch=.42+.58*abs((j/(m_-1))-.62)**.8*1.4
    for i in range(n): t=i/(n-1); v.append((w+.10-(t*.62)*pinch,.46+.030*math.sin(t*34),z))
CU=mat('curt',(.80,.62,.40),.95); CU.node_tree.nodes['Principled BSDF'].inputs['Subsurface Weight'].default_value=0
N_,L_,p_=nodes(CU); tl=N_.new('ShaderNodeBsdfTranslucent'); tl.inputs[0].default_value=(.85,.58,.32,1); ms=N_.new('ShaderNodeMixShader'); ms.inputs[0].default_value=.5; L_.new(p_.outputs[0],ms.inputs[1]); L_.new(tl.outputs[0],ms.inputs[2]); L_.new(ms.outputs[0],N_['Material Output'].inputs[0])
mesh(v,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(m_-1) for i in range(n-1)],CU,True,H)
# ---- him
import os.path, re, base64, gzip
if not os.path.exists(ONE+'vesper.glb'): open(ONE+'vesper.glb','wb').write(gzip.decompress(base64.b64decode(re.search(r'"([^"]{1000,})"',open(ONE+'../../../skyline/hero.js').read()).group(1))))   # Vesper, unpacked from the game
bpy.ops.import_scene.gltf(filepath=ONE+'vesper.glb'); arm=next(o for o in sc.objects if o.type=='ARMATURE'); body=[o for o in sc.objects if o.type=='MESH' and any(m.type=='ARMATURE' for m in o.modifiers)]
for o in list(sc.objects):
    if o.type=='MESH' and o.name.startswith('Icosphere'): bpy.data.objects.remove(o)
act=[x for x in bpy.data.actions if x.name.split('_')[0]==POSE] if (POSE:='idle') else []; arm.animation_data_create()
for t in list(arm.animation_data.nla_tracks): arm.animation_data.nla_tracks.remove(t)
arm.animation_data.action=act[0]; 
try: arm.animation_data.action_slot=act[0].slots[0]
except Exception as e: print(e)
sc.frame_set(1); bpy.context.view_layer.update(); pose={b.name:b.matrix_basis.copy() for b in arm.pose.bones}; arm.animation_data_clear()
for b in arm.pose.bones: b.matrix_basis=pose[b.name]
root=arm
while root.parent: root=root.parent
bpy.context.view_layer.update(); SC=1.0; face=Vector((1.75,1.35,0)).normalized(); at=Vector((-.30,-1.05,0))
def ends(): 
    d=bpy.context.evaluated_depsgraph_get(); return np.concatenate([np.array([o.evaluated_get(d).matrix_world@v.co for v in o.evaluated_get(d).data.vertices]) for o in body])
P=ends(); h=P[:,2].max()-P[:,2].min(); SC=1.88/h; print('height',h,'x',P[:,0].min(),P[:,0].max(),'y',P[:,1].min(),P[:,1].max())
root.matrix_world=Matrix.Translation(at)@Matrix.Rotation(math.atan2(face.y,face.x)+math.pi/2,4,'Z')@Matrix.Scale(SC,4)@root.matrix_world; bpy.context.view_layer.update(); P=ends(); root.matrix_world=Matrix.Translation((0,0,-P[:,2].min()-.005))@root.matrix_world; bpy.context.view_layer.update()
J=lambda n:arm.matrix_world@arm.pose.bones[n].head
def aim(bone,child,d):                                                                             # turn a bone so its child lies along d, in the world
    b=arm.pose.bones[bone]; A=arm.matrix_world.to_3x3().normalized(); cur=(J(child)-J(bone)).normalized(); q=cur.rotation_difference(d.normalized()); M=b.matrix.copy(); R=(A.inverted()@q.to_matrix()@A).to_4x4(); hd=M.translation.copy(); b.matrix=Matrix.Translation(hd)@R@Matrix.Translation(-hd)@M; bpy.context.view_layer.update()
up=Vector((0,0,1)); side=Vector((face.y,-face.x,0)); aim('R_Upperarm','R_Forearm',face*.80-up*.52+side*.20); aim('R_Forearm','R_Hand',face*.95+up*.26); aim('L_Upperarm','L_Forearm',-up+(-side)*.18-face*.05); aim('L_Forearm','L_Hand',-up+face*.14)
HAND=J('R_Hand')+face*.12+up*.04; SHO=J('R_Upperarm'); print('hand',HAND,'shoulder',SHO,'neck',J('Neck'))
for o in body:
    me=o.data; m=bpy.data.materials.new('him'); m.use_nodes=True; N,L,p=nodes(m); p.inputs['Roughness'].default_value=.58; p.inputs['Sheen Weight'].default_value=.15
    if 'face' in o.name: t=N.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(ONE+'../../../skyline/face.webp'); L.new(t.outputs[0],p.inputs['Base Color'])
    else: t=N.new('ShaderNodeVertexColor'); t.layer_name=me.color_attributes[0].name; L.new(t.outputs[0],p.inputs['Base Color'])
    if light=='mask': pass
    me.materials.clear(); me.materials.append(m); s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=1; me.shade_smooth()
v=[];n=48;m_=40; back=-face; A_,B_=J('L_Upperarm'),J('R_Upperarm'); 
for j in range(m_):
    t=j/(m_-1)
    for i in range(n):
        s=i/(n-1); q=A_.lerp(B_,.04+.80*s); wide=1+.42*t**1.2; mid=A_.lerp(B_,.44); q=mid+(q-mid)*wide; fold=(math.sin(s*31+1.2*math.sin(t*2))*.028+math.sin(s*13+.6)*.03)*(.25+t); arch=math.sin(s*math.pi)
        z=q.z+.085*(1-t*3 if t<.33 else 0)-t*1.36+.03*math.sin(s*5)*t; q=q+back*(.075+.10*arch+.10*t+.10*t*t+fold); v.append((q.x-.06*t*t,q.y,z))
CAPE=aged(mat('cape',rough=.85,Sheen_Weight=.6),(.30,.018,.016),(.42,.035,.022),5.,.1,120); cp=mesh(v,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(m_-1) for i in range(n-1)],CAPE,True,sub=1); so=cp.modifiers.new('t','SOLIDIFY'); so.thickness=.012
# ---- dusk
wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; N,L=wd.node_tree.nodes,wd.node_tree.links; bg=N['Background']; tc=N.new('ShaderNodeTexCoord'); sp=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'],sp.inputs[0]); r=N.new('ShaderNodeValToRGB'); e=r.color_ramp; e.interpolation='EASE'
lin=lambda h:tuple(((c/12.92) if c<=.04045 else ((c+.055)/1.055)**2.4) for c in (int(h[i:i+2],16)/255 for i in (0,2,4)))
for i,(p,c) in enumerate(((.0,'E9BE9C'),(.06,'C9929A'),(.17,'7E7796'),(.36,'425F86'),(.70,'1B2F52'))):
    q=e.elements[i] if i<2 else e.elements.new(p); q.position=p; q.color=(*lin(c),1)
nz=N.new('ShaderNodeTexNoise'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.3,1.3,9); L.new(tc.outputs['Generated'],mp.inputs[0]); L.new(mp.outputs[0],nz.inputs['Vector']); nz.inputs['Scale'].default_value=2.2; nz.inputs['Detail'].default_value=7; ab=N.new('ShaderNodeMath'); ab.operation='ABSOLUTE'; L.new(sp.outputs[2],ab.inputs[0]); mr=N.new('ShaderNodeMath'); mr.operation='MULTIPLY_ADD'; mr.inputs[1].default_value=.16; mr.inputs[2].default_value=-.08; L.new(nz.outputs[0],mr.inputs[0]); ad=N.new('ShaderNodeMath'); L.new(ab.outputs[0],ad.inputs[0]); L.new(mr.outputs[0],ad.inputs[1]); L.new(ad.outputs[0],r.inputs[0]); L.new(r.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.30 if light in('dusk','sky') else 0
if light=='dusk':
    for k,(y,hgt,c,sd) in enumerate(((900,150,'8A7E97',3.),(520,62,'5D6A88',9.),(300,20,'384A68',17.))):
        m=bpy.data.materials.new('hill'); m.use_nodes=True; T_=m.node_tree; T_.nodes.clear(); em=T_.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value=(*lin(c),1); em.inputs[1].default_value=.30; T_.links.new(em.outputs[0],T_.nodes.new('ShaderNodeOutputMaterial').inputs[0]); n=260; v=[]
        for i in range(n):
            x=(i/(n-1)-.5)*y*2.4; pk=math.exp(-((x+y*.23)/(y*.20))**2) if k==0 else .5+.5*noise.noise((x/y*3+sd,0,0)); h_=hgt*(pk*.95+.05)+hgt*.16*noise.fractal((x/y*9+sd,1,0),.8,2.1,6); v+=[(x,y,0),(x,y,max(0,h_))]
        mesh(v,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n-1)],m)
def lamp(p,e,c,size=.1,kind='POINT'): l=bpy.data.lights.new('l',kind); l.energy=e; l.color=c; l.shadow_soft_size=size; o=bpy.data.objects.new('l',l); o.location=p; o.visible_camera=False; o.visible_transmission=False; o.visible_glossy=False; col.objects.link(o); return o
if light=='lamp': lamp(H@Vector((LP[0],LP[1],tz+.31)),150,(1,.56,.22),.035); lamp(H@Vector((-.2,1.9,3.3)),26,(1,.52,.22),.35)
if light=='lamp':
    q=lamp(H@Vector((0,-.22,2.1)),34,(1,.55,.23),1.,'AREA'); q.data.shape='RECTANGLE'; q.data.size=1.5; q.data.size_y=2.1; q.rotation_euler=(H.to_3x3()@Vector((0,-1,-.12))).to_track_quat('-Z','Y').to_euler()
if light=='heart': lamp(HAND+face*.10+up*.03,7,(1,.60,.26),.03)
if light=='dusk': 
    s=lamp((0,0,0),.22,(.62,.74,1),.3,'SUN'); s.data.angle=.4; s.rotation_euler=(math.radians(52),0,math.radians(-52))
# ---- camera: level, so the mirror picture lines up
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); col.objects.link(co); sc.camera=co; CH=1.45; ZT,ZB,XC,D=5.15,-3.55,.72,11.; HV=ZT-ZB; ASP=1.25 if len(view)>1 else 1.75; HW=HV*ASP; cam.sensor_fit='HORIZONTAL'; cam.sensor_width=36; cam.lens=36*D/HW; mid=(ZT+ZB)/2; co.rotation_euler=(math.pi/2,0,0)
flip=view[0]=='B'; 
if view.endswith('w'): XC0=XC; ASP=.8; HW=2.2; HV=HW/ASP; cx=2.05; mid=2.12; cam.lens=36*D/HW; cam.shift_x=(cx-XC)/HW
if view.endswith('c'): XC0=XC; HW=2.4; HV=HW/ASP; cx=-.12; mid=1.33; cam.lens=36*D/HW; cam.shift_x=(cx-XC)/HW
co.location=(XC,-D,-CH if flip else CH); cam.shift_y=(((-mid) if flip else mid)-(-CH if flip else CH))/HW; cam.clip_end=3000
if light=='crack':                       # where he breaks: red is the crack, green how far it is from his hand
    blk=bpy.data.materials.new('k'); blk.use_nodes=True; blk.node_tree.nodes.clear(); e=blk.node_tree.nodes.new('ShaderNodeEmission'); e.inputs[1].default_value=0; blk.node_tree.links.new(e.outputs[0],blk.node_tree.nodes.new('ShaderNodeOutputMaterial').inputs[0])
    m=bpy.data.materials.new('cr'); m.use_nodes=True; t=m.node_tree; N,L=t.nodes,t.links; N.clear(); g=N.new('ShaderNodeNewGeometry'); wob=N.new('ShaderNodeTexNoise'); wob.inputs['Scale'].default_value=9; L.new(g.outputs['Position'],wob.inputs['Vector'])
    va=N.new('ShaderNodeVectorMath'); va.operation='MULTIPLY_ADD'; va.inputs[1].default_value=(.12,.12,.12); L.new(wob.outputs[1],va.inputs[0]); L.new(g.outputs['Position'],va.inputs[2]); vo=N.new('ShaderNodeTexVoronoi'); vo.feature='DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value=6.5; L.new(va.outputs[0],vo.inputs['Vector'])
    ds=N.new('ShaderNodeVectorMath'); ds.operation='DISTANCE'; ds.inputs[1].default_value=HAND; L.new(g.outputs['Position'],ds.inputs[0]); mr=N.new('ShaderNodeMapRange'); mr.interpolation_type='SMOOTHSTEP'; mr.inputs[1].default_value=.0; mr.inputs[2].default_value=-.012; mr.inputs[3].default_value=0; mr.inputs[4].default_value=1; 
    def dist(p):
        d=N.new('ShaderNodeVectorMath'); d.operation='DISTANCE'; d.inputs[1].default_value=p; L.new(g.outputs['Position'],d.inputs[0]); return d.outputs[1]
    def rng(x,a,b,c,d):
        q=N.new('ShaderNodeMapRange'); q.interpolation_type='SMOOTHSTEP'
        for i,v in enumerate((a,b,c,d)): q.inputs[i+1].default_value=v
        L.new(x,q.inputs[0]); return q.outputs[0]
    def mth(op,a,b):
        q=N.new('ShaderNodeMath'); q.operation=op
        for i,v in enumerate((a,b)):
            if isinstance(v,(int,float)): q.inputs[i].default_value=v
            else: L.new(v,q.inputs[i])
        return q.outputs[0]
    BK=Vector((-.24,-1.17,1.346)); EL=J('R_Forearm'); lim=mth('MAXIMUM',rng(dist(BK),.24,.36,1,0),mth('MAXIMUM',rng(dist(SHO),.12,.22,.9,0),rng(dist(EL),.14,.24,.7,0))); lim=mth('MULTIPLY',lim,rng(dist(J('Head')),.17,.24,0,1))
    wide=mth('ADD',mth('MULTIPLY',lim,.036),rng(dist(BK),.03,.17,.34,0)); L.new(mth('SUBTRACT',vo.outputs[0],wide),mr.inputs[0])
    cb=N.new('ShaderNodeCombineXYZ'); L.new(mr.outputs[0],cb.inputs[0]); L.new(ds.outputs[1],cb.inputs[1]); em=N.new('ShaderNodeEmission'); L.new(cb.outputs[0],em.inputs[0]); L.new(em.outputs[0],N.new('ShaderNodeOutputMaterial').inputs[0])
    for o in sc.objects:
        if o.type=='MESH': o.data.materials.clear(); o.data.materials.append(m if o in body else blk)
if light=='ink':                         # which way each surface faces, and whose it is: the lines come from where that changes
    for i,o in enumerate([o for o in sc.objects if o.type=='MESH']):
        m=bpy.data.materials.new('n'); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); g=t.nodes.new('ShaderNodeNewGeometry'); v=t.nodes.new('ShaderNodeVectorMath'); v.operation='MULTIPLY_ADD'; v.inputs[1].default_value=(.4,.4,.4); v.inputs[2].default_value=(.5,.5,.5); e=t.nodes.new('ShaderNodeEmission'); t.links.new(g.outputs['Normal'],v.inputs[0]); t.links.new(v.outputs[0],e.inputs[0]); t.links.new(e.outputs[0],t.nodes.new('ShaderNodeOutputMaterial').inputs[0])
        if any(x and x.name.startswith('pane') for x in o.data.materials): o.hide_render=True; continue
        o.data.materials.clear(); o.data.materials.append(m)
if light=='sky':
    for o in sc.objects: o.hide_render=o.type!='CAMERA'
sc.render.engine='CYCLES'; sc.cycles.samples=spp; sc.cycles.use_denoising=light not in('crack','ink'); sc.cycles.denoiser='OPENIMAGEDENOISE'; sc.cycles.max_bounces=7; sc.cycles.transparent_max_bounces=16; sc.cycles.sample_clamp_indirect=4; sc.cycles.caustics_refractive=False; sc.cycles.caustics_reflective=False
sc.render.resolution_x=W; sc.render.resolution_y=int(W/ASP); sc.render.film_transparent=light in('dusk','crack','ink'); sc.view_settings.view_transform='Raw'; sc.render.image_settings.file_format='OPEN_EXR'; sc.render.image_settings.color_mode='RGBA'; sc.render.image_settings.color_depth='16'; sc.render.filepath=out; sc.render.threads_mode='FIXED'; sc.render.threads=4
if __name__=='__main__': bpy.ops.render.render(write_still=True)
