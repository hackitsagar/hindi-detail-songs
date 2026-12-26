"""Miniature-world kit: procedural meshes, materials, dolls and props for Blender (bpy)."""
import bpy, bmesh, math, random
import numpy as np
from mathutils import Vector, Matrix
pi = math.pi
HAZE = dict(col=(0.4, 0.4, 0.5), start=8, end=60, amt=0.8)
MATS = {}

def hexc(h):
    h = h.lstrip('#'); c = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    return tuple(x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4 for x in c)
def smooth(a, b, x):
    x = min(1, max(0, (x-a)/(b-a))); return x*x*(3-2*x)
def lerp(a, b, t): return a+(b-a)*t

def reset(sky, haze, strength=1.0):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    MATS.clear(); HAZE.update(haze); HAZE['col'] = hexc(HAZE['col']) if isinstance(HAZE['col'], str) else HAZE['col']
    s = bpy.context.scene
    w = bpy.data.worlds.new('W'); s.world = w; w.use_nodes = True
    n, l = w.node_tree.nodes, w.node_tree.links; n.clear()
    tc = n.new('ShaderNodeTexCoord'); sep = n.new('ShaderNodeSeparateXYZ'); l.new(tc.outputs['Generated'], sep.inputs[0])
    mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (2, 2, 14); l.new(tc.outputs['Generated'], mp.inputs[0])
    nz = n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.6; nz.inputs['Detail'].default_value = 5; l.new(mp.outputs[0], nz.inputs['Vector'])
    ma = n.new('ShaderNodeMath'); ma.operation = 'MULTIPLY_ADD'; l.new(nz.outputs[0], ma.inputs[0]); ma.inputs[1].default_value = .16; ma.inputs[2].default_value = -.08
    ad = n.new('ShaderNodeMath'); l.new(ma.outputs[0], ad.inputs[0]); l.new(sep.outputs['Z'], ad.inputs[1])
    r = n.new('ShaderNodeValToRGB'); l.new(ad.outputs[0], r.inputs[0]); cr = r.color_ramp
    while len(cr.elements) < len(sky): cr.elements.new(.5)
    for e, (p, c) in zip(cr.elements, sky): e.position = p; e.color = (*hexc(c), 1)
    bg = n.new('ShaderNodeBackground'); bg.inputs[1].default_value = strength; l.new(r.outputs[0], bg.inputs[0])
    o = n.new('ShaderNodeOutputWorld'); l.new(bg.outputs[0], o.inputs[0])
    cam = bpy.data.objects.new('Cam', bpy.data.cameras.new('Cam')); s.collection.objects.link(cam); s.camera = cam
    cam.data.sensor_fit = 'VERTICAL'; cam.data.sensor_height = 36; cam.data.clip_start = .02; cam.data.clip_end = 400
    return cam, bg, cr

def aim(cam, loc, tgt, lens=50, focus=None, fstop=None, roll=0):
    cam.location = loc; d = Vector(tgt)-Vector(loc)
    cam.rotation_euler = (d.to_track_quat('-Z', 'Y').to_matrix() @ Matrix.Rotation(roll, 3, 'Z')).to_euler()
    cam.data.lens = lens
    if fstop:
        cam.data.dof.use_dof = True; cam.data.dof.focus_distance = focus; cam.data.dof.aperture_fstop = fstop

def mat(name, col, rough=.75, var=.22, scale=6, bump=.25, bscale=40, metal=0, emit=0, haze=True, col2=None, stretch=None, sheen=0, trans=0, spec=.35):
    """Principled surface with painted colour variation, bump, and aerial haze."""
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; MATS[name] = m
    n, l = m.node_tree.nodes, m.node_tree.links; n.clear()
    c = hexc(col) if isinstance(col, str) else col
    c2 = hexc(col2) if col2 else tuple(x*(1-2*var) for x in c)
    tc = n.new('ShaderNodeTexCoord'); vec = tc.outputs['Object']
    if stretch:
        mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = stretch; l.new(vec, mp.inputs[0]); vec = mp.outputs[0]
    nz = n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = scale; nz.inputs['Detail'].default_value = 5; nz.inputs['Roughness'].default_value = .65; l.new(vec, nz.inputs['Vector'])
    r = n.new('ShaderNodeValToRGB'); l.new(nz.outputs[0], r.inputs[0])
    r.color_ramp.elements[0].position = .32; r.color_ramp.elements[1].position = .62
    r.color_ramp.elements[0].color = (*c2, 1); r.color_ramp.elements[1].color = (*c, 1)
    p = n.new('ShaderNodeBsdfPrincipled'); l.new(r.outputs[0], p.inputs['Base Color'])
    p.inputs['Roughness'].default_value = rough; p.inputs['Metallic'].default_value = metal; p.inputs['Specular IOR Level'].default_value = spec
    if sheen: p.inputs['Sheen Weight'].default_value = sheen
    if emit: l.new(r.outputs[0], p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = emit
    if bump:
        nb = n.new('ShaderNodeTexNoise'); nb.inputs['Scale'].default_value = bscale; nb.inputs['Detail'].default_value = 3; l.new(vec, nb.inputs['Vector'])
        b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = bump; b.inputs['Distance'].default_value = .02; l.new(nb.outputs[0], b.inputs['Height']); l.new(b.outputs[0], p.inputs['Normal'])
    out = p.outputs[0]
    if trans:
        tr = n.new('ShaderNodeBsdfTranslucent'); l.new(r.outputs[0], tr.inputs[0]); mx = n.new('ShaderNodeMixShader'); mx.inputs[0].default_value = trans
        l.new(out, mx.inputs[1]); l.new(tr.outputs[0], mx.inputs[2]); out = mx.outputs[0]
    m['bsdf'] = p.name; m['ramp'] = r.name
    finish(m, out, haze); return m

def finish(m, out, haze=True):
    n, l = m.node_tree.nodes, m.node_tree.links
    o = n.new('ShaderNodeOutputMaterial')
    if haze:
        cd = n.new('ShaderNodeCameraData'); mr = n.new('ShaderNodeMapRange'); l.new(cd.outputs['View Distance'], mr.inputs[0])
        mr.inputs[1].default_value = HAZE['start']; mr.inputs[2].default_value = HAZE['end']; mr.inputs[4].default_value = HAZE['amt']
        e = n.new('ShaderNodeEmission'); e.name = 'HazeE'; e.inputs[0].default_value = (*HAZE['col'], 1)
        mx = n.new('ShaderNodeMixShader'); l.new(mr.outputs[0], mx.inputs[0]); l.new(out, mx.inputs[1]); l.new(e.outputs[0], mx.inputs[2]); out = mx.outputs[0]
    l.new(out, o.inputs[0])

def set_haze(col, k=1):
    for m in bpy.data.materials:
        e = m.node_tree.nodes.get('HazeE') if m.node_tree else None
        if e: e.inputs[0].default_value = (*col, 1); e.inputs[1].default_value = k

def glow(name, col, s, haze=False):
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; MATS[name] = m; n = m.node_tree.nodes; n.clear()
    e = n.new('ShaderNodeEmission'); e.name = 'E'; e.inputs[0].default_value = (*hexc(col), 1); e.inputs[1].default_value = s
    finish(m, e.outputs[0], haze); return m

def bead_glass(name='bead', tint='#dff0f0'):
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; MATS[name] = m; n, l = m.node_tree.nodes, m.node_tree.links; n.clear()
    lw = n.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .13
    t = n.new('ShaderNodeBsdfTransparent'); t.inputs[0].default_value = (*hexc(tint), 1)
    g = n.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value = .04; g.inputs[0].default_value = (1, .93, .84, 1)
    mx = n.new('ShaderNodeMixShader'); l.new(lw.outputs[0], mx.inputs[0]); l.new(t.outputs[0], mx.inputs[1]); l.new(g.outputs[0], mx.inputs[2])
    finish(m, mx.outputs[0], False); return m

# ---------- meshes ----------
def add(name, V, F, m=None, smoothf=True, parent=None, loc=(0,0,0), rot=(0,0,0), scale=1, mi=None):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(map(float, v)) for v in V], [], [tuple(map(int, f)) for f in F])
    for x in (m if isinstance(m, (list, tuple)) else [m]):
        if x: me.materials.append(x)
    if mi is not None: me.polygons.foreach_set('material_index', np.asarray(mi, dtype=np.int32))
    me.polygons.foreach_set('use_smooth', [smoothf]*len(me.polygons)); me.update()
    return inst(me, parent, loc, rot, scale, name)
def inst(me, parent=None, loc=(0,0,0), rot=(0,0,0), scale=1, name='o'):
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    o.location = loc; o.rotation_euler = rot; o.scale = (scale,)*3 if isinstance(scale, (int, float)) else scale
    if parent: o.parent = parent
    return o
def empty(loc=(0,0,0), rot=(0,0,0), scale=1, parent=None): return inst(None, parent, loc, rot, scale, 'e')

def grid_faces(nu, nv, closed=False, off=0):
    F = []
    for i in range(nu-1):
        for j in range(nv if closed else nv-1):
            a, b = i*nv+j, i*nv+(j+1) % nv; F.append((a+off, b+off, b+nv+off, a+nv+off))
    return F
def lathe_d(prof, seg=36, sx=1, sy=1, pleat=0, k=14):
    V = []; zs = [p[1] for p in prof]; z0, z1 = min(zs), max(zs)
    for r, z in prof:
        f = pleat*(1-(z-z0)/(z1-z0+1e-9))
        for j in range(seg):
            a = 2*pi*j/seg; rr = r*(1+f*math.sin(k*a)); V.append((rr*math.cos(a)*sx, rr*math.sin(a)*sy, z))
    F = grid_faces(len(prof), seg, True); n = len(prof)
    F += [tuple(range(seg))[::-1], tuple(range((n-1)*seg, n*seg))]; return V, F
def spline(P, n):
    P = np.array(P, float); Q = np.vstack([2*P[0]-P[1], P, 2*P[-1]-P[-2]]); out = []
    for u in np.linspace(0, len(P)-1-1e-6, n):
        i = int(u); t = u-i; a, b, c, d = Q[i:i+4]
        out.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return np.array(out)
def tube_v(P, R, seg=8):
    P = np.asarray(P, float); R = np.broadcast_to(np.asarray(R, float), (len(P),))
    T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]+1e-9
    N = np.zeros_like(P); u = np.array([0, 0, 1.]) if abs(T[0][2]) < .9 else np.array([1., 0, 0])
    for i in range(len(P)):
        u = u-T[i]*u.dot(T[i]); u /= np.linalg.norm(u)+1e-9; N[i] = u
    B = np.cross(T, N); a = np.linspace(0, 2*pi, seg, endpoint=False)
    return (P[:, None]+R[:, None, None]*(np.cos(a)[None, :, None]*N[:, None]+np.sin(a)[None, :, None]*B[:, None])).reshape(-1, 3)
def tube_d(P, R, seg=8):
    V = tube_v(P, R, seg); n = len(P); return V, grid_faces(n, seg, True)+[tuple(range(seg))[::-1], tuple(range((n-1)*seg, n*seg))]
def tube(P, R, m, seg=8, **k): return add('tube', *tube_d(P, R, seg), m, **k)
def ball_d(r=1, seg=20, c=(0,0,0)):
    r = (r,)*3 if isinstance(r, (int, float)) else r; V = []; n = seg//2+1
    for i in range(n):
        p = pi*(i+.0)/(n-1); p = min(max(p, .02), pi-.02)
        for j in range(seg):
            a = 2*pi*j/seg; V.append((c[0]+r[0]*math.sin(p)*math.cos(a), c[1]+r[1]*math.sin(p)*math.sin(a), c[2]-r[2]*math.cos(p)))
    return V, grid_faces(n, seg, True)
def ball(r, m, loc=(0,0,0), seg=20, **k): return add('ball', *ball_d(r, seg), m, loc=loc, **k)
def box(size, m, loc=(0,0,0), bevel=.02, **k):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    for v in bm.verts: v.co = Vector((v.co.x*size[0], v.co.y*size[1], v.co.z*size[2]))
    if bevel: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=min(bevel, min(size)*.45), segments=2, affect='EDGES')
    me = bpy.data.meshes.new('box'); bm.to_mesh(me); bm.free(); me.materials.append(m); return inst(me, loc=loc, **k)
def merge(parts):
    """parts: list of (V,F[,matindex]) -> V,F,mi"""
    V, F, M, o = [], [], [], 0
    for p in parts:
        v = np.asarray(p[0], float); V.append(v); F += [tuple(i+o for i in f) for f in p[1]]; M += [p[2] if len(p) > 2 else 0]*len(p[1]); o += len(v)
    return np.vstack(V), F, M
def xf(d, loc=(0,0,0), rot=(0,0,0), s=1):
    from mathutils import Euler
    R = np.array(Euler(rot).to_matrix()); return ((np.asarray(d[0], float)*np.array(s)) @ R.T+np.array(loc), d[1])+tuple(d[2:])
def box_d(sx, sy, sz, c=(0,0,0)):
    V = [(c[0]+x*sx/2, c[1]+y*sy/2, c[2]+z*sz/2) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
    return V, [(0,1,3,2), (4,6,7,5), (0,4,5,1), (2,3,7,6), (0,2,6,4), (1,5,7,3)]

def light(kind, loc, energy, col, size=.3, rot=None, tgt=None):
    d = bpy.data.lights.new('L', kind); d.energy = energy; d.color = hexc(col)
    if kind == 'SUN': d.angle = size
    elif kind == 'AREA': d.size = size
    else: d.shadow_soft_size = size
    o = bpy.data.objects.new('L', d); bpy.context.scene.collection.objects.link(o); o.location = loc
    if tgt is not None: o.rotation_euler = (Vector(tgt)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    return o

# ---------- shared materials ----------
def M(k):
    if k in MATS: return MATS[k]
    d = dict(
        paper=lambda: mat('paper', '#efe0c2', .85, .07, 3, .35, 60, trans=.12), paper2=lambda: mat('paper2', '#dcc49a', .85, .1, 3, .35, 60),
        paper3=lambda: mat('paper3', '#e3b9a8', .85, .08, 3, .35, 60), wood=lambda: mat('wood', '#8a5a36', .55, .3, 5, .4, 14, stretch=(1, 1, 9)),
        wood_x=lambda: mat('wood_x', '#7d4b2c', .42, .3, 3, .35, 12, stretch=(.6, 7, 7)), dark=lambda: mat('dark', '#4a2d20', .6, .25, 6, .4, 20),
        ink=lambda: mat('ink', '#2a3658', .4, .1, 5, 0), skin=lambda: mat('skin', '#b9794f', .6, .05, 5, .1, 60),
        hair=lambda: mat('hair', '#1d1414', .5, .2, 20, .6, 50), ivory=lambda: mat('ivory', '#eadfca', .9, .06, 8, .6, 90, sheen=.3),
        teal=lambda: mat('teal', '#2f6a70', .9, .12, 8, .7, 90, sheen=.3), rose=lambda: mat('rose', '#b8405a', .8, .12, 5, .5, 90, sheen=.4),
        gold=lambda: mat('gold', '#d9a441', .35, .12, 8, .2, 40, metal=.75), thread=lambda: mat('thread', '#c4202f', .7, .15, 30, .8, 70, sheen=.4),
        leaf=lambda: mat('leaf', '#5c7f45', .7, .2, 5, .2, 30, trans=.25), leaf2=lambda: mat('leaf2', '#38603f', .7, .2, 5, .2, 30, trans=.25),
        pink=lambda: mat('pink', '#e58aa0', .7, .08, 5, .15, 30, trans=.3), pink2=lambda: mat('pink2', '#f3bfc4', .7, .06, 5, .15, 30, trans=.3),
        mari=lambda: mat('mari', '#ec9a2c', .75, .14, 9, .2, 40, trans=.25), white=lambda: mat('white', '#f5ecdc', .7, .05, 5, .15, 30, trans=.3),
        violet=lambda: mat('violet', '#8a76b8', .7, .1, 5, .15, 30, trans=.3), red=lambda: mat('red', '#c9364a', .7, .14, 5, .2, 30, trans=.25),
        wall=lambda: mat('wall', '#dcc6a3', .9, .16, 4, .6, 25), wall2=lambda: mat('wall2', '#c99a83', .9, .16, 4, .6, 25), tile=lambda: mat('tile', '#a4533a', .8, .22, 7, .5, 25),
        win=lambda: glow('win', '#ffb75a', 5), stone=lambda: mat('stone', '#a89b8a', .85, .22, 3, .8, 14), grass=lambda: mat('grass', '#5d7a45', .9, .22, 2, .7, 25),
        copper=lambda: mat('copper', '#c0683f', .3, .2, 4, .25, 12, metal=.9))
    return d[k]()

# ---------- props ----------
def petal_ring(n, L, W, lift, z=0, curl=.25, off=0, seg=4):
    parts = []
    for i in range(n):
        a = 2*pi*i/n+off; V = []
        for u in np.linspace(0, 1, seg+1):
            w = W*math.sin(pi*min(1, .12+u*.86))**.75; r = L*u; h = z+lift*u-curl*L*u*u
            for v in (-1, 0, 1):
                x, y, zz = r, v*w, h+.18*W*abs(v)
                V.append((x*math.cos(a)-y*math.sin(a), x*math.sin(a)+y*math.cos(a), zz))
        parts.append((V, grid_faces(seg+1, 3)))
    v, f, _ = merge(parts); return v, f
def flower_mesh(kind, H=.7, rnd=random):
    b = rnd.uniform(-.12, .12); st = spline([(0,0,0), (b*.5, .03, H*.5), (b, 0, H)], 7); top = st[-1]
    parts = [(*tube_d(st, np.linspace(.018, .012, 7), 5), 0)]
    for s in (1, -1):
        lf = petal_ring(1, .26, .055, .13, 0, .5); parts.append((*xf(lf, st[2 if s > 0 else 3], (0, 0, pi/2*s+b*5)), 0))
    if kind == 'mari':
        for i in range(5): parts.append((*xf(petal_ring(11-i, .17-.027*i, .035, .05+.03*i, .015*i, .1, i*.4, 2), top), 1))
        c = 'mari'
    elif kind == 'rose':
        for i in range(4): parts.append((*xf(petal_ring(6, .17-.03*i, .12-.018*i, .06+.045*i, .012*i, .35-.12*i, i*.6, 4), top), 1))
        c = 'red'
    else:
        parts.append((*xf(petal_ring(6 if kind != 'daisy' else 11, .2, .075 if kind != 'daisy' else .035, .05, 0, .3), top), 1)); c = {'daisy': 'white', 'pink': 'pink', 'violet': 'violet'}[kind]
        parts.append((*xf(ball_d((.05, .05, .035), 10), top+np.array([0, 0, .015])), 2))
    v, f, mi = merge(parts); me = bpy.data.meshes.new('fl_'+kind); me.from_pydata([tuple(x) for x in v], [], f)
    for x in ('leaf', c, 'gold' if kind == 'x' else 'mari'): me.materials.append(M(x))
    me.polygons.foreach_set('material_index', np.array(mi, np.int32)); me.polygons.foreach_set('use_smooth', [True]*len(f)); return me

def leaves(centers, radii, count, size, m, seed=0, squash=.75, **k):
    count = int(count*2.3)
    r = np.random.default_rng(seed); C = np.array(centers, float); R = np.array(radii, float); idx = r.choice(len(C), count, p=R**2/np.sum(R**2))
    d = r.normal(size=(count, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; p = C[idx]+d*(R[idx]*r.uniform(.55, 1.05, count)**.5)[:, None]*np.array([1, 1, squash])
    n = d+r.normal(size=(count, 3))*.6; n /= np.linalg.norm(n, axis=1)[:, None]; t = np.cross(n, r.normal(size=(count, 3))); t /= np.linalg.norm(t, axis=1)[:, None]; b = np.cross(n, t)
    s = size*.62*r.uniform(.6, 1.3, count)[:, None]
    V = np.stack([p-t*s, p+b*s*.55+n*s*.15, p+t*s, p-b*s*.55+n*s*.15], 1).reshape(-1, 3)
    return add('leaves', V, np.arange(count*4).reshape(-1, 4), m, **k)
def tree(loc, H=3, mats=('leaf', 'leaf2'), seed=1, count=2600, size=.075, trunk='dark', spread=1, **k):
    e = empty(loc, **k); R = random.Random(seed); parts = []; cs = []; rs = []
    T = spline([(0,0,0), (.08*H, 0, .2*H), (-.03*H, .02*H, .42*H), (.02*H, 0, .62*H)], 14); parts.append(tube_d(T, np.linspace(.075*H, .035*H, 14)*np.r_[1.5, 1.15, np.ones(12)], 12))
    for i in range(9):
        s = T[R.randint(6, 13)]; a = i*2.4+R.random(); L = H*R.uniform(.22, .38)*spread; end = s+np.array([math.cos(a)*L, math.sin(a)*L, H*R.uniform(.08, .3)])
        parts.append(tube_d(spline([s, (s+end)/2+np.array([0, 0, .05*H]), end], 8), np.linspace(.026*H, .008*H, 8), 7)); cs.append(end); rs.append(H*R.uniform(.13, .2))
    cs.append(T[-1]+np.array([0, 0, .2*H])); rs.append(.22*H); v, f, _ = merge(parts); add('trunk', v, f, M(trunk), parent=e)
    for i, m in enumerate(mats): leaves(cs, rs, count//len(mats), size, M(m), seed*10+i, parent=e)
    return e

def house(loc=(0,0,0), rot=0, s=1, wall='wall', roof='tile', floors=2, win='win', parent=None, w=1.5, d=1.2):
    """Front faces -Y. Tiled gable roof, lit windows, door, steps, wooden balcony."""
    e = empty(loc, (0, 0, rot), s, parent); fh = .85; H = fh*floors
    v = [(-w/2,-d/2,0), (w/2,-d/2,0), (w/2,d/2,0), (-w/2,d/2,0), (-w/2,-d/2,H), (w/2,-d/2,H), (w/2,d/2,H), (-w/2,d/2,H), (0,-d/2,H+.55), (0,d/2,H+.55)]
    add('walls', v, [(0,1,5,8,4), (2,3,7,9,6), (1,2,6,5), (3,0,4,7)], M(wall), False, e)
    ang = math.atan2(.55, w/2); L = math.hypot(.55, w/2)+.16; parts = []
    for sd in (-1, 1):
        n = 15; dd = d+.34
        for i in range(n):
            y = -dd/2+dd*(i+.5)/n
            for j in range(5):
                a0 = L*(j/5); a1 = L*((j+1)/5)+.03
                P = [(sd*math.cos(ang)*a, y, H+.6-math.sin(ang)*a+dz) for a, dz in ((a0, 0), (a1, .025))]
                parts.append(tube_d(P, dd/n*.56, 6))
    parts.append(tube_d([(0, -d/2-.18, H+.62), (0, d/2+.18, H+.62)], .05, 8)); vv, f, _ = merge(parts); add('roof', vv, f, M(roof), parent=e)
    fr, gl = [], []
    def window(x, z, ww, hh, side=0):
        def tr(c, sz):
            c = list(c); return box_d(*sz, c) if not side else box_d(sz[1], sz[0], sz[2], (side*(w/2-(-d/2-c[1])), c[0], c[2]))
        y = -d/2; gl.append(tr((x, y-.005, z), (ww, .02, hh)))
        for q in (-1, 0, 1): fr.append(tr((x+q*ww/2, y-.02, z), (.035, .05, hh+.05)))
        for q in (-1, .25, 1): fr.append(tr((x, y-.02, z+q*hh/2), (ww+.05, .05, .035)))
        fr.append(tr((x, y-.06, z-hh/2-.03), (ww+.14, .13, .04))); fr.append(tr((x, y-.08, z+hh/2+.07), (ww+.2, .2, .035)))
    for fl in range(floors):
        z = fl*fh+.47
        for x in ((-.42, .42) if fl else (.4,)): window(x*w/1.5, z, .28, .4)
        for sd in (-1, 1): window(0, z, .3, .4, sd)
    fr.append(box_d(.36, .05, .64, (-.32, -d/2-.02, .32))); fr.append(box_d(.5, .22, .05, (-.32, -d/2-.1, .7)))
    for q in range(2): fr.append(box_d(.5+.1*q, .14, .07, (-.32, -d/2-.1-.12*q, .1-.06*q)))
    if floors > 1:
        z = fh+.03; fr.append(box_d(w*.94, .34, .05, (0, -d/2-.17, z)))
        for x in np.linspace(-w*.45, w*.45, 9): fr.append(box_d(.03, .03, .25, (x, -d/2-.32, z+.14)))
        fr.append(box_d(w*.94, .05, .04, (0, -d/2-.32, z+.27)))
    vv, f, _ = merge(fr); add('frames', vv, f, M('dark'), False, e); vv, f, _ = merge(gl); add('glass', vv, f, M(win), False, e)
    box((.18, .18, .5), M('wall2'), (w*.27, .15, H+.55), parent=e); return e

def scribble(W, n, seed=0, y0=0, dy=.42, r=.012, skip=None):
    """Abstract ink strokes suggesting handwriting (deliberately not letters)."""
    R = random.Random(seed); parts = []
    for i in range(n):
        x = -W/2+R.uniform(0, .3); y = y0+i*dy
        while x < W/2-.3:
            L = R.uniform(.25, .7); k = max(5, int(L*22)); ph = R.random()*6
            P = [(x+L*u, y+.07*math.sin(ph+u*L*34)*(.6+.4*math.sin(u*9+ph)), .012) for u in np.linspace(0, 1, k)]
            if not (skip and skip(x+L/2, y)): parts.append(tube_d(P, r, 4))
            x += L+.16
    v, f, _ = merge(parts); return v, f
def letter_stack(loc, n, w=1.6, d=1.1, seed=0, t=.07, tie=True, parent=None, jitter=.09):
    R = random.Random(seed); P = {0: [], 1: [], 2: []}
    for i in range(n):
        P[R.choice((0, 0, 1, 1, 2))].append(xf(box_d(w*R.uniform(.92, 1.03), d*R.uniform(.92, 1.03), t*.82), (R.uniform(-1, 1)*jitter, R.uniform(-1, 1)*jitter, (i+.5)*t), (R.uniform(-.02, .02), R.uniform(-.02, .02), R.uniform(-.09, .09))))
    e = empty(loc, parent=parent)
    for k, m in enumerate(('paper', 'paper2', 'paper3')):
        if P[k]: v, f, _ = merge(P[k]); add('stk', v, f, M(m), False, e)
    if tie:
        H = n*t+.02
        for ax in (0, 1):
            a, b = (w/2+.09, 0) if ax == 0 else (0, d/2+.09); a = a or 0
            Q = [(a, b, 0), (a, b, H), (0, 0, H+.02), (-a, -b, H), (-a, -b, 0)]; tube(np.array([np.array(Q[i])*(1-u)+np.array(Q[i+1])*u for i in range(4) for u in np.linspace(0, 1, 6)]), .022, M('thread'), 6, parent=e)
        for s in (-1, 1): tube(spline([(0, 0, H+.02), (s*.2, .1, H+.16), (s*.3, -.03, H+.06), (0, 0, H+.03)], 14), .022, M('thread'), 6, parent=e)
    return e
def envelope(parent=None, loc=(0,0,0), rot=(0,0,0), s=1):
    e = empty(loc, rot, s, parent); V = [(-.3,-.2,0), (.3,-.2,0), (.3,.2,0), (-.3,.2,0), (0,-.02,.018)]
    v, f = box_d(.6, .4, .018); add('env', v, f, M('paper'), False, e)
    add('flap', [(-.3,.2,.011), (.3,.2,.011), (0,-.03,.022), (-.3,.2,.013)], [(0,1,2)], M('paper2'), False, e)
    ball((.045, .045, .014), M('thread'), (0, -.02, .024), 12, parent=e); return e
def fold_letter(parent=None):
    """Open creased letter that can flap; returns (root, left wing, right wing)."""
    e = empty(parent=parent); w = []
    for s in (-1, 1):
        o = add('wing', [(0,-.2,0), (0,.2,0), (s*.15,.2,.015), (s*.15,-.2,.015), (s*.29,.2,0), (s*.29,-.2,0)], [(0,1,2,3), (3,2,4,5)], M('paper'), True, e); w.append(o)
    return e, w[0], w[1]

# ---------- dolls: face +Y, so a camera at -Y sees their backs ----------
def arm(e, sd, hand, m, skin, sleeve=1, bend=.1):
    a = np.array([sd*.19, 0, 1.29]); h = np.array(hand, float); mid = (a+h)/2+np.array([sd*bend, -.05, -.05]); P = spline([a, mid, h], 14); n = int(14*sleeve)
    tube(P[:max(n, 4)], np.linspace(.068, .05 if sleeve == 1 else .058, max(n, 4)), m, 10, parent=e); tube(P[max(n-2, 0):], .036, skin, 8, parent=e); ball((.045, .05, .05), skin, tuple(h), 12, parent=e)
def head(e, tilt=0):
    p = empty((0, 0, 1.47), (tilt, 0, 0), 1, e); s = M('skin'); tube([(0, 0, -.1), (0, .01, .08)], .055, s, 10, parent=p); ball((.145, .158, .18), s, (0, .01, .2), 24, parent=p)
    for q in (-1, 1): ball((.025, .035, .05), s, (q*.146, 0, .19), 10, parent=p)
    ball((.022, .03, .028), s, (0, .168, .18), 10, parent=p)
    for q in (-1, 1): tube([(q*.058+.03*c, .160-.035*abs(q*.058+.03*c)/.09, .222-.012*(1-c*c)) for c in np.linspace(-1, 1, 7)], .0055, M('hair'), 5, parent=p)
    tube([(.035*c, .163-.008*c*c, .118-.010*(1-c*c)) for c in np.linspace(-1, 1, 7)], .005, M('red'), 5, parent=p); return p
def him(loc=(0,0,0), rot=0, s=1, hands=((-.27, .04, .78), (.27, .04, .78)), vest='teal', kurta='ivory', legs=True, tilt=0, parent=None, seed=3):
    e = empty(loc, (0, 0, rot), s, parent); K, S = M(kurta), M('skin'); lg = []
    if legs:
        for q in (-1, 1):
            p = empty((q*.085, 0, .7), parent=e); tube([(0, 0, 0), (0, 0, -.35), (0, 0, -.64)], [.095, .08, .06], M('ivory'), 10, parent=p); ball((.06, .125, .045), M('dark'), (0, .035, -.66), 14, parent=p); lg.append(p)
    v, f = lathe_d([(.02, .44), (.245, .44), (.243, .5), (.225, .7), (.2, .92), (.2, 1.08), (.215, 1.24), (.185, 1.34), (.1, 1.405), (.06, 1.42)], 40, 1, .68, .035, 9); add('kurta', v, f, K, parent=e)
    v, f = lathe_d([(.19, .8), (.223, .8), (.218, .95), (.216, 1.08), (.231, 1.24), (.2, 1.35), (.11, 1.42), (.08, 1.46), (.065, 1.46)], 40, 1, .7); add('vest', v, f, M(vest), parent=e)
    for q, h in zip((-1, 1), hands): arm(e, q, h, K, S)
    p = head(e, tilt); H = M('hair'); ball((.157, .16, .165), H, (0, -.028, .245), 20, parent=p); R = random.Random(seed); parts = []
    for i in range(150):
        a = R.uniform(0, 2*pi); z = R.uniform(-.45, 1); r = math.sqrt(1-z*z); d = np.array([r*math.cos(a), r*math.sin(a), z])
        if d[1] > .35 and d[2] < .55: continue
        c = np.array([0, -.028, .25])+d*np.array([.155, .16, .165]); t = np.cross(d, [math.cos(i), math.sin(i), .3]); t /= np.linalg.norm(t)
        parts.append(tube_d(spline([c-t*.045, c+d*.03, c+t*.05-np.array([0, 0, .012])], 6), [.008, .02, .024, .022, .015, .004], 6))
    v, f, _ = merge(parts); add('curls', v, f, H, parent=p); e['parts'] = 1; return e, lg, p
def her(loc=(0,0,0), rot=0, s=1, hands=((-.25, .06, .82), (.25, .06, .82)), sari='rose', blouse='teal', tilt=0, parent=None):
    e = empty(loc, (0, 0, rot), s, parent); A, S = M(sari), M('skin'); G = M('gold')
    v, f = lathe_d([(.02, 0), (.29, 0), (.285, .08), (.262, .3), (.232, .6), (.2, .82), (.165, .96), (.158, 1.05)], 84, 1, .74, .06, 15); add('sari', v, f, A, parent=e)
    v, f = lathe_d([(.292, .012), (.302, .012), (.298, .075), (.29, .075)], 84, 1, .74, .06, 15); add('border', v, f, G, parent=e)
    v, f = lathe_d([(.1, .98), (.158, .98), (.165, 1.1), (.182, 1.22), (.165, 1.32), (.09, 1.385), (.05, 1.4)], 36, 1, .68); add('blouse', v, f, M(blouse), parent=e)
    for q, h in zip((-1, 1), hands): arm(e, q, h, M(blouse), S, .42, .08)
    pal = add('pallu', pallu_v(0), grid_faces(18, 9), [A, G], parent=e, mi=[1 if (i % 8 in (0, 7)) else 0 for i in range(17*8)]); pal.modifiers.new('s', 'SOLIDIFY').thickness = .012
    p = head(e, tilt); ball((.012, .006, .012), M('red'), (0, .163, .262), 8, parent=p); H = M('hair'); ball((.155, .165, .18), H, (0, -.025, .232), 24, parent=p)
    ball((.09, .075, .085), H, (0, -.185, .2), 18, parent=p); W = M('white'); parts = []
    for i in range(16): a = 2*pi*i/16; parts.append(xf(petal_ring(5, .035, .016, .01), (.092*math.cos(a), -.165+.01*math.cos(3*a), .2+.09*math.sin(a)), (pi/2, a, 0)))
    v, f, _ = merge(parts); add('gajra', v, f, W, parent=p); parts = []
    for i in range(11): parts.append(ball_d((.045-.0022*i, .04, .038), 10, (.012*(-1)**i, -.185-.008*i, .12-.058*i)))
    v, f, _ = merge(parts); add('braid', v, f, H, parent=p); return e, pal, p
def pallu_v(t, wind=1):
    V = []
    for i, u in enumerate(np.linspace(0, 1, 18)):
        c = spline([(-.05, .16, 1.0), (.13, .09, 1.3), (.15, -.13, 1.27), (.16, -.19, .95), (.18, -.2, .6), (.2, -.2, .34)], 18)[i]; w = lerp(.06, .13, smooth(.1, .8, u))
        sw = wind*smooth(.45, 1, u)
        for v in np.linspace(-1, 1, 9): V.append((c[0]+v*w+.05*sw*math.sin(t*1.7+u*3)+.05*sw, c[1]+.014*math.sin(v*9)-.05*sw*(1+math.sin(t*2.1+u*5+v)), c[2]+.02*v))
    return np.array(V)
def setv(o, V): o.data.vertices.foreach_set('co', np.asarray(V, np.float32).ravel()); o.data.update()
