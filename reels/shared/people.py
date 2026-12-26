"""Posable dolls and cloth shared by reels. Materials emer/choli/ochre/maroon/ivory/dup are set by each reel."""
from kit import *
import kit
ARMS = {}
def dynarm(e, sd, hand, m, skin, sleeve=1, bend=.1):
    def shape(h, b=bend, drop=.05):
        a = np.array([sd*.19, 0, 1.29]); h = np.array(h, float); return spline([a, (a+h)/2+np.array([sd*b, -.03, -drop]), h], 14)
    n = max(int(14*sleeve), 4); P = shape(hand); R1 = np.linspace(.068, .05 if sleeve == 1 else .058, n); a = tube(P[:n], R1, m, 10, parent=e); f = tube(P[max(n-2, 0):], .036, skin, 8, parent=e); b = ball((.045, .05, .05), skin, tuple(hand), 12, parent=e)
    def st(h, b_=bend, drop=.05): P = shape(h, b_, drop); setv(a, tube_v(P[:n], R1, 10)); setv(f, tube_v(P[max(n-2, 0):], .036, 8)); b.location = tuple(h)
    ARMS.setdefault(e.name, []).append(st)
kit.arm = dynarm
class Cloth:
    def __init__(s, nu, nv, dots=True):
        s.nu, s.nv = nu, nv; F = grid_faces(nu, nv); mi = []
        for i in range(nu-1):
            for j in range(nv-1): mi.append(1 if j in (0, nv-2) or (dots and i % 6 == 2 and j % 5 == 2) else 0)
        s.o = add('cloth', np.zeros((nu*nv, 3)), F, [M('dup'), M('dupg')], mi=mi)
    def set(s, V): setv(s.o, np.asarray(V).reshape(-1, 3))
def dress(e, seated=False, wide=1):
    A, G = M('emer'), M('gold'); pr = [(.02, 0), (.40, 0), (.39, .1), (.34, .32), (.27, .6), (.19, .86), (.155, .97), (.15, 1.02)] if not seated else [(.02, 0), (.56*wide, 0), (.57*wide, .05), (.46*wide, .16), (.27, .3), (.17, .42), (.15, .47)]
    v, f = lathe_d(pr, 96, 1, .82, .07, 16); add('skirt', v, f, A, parent=e); r = pr[1][0]; v, f = lathe_d([(r*1.005, .012), (r*1.03, .012), (r*1.01, .085), (r*.98, .085)], 96, 1, .82, .07, 16); add('bd', v, f, G, parent=e)
class Girl:
    def __init__(s, loc, rot=0, sc=1, seated=False, wide=1, parent=None, strands=34):
        s.r = empty(loc, (0, 0, rot), sc, parent); dress(s.r, seated, wide); b = s.b = empty((0, 0, -.55 if seated else 0), parent=s.r); v, f = lathe_d([(.1, .98), (.152, .98), (.165, 1.1), (.182, 1.22), (.165, 1.32), (.09, 1.385), (.05, 1.4)], 36, 1, .68); add('bl', v, f, M('choli'), parent=b)
        for q in (-1, 1): dynarm(b, q, (q*.25, .1, .85), M('choli'), M('skin'), .42, .08)
        p = s.h = kit.head(b); H = M('hair'); ball((.012, .006, .012), M('red'), (0, .163, .262), 8, parent=p); ball((.157, .165, .182), H, (0, -.027, .232), 24, parent=p); R = random.Random(2); s.hs = []
        for i in range(strands):
            a = pi+.0+(R.uniform(-1, 1))*1.9+pi/2; x = .13*math.cos(a-pi/2-pi/2+pi/2); th = R.uniform(-1.45, 1.45); s.hs.append((.145*math.sin(th), -.03-.15*math.cos(th), R.uniform(.18, .33), R.uniform(.62, .98), R.random()*6.28, th))
        s.N = 14; V, F, _ = merge([tube_d(s.strand(h, 0, 0), s.rad(), 6) for h in s.hs]); s.ho = add('hair', V, F, H, parent=p); parts = []
        for i in range(5): parts.append(xf(petal_ring(6, .05, .022, .015), (.135, -.075+.035*i-.03, .30-.045*i), (0, pi/2, 0)))
        v, f, _ = merge(parts); add('fl', v, f, M('white'), parent=p)
    def rad(s): k = np.linspace(0, 1, s.N); return .030*(1-k**2.5)+.004
    def strand(s, h, t, wind):
        x, y, z, L, ph, th = h; k = np.linspace(0, 1, s.N); w = wind*k**1.6
        X = x*(1+.25*k)+w*(.50+.16*math.sin(ph))+.035*k*np.sin(t*2.0+ph+k*5); Y = y-.05*np.sin(k*pi)-.03*k-w*.18+.03*k*np.sin(t*1.7+ph*2+k*4); Z = z-L*k*(1-.33*abs(wind)*k)+.05*w*math.cos(ph*3)+.10*w*np.sin(t*1.9+ph+k*4); return np.stack([X, Y, Z], 1)
    def hair(s, t, wind): setv(s.ho, np.vstack([tube_v(s.strand(h, t, wind), s.rad(), 6) for h in s.hs]))
    def arms(s, l, r, b=.08): ARMS[s.b.name][0](l, b); ARMS[s.b.name][1](r, b)
class Boy:
    def __init__(s, loc, rot=0, sc=1, seated=False, parent=None, bag=False):
        s.r, s.l, s.h = him(loc, rot, sc, vest='maroon', kurta='ochre', legs=not seated, parent=parent, seed=12)
        if seated:
            for q in (-1, 1): tube(spline([(q*.09, -.02, .60), (q*.11, .22, .63), (q*.115, .37, .60), (q*.115, .40, .40), (q*.115, .39, .16)], 16), np.linspace(.095, .06, 16), M('ivory'), 10, parent=s.r); ball((.06, .125, .045), M('dark'), (q*.115, .43, .14), 14, parent=s.r)
        if bag: ball((.2, .13, .23), M('wall2'), (.02, -.24, 1.08), 18, parent=s.r); tube([(-.13, .14, 1.32), (-.17, -.08, 1.36), (-.12, -.2, 1.22)], .018, M('dark'), 6, parent=s.r); tube([(.13, .14, 1.32), (.17, -.08, 1.36), (.12, -.2, 1.22)], .018, M('dark'), 6, parent=s.r)
    def arms(s, l, r, b=.1): ARMS[s.r.name][0](l, b); ARMS[s.r.name][1](r, b)
    def walk(s, w, k=.36):
        for i, l in enumerate(s.l): l.rotation_euler[0] = k*math.sin(w+pi*i)
