"""A forgotten courtyard under a full moon: bare tree, old wall, a swing made for two.
+y = towards the moon (and the viewer), the wall stands behind at y = -.95. Screen left is +x in front views."""
from people9 import *
from archi import bx, col_d
TAU = 2*pi; WY = -.95; ZP = 1.93; SX = .40; SZ = .24      # wall plane, swing pivot, rope half distance, seat top
MD = nrm((.22, 1, .175))                                   # direction of the moon
def mats10():
    f = flat; timber('plank', '#7a4a2e', '#a57a52', .62); timber('bark', '#5d4a40', '#7f6a5a', .7, (7, 7, 1.2)); f('rope10', '#b89a6a', .9, .2, 40, .9); cloth('seat10', '#8e2f38', '#d9a54a', 26, .6, .03)
    plaster('ruin', '#8f8d8c', '#80503e', '#75868a', .47, .55); sandstone('cop', '#8f8478', '#6a5d56', .5, .3, .006)
    f('bl0', '#f6c9cf', .6, .08, 6, .1, trans=.45); f('bl1', '#fbeae0', .6, .06, 6, .1, trans=.45); f('bl2', '#e98a4a', .65, .12, 9, .1, trans=.35); f('pist', '#e8b440', .6, .1); f('lf0', '#4f7d4a', .6, .2, 6, .2, trans=.35); f('lf1', '#6d9a55', .6, .2, 6, .2, trans=.35); f('dryl', '#8a6242', .85, .25, 9, .3, trans=.2); f('vinew', '#5f4a3a', .9, .2, 9, .4)
    f('sil', '#2a3040', .95, .1, 2, 0); f('sil2', '#3d4658', .95, .1, 2, 0); glow('star10', '#fff0cf', 3.2); glow('flame10', '#ffb04a', 7); f('clay10', '#a4552f', .8, .15, 9, .3)
    # cracked earth
    m, n, l = surf._start('earth'); mt = surf._math; g = n.new('ShaderNodeNewGeometry'); ob = g.outputs['Position']; w = surf._noise(n, l, ob, 3.1, 3); mv = n.new('ShaderNodeVectorMath'); mv.operation = 'ADD'; l.new(ob, mv.inputs[0]); l.new(mt(n, l, 'MULTIPLY', w, .16), mv.inputs[1]); v = n.new('ShaderNodeTexVoronoi'); v.feature = 'DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value = 5.2; l.new(mv.outputs[0], v.inputs['Vector']); d = v.outputs['Distance']; cr = surf._ramp(n, l, d, [(.0, (0, 0, 0)), (.045, (1, 1, 1))]); big = surf._noise(n, l, ob, 1.4, 4); c = surf._ramp(n, l, big, [(.3, '#66564b'), (.68, '#8f7a66')]); c = surf._mix(n, l, cr, '#4a392f', c); dd = n.new('ShaderNodeVectorMath'); dd.operation = 'DISTANCE'; l.new(ob, dd.inputs[0]); dd.inputs[1].default_value = (-.16, .18, 0); GR = n.new('ShaderNodeValue'); GR.name = 'spring'; GR.outputs[0].default_value = 0; k_ = mt(n, l, 'SUBTRACT', GR.outputs[0], mt(n, l, 'ADD', dd.outputs['Value'], mt(n, l, 'MULTIPLY', w, 1.4))); rk = surf._ramp(n, l, k_, [(0., (0, 0, 0)), (.9, (1, 1, 1))]); gn = surf._ramp(n, l, surf._noise(n, l, ob, 9, 5), [(.35, '#31502f'), (.65, '#5f8444')]); c = surf._mix(n, l, mt(n, l, 'MULTIPLY', rk, .88), c, gn); fine = surf._noise(n, l, ob, 38, 4); surf._pbr(m, n, l, c, mt(n, l, 'ADD', cr, mt(n, l, 'MULTIPLY', fine, .35)), .95, .7, .02)
    # the moon's face
    m, n, l = surf._start('moon10'); tc = n.new('ShaderNodeTexCoord'); a = surf._noise(n, l, tc.outputs['Object'], .55, 5, .55); c = surf._ramp(n, l, a, [(.40, '#c9c3b4'), (.58, '#fff6e2')]); e = n.new('ShaderNodeEmission'); l.new(c, e.inputs[0]); e.inputs[1].default_value = 1.9; finish(m, e.outputs[0], False)
from kit import finish
class Grow:
    """many small things, each opening at its own moment: P centres, t0 start times, dur; parts are (V about its centre, F)"""
    def __init__(s, items, mats, dur=.55, parent=None):
        V, F, C, t0, mi, o = [], [], [], [], [], 0
        for c, t, parts in items:
            for v, f, m in parts: v = A3(v); V.append(v); C.append(np.repeat(A3(c)[None], len(v), 0)); t0.append(np.full(len(v), t)); F += [tuple(i+o for i in q) for q in f]; mi += [m]*len(f); o += len(v)
        s.V, s.C, s.t = np.vstack(V), np.vstack(C), np.concatenate(t0); s.d = dur; s.o = add('grow', s.V+s.C, F, [M(k) for k in mats], True, parent, mi=mi)
    def set(s, T):
        u = np.clip((T-s.t)/s.d, 0, 1); k = 1+2.2*(u-1)**3+1.2*(u-1)**2; k = np.where(u <= 0, 0, k); s.o.hide_render = bool(u.max() <= 0); setv(s.o, s.C+s.V*k[:, None]) if not s.o.hide_render else None
def blossom(R, r, m=0, n=5, cup=.35, core=4):
    """one cupped flower, axis = random near z"""
    P = []; ax = nrm((R.uniform(-.8, .8), R.uniform(-.2, 1.), R.uniform(-.2, 1))); x = nrm(np.cross(ax, (.3, .2, 1))); y = np.cross(ax, x); B = np.stack([x, y, ax], 1); a0 = R.uniform(0, TAU)
    for i in range(n):
        a = a0+TAU*i/n; V = []
        for t, w in ((0, .10), (.40, .36), (.78, .42), (1., .16)):
            for q in (-1, 0, 1): V.append((r*(t*math.cos(a)-q*w*math.sin(a)), r*(t*math.sin(a)+q*w*math.cos(a)), r*(cup*t*t+.10*abs(q))))
        P.append((A3(V) @ B.T, grid_faces(4, 3), m))
    v, f = ball_d(r*.17, 6); P.append(((A3(v)+(0, 0, r*.10)) @ B.T, f, core)); return P
def leaf(R, L, m=2):
    a, e = R.uniform(0, TAU), R.uniform(-.2, .9); d = A3((math.cos(a)*math.cos(e), math.sin(a)*math.cos(e), math.sin(e))); s_ = nrm(np.cross(d, (0, 0, 1))); V = [d*L*t+s_*q*w*L+A3((0, 0, -.12*L*t*t)) for t, w in ((0, .03), (.35, .20), (.7, .17), (1, .01)) for q in (-1, 0, 1)]; return (V, grid_faces(4, 3), m)
def tuft(R, h, m=2, n=7):
    P = []
    for i in range(n):
        a = R.uniform(0, TAU); q = R.uniform(.2, .55)*h; H_ = h*R.uniform(.6, 1.1); s_ = A3((-math.sin(a), math.cos(a), 0)); V = [A3((math.cos(a)*q*t*t, math.sin(a)*q*t*t, H_*t))+s_*w*k*h for t, w in ((0, .055), (.4, .05), (.75, .032), (1, .004)) for k in (-1, 1)]; P.append((V, grid_faces(4, 2), m+(i % 2)))
    return P
def bare_tree():
    """old trunk on the right of the picture; one strong limb carries the swing. returns tips for the blossoms"""
    R = random.Random(8); P = []; tips = []
    K = spline([(-1.02, -.52, -.05), (-.98, -.52, .35), (-1.06, -.50, .80), (-.98, -.42, 1.25), (-.80, -.25, 1.62), (-.42, -.04, 1.90), (.02, .0, 1.97), (.46, .02, 1.99), (.86, -.02, 2.13), (1.20, -.05, 2.36)], 60); r = np.interp(np.linspace(0, 1, 60), [0, .04, .15, .45, .6, .8, 1], [.17, .125, .10, .075, .058, .042, .016]); r = r*(1+.06*np.sin(np.arange(60)*1.3)); P.append(tube_d(K, r, 14)); tr = K
    def grow(p, d, L, r0, dep):
        d = nrm(d); q = [p]; 
        for i in range(4): d = nrm(d+A3([R.uniform(-.35, .35) for _ in range(3)])+A3((0, 0, .10))); q.append(q[-1]+d*L/4)
        C = spline(q, 12); P.append(tube_d(C, np.linspace(r0, r0*.45, 12), 7)); tips.extend(C[4::2] if dep else [*C[2::2]])
        if dep:
            for k in range(3): i = R.choice((5, 7, 9, 11)); grow(C[i], d+A3([R.uniform(-.95, .95) for _ in range(3)]), L*R.uniform(.50, .72), r0*.52, dep-1)
    for i, dv in ((16, (-.6, .2, .6)), (22, (.2, -.6, .9)), (26, (-.7, .1, .9)), (30, (.0, -.5, 1)), (34, (.25, .1, 1)), (38, (.3, -.6, .8)), (42, (.2, .5, .7)), (46, (.1, -.4, 1)), (50, (.6, .3, .8)), (54, (.3, -.3, 1)), (58, (.9, 0, .5))): grow(K[i], A3(dv), R.uniform(.50, .74), r[i]*.52, 2)
    v, f, _ = merge(P); add('tree10', v, f, M('bark')); v, f, _ = merge([tube_d(spline([(-1.02, -.52, .10), (-1.02+.22*math.cos(a), -.52+.22*math.sin(a), .03), (-1.02+.42*math.cos(a+.3), -.52+.42*math.sin(a+.3), -.03)], 8), np.linspace(.06, .018, 8), 7) for a in (.2, 1.3, 2.4, 3.6, 5.1)]); add('roots', v, f, M('bark')); return tips, K
def wall():
    R = random.Random(3); P = []; W, C_ = 0, 1; n = 26; xs = np.linspace(-2.6, 2.6, n+1)
    top = [1.20+.05*math.sin(i*1.1)+(-.30 if i in (3, 4, 21, 22) else -.16 if i in (2, 5, 20, 23) else 0)+R.uniform(-.018, .018) for i in range(n+1)]
    V = [(x, WY+dy, z) for dy in (0, -.16) for i, x in enumerate(xs) for z in (-.1, top[i])]; k = 2*(n+1); F = [(2*i+2, 2*i, 2*i+1, 2*i+3) for i in range(n)]+[(2*i+1, k+2*i+1, k+2*i+3, 2*i+3) for i in range(n)]; add('wall10', V, F, M('ruin'), False)
    for i in range(6, 20): b = R.uniform(-.006, .012); P.append(bx(C_, .198, .22, .050, (xs[i]+xs[i+1])/2, WY-.07+b, (top[i]+top[i+1])/2+.018+b))
    # low plinth, a thin raised panel frame, two cusped blind arches left and right
    P += [bx(C_, .26, .07, .085, -2.47+.265*i, WY+.03, .035) for i in range(19)]
    for q in (-1, 1):
        cx = q*1.02; A_ = [(cx-.26, .12), (cx-.26, .55)]
        for j in range(5): a0 = pi-pi*j/5; a1 = pi-pi*(j+1)/5; A_ += [(cx+.26*math.cos(a)-.045*math.sin(pi*t)*math.cos(a), .55+.34*math.sin(a)-.045*math.sin(pi*t)*math.sin(a)) for t in np.linspace(0, 1, 6)[1:] for a in (a0+(a1-a0)*t,)]
        A_ += [(cx+.26, .12)]; P.append((*tube_d(np.array([(x, WY+.004, z) for x, z in A_]), .020, 8), C_)); V = [(cx, WY+.006, .45)]+[(x, WY+.006, z) for x, z in A_]; add('arch', V, [(0, i+1, i) for i in range(1, len(A_))], M('ruind'), False)
    v, f, mi = merge(P); add('cop10', v, f, [M('ruin'), M('cop')], False, mi=mi).modifiers.new('b', 'BEVEL').width = .006
    # lamp shelf with one small clay diya
    D = A3((.47, WY+.055, .70)); add('shelf', *box_d(.17, .13, .022, (D[0], D[1], D[2]-.012)), M('cop'), False); add('diya', *lathe_d([(.001, 0), (.020, 0), (.036, .016), (.040, .024), (.034, .022), (.012, .012), (.001, .012)], 22), M('clay10'), loc=tuple(D)); fl = ball((.0085, .0085, .021), M('flame10'), tuple(D+A3((0, .028, .043))), 12); return D+A3((0, .028, .050)), fl
def vines():
    """dead creeper on the wall; returns points for flowers"""
    R = random.Random(21); P = []; pt = []
    for x0, dx, h in ((-.70, .10, 1.15), (-.72, -.30, 1.02), (.80, -.22, 1.18), (.74, .34, 1.1), (-1.5, .3, .9), (1.55, -.3, .8)):
        q = [(x0+dx*t+.05*math.sin(t*9+x0*5), WY+.012, h*t) for t in np.linspace(0, 1, 9)]; C = spline(q, 40); P.append(tube_d(C, np.linspace(.013, .004, 40), 6)); pt += list(C[4::2])
        for i in range(7): c = C[R.randint(8, 38)]; a = R.uniform(-.4, pi+.4); L = R.uniform(.10, .26); a = a if not (c[0] < -.4 and c[0] > -.8 and c[2] < .80 and math.cos(a) > 0) else pi-a; S_ = spline([c, c+A3((math.cos(a)*L*.5, .010, math.sin(a)*L*.45)), c+A3((math.cos(a+.5)*L, .004, math.sin(a+.5)*L))], 9); P.append(tube_d(S_, np.linspace(.005, .0016, 9), 5)); pt += list(S_[2::2])
    v, f, _ = merge(P); add('vine', v, f, M('vinew')); return pt
class Swing:
    """everything on it hangs from piv; local frame = world frame when it is still"""
    def __init__(s):
        s.piv = empty((0, 0, ZP)); s.r = empty((0, 0, -ZP), parent=s.piv); P = [bx(0, 2*SX+.12, .062, .026, 0, y, SZ-.030) for y in (-.100, -.034, .034, .100)]+[bx(0, .045, .28, .022, x, 0, SZ-.052) for x in (-SX+.02, SX-.02)]; v, f, _ = merge(P); add('plank10', v, f, M('plank'), False, s.r).modifiers.new('b', 'BEVEL').width = .005
        nx, ny = 33, 13; V = [(a*(SX-.035), b*.118, SZ-.017+.021*((1-abs(a)**8)*(1-abs(b)**6))**.4+.0015*math.sin(a*30)) for a in np.linspace(-1, 1, nx) for b in np.linspace(-1, 1, ny)]; s.cv = A3(V); s.cu = add('cush10', V, grid_faces(nx, ny), M('seat10'), parent=s.r)
        s.ro = [add('rope10', np.zeros((40*7, 3)), grid_faces(40, 7, True), M('rope10'), parent=s.r) for _ in range(4)]; v, f, _ = merge([tube_d(np.array([(x+.020*math.cos(a), y, SZ-.030+.020*math.sin(a)) for a in np.linspace(0, TAU, 14)]), .005, 6) for x in (-SX-.045, SX+.045) for y in (-.10, .10)]); add('rings', v, f, M('brass'), parent=s.r)
    def set(s, T, ang=0, roll=0, dip=0):
        """dip 0..1: the empty half takes a person's weight"""
        s.piv.rotation_euler = (ang, roll, 0); s.dip = dip; k = np.linspace(0, 1, 40)
        for i, (q, y) in enumerate(((-1, -.10), (-1, .10), (1, -.10), (1, .10))): a, b = A3((q*(SX+.045), y, SZ-.010)), A3((q*(SX+.03), y*.12, ZP-.02)); C = a[None]*(1-k[:, None])+b[None]*k[:, None]; w = np.stack([np.cos(k*150+i), np.sin(k*150+i), 0*k], 1)*.0016; setv(s.ro[i], tube_v(C+w, .0088, 7))
        V = s.cv.copy(); g = np.exp(-((V[:, 0]+.16)/.085)**2-((V[:, 1]-.01)/.10)**2)*dip; V[:, 2] -= .016*g; h = np.exp(-((V[:, 0]-.16)/.085)**2-((V[:, 1])/.10)**2); V[:, 2] -= .012*h; setv(s.cu, V)
class Stars:
    def __init__(s, N=300):
        R = random.Random(4); s.c = []; V = []; F = []; o = 0
        for i in range(N):
            a = R.uniform(-1.25, 1.25)+(pi if i % 4 == 0 else 0); e = .16+R.random()**.8*.95; D = 14.; c = A3((D*math.sin(a)*math.cos(e), -D*math.cos(a)*math.cos(e), D*math.sin(e))); r = R.choice((.014, .016, .020, .024, .030, .042, .070)); x = nrm(np.cross(c, (0, 0, 1))); y = nrm(np.cross(x, c)); q = [c]+[c+(x*math.cos(t)+y*math.sin(t))*r*(1.9 if j % 2 == 0 else .55) for j, t in enumerate(np.linspace(pi/2, pi/2+TAU, 9)[:-1])]; V += q; F += [(o, o+1+j, o+1+(j+1) % 8) for j in range(8)]; o += 9; s.c.append((c, x, R.uniform(0, 1)))
        s.V = A3(V); s.o = add('stars', V, F, M('star10'), False); s.o.visible_shadow = False
    def set(s, T, sway=0): d = np.concatenate([np.repeat((x*(sway*(.8+.5*p)))[None], 9, 0) for c, x, p in s.c]); k = np.repeat([.72+.28*math.sin(T*3*(1+p)+p*40) for c, x, p in s.c], 9)[:, None]; C = np.repeat([c for c, _, _ in s.c], 9, 0); setv(s.o, C+(s.V-C)*k+d)
def heart_v(k=1., n=40, m=14):
    """a plump stitched heart, x wide, z tall, about 2k high"""
    V = [(0, .42*k, .05*k)]; t = np.linspace(0, TAU, n+1)[:-1]; X, Z = np.sin(t)**3, (13*np.cos(t)-5*np.cos(2*t)-2*np.cos(3*t)-np.cos(4*t))/16+.12
    for a in np.linspace(0, pi, m+2)[1:-1]: r = math.sin(a)**.75; V += [(x*r*k, .42*k*math.cos(a), z*r*k) for x, z in zip(X, Z)]
    V.append((0, -.42*k, .05*k)); F = [(0, 1+(i+1) % n, 1+i) for i in range(n)]+[(1+j*n+i, 1+j*n+(i+1) % n, 1+(j+1)*n+(i+1) % n, 1+(j+1)*n+i) for j in range(m-1) for i in range(n)]; e = 1+(m-1)*n; F += [(e+i, e+(i+1) % n, len(V)-1) for i in range(n)]; return V, F, A3([(x*k*1.012, 0, z*k*1.012) for x, z in zip(X, Z)])
class Heart:
    """her heart, on a thread, as restless as a child"""
    def __init__(s):
        mat('heart10', '#d3202e', .62, .10, 9, .25, 60, 0, .45, False, sheen=.4); mat('gold10', '#ffc861', .5, .05, 5, 0, 40, 0, 1.2, False); V, F, o = heart_v(.046); s.r = empty(); s.o = add('heart', V, F, M('heart10'), parent=s.r); P = [tube_d(np.array([o[i], (o[i]+o[(i+1) % len(o)])/2]), .0019, 5) for i in range(len(o))]; v, f, _ = merge(P); add('stitch', v, f, M('gold10'), parent=s.r); s.th = add('thread', np.zeros((26*5, 3)), grid_faces(26, 5, True), M('gold10')); s.l = light('POINT', (0, 0, 0), .5, '#ff6a50', .05)
    def set(s, p, k, hand=None, rot=(0, 0, 0), e=1., beat=0, lie=False):
        h = k < .02; [setattr(o, 'hide_render', h) for o in (s.o, *s.r.children)]; s.th.hide_render = h or hand is None; q = 1+.10*beat; s.r.location = tuple(p); s.r.rotation_euler = rot; s.r.scale = (k*q,)*3; s.l.location = tuple(A3(p)+(0, .09, .02)); s.l.data.energy = 0 if h else e*k*(1+.5*beat)
        if hand is not None:
            b = A3(p)-(0, 0, .040*k); a = A3(hand); L = max(.50, np.linalg.norm(b-a)*1.02); g = math.sqrt(max(0, L*L-np.linalg.norm(b-a)**2))*.32; t = np.linspace(0, 1, 26); C = a[None]*(1-t[:, None])+b[None]*t[:, None]; C[:, 2] -= g*np.sin(pi*t); C[:, 2] = np.maximum(C[:, 2], .272) if lie else C[:, 2]; setv(s.th, tube_v(C, .0013, 5))
class HangStars:
    """for one verse the sky is a jhoomar: every star hangs on a thread and sways"""
    def __init__(s, N=64):
        R = random.Random(9); s.it = []; F = []; V = []; o = 0
        for i in range(N):
            D = R.uniform(7, 13); a = -.75+1.5*(i+.5)/N+R.uniform(-.02, .02); e = R.uniform(.16, .85); c = A3((D*math.sin(a), D*math.cos(a), D*math.tan(e)*.62+.6)); r = D*R.uniform(.007, .0165); q = [(0, 0, 0)]+[(r*(1.75 if j % 2 == 0 else .70)*math.cos(t), 0, r*(1.75 if j % 2 == 0 else .70)*math.sin(t)) for j, t in enumerate(np.linspace(pi/2, pi/2+TAU, 11)[:-1])]; w = D*.00030; q += [(-w, 0, r), (w, 0, r), (w, 0, 14.), (-w, 0, 14.)]; V.append(A3(q)); F += [(o, o+1+j, o+1+(j+1) % 10) for j in range(10)]+[(o+11, o+12, o+13, o+14)]; o += 15; s.it.append((c, R.uniform(0, 1)))
        s.V = V; glow('thr10', '#8fa3c8', .55); s.o = add('hang', np.vstack(V), F, [M('star10'), M('thr10')], False, mi=([0]*10+[1])*N); s.o.visible_shadow = s.o.visible_diffuse = False
    def set(s, T, on, am=1.):
        s.o.hide_render = on < .01; W = []
        if on < .01: return
        for (c, p), v in zip(s.it, s.V): w = am*.10*math.sin(T*2.2+c[0]*.55+p*.8); q = v @ roty(w).T; W.append(q+c+A3((-14*math.sin(w)*.72, 0, (1-on)*(9+5*p))))
        setv(s.o, np.vstack(W))
class Trails:
    """the whole sky turns: star trails around one still point above the wall"""
    def __init__(s, N=170):
        R = random.Random(31); ax = nrm((.10, -1, .62)); x = nrm(np.cross(ax, (0, 0, 1))); y = np.cross(ax, x); s.B = (ax, x, y); s.it = [(R.uniform(.03, 1.05)**.9, R.uniform(0, TAU), R.uniform(.35, 1.), R.choice((.012, .017, .017, .024, .036))) for _ in range(N)]; s.o = add('trails', np.zeros((N*22*2, 3)), [tuple(q+44*i for q in f) for i in range(N) for f in grid_faces(22, 2)], M('star10'), False); s.o.visible_shadow = s.o.visible_diffuse = False
    def set(s, T, L):
        s.o.hide_render = L < .01
        if L < .01: return
        ax, x, y = s.B; W = []; t = np.linspace(0, 1, 22)
        for r, a, k, w in s.it: th = a+T*.55-L*k*t; d = ax*math.cos(r)+(x*np.cos(th)[:, None]+y*np.sin(th)[:, None])*math.sin(r); o = (x*np.cos(th)[:, None]+y*np.sin(th)[:, None]); h = w*(1-t)[:, None]**.7*.5; D = 24.; W.append(np.stack([d*D-o*h*1.7, d*D+o*h*1.7], 1).reshape(-1, 3))
        W = np.concatenate(W); W[:, 2] = np.where(W[:, 2] < .8, -50, W[:, 2]); setv(s.o, W)
def star5(r=.05):
    """a plump five pointed paper star"""
    V = [(0, r*.42, 0), (0, -r*.42, 0)]+[(r*(1 if j % 2 == 0 else .46)*math.cos(t), 0, r*(1 if j % 2 == 0 else .46)*math.sin(t)) for j, t in enumerate(np.linspace(pi/2, pi/2+TAU, 11)[:-1])]; return V, [(0, 2+(j+1) % 10, 2+j) for j in range(10)]+[(1, 2+j, 2+(j+1) % 10) for j in range(10)]
class Heaven:
    """what lies above: a bank of moonlit cloud that catches the two shadows, then the stars themselves"""
    def __init__(s, sw):
        R = random.Random(14); flat('cloud10', '#93a4c8', .95, .06, 1.2, .1, trans=.1); mat('puff10', '#aebbd8', .95, .06, 1.2, .1, 40, 0, .10, False); mat('star11', '#ffd98a', .6, .1, 9, .1, 40, 0, 1.6, False); xs, zs = np.linspace(-6, 6, 180), np.linspace(3.3, 10.2, 120); Y = np.zeros((180, 120))
        for _ in range(420): cx, cz, r = R.uniform(-6, 6), R.uniform(3.3, 10.2), R.uniform(.22, .62); d2 = ((xs[:, None]-cx)**2+(zs[None]-cz)**2)/r**2; Y = np.maximum(Y, .36*np.sqrt(np.clip(1-d2, 0, 1))*r/.6+R.uniform(0, .05)*(d2 < 1))
        s.b = [add('bank', [(x, .50+Y[i, j], z) for i, x in enumerate(xs) for j, z in enumerate(zs)], [f[::-1] for f in grid_faces(180, 120)], M('cloud10'))]; me = merge([ball_d((R.uniform(.25, .55), R.uniform(.2, .35), R.uniform(.18, .34)), 18, (.95*math.sin(i*2.4)*i/11, .2*math.cos(i*3.1), .10*math.sin(i*1.7)+.10)) for i in range(12)]); 
        for x, y, z, k in ((-3.4, 5.5, 3.2, 1.6), (2.6, 6, 4.4, 1.4), (-1.8, 6.5, 6.0, 1.5), (3.2, 5, 7.2, 1.7), (-3, 6, 8.6, 1.4), (1.2, 7, 9.8, 1.6), (-1.5, 5.5, 11.2, 1.3), (3, 6.5, 12.4, 1.4), (-4.5, 9, 13.0, 1.8), (4.8, 10, 12.7, 2.0), (.5, 12, 12.2, 2.2), (-2.4, 11, 12.0, 2.0), (2.6, 13, 12.1, 2.4)): s.b.append(add('puff', me[0], me[1], M('puff10'), loc=(x, y, z), scale=k)); s.b[-1].visible_shadow = False
        P = []; s.n = len(s.b)
        for i in range(150): a = R.uniform(0, TAU); d = R.uniform(1.15, 4.6); z = R.uniform(9.0, 14.4); v, f = star5(R.choice((.03, .045, .06, .09, .13))); P.append((A3(v) @ rotz(R.uniform(-.7, .7)).T @ roty(R.uniform(-.4, .4)).T+A3((d*math.sin(a), 1.9+d*math.cos(a), z)), f))
        v, f, _ = merge(P); o = add('stars11', v, f, M('star11'), False); o.visible_shadow = False; s.b.append(o); v, f = star5(.075); s.t = [add('tstar', v, f, M('star11'), False, sw.r, loc=(q*(SX+.03), 0, ZP+.02)) for q in (-1, 1)]; v, f = star5(.06); s.near = add('nstar', v, f, M('star11'), False, sw.r)
    def set(s, T, on, tie, near, np_): [setattr(o, 'hide_render', not on or (i >= s.n and T > 27.13)) for i, o in enumerate(s.b)]; [(setattr(o, 'hide_render', tie < .02), setattr(o, 'scale', (max(.01, tie),)*3), setattr(o, 'rotation_euler', (0, T*.6, 0))) for o in s.t]; s.near.hide_render = near < .02; s.near.scale = (max(.01, near),)*3; s.near.location = tuple(np_); s.near.rotation_euler = (0, .3*math.sin(T*3), 0)
TREES = [(-4.6, -3.6, 1.5), (4.9, -4.4, 1.7), (-6.6, -.4, 1.6), (7.2, -2.0, 1.4), (2.4, -7.2, 1.9), (-2.4, -8.6, 2.0), (-8.6, 3.2, 1.5), (9.0, 2.2, 1.6), (-11, -6, 2.1), (11, -8, 2.2)]
def land(R0):
    """the waste around the courtyard: broken columns, stumps of wall, bare trees"""
    R = random.Random(55); P = []
    for x, y, h in ((-3.3, -2.5, 1.25), (3.5, -2.3, .8), (-4.4, .5, .55), (4.7, -.5, 1.4), (5.6, -.9, .5), (-5.6, -2.4, 1.6), (-3.0, 3.4, .35), (6.4, 2.4, .7)): P += [(*lathe_d([(.001, 0), (.24, 0), (.24, .10), (.18, .13), (.155, .20), (.150, h-.06), (.16, h-.03), (.14, h), (.001, h+.03)], 20, 1, 1, .05, 10),)]; P[-1] = (A3(P[-1][0]) @ rotx(R.uniform(-.05, .05)).T+A3((x, y, 0)), P[-1][1])
    for x, y, w, a in ((-4.0, -1.6, 1.3, .3), (4.2, -3.0, 1.7, -.2), (-7, -3.4, 2.2, .5), (6.6, -4.6, 1.8, .1)):
        for i in range(int(w/.22)): h = .25+.5*abs(math.sin(i*1.3+x)); v, f = box_d(.215, .20, h, (i*.22-w/2, 0, h/2)); P.append((A3(v) @ rotz(a).T+A3((x, y, 0)), f))
    v, f, _ = merge(P); o = [add('ruins', v, f, M('ruin'), False)]; P = []; TREE_TIPS.clear()
    for x, y, h in TREES:
        def br(p, d, L, r, n):
            q = [p]
            for i in range(4): d = nrm(d+A3([R.uniform(-.3, .3) for _ in range(3)])+(0, 0, .06)); q.append(q[-1]+d*L/4)
            C = spline(q, 9); P.append(tube_d(C, np.linspace(r, r*.5, 9), 6))
            if n: [br(C[R.choice((5, 7, 8))], d+A3([R.uniform(-1, 1) for _ in range(3)]), L*R.uniform(.55, .75), r*.55, n-1) for _ in range(3)]
            if n < 2: TREE_TIPS.extend(C[3::2])
        br(A3((x, y, -.05)), A3((R.uniform(-.15, .15), 0, 1)), h*.62, .075*h, 3)
    v, f, _ = merge(P); o.append(add('btrees', v, f, M('bark'))); return o
TREE_TIPS = []
def field(G, R0, t0=7.80):
    """बहार: from the swing outwards the whole waste comes into flower"""
    R = random.Random(66); it = []; O = A3((-.16, .18, 0)); w = lambda p: t0+.075*max(0, np.linalg.norm((p-O)[:2])-1.6)+R.uniform(-.06, .10)
    def simple(r, m):
        a0 = R.uniform(0, TAU); t = np.linspace(0, TAU, 21)[:-1]; q = .48+.52*np.abs(np.cos(2.5*t))**.55; V = [(0, 0, 0)]+[(r*k*math.cos(a+a0), r*k*math.sin(a+a0), r*.30*k*k) for k, a in zip(q, t)]; return ((A3(V) @ rotx(-R.uniform(.2, .9)).T), [(0, 1+j, 1+(j+1) % 20) for j in range(20)], m)
    n = 0
    while n < 9500:
        r = 1.7+12.5*R.random()**.75; a = R.uniform(0, TAU); p = O+A3((r*math.sin(a), r*math.cos(a), 0)); 
        if p[1] < WY-.02 and p[1] > WY-.25 and abs(p[0]) < 2.7: continue
        n += 1; s_ = R.uniform(.040, .068)*(1+.10*r); t = w(p); it.append((p+A3((0, 0, .05+.03*R.random()+.004*r)), t, [simple(s_, R.choice((0, 1, 1, 5)))]))
        if n % 2: it.append((p, t-.08, tuft(R, .07+.008*r, n=4)))
    for p in TREE_TIPS:
        for _ in range(2): it.append((p+A3([R.uniform(-.07, .07) for _ in range(3)]), w(p), [simple(R.uniform(.06, .11), R.choice((0, 0, 1)))]))
    G.append(Grow(it, ('bl0', 'bl1', 'lf0', 'lf1', 'pist', 'bl2'), .45))
def build(t_first):
    """t_first = the moment his first step touches the ground at his place; spring runs outward from there"""
    mats10(); surf.plaster('ruind', '#75757a', '#6a4a3e', '#66727a', .5, .4); o = add('ground', [(-60, -60, 0), (60, -60, 0), (60, 60, 0), (-60, 60, 0)], [(0, 1, 2, 3)], M('earth'), False); sw = Swing(); tips, K = bare_tree(); o0 = set(bpy.data.objects); lamp, fl = wall(); vp = vines(); back = [q for q in bpy.data.objects if q not in o0]; R = random.Random(77); O = A3((-.16, .18, 0))
    when = lambda p, sp=1.05: t_first+.30+(np.linalg.norm((A3(p)-O)*A3((1, .8, .9)))-.05)/sp+R.uniform(-.10, .16)
    it = []
    for p in tips:
        for _ in range(2): it.append((p+A3([R.uniform(-.030, .030) for _ in range(3)]), when(p, 1.12), blossom(R, R.uniform(.030, .046), R.choice((0, 0, 1)))))
        if R.random() < .5: it.append((p, when(p, 1.12)-.1, [leaf(R, R.uniform(.05, .08), R.choice((2, 3)))]))
    G = [Grow(it, ('bl0', 'bl1', 'lf0', 'lf1', 'pist'), .60)]; it = []
    for p in vp:
        if -.62 < p[0] < .10 and p[2] < .72: continue
        it.append((p, when(p)-.12, [leaf(R, R.uniform(.035, .06), R.choice((2, 3))) for _ in range(3)]))
        if R.random() < .55 and not (-.70 < p[0] < .14 and p[2] < .74): it.append((p+A3((0, .016, 0)), when(p), blossom(R, R.uniform(.020, .032), R.choice((0, 1, 1)))))
    G.append(Grow(it, ('bl0', 'bl1', 'lf0', 'lf1', 'pist'), .5)); it = []
    for i in range(520):      # the ground: thick near his feet, thinner outward
        a = R.uniform(0, TAU); r = .05+1.9*R.random()**1.35; p = O+A3((r*math.cos(a)*1.1, r*math.sin(a)*.80, 0))
        if p[1] < WY+.05: continue
        h = R.uniform(.035, .070); it.append((p, when(p, .80)-.1, tuft(R, h)))
        if R.random() < .62: q = h*R.uniform(.9, 1.25); it.append((p+A3((0, 0, q)), when(p, .80)+.12, blossom(R, R.uniform(.014, .026), R.choice((0, 1, 5)), cup=.25))); it.append((p, when(p, .80), [(*tube_d(np.linspace((0, 0, 0), (.004, 0, q), 4), .0016, 5), 2)]))
    for q in (-1, 1):         # where his two feet should be, flowers instead
        for i in range(17): p = O+A3((q*.042+R.uniform(-.018, .018), R.uniform(-.045, .055), .010)); it.append((p, t_first+.05+.02*i+(.16 if q > 0 else 0), blossom(R, R.uniform(.015, .022), R.choice((1, 1, 0)), cup=.3)))
    G.append(Grow(it, ('bl0', 'bl1', 'lf0', 'lf1', 'pist', 'bl2'), .55))
    back.append(G[1].o); it = []
    for q in (-1, 1):         # and up the ropes of the swing
        for i in range(34): z = SZ+.05+(ZP-SZ-.1)*i/33; a = i*2.1; c = A3((q*(SX+.045-.015*i/33)+.012*math.cos(a), -.10*(1-i/33)+.014*math.sin(a)+.012, z)); t_ = 7.0+1.0*i/33+R.uniform(-.05, .08); it.append((c, t_, blossom(R, R.uniform(.020, .030), R.choice((0, 1, 5))))); it.append((c, t_-.1, [leaf(R, R.uniform(.035, .05), R.choice((2, 3)))]))
    G.append(Grow(it, ('bl0', 'bl1', 'lf0', 'lf1', 'pist', 'bl2'), .5, sw.r))
    # dry leaves waiting on the ground
    P = []
    for i in range(170): v, f, _ = leaf(R, R.uniform(.03, .055)); x, y = R.uniform(-1.6, 1.6), R.uniform(WY+.1, 1.5); P.append((A3(v)*A3((1, 1, .35))+A3((x, y, .012)), f))
    v, f, _ = merge(P); add('dry', v, f, M('dryl'))
    # moon side: the moon, a dark tree line, a small ruined pavilion
    mo = ball(3.7, M('moon10'), tuple(MD*42+A3((0, 0, .8))), 48); far = []
    a = np.linspace(-1.2, 1.2, 200); 
    for r_, h0, mt_, sd in ((26, 1.7, 'sil2', 3), (19, .95, 'sil', 7)): rg = np.random.default_rng(sd); hh = h0*(1+.25*np.sin(a*9+sd)+.16*np.sin(a*23+sd)+.10*np.sin(a*61)+.05*rg.normal(size=200)); V = [(r_*math.sin(x), r_*math.cos(x), z) for x, h_ in zip(a, hh) for z in (-.2, h_)]; far.append(add('line', V, grid_faces(200, 2), M(mt_), False))
    # behind the wall: sleeping trees and one domed pavilion against the sky
    a = np.linspace(-1.1, 1.1, 200); 
    for r_, h0, mt_, sd in ((20, 2.9, 'sil2', 5), (13, 1.75, 'sil', 9)): rg = np.random.default_rng(sd); hh = h0*(1+.16*np.sin(a*8+sd)+.12*np.sin(a*21+sd)+.07*np.sin(a*57)+.03*rg.normal(size=200)); V = [(r_*math.sin(x), -r_*math.cos(x), z) for x, h_ in zip(a, hh) for z in (-.2, h_)]; far.append(add('line', V, [q[::-1] for q in grid_faces(200, 2)], M(mt_), False))
    P = [lathe_d([(.001, 1.0), (.70, 1.0), (.74, 1.05), (.60, 1.10)]+[(max(.02, r_), z_) for r_, z_ in spline([(.54, 1.12), (.575, 1.28), (.53, 1.48), (.37, 1.70), (.13, 1.86), (.035, 1.97)], 26)]+[(.050, 2.02), (.014, 2.08), (.004, 2.30), (.001, 2.30)], 56)]+[tube_d(np.array([(.50*math.cos(t), .50*math.sin(t), 0), (.50*math.cos(t), .50*math.sin(t), 1.02)]), .055, 8) for t in np.linspace(.2, TAU+.2, 9)[:-1]]+[lathe_d([(.001, -1), (.8, -1), (.8, .06), (.001, .06)], 20)]; v, f, _ = merge(P); far.append(add('chhatri', v, f, M('sil'), loc=(1.75, -9.5, 1.15), scale=1.0))
    far = [mo, *land(R), *far[0:]]; mo = far.pop(0)
    for ob_ in [mo, *[q for q in far if q.name[:4] in ('line', 'chha')]]: ob_.visible_shadow = False; ob_.visible_diffuse = False
    # falling petals
    N = 90; pr = [(R.uniform(-1.3, 1.3), R.uniform(-.8, .75), R.uniform(0, 1), R.uniform(0, TAU), R.uniform(.7, 1.3)) for _ in range(N)]; q0 = A3([(-.012, -.008, 0), (.012, -.006, .003), (.013, .008, .001), (-.010, .009, .004)]); pet = add('petals', np.zeros((N*4, 3)), [(4*i, 4*i+1, 4*i+2, 4*i+3) for i in range(N)], M('bl0'), False)
    def petals(T, t0):
        pet.hide_render = T < t0; V = []
        for x, y, p, a_, k in pr: s_ = (T-t0)*.42*k-p*1.6; u = max(0, s_); z = 2.25-u; w = T*2.2*k+a_; c = A3((x+.10*math.sin(w), y+.07*math.cos(w*.8), z)) if s_ > 0 and z > .01 else A3((0, 0, -5)); V.append(q0 @ (rotx(w) @ rotz(w*.7+a_)).T+c)
        setv(pet, np.concatenate(V))
    field(G, R); return dict(moon=mo, sw=sw, grow=G, lamp=lamp, fl=fl, stars=Stars(), petals=petals, back=back)
