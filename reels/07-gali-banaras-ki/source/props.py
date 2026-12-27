"""Street life of the miniature Banaras: stall, flowers, laundry, steam, birds, water, lamps."""
from folk import *
from archi import *
import os
HERE = os.path.dirname(os.path.abspath(__file__))
def uvq(name, w, h, m, loc, rot=(0, 0, 0), parent=None):
    o = add(name, [(-w/2, 0, -h/2), (w/2, 0, -h/2), (w/2, 0, h/2), (-w/2, 0, h/2)], [(0, 1, 2, 3)], m, False, parent, loc, rot); u = o.data.uv_layers.new(name='UV'); u.data.foreach_set('uv', [0, 0, 1, 0, 1, 1, 0, 1]); return o
def sign(k, w, h, loc, rz=0, tilt=0, board=True):
    """painted board; k names a PNG in ../signs"""
    e = empty(loc, (tilt, 0, rz)); m = picture('sg_'+k, f'{HERE}/../signs/{k}.png')
    if board: add('bd', *box_d(w+.03, .03, h+.03, (0, .02, 0)), M('woodd'), False, e)
    else:
        n, l = m.node_tree.nodes, m.node_tree.links; im = [x for x in n if x.type == 'TEX_IMAGE'][0]; out = [x for x in n if x.type == 'OUTPUT_MATERIAL'][0]
        if not n.get('Alpha'): t = n.new('ShaderNodeBsdfTransparent'); x = n.new('ShaderNodeMixShader'); x.name = 'Alpha'; s0 = out.inputs[0].links[0].from_socket; l.new(im.outputs[1], x.inputs[0]); l.new(t.outputs[0], x.inputs[1]); l.new(s0, x.inputs[2]); l.new(x.outputs[0], out.inputs[0])
    uvq('sg', w, h, m, (0, 0, 0), parent=e); return e
def soft_mat(name, col, emit=.0, dens=.5, nsc=3.2):
    """camera-facing puff: soft round alpha broken by drifting noise; object colour alpha fades it"""
    m, n, l = _S(name); tc = n.new('ShaderNodeTexCoord'); oi = n.new('ShaderNodeObjectInfo'); mp = n.new('ShaderNodeVectorMath'); mp.operation = 'SUBTRACT'; l.new(tc.outputs['UV'], mp.inputs[0]); mp.inputs[1].default_value = (.5, .5, 0); ln = n.new('ShaderNodeVectorMath'); ln.operation = 'LENGTH'; l.new(mp.outputs[0], ln.inputs[0]); r = mth(n, l, 'SUBTRACT', 1, mth(n, l, 'MULTIPLY', ln.outputs['Value'], 2.05), clamp=True); r = mth(n, l, 'POWER', r, 1.5)
    ad = n.new('ShaderNodeVectorMath'); l.new(tc.outputs['UV'], ad.inputs[0]); l.new(mth(n, l, 'MULTIPLY', oi.outputs['Random'], 31.), ad.inputs[1]); z = noi(n, l, ad.outputs[0], nsc, 4, .6); z = mth(n, l, 'MULTIPLY_ADD', z, 3.2, -1.05, clamp=True); a = mth(n, l, 'MULTIPLY', mth(n, l, 'MULTIPLY', r, z), mth(n, l, 'MULTIPLY', oi.outputs['Alpha'], dens)); t = n.new('ShaderNodeBsdfTransparent'); d = n.new('ShaderNodeBsdfTranslucent'); d.inputs[0].default_value = (*hexc(col), 1); e = n.new('ShaderNodeEmission'); e.name = 'E'; e.inputs[0].default_value = (*hexc(col), 1); e.inputs[1].default_value = emit; s = n.new('ShaderNodeAddShader'); l.new(d.outputs[0], s.inputs[0]); l.new(e.outputs[0], s.inputs[1]); x = n.new('ShaderNodeMixShader'); l.new(a, x.inputs[0]); l.new(t.outputs[0], x.inputs[1]); l.new(s.outputs[0], x.inputs[2]); o = n.new('ShaderNodeOutputMaterial'); l.new(x.outputs[0], o.inputs[0]); return m
import surf; _S, mth, noi = surf._start, surf._math, surf._noise
class Steam:
    """rises, curls, widens and thins; n puffs recycled for ever"""
    def __init__(s, p, n=12, h=.7, r0=.05, r1=.20, speed=.35, m='steam', drift=(.05, 0), seed=0, k=1):
        s.p, s.n, s.h, s.r0, s.r1, s.v, s.d, s.k = np.array(p, float), n, h, r0, r1, speed, drift, k; s.R = np.random.default_rng(seed).uniform(0, 1, (n, 4)); s.o = [uvq('stm', 1, 1, M7(m), p) for _ in range(n)]
        for o in s.o: o.visible_shadow = False
    def set(s, T, cam, k=1, at=None, push=(0, 0)):
        p = s.p if at is None else np.array(at, float); hide = bool(k < .01)
        for i, (o, r) in enumerate(zip(s.o, s.R)):
            o.hide_render = hide
            if hide: continue
            q = (r[0]+i/s.n+T*s.v*(.85+.3*r[1])) % 1; a = T*1.4+r[2]*6+q*5; x = p+np.array([.055*math.sin(a)*q+s.d[0]*q+push[0]*q*q+(r[3]-.5)*s.r0*1.5, .045*math.cos(a*.8)*q+s.d[1]*q+push[1]*q*q+(r[2]-.5)*s.r0*1.5, s.h*q]); o.location = tuple(x); d = np.array(cam)-x; o.rotation_euler = Vector(-d).to_track_quat('Y', 'Z').to_euler(); o.rotation_euler.rotate_axis('Y', r[1]*6+q*1.4*(1 if i % 2 else -1)); z = 2*lerp(s.r0, s.r1, q**.8); o.scale = (z, 1, z); o.color = (1, 1, 1, s.k*k*math.sin(pi*min(1, q*1.02))**.8*(1-q*.35))
_M7 = {}
def M7(k):
    if k not in MATS: soft_mat(k, *dict(steam=('#fff3e2', .22, .62), smoke=('#d8cfcf', .10, .34), haze7=('#f3dcc6', .20, .16, 2.0))[k])
    return MATS[k]
class Hang:
    """cloth pegged along a line; sways, folds"""
    def __init__(s, a, b, h, m, border=None, ph=0, nu=15, nv=11, folds=5):
        s.a, s.b, s.h, s.ph, s.nu, s.nv, s.fo = np.array(a, float), np.array(b, float), h, ph, nu, nv, folds; mi = [1 if border and i >= nv-3 else 0 for i in range(nv-1) for j in range(nu-1)]; s.o = add('hang', np.zeros((nu*nv, 3)), grid_faces(nv, nu), [M(m), M(border or m)], mi=mi); d = s.b-s.a; s.n = np.array([-d[1], d[0], 0])/np.hypot(d[0], d[1]); s.U = np.linspace(0, 1, nu)[None, :, None]; s.V = np.linspace(0, 1, nv)[:, None, None]; s.set(0)
    def set(s, T, w=1., push=0):
        U, V = s.U, s.V; P = s.a*(1-U)+s.b*U-np.array([0, 0, 1])*(.05*np.sin(pi*U)+s.h*V*(1-.04*w*np.sin(T*1.7+s.ph))); q = .018*np.sin(U*s.fo*TAU+s.ph)*(.4+.6*V)+w*V**1.4*(.07*np.sin(T*1.7+s.ph+U*2.2)+.03*np.sin(T*3.1+s.ph*2+U*5-V*3))+push*V; setv(s.o, P+s.n*q)
def diya(loc, parent=None, s=1., lit=True):
    e = empty(loc, scale=s, parent=parent); inst(_dy('d'), e); f = inst(_dy('f'), e, (.028, 0, .018)) if lit else None; return e, f
_DY = {}
def _dy(k):
    if k not in _DY:
        if k == 'd': v, f = lathe_d([(.012, 0), (.030, .006), (.040, .022), (.036, .024), (.024, .012), (.004, .009)], 16); m = M('clay')
        else: v, f = lathe_d([(.002, 0), (.008, .010), (.0085, .018), (.005, .034), (.001, .052)], 10); m = M('flame')
        o = add('dy', v, f, m); _DY[k] = o.data; bpy.data.objects.remove(o)
    return _DY[k]
def flick(f, T, ph, k=1):
    if f: a = .85+.12*math.sin(T*9+ph*7)+.08*math.sin(T*14.3+ph*3); f.scale = (k, k, max(.01, k*a)); f.rotation_euler = (.10*math.sin(T*6+ph), .12*math.sin(T*5.1+ph*2), 0); f.hide_render = bool(k < .02)
class Birds:
    """pigeons: walk and peck, burst up, circle. st(i,T)->(pos, heading, flying 0..1)"""
    def __init__(s, n, m=('r_grey', 'dark7'), sc=1.):
        s.n, s.sc = n, sc; s.b = merge([ball_d((.026, .055, .026), 9, (0, 0, .040)), ball_d((.016, .019, .017), 8, (0, .050, .070)), ball_d((.017, .030, .022), 7, (0, .035, .052)), ([(-.012, -.045, .04), (.012, -.045, .04), (.020, -.105, .034), (-.020, -.105, .034)], [(0, 1, 2, 3)])]); nb = len(s.b[0]); s.bv = np.array(s.b[0]); F = []; mi = []
        for i in range(n):
            o = i*(nb+12); F += [tuple(j+o for j in f) for f in s.b[1]]; mi += [0]*len(s.b[1])
            for w in range(2): q = o+nb+6*w; F += [(q, q+1, q+3, q+2), (q+2, q+3, q+5, q+4)]; mi += [0, 1]
        s.o = add('birds', np.zeros((n*(nb+12), 3)), F, [M(k) for k in m], mi=mi)
    def set(s, T, st):
        V = []
        for i in range(s.n):
            p, h, fl = st(i, T); f = math.sin(T*17+i*1.7)*.9*fl; W = []; pk = (1-fl)*-.55*smooth(.45, .9, math.sin(T*1.9+i*2.7))
            for q in (-1, 1):
                a, b = f, f*1.5+.2*fl; sp = lerp(.022, .075, fl); x1, z1 = .012+sp*math.cos(a), .052+sp*math.sin(a); x2, z2 = x1+lerp(.004, .085, fl)*math.cos(b), z1+lerp(-.012, .085, fl)*math.sin(b); W += [(q*.012, .030, .054), (q*.012, -.035, .052), (q*x1, .034, z1), (q*x1, lerp(-.050, -.030, fl), z1-.004), (q*x2, lerp(.012, .012, fl), z2), (q*x2, lerp(-.075, -.022, fl), z2)]
            v = np.vstack([s.bv, W]); c, k = math.cos(pk), math.sin(pk); v = v @ np.array([[1, 0, 0], [0, c, k], [0, -k, c]]); c, k = math.cos(h), math.sin(h); V.append(v*s.sc @ np.array([[c, k, 0], [-k, c, 0], [0, 0, 1]])+np.array(p))
        setv(s.o, np.vstack(V))
class Water:
    """river surface: fine ripples in the shader; swell and boat wakes in the mesh"""
    def __init__(s, y0, z, rows):
        s.z = z; s.y0 = y0; m, s.st = river(); far = add('riverfar', [(-160, 26, z-.004), (160, 26, z-.004), (160, 160, z-.004), (-160, 160, z-.004), (-160, y0, z-.004), (-17, y0, z-.004), (-17, 26, z-.004), (-160, 26, z-.004), (17, y0, z-.004), (160, y0, z-.004), (160, 26, z-.004), (17, 26, z-.004)], [(0, 1, 2, 3), (4, 5, 6, 7), (8, 9, 10, 11)], m); s.x = np.linspace(-17, 17, 190); s.y = np.linspace(y0, 26, 140); s.X, s.Y = np.meshgrid(s.x, s.y); s.o = add('river', np.stack([s.X, s.Y, s.X*0+z], -1).reshape(-1, 3), grid_faces(140, 190), m); s.far = far
    def h(s, x, y, T): return .012*np.sin(x*1.1+y*1.9+T*1.6)+.009*np.sin(-x*2.0+y*1.3+T*2.1)+.006*np.sin(x*3.6+y*2.9-T*2.7)
    def set(s, T, col, k, boats=()):
        Z = s.h(s.X, s.Y, T)*np.clip((26-s.Y)/4, 0, 1)*np.clip((17-np.abs(s.X))/3, 0, 1)
        for (bx_, by_, a, v, L) in boats:     # Kelvin-like V behind each moving hull
            if v < .02: continue
            dx, dy = s.X-bx_, s.Y-by_; al = -(dx*-math.sin(a)+dy*math.cos(a))+L*.42; ac = dx*math.cos(a)+dy*math.sin(a); ab = np.abs(ac); u = np.clip(al, 0, None); arm = np.exp(-((ab-u*.36-.10)/(.10+.05*u))**2)*np.exp(-u/3.6)*(al > -.1); Z += min(1, v/.5)*(.050*arm*np.cos((al*2.0-ab*3.4)*2.6)+.030*np.exp(-(ac/(.16+.12*u))**2)*np.exp(-u/2.2)*np.sin(al*6-T*2)*(al > .1))
        V = np.stack([s.X, s.Y, s.z+Z], -1); setv(s.o, V); s.st(T, col, k)
def leaves(loc, r, n=1600, m=('leaf7', 'leaf'), seed=1, sz=.05, squash=.75):
    R = np.random.default_rng(seed); C = R.normal(size=(9, 3)); C = C/np.linalg.norm(C, axis=1)[:, None]*R.uniform(.35, .75, (9, 1))*r*np.array([1, 1, squash]); d = R.normal(size=(n, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; P = C[R.integers(0, 9, n)]+d*(r*.42)*R.uniform(.7, 1.05, (n, 1)); a = R.normal(size=(n, 3)); a /= np.linalg.norm(a, axis=1)[:, None]; b = np.cross(a, R.normal(size=(n, 3))); b /= np.linalg.norm(b, axis=1)[:, None]; s = sz*R.uniform(.7, 1.3, (n, 1)); V = np.stack([P-a*s*1.3, P-b*s*.7, P+a*s*1.3, P+b*s*.7], 1).reshape(-1, 3); return add('lv', V, [(4*i, 4*i+1, 4*i+2, 4*i+3) for i in range(n)], [M(k) for k in m], False, loc=loc, mi=[i % len(m) for i in range(n)])
def heap(kind, loc, r, h, n=160, sz=.02, seed=0, m2=None):
    """conical pile of small things"""
    R = np.random.default_rng(seed); u = R.uniform(0, 1, n)**.6; a = R.uniform(0, TAU, n); P = np.stack([r*u*np.cos(a), r*u*np.sin(a), h*(1-u**1.4)], 1); parts = []
    for i, p in enumerate(P): s = sz*R.uniform(.8, 1.2); parts.append((*(tube_d(np.array([p+np.array([math.cos(i), math.sin(i), .3])*s*1.5*(t-.5) for t in (0, .5, 1)]), s*.22, 4) if kind == 'sev' else ball_d((s, s, s*.88), 8, p) if kind == 'ball' else xf(box_d(s*1.5, s*1.5, s*.4), p, (R.uniform(-.7, .7), R.uniform(-.7, .7), a[i]))), i % 2 if m2 else 0))
    v, f, mi = merge(parts+[(*lathe_d([(r*.98, 0), (r*.7, h*.5), (r*.25, h*.88), (.001, h*.95)], 18), 0)]); return v, f, mi
def pile(kind, loc, r, h, m, n=160, sz=.02, seed=0, m2=None, parent=None): v, f, mi = heap(kind, loc, r, h, n, sz, seed, m2); return add('pile', v, f, [M(m), M(m2 or m)], parent=parent, loc=loc, mi=mi)
def thali(loc, r=.12, m='steel', parent=None): return add('thali', *lathe_d([(.01, 0), (r*.9, 0), (r, .022), (r*1.04, .024), (r*1.02, .018), (r*.9, .006), (.01, .005)], 32), M(m), loc=loc, parent=parent)
def matka(loc, r=.10, m='clay', parent=None): return add('matka', *lathe_d([(r*.45, 0), (r*.85, r*.25), (r, r*.75), (r*.86, r*1.25), (r*.50, r*1.52), (r*.48, r*1.62), (r*.62, r*1.75), (r*.58, r*1.75), (r*.40, r*1.6)], 28), M(m), loc=loc, parent=parent)
def bicycle(sc=.5):
    """returns root, wheels, crank; travels along local +y"""
    r = empty(scale=sc); W = []; I = M('iron')
    for y in (-.52, .54):
        e = empty((0, y, .34), parent=r); C = np.array([(0, .32*math.cos(a), .32*math.sin(a)) for a in np.linspace(0, TAU, 40)]); v, f, _ = merge([tube_d(C, .018, 7)]+[tube_d(np.array([(0, 0, 0), (0, .31*math.cos(a), .31*math.sin(a))]), .0035, 4) for a in np.linspace(0, TAU, 17)[:-1]]); add('wh', v, f, I, parent=e); W.append(e)
    T_ = lambda *P, R=.014: tube_d(np.array(P, float), R, 7); v, f, _ = merge([T_((0, -.52, .34), (0, -.05, .30)), T_((0, -.05, .30), (0, -.18, .82)), T_((0, -.18, .78), (0, .40, .80)), T_((0, -.05, .30), (0, .42, .70)), T_((0, -.52, .34), (0, -.16, .72)), T_((0, .54, .34), (0, .40, .92)), T_((-.24, .30, 1.0), (-.10, .40, .98), (.10, .40, .98), (.24, .30, 1.0)), T_((0, -.70, .74), (0, -.34, .74), R=.02), box_d(.18, .34, .014, (0, -.56, .72))]); add('fr', v, f, M('doorg'), parent=r); add('seat', *ball_d((.075, .12, .035), 12), M('soot'), parent=r, loc=(0, -.20, .86)); c = empty((0, -.05, .30), parent=r); v, f, _ = merge([T_((-.09, 0, 0), (-.09, .15, 0)), T_((.09, 0, 0), (.09, -.15, 0)), T_((-.09, 0, 0), (.09, 0, 0)), box_d(.09, .07, .02, (-.13, .15, 0)), box_d(.09, .07, .02, (.13, -.15, 0))]); add('cr', v, f, I, parent=c); return r, W, c
