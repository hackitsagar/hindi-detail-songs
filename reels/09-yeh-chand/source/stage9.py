"""An evening on the lake: shikara, moored houseboat with its landing and carved veranda, shore, slopes, water.
Water level z = 0. +x is the open view he frames, +y the sunset side, the houseboat lies towards -x."""
from people9 import *
from archi import bx, col_d
import archi
TAU = 2*pi
def noise1(x, seed, oct=5, f=1.): r = np.random.default_rng(seed); y = 0*x; [None for _ in ()]; return sum(np.sin(x*round(f*2**k*r.uniform(.8, 1.2))+r.uniform(0, TAU))*.55**k for k in range(oct))
def mats_stage():
    f = flat; timber('walnut', '#6d4530', '#9a6b48', .70); timber('varn', '#a5672e', '#6b3f22', .72); timber('varn2', '#8a5330', '#5e3a24', .74); timber('cedar', '#8f6242', '#6a452e', .66, (2, 2, 9)); timber('paddle', '#b0793f', '#7a5236', .74); cloth('canopy', '#e8dcc0', trans=.45); cloth('saff', '#d49a3e', trans=.35); cloth('madder', '#8f3a36', trans=.05); cloth('cushc', '#e2d3b4', trans=.05); f('rope9', '#b59a6c', .9, .2, 40, .8); f('lotl', '#4f7a56', .45, .2, 6, .2, trans=.2); f('lotb', '#dc8d9c', .5, .12, 6, .1, trans=.4); f('fend', '#4a3a30', .8, .2, 20, .5); glow('lampw9', '#ff9a3c', 1.5); glow('winw9', '#ff9d48', 1.3)
    # crewel upholstery: cream ground, madder flowers, chain-stitch vines
    m, n, l = surf._start('crewel'); tc = n.new('ShaderNodeTexCoord'); ob = tc.outputs['Object']; mt = surf._math; v = n.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = 19; v.inputs['Randomness'].default_value = .55; l.new(ob, v.inputs['Vector']); d = v.outputs['Distance']; w = n.new('ShaderNodeTexWave'); w.inputs['Scale'].default_value = 7.; w.inputs['Distortion'].default_value = 7.; w.inputs['Detail'].default_value = 1.; l.new(ob, w.inputs['Vector']); vine = mt(n, l, 'GREATER_THAN', w.outputs['Fac'], .975); p1 = mt(n, l, 'LESS_THAN', d, .30); p2 = mt(n, l, 'LESS_THAN', d, .19); p3 = mt(n, l, 'LESS_THAN', d, .09); c = surf._mix(n, l, vine, hexc('#e6d6b6'), hexc('#6d7a55')); c = surf._mix(n, l, p1, c, hexc('#93403a')); c = surf._mix(n, l, p2, c, hexc('#c98a6a')); c = surf._mix(n, l, p3, c, hexc('#7d2f2f')); th = surf._noise(n, l, ob, 160, 2); surf._pbr(m, n, l, c, mt(n, l, 'ADD', mt(n, l, 'ADD', p1, vine), mt(n, l, 'MULTIPLY', th, .4)), .9, .6, .008, sheen=.35)
    for i, (a, b) in enumerate((('#5f7a72', '#46625c'), ('#6d7d92', '#5a6a82'), ('#8495aa', '#76879f'))): f(f'ridge{i}', a, .95, .16, .35, 0, bs=1); 
    f('shore', '#5c6b50', .95, .2, 1.5, .3, bs=5)
def lathex(V): return V
class Shikara:
    """2.9 units long, low, pointed at both ends; everything belongs to one rocking empty"""
    L, B = 3.1, .36
    def __init__(s):
        s.r = empty(); n = 60; U = np.linspace(-1, 1, n); prof = [(0, -.06), (.55, -.055), (.86, .01), (.97, .09), (1.02, .165), (1.045, .185), (.99, .188), (.955, .165), (.90, .09), (.80, .055), (0, .050)]; m = len(prof); V = []; 
        for u in U:
            au = abs(u); b = s.B*max(.012, 1-au**2.7)**.80; rise = .34*max(0, au-.52)**2.0/.23*.55
            for sg in (-1, 1):
                for w_, z_ in (prof if sg < 0 else prof[::-1]): V.append((u*s.L/2*(1+.05*max(0, z_)), sg*b*w_, z_+rise))
        k = 2*m; F = []; mi = []
        for i in range(n-1):
            for j in range(k-1): q = min(j, k-2-j); F.append((i*k+j, (i+1)*k+j, (i+1)*k+j+1, i*k+j+1)); mi.append(1 if q in (3, 4, 5) else 2 if q > 6 else 0)
        add('shik', V, F, [M('varn2'), M('varn'), M('walnut')], True, s.r, mi=mi)
        for sg in (-1, 1):       # short decks close the narrow ends
            q = [(sg*u*s.L/2*1.008, s.B*max(.012, 1-u**2.7)**.80*w_, .164+.34*max(0, u-.52)**2.0/.23*.55+.010*(1-w_*w_)) for u in np.linspace(.74, 1., 9) for w_ in np.linspace(-.97, .97, 7)]; add('fdeck', q, grid_faces(9, 7), M('varn2'), True, s.r).modifiers.new('s', 'SOLIDIFY').thickness = .012
        P = [box_d(.028, 2*s.B*.80, .016, (x, 0, .056)) for x in np.linspace(-1.0, 1.0, 32)]; v, f, _ = merge(P); add('deck', v, f, M('varn'), False, s.r)
        def cush(c, sz, mt='crewel', r=.03, pip=True):
            sx, sy, sz_ = sz; V = []; nu, nv = 15, 15
            for sg in (1, -1):
                for i in range(nu):
                    for j in range(nv):
                        a, b = -1+2*i/(nu-1), -1+2*j/(nv-1); e = (max(0, 1-abs(a)**6)*max(0, 1-abs(b)**6))**.42; V.append((c[0]+a*sx/2, c[1]+b*sy/2, c[2]+sg*sz_/2*e))
            o = len(V)//2; F = grid_faces(nu, nv)+[tuple(o+x for x in f_[::-1]) for f_ in grid_faces(nu, nv)]; add('cush', V, F, M(mt), parent=s.r)
            if pip: tube(np.array([(c[0]+sx/2*x, c[1]+sy/2*y, c[2]) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))]), .0055, M('saff'), 6, parent=s.r)
        s.cush = cush
        # seats: his at -x, hers (wide enough for two) at +x, a strip of side cushion along +y
        cush((-.40, 0, .155), (.30, .56, .085)); cush((.42, 0, .155), (.30, .58, .085)); cush((0, .235, .135), (.56, .12, .065)); cush((-.585, 0, .32), (.075, .54, .30)); cush((.600, 0, .32), (.075, .56, .30))
        v, f, _ = merge([box_d(.30, .55, .055, (-.40, 0, .092)), box_d(.30, .57, .055, (.42, 0, .092)), box_d(.56, .11, .045, (0, .235, .085)), box_d(.022, .56, .36, (-.632, 0, .24)), box_d(.022, .58, .36, (.648, 0, .24))]); add('bench', v, f, M('varn2'), False, s.r)
        # canopy: thin turned posts, bowed roof, scalloped fringe
        px, py, zt = .70, .305, 1.075; P = []
        for x in (-px, px):
            for y in (-py, py): P.append((*lathe_d([(.001, .15), (.013, .15), (.013, .22), (.019, .24), (.012, .27), (.0105, .55), (.015, .57), (.0105, .59), (.0105, .98), (.018, 1.0), (.012, 1.04), (.012, zt+.01), (.001, zt+.01)], 12), (x, y)))
        v, f, _ = merge([(np.array(a)+A3((c[0], c[1], 0)), b) for a, b, c in P]+[tube_d(np.array([(-px-.12, y, zt), (px+.12, y, zt)]), .012, 8) for y in (-py-.03, py+.03)]+[tube_d(np.array([(x, y, zt+.115*(1-(y/(py+.03))**2)) for y in np.linspace(-py-.03, py+.03, 11)]), .010, 8) for x in (-px-.10, -.25, .25, px+.10)]); add('posts', v, f, M('varn'), parent=s.r)
        V = [(x, y, zt+.012+.118*(1-(y/(py+.045))**2)+.004*math.sin(x*22+y*9)) for x in np.linspace(-px-.16, px+.16, 30) for y in np.linspace(-py-.045, py+.045, 15)]; o = add('roof', V, grid_faces(30, 15), M('canopy'), parent=s.r); o.modifiers.new('s', 'SOLIDIFY').thickness = .008
        s.fr = []; 
        def fringe(P0, nrm_, N):       # scallops hanging from an edge
            nn = N*10+1; t = np.linspace(0, 1, nn); base = np.array([np.interp(t, np.linspace(0, 1, len(P0)), A3(P0)[:, k]) for k in range(3)]).T; dr = .030+.034*np.abs(np.sin(t*N*pi)); s.fr.append((base, dr, A3(nrm_), len(s.fr))); o = add('fringe9', np.zeros((nn*5, 3)), grid_faces(nn, 5), [M('saff'), M('madder')], parent=s.r, mi=[1 if j == 3 else 0 for i in range(nn-1) for j in range(4)]); o.modifiers.new('s', 'SOLIDIFY').thickness = .004; s.fr[-1] = (*s.fr[-1], o)
        for sg in (-1, 1): fringe([(x, sg*(py+.045), zt+.012) for x in np.linspace(-px-.16, px+.16, 20)], (0, sg, 0), 17); fringe([(sg*(px+.16), y, zt+.012+.118*(1-(y/(py+.045))**2)) for y in np.linspace(-py-.045, py+.045, 20)], (sg, 0, 0), 9)
        # heart paddle along the inside edge
        q = [(0, -.060), (.030, -.030), (.046, .010), (.040, .040), (.022, .052), (0, .038), (-.022, .052), (-.040, .040), (-.046, .010), (-.030, -.030)]; V = [(x, .004*sg, z) for sg in (1, -1) for x, z in q]; k = 10; F = [tuple(range(k))[::-1], tuple(range(k, 2*k))]+[(i, (i+1) % k, k+(i+1) % k, k+i) for i in range(k)]; e = empty((-.05, -.262, .108), (pi/2-.3, 0, pi/2), parent=s.r); o = add('pad', V, F, M('paddle'), False, e, (0, -.0, -.36)); tube(np.array([(0, 0, -.33), (0, 0, .46)]), .0085, M('paddle'), 8, parent=e); tube(np.array([(-.03, 0, .46), (.03, 0, .46)]), .0085, M('paddle'), 8, parent=e)
    def set(s, T, x=0, rock=1., wind=.4):
        s.r.location = (x, 0, .006*rock*math.sin(T*1.3)); s.r.rotation_euler = (.010*rock*math.sin(T*1.1+.4), .004*rock*math.sin(T*.9), 0)
        for base, dr, n_, i, o in s.fr: k = np.linspace(0, 1, 5); u = np.linspace(0, 1, len(base)); sw = (.010+.022*wind)*np.sin(T*2.6+u*14+i*1.7)[:, None]; V = base[:, None]-A3((0, 0, 1))*(dr[:, None]*k[None])[..., None]+n_*(sw*k[None]**1.5+.004)[..., None]; setv(o, V.reshape(-1, 3))
HX, HY, HZ = -1.55, .80, .235       # veranda front edge (x), landing side (y), deck height
def houseboat():
    D = {}; x0, x1, y0, y1 = HX-1.75, HX, HY, HY+1.35; zt = HZ+1.30; P = []; W, T_, C_, G_, LW = 0, 1, 2, 3, 4; mats = [M('cedar'), M('walnut'), M('varn2'), M('win9d'), M('winw9')]
    P += [bx(T_, 7.2, y1-y0+.10, .20, x1-3.55, (y0+y1)/2, .06), bx(W, 7.2, y1-y0+.16, .035, x1-3.55, (y0+y1)/2, HZ-.045)]
    P += [bx(W if i % 2 else C_, .096, y1-y0+.04, .022, x1-.05-.1*i, (y0+y1)/2, HZ-.012) for i in range(18)]
    # cabin: plank walls, carved windows, door to the veranda
    cx = x0; ym = (y0+y1)/2; P += [bx(W, 5.3, .04, 1.28, cx-2.65, y0+.10, HZ+.64), bx(W, 5.3, .04, 1.28, cx-2.65, y1-.10, HZ+.64)]+[bx(W if i % 2 else C_, .04, .135, 1.28, cx, y0+.07+.135*i+.0675, HZ+.64) for i in range(9) if i not in (4,)]
    P += [bx(G_, .02, .40, .98, cx+.012, ym-.0, HZ+.50), bx(LW, .02, .30, .34, cx+.020, ym, HZ+.72), bx(T_, .035, .05, 1.06, cx+.03, ym-.22, HZ+.53), bx(T_, .035, .05, 1.06, cx+.03, ym+.22, HZ+.53), bx(T_, .035, .50, .06, cx+.03, ym, HZ+1.06), bx(T_, .03, .32, .02, cx+.034, ym, HZ+.72), bx(T_, .03, .02, .36, cx+.034, ym, HZ+.72), bx(T_, .03, .32, .03, cx+.034, ym, HZ+.53), bx(C_, .03, .30, .34, cx+.03, ym, HZ+.28)]
    for i in range(5): xx = cx-.55-.95*i; P += [bx(LW, .40, .012, .44, xx, y0+.074, HZ+.74), bx(T_, .52, .03, .05, xx, y0+.07, HZ+1.0), bx(T_, .52, .03, .05, xx, y0+.07, HZ+.48), bx(T_, .045, .03, .54, xx-.235, y0+.07, HZ+.74), bx(T_, .045, .03, .54, xx+.235, y0+.07, HZ+.74), bx(T_, .022, .025, .46, xx, y0+.066, HZ+.74), bx(T_, .42, .025, .022, xx, y0+.066, HZ+.80)]
    # roof with deep eaves, fretwork below
    P += [bx(T_, 7.5, y1-y0+.34, .045, x1-3.62, ym, zt+.02), bx(C_, 7.3, y1-y0+.18, .05, x1-3.58, ym, zt+.065)]
    def fret(a, b, N):
        a, b = A3(a), A3(b); d = b-a; L = np.linalg.norm(d); o = []; w = L/N; al = abs(d[0]) > abs(d[1])
        for i in range(N): c = a+d*(i+.5)/N; prof = [(-w*.5, 0), (w*.5, 0), (w*.5, -.045), (w*.40, -.078), (w*.20, -.102), (0, -.110), (-w*.20, -.102), (-w*.40, -.078), (-w*.5, -.045)]; V = [((c[0]+p, c[1]+sg*.007, c[2]+z) if al else (c[0]+sg*.007, c[1]+p, c[2]+z)) for sg in (-1, 1) for p, z in prof]; k = 9; o.append((V, [tuple(range(k)), tuple(range(k, 2*k))[::-1]]+[(i_, k+i_, k+(i_+1) % k, (i_+1) % k) for i_ in range(k)], T_))
        return o
    P += fret((x1+.06, y0-.10, zt), (x1+.06, y1+.10, zt), 13)+fret((x0, y0-.10, zt), (x1+.06, y0-.10, zt), 15)
    def post(x, y, special=False):
        q = [(.001, HZ), (.040, HZ), (.040, HZ+.05), (.030, HZ+.07), (.034, HZ+.11), (.024, HZ+.15), (.028, HZ+.34), (.036, HZ+.40), (.028, HZ+.46), (.022, HZ+.50), (.020, HZ+.92), (.030, HZ+.96), (.022, HZ+1.0), (.030, HZ+1.06), (.042, HZ+1.12), (.044, zt), (.001, zt)]; v, f = lathe_d(q, 20, 1, 1, .10 if special else .0, 10 if special else 14); o = [(np.array(v)+A3((x, y, 0)), f, C_ if special else T_)]
        if special: o += [(*ball_d((.050, .050, .026), 18, (x, y, HZ+.40)), T_), (*ball_d((.040, .040, .020), 18, (x, y, HZ+.96)), T_)]+[(*ball_d((.012, .010, .024), 8, (x+.046*math.cos(a), y+.046*math.sin(a), HZ+1.08)), C_) for a in np.linspace(0, TAU, 9)[:-1]]
        return o
    P += post(x1-.04, y0+.05, True)+post(x1-.04, y1-.05)+post(x0+.10, y0+.05)+post(x0+.10, y1-.05)
    def rail(a, b, n):
        a, b = A3(a), A3(b); d = b-a; al = abs(d[0]) > abs(d[1]); sz = lambda t, h: ((abs(d[0]), t, h) if al else (t, abs(d[1]), h)); c = (a+b)/2; o = [bx(T_, *sz(.040, .026), c[0], c[1], HZ+.335), bx(T_, *sz(.024, .018), c[0], c[1], HZ+.055)]
        for i in range(n): p = a+d*(i+.5)/n; v, f = lathe_d([(.001, HZ+.06), (.009, HZ+.06), (.016, HZ+.13), (.008, HZ+.19), (.016, HZ+.25), (.009, HZ+.325), (.001, HZ+.325)], 10); o.append((np.array(v)+A3((p[0], p[1], 0)), f, C_))
        return o
    P += rail((x1-.04, y0+.46, 0), (x1-.04, y1-.08, 0), 8)+rail((x0+.14, y0+.05, 0), (x0+.80, y0+.05, 0), 7)+rail((x0+.14, y1-.05, 0), (x1-.08, y1-.05, 0), 16)
    # landing: two broad steps down to the water, on posts
    P += [bx(W if i % 2 else C_, .105, .30, .026, x1+.72-.110*i, y0-.17, .165) for i in range(16)]+[bx(T_, 1.80, .030, .050, x1-.10, y0-.315, .140)]+[bx(T_, .05, .05, h, x, y0-.30, z) for x, h, z in ((x1+.75, .34, .02), (x1-.98, .34, .02), (x1+.18, .80, .22))]+[bx(C_, .07, .07, .03, x1+.18, y0-.30, .63)]
    v, f, mi = merge(P); o = add('hboat', v, f, mats, False, mi=mi); o.modifiers.new('b', 'BEVEL').width = .003; D['o'] = o
    # low table, lamp, a floor cushion
    D['tab'] = A3((x0+.42, y1-.42, HZ)); tx, ty = D['tab'][:2]; v, f, _ = merge([lathe_d([(.001, .19), (.155, .19), (.165, .197), (.165, .207), (.155, .212), (.001, .212)], 40)]+[tube_d(np.array([(.11*math.cos(a), .11*math.sin(a), 0), (.085*math.cos(a), .085*math.sin(a), .10), (.12*math.cos(a), .12*math.sin(a), .195)]), np.array([.013, .010, .014]), 8) for a in (.5, 2.07, 3.64, 5.21)]); add('tab', v, f, M('walnut'), loc=(tx, ty, HZ)); D['tz'] = HZ+.212
    v, f, _ = merge([lathe_d([(.001, 0), (.030, 0), (.034, .012), (.012, .022), (.010, .050), (.001, .050)], 18)]); add('lb', v, f, M('brass'), loc=(tx-.09, ty+.06, HZ+.212)); D['lamp'] = ball((.0095, .0095, .022), M('lampw9'), (tx-.09, ty+.06, HZ+.279), 14); D['lp'] = A3((tx-.09, ty+.06, HZ+.30))
    v, f, _ = merge([tube_d(np.array([(x, y0-.350, .185), (x, y0-.352, .055)]), np.array([.026, .026]), 12) for x in (x1+.05, x1+.62)]); add('fender', v, f, M('fend')); D['moor'] = A3((x1+.18, y0-.33, .52)); return D
def lotus(cx, cy, n, seed, r=.8):
    R = random.Random(seed); P = []; B = []
    for i in range(n):
        x, y = cx+R.uniform(-r, r), cy+R.uniform(-r, r)*.6; a0 = R.uniform(0, TAU); q = R.uniform(.05, .105); k = 20; V = [(x, y, .010)]+[(x+q*(1+.06*math.sin(3*a))*math.cos(a+a0), y+q*(1+.05*math.sin(4*a))*math.sin(a+a0), .012+.010*(1+math.sin(5*a+i))) for a in np.linspace(.16, TAU-.16, k)]; P.append((V, [(0, j, j+1) for j in range(1, k)]))
    v, f, _ = merge(P); add('pads', v, f, M('lotl')); 
    for i in range(max(1, n//9)):
        x, y = cx+R.uniform(-r, r)*.8, cy+R.uniform(-r, r)*.5; Q = []
        for ring, (m, L, op) in enumerate(((6, .062, .35), (7, .070, .75), (8, .066, 1.15))):
            for j in range(m): a = TAU*j/m+ring*.4; c, s_ = math.cos(a), math.sin(a); V = [(c*(w0*math.sin(op*t)*L*t)-s_*b, s_*(w0*math.sin(op*t)*L*t)+c*b, .11+L*t*math.cos(op*t*.9)) for w0 in (1.,) for t in np.linspace(0, 1, 6) for b in np.array([-1, 0, 1])*.017*math.sin(pi*min(.98, t*.86+.12))]; Q.append((V, grid_faces(6, 3)))
        v, f, _ = merge(Q); o = add('lotus', v, f, M('lotb'), loc=(x, y, 0)); o.modifiers.new('s', 'SOLIDIFY').thickness = .002; tube(np.array([(x, y, -.03), (x+.006, y, .115)]), .005, M('lotl'), 6)
class Lake:
    def __init__(s):
        m, s.st = river(); s.m = m; add('lake', [(-160, -160, -.003), (160, -160, -.003), (160, 160, -.003), (-160, 160, -.003)], [(0, 1, 2, 3)], m, False); s.n = 110; g = np.linspace(-1, 1, s.n); s.X, s.Y = np.meshgrid(g*1.9, g*1.3); s.o = add('near', np.stack([s.X, s.Y, s.X*0], -1).reshape(-1, 3), grid_faces(s.n, s.n), m)
    def set(s, T, k=.10, rip=None, amp=0, c=(0, -.6), col=(.012, .034, .040), ior=1.45):
        """rip = seconds since a ring of ripples started at c"""
        [x for x in s.m.node_tree.nodes if x.type == 'BSDF_PRINCIPLED'][0].inputs['IOR'].default_value = ior
        e = np.clip((1-np.abs(s.X/1.9))*6, 0, 1)*np.clip((1-np.abs(s.Y/1.3))*6, 0, 1); X, Y = s.X+c[0], s.Y+c[1]; Z = .0011*np.sin(X*5+Y*3+T*1.3)+.0009*np.sin(-X*3.1+Y*7+T*1.7)
        if rip is not None and rip > 0: r = np.hypot(X-c[0], (Y-c[1])); Z = Z+amp*np.sin(34*(r-.30*rip))*np.exp(-((r-.30*rip)/.16)**2)*math.exp(-rip*1.5)*2.
        setv(s.o, np.stack([X, Y, Z*e-.006*(1-e)], -1).reshape(-1, 3)); s.st(T, col, k)
def surroundings():
    # slopes in three depths, all the way round, low towards +x and -x where the portraits are framed
    for i, (R_, h0, sd) in enumerate(((52, 3.3, 3), (74, 7.0, 8), (105, 12.5, 21))):
        a = np.linspace(0, TAU, 361); hh = h0*(1+.20*noise1(a, sd, 5, 3.)+.07*noise1(a, sd+9, 4, 21.)); hh *= 1-.28*np.exp(-((np.angle(np.exp(1j*(a-pi/2-.12))))/.38)**2); nz = 9; V = []; q = np.linspace(0, 1, nz); rg = np.random.default_rng(sd).normal(size=(nz, 361))
        for j, t in enumerate(q): r = R_*(1+.10*t)+(.35*np.sin(a*70+j*2)+.4*np.sin(a*41-j))*(1-t); V += [(r_*math.cos(x), r_*math.sin(x), max(-.2, z)) for r_, x, z in zip(r, a, hh*t**.9)]
        add('ridge', V, [f_[::-1] for f_ in grid_faces(nz, 361)], M(f'ridge{i}'))
    a = np.linspace(0, TAU, 241); V = [(r*math.cos(x), r*math.sin(x), z+.05*math.sin(x*37)*(z > 0)) for r, z in ((24.5, -.05), (25.2, .16), (27, .30), (34, .5)) for x in a]; add('bank', V, [f_[::-1] for f_ in grid_faces(4, 241)], M('shore'))
    T_ = [kit.tree((0, 0, -90), 1.4, ('ntree', 'ntree2'), 60+i, 900, .13, 'dark', 1.0) for i in range(3)]; R = random.Random(5)
    for i in range(150): x = TAU*i/150+R.uniform(-.015, .015); r = R.uniform(25.6, 29); s = R.uniform(.55, 1.25)*(1 if R.random() < .8 else 1.35); o = T_[i % 3]; dup(o, (r*math.cos(x), r*math.sin(x), .05), R.uniform(0, 6), (s*.8, s*.8, s))
    # long low roofs along the far water
    for k, x in enumerate((-.13, .06, .30, .62, 1.05, 1.42, 1.86, 2.3, 2.75, 3.02, 3.23, 3.5, 4.1, 5.2)):
        r = 24; L = R.uniform(2.0, 3.4); P = [bx(0, L, .9, .10, 0, 0, .05), bx(0, L*.9, .7, .50, -.1*L*.3, 0, .35), bx(1, L*1.02, 1.05, .06, 0, 0, .64), bx(1, L*.94, .5, .10, 0, 0, .71)]+[bx(2, .16, .02, .20, -L*.4+j*L*.8/6, -.36, .38) for j in range(6)]; v, f, mi = merge(P); add('far', v, f, [M('farw'), M('farr'), M('winw9')], False, loc=(r*math.cos(x), r*math.sin(x), 0), rot=(0, 0, x-pi/2), mi=mi)
def dup(o, loc, rz, s):
    q = bpy.data.objects.new('d', o.data); bpy.context.scene.collection.objects.link(q); q.location = loc; q.rotation_euler = (0, 0, rz); q.scale = s; return q
def build():
    mats_stage(); f = flat; f('win9d', '#2a1c16', .5, .1, 5, 0); f('ntree', '#4a6a48', .9, .2, 5, 0, trans=.15); f('ntree2', '#5d7a4c', .9, .2, 5, 0, trans=.15); f('farw', '#a9805c', .9, .1, 5, 0); f('farr', '#8a6a58', .9, .1, 5, 0)
    return dict(sh=Shikara(), hb=houseboat(), lk=Lake(), lo=(lotus(-2.35, -1.35, 24, 3, .45), lotus(-3.6, -.6, 40, 5, 1.0), lotus(1.05, 1.9, 14, 9, .35), lotus(1.9, 1.5, 0, 6) if 0 else None), su=surroundings())
