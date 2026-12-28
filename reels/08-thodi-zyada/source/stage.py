"""Places and things: one terrace, the room next door, a train window, a mirror, a courtyard door, a few windows of the street."""
from archi import *
from props import *
from cast import *
import os
from archi import house
import kit
GR = {}
class grp:
    def __init__(s, k): s.k = k
    def __enter__(s): s.a = set(bpy.data.objects)
    def __exit__(s, *e): GR.setdefault(s.k, []).extend(o for o in bpy.data.objects if o not in s.a)
TR, RM, DR, MR, ST = 40., 20., 60., 80., 100.         # x offset of each set
def quad(name, w, h, m, loc, rot=(0, 0, 0), parent=None): return uvq(name, w, h, m, loc, rot, parent)
# ------------------------------------------------------------- sweets, steel, cups
def boondi_d(r, cut=None, side=1, seed=0, n=150):
    """packed boondi ball; cut = plane offset (part of r) that breaks it, side = which piece"""
    R = np.random.default_rng(seed); V, F = ball_d(r*.93, 24); V = np.array(V); rough = lambda y, z: r*.10*np.sin(y/r*5+1)+r*.07*np.cos(z/r*7)
    if cut is not None: lim = cut*r+rough(V[:, 1], V[:, 2]); V[:, 0] = np.minimum(V[:, 0], lim) if side > 0 else np.maximum(V[:, 0], lim)
    P = [(V, F, 1)]; k = np.arange(n)+.5; ph = np.arccos(1-2*k/n); th = pi*(1+5**.5)*k; D = np.stack([np.cos(th)*np.sin(ph), np.sin(th)*np.sin(ph), np.cos(ph)], 1)
    for i, d in enumerate(D):
        c = d*r*(.93+R.uniform(-.02, .035))
        if cut is not None and ((c[0] > cut*r+rough(c[1], c[2])) if side > 0 else (c[0] < cut*r+rough(c[1], c[2]))): continue
        P.append((*ball_d(r*R.uniform(.125, .175), 7, c), 2 if i % 29 == 3 else 0))
    if cut is not None:
        for i in range(60):
            a, q = R.uniform(0, TAU), R.uniform(0, 1)**.5*(1-cut*cut)**.5*r*.92; y, z = q*math.cos(a), q*math.sin(a); P.append((*ball_d(r*R.uniform(.11, .17), 6, (cut*r+float(rough(y, z))-side*r*.03, y, z)), 0))
    return merge(P)
def laddoo(r, seed=0, cut=None, side=1, parent=None, squash=.94): v, f, mi = boondi_d(r, cut, side, seed); return add('laddoo', v*np.array([1, 1, squash]), f, [M('boondi'), M('boondi2'), M('pista')], parent=parent, mi=mi)
RL = (.0200, .0162, .0154)                              # the three sweets: biggest first
def steel_plate(r=.074): return add('plate', *lathe_d([(.001, .0), (r*.86, 0), (r*.90, .002), (r*.98, .016), (r*1.03, .018), (r*1.03, .0205), (r*.97, .0190), (r*.88, .0045), (.001, .0035)], 64), M('steel'))
def tiffin():
    """small round steel box with a tiny blue enamel dot; lid hinges at the back"""
    e = empty(); r, h = .031, .038; add('tb', *lathe_d([(.001, 0), (r*.94, 0), (r, .004), (r, h), (r*.955, h), (r*.955, .005), (.001, .004)], 44), M('steel'), parent=e); add('tr', *tube_d(np.array([(r*1.005*math.cos(a), r*1.005*math.sin(a), h*.80) for a in np.linspace(0, TAU, 40)]), .0014, 6), M('steel'), parent=e)
    hg = empty((0, r*1.02, h), parent=e); v, f = lathe_d([(r*1.045, -.008), (r*1.045, .002), (r*.98, .0075), (r*.55, .0105), (.001, .0115), (.001, .0095), (r*.95, .0055), (r*1.02, .001), (r*1.02, -.008)], 44); add('tl', np.array(v)+np.array([0, -r*1.02, 0]), f, M('steel'), parent=hg); ball((.0062, .0062, .0045), M('steel'), (0, -r*1.02, .0135), 12, parent=hg)
    ball((.0068, .0030, .0068), M('enamel'), (0, -r*1.005, h*.45), 14, parent=e); v, f, _ = merge([box_d(.012, .004, .016, (0, -r*1.035, h*.86)), ball_d((.003, .003, .003), 8, (0, -r*1.075, h*.90))]); add('tc', v, f, M('steel'), False, e); return e, hg
def cup(tea=True):
    e = empty(); r = .024; add('cup', *lathe_d([(.001, 0), (r*.62, 0), (r*.66, .003), (r*.92, .022), (r, .043), (r*.93, .043), (r*.84, .020), (.001, .006)], 30), M('cupw'), parent=e); add('cuph', *tube_d(spline([(r*.92, 0, .036), (r*1.55, 0, .035), (r*1.60, 0, .018), (r*.82, 0, .012)], 12), .0032, 7), M('cupw'), parent=e); add('cupb', *lathe_d([(r*.955, .027), (r*.985, .031), (r*.99, .034), (r*.965, .034)], 30), M('kn_boy'), parent=e)
    if tea: add('teas', *lathe_d([(.001, .0365), (r*.92, .0365), (r*.92, .036)], 24), M('tea'), parent=e)
    return e
def fchair(ribbon=False, col='woodl'):
    """wooden folding chair, faces -Y; returns root, ribbon tails"""
    e = empty(); S, P = .205, []; w = .115
    for q in (-1, 1): P += [tube_d(np.array([(q*w, .145, .0), (q*w, .05, S*.60), (q*w, -.105, S+.012)]), .0085, 6), tube_d(np.array([(q*(w-.017), -.125, 0), (q*(w-.017), .02, S*.62), (q*(w-.017), .105, S+.02), (q*(w-.012), .158, .475)]), .0085, 6)]
    P += [box_d(.205, .034, .012, (0, y, S+.004)) for y in np.linspace(-.095, .085, 5)]+[box_d(.215, .010, .034, (0, .128+.0*i, z)) for i, z in enumerate((.335,))]+[box_d(.215, .010, .050, (0, .150, .440)), box_d(.215, .008, .030, (0, .139, .385))]; v, f, _ = merge(P); add('chair', v, f, M(col), False, e); tl = None
    if ribbon:
        R_ = []; c = np.array([0, .135, .440]); R_ += [xf(tube_d(spline([(-.112, .006, .03), (-.116, -.012, 0), (-.112, .006, -.03), (0, .026, -.032), (.112, .006, -.03), (.116, -.012, 0), (.112, .006, .03)], 20), .001, 4), (0, .148, .440))]; b = []
        for y0 in (-.014, .032): b.append(box_d(.030, .003, .058, (.055, .148+y0, .440)))
        for q in (-1, 1): b.append(tube_d(spline([(.055, .128, .440), (.055+q*.030, .118, .466), (.055+q*.048, .122, .452), (.055+q*.030, .126, .432), (.055, .128, .438)], 16), np.array([.004]+[.0095]*14+[.004]), 7))
        b.append(ball_d((.010, .009, .010), 10, (.055, .124, .440))); v, f, _ = merge(b); add('bow', v, f, M('ribbon'), parent=e); tl = add('tails', np.zeros((2*9*3, 3)), grid_faces(9, 3)+grid_faces(9, 3, off=27), M('ribbon'), parent=e); tl.modifiers.new('s', 'SOLIDIFY').thickness = .002
        def st(T, k=1.):
            V = []
            for q in (-1, 1):
                for i in range(9):
                    u = i/8
                    for j in (-1, 0, 1): V.append((.055+q*(.006+.022*u)+j*.0085+.006*k*math.sin(T*2.1+u*4+q)*u, .121-.010*u+.006*k*math.sin(T*2.7-u*5)*u, .436-.115*u+(.006 if j == 0 and i == 8 else 0)))
            setv(tl, np.array(V))
        return e, st
    return e, None
def stool(h=.150, r=.095): e = empty(); v, f, _ = merge([lathe_d([(.001, h-.014), (r, h-.014), (r*1.02, h-.006), (r, h), (.001, h)], 34)]+[tube_d(np.array([(r*.62*math.cos(a), r*.62*math.sin(a), h-.01), (r*.86*math.cos(a), r*.86*math.sin(a), 0)]), .0095, 7) for a in (.8, 2.4, 3.9, 5.5)]); add('stool', v, f, M('woodl'), parent=e); return e
def table(w=.44, d=.26, h=.300):
    e = empty(); v, f, _ = merge([box_d(w-.016, d-.016, .016, (0, 0, h-.012))]+[box_d(.022, .022, h-.02, (a*(w/2-.03), b*(d/2-.03), (h-.02)/2)) for a in (-1, 1) for b in (-1, 1)]); add('tab', v, f, M('woodd'), False, e); nu, nv = 40, 30; V = []
    for i in range(nu):
        for j in range(nv):
            x, y = (w+.13)*(i/(nu-1)-.5), (d+.13)*(j/(nv-1)-.5); ox, oy = max(0, abs(x)-w/2), max(0, abs(y)-d/2); dr = min(.085, 1.15*(ox+oy)); V.append((math.copysign(min(abs(x), w/2+.004+.10*dr+.006*math.sin(y*60)*(ox > 0)), x), math.copysign(min(abs(y), d/2+.004+.10*dr+.006*math.sin(x*60)*(oy > 0)), y), h+.0015-dr))
    add('tcl', V, grid_faces(nu, nv), M('tcloth'), parent=e); return e
def moda(h=.17, r=.115): e = empty(); add('moda', *lathe_d([(r, 0), (r*.80, h*.5), (r, h-.02), (r*1.02, h-.01), (r*.96, h+.012), (.001, h+.018)], 40, 1, 1, .03, 20), M('cane'), parent=e); add('mc', *lathe_d([(r*.99, h-.008), (r*1.0, h+.012), (r*.8, h+.026), (.001, h+.030)], 40), M('kn_ma'), parent=e); return e
def bag(parent=None):
    """well-used canvas bag with the stitched sun"""
    e = empty(parent=parent); v, f, _ = merge([xf(ball_d((.062, .026, .058), 22), (0, 0, 0))]); v = np.array(v); v = np.sign(v)*np.abs(v/np.array([.062, .026, .058]))**.55*np.array([.062, .026, .058]); v[:, 2] -= .008*(1-np.abs(v[:, 0]/.062)**2)*(v[:, 2] > .02); add('bagb', v, f, M('canvas'), parent=e); add('bagf', *tube_d(spline([(-.058, -.012, .050), (0, -.022, .044), (.058, -.012, .050)], 9), .0040, 6), M('shawl'), parent=e); sun_patch(e, (0, -.0268, -.006), (pi/2, 0, 0), .98); return e
def strap(n=20): return add('strap', *tube_d(np.linspace((0, 0, 0), (0, 0, 1), n), .006, 7), M('shawl'))
def suitcase():
    e = empty(); v, f, _ = merge([xf(ball_d((.085, .048, .125), 24))]); v = np.array(v); s_ = np.array([.085, .048, .125]); v = np.sign(v)*np.abs(v/s_)**.42*s_; v[:, 2] += .145; add('case', v, f, M('suit'), parent=e); v, f, _ = merge([box_d(.172, .003, .006, (0, -.048, z)) for z in (.08, .145, .21)]+[xf(lathe_d([(.001, -.01), (.016, -.01), (.016, .01), (.001, .01)], 16), (q*.062, k*.026, .016), (0, pi/2, 0)) for q in (-1, 1) for k in (-1, 1)]); add('casd', v, f, M('plastic'), parent=e); v, f, _ = merge([tube_d(np.array([(q*.042, .036, .25), (q*.042, .036, .385)]), .0045, 6) for q in (-1, 1)]+[tube_d(np.array([(-.046, .036, .385), (.046, .036, .385)]), .0085, 8)]); add('cash', v, f, M('iron'), parent=e); return e
class Bulbs:
    """a string of small lamps that wakes from one end; on(i) = 0..1"""
    def __init__(s, a, b, sag, n, r=.017, names='bw'):
        s.P = garland_pts(a, b, sag, n); add('wire', *tube_d(garland_pts(a, b, sag, 60)+np.array([0, 0, .018]), .0028, 5), M('iron')); s.o = []; s.n = n
        me = ball_d((r, r, r*1.18), 14); cp = lathe_d([(r*.55, r*.8), (r*.62, r*1.0), (r*.62, r*1.55), (r*.3, r*1.7)], 10)
        for i, p in enumerate(s.P): o = add('bulb', *me, M('bulb'), loc=tuple(p)); add('bcap', *cp, M('plastic'), loc=tuple(p)); s.o.append(o)
    def set(s, f):
        for i, o in enumerate(s.o): k = max(0., min(1., f(i))); o.color = (k, k, k, 1)
def bulb_mat():
    m, n, l = surf._start('bulb'); oi = n.new('ShaderNodeObjectInfo'); e = n.new('ShaderNodeEmission'); e.name = 'E'; e.inputs[0].default_value = (*hexc('#ff9838'), 1); sp = n.new('ShaderNodeSeparateColor'); l.new(oi.outputs['Color'], sp.inputs[0]); l.new(surf._math(n, l, 'MULTIPLY_ADD', sp.outputs[0], 9., .06), e.inputs[1]); finish(m, e.outputs[0], False)
def star(r=.075, m='r_mari', parent=None):
    P = [];
    for k in range(5): a = TAU*k/5+pi/2; b0, b1 = a-TAU/10, a+TAU/10; P.append(([(0, -.022, 0), (r*math.cos(a), 0, r*math.sin(a)), (r*.42*math.cos(b0), 0, r*.42*math.sin(b0)), (r*.42*math.cos(b1), 0, r*.42*math.sin(b1)), (0, .022, 0)], [(0, 2, 1), (0, 1, 3), (4, 1, 2), (4, 3, 1)]))
    v, f, _ = merge(P); return add('star', v, f, M(m), False, parent)
def houses(lst):
    for i, (x, y, z, w, fl, col, s) in enumerate(lst): house((x, y, z), 0, w, 1.6, fl, col, ('doorb', 'doorg', 'doorr')[i % 3], 100+i, top=i % 2 == 0, dr=False, s=s)
def water_tank(loc, s=1.): add('tank', *lathe_d([(.001, 0), (.17, 0), (.17, .10), (.176, .11), (.17, .12), (.17, .24), (.176, .25), (.17, .26), (.17, .34), (.09, .40), (.08, .43), (.001, .43)], 28), M('plastic'), loc=loc, scale=s)
def pot(loc, s=1., k='leaf7', seed=0): add('pot', *lathe_d([(.045, 0), (.062, .075), (.070, .080), (.070, .092), (.055, .092), (.05, .07), (.001, .07)], 24), M('clay'), loc=loc, scale=s); kit.leaves([(loc[0], loc[1], loc[2]+.14*s)], [.075*s], 120, .030*s, M(k), seed)
def tray(): return add('tray', *lathe_d([(.001, 0), (.10, 0), (.11, .012), (.106, .012), (.098, .004), (.001, .004)], 30), M('steel'))
# ------------------------------------------------------------- the terrace
TAB, GP, SAVE, STL, DADC = (.54, .13), (.88, .22), (-.50, .22), (-.19, .16), (-.92, .30)
MUM = (1.12, 1.05)                                       # stair head: door faces the terrace
NWIN = (-1.42, 2.25)                                     # the window next door, seen from here
def terrace():
    D = {}; V = [(-2.0, -3.4, 0), (2.0, -3.4, 0), (2.0, 1.72, 0), (-2.0, 1.72, 0)]; add('floor', V, [(0, 1, 2, 3)], M('slab')); mats = [M('p_sand'), M('trim'), M('woodd'), M('doorg'), M('dark9'), M('win7'), M('brass')]
    build('par', [bx(W_, 4.1, .10, .30, 0, 1.75, .15), bx(T_, 4.16, .15, .035, 0, 1.75, .315), bx(W_, .10, 5.2, .30, -2.03, -.85, .15), bx(T_, .15, 5.2, .035, -2.03, -.85, .315), bx(W_, .10, 5.2, .30, 2.03, -.85, .15), bx(T_, .15, 5.2, .035, 2.03, -.85, .315), bx(W_, 4.1, .4, 3.2, 0, 1.92, -1.62)]+[bx(T_, .13, .13, .40, x, 1.75, .20) for x in (-1.9, -.65, .55)], mats)
    x, y = MUM; build('mumty', [bx(W_, .16, .718, .97, x-.329, y+.36, .485), bx(W_, .16, .718, .97, x+.329, y+.36, .485), bx(W_, .80, .06, 1.10, x, y+.69, .55), bx(W_, .82, .72, .22, x, y+.36, 1.07), bx(T_, .94, .86, .05, x, y+.34, 1.20)]+chajja(x, 1.02, .66, .16, y, T_, .04)+[bx(D_, .035, .05, .95, x-q*.235, y-.004, .475) for q in (-1, 1)]+[bx(D_, .50, .05, .035, x, y-.004, .955)]+window(x+.0, -.6, .1, .1), [M('p_terra'), M('trim'), M('woodd'), M('doorb'), M('dark9'), M('win7'), M('brass')])
    d = merge([box_d(.23, .018, .92, (.115, 0, .46)), *[box_d(.15, .028, .22, (.115, 0, .20+.29*i)) for i in range(3)]])[:2]; add('mdoor', *xf(d, (x+.22, y-.02, .01), (0, 0, -1.25)), M('doorb'), False)
    houses([(-.15, 5.2, -3.5, 1.9, 4, 'p_ivory', 1), (1.9, 4.9, -3.5, 1.7, 4, 'p_blue', 1), (-2.9, 6.4, -3.7, 2.0, 5, 'p_pink', 1), (.9, 7.6, -3.6, 2.2, 4, 'p_ochre', 1), (3.2, 7.4, -3.6, 1.9, 5, 'p_terra', 1), (-1.2, 8.8, -3.8, 2.2, 5, 'p_green', 1), (-4.2, 9.6, -3.8, 2.2, 5, 'p_sand', 1), (2.2, 10.5, -3.9, 2.3, 5, 'p_ivory', 1), (.2, 12.4, -4.0, 2.4, 5, 'p_terra', 1), (4.8, 11.5, -4., 2.3, 5, 'p_blue', 1), (-2.8, 13.4, -4.1, 2.4, 5, 'p_ochre', 1), (-5.6, 14, -4.1, 2.6, 5, 'p_pink', 1), (2.4, 15., -4.2, 2.8, 5, 'p_green', 1)])
    water_tank((.45, 5.9, .42), 1.0); water_tank((-1.6, 9.4, 1.05), 1.2); water_tank((1.4, 8.2, .33), 1.0)
    # the house next door: its terrace wall and the bright window with two people behind it
    nx, ny = NWIN; w, h, z0 = .52, .60, .33; build('nh', [bx(W_, 1.6, .10, 1.5-.0, nx-w/2-.80, ny, .15), bx(W_, .62, .10, 2.6, nx+w/2+.31, ny, -.30), bx(W_, w+.02, .10, z0+1.6, nx, ny, (z0-1.6)/2), bx(W_, w+.02, .10, 1.0-z0-h+.0, nx, ny, (1.0+z0+h)/2), bx(W_, 1.6, .10, .5, nx-w/2-.80, ny, .75), bx(T_, 2.9, .22, .05, nx-.30, ny, 1.02), bx(T_, w+.20, .13, .03, nx, ny-.07, z0-.015)]+chajja(nx, z0+h+.05, w+.24, .15, ny-.05, T_, .04)+[bx(D_, .024, .06, h, nx+q*w/2, ny-.03, z0+h/2) for q in (-1, 1)]+[bx(D_, w, .06, .024, nx, ny-.03, z0+k*h) for k in (0, 1)]+[q for q in shutters(nx, z0, w, h, ny-.05, 2.6)], [M('p_blue'), M('trim'), M('woodd'), M('doorg'), M('dark9'), M('win7'), M('brass')]); add('nback', *box_d(1.5, .04, 1.4, (nx, ny+.85, .65)), M('p_ochre'), False); add('nfl', *box_d(1.6, .9, .04, (nx, ny+.45, z0-.38)), M('woodd'), False)
    for i, (px, py) in enumerate(((-1.82, 1.45), (-1.62, 1.52), (-.42, 1.52), (.05, 1.55), (.30, 1.50), (1.80, .2), (1.82, -.1), (-1.85, .4))): pot((px, py, 0), 1.0+.25*(i % 3), ('leaf7', 'leaf8', 'leaf')[i % 3], i)
    D['b1'] = Bulbs((.80, 1.0, 1.50), (-1.95, -1.05, 1.42), .13, 19); D['b2'] = Bulbs((-1.95, 1.66, 1.24), (.80, 1.0, 1.50), .16, 17, .014); D['b3'] = Bulbs((1.45, .95, 1.45), (1.95, -2.2, 1.45), .14, 13)
    [add('post', *tube_d(np.array([(a, b, z0), (a, b, z1)]), .013, 7), M('iron')) for a, b, z0, z1 in ((-1.95, 1.66, .3, 1.27), (-1.95, -1.05, .3, 1.45), (.80, 1.05, 1.2, 1.53), (1.45, 1.05, 1.2, 1.48), (1.95, -2.2, .3, 1.48))]
    D['stars'] = [];
    for i, (sx, sy, sz, r, c) in enumerate(((.42, 1.02, .90, .060, 'r_mari'), (-.30, 1.40, .72, .05, 'r_brick'), (-1.05, 1.55, .72, .055, 'r_mari'))): o = star(r, c); o.location = (sx, sy, sz); D['stars'].append(o)
    D['yr'] = [picture_card(str(c), (MUM[0]-.135+.09*i, MUM[1]-.075, .905-.012*(1.5-abs(i-1.5))), .07) for i, c in enumerate('2027')]
    t = table(); t.location = (*TAB, 0); m_ = moda(); m_.location = (*GP, 0); D['chair'], D['tails'] = fchair(True); D['chair'].location = (*SAVE, 0); D['chair'].rotation_euler = (0, 0, .16); c2, _ = fchair(); c2.location = (*DADC, 0); c2.rotation_euler = (0, 0, .38); D['stool'] = stool(); D['stool'].location = (*STL, 0); D['cups'] = [cup(), cup()]; return D
def picture_card(ch, loc, s): o = quad('yr', s*.86, s, picture('yr'+ch, f'{HERE}/../signs/y{ch}.png', haze=False), loc, (0, .06*math.sin(ord(ch)*3.), 0)); return o
HERE = os.path.dirname(os.path.abspath(__file__)) if (os := __import__('os')) else ''
# ------------------------------------------------------------- the room next door
def room():
    X = RM; D = {}; mats = [M('p_blue2'), M('trim'), M('woodd'), M('doorg'), M('dark9'), M('win7'), M('brass')]
    build('rw', [bx(W_, 2.6, .08, 2.4, X, 1.10, 1.2), bx(W_, .08, 2.6, 2.4, X-1.04, -.2, 1.2), bx(W_, .08, .60, 2.4, X+1.04, .80, 1.2), bx(W_, .08, 1.3, 2.4, X+1.04, -.75, 1.2), bx(W_, .08, .60, 1.32, X+1.04, .20, 1.74), bx(D_, .10, .04, 1.08, X+1.03, .50, .54), bx(D_, .10, .04, 1.08, X+1.03, -.10, .54), bx(D_, .10, .64, .04, X+1.03, .20, 1.09), bx(T_, 2.5, .03, .07, X, 1.05, .035)], mats); add('rf', [(X-1.05, -1.6, 0), (X+2.2, -1.6, 0), (X+2.2, 1.1, 0), (X-1.05, 1.1, 0)], [(0, 1, 2, 3)], M('woodx')); add('hall', *box_d(.05, 2.4, 2.4, (X+1.9, .3, 1.2)), M('p_ochre'), False)
    v, f, _ = merge([box_d(.86, .36, .022, (0, 0, .36))]+[box_d(.026, .026, .35, (a*.40, b*.15, .175)) for a in (-1, 1) for b in (-1, 1)]); add('desk', v, f, M('woodl'), False, loc=(X, .10, 0))
    e = D['lap'] = empty((X-.05, .10, .372)); add('lb', *box_d(.24, .165, .010, (0, 0, .005)), M('steel'), False, e); add('lk', *box_d(.20, .080, .002, (0, .025, .0108)), M('plastic'), False, e); hg = D['lid'] = empty((0, -.082, .010), parent=e); add('ls', *box_d(.24, .008, .158, (0, 0, .080)), M('steel'), False, hg); D['scr'] = quad('scr', .222, .140, screen_mat(), (0, .0048, .081), (0, 0, pi), hg)
    c, _ = fchair(col='woodd'); c.location = (X+.02, .50, 0)
    # the ironed interview shirt on its hanger behind him
    sh = D['shirt'] = empty((X-.52, .98, .99)); g = lathe_d([(.105, -.42), (.108, -.40), (.098, -.20), (.104, -.07), (.090, -.02), (.034, .012), (.030, .028), (.022, .028)], 30, 1, .30, .03, 5); P = [g]+[tube_d(spline([(q*.095, 0, -.035), (q*.135, 0, -.15), (q*.140, .0, -.30)], 9), np.linspace(.034, .026, 9), 9) for q in (-1, 1)]; v, f, _ = merge(P); add('shirt', v, f, M('shirt'), parent=sh); v, f, _ = merge([box_d(.012, .004, .40, (0, -.033, -.20))]+[ball_d((.0038, .0025, .0038), 7, (0, -.037, z)) for z in np.linspace(-.06, -.36, 6)]); add('plk', v, f, M('white8'), parent=sh); v, f, _ = merge([xf(box_d(.040, .006, .020), (q*.018, -.028, .020), (0, q*.6, 0)) for q in (-1, 1)]); add('col', v, f, M('white8'), parent=sh); add('hk', *tube_d(spline([(-.10, 0, -.015), (0, 0, .035), (0, 0, .060), (.014, 0, .075), (0, 0, .088)], 14), .0032, 6), M('iron'), parent=sh); ball(.008, M('brass'), (X-.52, 1.055, 1.08), 10)
    # shelf, books, lamp, wall calendar without words, bed corner
    R = random.Random(4); x = -.02; P = {0: [], 1: [], 2: []}
    while x < .56: w = R.uniform(.016, .034); h = R.uniform(.11, .165); P[R.randrange(3)].append(box_d(w, .10, h, (X+x, .99, .93+h/2))); x += w+.003
    for k, m in zip(P, ('r_brick', 'r_indigo', 'r_mari')): v, f, _ = merge(P[k]); add('bk', v, f, M(m), False)
    add('shf', *box_d(.66, .14, .02, (X+.27, .98, .92)), M('woodd'), False); D['lamp'] = add('lsh', *lathe_d([(.055, 0), (.030, .055), (.026, .055), (.050, 0)], 24), M('kn_boy'), loc=(X-.36, .16, .52), rot=(.25, .25, 0)); add('lst', *tube_d(spline([(X-.40, .20, .372), (X-.43, .20, .47), (X-.365, .165, .565)], 10), .005, 6), M('brass')); ball((.013,)*3, M('bulb'), (X-.36, .155, .528), 10).color = (.8, .8, .8, 1); add('lba', *lathe_d([(.001, 0), (.04, 0), (.036, .012), (.001, .014)], 24), M('brass'), loc=(X-.40, .20, .371))
    v, f, _ = merge([box_d(.12, .085, .012, (0, 0, .006)), xf(box_d(.115, .08, .010, (0, 0, .018)), rot=(0, 0, .15))]); add('nb', v, f, M('r_brick'), False, loc=(X+.33, .19, .371)); D['cA'], D['cB'] = cup(), cup(); D['stA'], D['stB'] = Steam((0, 0, 0), 7, .22, .008, .030, .30, seed=3), Steam((0, 0, 0), 7, .22, .008, .030, .30, seed=9)
    # window frame between us and him, for the framing rhyme with the train
    fr = D['win'] = empty((X, -.62, 0)); w, h, z0 = .62, .74, .34; v, f, mi = merge([bx(0, .9, .07, 1.6, q*(w/2+.45), 0, .8) for q in (-1, 1)]+[bx(0, w, .07, z0, 0, 0, z0/2), bx(0, w, .07, .7, 0, 0, z0+h+.35)]+[bx(1, .035, .10, h+.04, q*w/2, -.01, z0+h/2) for q in (-1, 1)]+[bx(1, w+.03, .10, .035, 0, -.01, z0+k*h) for k in (0, 1)]+[bx(2, w+.18, .14, .03, 0, -.06, z0-.03)]); add('wf', v, f, [M('p_ochre'), M('doorg'), M('trim')], False, fr, mi=mi); return D
def screen_mat():
    m, n, l = surf._start('screen'); tc = n.new('ShaderNodeTexCoord'); A = []
    for k in ('mail', 'selected'): im = n.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(f'{HERE}/../signs/{k}.png'); im.extension = 'EXTEND'; l.new(tc.outputs['UV'], im.inputs[0]); A.append(im.outputs[0])
    mx = n.new('ShaderNodeMix'); mx.data_type = 'RGBA'; s = [i for i in mx.inputs if i.type == 'RGBA']; l.new(A[0], s[0]); l.new(A[1], s[1]); mx.name = 'SW'; e = n.new('ShaderNodeEmission'); e.name = 'E'; l.new([o for o in mx.outputs if o.type == 'RGBA'][0], e.inputs[0]); e.inputs[1].default_value = 1.3; finish(m, e.outputs[0], False); return m
# ------------------------------------------------------------- the train
def train():
    X = TR; D = {}; w, h, z0, r = .74, .56, .43, .07
    def rr(w, h, r, n=6): P = []; [P.extend([(sx*(w/2-r)+r*math.cos(a0+pi/2*i/n), sy*(h/2-r)+r*math.sin(a0+pi/2*i/n)) for i in range(n+1)]) for sx, sy, a0 in ((1, 1, 0), (-1, 1, pi/2), (-1, -1, pi), (1, -1, 1.5*pi))]; return np.array(P)
    I, O_ = rr(w, h, r), rr(w+.09, h+.09, r+.035); n = len(I); zc = z0+h/2; V = [(X+a, y, zc+b) for P, y in ((I, .07), (I, -.012), (O_, -.018), (O_, .0)) for a, b in P]; F = [(k*n+i, k*n+(i+1) % n, (k+1)*n+(i+1) % n, (k+1)*n+i) for k in range(3) for i in range(n)]; add('tfr', V, F, M('steel2'))
    S = rr(3.6, 2.2, .02); k = n; V = [(X+a, .0, zc+b) for a, b in O_]+[(X+a, .0, zc+b) for a, b in S]; add('twall', V, [(i, (i+1) % k, k+(i+1) % k, k+i) for i in range(k)], M('tpanel'), False)
    m, nn, l = surf._start('pane'); gl = nn.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value = .015; tr = nn.new('ShaderNodeBsdfTransparent'); mx = nn.new('ShaderNodeMixShader'); mx.inputs[0].default_value = .16; l.new(tr.outputs[0], mx.inputs[1]); l.new(gl.outputs[0], mx.inputs[2]); finish(m, mx.outputs[0], False); D['pane'] = add('pane', [(X-w/2-.02, .035, z0-.02), (X+w/2+.02, .035, z0-.02), (X+w/2+.02, .035, z0+h+.02), (X-w/2-.02, .035, z0+h+.02)], [(0, 1, 2, 3)], M('pane'), False)
    # berth: seat back at left, padded, with a small table under the window
    v, f, _ = merge([box_d(.13, .62, .95, (X-.62, -.33, .42)), box_d(.46, .62, .10, (X-.36, -.33, .19))]); o = add('seat', v, f, M('berth'), False); o.modifiers.new('b', 'BEVEL').width = .03; o.modifiers['b'].segments = 3; add('ledge', *box_d(.52, .13, .018, (X+.16, -.075, z0-.045)), M('steel2'), False); v, f, _ = merge([tube_d(np.array([(X-1.6, -.02, zc+.42), (X+1.6, -.02, zc+.42)]), .010, 8), box_d(3.4, .04, .05, (X, -.01, zc+.50))]); add('trim2', v, f, M('steel2'))
    c = D['cur'] = add('curt', np.zeros((24*10, 3)), grid_faces(24, 10), M('curtain')); V = [(X+.40+.115*(i/23)+.0, -.030+.018*math.sin(i*1.7), zc+.40-.80*(j/9)) for i in range(24) for j in range(10)]; setv(c, np.array(V)); D['cv'] = np.array(V)
    # the night outside, in separate depths
    R = random.Random(9); D['far'] = []; D['pol'] = []; D['mid'] = []
    add('dusk', [(X-60, 42, -14), (X+60, 42, -14), (X+60, 42, 40), (X-60, 42, 40)], [(0, 1, 2, 3)], M('duskq'), False); add('land', [(X-60, .8, -1.2), (X+60, .8, -1.2), (X+60, 42, -1.0), (X-60, 42, -1.0)], [(0, 1, 2, 3)], M('field'), False)
    for i in range(34): o = ball((.05+.05*R.random(),)*3, M(('lampw', 'lampo', 'lampw')[i % 3]), (0, R.uniform(16, 34), R.uniform(-.7, 1.7)), 8); D['far'].append((o, R.uniform(0, 40)))
    for i in range(9): y = R.uniform(7, 13); o = kit.tree((0, y, -1.15), R.uniform(1.5, 2.6), ('nleaf', 'nleaf'), 40+i, 700, .16, 'dark'); D['mid'].append((o, R.uniform(0, 26), y))
    for i in range(2): e = empty(); add('pole', *tube_d(np.array([(0, 0, -1.4), (0, 0, 3.2)]), .034, 8), M('dark9'), parent=e); add('arm', *box_d(.5, .03, .03, (0, 0, 1.6)), M('dark9'), False, e); ball((.045, .045, .03), M('lampo'), (.24, 0, 1.55), 10, parent=e); D['pol'].append(e)
    D['pillar'] = add('pillar', *box_d(.42, .20, 4.6, (0, 0, .6)), M('dark9'), False); D['stn'] = empty((0, 0, 0)); P = [box_d(9, .6, .10, (0, 0, -.52)), box_d(9, 1.2, .08, (0, .5, 1.55))]+[box_d(.09, .09, 2.1, (x, .2, .5)) for x in np.linspace(-4, 4, 5)]; v, f, _ = merge(P); add('stp', v, f, M('stnc'), False, D['stn']); [ball((.09, .05, .03), M('lampb'), (x, .1, 1.42), 10, parent=D['stn']) for x in np.linspace(-3.5, 3.5, 6)]; return D
# ------------------------------------------------------------- mirror with the photograph
def mirror():
    p0 = f'{HERE}/../signs/photo_00.png'; picture('photom', p0 if os.path.exists(p0) else f'{HERE}/../signs/mail.png', haze=False)
    X = MR; D = {}; add('mw', *box_d(3, .06, 2.4, (X, .06, 1.)), M('p_terra2'), False); w, h = .40, .56; z = .98; P = [box_d(.045, .045, h+.09, (X+q*(w/2+.022), .0, z)) for q in (-1, 1)]+[box_d(w, .045, .045, (X, .0, z+q*(h/2+.022))) for q in (-1, 1)]; v, f, _ = merge(P); o = add('mf', v, f, M('woodd'), False); o.modifiers.new('b', 'BEVEL').width = .008; m, n, l = surf._start('mir'); g = n.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value = .03; g.inputs[0].default_value = (.86, .84, .80, 1); finish(m, g.outputs[0], False); add('mg', [(X-w/2, .004, z-h/2), (X+w/2, .004, z-h/2), (X+w/2, .004, z+h/2), (X-w/2, .004, z+h/2)], [(0, 1, 2, 3)], M('mir'), False)
    add('mback', *box_d(5, .06, 3.2, (X, -2.7, 1.2)), M('p_blue2'), False); add('mdoorf', *merge([box_d(.05, .06, 1.7, (X+q*.36-.5, -2.62, .85)) for q in (-1, 1)]+[box_d(.77, .06, .05, (X-.5, -2.62, 1.7))])[:2], M('woodd'), False); add('mdoori', *box_d(.67, .02, 1.68, (X-.5, -2.655, .84)), M('p_ochre'), False); D['mb'] = Bulbs((X-1.4, -2.5, 1.75), (X+1.4, -2.5, 1.70), .14, 15, .022)
    # curled print tucked under the right edge of the frame
    nu, nv = 15, 15; pw, ph = .180, .225; V = []; UV = []
    for i in range(nu):
        for j in range(nv): u, v_ = i/(nu-1), j/(nv-1); V.append(((u-.5)*pw, -.004-.030*max(0, .42-u)**1.7*3.0-.020*max(0, .35-v_)**1.6*(1-u)*3, (v_-.5)*ph)); UV.append((u, v_))
    e = D['photo'] = empty((X+.085, -.022, z-.02), (0, -.07, 0)); def_ = lambda k, V, m, F: add(k, V, F, m, True, e); G = grid_faces(nu, nv); o = def_('ph', V, M('photom'), G); uv = o.data.uv_layers.new(name='u').data
    for p in o.data.polygons:
        for li in p.loop_indices: uv[li].uv = UV[o.data.loops[li].vertex_index]
    k = 1.10; def_('phb', [(a*k, b+.0016, c*k-.004) for a, b, c in V], M('photo'), G); ball((.020, .006, .020), M('goldj'), (X-.02, -.03, z-.34), 14); add('shelf', *box_d(.62, .13, .02, (X, -.05, z-.40)), M('woodd'), False); add('comb', *box_d(.09, .02, .008, (X-.15, -.07, z-.386)), M('r_brick'), False); pot((X+.21, -.05, z-.39), .55, 'leaf7', 3); return D
# ------------------------------------------------------------- the family's street door, seen from the courtyard
def door_set():
    X = DR; D = {}; mats = [M('p_ochre'), M('trim'), M('woodd'), M('doorg'), M('dark9'), M('win7'), M('brass')]; w, h = .74, 1.12
    build('dw', [bx(W_, 1.7, .22, 2.6, X-w/2-.875, 1.0, 1.3), bx(W_, 1.7, .22, 2.6, X+w/2+.875, 1.0, 1.3), bx(W_, w+.06, .214, 1.5, X, 1.0, h+.75), bx(T_, w+.24, .27, .10, X, 1.0, h+.05), bx(T_, w+.02, .30, .045, X, 1.0, .022)]+[bx(T_, .10, .27, h, X+q*(w/2+.05), 1.0, h/2) for q in (-1, 1)]+chajja(X, h+.24, w+.5, .24, .89, T_, .05)+[q for sx in (-.85, .85) for q in window(X+sx, .50, .28, .46, .885, 1, True)], mats)
    for q in (-1, 1): d = merge([box_d(w/2, .022, h-.06, (-q*w/4, 0, (h-.06)/2)), *[box_d(w/2*.70, .036, .24, (-q*w/4, 0, .20+.32*i)) for i in range(3)]])[:2]; add('dl', *xf(d, (X+q*w/2, 1.12, .045), (0, 0, q*1.95)), M('doorg'), False)
    add('cf', [(X-3, -4, 0), (X+3, -4, 0), (X+3, 1.0, 0), (X-3, 1.0, 0)], [(0, 1, 2, 3)], M('slab')); add('of', [(X-6, 1.0, -.0), (X+6, 1.0, 0), (X+6, 9, 0), (X-6, 9, 0)], [(0, 1, 2, 3)], M('ghat2')); house((X-1.1, 4.0, 0), 0, 2.0, 1.2, 3, 'p_blue', 'doorr', 501); house((X+1.0, 4.2, 0), 0, 2.1, 1.2, 3, 'p_pink', 'doorb', 502); D['g'] = Garland((X-w/2-.05, .84, h+.02), (X+w/2+.05, .84, h+.02), .12, 26, ('mari7', 'mari8'), ph=.4, r=.026); pot((X-.62, .70, 0), 1.5, 'leaf7', 21); pot((X+.64, .72, 0), 1.7, 'leaf8', 22); pot((X+.84, .62, 0), 1.2, 'leaf7', 23)
    [diya((X+x, .72, 0), s=1.3) for x in (-.44, .46)]; return D
# ------------------------------------------------------------- three small windows of the street
def street():
    X = ST; D = {}; mats = lambda c, p: [M(c), M('trim'), M('woodd'), M(p), M('dark9'), M('win7'), M('brass')]
    def wall(x0, x1, z0, z1, holes, y, c, p):          # wall with real openings
        P = []; xs = sorted({x0, x1, *[h[0]-h[2]/2 for h in holes], *[h[0]+h[2]/2 for h in holes]})
        for a, b in zip(xs[:-1], xs[1:]):
            hh = [h for h in holes if h[0]-h[2]/2 <= a+1e-6 and h[0]+h[2]/2 >= b-1e-6]; seg = [(z0, z1)] if not hh else [(z0, hh[0][1]), (hh[0][1]+hh[0][3], z1)]; P += [bx(W_, b-a, .14, q-r, (a+b)/2, y, (q+r)/2) for r, q in seg]
        for hx, hz, w, h in holes: P += [bx(D_, .03, .17, h, hx+q*w/2, y, hz+h/2) for q in (-1, 1)]+[bx(D_, w+.03, .17, .03, hx, y, hz+h) for _ in (0,)]+[bx(T_, w+.18, .24, .035, hx, y-.05, hz-.012)]+chajja(hx, hz+h+.07, w+.22, .17, y-.07, T_, .045); add('bk', *box_d(w+.7, .03, h+.7, (hx, y+.75, hz+h/2)), M('p_ochre'), False); add('bf', *box_d(w+.7, .75, .03, (hx, y+.42, hz-.32)), M('woodd'), False); add('bc', *box_d(w+.7, .75, .03, (hx, y+.42, hz+h+.16)), M('p_ivory'), False)
        build('sw', P, mats(c, p))
    D['w1'], D['w2'] = (X-.50, 1.36, .54, .56), (X+.62, 1.10, .74, .62); wall(X-1.6, X+.08, 0, 3.0, [D['w1']], .0, 'p_pink', 'doorb'); wall(X+.08, X+1.9, 0, 2.7, [D['w2']], -.10, 'p_green', 'doorr'); add('sf', [(X-4, -5, 0), (X+4, -5, 0), (X+4, .1, 0), (X-4, .1, 0)], [(0, 1, 2, 3)], M('slab')); build('dp', [bx(T_, .06, .2, 3.0, X+.08, -.06, 1.5)], mats('p_sand', 'doorb'))
    # tea stall under the windows
    v, f, _ = merge([box_d(.78, .30, .025, (0, 0, .36)), box_d(.76, .02, .30, (0, -.14, .20))]+[box_d(.03, .03, 1.0, (a*.38, b*.13, .5)) for a in (-1, 1) for b in (-1, 1)]); add('stl', v, f, M('doorr'), False, loc=(X-.10, -.50, 0)); aw = add('awn', [(X-.10+x, -.50+y, z+.012*math.sin(i*2.2)) for y, z in ((.18, 1.06), (-.05, 1.00), (-.34, .90)) for i, x in enumerate(np.linspace(-.48, .48, 17))], grid_faces(3, 17), M('r_saff')); D['ket'] = add('ket', *lathe_d([(.001, 0), (.052, 0), (.060, .02), (.056, .055), (.030, .072), (.032, .078), (.008, .086), (.001, .10)], 28), M('steel'), loc=(X-.26, -.50, .392)); add('sto', *lathe_d([(.055, 0), (.06, .015), (.04, .018), (.001, .018)], 20), M('iron'), loc=(X-.26, -.50, .374)); [add('gl', *lathe_d([(.001, 0), (.013, 0), (.017, .038), (.015, .038), (.012, .004), (.001, .004)], 14), M('cupw'), loc=(X+.06+.045*(i % 5), -.56+.05*(i//5), .373)) for i in range(9)]; D['kst'] = Steam((X-.26, -.50, .48), 9, .45, .015, .09, .32, seed=5); D['lst'] = Bulbs((X-.48, -.82, .90), (X+.28, -.82, .90), .02, 5, .014); return D
def mats8():
    palette8(); bulb_mat(); f = flat; plaster('p_blue2', '#7f9ea3', old='#d9c7a0', peel=.60, wash=.15); plaster('p_terra2', '#b9705a', old='#d8b48a', peel=.62, wash=.15); f('woodx', '#6a4630', .5, .25, 3, .3); f('tpanel', '#a9b0a6', .5, .06, 3, .05); f('steel2', '#a7a6a2', .30, .08, 6, .05, metal=.85); cloth('berth', '#2d4a63', trans=0); cloth('curtain', '#7a4a3a', trans=.2); f('nleaf', '#1d2a2a', .9, .2, 5, .1); f('field', '#2a3140', .95, .2, .3, .1); f('stnc', '#4a4a50', .8, .1, 3, .1); glow('lampw', '#ffd9a0', 9); glow('lampo', '#ff9a40', 10); glow('lampb', '#ffe4bd', 13)
    m, n, l = surf._start('duskq'); tc = n.new('ShaderNodeTexCoord'); sp = n.new('ShaderNodeSeparateXYZ'); l.new(tc.outputs['Object'], sp.inputs[0]); z = surf._math(n, l, 'MULTIPLY_ADD', sp.outputs[2], 1/26, .06); c = surf._ramp(n, l, z, [(.0, '#b7705a'), (.10, '#a2708a'), (.30, '#54618f'), (.8, '#24386a')]); e = n.new('ShaderNodeEmission'); l.new(c, e.inputs[0]); e.inputs[1].default_value = .55; finish(m, e.outputs[0], False)
