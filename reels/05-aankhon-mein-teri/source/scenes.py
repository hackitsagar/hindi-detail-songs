"""Reel 05 - the lit window. Motif: lit windows; dreams speak, real life hesitates. update(u, t), t = seconds in the scene."""
from people import *
NIGHT = [(0, '#6b3a55'), (.05, '#54304f'), (.16, '#36254a'), (.38, '#1f1a3a'), (.8, '#120f28')]
def nsm(a, b, x): q = np.clip((x-a)/(b-a), 0, 1); return q*q*(3-2*q)
def E_(n): return MATS[n].node_tree.nodes['E'].inputs
def start(sky=NIGHT, haze=dict(col='#5a3550', start=16, end=70, amt=.85), k=.9):
    ARMS.clear(); r = reset(sky, dict(haze), k); mat('ivory', '#3a3550', .9, .1, 8, .5, 90, sheen=.2); mat('ochre', '#2f7a7d', .9, .1, 8, .6, 90, sheen=.3); mat('maroon', '#8f2f3b', .9, .12, 8, .6, 90, sheen=.3); mat('emer', '#c3b2ea', .6, .08, 6, .4, 80, sheen=.6); mat('choli', '#7a4fb0', .7, .1, 6, .5, 80, sheen=.5)
    mat('velvet', '#9c1f33', .85, .12, 6, .35, 60, sheen=.7); mat('film', '#4a2a20', .55, .2, 5, .1, 20, haze=False); glow('frame', '#ffc67d', 1.15); glow('perf', '#ffe2b0', 1.6); return r
def beam(name, col, s):
    m = bpy.data.materials.new(name); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.clear(); e = n.new('ShaderNodeEmission'); e.name = 'E'; e.inputs[0].default_value = (*hexc(col), 1); e.inputs[1].default_value = s; tr = n.new('ShaderNodeBsdfTransparent'); a = n.new('ShaderNodeAddShader'); l.new(e.outputs[0], a.inputs[0]); l.new(tr.outputs[0], a.inputs[1]); finish(m, a.outputs[0], False); MATS[name] = m; return m
def cone(p0, p1, r0, r1, m, k=2):
    for i in range(k): q = (i+1)/k; o = add('cone', *tube_d(np.array([p0, p1], float), np.array([r0*q, r1*q]), 40), m); o.visible_shadow = False
class Eyes:
    """bead eyes with lids; set(open, look). hero: that side is left out (scene 5 builds it)."""
    def __init__(s, h, lash=False, hero=0):
        s.b = []; s.l = []; bead = mat('bead', '#130c10', .06, .1, 3, 0, spec=.8, haze=False); R_ = .026
        for q in (-1, 1):
            e = empty((q*.056, .151, .234), (0, 0, -q*.30), parent=h)
            if q != hero: b = ball((R_, R_*.72, R_*1.08), bead, (0, 0, 0), 18, parent=e); k = ball((.0065, .004, .008), glow('catch', '#ffe6bd', 5), (-.008, .0165, .010), 8, parent=e); s.b.append((b, k))
            v, f = ball_d((R_*1.16, R_*(.9 if q != hero else 1.12), R_*1.2), 20); v = np.asarray(v); f = [tuple(x) for x in f if min(v[list(x)][:, 2]) > -.001]; l = empty(parent=e); add('lid', v, f, M('skin'), parent=l)
            if lash:
                P = [tube_d(np.array([(R_*1.12*math.sin(a), R_*.92*math.cos(a), 0), (R_*1.75*math.sin(a+.12*q), R_*1.5*math.cos(a), .004)]), np.array([.0013, .0004]), 5) for a in np.linspace(-1.15, 1.15, 9)]; P.append(tube_d(np.array([(R_*1.17*math.sin(a), R_*.93*math.cos(a), 0) for a in np.linspace(-1.4, 1.4, 14)]), np.full(14, .0018), 5)); v, f, _ = merge(P); add('lash', v, f, M('hair'), parent=l)
            s.l.append(l); tube([(q*.056+.030*c, .163-.022*abs(q*.056+.03*c)/.09, .284+.007*(1-c*c)) for c in np.linspace(-1, 1, 7)], .0045 if lash else .0065, M('hair'), 5, parent=h)
    def set(s, o=1, lx=0, lz=0):
        for l in s.l: l.rotation_euler = (lerp(-1.05, .42, o), 0, 0)
        for b, k in s.b: b.location = (lx*.006, 0, lz*.006); k.location = (-.008+lx*.006, .0165, .010+lz*.006)
def blink(t, *at): return 1-sum(math.exp(-((t-a)/.075)**2) for a in at)
def bigwin(y, L, H, z0):
    """giant arched window: glow panel, wooden frame, two sashes that open. returns the sashes."""
    W_ = M('wood'); a = np.linspace(0, pi, 24); top = z0+H-L*.55; add('scr', [(-L, y+3, z0), (L, y+3, z0)]+[(L*math.cos(q), y+3, top+L*.55*math.sin(q)) for q in a], [tuple(range(26))], MATS['scr']); tube([(-L-.1, y, z0-.2), (-L-.1, y, top)]+[(-(L+.1)*math.cos(q), y, top+(L*.55+.1)*math.sin(q)) for q in a]+[(L+.1, y, top), (L+.1, y, z0-.2)], .22, W_, 8); box((2*L+1.6, 1.6, .35), W_, (0, y-.3, z0-.3), .05); SH = []
    for sd in (-1, 1):
        h = empty((sd*L, y, 0)); P = [box_d(L, .12, .16, (-sd*L/2, 0, z)) for z in (z0+.1, z0+H*.27, z0+H*.52, top)]+[box_d(.16, .12, top-z0, (-sd*x, 0, (top+z0)/2)) for x in (.08, L*.5, L-.06)]; v, f, _ = merge(P); add('sash', v, f, W_, False, h); SH.append((h, sd))
    P = [tube_d(np.array([(L*math.cos(q), y+.05, top+L*.55*math.sin(q)), (0, y+.05, top)]), np.array([.07, .07]), 6) for q in (.7, pi/2, pi-.7)]+[box_d(2*L, .14, .18, (0, y+.05, top))]; v, f, _ = merge(P); add('fan', v, f, W_, parent=None); return SH
def lit_town(R, xs, y0=17, y1=24):
    """houses whose windows can be lit one by one -> list of materials"""
    out = []
    for i, x in enumerate(xs): glow('w%d' % i, ('#ffb862', '#ffcf8a', '#ffab5c')[i % 3], 0); house((x, R.uniform(y0, y1), -.1), R.uniform(-.25, .25), R.uniform(1.25, 1.75), win='w%d' % i); out.append(MATS['w%d' % i].node_tree.nodes['E'].inputs[1])
    return out
class Film:
    """ribbon of little lit windows; set(P, S) takes centre points and half-width vectors."""
    VV = np.array([-1, -.80, -.06, .06, .80, 1.])
    def __init__(s, n, step=9):
        s.n = n; mi = [0 if j in (0, 2, 4) or i % step in (0, 1, 5) else 2 for i in range(n-1) for j in range(5)]; s.o = add('film', np.zeros((n*6, 3)), grid_faces(n, 6), [M('film'), M('perf'), M('frame')], mi=mi)
    def set(s, P, S): setv(s.o, (P[:, None]+S[:, None]*s.VV[None, :, None]).reshape(-1, 3))
def reel(loc, r, E=2.2, parent=None):
    """film reel: rim, hub, spokes over a glowing disc. Faces -Y."""
    e = empty(loc, parent=parent); m = mat('reelm', '#d9b98a', .4, .15, 5, .1, 30, metal=.5, haze=False); g = glow('moon', '#ffe3b0', E); a = np.linspace(0, 2*pi, 73); ring = lambda R, w: tube_d(np.stack([R*np.cos(a), 0*a, R*np.sin(a)], 1), np.full(73, w), 10); P = [ring(r, r*.05), ring(r*.24, r*.05), ring(r*.72, r*.02)]
    for i in range(4): q = 2*pi*i/4; P.append(tube_d(np.array([(r*.2*math.cos(q), 0, r*.2*math.sin(q)), (r*math.cos(q), 0, r*math.sin(q))]), np.array([r*.10, r*.05]), 10))
    v, f, _ = merge(P); add('rl', v, f, m, parent=e); q = a[:-1]; add('dsk', [(r*.98*math.cos(x), r*.05, r*.98*math.sin(x)) for x in q], [tuple(range(72))], g, parent=e); return e
def chairs(spots):
    P = []; Q = []
    for x, y, r in spots:
        w = lambda d: xf(d, (x, y, 0), (0, 0, r)); Q += [w(box_d(.52, .46, .07, (0, 0, .46))), w(box_d(.52, .06, .5, (0, -.24, .82)))]
        for a in (-.23, .23): P += [w(box_d(.05, .05, .46, (a, .2, .23))), w(box_d(.05, .05, 1.08, (a, -.24, .54)))]
    v, f, _ = merge(P); add('cl', v, f, M('wood')); v, f, _ = merge(Q); add('cs', v, f, M('velvet'))
def ground(m='stone', z=0): add('gr', [(-80, -20, z), (80, -20, z), (80, 120, z), (-80, 120, z)], [(0, 1, 2, 3)], M(m) if isinstance(m, str) else m)
def town(R, y0=16, y1=34, n=16, gap=0):
    for i in range(n): x = lerp(-17, 17, i/(n-1))+R.uniform(-.6, .6); y = R.uniform(y0, y1); (house((x, y, -.1), R.uniform(-.3, .3), R.uniform(1.0, 1.5)) if abs(x) > gap else None)
def flower(parent, loc=(0, 0, 0), s=.5): return inst(flower_mesh('rose', .5, random.Random(3)), parent, loc, (0, 0, 0), s)
def bulbs(a, b, n, sag, m): 
    P = [np.array(a)*(1-k)+np.array(b)*k-np.array([0, 0, sag*4*k*(1-k)]) for k in np.linspace(0, 1, n)]; tube(P, .012, M('dark'), 5)
    for p in P: ball(.06, m, tuple(p-np.array([0, 0, .07])), 8)
def star_field(n, E, lo, hi, seed=3):
    r = np.random.default_rng(seed); b = np.array([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)], float); f = np.array([(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)]); P = np.stack([r.uniform(-50, 50, n), np.full(n, 105.), r.uniform(lo, hi, n)], 1); S = r.uniform(.03, .13, n); add('st', (P[:, None]+b[None]*S[:, None, None]).reshape(-1, 3), (f[None]+6*np.arange(n)[:, None, None]).reshape(-1, 3), glow('stars', '#ffe9d6', E), False)

# 1. Windows wake one by one; the last and brightest falls on him
def s1():
    cam, bg, cr = start(); ground(); R = random.Random(3); star_field(420, 2, 16, 75); light('AREA', (-5, -5, 6), 100, '#b9a0ff', 4, tgt=(0, 1, .5)); y = 25.5; L, H, z0 = 3.3, 7.4, .7; glow('scr', '#ffcf98', 0); SH = bigwin(y, L, H, z0); box((10.4, 3, 9.6), M('wall2'), (0, y+4.8, 4.6), .1); box((11.2, 2.4, .4), M('tile'), (0, y+.4, 9.55), .08); [box((1.9, .5, 9.6), M('wall2'), (sd*(L+1.35), y+.2, 4.6), .05) for sd in (-1, 1)]
    WN = lit_town(R, (-13.5, -10.6, -7.6, 7.7, 10.8, 13.8)); WN2 = []
    for i, (x, yy) in enumerate(((-3.2, 9.5), (3.5, 10.5), (-4.5, 16), (4.7, 17.5))): glow('n%d' % i, '#ffbd6b', 0); house((x, yy, -.05), (.35 if x < 0 else -.35), 1.35, win='n%d' % i); WN2.append(MATS['n%d' % i].node_tree.nodes['E'].inputs[1])
    b = Boy((0, 0, 0), 0, 1); g = Girl((0, y+1.2, z0), pi, 3.6); key = light('AREA', (0, y-1.5, 5), 0, '#ffcf98', 6, tgt=(0, 0, 1)); sp = light('SPOT', (.0, 12, 7.5), 0, '#ffd6a0', .3, tgt=(0, 0, .8)); sp.data.spot_size = .30; sp.data.spot_blend = .35; back = light('AREA', (-1.5, -4, 3.5), 0, '#ffcf96', 1.5, tgt=(0, 0, 1)); order = [WN2[0], WN[4], WN2[1], WN[1], WN2[3], WN[2], WN[0], WN[3], WN2[2], WN[5]]
    def up(u, t):
        for i, w in enumerate(order): q = smooth(.15+.33*i, .30+.33*i, t); w.default_value = 3.2*q*(1+.05*math.sin(t*9+i*2))
        k = smooth(3.75, 4.5, t); E_('scr')[1].default_value = 1.2*k; key.data.energy = 1500*k; sp.data.energy = 1500*k; back.data.energy = 45*k; g.r.rotation_euler = (0, 0, pi+.12*math.sin(t*.9)); g.hair(t, .2+.1*math.sin(t)); [setattr(h, 'rotation_euler', (0, 0, 0)) for h, sd in SH]
        lk = .55*math.sin(t*1.7)*(1-smooth(2.9, 3.7, t)); fd = 1-smooth(3.6, 4.2, t); b.h.rotation_euler = (.10+.10*k, 0, lk); b.r.rotation_euler = (0, 0, .05*math.sin(t*1.3)); h = smooth(4.6, 5.8, t); n = .03*math.sin(t*9)*fd
        b.arms((-.10-.17*(1-fd), .30-.25*(1-fd), .98+n-.20*(1-fd)), (lerp(.10+.17*(1-fd), .02, h), lerp(.30-.25*(1-fd), .27, h), lerp(.98-n-.2*(1-fd), 1.18, h)), .15)
        q = smooth(0, 7.7, t); aim(cam, (lerp(-2.6, -.5, q), lerp(-9.6, -8.4, q), lerp(1.5, 2.1, q)), (lerp(.3, 0, q), 25, lerp(6.6, 5.6, q)), 42, lerp(16, 18, q), 6)
    return up

# 2. The world watches one window from afar; she steps out of it to him
def s2():
    cam, bg, cr = start(); ground(); R = random.Random(5); star_field(300, 2, 24, 75); light('AREA', (-4, -6, 5), 110, '#b9a0ff', 4, tgt=(0, 1, 1)); sy = 25.5; L, H, z0 = 3.3, 7.4, .7; glow('scr', '#ffcf98', 1.2); SH = bigwin(sy, L, H, z0); box((10.4, 3, 9.6), M('wall2'), (0, sy+4.8, 4.6), .1); box((11.2, 2.4, .4), M('tile'), (0, sy+.4, 9.55), .08); glow('m0', '#ffbd6b', 2.8); house((-5.4, 20.5, -.05), .3, 1.5, win='m0'); house((5.6, 21.5, -.05), -.3, 1.5, win='m0'); [box((1.9, .5, 9.6), M('wall2'), (sd*(L+1.35), sy+.2, 4.6), .05) for sd in (-1, 1)]; [q.__setattr__('default_value', 2.6) for q in lit_town(random.Random(3), (-13.5, -10.6, -7.6, 7.7, 10.8, 13.8))]
    P = []; Q = []; LM = []; cr_ = empty()
    for j in range(15):
        for i in range(-11, 12):
            x = i*.95+R.uniform(-.2, .2)+(.45 if j % 2 else 0); y = 3.4+j*1.35+R.uniform(-.2, .2)
            if abs(x) < 1.35+.02*y: continue
            s = R.uniform(.82, 1.02); P.append(xf(lathe_d([(.02, 0), (.25, 0), (.23, .5), (.17, 1.05), (.19, 1.22), (.06, 1.36), (.02, 1.37)], 12), (x, y, 0), s=s)); Q.append(ball_d((.15*s, .16*s, .18*s), 10, (x, y, 1.53*s))); 
            if R.random() < .5: LM.append(ball_d((.05, .05, .075), 8, (x+.27, y+.1, 1.62*s)))
    v, f, _ = merge(P); add('cb', v, f, mat('crowd', '#4a3557', .9, .5, 2.2, 0), parent=cr_); v, f, _ = merge(Q); add('ch', v, f, M('hair'), parent=cr_); v, f, _ = merge(LM); add('cl', v, f, glow('lamps', '#ffb45a', 7), parent=cr_)
    b = Boy((-.55, 0, 0), 0, 1); g = Girl((0, sy+1.2, z0), pi, 3.6); ge = Eyes(g.h, True); be = Eyes(b.h); gl = light('AREA', (0, 0, 0), 0, '#ffe0b8', 1.5); scl = light('AREA', (0, sy-2, 6), 900, '#ffcf98', 7, tgt=(0, 0, 1)); bm = beam('beam', '#ffd9a0', .012); cone((0, sy-.4, 5), (0, 1.0, .9), 3.6, .9, bm)
    def up(u, t):
        k = smooth(4.1, 6.4, t); y = lerp(sy+1.2, 1.0, k**.8); s = lerp(3.6, .94, k**.8); so = smooth(3.4, 4.5, t); [setattr(h, 'rotation_euler', (0, 0, sd*1.75*so)) for h, sd in SH]; ge.set(blink(t, 1.6, 3.0, 6.9), 0, -.5*(1-k)); be.set(blink(t, 2.2, 7.1)); g.r.location = (lerp(0, .62, smooth(.5, 1, k)), y, z0*(1-smooth(0, .4, k))+.10*math.sin(pi*k)); g.r.scale = (s,)*3; tn = smooth(6.2, 7.4, t); g.r.rotation_euler = (0, 0, lerp(pi, pi*.70, tn)+.06*math.sin(t*1.2)*(1-k)); b.r.rotation_euler = (0, 0, -.5*tn)
        w = smooth(.3, 1.2, t)*(1-smooth(3.2, 4.0, t)); g.arms((lerp(-.26, -.36, w), lerp(.12, .2, w), lerp(.86, 1.62+.05*math.sin(t*5), w)), (.25, .12, .86)); g.hair(t, .35+.15*math.sin(t)+.35*math.sin(pi*k)); g.h.rotation_euler = (.12*(1-k), 0, .1*math.sin(t*.9)*(1-k)); b.h.rotation_euler = (lerp(.20, .02, smooth(4.4, 6.3, t)), 0, -.25*tn)
        a = smooth(5.4, 6.8, t); b.arms((-.27, .05, .78), (lerp(.27, .06, a), lerp(.05, .28, a), lerp(.78, 1.16, a)), .14); cr_.location = (0, 0, -2.4*smooth(4.5, 6.6, t)); E_('lamps')[1].default_value = 7*(1-smooth(4.3, 6.0, t)); E_('scr')[1].default_value = 1.2-.55*smooth(4.4, 6.5, t); E_('beam')[1].default_value = (.022+.05*math.sin(pi*k))*(1+.1*math.sin(t*13))
        gl.location = (-1.1*s, y-1.5*s, 1.9*s); gl.rotation_euler = Vector((1.1*s, 1.5*s, -.8*s)).to_track_quat('-Z', 'Y').to_euler(); gl.data.energy = 58*s*s; gl.data.size = .9*s
        q = smooth(4.2, 8.1, t); q0 = smooth(0, 4.2, t); aim(cam, (lerp(-.2, .3, q), lerp(-8.8, -5.3, q)+.5*q0*(1-q), lerp(2.3, 1.75, q)), (lerp(0, .05, q), lerp(sy, 1.0, q), lerp(5.3, 1.75, q)), 42, lerp(18, 6, q), lerp(6, 3, q))
    return up

# 3. Everything he wants to say unspools from his heart and curls into a question
def s3():
    cam, bg, cr = start(); ground(mat('floor', '#3c2a40', .22, .15, 1.2, .1, 6, spec=.5)); star_field(350, 2, 10, 75); R = random.Random(8); town(R, 24, 38, 14); light('AREA', (-4, -6, 5), 210, '#ffd0a4', 3, tgt=(0, 0, 1)); light('AREA', (4, 5, 5), 180, '#a58cff', 3, tgt=(0, 0, 1)); hl = light('POINT', (-1, .3, 1.2), 0, '#ffc27a', .15); ql = light('AREA', (0, -1.0, 2.8), 0, '#ffcf8f', 2, tgt=(0, 1.2, .8))
    b = Boy((-1.12, .1, 0), -pi/2-.30, 1); g = Girl((1.12, .1, 0), pi/2+.30, .94); be = Eyes(b.h); ge = Eyes(g.h, True); n = 420; F = Film(n); K = np.linspace(0, 1, n); hx = np.array([-1.0, .28, 1.12]); dot = empty((.0, 2.4, .62)); dr = reel((0, 0, 0), .27, 3, dot)
    # loops round the pair
    th = K*2*pi*3.6; r = .25+K*2.0; A = np.stack([-.95+r*np.cos(th+.4)*(.55+.45*K)+K*.9, .5+1.3*K+.9*np.sin(th+.4)*K**.5, 1.15+.55*np.sin(th*1.5+1)*K+.45*K], 1); A[0] = hx
    q = np.linspace(0, 1, n); a = pi*1.02-q*pi*1.42; arc = np.stack([.78*np.cos(a), 0*a, 2.52+.70*np.sin(a)], 1); m = int(n*.74); a2 = np.linspace(0, 1, m); a = pi*1.02-a2*pi*1.45; top = np.stack([.74*np.cos(a), 0*a, 2.55+.66*np.sin(a)], 1); e = top[-1]; tl = spline([tuple(e), (.16, 0, 1.93), (.03, 0, 1.62), (0, 0, 1.18)], n-m+1)[1:]; Q = np.vstack([top, tl]); Q[:, 1] = 2.4; Q[:, 0] += 0
    def up(u, t):
        grow = smooth(.2, 4.0, t)**.9; mo = smooth(3.9, 5.4, t); k = np.minimum(K, grow); idx = k*(n-1); i0 = idx.astype(int); fr = (idx-i0)[:, None]; i1 = np.minimum(i0+1, n-1); P = A[i0]*(1-fr)+A[i1]*fr
        P = P+np.stack([.05*np.sin(k*22-t*2), .05*np.cos(k*17-t*1.6), .06*np.sin(k*26-t*2.4)], 1)*np.minimum(1, k*6)[:, None]; T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]+1e-6; up_ = np.array([.15, -.35, .92]); S1 = np.cross(T, np.cross(up_, T)); S1 = np.tile(up_, (n, 1))-T*(T@up_)[:, None]; S1 /= np.linalg.norm(S1, axis=1)[:, None]+1e-6
        Qw = Q+np.stack([.02*np.sin(K*9-t*1.6), 0*K, .02*np.cos(K*8-t*1.3)], 1); T2 = np.gradient(Qw, axis=0); T2 /= np.linalg.norm(T2, axis=1)[:, None]+1e-6; S2 = np.stack([-T2[:, 2], 0*K, T2[:, 0]], 1); mk = np.clip(mo*1.6-.6*(1-K), 0, 1)[:, None]; mk = mk*mk*(3-2*mk); S = S1*(1-mk)+S2*mk*np.sign((S1*S2).sum(1))[:, None]; S /= np.linalg.norm(S, axis=1)[:, None]+1e-6; F.set(P*(1-mk)+Qw*mk, S*np.minimum(.02+k*2, .14+.06*mk[:, 0])[:, None])
        d = smooth(5.0, 5.7, t); dot.scale = (max(.001, d*(1+.25*math.sin(pi*d))),)*3; dr.rotation_euler = (0, -t*1.2, 0); hl.data.energy = 24*smooth(.1, .8, t)*(1-.6*mo); ql.data.energy = 90*smooth(4.8, 6, t)
        fg = smooth(4.6, 5.4, t); wr = .025*math.sin(t*10)*fg; aw = smooth(5.0, 5.5, t)*(1-smooth(6.7, 7.2, t)); be.set(blink(t, 1.1, 2.9, 4.9, 5.2, 7.4), 0, -aw); ge.set(blink(t, 2.0, 5.8), 0, 0)
        sp = smooth(.4, 1.4, t)*(1-smooth(3.8, 4.8, t)); b.arms((lerp(lerp(-.27, -.05, fg), -.2, sp), lerp(lerp(.05, .30, fg), .12, sp), lerp(lerp(.78, .98+wr, fg), .86, sp)), (lerp(.06, .30, sp), lerp(.30, .40, sp), lerp(lerp(1.12, 1.0-wr, fg), 1.20+.05*math.sin(t*4), sp)), .15); b.h.rotation_euler = (lerp(.02, -.32, aw), 0, .25*smooth(5.4, 6.4, t)); g.h.rotation_euler = (.08*smooth(1, 3, t)+.14*smooth(5.2, 6.4, t), .12*smooth(5.6, 7, t), -.2*smooth(5.2, 6.4, t)); g.arms((-.16, .28, .92), (.16, .28, .92)); g.hair(t, .25+.12*math.sin(t*1.2))
        q = smooth(0, 8, t); aim(cam, (lerp(-.8, .3, q), lerp(-5.8, -6.9, q), lerp(1.5, 1.7, q)), (0, .6, lerp(2.05, 2.25, q)), 42, lerp(6.0, 7.6, q), 3.6)
    return up

# 4. In dreams he says it every night; awake, the flower stays behind his back
def s4():
    cam, bg, cr = start(); ground(mat('floor', '#3c2a40', .22, .15, 1.2, .1, 6, spec=.5)); star_field(350, 2, 10, 75); amb = light('AREA', (0, -7, 6), 200, '#ffd2a8', 4, tgt=(0, 0, 1)); amb.data.energy = 0; FR = []; fx = [-15.6, -11.6, -7.6, -3.6]; hw, hh = 1.32, 1.9
    AC = [((-.15, .45, 1.10), (.15, .48, 1.16), .42, 1), ((-.45, .20, 1.75), (.45, .20, 1.75), .62, 0), ((-.10, .52, 1.12), (.10, .52, 1.12), .36, 0), ((.0, .30, 1.15), (.35, .45, 1.45), .5, 1)]
    for i, x in enumerate(fx):
        e = empty((x, 1.0, 0)); g_ = glow('fr%d' % i, ('#ffc98a', '#f7a9b8', '#ffd9a0', '#c9b0ff')[i], 0); add('bk', [(-hw, .75, .18), (hw, .75, .18), (hw, .75, .18+2*hh-.4), (-hw, .75, .18+2*hh-.4)], [(0, 1, 2, 3)], g_, parent=e); box((2*hw+.9, 1.7, .14), M('wood'), (0, -.02, .09), .03, parent=e); box((2*hw+.5, 1.4, .22), M('film'), (0, .1, 2*hh-.1), .02, parent=e)
        for sd in (-1, 1): box((.26, 1.4, 2*hh), M('film'), (sd*(hw+.12), .1, hh), .02, parent=e); sh = empty((sd*(hw+.22), -.62, 0), (0, 0, -sd*.55), parent=e); v, f, _ = merge([box_d(.62, .06, .09, (sd*.31, 0, z)) for z in (.24, 1.0, 1.85, 2.7, 3.5)]+[box_d(.08, .06, 3.3, (sd*x, 0, 1.87)) for x in (.04, .58)]); add('sh', v, f, M('wood'), False, sh)
        l, r, dx, fw = AC[i]; bb = Boy((-dx, .05, .16), -pi/2-.2, .92, parent=e); Eyes(bb.h).set(1); bb.arms(l, r, .1); gg = Girl((dx, .05, .16), pi/2+.2, .87, parent=e, strands=16); Eyes(gg.h, True).set(1); gg.arms(*(((-.2, .35, 1.1), (.2, .35, 1.1)) if i != 1 else ((-.42, .2, 1.7), (.42, .2, 1.7)))); gg.hair(i, .35); 
        if fw: flower(bb.r, (r[0], r[1]+.05, r[2]-.18), .75)
        pl = light('AREA', (0, -1.1, 3.0), 0, '#ffe0b8', 1.2); pl.parent = e; pl.rotation_euler = Vector((0, 1.1, -2)).to_track_quat('-Z', 'Y').to_euler(); FR.append((g_, pl, gg, bb, e))
    b = Boy((.75, .5, 0), -pi/2-.28, 1); g = Girl((2.35, .5, 0), pi/2+.28, .94); be = Eyes(b.h); ge = Eyes(g.h, True); tw = lit_town(random.Random(6), (-5.5, -2.4, .4, 3.4, 6.2, 9), 17, 22); front = light('AREA', (1.2, -4.5, 2.6), 0, '#ffd6a8', 1.5, tgt=(1.5, .5, 1.3)); fl = flower(b.r, (0, 0, 0), .85); sp = light('SPOT', (.8, -3.6, 6.5), 0, '#ffd6a0', .5, tgt=(1.55, .5, .7)); sp.data.spot_size = .52; sp.data.spot_blend = .6; rim = light('AREA', (3.5, 4.5, 4), 60, '#a58cff', 2, tgt=(1.5, .5, 1))
    def up(u, t):
        q = smooth(-.8, 4.4, t); cx = lerp(-16.2, 1.55, q); D = lerp(5.8, 5.7, q)-.55*smooth(5.5, 9, t); aim(cam, (cx-.35*(1-q), .5-D, 1.7), (cx+.25*(1-q), 1, 2.05), 42, D, 3.6)
        for i, (gm, pl, gg, bb, e) in enumerate(FR):
            on = smooth(-.4+.45*i, .0+.45*i, t)*(1-smooth(5.4+.3*i, 5.7+.3*i, t)); gm.node_tree.nodes['E'].inputs[1].default_value = 1.0*on*(1+.05*math.sin(t*15+i)); pl.data.energy = 70*on; gg.hair(t+i, .35+.12*math.sin(t*1.5+i))
            e.location[2] = .03*math.sin(t*1.2+i)
            if i == 1: bb.r.rotation_euler[2] = -pi/2-.2+.18*math.sin(t*2.6); gg.r.rotation_euler[2] = pi/2+.2-.18*math.sin(t*2.6)
        dim = smooth(7.3, 9.5, t); sp.data.energy = 900*smooth(2.4, 3.8, t)*(1-.90*dim); rim.data.energy = 60*(1-.7*dim); E_('perf')[1].default_value = 1.6*(1-.85*smooth(5.6, 7, t)); E_('stars')[1].default_value = 2*(1-.75*dim); bg.inputs[1].default_value = .9*(1-.72*dim)
        for i, w in enumerate(tw): w.default_value = 2.6*(1-smooth(6.6+.28*i, 6.8+.28*i, t))
        front.data.energy = 55*smooth(2.4, 3.8, t)*(1-.95*dim); lk = smooth(5.6, 6.1, t)*(1-smooth(7.0, 7.4, t)); be.set(blink(t, 3.9, 4.9, 5.6, 5.85, 7.7), 0, -lk); ge.set(blink(t, 4.5, 6.6, 8.2)); nk = smooth(3.2, 3.7, t)*(1-smooth(4.3, 4.8, t))+smooth(6.4, 6.9, t)*(1-smooth(7.8, 8.4, t))
        a = smooth(4.4, 5.3, t)*(1-smooth(5.7, 6.5, t))+.35*smooth(6.9, 7.4, t)*(1-smooth(7.6, 8.4, t)); H = np.array([lerp(.10, .34, a), lerp(-.27, .30, a), lerp(.92, 1.02, a)]); b.arms((lerp(-.26, -.13, nk), lerp(.06, -.02, nk), lerp(.79, 1.50+.02*math.sin(t*11), nk)), tuple(H), .20); fl.location = (H[0], H[1]-.05*(1-a), H[2]-.10); b.r.location[0] = .75+.13*a; b.h.rotation_euler = (-.02-.30*lk, 0, .05*math.sin(t*.8)); g.h.rotation_euler = (.04, .14*smooth(5.2, 6.4, t), .1*math.sin(t*.7)); g.hair(t, .24+.1*math.sin(t*1.1)); g.arms((-.15, .28, .93), (.15, .28, .93))
    return up

# 5. Their eyes meet, and one unbroken move goes into the window reflected in hers
def tiny_mats(root, k):
    """copies materials with bump scaled down, so miniature copies keep their surface"""
    done = {}; todo = [root]
    while todo:
        o = todo.pop(); todo += list(o.children)
        if o.type != 'MESH': continue
        o.data = o.data.copy()
        for i, m in enumerate(o.data.materials):
            if m.name not in done:
                c = m.copy(); done[m.name] = c
                for n in c.node_tree.nodes:
                    if n.type == 'BUMP': n.inputs['Distance'].default_value *= k; n.inputs['Strength'].default_value *= .5
            o.data.materials[i] = done[m.name]
def s5():
    from scipy.interpolate import PchipInterpolator
    cam, bg, cr = start(); cam.data.clip_start = .002; ground(mat('floor', '#3c2a40', .22, .15, 1.2, .1, 6, spec=.5)); star_field(350, 2, 10, 75); tw = lit_town(random.Random(6), (-9, -6.2, -3.2, 0, 3, 6, 9), 15, 20)
    for i, (x, y, rt) in enumerate(((10.5, 5.5, -1.0), (9.5, 9.5, -.8), (4.6, 9.0, -.3))): glow('e%d' % i, '#ffc070', 2.4); house((x, y, -.05), rt, 1.7, win='e%d' % i)
    b = Boy((-.78, 0, 0), -pi/2-.1, 1); be = Eyes(b.h); g = Girl((.70, 0, 0), pi/2+.40, .94); ge = Eyes(g.h, True, hero=-1); fl = flower(b.r, (0, 0, 0), .85); key = light('AREA', (-1.6, -3.4, 2.7), 0, '#ffd2a0', 1.6, tgt=(.4, 0, 1.4)); rim = light('AREA', (3, 3.5, 3.4), 90, '#a58cff', 2, tgt=(.2, 0, 1.2)); win = light('AREA', (-2.6, 2.6, 2.6), 0, '#ffb870', 1.4, tgt=(.4, 0, 1.3))
    # the eye that holds a world
    K = .0064; eye = empty((-.056, .152, .234), (0, 0, .30), parent=g.h); blk = mat('bead', '#130c10', .06, .1, 3, 0, spec=.8, haze=False); a = np.linspace(0, 2*pi, 49); tube(np.stack([.0245*np.cos(a), .006+0*a, .0262*np.sin(a)], 1), .0026, blk, 8, parent=eye); v, f = ball_d((.0262, .0262*.72, .028), 28); v = np.asarray(v); f = [tuple(x) for x in f if max(v[list(x)][:, 1]) < .0075]; add('bowl', v, f, blk, parent=eye); q = a[:-1]; add('sky', [(.0250*math.cos(x), .0068, .0268*math.sin(x)) for x in q], [tuple(range(48))], glow('isky', '#33214f', .55), parent=eye)
    w = empty((0, .0115, -1.12*K), (0, 0, pi), (K, K*.30, K), eye); hw, z1 = 1.08, 1.62; n = 20; arc = [(hw*math.cos(x), 1.2, z1+.62*math.sin(x)) for x in np.linspace(0, pi, n)]; add('pane', [(-hw, 1.2, .12), (hw, 1.2, .12)]+arc, [tuple(range(n+2))], glow('ipane', '#ffbe72', 1.05), parent=w); wd = M('wood'); tube([(-hw, 1.1, .1)]+arc[::-1]+[(hw, 1.1, .1)], .075, wd, 8, parent=w); v, f, _ = merge([box_d(.07, .1, 1.75, (0, 1.1, 1.0)), box_d(2*hw, .1, .06, (0, 1.1, .95)), box_d(2*hw, .1, .08, (0, 1.1, z1)), box_d(2*hw+.7, 1.6, .10, (0, .3, .05))]+[tube_d(np.array([(0, 1.1, z1), (hw*math.cos(x), 1.1, z1+.62*math.sin(x))]), np.array([.03, .03]), 6) for x in (.8, pi/2, pi-.8)]); add('mull', v, f, wd, False, w)
    B2 = Boy((-.40, 0, .10), -pi/2-.35, .92, parent=w); G2 = Girl((.40, 0, .10), pi/2+.35, .87, parent=w, strands=18); Eyes(B2.h).set(.9); Eyes(G2.h, True).set(.9); f2 = flower(B2.r, (.02, .46, .98), .8); R = random.Random(2); st = glow('istar', '#ffe9c8', 2.2); [ball((.022, .02, .022), st, (R.uniform(-2.2, 2.2), 1.6, R.uniform(2.45, 3.9)), 6, parent=w) for _ in range(34)]; il = light('POINT', (0, 0, 0), 0, '#ffd9a8', .25*K); il.parent = w; il.location = (-.2, -4.5, 2.3); tiny_mats(w, K)
    KT = np.array([(0, 5.6), (1.0, 4.9), (2.0, 1.75), (2.9, .75), (3.45, .20), (3.95, .060), (4.6, .0415), (6.2, .0360)]); LD = PchipInterpolator(KT[:, 0], np.log(KT[:, 1])); pet = [(ball((.012, .004, .016), M('rose'), (0, 0, 0), 8), R.uniform(-1.6, 1.6), R.uniform(-1.2, 1.6), R.random()*6.28) for _ in range(22)]
    def up(u, t):
        on = smooth(0, .55, t); key.data.energy = 85*on; win.data.energy = 110*on
        for i, x in enumerate(tw): x.default_value = 2.6*smooth(.05+.12*i, .15+.12*i, t)
        for i in range(3): E_('e%d' % i)[1].default_value = 2.4*smooth(.1+.15*i, .3+.15*i, t)
        lo = 1-smooth(.35, .95, t); g.h.rotation_euler = (-.24*lo+.03, .05, -.10*lo); ge.set((lerp(.45, .86, 1-lo)+.95*smooth(2.95, 3.7, t))*(blink(t, 1.45)), 0, 0); g.hair(t, .26+.1*math.sin(t*1.2)); g.arms((-.15, .28, .93), (.15, .28, .93)); a = smooth(1.0, 2.4, t); be.set(blink(t, .7, 1.9), 0, 0); b.h.rotation_euler = (.0, 0, .04*math.sin(t)); H = (lerp(.12, .14, a), lerp(-.27, .34, a), lerp(.90, .98, a)); b.arms((-.26, .06, .79), H, .2); fl.location = (H[0], H[1]+.03, H[2]-.10)
        sw = .10*math.sin(t*1.5); B2.r.rotation_euler = (0, 0, -pi/2-.35+sw*.5); G2.r.rotation_euler = (0, 0, pi/2+.35+sw*.5); B2.arms((-.12, .40, 1.0), (.10, .46, 1.10)); G2.arms((-.10, .40, 1.06), (.12, .42, 1.02)); B2.h.rotation_euler = (-.06, .10, 0); G2.h.rotation_euler = (.08, .10, 0); G2.hair(t, .22+.1*math.sin(t*1.4)); il.data.energy = 170*K*K; 
        for o, x, y, ph in pet: o.location = (x+.2*math.sin(t*.7+ph), y+.9, (2.6+ph*.35-t*.3) % 2.7); o.rotation_euler = (t+ph, t*.7, ph)
        bpy.context.view_layer.update(); mw = eye.matrix_world; e = np.array((mw @ Vector((0, .0115, 0)))[:]); d = np.array((mw.to_3x3() @ Vector((0, 1, 0)))[:]); d /= np.linalg.norm(d); D = float(np.exp(LD(min(t, 6.2)))); k = smooth(.7, 2.5, t); fr = np.array([-.12, -1, .02]); v = fr*(1-k)+d*k; v /= np.linalg.norm(v); up_ = np.array([0, 0, 1.]); T = np.array([0, 0, 1.92])*(1-k)+e*k+up_*(.10*D*k); aim(cam, tuple(T+v*D), tuple(T), 42, D, 3.2*max(1, 1/D)**1.35)
    return up
def s5_reflection():
    """Only the world inside her eye, framed full screen: compose5.py grows it out of the small iris, so the film never shows a giant eye."""
    up0 = s5(); cam = bpy.context.scene.camera; bowl = [o for o in bpy.data.objects if o.name.startswith('bowl')][0]; eye = bowl.parent
    def inside(o):
        while o: 
            if o == eye: return True
            o = o.parent
    for o in bpy.data.objects:
        if o.type in ('MESH', 'CURVE') and not inside(o): o.hide_render = True
    for o in eye.children:
        if o.type in ('MESH', 'CURVE'):
            if o.name.startswith('sky'): o.scale = (6, 1, 6)
            else: o.hide_render = True
    w = [o for o in bpy.data.objects if o.name.startswith('pane')][0].parent
    for o in w.children:
        if o.type == 'MESH' and o.location.y > 1.5 and o.location.z > 3.12: o.hide_render = True   # keep stars clear of the lyrics
    def up(u, t):
        up0(u, t); bpy.context.view_layer.update(); mw = eye.matrix_world; e = np.array((mw @ Vector((0, .0115, 0)))[:]); d = np.array((mw.to_3x3() @ Vector((0, 1, 0)))[:]); d /= np.linalg.norm(d); D = lerp(.050, .0360, smooth(2.2, 7.0, t)); T = e+np.array([0, 0, .10*D]); aim(cam, tuple(T+d*D), tuple(T), 42, D, 3.2*(1/D)**1.35)
    return up
SCENES = [s1, s2, s3, s4, s5, s5_reflection]
