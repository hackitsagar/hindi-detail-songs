"""One old tree with a round seat, mustard fields, a mud village: the whole quarrel happens round this tree.
Front (+y) looks into the sunset, the village sleeps behind (-y). Screen left is +x in front views."""
from stage10 import *
from path import P as PO, S as ease, OM, MS, PUFF
import props
RC, SZ, TR = .52, .24, .125
def mats11():
    f = flat; cloth('kurT', '#1c8f86', trans=.10); cloth('dupR', '#d8356e', trans=.30); f('dupG', '#f0c060', .5, .18, 40, .4, metal=.35, bs=90); cloth('shW', '#f0e6d2', trans=.12); cloth('vestI', '#2c4a86', trans=0); cloth('chW', '#d9cbb0', trans=.05); cloth('gamR', '#c8323a', '#f4e6cf', 24, .5, .1)
    plaster('mud', '#c98d5c', '#8a5836', '#dba877', .74, .25); plaster('lime', '#eee0c6', '#b77a50', '#dcc6a0', .66, .25); f('band', '#a63d2a', .8, .15, 12, .2); f('straw11', '#c9a052', .95, .35, 26, .9, bs=40); f('strawd', '#96713a', .95, .3, 26, .9); timber('trunk11', '#6a4a36', '#8a6a4e', .7, (7, 7, 1.2)); timber('wood11', '#7a4a2e', '#a57a52', .6)
    f('lfa', '#4f8a34', .55, .25, 6, .1, trans=.45); f('lfb', '#7fae3c', .55, .25, 6, .1, trans=.5); f('gul', '#e8502a', .6, .15, 6, .1, trans=.45); f('gul2', '#f58b2e', .6, .15, 6, .1, trans=.45); f('mus', '#ffdd1a', .6, .12, 8, .1, trans=.4); f('mus2', '#ffcb08', .6, .12, 8, .1, trans=.4); f('stem', '#7f9a3e', .7, .2, 9, .1, trans=.3); f('grs', '#8aa544', .7, .25, 9, .1, trans=.35)
    f('hib', '#e0182c', .5, .10, 6, .1, trans=.40); f('hibd', '#8c0c1e', .5, .1, 6, .1); f('pist', '#f5c23e', .6, .1); f('paper11', '#fff4dc', .8, .05, 9, .1, trans=.30); f('paperb', '#f0c890', .8, .05, 9, .1, trans=.2)
    mat('cloudm', '#77839c', .95, .10, 2.2, .1, 40, 0, .06, False); mat('cloudw', '#fff1e0', .95, .05, 2.2, .1, 40, 0, .22, False); glow('rain', '#bfe2ff', 1.6); glow('bolt', '#ffdf5a', 4.5); glow('pran', '#ff8c1e', 1.7); glow('pranh', '#ffab3d', 2.2); f('pinkp', '#ff3f7a', .6, .1, 6, .1, trans=.35, sheen=0); glow('spark', '#fff0b8', 6); glow('fly', '#e8ff8a', 5); glow('flame11', '#ffb04a', 9)
    f('b_br', '#5b4334', .8, .2, 20, .4); f('b_bk', '#1a1412', .7, .1, 20, .3); f('b_wh', '#efe6da', .8, .1, 20, .3); f('b_rd', '#d8261f', .7, .1); f('clay11', '#b3603a', .8, .15, 9, .3); f('blk11', '#2b2522', .5, .1); f('kiteA', '#e8432e', .7, .1, 5, 0, trans=.5); f('kiteB', '#2f8fc0', .7, .1, 5, 0, trans=.5); f('hill1', '#7f93a8', .95, .1, 2, 0); f('hill2', '#8a9a6a', .95, .15, 2, 0)
    m, n, l = surf._start('soil'); mt = surf._math; g = n.new('ShaderNodeNewGeometry'); tc = n.new('ShaderNodeTexCoord'); ob = tc.outputs['Object']; a = surf._noise(n, l, ob, 1.1, 5); c = surf._ramp(n, l, a, [(.32, '#a8703f'), (.66, '#cf9a62')]); fine = surf._noise(n, l, ob, 26, 5); c = surf._mix(n, l, mt(n, l, 'MULTIPLY', fine, .35), c, '#7d5230'); ln = n.new('ShaderNodeVectorMath'); ln.operation = 'LENGTH'; l.new(ob, ln.inputs[0]); k = mt(n, l, 'ADD', ln.outputs['Value'], mt(n, l, 'MULTIPLY', a, 1.6)); gr = surf._ramp(n, l, mt(n, l, 'DIVIDE', k, 10.), [(.22, (0, 0, 0)), (.33, (1, 1, 1))]); c = surf._mix(n, l, mt(n, l, 'MULTIPLY', gr, .85), c, surf._ramp(n, l, surf._noise(n, l, ob, 7, 4), [(.35, '#6d7f32'), (.65, '#9aa545')])); surf._pbr(m, n, l, c, mt(n, l, 'ADD', fine, a), .95, .6, .02)
def petals5(r, cup=.5, n=5, w=.62):
    """an open hibiscus, facing +z"""
    P_ = []
    for i in range(n):
        a = TAU*i/n; V = []
        for t, q_ in ((.04, .12), (.30, .55), (.62, 1.), (.86, .92), (1., .50)):
            for q in (-1, -.5, 0, .5, 1): x, y = r*t, q*w*r*q_; V.append((x*math.cos(a)-y*math.sin(a), x*math.sin(a)+y*math.cos(a), r*(cup*t*(1.1-.7*t)+.06*q*q+.03*math.sin(q*7+i))))
        P_.append((V, grid_faces(5, 5), 0))
    P_.append((*tube_d(spline([(0, 0, 0), (r*.05, 0, r*.4), (r*.12, 0, r*.85)], 8), np.linspace(.045, .022, 8)*r, 6), 2)); P_ += [(*ball_d(r*.045, 6, (r*(.12+.07*math.cos(t)), r*.07*math.sin(t), r*(.70+.05*j))), 2) for j, t in enumerate(np.linspace(0, TAU, 7)[:-1])]; P_.append((*ball_d((r*.16, r*.16, r*.10), 8, (0, 0, 0)), 1)); return merge(P_)
class Bloom:
    def __init__(s, r=.046, parent=None): v, f, mi = petals5(r); s.o = add('hibiscus', v, f, [M('hib'), M('hibd'), M('pist')], parent=parent, mi=mi)
    def set(s, p, n=(0, 0, 1), k=1., spin=0, on=True):
        s.o.hide_render = not on or k < .02; z = nrm(n); x = nrm(np.cross(A3((.2, 1, .1)), z)); R = np.stack([x, np.cross(z, x), z], 1) @ rotz(spin); put(s.o, p, R); s.o.scale = (max(.01, k),)*3
class Cloud:
    """a small bad mood: it hangs over whoever is cross, rains a little and can throw one tiny bolt"""
    def __init__(s):
        P_ = [(*ball_d((r, r*.82, r*.74), 18, c), 0) for r, c in ((.066, (0, 0, .018)), (.056, (.064, .006, .006)), (.054, (-.066, .004, .004)), (.044, (.030, .030, .042)), (.046, (-.034, -.020, .044)), (.036, (.108, 0, -.008)), (.038, (-.110, .004, -.010)), (.050, (.028, -.034, .010)), (.048, (-.030, .038, .008)))]; v, f, _ = merge(P_); s.o = add('mood', v, f, M('cloudm')); R = random.Random(5); s.dr = [(R.uniform(-.10, .10), R.uniform(-.035, .035), R.random(), R.uniform(.8, 1.3)) for _ in range(26)]; s.rn = add('rain', np.zeros((26*4, 3)), [(4*i, 4*i+1, 4*i+2, 4*i+3) for i in range(26)], M('rain'), False); s.rn.visible_shadow = False; s.bo = add('bolt', np.zeros((8*6, 3)), grid_faces(8, 6, True), M('bolt')); s.bo.visible_shadow = False; s.l = light('POINT', (0, 0, 0), 0, '#fff0c0', .05); s.V = A3(v)
    def set(s, T, p, k, rain=0, bolt=None, e=0, cam=(0, 3, 1)):
        p = A3(p); h = k < .02; s.o.hide_render = h; s.o.location = tuple(p+A3((0, 0, .006*math.sin(T*2.2)))); s.o.rotation_euler = (0, .05*math.sin(T*1.3), .1*math.sin(T*.7)); b = 1+.05*math.sin(T*5.2); s.o.scale = (max(.01, k*b), max(.01, k*b), max(.01, k*(2-b))); s.rn.hide_render = h or rain < .02; v = nrm(np.cross(A3(cam)-p, (0, 0, 1))); W = []
        for x, y, q, sp in s.dr: u = (T*2.0*sp+q) % 1; z = -.03-.26*u; L = .020*rain*(1 if u < .9 else .01); c = p+A3((x*k, y*k, z)); w = v*.0011*rain; W += [c-w, c+w, c+w-(0, 0, L), c-w-(0, 0, L)]
        setv(s.rn, W); s.bo.hide_render = bolt is None; s.l.data.energy = 0
        if bolt is not None:
            t = np.linspace(0, 1, 8); q = A3(bolt); C = (p-(0, 0, .03))[None]*(1-t[:, None])+q[None]*t[:, None]; R = random.Random(int(T*15)); j = A3([[R.uniform(-1, 1)*.055*math.sin(pi*x)**.5, R.uniform(-1, 1)*.055*math.sin(pi*x)**.5, R.uniform(-.02, .02)] for x in t]); setv(s.bo, tube_v(C+j, np.array([.010, .009, .0075, .008, .006, .005, .0035, .0008])*e, 6)); s.l.location = tuple((p+q)/2); s.l.data.energy = 9*e
class Words:
    """his sweet talk, folded into paper birds; they fly at her, tumble when she will not listen, then follow like ducklings"""
    N = 14
    def __init__(s):
        s.B = A3([(0, .034, .002), (0, -.026, .004), (.011, .002, 0), (-.011, .002, 0), (0, 0, -.011), (.040, -.006, 0), (-.040, -.006, 0), (0, .052, .020), (0, -.048, .024), (.012, -.018, 0), (-.012, -.018, 0)]); F = [(0, 2, 4), (0, 4, 3), (1, 4, 2), (1, 3, 4), (0, 3, 2), (1, 2, 3), (2, 9, 5), (3, 6, 10), (0, 7, 4), (1, 4, 8)]; s.F = F; n = len(s.B); s.o = add('pbirds', np.zeros((s.N*n, 3)), [tuple(q+n*i for q in f) for i in range(s.N) for f in F], [M('paper11'), M('paperb')], False, mi=[0, 0, 0, 0, 0, 0, 1, 1, 0, 0]*s.N)
    def set(s, T, P_, D, fl, k):
        """P_ places, D flight directions, fl flap 0..1, k sizes"""
        W = []
        for i in range(s.N):
            d = nrm(A3(D[i])+(1e-4, 0, 0)); r = nrm(np.cross(d, (0, 0, 1))); u = np.cross(r, d); a = (.55*math.sin(T*17+i*1.7)+.15)*fl[i]+.25*(1-fl[i]); v = s.B.copy(); v[5] = (.040*math.cos(a), -.006, .040*math.sin(a)); v[6] = (-.040*math.cos(a), -.006, .040*math.sin(a)); W.append((v @ np.stack([r, d, u], 0))*max(k[i], 1e-4)*1.45+P_[i])
        setv(s.o, np.concatenate(W)); s.o.hide_render = max(k) < .02
class Bulbul:
    """the songbird he names her after: black crest, white cheek, red under the tail"""
    def __init__(s):
        s.r = empty(); s.b = empty(parent=s.r); P_ = [(*ball_d((.020, .030, .021), 16, (0, 0, .034)), 0), (*ball_d((.0145, .015, .014), 14, (0, .022, .061)), 1), (*ball_d((.0085, .007, .007), 10, (0, .024, .050)), 2), (*tube_d(spline([(0, .020, .070), (0, .010, .086), (0, -.004, .092)], 6), np.array([.009, .007, .0052, .0036, .002, .0005]), 6), 1), (*tube_d(np.array([(0, .034, .060), (0, .049, .058)]), np.array([.0042, .0004]), 6), 1), (*ball_d((.0095, .012, .008), 10, (0, -.022, .022)), 3), (*tube_d(spline([(0, -.022, .034), (0, -.050, .028), (0, -.082, .020)], 6), np.array([.010, .0085, .0082, .0085, .009, .006]), 6), 0)]+[(*ball_d((.0062, .0058, .0058), 8, (q*.0115, .026, .058)), 2) for q in (-1, 1)]+[(*ball_d(.0030, 8, (q*.0122, .031, .0655)), 2) for q in (-1, 1)]+[(*ball_d(.0021, 8, (q*.0140, .0325, .0657)), 1) for q in (-1, 1)]+[(*tube_d(np.array([(q*.007, .002, .016), (q*.008, .004, 0)]), .0016, 5), 1) for q in (-1, 1)]; v, f, mi = merge(P_); add('bulbul', v, f, [M('b_br'), M('b_bk'), M('b_wh'), M('b_rd')], parent=s.b, mi=mi); s.w = [add('bwing', *ball_d((.006, .026, .013), 12, (0, -.012, 0)), M('b_br'), parent=s.b, loc=(q*.019, .008, .038)) for q in (-1, 1)]
    def set(s, T, p, yaw, fly=0, bob=0, on=True):
        hidec(s.r, not on); s.r.location = tuple(p); s.r.rotation_euler = (0, 0, yaw); s.r.scale = (1.20,)*3; s.b.rotation_euler = (.30*bob-.25*fly, 0, 0)
        for q, w in zip((-1, 1), s.w): a = fly*(1.15+.75*math.sin(T*26)); w.rotation_euler = (0, -q*a, 0); w.scale = (1, 1+.35*fly, 1+1.5*fly)
class Dots:
    """little stars that always face the lens"""
    def __init__(s, name, n, m): s.n = n; s.o = add(name, np.zeros((n*8, 3)), [(8*i+j, 8*i+(j+1) % 8, 8*i+(j+2) % 8) for i in range(n) for j in (0, 2, 4, 6)]+[(8*i, 8*i+2, 8*i+4, 8*i+6) for i in range(n)], M(m), False); s.o.visible_shadow = False
    def set(s, P_, R_, Rc):
        W = []
        for p, r in zip(P_, R_): W += [A3(p)+Rc @ A3((math.cos(t)*r*(1 if j % 2 == 0 else .36), math.sin(t)*r*(1 if j % 2 == 0 else .36), 0)) for j, t in enumerate(np.linspace(0, TAU, 9)[:-1])]
        setv(s.o, W); s.o.hide_render = max(R_) < 1e-4
class Flakes:
    def __init__(s, n, m, r=.014): s.n = n; s.q = A3([(-r, -.6*r, 0), (r, -.5*r, .2*r), (1.1*r, .7*r, 0), (-.8*r, .7*r, .3*r)]); s.o = add('flakes', np.zeros((4*n, 3)), [(4*i, 4*i+1, 4*i+2, 4*i+3) for i in range(n)], M(m), False)
    def set(s, P_, A_, k): s.o.hide_render = max(k) < .02; setv(s.o, np.concatenate([s.q @ (rotx(a) @ rotz(a*.7)).T*max(q, 1e-4)+p for p, a, q in zip(P_, A_, k)]))
def hut(x, y, yaw, w=1.5, d=1.1, h=.82, lime=False, seed=0):
    R = random.Random(seed); m = 'lime' if lime else 'mud'; e = empty((x, y, 0), (0, 0, yaw)); a, b = w/2, d/2
    o = add('hutw', *box_d(w, d, h, (0, 0, h/2)), M(m), False, e); o.modifiers.new('b', 'BEVEL').width = .05; add('hutb', *box_d(w+.02, d+.02, .16, (0, 0, .08)), M('band'), False, e); add('plinth', *box_d(w+.30, d+.34, .09, (0, .05, .045)), M('mud'), False, e).modifiers.new('b', 'BEVEL').width = .03
    P_ = [(*box_d(.36, .03, .60, (0, b+.004, .39)), 0), (*box_d(.30, .03, .54, (0, b+.010, .37)), 1)]+[(*box_d(.20, .03, .20, (q*w*.31, b+.004, .50)), 0) for q in (-1, 1)]+[(*box_d(.15, .03, .15, (q*w*.31, b+.010, .50)), 1) for q in (-1, 1)]; v, f, mi = merge(P_); add('hutd', v, f, [M('wood11'), M('blk11')], False, e, mi=mi)
    dots = [(*ball_d((.014, .006, .014), 6, (q, b+.012, .20+.030*(j % 2))), 0) for j, q in enumerate(np.linspace(-a+.08, a-.08, 22)) if abs(q) > .22]+[(*tube_d(np.array([(q-.045, b+.008, .235), (q, b+.008, .300), (q+.045, b+.008, .235)]), .0055, 5), 0) for q in np.linspace(-a+.12, a-.12, 9) if abs(q) > .24]; v, f, mi = merge(dots); add('warli', v, f, M('lime' if not lime else 'band'), parent=e)
    P_ = []; H_ = h+.62; rx_, ry_ = a+.22, b+.24         # thatch: four thick slopes built of straw bundles
    for (p0, p1, q0, q1) in (((-rx_, ry_), (rx_, ry_), (-a*.45, 0), (a*.45, 0)), ((rx_, -ry_), (-rx_, -ry_), (a*.45, 0), (-a*.45, 0)), ((rx_, ry_), (rx_, -ry_), (a*.45, 0), (a*.45, 0)), ((-rx_, -ry_), (-rx_, ry_), (-a*.45, 0), (-a*.45, 0))):
        n = int(np.linalg.norm(A3(p1)-A3(p0))/.050)
        for i in range(n+1): t = i/n; lo_ = A3((*(A3(p0)*(1-t)+A3(p1)*t), h-.10+R.uniform(-.03, .03))); hi_ = A3((*(A3(q0)*(1-t)+A3(q1)*t), H_+R.uniform(-.01, .02))); md_ = (lo_+hi_)/2+A3((0, 0, .06)); P_.append((*tube_d(spline([lo_, md_, hi_], 7), np.array([.040, .044, .044, .043, .040, .036, .030])*R.uniform(.85, 1.15), 6), i % 3 == 0))
    P_.append((*tube_d(np.array([(-a*.5, 0, H_+.01), (a*.5, 0, H_+.01)]), .055, 8), 1)); v, f, mi = merge(P_); add('thatch', v, f, [M('straw11'), M('strawd')], parent=e, mi=[int(q) for q in mi]); return e
def mustard(n, near, far, seed, skip):
    """rows of sarson: thin stems, a spray of yellow"""
    R = random.Random(seed); V, F, mi = [], [], []; o = 0
    while n > 0:
        r = near+(far-near)*R.random()**.62; a = R.uniform(0, TAU); x, y = r*math.sin(a), r*math.cos(a)
        if skip(x, y): continue
        n -= 1; h = R.uniform(.30, .50)*(1 if r > near+.6 else .7); k = 1+.10*max(0, r-4); lx, ly = R.uniform(-.05, .05), R.uniform(-.05, .05); b = R.uniform(0, pi); c, s_ = math.cos(b)*.006*k, math.sin(b)*.006*k; V += [(x-c, y-s_, 0), (x+c, y+s_, 0), (x+lx+c, y+ly+s_, h), (x+lx-c, y+ly-s_, h)]; F.append((o, o+1, o+2, o+3)); mi.append(2); o += 4
        for j in range(3): a2 = R.uniform(0, TAU); z = h*R.uniform(.15, .55); L = R.uniform(.07, .13)*k; dx, dy = math.cos(a2)*L, math.sin(a2)*L; V += [(x, y, z), (x+dx*.6-dy*.22, y+dy*.6+dx*.22, z+L*.35), (x+dx, y+dy, z+L*.2), (x+dx*.6+dy*.22, y+dy*.6-dx*.22, z+L*.35)]; F.append((o, o+1, o+2, o+3)); mi.append(3); o += 4
        for j in range(13 if r < 6 else 8):
            t = R.random(); p = (x+lx+R.uniform(-.055, .055)*(1.2-t)*k, y+ly+R.uniform(-.055, .055)*(1.2-t)*k, h-.10+.16*t); w = R.uniform(.022, .038)*k; a2 = R.uniform(0, pi); tl = R.uniform(-.6, .6); d1 = (math.cos(a2)*w, math.sin(a2)*w, tl*w*.6); d2 = (-math.sin(a2)*w, math.cos(a2)*w, tl*w*.5); V += [tuple(p[q]-d1[q] for q in range(3)), tuple(p[q]-d2[q] for q in range(3)), tuple(p[q]+d1[q] for q in range(3)), tuple(p[q]+d2[q] for q in range(3))]; F.append((o, o+1, o+2, o+3)); mi.append(R.choice((0, 0, 1))); o += 4
    return add('sarson', V, F, [M('mus'), M('mus2'), M('stem'), M('grs')], False, mi=mi)
def big_tree():
    R = random.Random(12); P_ = []; A = []; C = spline([(0, 0, -.05), (.01, 0, .30), (-.03, .01, .75), (.03, -.01, 1.12), (.0, 0, 1.40)], 30)
    for i in range(9): a0 = TAU*i/9; P_.append(tube_d(np.array([c+A3((math.cos(a0+t*1.5)*TR*(.62+.75*(1-t)**6), math.sin(a0+t*1.5)*TR*(.62+.75*(1-t)**6), 0)) for t, c in zip(np.linspace(0, 1, 30), C)]), np.linspace(.060, .038, 30), 8))
    cen = []
    def br(p, d, L, r, n):
        q = [p]; d = nrm(d)
        for i in range(4): d = nrm(d+A3([R.uniform(-.25, .25) for _ in range(3)])+(0, 0, .05)); q.append(q[-1]+d*L/4)
        K = spline(q, 12); P_.append(tube_d(K, np.linspace(r, r*.5, 12), 8)); 
        if n: [br(K[R.choice((7, 9, 11))], d+A3((R.uniform(-.9, .9), R.uniform(-.9, .9), R.uniform(-.2, .5))), L*R.uniform(.55, .75), r*.55, n-1) for _ in range(3)]
        else: cen.append(K[-1])
    for i in range(7): a = TAU*i/7+.3; br(C[-3-(i % 3)*2], A3((math.cos(a), math.sin(a), .50+.40*(i % 2))), .98, .052, 2)
    v, f, _ = merge(P_); add('tree11', v, f, M('trunk11')); cen = A3(cen); cen = cen[cen[:, 2] > 1.42]; g = np.random.default_rng(3)
    def cloudleaf(n, sz, ms, lo_=0., sd=1):
        idx = g.integers(0, len(cen), n); d = g.normal(size=(n, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; p = cen[idx]+d*g.uniform(.10, .42, (n, 1))*A3((1, 1, .75)); m = p[:, 2] > 1.30+.10*np.hypot(p[:, 0], p[:, 1])*0; p, d = p[m], d[m]; n = len(p); nn = d+g.normal(size=(n, 3))*.6+(0, 0, .4); nn /= np.linalg.norm(nn, axis=1)[:, None]; t = np.cross(nn, g.normal(size=(n, 3))); t /= np.linalg.norm(t, axis=1)[:, None]; b = np.cross(nn, t); s_ = sz*g.uniform(.7, 1.3, (n, 1)); V = np.stack([p-t*s_, p+b*s_*.5-nn*s_*.15, p+t*s_, p-b*s_*.5-nn*s_*.15], 1).reshape(-1, 3); return add('canopy', V, np.arange(4*n).reshape(-1, 4), [M(k) for k in ms], False, mi=g.integers(0, len(ms), n))
    cloudleaf(26000, .056, ('lfa', 'lfb', 'lfa')); cloudleaf(7500, .038, ('gul', 'gul', 'gul2')); return cen
def chabutra():
    v, f = lathe_d([(.001, SZ), (RC-.03, SZ), (RC, SZ-.012), (RC, SZ-.035), (RC-.022, SZ-.045), (RC-.022, .05), (RC+.02, .04), (RC+.03, -.01), (.001, -.01)], 72); add('chab', v, f, M('lime')); v, f = lathe_d([(RC-.019, .058), (RC-.018, .082)], 72); add('bnd', v, f, M('band')); v, f = lathe_d([(RC-.019, .172), (RC-.018, .190)], 72); add('bnd', v, f, M('band')); P_ = []
    for i in range(40): a = TAU*i/40; b = .055; r = RC-.017; q = [PO(a-b, r, .094), PO(a, r, .160), PO(a+b, r, .094)]; P_.append(tube_d(A3(q+[q[0]]), .0042, 5)); P_.append(ball_d(.0075, 6, PO(a+TAU/80, r, .148)))
    v, f, _ = merge(P_); add('warli', v, f, M('band')); 
    for a, col in ((.55, 'dupG'), (-.55, 'gamR')): v = [PO(a+q, r, SZ+.004+.003*math.sin(q*40)) for r in np.linspace(.24, .50, 5) for q in np.linspace(-.36, .36, 14)]; o = add('mat11', v, grid_faces(5, 14), M('seat11' if a > 0 else 'seat12')); o.modifiers.new('s', 'SOLIDIFY').thickness = .010
    P_ = []      # red mauli thread and a marigold string round the trunk
    for i in range(7): z = .62+.016*i; P_.append(tube_d(A3([(math.cos(t)*(TR*1.22+.004*(i % 2)), math.sin(t)*(TR*1.22+.004*(i % 2)), z+.006*math.sin(3*t+i)) for t in np.linspace(0, TAU, 40)]), .0055, 5))
    v, f, _ = merge(P_); add('mauli', v, f, M('b_rd')); P_ = [(*ball_d((.021, .021, .018), 8, (math.cos(t)*TR*1.38, math.sin(t)*TR*1.38, .80-.05*abs(math.sin(2.5*t)))), i % 2) for i, t in enumerate(np.linspace(0, TAU, 27)[:-1])]; v, f, mi = merge(P_); add('gajra', v, f, [M('gul2'), M('mus')], mi=mi)
def village():
    hut(-1.9, -4.3, .22, 1.8, 1.2, .90, seed=1); hut(1.55, -5.0, -.18, 1.6, 1.2, .86, True, seed=2); hut(4.2, -4.4, -.55, 1.6, 1.1, .84, seed=3); hut(-4.7, -4.9, .5, 1.6, 1.1, .84, True, seed=4); hut(0, -7.6, 0, 1.9, 1.2, .95, seed=5)
    for x, y, r in ((-.95, -3.25, .13), (-1.22, -3.15, .10), (.85, -4.1, .12), (1.62, -3.5, .10)): props.matka((x, y, 0), r, 'clay11')
    for a, r in ((1.60, .11), (1.86, .085)): props.matka(tuple(PO(a, .36, SZ)), r*.62, 'clay11')
    P_ = []
    for i in range(26): t = i/25; x = -3.4+6.4*t; P_.append((*tube_d(A3([(x, -3.55+.25*math.sin(t*9), 0), (x+.01, -3.55+.25*math.sin(t*9), .36+.03*math.sin(i*2.1))]), .018, 6), 0)) if abs(x-.15) > .55 else None
    for z in (.14, .28):
        for a, b in ((-3.4, -.42), (.72, 3.0)): P_.append((*tube_d(A3([(x, -3.55+.25*math.sin((x+3.4)/6.4*9), z+.01*math.sin(x*7)) for x in np.linspace(a, b, 20)]), .010, 5), 0))
    v, f, _ = merge([q for q in P_ if q]); add('fence', v, f, M('wood11'))
def far_things():
    a = np.linspace(-pi, pi, 420); o = []
    for r_, h0, k_, sd in ((46, 5.2, 'hill1', 3), (30, 1.9, 'hill2', 7)): rg = np.random.default_rng(sd); hh = h0*(.75+.28*np.sin(a*5+sd)+.18*np.sin(a*11+sd)+.07*np.sin(a*29)+.02*rg.normal(size=420)); hh[-1] = hh[0]; V = [(r_*math.sin(x), r_*math.cos(x), z) for x, h_ in zip(a, hh) for z in (-.3, max(.2, h_))]; q = add('hills', V, grid_faces(420, 2), M(k_), True); q.visible_shadow = False; o.append(q)
    R = random.Random(8); P_ = []; g = np.random.default_rng(6)
    for i in range(34):
        x_ = R.uniform(0, TAU); r = R.uniform(13, 22); c = PO(x_, r); h = R.uniform(1.6, 3.0); P_.append((*tube_d(A3([c, c+A3((0, 0, h*.6))]), .10, 6), 2)); n = 230; d = g.normal(size=(n, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; p = c+A3((0, 0, h*.8))+d*A3((h*.42, h*.42, h*.34))*g.uniform(.7, 1.05, (n, 1)); t = g.normal(size=(n, 3)); t /= np.linalg.norm(t, axis=1)[:, None]; b = np.cross(d, t); V = np.stack([p-t*.2, p+b*.13, p+t*.2, p-b*.13], 1).reshape(-1, 3); P_.append((V, [(4*j, 4*j+1, 4*j+2, 4*j+3) for j in range(n)], i % 2))
    v, f, mi = merge(P_); o.append(add('ftrees', v, f, [M('lfa'), M('lfb'), M('trunk11')], False, mi=mi)); return o
class Kites:
    def __init__(s):
        s.k = []
        for c, x, y, z, r in (('kiteA', -4.2, -11, 5.6, .42), ('kiteB', 3.6, -13, 7.2, .44), ('kiteA', 5, 12, 6.2, .42)): e = empty((x, y, z)); add('kite', [(0, 0, r), (r*.85, .05, .05), (0, 0, -r), (-r*.85, .05, .05), (r*.2, 0, -r*1.35), (-r*.2, 0, -r*1.35)], [(0, 1, 2, 3), (2, 4, 5)], M(c), False, e); s.k.append((e, A3((x, y, z))))
    def set(s, T):
        for i, (e, p) in enumerate(s.k): e.location = tuple(p+A3((.5*math.sin(T*.7+i*2), 0, .35*math.sin(T*.9+i)))); e.rotation_euler = (0, .4*math.sin(T*1.1+i*3), 0)
def build():
    mats10(); mats11(); surf.cloth('seat11', '#c9a13e', '#8e2f38', 26, .6, .03); surf.cloth('seat12', '#8e2f38', '#e3c27a', 26, .6, .03); near = set(bpy.data.objects); big_tree(); chabutra(); village(); R = random.Random(4)
    path_ = lambda x, y: (abs(x-.15-.25*math.sin(y*.8)) < .55 and y < 0) or (y < -2.4 and abs(x) < 6.2 and y > -9)
    mustard(6800, 2.35, 13, 3, path_); it = []
    for i in range(420):
        a = R.uniform(0, TAU); r = 1.12+.88*R.random()**.8; p = PO(a, r); it.append((p, tuft(R, R.uniform(.05, .11), 0, 6)))
        if R.random() < .35: h = R.uniform(.06, .10); it.append((p+A3((0, 0, h)), [(v, f, 2 if m < 4 else 3) for v, f, m in blossom(R, R.uniform(.016, .026), 0, cup=.25)]))
    V = []; F = []; mi = []; o = 0
    for c, parts in it:
        for v, f, m in parts: V.append(A3(v)+c); F += [tuple(i+o for i in q) for q in f]; mi += [m]*len(f); o += len(v)
    add('meadow', np.vstack(V), F, [M('grs'), M('stem'), M('lime'), M('mus')], True, mi=mi)
    # a lamp in the tree
    e = e0 = empty(tuple(PO(1.35, .62, 1.08))); v, f = lathe_d([(.001, 0), (.030, 0), (.032, .012), (.026, .016), (.026, .070), (.034, .078), (.012, .098), (.001, .100)], 24); add('lantern', v, f, M('blk11'), parent=e); fl = ball((.016, .016, .026), M('flame11'), (0, 0, .043), 12, parent=e); fl.scale = (1, 1, 1); tube(A3([(0, 0, .10), (.01, 0, .45)]), .003, M('blk11'), 5, parent=e); [tube(A3([(.030*math.cos(t), .030*math.sin(t), .014), (.030*math.cos(t), .030*math.sin(t), .078)]), .0022, M('blk11'), 5, parent=e) for t in np.linspace(0, TAU, 7)[:-1]]
    v, f = lathe_d([(.001, -.006), (2.05, -.006), (1.95, -.18), (1.5, -.55), (.9, -.95), (.3, -1.25), (.001, -1.32)], 60, 1, 1, .03, 11); add('island', v, f, M('soil')); near = [q for q in bpy.data.objects if q not in near]
    mini = set(bpy.data.objects); e = hut(-.95, -1.20, .35, 1.5, 1.1, .82, seed=9); e.scale = (.62,)*3; mustard(420, 1.35, 1.98, 11, lambda x, y: (x+.95)**2+(y+1.2)**2 < .55 or (abs(x) < .25 and y > 0)); mini = [q for q in bpy.data.objects if q not in mini]; bpy.context.view_layer.update(); W_ = bpy.data.collections.new('small'); sc_ = bpy.context.scene.collection
    for q in mini: W_.objects.link(q); sc_.objects.unlink(q)
    far_ = ('hut', 'plinth', 'thatch', 'fence', 'matka')
    for q in near:
        o_ = q.matrix_world.translation; x = [v.co for v in list(q.data.vertices)[:1]] if q.type == 'MESH' else []
        if math.hypot(o_[0]+(x[0][0] if x and not q.parent else 0), o_[1]+(x[0][1] if x and not q.parent else 0)) < 2.2 and not q.name.startswith('sarson'): W_.objects.link(q)
    gr = add('ground', [(-70, -70, 0), (70, -70, 0), (70, 70, 0), (-70, 70, 0)], [(0, 1, 2, 3)], M('soil'), False); far = far_things(); 
    puff = merge([(*ball_d((R.uniform(.42, .60), R.uniform(.42, .60), R.uniform(.36, .48)), 20, (R.uniform(-.40, .40), R.uniform(-.40, .40), R.uniform(-.2, .2))), 0) for _ in range(10)]+[(*ball_d((.62, .62, .56), 24), 0)]); pf = [add('puff', puff[0], puff[1], M('cloudw'), loc=tuple(q), scale=k) for q, k in ((PUFF, 1.), (PO(.9, 1.5, 2.6), .55), (PO(3.6, 1.7, 2.2), .5), (PO(5.2, 1.6, 2.7), .6))]
    for q in pf: q.visible_shadow = False; W_.objects.link(q)
    return dict(W=W_, lant=e0, near=near, far=far, ground=gr, flame=fl, lamp=PO(1.35, .62, 1.12), puffs=pf, kites=Kites())
