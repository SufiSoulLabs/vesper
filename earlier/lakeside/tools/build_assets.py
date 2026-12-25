"""Builds the lakeside characters and props. Run with Blender's Python:
   python build_assets.py <KayKit gltf folder> <output folder>
Characters start from KayKit Adventurers by Kay Lousberg (CC0) and are reshaped here."""
import bpy, bmesh, math, sys, random
import numpy as np
from mathutils import Vector, Matrix, noise
SRC, OUT = sys.argv[-2:]
CLIPS = ['Idle','Walking_A','Sit_Floor_Down','Sit_Floor_Idle','Sit_Floor_StandUp','Sit_Chair_Idle']
lin = lambda c: tuple((v/12.92 if v <= .04045 else ((v+.055)/1.055)**2.4) for v in c)
def paint(me, fn):
    a = me.color_attributes.get('Col') or me.color_attributes.new('Col','FLOAT_COLOR','CORNER')
    for p in me.polygons:
        for li in p.loop_indices: a.data[li].color = (*fn(li, p), 1)
    me.color_attributes.active_color = a
def parts(bm):
    seen, out = set(), []
    for v in bm.verts:
        if v in seen: continue
        st, c = [v], []
        while st:
            q = st.pop()
            if q in seen: continue
            seen.add(q); c.append(q); st += [e.other_vert(q) for e in q.link_edges]
        out.append(c)
    return out
def mat(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = .82
    c = m.node_tree.nodes.new('ShaderNodeVertexColor'); c.layer_name = 'Col'; m.node_tree.links.new(c.outputs[0], b.inputs['Base Color']); return m
def export(path, clips=False):
    bpy.ops.export_scene.gltf(filepath=path, export_format='GLB', export_animations=clips, export_animation_mode='NLA_TRACKS' if clips else 'ACTIONS',
        export_vertex_color='ACTIVE', export_yup=True, export_optimize_animation_size=True, export_texcoords=False)

def character(src, out, cloth, hair=None, clips=False, head=.86, wanderer=False):
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=f'{SRC}/{src}.glb')
    arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE')
    img = next(i for i in bpy.data.images if i.size[0]); W, H = img.size; px = np.array(img.pixels[:]).reshape(H, W, 4)
    keep = []
    for o in list(bpy.data.objects):
        if o.type != 'MESH': continue
        if not o.name.startswith('Rogue_') or 'Cape' in o.name: bpy.data.objects.remove(o); continue
        keep.append(o); me = o.data; uv = me.uv_layers.active.data; ishead = 'Head' in o.name
        cols = []
        for l in me.loops:
            u = uv[l.index].uv; r, g, b = px[int(u.y % 1*H) % H, int(u.x % 1*W) % W, :3]
            if g > r*1.12 and g > b*1.05: k = .45+g*.95; c = tuple(min(1, v*k) for v in cloth)
            elif hair and ishead and r < .78 and r > b*1.5: c = tuple(v*(.55+r*.65) for v in hair)
            else: c = (r, g, b)
            cols.append(lin(c))
        paint(me, lambda li, p: cols[li])
        bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
        for c in parts(bm):
            lo = Vector([min(v.co[i] for v in c) for i in range(3)]); hi = Vector([max(v.co[i] for v in c) for i in range(3)]); mid = (lo+hi)/2; d = hi-lo
            if 'Body' in o.name and d.x < .34: bmesh.ops.delete(bm, geom=c, context='VERTS'); continue
            if ishead and lo.z > 1.6 and d.x < .3:     # brows: thinner, lifted at the inner end
                R = Matrix.Rotation(.34 if mid.x > 0 else -.34, 3, 'Y')
                for v in c: q = v.co-mid; q.z *= .62; v.co = mid+R@q+Vector((0, 0, .035))
            elif ishead and len(c) == 42:              # eyes: a little rounder
                for v in c: v.co = mid+(v.co-mid)*1.12
            elif ishead and len(c) == 33:              # nose: smaller
                for v in c: v.co = mid+(v.co-mid)*.8+Vector((0, .03, 0))
        if ishead:
            for v in bm.verts: v.co = Vector((0, 0, 1.18))+(v.co-Vector((0, 0, 1.18)))*head
        bm.to_mesh(me); bm.free()
        if me.has_custom_normals:
            bpy.context.view_layer.objects.active = o; bpy.ops.mesh.customdata_custom_splitnormals_clear()
        for p in me.polygons: p.use_smooth = True
        s = o.modifiers.new('s', 'SUBSURF'); s.levels = 1; bpy.context.view_layer.objects.active = o
        o.modifiers.move(len(o.modifiers)-1, 0); bpy.ops.object.modifier_apply(modifier='s')
    # cloak bones, driven by the game
    bpy.context.view_layer.objects.active = arm; bpy.ops.object.mode_set(mode='EDIT'); eb = arm.data.edit_bones
    for n, par, a, b in [('cloak1', 'chest', 1.05, .66), ('cloak2', 'cloak1', .66, .2)]:
        e = eb.new(n); e.head = (0, .34, a); e.tail = (0, .4, b); e.parent = eb[par]
    bpy.ops.object.mode_set(mode='OBJECT')
    def cloth_mesh(name, rows, cols, fn, wfn, shade):
        V = [fn(i/(rows-1), j/(cols-1)) for i in range(rows) for j in range(cols)]
        F = [(i*cols+j, i*cols+j+1, (i+1)*cols+j+1, (i+1)*cols+j) for i in range(rows-1) for j in range(cols-1)]
        me = bpy.data.meshes.new(name); me.from_pydata(V, [], F); o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o)
        paint(me, lambda li, p: lin(tuple(min(1, v*shade(me.loops[li].vertex_index//cols/(rows-1), me.loops[li].vertex_index % cols/(cols-1))) for v in cloth)))
        for n in ('chest', 'hips', 'cloak1', 'cloak2'): o.vertex_groups.new(name=n)
        for k in range(len(V)):
            for n, w in wfn(k//cols/(rows-1)).items():
                if w > 0: o.vertex_groups[n].add([k], w, 'REPLACE')
        s = o.modifiers.new('sol', 'SOLIDIFY'); s.thickness = .025; bpy.context.view_layer.objects.active = o; bpy.ops.object.modifier_apply(modifier='sol')
        for p in me.polygons: p.use_smooth = True
        o.parent = arm; o.modifiers.new('a', 'ARMATURE').object = arm; keep.append(o)
    def cloak(u, v):
        th = (v-.5)*2*math.radians(72+22*u); r = .36+.2*min(1, u*2.2)+.1*u+.035*u*math.sin(th*8.5+u); z = 1.14-u*(.98 if wanderer else .78)+.03*u*math.sin(th*5)
        return (r*math.sin(th), r*math.cos(th)*.86-.02, z)
    def cw(u):
        a = max(0, 1-u*3.2); b = max(0, 1-abs(u-.42)/.42); c = max(0, (u-.42)/.58); t = a+b+c; return {'chest': a/t, 'cloak1': b/t, 'cloak2': c/t}
    cloth_mesh('Cloak', 14, 40, cloak, cw, lambda u, v: .78-.22*u+.12*math.sin((v-.5)*21))
    def mantle(u, v):
        th = v*2*math.pi; r = .27+.32*u**.7+.02*u*math.sin(th*7); f = 1 if math.cos(th) > 0 else 1+.04*u
        return (r*math.sin(th)*1.02, r*math.cos(th)*.86*f, 1.21-.27*u**1.4-.05*u*max(0, -math.cos(th))**4)
    cloth_mesh('Mantle', 7, 49, mantle, lambda u: {'chest': 1}, lambda u, v: .95-.15*u+.08*math.sin(v*44))
    m = mat('cloth')
    # catch-lights in the eyes
    hd = next(o for o in keep if 'Head' in o.name); bm = bmesh.new()
    for x in (-.185, .225):
        bmesh.ops.create_icosphere(bm, subdivisions=1, radius=.02, matrix=Matrix.Translation(Vector((0, 0, 1.18))+(Vector((x, -.462, 1.645))-Vector((0, 0, 1.18)))*head))
    me = bpy.data.meshes.new('glint'); bm.to_mesh(me); bm.free(); g = bpy.data.objects.new('glint', me); bpy.context.collection.objects.link(g); paint(me, lambda li, p: (1, .95, .85))
    g.vertex_groups.new(name='head').add(range(len(me.vertices)), 1, 'REPLACE'); g.parent = arm; g.modifiers.new('a', 'ARMATURE').object = arm; keep.append(g)
    for o in keep: o.data.materials.clear(); o.data.materials.append(m)
    bpy.ops.object.select_all(action='DESELECT')
    for o in keep: o.select_set(True)
    bpy.context.view_layer.objects.active = hd; bpy.ops.object.join(); hd.name = 'Figure'
    for u in list(hd.data.uv_layers): hd.data.uv_layers.remove(u)
    hd.data.color_attributes.active_color = hd.data.color_attributes['Col']
    ad = arm.animation_data; ad.action = None
    for t in list(ad.nla_tracks):
        if not clips or t.name not in CLIPS: ad.nla_tracks.remove(t)
    for a in list(bpy.data.actions):
        if not clips or a.name not in CLIPS: bpy.data.actions.remove(a)
    for b in arm.pose.bones: b.matrix_basis = Matrix()
    export(f'{OUT}/{out}.glb', clips); print(out, len(hd.data.vertices), 'verts')

# ---------------- props
def fresh(): bpy.ops.wm.read_factory_settings(use_empty=True); random.seed(4)
def add(name, V, F, col, smooth=False):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in V], [], F); o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o)
    paint(me, lambda li, p: lin(col(me.vertices[me.loops[li].vertex_index].co, p) if callable(col) else col))
    for p in me.polygons: p.use_smooth = smooth
    return o
def box(c, s, col, rot=0, tilt=0, seg=1):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    if seg > 1: bmesh.ops.subdivide_edges(bm, edges=bm.edges, cuts=seg, use_grid_fill=True)
    M = Matrix.Translation(c)@Matrix.Rotation(rot, 4, 'Z')@Matrix.Rotation(tilt, 4, 'X')@Matrix.Diagonal((*s, 1))
    V = [M@v.co for v in bm.verts]; bm.verts.index_update(); F = [[v.index for v in f.verts] for f in bm.faces]; bm.free()
    k = random.uniform(.8, 1.15); return add('b', V, F, (lambda co, p: tuple(min(1, v*k*(.9+.2*noise.noise(co*3))) for v in col)))
def tube(pts, r, col, n=8):
    V, F = [], []
    for i, p in enumerate(pts):
        d = (Vector(pts[min(i+1, len(pts)-1)])-Vector(pts[max(i-1, 0)])).normalized(); a = d.cross(Vector((0, 0, 1)) if abs(d.z) < .9 else Vector((1, 0, 0))).normalized(); b = d.cross(a)
        rr = r(i/(len(pts)-1)) if callable(r) else r
        V += [Vector(p)+(a*math.cos(t)+b*math.sin(t))*rr for t in (2*math.pi*k/n for k in range(n))]
    for i in range(len(pts)-1): F += [(i*n+k, i*n+(k+1) % n, (i+1)*n+(k+1) % n, (i+1)*n+k) for k in range(n)]
    F += [tuple(range(n))[::-1], tuple(range((len(pts)-1)*n, len(pts)*n))]; return add('t', V, F, col, True)
def finish(path, ao=True):
    ob = [o for o in bpy.data.objects if o.type == 'MESH']; m = mat('prop'); bpy.ops.object.select_all(action='DESELECT')
    for o in ob: o.data.materials.append(m); o.select_set(True)
    bpy.context.view_layer.objects.active = ob[0]; bpy.ops.object.join(); o = bpy.context.object; me = o.data
    if ao:
        a = me.color_attributes.new('AO', 'FLOAT_COLOR', 'CORNER'); me.color_attributes.active_color = a; sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.samples = 48
        sc.render.bake.target = 'VERTEX_COLORS'; bpy.ops.object.bake(type='AO')
        a, c = me.color_attributes['AO'], me.color_attributes['Col']
        for x, y in zip(a.data, c.data): k = .22+.78*x.color[0]**1.3; y.color = (y.color[0]*k, y.color[1]*k, y.color[2]*k, 1)
        me.color_attributes.remove(me.color_attributes['AO']); me.color_attributes.active_color = me.color_attributes['Col']
    export(path); print(path, len(me.vertices), 'verts')
WOOD, DARK = (.36, .25, .18), (.2, .14, .11)
def boat():
    fresh(); L = 2.05; N = 44; S = 6
    def hull(x, t, side):   # t: keel 0 .. rail 1
        k = abs(x)/L; w = .74*(1-k**2.5); top = .5+.42*k**2.4; bot = -.2+.5*k**3.2
        return Vector((x*(1+.05*t), side*w*(math.sin(t*math.pi/2)**.75), bot+(top-bot)*t**1.25))
    def red(co, p):         # red paint, with the old blue showing where it has worn
        n = noise.noise(co*3.1)+.5*noise.noise(co*9)
        if n > .3+co.z*.35: return (.2, .42, .6)
        if n < -.62: return WOOD
        k = .85+.25*noise.noise(co*6); return (.78*k, .2*k, .13*k)
    for side in (-1, 1):
        for s in range(S):
            V, F = [], []
            for i in range(N+1):
                x = -L+2*L*i/N
                for t, off in ((s/S, .028), ((s+1.12)/S, .0)):
                    v = hull(x, min(1, t), side); v.y += side*off; V += [v, v-Vector((0, side*.03, -.004))]
            for i in range(N): a, b = i*4, (i+1)*4; q = [(a, b, b+2, a+2), (a+1, a+3, b+3, b+1), (a, a+1, b+1, b), (a+2, b+2, b+3, a+3)]; F += q if side < 0 else [f[::-1] for f in q]
            add('s', V, F, lambda co, p: red(co, p) if (p.index % 4) != 1 else tuple(v*(.9+.3*noise.noise(co*5)) for v in WOOD), False)
        tube([hull(-L+2*L*i/30, 1, side)+Vector((0, side*.02, .015)) for i in range(31)], .035, (.62, .42, .29))
    for x in (-L, L): e = 1 if x > 0 else -1; tube([hull(x, t, 0)+Vector((e*.03, 0, 0)) for t in (0, .3, .6, .9, 1)]+[hull(x, 1, 0)+Vector((e*.05, 0, .16))], .05, (.5, .16, .11))
    for x in (-1, 0, 1): box(Vector((x, 0, .26)), (.34, 1.16-.2*abs(x), .05), (.5, .36, .25), seg=2)
    for y in (-.3, -.1, .1, .3): box(Vector((0, y, -.04)), (2.7, .17, .03), WOOD, seg=2)
    tube([(0, 0, -.05), (0, 0, 1.2), (.02, 0, 2.15)], lambda t: .05-.015*t, (.3, .2, .15)); tube([(0, 0, 2.08), (.2, 0, 2.2), (.42, 0, 2.14)], .02, DARK)
    for a in range(5): r = .16-.012*a; tube([(-1.5+math.cos(q)*r, .1+math.sin(q)*r, .0+a*.03) for q in (2*math.pi*i/20 for i in range(21))], .018, (.66, .56, .4), 6)
    tube([(-.9, -.62, .62), (.4, -.5, .56), (1.5, -.34, .72)], .022, (.55, .4, .28)); finish(OUT+'/boat.glb')
def jetty():
    fresh()
    for i in range(24): y = .4+i*.2; box(Vector((random.uniform(-.05, .05), y, .5+random.uniform(-.012, .012))), (1.3+random.uniform(-.1, .12), .175, .05), (.42, .33, .27), random.uniform(-.03, .03), 0, 3)
    for x in (-.45, .45): box(Vector((x, 2.7, .42)), (.1, 4.8, .1), DARK, 0, 0, 3)
    for y in (.7, 2.7, 4.9):
        for x in (-.66, .66): h = random.uniform(.75, 1.15); tube([(x, y, -1.4), (x+random.uniform(-.03, .03), y, .2), (x+random.uniform(-.05, .05), y, h)], lambda t: .085-.01*t, (.3, .22, .18), 9)
    tube([(.66, 4.9, .74), (.95, 4.75, .46), (1.25, 4.4, .5)], .02, (.66, .56, .4), 6); finish(OUT+'/jetty.glb')
def stones():
    fresh()
    for x, y, h, w, s in [(-3.6, .4, 5.2, .9, 1), (-1.5, -.3, 7.6, 1.05, 2), (1.1, .3, 8.4, 1.15, 3), (3.3, -.2, 5.8, .9, 4), (5.0, .8, 3.4, .8, 5)]:
        V, F, R, C = [], [], 26, 18
        for i in range(R+1):
            t = i/R; r = w*(1-.42*t**1.6)*math.sqrt(max(.0, 1-t**9))
            for j in range(C):
                a = 2*math.pi*j/C; v = Vector((x+math.cos(a)*r+t*t*.5*math.sin(s), y+math.sin(a)*r*.62, t*h-1)); n = noise.noise(v*.9+Vector((s*7, 0, 0)))*.28+noise.noise(v*2.6)*.1; V.append(v+Vector((math.cos(a), math.sin(a)*.6, 0))*n*r)
        for i in range(R): F += [(i*C+j, i*C+(j+1) % C, (i+1)*C+(j+1) % C, (i+1)*C+j) for j in range(C)]
        add('st', V, F, lambda co, p: tuple(v*(.85+.5*noise.noise(co*1.8)) for v in ((.36, .5, .49) if noise.noise(co*.8+Vector((3, 0, 0))) < .12+.03*co.z else (.34, .46, .33))), True)
    finish(OUT+'/stones.glb')
def mill():
    fresh(); P = (.62, .5, .42)
    box(Vector((0, 0, 1.6)), (4, 3.2, 3.6), P, seg=6); box(Vector((-2.7, .2, .9)), (1.8, 2.4, 2.2), P, seg=4)
    def roof(cx, w, d, z, h):
        for sgn in (-1, 1):
            n = 10; a = math.atan2(h, w/2); run = math.hypot(h, w/2)
            for i in range(n):
                t = (i+.5)/n; o = box(Vector((0, 0, 0)), (run/n*1.3, d+random.uniform(-.08, .08), .07), (.42, .17, .13), 0, 0, 4)
                o.data.transform(Matrix.Translation((cx+sgn*(w/2)*(1-t), 0, z+h*t+.05))@Matrix.Rotation(sgn*(a-.09), 4, 'Y'))
        V = [(cx-w/2+.15, -d/2+.2, z), (cx+w/2-.15, -d/2+.2, z), (cx, -d/2+.2, z+h-.1), (cx-w/2+.15, d/2-.2, z), (cx+w/2-.15, d/2-.2, z), (cx, d/2-.2, z+h-.1)]; add('g', V, [(0, 1, 2), (4, 3, 5)], P)
    roof(0, 4.9, 3.8, 3.35, 2.5); roof(-2.7, 2.5, 2.9, 1.95, 1.2)
    for x in (-1.98, -.66, .66, 1.98): box(Vector((x, -1.63, 1.6)), (.14, .1, 3.6), DARK, seg=2)
    for z in (.4, 1.8, 3.3): box(Vector((0, -1.63, z)), (4, .1, .14), DARK, seg=2)
    box(Vector((1.3, 0, 5)), (.55, .55, 2), (.4, .33, .3), seg=2); box(Vector((0, -1.67, .75)), (.85, .08, 1.7), (.24, .15, .11), seg=2); finish(OUT+'/mill.glb')
    fresh(); R = 1.75
    for y in (-.32, .32): tube([(math.cos(a)*R, y, math.sin(a)*R) for a in (2*math.pi*i/32 for i in range(33))], .075, (.33, .22, .16), 6)
    for i in range(16): a = 2*math.pi*i/16; o = box(Vector((0, 0, 0)), (.5, .7, .05), WOOD, seg=2); o.data.transform(Matrix.Rotation(a, 4, 'Y')@Matrix.Translation((R, 0, 0)))
    for i in range(8):
        a = 2*math.pi*i/8
        for y in (-.32, .32): tube([(0, y, 0), (math.cos(a)*R, y, math.sin(a)*R)], .045, WOOD, 6)
    tube([(0, -.6, 0), (0, .9, 0)], .13, DARK); finish(OUT+'/wheel.glb', False)
def lantern():
    fresh(); I = (.16, .12, .1)
    def ring(z0, z1, r0, r1): V = [(math.cos(a)*r, math.sin(a)*r, z) for r, z in ((r0, z0), (r1, z1)) for a in (2*math.pi*i/20 for i in range(20))]; add('c', V, [(i, (i+1) % 20, 20+(i+1) % 20, 20+i) for i in range(20)]+[tuple(range(20))[::-1], tuple(range(20, 40))], I)
    ring(-.42, -.39, .1, .105); ring(-.39, -.375, .105, .085); ring(-.175, -.155, .125, .12); ring(-.155, -.07, .12, .03); ring(-.07, -.045, .035, .02)
    for i in range(4): a = i*math.pi/2+.78; tube([(math.cos(a)*.088, math.sin(a)*.088, -.385), (math.cos(a)*.088, math.sin(a)*.088, -.165)], .007, I, 6)
    tube([(math.cos(a)*.04, 0, -.008+math.sin(a)*.04) for a in (2*math.pi*i/16 for i in range(17))], .007, I, 6); finish(OUT+'/lantern.glb', False)

if __name__ == '__main__':
    character('Rogue_Hooded', 'wanderer', (.93, .27, .17), clips=True, wanderer=True)
    character('Rogue', 'ansa', (.2, .55, .58), hair=(.42, .44, .47))
    character('Rogue', 'brill', (.9, .52, .3), hair=(.62, .3, .17))
    boat(); jetty(); stones(); mill(); lantern()
