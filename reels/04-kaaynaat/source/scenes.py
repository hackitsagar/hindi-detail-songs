"""Reel 04 - one unbroken take: desk -> city of books -> sky -> universe -> his two hands. update(u, T), T = seconds."""
import json, os
from people import *
from scipy.interpolate import PchipInterpolator
HERE = os.path.dirname(os.path.abspath(__file__))
def word_meshes(m, depth=.05):
    out = []
    for w in json.load(open(HERE+'/words.json')):
        c = bpy.data.curves.new('w', 'CURVE'); c.dimensions = '2D'; c.fill_mode = 'BOTH'; c.extrude = depth
        for q in w:
            s = c.splines.new('POLY'); s.points.add(len(q)-1); s.use_cyclic_u = True
            for p, (x, y) in zip(s.points, q): p.co = (x, y, 0, 1)
        o = bpy.data.objects.new('w', c); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); me.materials.clear(); me.materials.append(m); out.append(me)
    return out
def stars_mesh(P, S):
    """tiny octahedra merged into one mesh"""
    b = np.array([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)], float); f = np.array([(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)]); n = len(P); return (P[:, None]+b[None]*S[:, None, None]).reshape(-1, 3), (f[None]+6*np.arange(n)[:, None, None]).reshape(-1, 3)
def E_(name): return MATS[name].node_tree.nodes['E'].inputs

def world():
    ARMS.clear(); cam, bg, cr = reset([(0, '#2b2440'), (.06, '#2a2547'), (.2, '#1a1d42'), (.45, '#0f1433'), (.8, '#080b20')], dict(col='#2b2648', start=17, end=70, amt=.86), .8)
    mat('ivory', '#343a52', .9, .1, 8, .5, 90, sheen=.2); mat('ochre', '#e9ddc6', .9, .07, 8, .6, 90, sheen=.3); mat('maroon', '#b87a2c', .9, .12, 8, .6, 90, sheen=.3); mat('emer', '#f1e3d6', .7, .06, 6, .45, 80, sheen=.5); mat('choli', '#6fa3c4', .8, .1, 6, .5, 80, sheen=.4)
    ink = mat('inkw', '#141a33', .14, .1, 5, 0, spec=.7); g = glow('wordg', '#ffd08a', 2.6); R = random.Random(4); rs = np.random.default_rng(7)
    # ---- the notebook that carries them ----
    nb = empty(); nx, ny = 61, 16; V = []
    for j in range(ny):
        for i in range(nx): x = -4+8*i/(nx-1); V.append((x, -2.75+5.5*j/(ny-1), -.30*math.exp(-abs(x)/.22)+.10*math.sin(pi*min(1, abs(x)/4))))
    add('page', V, grid_faces(ny, nx), M('paper'), parent=nb); pz_ = lambda x: -.30*math.exp(-abs(x)/.22)+.10*math.sin(pi*min(1, abs(x)/4))
    for k in range(7): d = .045*(k+1); add('pg', [(x*(1+.004*k), y, z-d) for x, y, z in V], grid_faces(ny, nx), M('paper' if k % 2 else 'paper2'), parent=nb)
    box((8.5, 5.9, .10), mat('cover', '#6d2638', .55, .15, 5, .4, 25), (0, 0, -.42), .04, parent=nb); rl = [box_d(3.5, .012, .006, (sd*2.05, -2.3+.42*i, .115)) for sd in (-1, 1) for i in range(12)]; v, f, _ = merge(rl); add('rules', v, f, mat('rule', '#a9b2c4', .8, .05, 3, 0), False, nb)
    # ---- people ----
    b = Boy((-.55, -.75, .06), 0, .92, parent=nb); h = Girl((.55, 1.75, .06), pi, .90, parent=nb); hl = light('POINT', (.55, 1.3, 1.5), 16, '#ffdcb0', .25); hl.parent = nb
    # ---- ink maze ----
    n = 520; th = np.linspace(0, 2*pi*3.35, n); rr = .62+.62*th/(2*pi); mx = -.55+rr*np.cos(th-1.2)*1.12; my = -.35+rr*np.sin(th-1.2)*.98; mzb = np.array([pz_(x) for x in mx])+.012
    wall = add('maze', np.zeros((n*4, 3)), grid_faces(n, 4, True), ink, parent=nb); tx, ty = np.gradient(mx), np.gradient(my); L = np.hypot(tx, ty); nxn, nyn = -ty/L, tx/L
    # ---- big ink words that cannot stand ----
    wi = word_meshes(ink, .07); big = []
    for i, (k, x, y, s, r) in enumerate(((1, -1.75, .3, 1.0, .2), (0, 1.55, -.1, 1.0, -.15), (2, -.75, 1.9, .95, .1), (7, 1.95, 1.5, .9, -.2), (4, -1.75, -1.5, .8, .3), (3, 1.7, -1.55, .8, -.25))): big.append((inst(wi[k], nb, (x, y, pz_(x)), (pi/2, 0, r), s), x, y, s, r, i))
    pud = [(add('pud', *lathe_d([(.01, .012), (.8, .012), (1, .004)], 30), ink, parent=nb, loc=(x, y-.25, pz_(x)+.02)), i) for _, x, y, s, r, i in big]
    # ---- desk and the city of books ----
    desk = []; dk = lambda o: (desk.append(o), o)[1]
    dk(box((160, 160, .4), M('wood_x'), (0, 40, -.72))); cols = ['#7b2f3a', '#2f5563', '#b0803a', '#3f4d7c', '#5d6b47', '#8a5a44']; cm = [mat('bk%d' % i, c, .6, .15, 5, .35, 25) for i, c in enumerate(cols)]; BV = [[] for _ in cols]; PV = []; WV = []; GV = []; tops = []
    def book(cx, cy, z, w, d, t, rot, c, windows=True):
        q = lambda p: xf(p, (cx, cy, 0), (0, 0, rot)); BV[c] += [q(box_d(w, d, .07, (0, 0, z+.035))), q(box_d(w, d, .07, (0, 0, z+t-.035))), q(box_d(w, .07, t, (0, -d/2, z+t/2)))]; PV.append(q(box_d(w*.95, d*.93, t-.13, (0, .06, z+t/2)))); GV.append(q(box_d(w*1.002, .075, .03, (0, -d/2-.003, z+t*.18)))); GV.append(q(box_d(w*1.002, .075, .03, (0, -d/2-.003, z+t*.82))))
        if windows and t > .5:
            m = int(w/.62)
            for i in range(m):
                if R.random() < .72: x = (i-(m-1)/2)*.6; P = [(-.12, 0), (.12, 0), (.12, .2), (.07, .29), (0, .33), (-.07, .29), (-.12, .2)]; WV.append(q(([(x+a, -d/2-.045, z+t*.5-.17+bb) for a, bb in P], [tuple(range(7))])))
    def tower(cx, cy, k, w0):
        z = -.52; k = max(2, round(k*.62))
        for i in range(k): t = R.uniform(.6, 1.05); w = w0*R.uniform(.82, 1.08); book(cx+R.uniform(-.2, .2), cy+R.uniform(-.2, .2), z, w, w*.72, t, R.uniform(-.22, .22), R.randrange(6)); z += t
        tops.append((cx, cy, z)); return z
    for x, y, k, w in ((-6.4, 5.2, 3, 3.4), (6.6, 6, 4, 3.3), (-4.4, 10.5, 5, 3.4), (4.8, 11.5, 4, 3.6), (-9.6, 9, 6, 3.6), (10, 10.5, 6, 3.8), (0, 15.5, 3, 4.2), (-7.4, 16, 8, 4), (7.6, 17, 9, 4), (-13.5, 15, 8, 4.4), (14, 16.5, 8, 4.4), (-3.2, 22, 6, 4.4), (3.8, 23, 7, 4.4), (-10.5, 23, 11, 4.6), (11, 24, 12, 4.6), (-17.5, 24, 10, 5), (18, 26, 11, 5), (0, 31, 9, 5), (-7, 33, 13, 5), (7.5, 34, 12, 5), (-14.5, 34, 13, 5), (15, 36, 14, 5), (-7.5, .8, 2, 2.8), (7.7, 1.2, 2, 2.8)): tower(x, y, k, w)
    for q, m in list(zip(BV, cm))+[(PV, M('paper2')), (GV, M('gold'))]: v, f, _ = merge(q); dk(add('bks', v, f, m, False))
    v, f, _ = merge(WV); bw = glow('bwin', '#ffb95e', 4.2, True); dk(add('bwn', v, f, bw, False))
    # lamp over the desk, ink bottle and pen
    sp = light('SPOT', (-1.5, 3.5, 15), 4200, '#ffc98c', .8, tgt=(0, 0, 0)); sp.data.spot_size = 1.25; sp.data.spot_blend = .9
    ib = empty((3.3, -1.95, .05), scale=.55, parent=nb); v, f = lathe_d([(.02, 0), (.62, 0), (.7, .08), (.7, .72), (.62, .86), (.3, .95), (.27, 1.08), (.34, 1.12), (.34, 1.2), (.22, 1.2)], 36); add('ib', v, f, ink, parent=ib); v, f = lathe_d([(.275, .99), (.30, 1.0), (.30, 1.05), (.275, 1.06)], 30); add('ibg', v, f, M('gold'), parent=ib)
    pen = empty((-3.0, -2.15, .20), (0, pi/2-.03, .2), .62, nb); v, f = lathe_d([(.01, 0), (.05, .16), (.13, .5), (.14, .62)], 20, 1, .45); add('nib', v, f, M('gold'), parent=pen); v, f = lathe_d([(.12, .55), (.16, .72), (.19, 1.1), (.2, 2.2), (.19, 3.1), (.12, 3.5), (.04, 3.6)], 26); add('br', v, f, mat('penb', '#26365f', .2, .1, 5, 0, spec=.6), parent=pen)
    # ---- word particles: books -> swirl -> her outline -> galaxy ----
    N = 1150; wg = word_meshes(g, .02); tmp, _, _ = her((0, 0, 0), 0, 1, ((-.30, .06, .86), (.42, .10, 1.02))); bpy.context.view_layer.update(); pts = []; todo = [tmp]; objs = []
    while todo: o = todo.pop(); objs.append(o); todo += list(o.children)
    for o in objs:
        if o.type == 'MESH':
            me = o.data; A_ = np.array([p.area for p in me.polygons]); VV = np.array([(o.matrix_world @ v.co)[:] for v in me.vertices]); k = max(6, int(A_.sum()*o.matrix_world.median_scale**2*2600)); pp = [me.polygons[int(q)].vertices[:] for q in rs.choice(len(A_), k, p=A_/A_.sum())]; pts.append(np.array([rs.dirichlet(np.ones(len(q))) @ VV[list(q)] for q in pp]))
    for o in objs: bpy.data.objects.remove(o)
    pts = np.vstack(pts); pts = pts[rs.choice(len(pts), N, replace=len(pts) < N)]; yaw = .5; c_, s_ = math.cos(yaw), math.sin(yaw); SIL = np.stack([(pts[:, 0]*c_-pts[:, 1]*s_)*5.6, 12.2+(pts[:, 0]*s_+pts[:, 1]*c_)*4, 1.5+pts[:, 2]*5.5], 1); hz = pts[:, 2]/1.85
    T_ = np.array(tops); src = T_[rs.integers(0, len(T_)-2, N)]+rs.normal(size=(N, 3))*np.array([.9, .7, .1]); t0 = 10.3+rs.uniform(0, 2.2, N); a0 = rs.uniform(0, 2*pi, N); R0 = rs.uniform(4.5, 10, N); Z0 = rs.uniform(2.2, 7.6, N); miss = rs.random(N) < .10
    ga = rs.uniform(0, 1, N)**.6; arm_ = rs.integers(0, 2, N); gang = arm_*pi+ga*5.2+rs.normal(size=N)*.30; GR = 4+ga*33; GAL = lambda rot, sc: np.stack([GR*np.cos(gang+rot)*sc, 0*GR, GR*np.sin(gang+rot)*sc], 1)
    W_ = [inst(wg[int(k)]) for k in rs.integers(0, 8, N)]; ph = rs.uniform(0, 6.28, N); ws = rs.uniform(.15, .27, N)
    # ---- the universe ----
    gx = empty(); n2 = 15000; q = rs.uniform(0, 1, n2)**.75; am = rs.integers(0, 2, n2); an = am*pi+q*5.2+rs.normal(size=n2)*(.18+.38*rs.random(n2)); r2 = 1+q*40; P2 = np.stack([r2*np.cos(an), rs.normal(size=n2)*(1.6*np.exp(-q*4)+.3), r2*np.sin(an)], 1); core = rs.normal(size=(2600, 3))*np.array([2.6, 1.6, 2.2]); grp = rs.integers(0, 3, n2)
    for i, (c, e) in enumerate((('#ffd08a', 1.9), ('#8fb2ff', 1.9), ('#ff86b0', 1.7))): v, f = stars_mesh(P2[grp == i], rs.uniform(.045, .15, (grp == i).sum())); add('gs', v, f, glow('gs%d' % i, c, e), False, gx)
    v, f = stars_mesh(core, rs.uniform(.05, .17, len(core))); add('core', v, f, glow('gcore', '#ffe3b0', 3), False, gx)
    neb = bpy.data.materials.new('neb'); neb.use_nodes = True; nn, l = neb.node_tree.nodes, neb.node_tree.links; nn.clear(); tc = nn.new('ShaderNodeTexCoord'); nz = nn.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = .085; nz.inputs['Detail'].default_value = 7; nz.inputs['Distortion'].default_value = 1.3; l.new(tc.outputs['Object'], nz.inputs['Vector']); ln = nn.new('ShaderNodeVectorMath'); ln.operation = 'LENGTH'; l.new(tc.outputs['Object'], ln.inputs[0]); mr = nn.new('ShaderNodeMapRange'); mr.interpolation_type = 'SMOOTHSTEP'; l.new(ln.outputs['Value'], mr.inputs[0]); mr.inputs[1].default_value = 3; mr.inputs[2].default_value = 47; mr.inputs[3].default_value = 1; mr.inputs[4].default_value = 0
    r1 = nn.new('ShaderNodeValToRGB'); l.new(nz.outputs[0], r1.inputs[0]); E3 = r1.color_ramp; E3.elements[0].position = .36; E3.elements[0].color = (0, 0, 0, 1); E3.elements[1].position = .74; E3.elements[1].color = (*hexc('#ffb98a'), 1); e1 = E3.elements.new(.50); e1.color = (*hexc('#3d3f9c'), 1); e2 = E3.elements.new(.61); e2.color = (*hexc('#b0528f'), 1)
    em = nn.new('ShaderNodeEmission'); l.new(r1.outputs[0], em.inputs[0]); mm = nn.new('ShaderNodeMath'); mm.operation = 'MULTIPLY'; l.new(mr.outputs[0], mm.inputs[0]); mm.inputs[1].default_value = 1.0; l.new(mm.outputs[0], em.inputs[1]); tr = nn.new('ShaderNodeBsdfTransparent'); ads = nn.new('ShaderNodeAddShader'); l.new(em.outputs[0], ads.inputs[0]); l.new(tr.outputs[0], ads.inputs[1]); finish(neb, ads.outputs[0], False)
    a = np.linspace(0, 2*pi, 64, endpoint=False); add('neb', [(48*math.cos(q_), 3, 48*math.sin(q_)) for q_ in a], [tuple(range(64))], neb, parent=gx)
    far = np.stack([rs.uniform(-95, 95, 900), np.full(900, 150.), rs.uniform(-70, 120, 900)], 1); fe = empty(); v, f = stars_mesh(far, rs.uniform(.08, .32, 900)); add('far', v, f, glow('fars', '#dfe6ff', 0), False, fe)
    pls = []
    for x, y, z, r, c, c2, ring in ((-9.5, 24, 5.2, 1.7, '#c98f5a', '#7a4a3a', True), (8.6, 30, 19.5, 1.25, '#5f8fb5', '#2c4a72', False), (9.2, 17, 1.0, .75, '#b56a7f', '#6e3550', False)):
        o = empty((x, y, z)); ball(r, mat('pl'+c, c, .8, .3, 1.1, .5, 6, col2=c2, stretch=(.5, .5, 3.2), haze=False), seg=48, parent=o)
        if ring: add('ring', *lathe_d([(r*1.35, 0), (r*2.1, 0), (r*2.1, .02), (r*1.35, .02)], 90), mat('ringm', '#dcc39a', .7, .3, 4, 0, haze=False), parent=o, rot=(.42, .25, 0))
        pls.append((o, x, y, z))
    key = light('AREA', (-3.5, -5, 5), 0, '#ffd6ac', 3, tgt=(0, 0, 1)); key.parent = nb; rim = light('AREA', (1.5, 6, 5), 60, '#93a4ff', 3, tgt=(0, 0, 1)); rim.parent = nb; pl = light('POINT', (0, 0, 1.2), 0, '#ffd7a0', .12); pl.parent = nb
    ps = light('SUN', (0, 0, 9), 0, '#ffe0c0', .05); ps.rotation_euler = Vector((.7, .75, -.35)).to_track_quat('-Z', 'Y').to_euler()
    K = np.array([(0, .16, 5.2, 1.7, .5, 1.15), (3, .02, 7.4, 4.2, .5, .75), (5.6, .06, 9.2, 4.2, .5, 1.45), (8, .14, 9.8, 3.4, .5, 1.95), (10.4, .10, 11.5, 3.2, 1.2, 2.5), (13, -.04, 18.5, 5.0, 5, 5.6), (16, -.10, 21, 4.0, 7, 7.4), (18.8, -.10, 20, 4.0, 7, 7.6), (20.6, -.06, 15.5, 3.6, 3.5, 4.9), (23, .26, 6.6, 1.8, 0, 1.85), (25.1, .36, 5.9, 1.5, 0, 1.95), (27.1, .10, 33, 5.0, 6, 11.5), (30, -.14, 31, 4.4, 6, 11.0), (32.5, -.20, 6.6, 1.9, 0, 1.8), (34.8, -.04, 5.7, 1.7, 0, 1.75)]); CP = PchipInterpolator(K[:, 0], K[:, 1:])
    def up(u, T):
        rise = 24*smooth(20.3, 25.2, T)**1.3+60*smooth(25.0, 27.3, T); nb.location = (0, 0, rise+.06*math.sin(T*1.1)*smooth(20.5, 21.5, T)); nb.rotation_euler = (.018*math.sin(T*.8)*smooth(20.5, 22, T), .02*math.sin(T*.63)*smooth(20.5, 22, T), 0); O = np.array([0, 0, rise])
        for o in desk: o.hide_render = T > 26.6
        # maze: written, rises, melts
        L_ = smooth(.15, 3.1, T); m = max(4, int(n*(.10+.90*L_))); ht = .02+.62*smooth(2.2, 3.5, T)*(1-smooth(5.3, 6.3, T)); wd = .042*(1-smooth(5.9, 6.6, T))+.0005; k = np.minimum(np.arange(n), m-1); hh = ht*(.82+.18*np.sin(th*5+T*1.5))*np.clip((m-1-np.arange(n))/25, .1, 1)
        V = np.zeros((n, 4, 3)); 
        for c, (sd, top) in enumerate(((-1, 0), (1, 0), (1, 1), (-1, 1))): V[:, c] = np.stack([mx[k]+sd*nxn[k]*wd, my[k]+sd*nyn[k]*wd, mzb[k]+top*hh], 1)
        setv(wall, V.reshape(-1, 3)); wall.hide_render = T > 6.55
        # ink words stand up, then sink back into ink
        for o, x, y, s, r, i in big:
            a = smooth(5.9+.16*i, 6.7+.16*i, T); d = smooth(7.7+.24*i, 8.7+.24*i, T); o.hide_render = a < .01 or d > .985; o.scale = (s*(1+.25*d), s*max(.01, a)*(1-d*.97), s); o.location = (x+.02*math.sin(T*9+i)*(1-d)*a, y, pz_(x)+.03+.28*s*a*(1-d)+.12*a*(1-d)*(1+math.sin(T*1.8+i))); o.rotation_euler = (pi/2+.10*math.sin(T*1.3+i)*(1-d), .10*math.sin(T*1.6+i*2)*(1-d)*a, r)
        for o, i in pud: z = smooth(8.0+.24*i, 9.0+.24*i, T)*(1-smooth(11.5, 13, T))*.55; o.hide_render = z < .01; o.scale = (max(.001, z*1.25), max(.001, z*.7), 1)
        # people
        walk = smooth(20.7, 22.6, T); b.r.location = (lerp(-.55, -.40, walk), lerp(-.75, -.1, walk), pz_(.5)+.02); h.r.location = (lerp(.55, .40, walk), lerp(1.75, -.05, walk), pz_(.5)+.02); look = .55*math.sin(T*1.15)*smooth(1.6, 2.6, T)*(1-smooth(4.8, 5.8, T)); b.r.rotation_euler = (0, 0, look+lerp(-.35*smooth(5.4, 6.2, T), -pi/2+.35, walk)); h.r.rotation_euler = (0, 0, lerp(pi+.35, pi/2-.35, walk)); b.walk(T*7, .30*smooth(20.7, 21, T)*(1-smooth(22.2, 22.6, T))+.12*abs(math.sin(T*1.15))*smooth(1.6, 2.4, T)*(1-smooth(4.6, 5.4, T)))
        sp_ = smooth(6.1, 7.1, T)*(1-smooth(8.6, 9.8, T)); of = smooth(30.6, 32.2, T); hold = smooth(22.4, 23.4, T)*(1-of); up_ = smooth(10.8, 12, T)*(1-smooth(20, 21, T))
        b.arms((-.27+.07*of+.03*hold, .05+.32*of+.22*hold, .78+.24*of+.15*hold), (.27-.10*sp_-.07*of-.06*hold, .05+.40*sp_+.32*of+.34*hold, .78+.36*sp_+.24*of+.17*hold)); b.h.rotation_euler = (-.12*sp_+.30*up_+.22*smooth(25.2, 26.2, T)*(1-of)-.12*of-.22*smooth(9.2, 9.9, T)*(1-smooth(10.4, 11, T)), 0, .4*look)
        h.arms((-.25+.06*hold+.06*of, .10+.24*hold+.26*of, .85+.10*hold+.14*of), (.25-.02*hold-.05*of, .10+.26*hold+.28*of, .85+.10*hold+.15*of)); h.h.rotation_euler = (.16*smooth(25.2, 26.2, T)*(1-of)-.14*of, 0, 0); h.hair(T, .30+.14*math.sin(T*1.1)+.25*smooth(20.8, 22, T)*(1-smooth(31, 32.5, T))); hl.location = (h.r.location[0]*.9, h.r.location[1]-.5, 1.55); hl.data.energy = 16+16*smooth(22.3, 23.6, T)
        # words in flight
        e0 = np.clip((T-t0)/1.5, 0, 1); e0 = e0*e0*(3-2*e0); an_ = a0+.34*(T-10)+.5*np.sin(ph); SW = np.stack([R0*np.cos(an_), 11+.62*R0*np.sin(an_), Z0+.5*np.sin(T*1.1+ph)], 1); fall = smooth(13.0, 15.0, T); SW[:, 2] = np.maximum(SW[:, 2]*(1-.5*fall*(.5+.5*np.sin(ph))), .6)
        P = src*(1-e0[:, None])+SW*e0[:, None]; P[:, 2] += 1.0*np.sin(np.pi*e0)*(e0 < 1)
        gt = np.clip((T-15.2-.9*(ph/6.28)-.8*hz)/1.5, 0, 1); gt = gt*gt*(3-2*gt); gt = np.where(miss, gt*.0, gt); br = np.clip((T-18.7-1.0*(1-hz))/1.7, 0, 1); br = br*br*(3-2*br); S2 = SIL+.07*np.stack([np.sin(T*1.7+ph), np.cos(T*1.3+ph), np.sin(T*2+ph*2)], 1); P = P*(1-gt[:, None])+S2*gt[:, None]
        UPW = S2*np.array([2.0, 1, .7])+np.array([0, 4, 9])+np.stack([3*np.sin(ph+T*.4), 0*ph, 3*np.cos(ph*2+T*.3)], 1)+np.array([0, 0, 1])*max(0, T-20)*6; P = P*(1-br[:, None])+UPW*br[:, None]
        un = smooth(25.15, 27.3, T); cl = smooth(30.1, 32.35, T); rot = -.10*(T-25)-1.1*(1-un)-2.6*cl; cen = O+np.array([1.0, 74, 6.5]); palm = O+np.array([0, .16, 1.22]); C = cen*(1-cl)+palm*cl; sc = lerp(.02, 1, un)*(1-cl)+.0088*cl
        tl = .42; g3 = GAL(rot, sc); g3 = np.stack([g3[:, 0], g3[:, 2]*math.sin(tl+cl*.75), g3[:, 2]*math.cos(tl+cl*.75)], 1)+C; w4 = smooth(25.0, 26.4, T); P = P*(1-w4)+g3*w4; s4 = ws*(1-w4)+ws*2.7*w4; s4 = s4*((1-cl)+.0062*cl)
        s4 = s4*np.clip(e0*4, 0, 1)*(1-.35*fall*(1-gt))*(1-.82*smooth(19.9, 20.8, T)*(1-smooth(25.9, 27.0, T)))*(1-smooth(22.6, 23.6, T)*(1-smooth(25.7, 26.2, T))); face = np.stack([.25*np.sin(T*1.2+ph), .35*np.sin(T*.9+ph)*(1-gt), .3*np.sin(T*1.4+ph*2)*(1-gt)], 1); vis = (T > 10.2)
        for o, p, s, r, sh in zip(W_, P, s4, face, e0): o.location = p; o.scale = (s, s, s); o.rotation_euler = (pi/2+r[0], r[1], r[2]); o.hide_render = bool(not vis or sh < .01)
        E_('wordg')[1].default_value = 1.7*(1-.55*fall*(1-smooth(15.2, 16.2, T)))-.4*w4
        gx.location = C; gx.scale = (sc,)*3; gx.rotation_euler = (tl+cl*.75, 0, 0); gx.rotation_euler = (Matrix.Rotation(-(tl+cl*.75), 3, 'X') @ Matrix.Rotation(-rot, 3, 'Y')).to_euler(); hd = T < 25.0
        for o in gx.children: o.hide_render = hd or (o.name.startswith('neb') and cl > .93)
        for o in fe.children: o.hide_render = T < 20.62   # unlit stars would show as black dots
        mm.inputs[1].default_value = 1.15*un*(1-cl); fe.location = (0, 0, rise*.985 if T > 20 else 0); E_('fars')[1].default_value = 2.5*smooth(20.6, 23.5, T)*(1-.72*cl)
        for i, (o, x, y, z) in enumerate(pls): q = smooth(25.3+.3*i, 27+.3*i, T)*(1-smooth(30.0, 31.6, T)); o.location = (x*(1.8-.8*q), y, rise+z); o.scale = (max(.001, q),)*3; o.rotation_euler = (0, 0, T*.12)
        ps.data.energy = 1.6*smooth(25, 26.5, T)*(1-smooth(30, 31.8, T)); sp.data.energy = 13000*(1-smooth(20.6, 24, T)); key.data.energy = (70+80*smooth(21.5, 23.5, T))*(1-.35*cl); rim.data.energy = 60+130*smooth(24.8, 26.5, T)*(1-.6*cl); pl.location = (0, .1, 1.25); pl.data.energy = 9*smooth(31, 32.4, T); E_('bwin')[1].default_value = 3.4*smooth(9.0, 12, T)+.10
        a, D, cz, ty_, tz = CP(min(T, 34.8)); aim(cam, (D*math.sin(a), -D*math.cos(a), rise+cz), (0, ty_, rise+tz), 42, D, lerp(2.6, 14, smooth(8, 14, D)))
    return up
SCENES = [world]
