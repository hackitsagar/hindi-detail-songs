"""Reel 7: one continuous neighbourhood of Banaras - lane, chaat stall, passage, ghat, river, courtyard, lane again."""
from props import *
import path as PT
import os; GHAT_OFF = float(os.environ.get('GHAT_OFF', 28.6))   # 29.5 renders the overlap frames whose shadow fades out
from path import sm
GR = {}; NOW = [None]
class grp:
    def __init__(s, k): s.k = k
    def __enter__(s): s.a = set(bpy.data.objects)
    def __exit__(s, *e): GR.setdefault(s.k, []).extend(o for o in bpy.data.objects if o not in s.a)
def paving(x0, x1, y0, y1, seed=0, sx=.42, sy=.30, z=0, jit=.010, m='slab'):
    """individually cut, slightly uneven stones"""
    R = random.Random(seed); P = [box_d(x1-x0, y1-y0, .02, ((x0+x1)/2, (y0+y1)/2, z-.055))]; y = y0
    while y < y1-.02:
        h = min(R.uniform(.8, 1.25)*sy, y1-y); h = y1-y if y1-y-h < .1 else h; x = x0-R.uniform(0, .2)
        while x < x1-.02:
            w = R.uniform(.7, 1.4)*sx; a, b = max(x, x0), min(x+w, x1)
            if b-a > .03: g = .007; v, f = box_d(b-a-2*g, h-2*g, .06, ((a+b)/2, y+h/2, z-.03)); v = np.array(v); t = v[:, 2] > z-.02; v[t, 2] += R.uniform(-jit, 0)+np.array([R.uniform(-jit, jit)*.35 for _ in range(t.sum())]); v[t, 0] += np.sign((a+b)/2-v[t, 0])*.006; v[t, 1] += np.sign(y+h/2-v[t, 1])*.006; P.append((v, f))
            x += w
        y += h
    v, f, _ = merge(P); return add('paving', v, f, M(m), False)
def wires(P, m='iron', r=.006): v, f, _ = merge([tube_d(garland_pts(a, b, s, 14), r, 5) for a, b, s in P]); return add('wires', v, f, M(m))
def shrine(loc, rz, seed=0):
    e = empty(loc, (0, 0, rz)); v, f, mi = merge(opening(0, 0, .24, .34, -.02, 5, .05, .05, 1, 0)+[(*box_d(.40, .16, .04, (0, -.08, -.02)), 0), (*box_d(.40, .10, .03, (0, -.05, .43)), 0)]+chajja(0, .45, .42, .14, 0, 0, .05)); add('shr', v, f, [M('trim'), M('vermil')], False, e, mi=mi); ball((.05, .035, .062), M('vermil'), (0, -.04, .065), 14, parent=e); ball((.034, .028, .034), M('vermil'), (0, -.045, .145), 12, parent=e); v, f, _ = merge([ball_d(.014, 7, (.052*math.sin(a), -.075, .10-.050*math.cos(a))) for a in np.linspace(-2.2, 2.2, 13)]); add('shg', v, f, M('mari7'), parent=e); return diya((.09, -.10, .0), e, .8)+(e,)
# ---------------------------------------------------------------- the city
def lane():
    Q = pi/2; D = {}
    house((-.75, -10.15), Q, 2.2, floors=3, col='p_ivory', paint='doorb', seed=3, shop=-.25, style=['j', 'w']); house((-.75, -12.4), Q, 2.28, floors=3, col='p_ochre', paint='doorg', seed=8, style=['b', 'v'])
    house((.75, -10.05), -Q, 2.1, floors=2, col='p_terra', paint='doorg', seed=5, shop=.18, style=['b'], top=True); house((.75, -12.15), -Q, 2.05, floors=3, col='p_blue', paint='doorr', seed=12, style=['j', 'w']); house((.75, -14.2), -Q, 2.0, floors=3, col='p_sand', paint='doorb', seed=17, style=['w', 'b'])
    house((-.05, -14.95), pi, 2.0, .9, 2, 'p_green', 'doorb', 21, style=['w'], dr=False, top=False); P = window(-.12, .62, .42, .62, 0, 0, True, 1.15)+chajja(-.12, 1.36, .75, .2, 0, T_, .05); o = build('bluewin', P, [M('p_green'), M('trim'), M('woodd'), M('doorb'), M('dark9'), M('win7'), M('brass')], loc=(-.05, -14.93), rot=(0, 0, pi)); D['bw'] = Garland((-.28, -14.86, 1.36), (.40, -14.86, 1.36), .10, 18)
    for q in (-1, 1): house((q*1.62, -8.92), pi, 1.58, .3, 3, 'p_ochre' if q < 0 else 'p_pink', 'doorb' if q > 0 else 'doorg', 31+q, style=['w', 'j'], dr=True, top=False)
    toran((0, -9.0, 0)); paving(-.78, .78, -15.0, -8.9, 1); add('step', *box_d(1.6, .22, .05, (0, -9, .0)), M('trim'), False)
    D['sh'] = shrine((-.735, -11.36, .62), Q); sign('phool', .82, .27, (-.55, -10.40, 1.10), Q, -.12); sign('saree', .86, .24, (.55, -9.88, 1.10), -Q, -.12); sign('shubh', .15, .125, (-.742, -12.92, 1.02), Q, board=False); sign('labh', .15, .125, (-.742, -12.28, 1.02), Q, board=False); sign('paan', .36, .21, (.70, -12.78, 1.30), -Q)
    wires([((-.75, y, z), (.75, y+dy, z+dz), .10) for y, z, dy, dz in ((-9.7, 2.6, .5, .1), (-9.8, 2.55, .9, -.1), (-11.4, 2.75, -.5, .0), (-12.8, 2.5, .6, .2), (-13.0, 2.45, .3, .1))]+[((.73, -9.2, 2.35), (.73, -14.9, 2.45), .12), ((-.73, -9.2, 2.5), (-.73, -13.4, 2.6), .1)])
    D['hang'] = [Hang((-.70, -11.55, 2.28), (.70, -11.75, 2.30), .62, 'r_saff', 'zari', 1), Hang((-.70, -13.05, 2.42), (.35, -13.0, 2.42), .75, 'r_pink', None, 2.3), Hang((.62, -9.62, 1.02), (.62, -9.38, 1.02), .62, 'sari', 'zari', .6, 9, 9, 3), Hang((.60, -10.36, 1.02), (.60, -10.12, 1.02), .56, 'r_green', 'zari', 3, 9, 9, 3)]
    # flowers: strings over the lane, baskets by the seller, hanging strands in the shop
    D['g'] = [Garland((-.72, -10.75, 1.95), (.72, -10.95, 1.98), .24, 40, ph=1), Garland((-.72, -12.5, 2.0), (.72, -12.4, 1.95), .22, 38, ('mari8', 'mari7', 'jasmine'), ph=2.2)]+[Garland((-.60+.0*i, -10.02-.12*i, 1.03), (-.60, -10.02-.12*i, 1.03), 0, 14, (('mari7',), ('mari8',), ('jasmine', 'rosep'), ('mari7', 'mari8'), ('rosep',), ('mari7',))[i], .026, 2, .46+.10*(i % 3), i*1.3) for i in range(6)]
    for g in D['g'][2:]:
        for i, o in enumerate(g.o): g.P[i] = g.P[i]-np.array([0, 0, .038*i]); o.location = tuple(g.P[i])
        g.k = np.linspace(0, 1, g.n)
    for i, (x, y, k) in enumerate(((-.40, -10.72, 'mari7'), (-.34, -11.00, 'rosep'), (-.60, -10.88, 'mari8'), (-.58, -11.12, 'jasmine'))): add('bk', *lathe_d([(.09, 0), (.12, .05), (.145, .10), (.14, .105), (.115, .055), (.02, .05)], 22), M('cane'), loc=(x, y, 0)); v, f, mi = heap('ball', None, .125, .07, 60, .024, i); add('bh', v, f, M(k), loc=(x, y, .085))
    # hero garland and bell on the gate
    D['hero'] = [Garland((-.58, -8.89, 1.64), (.02, -8.89, 1.66), .17, 26, ('mari7', 'mari8'), .030, 2, ph=.4), Garland((.02, -8.89, 1.66), (.58, -8.89, 1.64), .15, 26, ('mari8', 'mari7'), .030, 2, ph=1.9)]; D['tail'] = []
    for i, (x, n, kk) in enumerate(((-.58, 13, ('mari7',)), (-.44, 8, ('jasmine',)), (.02, 7, ('mari7', 'jasmine')), (.40, 9, ('jasmine',)), (.58, 14, ('mari8',)))):
        g = Garland((x, -8.885, 1.63), (x, -8.885, 1.63), 0, n, kk, .027, 2, 1, i*1.1)
        for j, o in enumerate(g.o): g.P[j] = g.P[j]-np.array([0, 0, .040*j]); o.location = tuple(g.P[j])
        g.k = np.linspace(0, 1, n)*1.0; D['tail'].append(g)
    b = D['bell'] = empty((-.075, -8.84, 1.62)); v, f, _ = merge([tube_d(np.array([(0, 0, .02), (0, 0, -.10)]), .0045, 6), lathe_d([(.004, -.095), (.016, -.10), (.020, -.115), (.034, -.125), (.043, -.150), (.047, -.185), (.054, -.212), (.066, -.232), (.066, -.238), (.058, -.238), (.045, -.205), (.036, -.15), (.004, -.13)], 36), *[(np.array(tube_d(np.array([(r*math.cos(a), r*math.sin(a), z) for a in np.linspace(0, TAU, 30)]), .0022, 5)[0]), tube_d(np.zeros((30, 3))+np.arange(30)[:, None], .01, 5)[1]) for r, z in ((.0475, -.178), (.0475, -.185), (.056, -.212))]]); add('bell', v, f, M('brass'), parent=b); c = D['clap'] = empty((0, 0, -.14), parent=b); v, f, _ = merge([tube_d(np.array([(0, 0, 0), (0, 0, -.095)]), .004, 6), ball_d(.013, 10, (0, 0, -.10))]); add('clap', v, f, M('brass'), parent=c)
    v, f, _ = merge([xf(leaf_d(.155, .021), (x+.012*math.sin(i*5), -8.905+.012*(i % 2), 1.72), (.12*math.sin(i*3), pi/2, pi/2+.35*math.sin(i*2.3))) for i, x in enumerate(np.linspace(-.56, .56, 21))]); D['mango'] = add('mango', v, f, M('leaf8'))
    return D
def bazaar():
    D = {}; house((-1.55, -13.47), 0, 1.62, .1, 3, 'p_pink', 'doorg', 41, style=['w', 'v'], top=False); house((-3.32, -13.45), 0, 1.90, floors=3, col='p_blue', paint='doorb', seed=43, style=['b', 'w']); house((-5.30, -13.45), 0, 2.02, floors=3, col='p_ochre', paint='doorr', seed=47, shop=.3, style=['j', 'b']); house((-7.3, -13.45), 0, 1.9, floors=3, col='p_ivory', paint='doorg', seed=49)
    house((-1.88, -14.95), pi, 1.6, floors=3, col='p_ochre', paint='doorb', seed=51, style=['w', 'j']); house((-3.10, -14.95), pi, .82, floors=2, col='p_ivory', paint='doorg', seed=53, dr=True); house((-4.62, -15.80), pi, 2.24, floors=3, col='p_terra', paint='doorb', seed=57, style=['j', 'w'], dr=False); house((-6.75, -14.95), pi, 2.0, floors=3, col='p_green', paint='doorr', seed=59); house((-8.0, -14.2), pi/2, 1.7, floors=3, col='p_sand', paint='doorb', seed=61, style=['j', 'v'])
    paving(-8.1, -.76, -15.9, -13.4, 7); sign('chaat', 1.15, .32, (-4.60, -14.93, 1.33), pi, -.10); sign('paan', .42, .25, (-5.62, -13.44, 1.42), 0); D['hang'] = [Hang((-2.35, -13.5, 2.15), (-2.55, -14.92, 2.18), .66, 'r_indigo', None, .4), Hang((-3.75, -13.5, 2.35), (-3.7, -14.9, 2.3), .55, 'r_mari', 'zari', 2.0), Hang((-6.3, -13.5, 2.2), (-6.3, -14.9, 2.2), .6, 'r_brick', None, 3.2)]
    wires([((-1+-1.2*i, -13.45, 2.5+.1*(i % 2)), (-1.4-1.2*i, -14.95, 2.55), .10) for i in range(5)]+[((-.8, -13.48, 2.25), (-7.9, -13.48, 2.3), .12)]); D['g'] = [Garland((-3.95, -14.88, 1.12), (-5.30, -14.88, 1.12), .10, 40, ph=.6), Garland((-3.2, -13.52, 1.9), (-3.1, -14.9, 1.95), .2, 34, ('mari8', 'mari7'), ph=2)]
    # the chaat stall: timber cart, brass and steel, clay stove, striped awning
    P = [(*box_d(1.42, .54, .05, (-4.60, -14.99, .375)), 0), (*box_d(1.36, .03, .30, (-4.60, -14.73, .205)), 1), (*box_d(1.42, .02, .05, (-4.60, -14.722, .345)), 2), (*box_d(1.42, .02, .035, (-4.60, -14.722, .065)), 2)]+[(*box_d(.05, .05, 1.16, (x, y, .58)), 0) for x, y in ((-5.29, -14.76), (-5.29, -15.24), (-3.91, -15.24))]+[(*box_d(1.5, .04, .04, (-4.60, y, 1.15)), 0) for y in (-14.76, -15.24)]+[(*box_d(.42, .012, .20, (-4.60+q*.46, -14.712, .20)), 2) for q in (-1, 0, 1)]
    v, f, mi = merge(P); add('cart', v, f, [M('woodd'), M('doorb'), M('boaty')], False, mi=mi); V = [(x, y, 1.27-.20*(y+15.3)/.75-.02*math.sin(x*18)*(y > -14.6)) for y in np.linspace(-15.3, -14.55, 5) for x in np.linspace(-5.40, -3.80, 33)]; F = grid_faces(5, 33); D['awn'] = add('awning', V, F, [M('r_brick'), M('r_white')], mi=[(i % 32)//4 % 2 for i in range(len(F))]); D['fr'] = Hang((-5.40, -14.55, 1.07), (-3.80, -14.55, 1.07), .10, 'r_brick', 'zari', 0, 33, 5, 9)
    kx, ky = D['k'] = (-4.42, -14.97); add('stove', *lathe_d([(.13, 0), (.15, .03), (.145, .09), (.12, .095), (.09, .03)], 26), M('clay'), loc=(kx, ky, .40)); v, f = lathe_d([(.03, .0), (.11, .018), (.165, .055), (.190, .095), (.200, .098), (.198, .106), (.185, .102), (.155, .060), (.10, .028), (.01, .012)], 44); add('kadai', v, f, M('iron'), loc=(kx, ky, .455)); [add('hd', *tube_d(np.array([(q*.19+q*.045*math.sin(a), .05*math.cos(a), .10+.02*math.sin(a)) for a in np.linspace(0, pi, 10)]), .008, 6), M('iron'), loc=(kx, ky, .455)) for q in (-1, 1)]
    n = 30; r = np.linspace(.005, .178, 14); a = np.linspace(0, TAU, n, endpoint=False); D['gr'] = (r[:, None]*np.cos(a), r[:, None]*np.sin(a), r); D['gravy'] = add('gravy', np.zeros((14*n, 3)), grid_faces(14, n, True), M('gravy')); R = np.random.default_rng(4); D['bits'] = [(inst(o.data), *R.uniform(0, 1, 4)) for o in [ball((.030, .026, .020), M('tomato'), (0, 0, -5), 14)] for _ in range(17)]+[(inst(o.data), *R.uniform(0, 1, 4)) for o in [add('pt', *box_d(.030, .026, .020), M('potato'), loc=(0, 0, -5))] for _ in range(9)]
    for d in D['bits']: m = d[0].modifiers.new('b', 'BEVEL'); m.width = .006; m.segments = 2
    l = D['ladle'] = empty(); add('ld', *lathe_d([(.004, -.030), (.026, -.024), (.038, -.006), (.041, .0), (.037, .0), (.024, -.018), (.004, -.023)], 22), M('steel'), parent=l); tube(np.array([(.036, 0, 0), (.055, 0, .07), (.085, 0, .27)]), .006, M('steel'), 8, parent=l); D['lg'] = ball((.030, .030, .012), M('gravy'), (0, 0, -.004), 14, parent=l)
    # serving bowl of dried leaves, with everything that lands in it
    b = D['bowl'] = empty(); v, f = lathe_d([(.02, 0), (.048, .004), (.066, .026), (.078, .050), (.074, .050), (.060, .024), (.044, .010), (.004, .008)], 30); v = np.array(v); a_ = np.arctan2(v[:, 1], v[:, 0]); v[:, :2] *= (1+.05*np.sin(a_*6))[:, None]; v[:, 2] += .006*np.sin(a_*6)*(v[:, 2] > .02); add('dona', v, f, M('dona'), parent=b); D['fill'] = add('fill', *lathe_d([(.066, .0), (.060, .010), (.040, .020), (.002, .024)], 26), M('gravy'), parent=b); D['top'] = []
    for i in range(84):
        t = i % 3; q = R.uniform(0, 1)**.6*.050; a_ = R.uniform(0, TAU); s = R.uniform(.8, 1.2); kn = ('sev', 'coriander', 'namak')[t]; key = 't_'+kn
        if key not in D: o = add(key, *(tube_d(np.array([(-.012, 0, 0), (0, .003, .001), (.012, 0, 0)]), .0024, 5) if t == 0 else petal_ring(3, .010, .005, .003) if t == 1 else xf(box_d(.018, .012, .005), rot=(.3, .2, 0))[:2]), M(kn), loc=(0, 0, -5)); D[key] = o.data
        D['top'].append((inst(D[key], b), np.array([q*math.cos(a_), q*math.sin(a_), .046+.022*(1-(q/.05)**2)+R.uniform(0, .006)]), 7.62+.62*R.random()+(.0 if t == 0 else .12), (R.uniform(-.6, .6), R.uniform(-.6, .6), a_), s))
    D['curd'] = tube(np.array([(.030*math.cos(t*2.2)*(1-t/9), .030*math.sin(t*2.2)*(1-t/9), .062+.002*t) for t in np.linspace(0, 7, 34)]), .0030, M('curd'), 6, parent=b); D['spoon'] = empty(); v, f, _ = merge([ball_d((.013, .018, .005), 12), tube_d(np.array([(0, -.014, .001), (0, -.04, .010), (0, -.095, .018)]), .0032, 6)]); add('sp', v, f, M('steel'), parent=D['spoon']); D['pour'] = add('pour', *tube_d(np.zeros((9, 3))+np.arange(9)[:, None]*.01, .01, 8), M('gravy'))
    for i, (x, y, k, m, m2) in enumerate(((-4.78, -14.86, 'ball', 'tomato', None), (-4.06, -14.90, 'sev', 'sev', None), (-4.05, -15.12, 'cube', 'namak', None), (-4.80, -15.10, 'cube', 'potato', None))): thali((x, y, .40), .115, 'steel' if i % 2 else 'brass'); pile(k, (x, y, .412), .092 if i else .085, .075 if i else .09, m, 46 if k == 'ball' else 300 if k == 'sev' else 110, .026 if k == 'ball' else .026 if k == 'sev' else .014, i)
    for i, (x, y, m) in enumerate(((-5.02, -14.84, 'coriander'), (-5.05, -15.02, 'greenp'), (-5.02, -15.18, 'curd'))): add('kt', *lathe_d([(.04, 0), (.055, .015), (.068, .055), (.072, .056), (.058, .012), (.01, .008)], 24), M('steel'), loc=(x, y, .40)); pile('cube', (x, y, .435), .055, .028, m, 70, .010, i+9) if m != 'curd' else ball((.058, .058, .012), M('curd'), (x, y, .447), 18)
    for i in range(7): add('st', *lathe_d([(.02, 0), (.048, .004), (.074, .045), (.070, .045), (.044, .009), (.004, .007)], 22), M('dona'), loc=(-5.18, -14.88, .40+.011*i), rot=(0, 0, i))
    for i in range(6): add('cu', *lathe_d([(.026, 0), (.034, .05), (.036, .07), (.032, .07), (.024, .01)], 16), M('clay'), loc=(-3.98-.0*i, -14.78, .40)) if i == 0 else None
    for x, y, r in ((-3.72, -15.30, .15), (-3.70, -14.98, .10)): matka((x, y, 0), r, 'brass' if r < .12 else 'clay')
    return D
def ghats():
    D = {}; R = random.Random(5); P = []; n = len(PT._E)
    for i, (a, b, z) in enumerate(PT._E+[(y, y+dy, z) for (y, y1, z) in PT.LAND for dy in [y1-y]]):
        x = -19-R.random()
        while x < 19: w = R.uniform(1.0, 1.9); P.append((*box_d(w-.012, b-a+.05, .30, (x+w/2, (a+b)/2-.02, z-.15+R.uniform(-.006, .004))), 0 if R.random() < .8 else 1)); x += w
    v, f, mi = merge(P); add('steps', v, f, [M('ghat'), M('ghat2')], False, mi=mi); paving(-19, 19, -4.2, -2.4, 3, .55, .42); add('core', *box_d(38, 1.82, 2.2, (0, -3.32, -1.165)), M('ghat'), False); paving(-1.2, 1.2, -5.7, -3.4, 4, z=.004)
    for x, y, w, d, z, h in ((-5.4, .8, 1.9, 1.9, -1.2, .52), (5.9, 1.0, 2.0, 1.7, -1.2, .50), (-11.8, .5, 2.6, 2.6, -1.2, .75), (11.4, .6, 2.4, 2.2, -1.2, .55)): P = [(*lathe_d([(w*.52, 0), (w*.52, h-.08), (w*.55, h-.07), (w*.55, h)], 8), 0)]; v, f, mi = merge(P); v[:, 1] *= d/w; add('bast', v, f, M('ghat2'), False, loc=(x, y, z), rot=(0, 0, pi/8))
    gateway((0, -5.6, 0)); [add('fill', *box_d(.7, .3, 3.3, (x, -4.35, 1.65)), M('ghat2'), False) for x in (-1.5, 1.6)]; darbhanga((5.35, -4.0, 0), pi); manmandir((-3.75, -4.0, 0), pi); H = [house((10.25, -4.0, 0), pi, 2.3, 1.8, 5, 'p_ochre', 'doorg', 71), house((-9.7, -4.0, 0), pi, 2.4, 1.8, 4, 'p_blue', 'doorb', 73), house((-12.2, -4.1, 0), pi, 2.4, 1.8, 5, 'p_pink', 'doorr', 77), house((17.9, -4.2, 0), pi, 2.3, 1.8, 4, 'p_sand', 'doorb', 79), house((7.0, -7.6, 1.5), pi, 2.5, 1.8, 5, 'p_ivory', 'doorg', 83, top=True)]; chetsingh((14.1, -4.3, 0), pi)
    temple((-7.35, -4.7, 0), pi, .95, 3.4, 'p_terra', 1.2); D['T'] = [(-7.35, -4.7, 5.35), (-4.9, -8.6, 9.2), (10.6, -8.0, 9.6)]; temple((-4.9, -8.6, 2.6), pi, 1.15, 4.2, 'ghat2', 1.6); temple((10.6, -8.0, 2.9), pi, 1.2, 4.4, 'p_ochre', 1.5); temple((-9.3, 1.2, -2.0), pi, .85, 3.1, 'ghat', 1.0, lean=.13); temple((-14.8, -4.8, 0), pi, .9, 3.2, 'ghat2', 1.2); temple((3.9, -.62, -.6), pi, .30, .95, 'p_terra', .42); temple((-2.35, -.62, -.6), pi, .26, .85, 'p_ochre', .36)
    for i, (x, y, z, s) in enumerate(((-8.4, -8.2, 1.2, 1.1), (-12.0, -8.4, 1.4, 1.15), (-15.6, -8.0, .8, 1.1), (13.6, -8.8, 1.4, 1.1), (17.0, -8.6, 1.2, 1.1), (3.0, -11.0, 2.4, 1.0))): inst(H[i % 4].data, None, (x, y, z), (0, 0, pi), s)
    for sd in (-1, 1):       # the riverfront carries on, curving into haze
        for i in range(15):
            x = 20+i*2.6; y = -4.2+(.018 if sd > 0 else .030)*(x-20)**2*(1 if sd > 0 else 1); s = R.uniform(.85, 1.25); inst(H[R.randrange(4)].data, None, (sd*x, y, -.2), (0, 0, pi+sd*.05*(i*.7)), s); inst(H[R.randrange(4)].data, None, (sd*(x+1), y-3.2, .9), (0, 0, pi), s*1.05)
            if i % 4 == 1: temple((sd*x, y-2.4, 1.2), 0, 1.0, 3.8, R.choice(('p_terra', 'ghat2', 'p_ochre')), 2.)
        x = np.linspace(18.5, 60, 16); v = []; [v.extend([(sd*a, -5+.024*(a-20)**2*(a > 20)-.5, 0), (sd*a, -5+.024*(a-20)**2*(a > 20)+6.6, -2.2)]) for a in x]; add('bank', v, grid_faces(16, 2), M('ghat'))
    add('back', *box_d(60, 1.5, 3.5, (0, -17.8, 0)), M('ghat2'), False); add('sandbank', [(-160, 58, -1.70), (160, 52, -1.70), (160, 160, -1.0), (-160, 160, -1.0)], [(0, 1, 2, 3)], M('sandb')); leaves((0, 92, -.6), 1, 10, seed=2); [leaves((x, 84+R.uniform(-4, 4), -.4), 3.2, 260, seed=int(x)+99, sz=.35, squash=.45) for x in range(-60, 61, 6)]
    D['tree'] = [leaves((-6.15, -3.9, 4.2), 1.35, 2600, seed=4, sz=.075), leaves((11.9, -3.9, 4.6), 1.3, 2400, seed=6, sz=.075)]; [tube(spline(p, 12), np.linspace(.13, .05, 12), M('woodd'), 9) for p in ([(-6.3, -3.75, 0), (-6.35, -3.8, 1.5), (-6.15, -3.9, 3.4), (-6.0, -3.8, 4.5)], [(11.7, -3.75, 0), (11.8, -3.8, 1.8), (11.9, -3.9, 4.4)])]
    D['water'] = Water(1.9, -1.80, 0); B = D['boats'] = []
    for i, (x, y, r, L, c, aw) in enumerate(((-6.6, 4.3, pi/2+.10, 2.6, ('boatb', 'boatr'), False), (-3.5, 4.0, pi/2-.05, 2.4, ('boatg', 'boaty'), 'r_white'), (-1.0, 4.15, pi/2+.07, 2.3, ('boatr', 'boatb'), False), (6.0, 4.1, pi/2-.06, 2.7, ('boaty', 'boatb'), 'r_saff'), (8.8, 4.3, pi/2+.04, 2.4, ('boatb', 'boaty'), False), (-9.0, 5.0, pi/2, 2.6, ('boatv', 'boatg'), False), (11.8, 4.4, pi/2, 2.6, ('boatg', 'boatr'), 'r_white'))): b = Boat((x, y, -1.86), r, L, c, aw, seed=i, lamp=i % 2 == 0); B.append(b); D.setdefault('rope', []).append((b, tube(np.zeros((12, 3))+np.arange(12)[:, None]*.01, .010, M('straw'), 5), x)); add('post', *lathe_d([(.04, 0), (.035, .30), (.045, .32), (.02, .36)], 10), M('woodd'), loc=(x+.9, 1.7, -1.2))
    D['row'] = [Boat((0, 7, -1.86), 0, 2.5, ('boatb', 'boaty'), seed=11, lamp=True), Boat((-6, 13, -1.86), 0, 2.6, ('boatr', 'boatg'), 'r_white', seed=12, lamp=True), Boat((9, 19, -1.86), 0, 2.6, ('boatg', 'boaty'), seed=13, lamp=True), Boat((-3, 30, -1.86), 0, 2.6, ('boatb', 'boatr'), seed=14)]
    for x, y, z, r, a in ((-4.9, .75, -.68, .62, .4), (-5.95, 1.0, -.68, .55, 2.), (5.4, .9, -.70, .62, 1.0), (7.6, -.6, -.6, .60, 2.6), (-8.0, -.6, -.6, .6, .2), (11.2, .5, -.65, .6, 1.4)): umbrella((x, y, z), r, 1.02, .10, a)
    for i, (x, y, z) in enumerate(((7.6, -.55, -.6), (-8.0, -.55, -.6), (2.9, -3.15, 0), (-2.0, -3.3, 0))): v, f, _ = merge([box_d(.9, .5, .035, (0, 0, .20))]+[box_d(.04, .04, .2, (a, b, .1)) for a in (-.4, .4) for b in (-.2, .2)]); add('chow', v, f, M('woodl'), False, loc=(x, y, z))
    D['di'] = []; dr = random.Random(9)
    for x, y, z in [(1.36, -2.31, -.15), (.22, -2.30, -.15), (1.62, -1.9, -.30), (.02, -1.95, -.30), (1.9, -2.32, -.15), (-.35, -1.6, -.45), (2.35, -1.55, -.45), (2.6, -2.3, -.15), (-.7, -2.3, -.15)]+[(dr.uniform(-9, 11), PT._E[k][0]+.24, PT._E[k][2]) for k in (0, 1, 3, 4, 6, 8, 9, 10) for _ in range(5)]+[(dr.uniform(-6, 7), dr.uniform(-.9, -.3), -.6) for _ in range(8)]: 
        if 2.0 < x < 3.0 and y > -1.2: continue
        D['di'].append((*diya((x, y, z), s=1.05), dr.uniform(0, 9)))
    D['fl'] = [(*diya((0, 0, -1.79), s=1.3), dr.uniform(-1.2, 4.2), dr.uniform(3.0, 12), dr.uniform(0, 9)) for _ in range(16)]
    F = grid_faces(9, 5); D['flag'] = [(add('flag', np.zeros((45, 3)), F, M('kesari')), p, i*1.4) for i, p in enumerate(D['T'])]; [tube(np.array([(x, y, z-1.0), (x, y, z+.5)]), .018, M('brass'), 6) for x, y, z in D['T']]
    D['g'] = [Garland((-.62, -3.52, 1.92), (.62, -3.52, 1.92), .20, 34, ph=.8)]; D['hang'] = [Hang((-8.7, -3.62, 2.25), (-10.6, -3.62, 2.25), .62, 'r_sky', None, .7), Hang((2.3, -3.86, 2.75), (3.05, -3.86, 2.75), .55, 'r_mari', None, 1.9), Hang((-1.95, -.2, .62), (-3.35, -.35, .62), .60, 'r_brick', 'zari', 1.2)]; [tube(np.array([(x, y, -.6), (x, y, .66)]), .014, M('straw'), 6) for x, y in ((-1.95, -.2), (-3.35, -.35))]
    return D
def chowk():
    D = {}; house((1.9, -7.25), -pi/2, 3.3, floors=3, col='p_terra', paint='doorb', seed=91, style=['b', 'j']); house((-1.9, -7.25), pi/2, 3.3, floors=3, col='p_blue', paint='doorg', seed=93, style=['w', 'b']); [house((q*1.72, -5.62), 0, .74, 1.4, 3, 'p_ochre' if q > 0 else 'p_ivory', 'doorr', 95+q, dr=False, style=['w', 'v'], top=False) for q in (-1, 1)]; paving(-2, 2, -8.92, -5.55, 11, .46, .36)
    v, f = lathe_d([(.50, 0), (.50, .10), (.40, .10), (.40, .24), (.36, .26), (.36, .50), (.42, .54), (.42, .58), (.30, .58), (.28, .50)], 8); add('vrind', v, f, M('p_ochre'), False, loc=(-1.42, -8.42, 0), scale=.62); D['tulsi'] = leaves((-1.42, -8.42, .50), .20, 520, ('leaf7', 'leaf2'), 7, .022, 1.1); D['cow'] = cow((1.42, -7.55, 0), 1.25)
    sign('chai', .40, .24, (1.52, -5.70, 1.18), 0); add('stv', *lathe_d([(.13, 0), (.14, .12), (.12, .13), (.08, .05)], 20), M('clay'), loc=(1.30, -6.32, 0)); add('ket', *lathe_d([(.06, 0), (.085, .02), (.09, .06), (.06, .11), (.03, .12), (.035, .135), (.01, .15)], 24), M('brass'), loc=(1.30, -6.32, .13)); tube(spline([(1.22, -6.34, .17), (1.17, -6.36, .20), (1.15, -6.37, .25)], 8), np.linspace(.018, .009, 8), M('brass'), 7); [add('cup', *lathe_d([(.020, 0), (.028, .045), (.030, .055), (.026, .055), (.018, .008)], 14), M('clay'), loc=(1.10+.07*(i % 3), -6.62-.07*(i//3), .0)) for i in range(8)]
    for i, (x, y, k) in enumerate(((1.10, -8.18, 'mari7'), (1.02, -8.44, 'rosep'), (1.32, -8.02, 'mari8'), (1.10, -8.66, 'jasmine'))): add('bk', *lathe_d([(.09, 0), (.12, .05), (.145, .10), (.14, .105), (.115, .055), (.02, .05)], 22), M('cane'), loc=(x, y, 0)); v, f, mi = heap('ball', None, .125, .08, 60, .024, i+20); add('bh', v, f, M(k), loc=(x, y, .085))
    D['g'] = [Garland((-1.85, -6.6, 2.3), (1.85, -6.3, 2.35), .34, 70, ph=1.1, r=.036), Garland((-.72, -5.70, 1.80), (.72, -5.70, 1.80), .16, 36, ph=.3), Garland((-1.85, -8.1, 2.45), (1.85, -8.3, 2.40), .30, 70, ('mari8', 'mari7', 'jasmine'), ph=2.1, r=.036)]; D['hang'] = [Hang((1.78, -6.9, 2.0), (1.78, -8.0, 2.0), .60, 'r_sky', None, .5), Hang((-1.78, -6.2, 2.0), (-1.78, -7.4, 2.0), .62, 'r_pink', 'zari', 1.5)]; wires([((-1.9, -6.0, 2.6), (1.9, -8.6, 2.7), .2), ((1.9, -6.2, 2.7), (-1.9, -8.0, 2.55), .18)]); return D
# ---------------------------------------------------------------- performance
def loc_(r, P):      # world point -> character space
    a = -r.rotation_euler[2]; d = np.array(P, float)-np.array(r.location); s = r.scale[0]; return (float(d[0]*math.cos(a)-d[1]*math.sin(a))/s, float(d[0]*math.sin(a)+d[1]*math.cos(a))/s, float(d[2])/s)
def turn(a, b, t): d = (b-a+pi) % TAU-pi; return a+d*t
def blink(T, *ts): return max([0]+[1-abs(T-t)/.09 for t in ts if abs(T-t) < .09])
def bump(T, a, b, c, d): return smooth(a, b, T)*(1-smooth(c, d, T))
def leaf_d(L, w):
    V = []
    for u in np.linspace(0, 1, 9): q = w*math.sin(pi*u**.72)**.9*(1-.35*u)+.0006; V += [(L*u, -q, .35*q), (L*u, 0, -.02*u*u), (L*u, q, .35*q)]
    return V, grid_faces(9, 3)
def world():
    cam, _, _ = reset([(0, '#888888'), (1, '#aaaaaa')], dict(col='#d8c4a4', start=5, end=95, amt=.80), 1); ARMS.clear(); palette(); skyset = sky(); n, l = MATS['iris'].node_tree.nodes, None
    with grp('lane'): LA = lane(); seller = Resident('woman', 'r_mari', 'r_brick', 21, seated=True); keeper = Resident('elder', 'r_white', 'r_white', 22, seated=True); passer = Resident('man', 'r_blue', 'r_ivory', 23, turban='r_saff', bag='r_green'); bearer = Resident('woman', 'r_green', 'r_plum', 24, basket='mari8')
    with grp('baz'): BZ = bazaar(); vendor = Resident('man', 'r_blue', 'r_white', 31, turban='r_white'); eater = Resident('elder', 'r_ivory', 'r_white', 32); rider = Resident('man', 'r_sky', 'r_grey', 33); bike, whl, crk = bicycle(.5); pig = Birds(11)
    with grp('ghat'):
        GH = ghats(); GP = []; Rr = random.Random(3); TOP = ('r_ivory', 'r_saff', 'r_plum', 'r_green', 'r_brick', 'r_blue', 'r_mari', 'r_pink')
        for i, (kd, x, y, z, yaw, seat, mode) in enumerate((('man', -1.9, -1.2, None, 0, True, ''), ('woman', -2.6, -1.5, None, .2, True, ''), ('elder', 4.7, -1.2, None, 0, True, ''), ('woman', 6.6, -1.9, None, .1, True, ''), ('man', 7.2, -1.9, None, -.2, True, ''), ('elder', -4.95, .95, -.68, 0, True, 'pray'), ('elder', 5.5, 1.1, -.70, .2, True, 'pray'), ('man', -6.2, -.6, -.6, -pi/2, False, 'walk'), ('woman', 9.2, -.5, -.6, pi/2, False, 'walk'), ('man', -3.6, 1.6, -1.2, 0, False, 'lamp'), ('woman', 4.6, 1.7, -1.2, .1, False, 'fold'), ('man', -7.6, 1.7, -1.2, .1, False, 'fold'), ('woman', 3.4, -3.0, 0, pi/2, False, 'walk2'), ('elder', -1.75, -3.05, .0, -.2, True, 'tea'))): r = Resident(kd, TOP[i % 8], ('r_white', 'r_ivory', 'r_indigo')[i % 3], 40+i, seated=seat, turban='r_saff' if kd == 'elder' and i % 2 else None, basket='mari7' if mode == 'walk2' else None); GP.append((r, x, y, PT.ghat_z(y) if z is None else z, yaw, mode, i))
        crew = [(Resident('man', TOP[i], 'r_white', 60+i, seated=True, turban='gamcha' if i % 2 else None), b) for i, b in enumerate(GH['row'])]; guest = Resident('woman', 'r_plum', 'r_indigo', 70, seated=True); lampd = diya((0, 0, 0), s=1.6); gulls = Birds(26, ('r_white', 'r_grey'), 1.25); tstove = Steam((-1.60, -2.70, .28), 8, .55, .03, .13, .35); add('tst', *lathe_d([(.10, 0), (.11, .10), (.09, .11), (.06, .05)], 18), M('clay'), loc=(-1.60, -2.70, 0)); add('tkt', *lathe_d([(.05, 0), (.075, .02), (.08, .06), (.05, .10), (.02, .12)], 22), M('steel'), loc=(-1.60, -2.70, .11)); inc = [Steam(p, 9, .75, .010, .07, .22, 'smoke', (.10, .03), 5+i) for i, p in enumerate(((-3.5, 1.72, -.95), (3.9, -.30, -.5)))]; mist = [uvq('mist', 1, 1, M7('haze7'), (0, 0, 0)) for _ in range(12)]
    with grp('chowk'): CH = chowk(); tea = Resident('man', 'r_ivory', 'r_blue', 81, seated=True, turban='gamcha'); florist = Resident('woman', 'r_pink', 'r_plum', 82, seated=True); sweeper = Resident('man', 'r_sky', 'r_white', 83, turban='r_brick'); bask = Resident('woman', 'r_mari', 'r_indigo', 84, basket='rosep'); broom = empty(); v, f, _ = merge([tube_d(np.array([(0, 0, .55), (.02*math.sin(i), .02*math.cos(i), .3), (.10*math.sin(i*2.4), .10*math.cos(i*2.4), 0)]), .006, 4) for i in range(16)]); add('br', v, f, M('straw'), parent=broom); cst = Steam((1.30, -6.32, .30), 10, .60, .03, .15, .34); cpig = Birds(13)
    she, he = Woman(), Man(); wipe = add('wipe', np.zeros((17*25, 3)), grid_faces(17, 25), [M('r_mari'), M('sari'), M('zari')], parent=cam, mi=[0]*(16*24)); wipe.visible_shadow = False
    st1 = Steam((*BZ['k'], .55), 18, .72, .06, .22, .36, seed=2); st2 = Steam((0, 0, 0), 7, .20, .02, .06, .45, seed=4, k=.7); swirl = Steam((0, 0, 0), 9, .5, .10, .32, .5, seed=8, k=1.0); fall = [(inst(BZ[k]), i*.021) for i, k in enumerate(['t_sev', 't_coriander', 't_namak', 't_coriander']*7)]
    sun = light('SUN', (0, 0, 9), 4, '#ffffff', .018); key = light('AREA', (0, 0, 3), 5, '#fff0dc', .8); L = [light('POINT', (0, 0, 1), 0, c, s) for c, s in (('#ff9a45', .10), ('#ffb060', .15), ('#ff9a45', .2), ('#ffae62', .3), ('#ffa050', .3), ('#ffa050', .3))]
    WPR = MATS['win7'].node_tree.nodes['E'].inputs[1]; FLM = MATS['flame'].node_tree.nodes['E'].inputs[1]; sc = bpy.context.scene; vis = {}; R = np.random.default_rng(12); pp = R.uniform(0, 1, (40, 6))
    # the river in her eyes
    m = MATS['iris']; nn, ll = surf._n(m); p = [q for q in nn if q.type == 'BSDF_PRINCIPLED'][0]; tc = nn.new('ShaderNodeTexCoord'); sp_ = nn.new('ShaderNodeSeparateXYZ'); ll.new(tc.outputs['Object'], sp_.inputs[0]); zz = mth(nn, ll, 'MULTIPLY_ADD', sp_.outputs[2], 24., .5); wv = noi(nn, ll, tc.outputs['Object'], 260, 2); zz = mth(nn, ll, 'ADD', zz, mth(nn, ll, 'MULTIPLY_ADD', wv, .16, -.08)); cr = surf._ramp(nn, ll, zz, [(.10, '#020203'), (.36, '#0a0d18'), (.405, '#ffb060'), (.44, '#0c0508'), (.55, '#0a0406'), (.68, '#6a2c18'), (.92, '#050203')]); ll.new(cr, p.inputs['Emission Color']); EY = p.inputs['Emission Strength']
    def show(k, on):
        if vis.get(k) == on: return
        vis[k] = on
        for o in GR[k]: o.hide_render = not on
        for v in _kids.values(): v[1] = None
    def up(t, T):
        fs = None
        if T > 90: fs, T = (1, T-100) if T < 132 else (2, T-4000/30)      # frames 3000+i / 4000+i: stall / river camera outside its own range
        s = PT.shot(T) if fs is None else fs; fs = s if fs is not None else None; g = 3 if s == 4 else s; d = PT.day(T); nt = bump(T, 13.2, 15.2, 18.0, 19.0)
        for k, on in (('lane', s in (0, 1, 3, 4) or T < 15.2), ('baz', s in (0, 1) or T > 27.8), ('ghat', s in (2, 3) or (s == 4 and T < GHAT_OFF)), ('chowk', s in (2, 3, 4) and not 15.2 < T < 20.4 or T < 1.4)): show(k, on)
        skyset(list(zip((0., .10, .24, .45, .85), [tuple(c) for c in d['sky']])), tuple(d['sun']), tuple(d['col']), d['glow'], d['stars'], T, d['sk']*1.0); set_haze(tuple(d['haze']), .9*d['sk']); sc.view_settings.exposure = d['exp']+{0: 1.7, 1: 1.15, 2: .35+.32*nt-.45*float(sm(18.8, 19.6, T)), 3: .42-.50*(1-smooth(22.6, 24.0, T)), 4: 1.50-.85*bump(T, 27.8, 28.5, 29.8, 30.7)+.20*smooth(30.7, 31.6, T)}[s]; sun.rotation_euler = Vector(-d['sun']).to_track_quat('-Z', 'Y').to_euler(); sun.data.energy = d['e']; sun.data.color = tuple(d['col']); WPR.default_value = .03+.42*d['lamp']**1.5; FLM.default_value = 7+3*d['lamp']
        cl, ct, fl = PT.cam(T, s); cv = ct-cl; cv /= np.linalg.norm(cv); foc, fst = float(np.linalg.norm(ct-cl)), 7.
        # ---- the couple
        P = {k: PT.who(k, T, g) for k in ('she', 'he')}; EY.default_value = 0
        hx, hy, hz, ha, hd, hv = P['she']; mx, my, mz, ma, md, mv = P['he']; bl = blink(T, .7, 3.3, 5.4, 7.7, 9.05, 12.9, 15.4, 17.3, 20.2, 23.1, 25.9, 27.6, 30.1); bm = blink(T, 1.9, 4.2, 6.7, 8.5, 20.0, 22.4, 24.9, 27.1, 29.3)
        if g == 0:
            lk = bump(T, .95, 1.45, 2.45, 3.0); hu = bump(T, 1.2, 1.6, 2.1, 2.6); wag = .05*math.sin(T*9)*hu; she.pose(T, hx, hy, hz, ha, hd, hv, face=dict(yaw=-1.15*lk+.12*math.sin(T*1.3), pitch=.04*lk, smile=.55+.45*lk, joy=.35*lk, blink=bl, brow=.5*lk), twist=-.50*lk, wind=.55+.2*lk, hands=(None, (.30+wag, .22, 1.02+.6*wag)), arms_m=hu); he.pose(T, mx, my, mz, ma, md, mv, face=dict(yaw=.30*math.sin(T*.9)*(T > 2.6)-.10*lk, smile=.65, blink=bm))
        elif g == 1:
            a = smooth(5.8, 6.7, T); ha = -1.62+pi*2 if ha is None else ha; ma = pi if ma is None else ma; b = smooth(8.2, 8.9, T); fy = turn(PT.who('she', min(T, 5.7), 1)[3] or 1.6, pi, a); fy = turn(fy, -2.35, b); my_ = turn(PT.who('he', min(T, 6.2), 1)[3] or 1.6, pi, smooth(6.2, 7.0, T)); my_ = turn(my_, 2.35, smooth(7.9, 8.5, T)); talk = bump(T, 6.7, 7.0, 7.7, 8.0)*max(0, math.sin(T*13))*.7+bump(T, 8.7, 8.85, 9.2, 9.35)*max(0, math.sin(T*14))*.6; she.r.location = (hx, hy, hz); she.r.rotation_euler = (0, 0, fy)
            bw = BZ['bw_'] = np.array([lerp(-4.22, -4.94, smooth(8.12, 8.62, T)), lerp(-14.73, -14.50, smooth(8.12, 8.62, T)), .405+.13*smooth(8.05, 8.4, T)+.03*math.sin(pi*smooth(8.05, 8.65, T))]); hv_ = smooth(8.25, 8.6, T); h1 = loc_(she.r, bw+np.array([-.07, .02, .0])); ges = bump(T, 6.7, 7.0, 7.9, 8.2); h2 = (.30+.06*math.sin(T*5), .36+.05*math.sin(T*7), .98+.10*math.sin(T*6)) if T < 8.25 else loc_(she.r, bw+np.array([.03, .05, .09+.02*math.sin(T*4)])); she.pose(T, hx, hy, hz, fy, hd, hv, hands=(tuple(lerp(a_, b_, hv_) for a_, b_ in zip((-.22, .22, .86), h1)), h2), arms_m=max(ges, hv_, bump(T, 5.9, 6.3, 7, 8)*.4), face=dict(yaw=lerp(-.55*bump(T, 6.6, 7.0, 7.6, 8.0), .42*0+turn(0, math.atan2(-(cl[0]-hx), cl[1]-hy)-fy, 1)*.92, smooth(8.5, 9.15, T)), pitch=-.10*bump(T, 7.6, 7.9, 8.4, 8.7), roll=.10*smooth(9.0, 9.6, T), smile=.8+.2*smooth(8.8, 9.4, T), joy=.5*bump(T, 8.7, 8.95, 9.25, 9.6), talk=talk, blink=bl, brow=.7*ges), wind=.35)
            he.pose(T, mx, my, mz, my_, md, mv, face=dict(yaw=.75*bump(T, 6.8, 7.2, 8.0, 8.4), smile=.75+.25*bump(T, 7, 7.3, 9, 9.5), joy=.4*bump(T, 7.2, 7.5, 8.1, 8.4), blink=bm, pitch=.05*math.sin(T*3)*bump(T, 7, 7.3, 8.2, 8.6))); EY.default_value = .16*smooth(8.9, 9.7, T)
        elif g == 2:
            zz_ = smooth(13.6, 14.9, T)*(1-smooth(18.75, 19.7, T)); aw = smooth(18.7, 19.3, T); pt = bump(T, 20.0, 20.5, 21.5, 22); br_ = math.sin(T*1.7); she.pose(T, hx, hy, 0, -.02, 0, 0, sit=dict(drop=-.62, foot=-.27), hands=((-.16, .42, .60), lerp3((.12, .42, .60), (.40, .52, 1.02), pt)), face=dict(yaw=lerp(.10, .62, zz_*.45+.75*bump(T, 19.0, 19.5, 20.0, 20.6))+0, pitch=-.06*zz_, roll=-.03*zz_, smile=.55+.35*aw, blink=max(bl, .28*zz_), joy=.25*bump(T, 19.1, 19.5, 20.2, 20.8)), wind=.30+.12*math.sin(T*.7), tilt=-.03*zz_, lean=.27*bump(T, 18.8, 19.3, 20.0, 20.6))
            he.pose(T, mx-.10*zz_, my+.0*zz_, 0, 0, 0, 0, sit=dict(drop=-.62-.12*zz_, foot=-.27), hands=((-.10, lerp(.36, .33, zz_), .86+.06*zz_), (.11, lerp(.36, .30, zz_), .86+.06*zz_)), face=dict(roll=.44*zz_, pitch=-.12*zz_, yaw=lerp(-.35*(T < 15)*bump(T, 11, 12, 13.2, 13.8)-.35*bump(T, 19.7, 20.0, 20.5, 20.9), .30, zz_), blink=max(bm, smooth(14.1, 14.7, T)*(1-smooth(18.95, 19.45, T))+.6*bump(T, 19.55, 19.62, 19.66, 19.78)), smile=.45+.4*aw, brow=.6*bump(T, 19.0, 19.4, 19.9, 20.4)), tilt=.44*zz_+.012*br_*zz_, lean=.02*br_*.4+.04*zz_); foc = float(np.linalg.norm(np.array([.80, -2.40, .45])-cl)) if 13.2 < T < 20.4 else foc
        else:
            a = bump(T, 23.2, 23.7, 24.7, 25.2)+bump(T, 26.3, 26.8, 28.1, 28.6); b = bump(T, 21.9, 22.4, 23.1, 23.6)+bump(T, 25.3, 25.8, 26.6, 27.1)+bump(T, 28.7, 29.1, 29.8, 30.3); talk = bump(T, 26.4, 26.7, 27.6, 27.9)*max(0, math.sin(T*12))*.45; ges = bump(T, 26.5, 26.9, 27.6, 28.1); she.pose(T, hx, hy, hz, ha, hd, hv, face=dict(yaw=-.75*a, smile=.75+.25*a, joy=.3*a, blink=bl, talk=talk, roll=.05*math.sin(T*1.1)), twist=-.15*a, wind=.55, hands=(None, (.31, .30+.05*math.sin(T*6), 1.0)), arms_m=ges); he.pose(T, mx, my, mz, ma, md, mv, face=dict(yaw=.70*b, smile=.75+.25*b, joy=.3*b, blink=bm), twist=.10*b)
        # ---- lane
        gust = 1+.8*bump(T, 3.6, 4.4, 5.4, 6.4)
        if vis['lane']:
            ph = T if T < 16 else T-31.8      # the lane breathes in the same phase at both ends of the film
            for g_ in LA['g']: g_.set(ph, .022*gust)
            LA['bw'].set(ph, .012); [h.set(ph, gust) for h in LA['hang']]; tch = bump(ph, .15, .45, .7, 1.8)
            for i, g_ in enumerate(LA['hero']+LA['tail']): g_.set(ph, .010+.018*tch, (0, -.015*tch, 0))
            LA['bell'].rotation_euler = (.05*math.sin(ph*2.6), .07*math.sin(ph*3.1+.5), 0); LA['clap'].rotation_euler = (.12*math.sin(ph*3.7), .16*math.sin(ph*4.1), 0); flick(LA['sh'][1], ph, 1, .8)
            q = math.sin(ph*3.2); seller.pose(ph, -.545, -10.52, .02, -pi/2-.25, hands=((-.10-.03*q, .36, .86+.05*q), (.10+.05*q, .38, .90-.05*q)), head=(-.22, -.35*bump(ph, 1.2, 1.7, 2.4, 3)), lean=.06); keeper.pose(ph, .60, -10.18, .16, pi/2, hands=((-.18, .40, .80+.05*math.sin(ph*2.2)), (.16+.10*math.sin(ph*1.6), .42, .82)), head=(-.12, .3*math.sin(ph*.7))); u = smooth(1.9, 2.9, ph); y_ = lerp(-13.9, -12.25, min(1, max(0, (ph+.6)/4.0))); passer.pose(ph, lerp(.12, .50, u), y_, 0, -.35*bump(ph, 1.9, 2.3, 2.7, 3.2), y_+13.9, .42 if ph < 3.4 else 0, head=(0, .5*u)); bearer.pose(T, -.30, -11.7-.55*(T-28), 0, pi, .55*(T-20), .55); vb = T > 27.5
            for r_, on in ((passer, ph > -.6 and T < 16), (bearer, vb)): hidec(r_.r, not on)
        # ---- bazaar and stall
        if vis['baz']:
            [h.set(T, gust) for h in BZ['hang']+[BZ['fr']]]; [g_.set(T, .02*gust) for g_ in BZ['g']]; kx, ky = BZ['k']; X, Y, r = BZ['gr']; a = T*3.1; act = 1-smooth(7.0, 7.2, T)+smooth(7.85, 8.1, T); lx, ly = .085*math.cos(a), .085*math.sin(a); dl = np.hypot(X-lx, Y-ly); Z = .515+.010*np.sin(X*70+T*2)*np.sin(Y*64-T*1.6)+.006*np.sin(np.hypot(X, Y)*90-T*6)-.012*np.exp(-(dl/.035)**2)+.010*np.exp(-((dl-.055)/.02)**2)+.010*(r[:, None]/.178)**4; setv(BZ['gravy'], np.stack([kx+X, ky+Y, Z], -1))
            for i, (o, u1, u2, u3, u4) in enumerate(BZ['bits']): r_ = .03+.125*u1**.7; an = u2*TAU+T*(.9-.45*u1); px, py = r_*math.cos(an), r_*math.sin(an); dd = math.hypot(px-lx, py-ly); k = .03*math.exp(-(dd/.05)**2); px += (px-lx)/(dd+.01)*k; py += (py-ly)/(dd+.01)*k; o.location = (kx+px, ky+py, .522+.006*math.sin(T*3+u3*9)+.010*(r_/.16)**2); o.rotation_euler = (u3*2+.3*math.sin(T*2+i), u4*2, an*1.5)
            dip = smooth(7.02, 7.30, T)*(1-smooth(7.72, 7.98, T)); B = np.array([-4.22, -14.73, .405]); bw = BZ['bw_'] if g == 1 else B; lp = np.array([kx+lx, ky+ly, .548])*(1-dip)+np.array([B[0]-.015, B[1], .545])*dip+np.array([0, 0, .07*math.sin(pi*dip)]); BZ['ladle'].location = tuple(lp); tl = smooth(7.32, 7.5, T)*(1-smooth(7.70, 7.85, T)); BZ['ladle'].rotation_euler = (-.95*tl, .10, 2.4); BZ['lg'].hide_render = not (.02 < dip and T < 7.6); pr = bump(T, 7.36, 7.44, 7.62, 7.72); BZ['pour'].hide_render = pr < .02
            if pr >= .02: z0, z1 = .535, lerp(.535, .425, smooth(7.36, 7.46, T)); k = np.linspace(0, 1, 9); setv(BZ['pour'], tube_v(np.stack([B[0]-.012+.004*np.sin(k*6+T*20), B[1]+.030*np.sqrt(1-k*.9)*0+.022, lerp(z0, z1, k)], 1), (.013-.005*k+.002*np.sin(k*14-T*30))*pr+.0005, 8))
            BZ['bowl'].location = tuple(bw); BZ['bowl'].rotation_euler = (0, 0, .6*smooth(8.1, 8.7, T)); fi = smooth(7.40, 7.72, T); BZ['fill'].scale = (.3+.7*fi, .3+.7*fi, .2+.9*fi); BZ['fill'].location = (0, 0, .012+.022*fi); BZ['fill'].hide_render = fi < .02; BZ['curd'].hide_render = T < 7.95
            for o, p_, t0, ro, s_ in BZ['top']: q = T-t0; o.hide_render = q < 0; fz = max(0, .17-.9*max(0, q)**1.0*max(0, q)*4.0); o.location = (p_[0], p_[1], p_[2]+fz); o.rotation_euler = (ro[0]+fz*30, ro[1]+fz*22, ro[2]); o.scale = (s_,)*3
            vx, vy = -4.46, -15.33; ho = smooth(8.08, 8.25, T)*(1-smooth(8.62, 8.85, T)); vendor.r.location = (vx, vy, 0); vendor.r.rotation_euler = (0, 0, 0); hr = lp+np.array([-.063*.74, -.063*.0+.057, .27])*np.array([1, 0, 1])+np.array([0, -.03, 0]); sp = bump(T, 7.50, 7.62, 8.0, 8.12); hl = np.array([-4.66, -15.08, .47])*(1-sp)+(B+np.array([-.035, -.055, .185+.01*math.sin(T*22)]))*sp; hl = hl*(1-ho)+(bw+np.array([.05, -.06, .02]))*ho; vendor.pose(T, vx, vy, .03, 0, hands=(loc_(vendor.r, hl), loc_(vendor.r, hr)), head=(-.32+.24*ho, .25*ho), lean=.12); eater.pose(T, -5.86, -14.62, 0, pi-.5, hands=((-.12, .36, .92), (.12, .34, lerp(.98, 1.42, .5+.5*math.sin(T*2.4)))), head=(-.1, .2)); add_spoon = bw+np.array([.02, .02, .075+.012*math.sin(T*4)]); BZ['spoon'].location = tuple(add_spoon); BZ['spoon'].rotation_euler = (-1.0, .2, 2.2); hidec(BZ['spoon'], T < 8.3)
            q = np.clip(T-4.7, 0, 9)*2.05; bike.location = (-6.9+q, -13.72+.012*math.sin(T*3), 0); bike.rotation_euler = (0, .03*math.sin(T*3.1), -pi/2); [setattr(w_, 'rotation_euler', (-q/.17, 0, 0)) for w_ in whl]; ca = -q/.17*.42; crk.rotation_euler = (ca, 0, 0); rider.r.rotation_euler = (0, 0, -pi/2); rider.pose(T, -6.9+q-.09, -13.72, .115, -pi/2, hands=((-.22, .52, .82), (.22, .52, .82)), lean=.22, head=(.12, -.3)); [setattr(p_, 'rotation_euler', (.95+.30*math.sin(ca+(0 if q_ > 0 else pi)), 0, 0)) for q_, p_ in rider.L]; on = 4.7 < T < 8.2 and g == 1; hidec(bike, not on); hidec(rider.r, not on)
            def pst(i, T_):
                x0, y0 = -3.6+.12*(i*3 % 11)-.05*i, -13.72-.42*((i*7) % 5)/5; t0 = 4.98+.035*((i*5) % 11); q = max(0, T_-t0); fl_ = smooth(0, .12, q); an = i*2.4; return (x0-.35*math.cos(an)*q-.75*q, y0+.10*math.sin(an)*min(q, 2), 1.55*(1-math.exp(-q*1.3))*(1+.12*(i % 4))+.45*max(0, q-1)), an if q == 0 else pi/2+.5*math.sin(an), fl_
            pig.set(T, pst)
        stv = s == 1 and T > 5.0; st1.set(T, cl, .62*(1-.3*smooth(8.6, 9.4, T)) if stv else 0, push=(.06, .05)); st2.set(T, cl, bump(T, 7.6, 7.9, 9.0, 9.5) if g == 1 else 0, at=(BZ['bw_']+np.array([0, 0, .05])) if g == 1 else None); swirl.set(T, cl, .42*bump(T, 8.3, 8.6, 8.8, 9.2) if g == 1 else 0, at=(-4.46, -14.70, .48))
        for o, dt in fall:
            q = T-7.55-dt; on = bool(g == 1 and 0 < q < .19); o.hide_render = not on
            if on: r_ = np.sin(dt*997)*.026; o.location = (-4.22+r_, -14.73+math.cos(dt*713)*.026, .60-4.4*q*q); o.rotation_euler = (q*30, q*24+dt*50, dt*90)
        # ---- river and ghats
        if vis['ghat']:
            RW = []
            for i, b in enumerate(GH['row']):
                if i == 0: x, y, a, v = lerp(-1.0, 8.8, (T-9.6)/16) if T < 17.8 else lerp(6.5, -2.5, (T-18.4)/10), 6.6+(0 if T < 17.8 else 2.2), -pi/2 if T < 17.8 else pi/2, .61
                elif i == 1: x, y, a, v = 6.2-.50*(T-9.6), 13.2 if T < 17.8 else 12.0, pi/2, .5
                elif i == 2: x, y, a, v = 8-.42*(T-9.6) if T < 17.8 else -5.5+.55*(T-18.4), 22., pi/2 if T < 17.8 else -pi/2, .5
                else: x, y, a, v = -8+.45*(T-14), 30., -pi/2, .45
                pl = .5+.5*math.cos(T*3.1); b.set(T, (x, y, -1.86+float(GH['water'].h(x, y, T))), a, row=1, rock=.7); RW.append((x, y, a, v*(.85+.3*pl), b.L)); c_ = crew[i][0]; c_.pose(T, x-.18*math.sin(a)*-1*(-1), y, -1.86+.21+.018*.7*math.sin(T*1.5+b.ph), a+pi, hands=((-.36, .40+.16*math.cos(T*3.1), .92+.08*math.sin(T*3.1)), (.36, .40+.16*math.cos(T*3.1), .92+.08*math.sin(T*3.1))), lean=.16*math.cos(T*3.1))
            b = GH['row'][1]; guest.pose(T, b.r.location[0]-.62, b.r.location[1], -1.62, pi/2, hands=((-.1, .36, .85), (.1, .36, .85)), head=(0, .6)); dk = d['lamp']; wc = np.array(d['sky'][2])*.10+np.array([.020, .050, .052])*(.35+.65*min(1, d['e']/3)); GH['water'].set(T, tuple(wc), .20, RW)
            for b in GH['boats']: b.set(T)
            for b, o, x in GH['rope']: a_ = np.array([x+.9, 1.72, -.92]); b_ = np.array([b.loc[0]+.95*b.L/2.4, b.loc[1]-.05, -1.50+.02*math.sin(T*1.05+b.ph*2)]); setv(o, tube_v(garland_pts(a_, b_, .14+.03*math.sin(T*1.05+b.ph), 12), .010, 5))
            for e_, f_, p_ in GH['di']: flick(f_, T, p_, smooth(.55, 1.2, dk+.25*math.sin(p_)))
            for e_, f_, x, y, p_ in GH['fl']: x_ = x+.05*(T-14)+.06*math.sin(T*.6+p_); e_.location = (x_, y, -1.80+float(GH['water'].h(x_, y, T))); flick(f_, T, p_, bump(T, 9, 9.5, 19.0, 19.8)); hidec(e_, T > 20.2)
            for r_, x, y, z, yaw, md_, i in GP:
                hh, he_, dd, sp_ = None, (0, .3*math.sin(T*.35+i)), 0, 0; on = True
                if md_ == 'walk': dd = .30*(T-9); sp_ = .30; x -= math.sin(yaw)*dd*1; on = abs(x) < 16
                elif md_ == 'walk2': dd = .42*(T-18.4); sp_ = .42; x = 2.9-dd*.55; y = -3.1; on = 18 < T < 21.45 or T > 21.5 and x > .5
                elif md_ == 'lamp': a_ = T*2.0; c_ = np.array([.16*math.cos(a_), .46, 1.02+.16*math.sin(a_)]); hh = (tuple(c_+np.array([-.05, 0, 0])), tuple(c_+np.array([.05, 0, 0]))); lampd[0].location = (x+c_[0]*.5, y+(c_[1]+.05)*.5, z+(c_[2]+.02)*.5); flick(lampd[1], T, 2, 1.5*(T < 19.6)+.001)
                elif md_ in ('pray', 'fold'): hh = ((-.035, .30, 1.10), (.035, .30, 1.10)); he_ = (-.12, 0)
                elif md_ == 'tea': hh = ((-.12, .34, .80), (.22, .36+.03*math.sin(T*3), .92+.06*math.sin(T*2))); on = T > 18.3
                hidec(r_.r, not on); r_.pose(T, x, y, z, yaw, dd, sp_, hands=hh, head=he_)
            hidec(lampd[0], T > 20)
            for f_, p_, ph_ in GH['flag']: V = [(p_[0]+.62*j_/8*(1-.10*abs(k_-2)*j_/8), p_[1]+.10*(j_/8)*math.sin(T*4.2+ph_-j_*.8), p_[2]+.48-.085*k_*(1-j_/8*.85)-.17*j_/8+.03*math.sin(T*3+j_)) for j_ in range(9) for k_ in range(5)]; setv(f_, V)
            [g_.set(T, .02) for g_ in GH['g']]; [h.set(T, .9) for h in GH['hang']]; [setattr(o, 'rotation_euler', (.010*math.sin(T*1.2+i), .012*math.sin(T*.9+i), 0)) for i, o in enumerate(GH['tree'])]; tstove.set(T, cl, .8 if 18.4 < T < 24.6 else 0); [x_.set(T, cl, .9*(1-smooth(20, 21, T))) for x_ in inc]
            def gst(i, T_): m_ = smooth(18.8, 19.6, T_); a_ = i*1.9; q = T_-10; w_ = (8-.62*q+1.9*math.cos(a_)*(1+.3*(i % 3)), 6+1.7*math.sin(a_)+.2*q, 2.9+.45*(i % 5)+.25*math.sin(T_+i)) if T_ < 17 else (-9+1.35*(T_-18)+2.2*math.cos(a_)*(1+.3*(i % 3)), 13+2.4*math.sin(a_), .9+.42*(i % 5)+.25*math.sin(T_+i)); return w_, (1.4 if T_ < 17 else -1.45)+.2*math.sin(a_), 1.
            gulls.set(T, gst); mk = smooth(17.8, 19.0, T)*.60+.22*bump(T, 9, 9.4, 12.6, 14)
            for i, o in enumerate(mist): q = pp[i]; x_, y_ = -16+32*((q[0]+T*.004) % 1), 7+26*q[1]; o.hide_render = bool(mk < .02); o.location = (x_, y_, -1.62+.25*q[2]); o.scale = (7+4*q[3], 1, 1.3+.9*q[4]); o.rotation_euler = (0, 0, math.atan2(cl[1]-y_, cl[0]-x_)+pi/2); o.color = (1, 1, 1, mk*.55)
        # ---- courtyard
        if vis['chowk']:
            [g_.set(T, .022) for g_ in CH['g']]; [h.set(T, 1) for h in CH['hang']]; r_, h_ = CH['cow']; h_.rotation_euler = (.06*math.sin(T*.9), .04*math.sin(T*.7), .35*math.sin(T*.55)); pr = .5+.5*math.sin(T*2.1); tea.pose(T, 1.55, -6.45, 0, 1.15, hands=((-.18, .36, .82), (.20, .44, .80+.20*pr)), head=(-.15, .4*math.sin(T*.6))); q = math.sin(T*3.0); florist.pose(T, 1.42, -8.42, 0, pi/2+.25, hands=((-.10-.03*q, .38, .84+.05*q), (.10, .40, .90-.05*q)), head=(-.25, .35*bump(T, 26.8, 27.3, 28.2, 28.8))); sw = math.sin(T*2.6); sweeper.pose(T, -1.36, -5.98, 0, .5+pi, hands=((-.05+.12*sw, .38, .86), (.05+.14*sw, .42, .72)), lean=.22, twist=.12*sw, head=(-.2, 0)); broom.location = (-1.36-.16+.05*sw, -5.98-.26, 0); broom.rotation_euler = (.35, .35*sw, .5+pi); bask.pose(T, .95-.0*T, lerp(-8.6, -5.9, (T-24.4)/5.2), 0, 0, .52*(T-24), .52); hidec(bask.r, not 24.6 < T < 29.8); cst.set(T, cl, .85 if T > 21 else 0)
            def cst_(i, T_): x0, y0 = .72+.10*((i*3) % 7), -7.05+.10*((i*5) % 9); q = max(0, 26.6+.05*i-T_); a_ = i*2.1; e = 1-math.exp(-q*1.2); return (x0+1.1*math.cos(a_)*e*0+.9*e*math.cos(a_+q), y0+.9*e*math.sin(a_+q), 1.7*e+.10*q), a_+q*1.2, smooth(0, .15, q)
            cpig.set(T, cst_)
        # ---- cloth that crosses the lens hides the step from one street to the next
        W_ = None
        for c, m0, sd in ((PT.CUTS[0], 0, 1), (PT.CUTS[2], 1, -1)):
            if abs(T-c) < .42 and fs is None: W_ = (c, m0, sd)
        wipe.hide_render = W_ is None
        if W_:
            c, m0, sd = W_; u = (T-c)/.42; U, V_ = np.meshgrid(np.linspace(0, 1, 25), np.linspace(0, 1, 17)); cx = -sd*u*.50; X = cx+(U-.5)*.50+.02*np.sin(V_*4+T*7); Y = (V_-.5)*.62+.03*np.sin(U*5+T*4); Z = -.33+.022*np.sin(U*24+V_*2+T*5)+.012*np.sin(U*11-T*6); setv(wipe, np.stack([X, Y, Z], -1)); wipe.data.polygons.foreach_set('material_index', np.array([(2 if i in (0, 1, 22, 23) else m0) for j in range(16) for i in range(24)], np.int32)); wipe.data.update()
        # ---- practical light
        lm = d['lamp']; key.location = tuple(cl+np.array([0, 0, .55])-cv*.2); key.rotation_euler = Vector(cv).to_track_quat('-Z', 'Y').to_euler(); key.data.size = .7; key.data.energy = {0: .8, 1: 1.6, 2: 1.2, 3: 1.2, 4: 1.0+3.4*(1-smooth(27.5, 28.4, T))}[s]*(1+1.5*nt); key.data.color = ((1, .97, .95) if s == 1 else (1, .86, .72)) if nt < .5 else (.72, .80, 1)
        spec = {0: [(LA['sh'][2].location+Vector((.2, 0, .15)), .5*lm), ((-.45, -10.3, 1.0), 1.0*lm), ((.45, -12.6, 1.5), 1.2*lm)], 1: [((-4.42, -14.86, .47), 1.4+.3*math.sin(T*11)), ((-4.75, -14.95, 1.05), 3.0), ((-5.35, -14.35, 1.25), 1.0), ((-2.9, -14.2, 1.7), 2.5), ((-6.8, -14.2, 1.5), 3)], 2: [((1.45, -2.05, .12), .45*lm+.05*math.sin(T*9)), ((.15, -2.0, .08), .35*lm+.04*math.sin(T*8+2)), ((0, -3.2, 1.5), 3.0*lm), ((5.3, -2.7, 1.6), 12*lm), ((-3.8, -2.7, 1.5), 11*lm), ((13.8, -2.6, 1.7), 16*lm)]}.get(s, [((0, -4.6, 1.5), 1.6), ((1.3, -6.3, .4), .5)])
        for i, o in enumerate(L): o.data.energy = max(0, spec[i][1])*1.6 if i < len(spec) else 0; o.location = spec[i][0] if i < len(spec) else (0, 0, -9)
        if s in (0, 4): k = 1-smooth(.8, 1.7, T) if s == 0 else smooth(29.8, 31.2, T); foc = lerp(foc if s else max(1.2, my*-1+cl[1]+.4), .60, k); fst = lerp(5., 2.6, k)
        if s == 1: foc = lerp(foc, float(np.linalg.norm(cl-np.array([hx, hy, .74]))) if T > 8.6 else float(np.linalg.norm(cl-(BZ['bw_'] if g == 1 else cl)-np.array([0, 0, .06]))) if T > 7.35 else foc, 1); fst = 2.4 if T > 6.3 else 4.5
        if s == 2: fst = 8 if T < 13 or T > 20.6 else 3.2
        aim(cam, tuple(cl), tuple(ct), fl, foc, fst)
    return up
def lerp3(a, b, t): return tuple(lerp(x, y, t) for x, y in zip(a, b))
_kids = {}
def hidec(e, h):
    h = bool(h)
    k = e.name
    if k not in _kids: _kids[k] = [[e, *e.children_recursive], None]
    if _kids[k][1] != h:
        for o in _kids[k][0]: o.hide_render = h
        _kids[k][1] = h
SCENES = [world]
