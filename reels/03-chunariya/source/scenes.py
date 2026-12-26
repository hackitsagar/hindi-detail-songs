"""Reel 03 - the dupatta: road, wave, canopy, water, sail. update(u, t)."""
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
GOLD = [(0, '#ffd391'), (.05, '#fbbd84'), (.15, '#ee9f7c'), (.34, '#bd8089'), (.75, '#7a6c92')]
DRY = [(0, '#c9bba4'), (.05, '#b3aa9c'), (.16, '#8b9296'), (.36, '#66757f'), (.75, '#46565f')]
def start(sky=GOLD, haze=dict(col='#f0b184', start=14, end=62, amt=.82), k=.85):
    ARMS.clear(); r = reset(sky, dict(haze), k); mat('ivory', '#d8cbb4', .9, .08, 8, .6, 90, sheen=.3); mat('ochre', '#c98f4a', .9, .12, 8, .6, 90, sheen=.3); mat('maroon', '#6e2f35', .9, .12, 8, .6, 90, sheen=.3); mat('emer', '#1f7a62', .75, .14, 6, .5, 80, sheen=.45); mat('choli', '#e0962f', .8, .1, 6, .5, 80, sheen=.4)
    mat('dup', '#dd3f7c', .6, .07, 3, .35, 60, sheen=.5, trans=.42, haze=False); mat('dupg', '#eab04a', .45, .1, 8, .25, 50, metal=.35, haze=False); mat('hill', '#a9924f', .95, .2, 1.4, .8, 18, col2='#7d7a43'); return r

# ---------- cloth ----------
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
def diya(loc, parent=None, s=1, lit=True):
    e = empty(loc, scale=s, parent=parent); v, f = lathe_d([(.02, 0), (.05, 0), (.11, .05), (.12, .07), (.1, .065), (.02, .04)], 16); add('dy', v, f, M('tile'), parent=e); fl = add('fl', *lathe_d([(.001, 0), (.022, .02), (.028, .05), (.016, .09), (.001, .14)], 10), glow('flame', '#ffb14e', 12), parent=e, loc=(0, 0, .055)); return e, fl
def takht(loc, parent=None):
    e = empty(loc, parent=parent); box((1.7, 1.15, .09), M('wood'), (0, 0, -.045), .02, parent=e); box((1.6, 1.05, .1), M('ivory'), (0, 0, .03), .045, parent=e); P = []
    for x in (-.75, .75):
        for y in (-.48, .48): P.append(xf(lathe_d([(.045, -.5), (.06, -.44), (.035, -.36), (.065, -.24), (.045, -.09)], 12), (x, y, 0)))
    v, f, _ = merge(P); add('lg', v, f, M('dark'), parent=e)
    for x in (-.55, .55): b = ball((.13, .3, .11), M('maroon'), (x*1.1, -.2, .17), 16, parent=e)
    return e
def terrain(gz, x0, x1, y0, y1, nx, ny, m): return add('ter', [(lerp(x0, x1, i/(nx-1)), lerp(y0, y1, j/(ny-1)), gz(lerp(x0, x1, i/(nx-1)), lerp(y0, y1, j/(ny-1)))) for j in range(ny) for i in range(nx)], grid_faces(ny, nx), M(m))
def sunlight(d, E=3.4, c='#ffbf7c'): s = light('SUN', (0, 0, 9), E, c, .1); s.rotation_euler = Vector(d).to_track_quat('-Z', 'Y').to_euler(); return s
def grass(gz, n, xr, yr, avoid, seed=1, h=.16, mats=('leaf',)):
    r = np.random.default_rng(seed); V = []; F = []
    for i in range(n):
        x, y = r.uniform(*xr), r.uniform(*yr)
        if avoid(x, y): continue
        z = gz(x, y); a = r.uniform(0, 6.28); b = r.uniform(-.06, .06, 2); hh = h*r.uniform(.5, 1.5); k = len(V); V += [(x-.012*math.cos(a), y-.012*math.sin(a), z-.02), (x+.012*math.cos(a), y+.012*math.sin(a), z-.02), (x+b[0], y+b[1], z+hh)]; F.append((k, k+1, k+2))
    add('grass', V, F, M(mats[0]))

# ---------- 1. The dupatta unrolls into a road ----------
def s1():
    cam, bg, cr = start(); sunlight((-3.4, -8, -3.3)); light('AREA', (-4, -5, 6), 320, '#ffd9b4', 5, tgt=(0, 0, 0)); R = random.Random(4)
    px = lambda y: 1.35*math.sin((y-.4)*.27)*smooth(.4, 6, y)-.5*smooth(8, 26, y); base = lambda y: -.52-.55*smooth(.9, 2.6, y)-2.6*smooth(2, 13, y)+1.5*smooth(26, 52, y)
    gz = lambda x, y: base(y)+(1-math.exp(-((x-px(y))/2.6)**2))*(.45*math.sin(x*.5+y*.21)+.35*math.sin(y*.33-x*.3)+.9*smooth(3, 14, abs(x-px(y))))*smooth(-1, 5, y); terrain(gz, -24, 24, -5, 60, 130, 170, 'hill')
    grass(gz, 9000, (-6, 6), (-1.5, 13), lambda x, y: abs(x-px(y)) < 1.0 or (abs(x) < 1 and abs(y) < .8), 2); fk = [flower_mesh(k, .3, R) for k in ('mari', 'rose', 'daisy', 'pink')]
    for i in range(240):
        y = R.uniform(.4, 17); x = px(y)+R.choice((-1, 1))*R.uniform(.95, 3.2); inst(R.choice(fk), loc=(x, y, gz(x, y)-.02), rot=(R.uniform(-.2, .2), R.uniform(-.2, .2), R.random()*6), scale=R.uniform(.7, 1.3))
    for x, y, s, r in ((-4.6, 12, 1.25, .4), (4.9, 14.5, 1.35, -.35), (-3.6, 19, 1.3, .3), (3.6, 21.5, 1.2, -.2), (-5.8, 26, 1.6, .3), (4.6, 30, 1.6, -.3), (-2.6, 35, 1.6, .1), (7.8, 24, 1.4, -.4)): house((x+px(y), y, gz(x+px(y), y)-.12), r, s, ('wall', 'wall2')[int(y) % 2])
    for i, (x, y, h) in enumerate(((-3.0, 4.4, 2.6), (3.7, 7.5, 3), (-6.2, 9, 3.4), (7, 11, 3.4), (-3.4, 15.5, 2.6), (2.9, 17.5, 2.6), (-8, 17, 4), (8.5, 19, 4), (-3.8, 29, 3), (2.5, 33, 3), (0.8, 41, 3.6), (-7, 36, 4))): tree((x+px(y), y, gz(x+px(y), y)-.1), h, (('leaf', 'mari'), ('leaf', 'leaf2'), ('pink', 'pink2'))[i % 3], i+3, 1000, .1)
    takht((0, 0, 0)); g = Girl((0, 0, .085), 0, 1, True); DY = []
    for i in range(26):
        y = 1.7+i*1.15; 
        for sd in (-1, 1): x = px(y)+sd*(.86+.012*y); DY.append((diya((x, y, gz(x, y)+.01), s=1.15+.05*y)[1], y))
    PL = [(light('POINT', (px(y), y, gz(px(y), y)+.5), 0, '#ffb35c', .3), y) for y in (3, 6.5, 11, 16, 22)]
    c = Cloth(230, 15); S = np.linspace(0, 31, 230); veil = Cloth(60, 44, False)
    def up(u, t):
        yf = .35+30.6*smooth(1.0, 5.2, t)**1.25; P = np.zeros((230, 15, 3)); r = .30
        for i, s in enumerate(S):
            wd = lerp(.50, .82, smooth(0, 1.2, s))*(1+.014*s); y = min(s, yf); x = px(y); z0 = gz(x, y)+.05 if y > .95 else lerp(.42, gz(px(.95), .95)+.05, smooth(.35, .95, y)); ext = 0; hz = 0
            if s > yf: th = min((s-yf)/r, 9.5); rr = r*(1-.055*th); ext = rr*math.sin(th); hz = r-rr*math.cos(th)
            for j in range(15): v = j/7-1; rp = (.025+.03*abs(v))*math.sin(s*3.1-t*3.0+v*2)*(1 if s < yf else 0); P[i, j] = (x+v*wd, y+ext, z0+hz+rp+.05*abs(v)**3+.02)
        c.set(P)
        k = .30+.70*smooth(.0, 1.25, t); V = np.zeros((60, 44, 3)); a = np.linspace(-1, 1, 60)[:, None]; b = np.linspace(-1, 1, 44)[None]; cy = -3.05
        V[..., 0] = a*(1.5+.4*k)-k*3.4*(1+.35*b); V[..., 1] = cy+.30*np.sin(a*6+t*5+b*3)+.14*np.sin(b*6-t*4+a*4)+k*.4; V[..., 2] = 1.15+b*1.6+k*(2.0+1.1*a)+.26*np.sin(a*5-t*4); veil.set(V); veil.o.hide_render = t > 1.6
        wind = .35+.55*smooth(.3, 1.6, t)+.16*math.sin(t*1.3)+.25*smooth(7.3, 7.9, t); g.hair(t, wind); g.h.rotation_euler = (.03*math.sin(t*.8), 0, -.22+.2*smooth(5, 6.2, t)); g.arms((-.34, .30, 1.02), (.36, .32, 1.03)); g.b.rotation_euler = (.012*math.sin(t*1.5), 0, 0)
        for f, y in DY: q = smooth(0, .3, t-5.2-.075*y); f.scale = (max(.001, q*(1+.12*math.sin(t*9+y*3))),)*3
        for l, y in PL: l.data.energy = 26*smooth(0, .5, t-5.2-.075*y)
        q = smooth(.4, 7.4, t); aim(cam, (lerp(.9, -.9, q), lerp(-4.7, -6.2, q), lerp(2.3, 4.1, q)), (lerp(.1, .25, q), 5, lerp(.35, -.55, q)), 38, lerp(4.8, 6.4, q), 2.8)
    return up

# ---------- 2. The road becomes a wave and carries him ----------
def s2():
    cam, bg, cr = start(); sunlight((-3.6, -8, -3.4)); light('AREA', (-4, -6, 6), 380, '#ffd9b4', 5, tgt=(0, 2, 0)); R = random.Random(5); px = lambda y: .9*math.sin(y*.24+.3)*(1-smooth(10, 17, y)); base = lambda y: 2.7*smooth(6, 17, y)+.10*math.sin(y*.5)
    gz = lambda x, y: base(y)*math.exp(-(x/9)**2*smooth(8, 20, y))+(1-math.exp(-((x-px(y))/2.2)**2))*(.35*math.sin(x*.6+y*.25)+.25*math.sin(y*.4-x*.3)+.35*smooth(3, 12, abs(x))); terrain(gz, -24, 24, -9, 60, 130, 150, 'hill'); grass(gz, 9000, (-5, 5), (-6, 12), lambda x, y: abs(x-px(y)) < .95, 3); fk = [flower_mesh(k, .3, R) for k in ('mari', 'rose', 'daisy', 'pink')]
    for i in range(240): y = R.uniform(-5, 15); x = px(y)+R.choice((-1, 1))*R.uniform(.95, 3.4); inst(R.choice(fk), loc=(x, y, gz(x, y)-.02), rot=(R.uniform(-.2, .2), R.uniform(-.2, .2), R.random()*6), scale=R.uniform(.7, 1.3))
    for x, y, s, r in ((-4.4, 6.5, 1.3, .35), (4.5, 8.5, 1.3, -.35), (-5.4, 14, 1.4, .3), (6.4, 17, 1.6, -.3)): house((x, y, gz(x, y)-.12), r, s, ('wall', 'wall2')[int(y) % 2])
    for i, (x, y, h) in enumerate(((-3.1, 2.2, 2.4), (3.4, 3.6, 2.7), (-6.5, 9.5, 3.5), (6.8, 12, 3.6), (-2.7, 11.5, 2.4), (-7, 20, 4), (9, 24, 4))): tree((x, y, gz(x, y)-.1), h, (('leaf', 'mari'), ('leaf', 'leaf2'), ('pink', 'pink2'))[i % 3], i+3, 1000, .1)
    gt = tree((1.5, 18.6, gz(1.5, 18.6)-.1), 4.2, ('mari', 'choli', 'leaf'), 9, 3200, .12); top = gz(0, 17); takht((0, 17, top+.5)); g = Girl((0, 17, top+.59), pi, 1.0, True); lp = ball((.09, .09, .13), glow('lamp', '#ffbf66', 12), (-1.05, 16.6, top+.5), 12); light('POINT', (-.4, 16, top+1.5), 60, '#ffb862', .3); tube([(-1.05, 16.6, top-.1), (-1.05, 16.6, top+.38)], .025, M('dark'), 8)
    for i in range(18):
        y = -3.5+i*1.05
        for sd in (-1, 1): x = px(y)+sd*.92; diya((x*1.0, y, gz(x, y)+.06), s=1.3)
    b = Boy((0, 0, 0), 0, 1, bag=True); c = Cloth(200, 15); S = np.linspace(-7, 16.6, 200)
    def up(u, t):
        yb = -2.4+.7*t+5.2*smooth(1.6, 4.65, t)*1.0; lift = .62*smooth(1.5, 2.5, t)
        def zc(y): return gz(px(y), y)+.17+lift*math.exp(-((y-yb+.1)/1.15)**2)+.09*math.sin(y*2.2+t*4.5)*(.35+lift)*(1-math.exp(-((y-yb)/.8)**2))
        P = np.array([[(px(y)+v*.72, y, zc(y)+.03*abs(v)*math.sin(y*5-t*4+v)+.06*abs(v)**3) for v in np.linspace(-1, 1, 15)] for y in S]); P[-6:, :, 2] = np.maximum(P[-6:, :, 2], np.linspace(zc(16), top+.62, 6)[:, None]); c.set(P)
        w = t*6.0; q = 1-.8*smooth(1.6, 2.4, t); b.r.location = (px(yb), yb, zc(yb)-.01+.02*abs(math.sin(w))*q); b.r.rotation_euler = (-.05+.07*smooth(1.6, 2.6, t), .03*math.sin(t*2), -.1); b.walk(w, .34*q); s_ = smooth(1.5, 2.7, t); b.arms((-.27-.20*s_, .05+.1*s_, .78+.28*s_+.02*math.sin(t*5)), (.27+.20*s_, .05+.1*s_, .78+.28*s_-.02*math.sin(t*5))); b.h.rotation_euler = (lerp(-.28, .10, s_), 0, 0)
        g.hair(t, -.7+.1*math.sin(t)); a = smooth(.1, 1.2, t); g.arms((lerp(-.3, -.5, a), .42, lerp(.95, 1.28, a)), (lerp(.3, .5, a), .42, lerp(.95, 1.28, a)))
        q = smooth(0, 4.65, t); aim(cam, (lerp(-.9, .35, q), yb-lerp(4.6, 5.6, q), zc(yb)*.5+lerp(1.75, 2.3, q)), (lerp(.05, .1, q), yb+5, zc(yb)*.45+lerp(1.9, 2.15, q)), 40, lerp(4.7, 5.7, q), 3.0)
    return up

# ---------- 3. Her open arms; the dupatta becomes shelter ----------
def s3():
    cam, bg, cr = start([(0, '#f9b884'), (.05, '#ee9f7d'), (.15, '#c98187'), (.34, '#84698f'), (.75, '#4d4b7a')], dict(col='#dd987f', start=10, end=46, amt=.85), .8); sunlight((3.6, -8, -2.9), 3.0, '#ffae72'); fil = light('AREA', (-2, -6, 4), 200, '#ffd2ac', 4, tgt=(0, 0, 1)); R = random.Random(6)
    gz = lambda x, y: -.03*(x*x+y*y)*.35-2.2*smooth(3, 14, math.hypot(x, y))+.05*math.sin(x*2+y); terrain(gz, -26, 26, -6, 50, 120, 120, 'hill'); grass(gz, 6500, (-4.5, 4.5), (-3, 5), lambda x, y: math.hypot(x, y) < .9 or y < -2, 4); fk = [flower_mesh(k, .3, R) for k in ('mari', 'rose', 'daisy', 'pink')]
    for i in range(190):
        a = R.random()*6.28; r = R.uniform(1.0, 4.2); x, y = r*math.cos(a), r*math.sin(a)
        if y < -1.5: continue
        inst(R.choice(fk), loc=(x, y, gz(x, y)-.02), rot=(R.uniform(-.2, .2), R.uniform(-.2, .2), a), scale=R.uniform(.7, 1.25))
    for x, y, h, i in ((-4.4, 5, 3.2, 1), (4.8, 6.5, 3.6, 2), (-7.5, 11, 4, 3), (8.5, 13, 4, 4)): tree((x, y, gz(x, y)-.1), h, (('mari', 'leaf'), ('leaf', 'leaf2'), ('pink', 'pink2'))[i % 3], i, 1400, .11)
    for x, y, s in ((-3.6, 15, 1.2), (2.6, 17, 1.2), (6.5, 20, 1.4), (-7.5, 21, 1.4), (-.8, 23, 1.3)): house((x, y, gz(x, y)-.2), .1*x/3, s)
    g = Girl((.55, 0, 0), pi/2, .95); b = Boy((-1.3, 0, 0), -pi/2, 1); c = Cloth(46, 46, True); DL = []
    for i in range(12): a = 2*pi*i/12+.26; DL.append(diya((1.45*math.cos(a), 1.2*math.sin(a), gz(1.4, 0)+.02), s=1.25)[1])
    HL = []; cv = light('POINT', (0, -.25, 2.25), 0, '#ffb96a', .25)
    for i in range(7): a = 2*pi*i/7; HL.append((ball((.055, .055, .075), glow('hl', '#ffbd62', 9), (0, 0, 0), 10), 1.05*math.cos(a), .85*math.sin(a)))
    A = np.linspace(-1, 1, 46)[:, None]*np.ones((1, 46)); B = np.linspace(-1, 1, 46)[None]*np.ones((46, 1))
    def up(u, t):
        q = smooth(0, 1.5, t); x = lerp(-1.35, -.14, q); b.r.location = (x, 0, 0); b.walk(t*6.5, .33*(1-smooth(1.2, 1.6, t))); h = smooth(1.0, 2.5, t); op = 1-h
        b.arms((-.27*(1-h)-.13*h, lerp(.05, .52, h), lerp(.78, 1.02, h)), (.27*(1-h)+.13*h, lerp(.05, .52, h), lerp(.78, 1.10, h)), .16); g.r.location = (lerp(.62, .20, h), .03, 0)
        g.arms((lerp(-.62, -.13, h), lerp(.22, .46, h), lerp(1.38, 1.30, h)), (lerp(.62, .13, h), lerp(.22, .46, h), lerp(1.38, 1.24, h)), .13); b.h.rotation_euler = (-.32*h, .15*h, .5*h); g.h.rotation_euler = (-.2*h, .12*h, .5*h); g.hair(t, .55+.12*math.sin(t*1.4))
        m = smooth(.7, 3.0, t); w = math.sin(pi*m)
        V0 = np.stack([1.02+.22*np.sin(A*3+t*2)*.5+.18*B*0+.35*(1-B)*.3+.10*np.sin(A*9+t*3), A*.98, .80+B*.72+.05*np.sin(A*6+t*2)], -1)
        rr = np.sqrt(A**2+B**2); V1 = np.stack([A*1.95+.06*np.sin(B*7+t), B*1.7+.06*np.sin(A*6+t*1.2), 2.72-.62*np.minimum(rr, 1.5)**2.2+.05*np.sin(A*8+t*1.8)*rr+.05*np.sin(B*9-t*1.5)*rr], -1); V = V0*(1-m)+V1*m; V[..., 2] += .9*w*(.5+.5*A); V[..., 0] += .5*w*B; c.set(V)
        k = smooth(2.7, 3.5, t); cv.data.energy = 60*k
        for i, (o, x_, y_) in enumerate(HL): q = smooth(2.5+.09*i, 2.9+.09*i, t); o.location = (x_, y_, lerp(2.4, 2.02, q)+.02*math.sin(t*1.3+i)); o.scale = (max(.001, q),)*3
        for i, f in enumerate(DL): f.scale = (1+.12*math.sin(t*9+i*2),)*3
        p = smooth(0, 5, t); an = lerp(.35, -.15, p); D_ = lerp(7.0, 7.8, p); aim(cam, (D_*math.sin(an), -D_*math.cos(an), lerp(1.35, 1.15, p)), (0, 0, lerp(1.5, 1.85, p)), 42, D_, 3.0)
    return up

# ---------- 4/5. The dry river ----------
def cracked():
    m = bpy.data.materials.new('crack'); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.clear(); tc = n.new('ShaderNodeTexCoord'); nz = n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.6; l.new(tc.outputs['Object'], nz.inputs['Vector']); mxv = n.new('ShaderNodeMix'); mxv.data_type = 'RGBA'; mxv.inputs[0].default_value = .22; l.new(tc.outputs['Object'], mxv.inputs[6]); l.new(nz.outputs['Color'], mxv.inputs[7])
    vo = n.new('ShaderNodeTexVoronoi'); vo.feature = 'DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value = 2.4; l.new(mxv.outputs[2], vo.inputs['Vector']); r = n.new('ShaderNodeValToRGB'); l.new(vo.outputs[0], r.inputs[0]); r.color_ramp.elements[0].position = .018; r.color_ramp.elements[0].color = (*hexc('#3a2d26'), 1); r.color_ramp.elements[1].position = .075; r.color_ramp.elements[1].color = (*hexc('#b79c7b'), 1)
    p = n.new('ShaderNodeBsdfPrincipled'); p.inputs['Roughness'].default_value = .95; l.new(r.outputs[0], p.inputs['Base Color']); mr = n.new('ShaderNodeMapRange'); l.new(vo.outputs[0], mr.inputs[0]); mr.inputs[2].default_value = .11; b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = 1; b.inputs['Distance'].default_value = .07; l.new(mr.outputs[0], b.inputs['Height']); l.new(b.outputs[0], p.inputs['Normal']); finish(m, p.outputs[0]); return m
def boat(loc=(0, 0, 0), rot=(0, 0, 0)):
    e = empty(loc, rot); V = []; ny, nv = 34, 15; Lh = 1.75
    for i in range(ny):
        k = -1+2*i/(ny-1); w = .66*(1-abs(k)**2.6)**.75+.015; top = .50+.34*abs(k)**2.6; bot = .02+.42*abs(k)**4
        for j in range(nv): a = -1+2*j/(nv-1); V.append((w*math.copysign(abs(math.sin(a*pi/2))**.72, a), k*Lh, bot+(top-bot)*abs(a)**2.6))
    h = add('hull', V, grid_faces(ny, nv), mat('hull', '#7f5236', .6, .3, 4, .5, 10, stretch=(6, .7, 6)), parent=e); s = h.modifiers.new('s', 'SOLIDIFY'); s.thickness = .045; s.offset = 1
    for sd in (-1, 1): tube([V[i*nv+(0 if sd < 0 else nv-1)] for i in range(ny)], .034, M('wood'), 8, parent=e)
    for y, w in ((-.95, 1.0), (.05, 1.28), (.98, 1.0)): box((w, .30, .05), M('wood'), (0, y, .33), .01, parent=e)
    return e
class Dry:
    def __init__(s, wet=False):
        R = random.Random(7); s.gz = gz = lambda x, y: .05*math.sin(x*1.1+y*.7)*math.sin(y*.9)+1.7*smooth(4.5, 11, abs(x)+.10*max(0, y-4)*0)+.02*math.sin(x*5)*math.sin(y*4); terrain(gz, -22, 22, -7, 60, 110, 150, 'crackm' if False else 'hill') if False else None
        nx, ny = 110, 150; add('bed', [(-22+44*i/(nx-1), -7+67*j/(ny-1), gz(-22+44*i/(nx-1), -7+67*j/(ny-1))) for j in range(ny) for i in range(nx)], grid_faces(ny, nx), cracked()); s.bt = boat((0, 0, -.03), (0, .10, .25)); s.b = Boy((0, .04, .355-.62*.95), 0, .95, True, s.bt)
        T = tree((-3.3, 5.2, gz(-3.3, 5.2)-.05), 4.2, ('leaf2',), 5, 1, .01); tree((4.1, 9.5, gz(4.1, 9.5)-.05), 3.6, ('leaf2',), 8, 1, .01)
        for i in range(60): x, y = R.uniform(-6, 6), R.uniform(-2, 16); ball((R.uniform(.05, .2), R.uniform(.05, .16), R.uniform(.04, .12)), M('stone'), (x, y, gz(x, y)), 10) if abs(x) > 1.4 or y > 3 else None
        for x, y, sc in ((-6.8, 14, 1.5), (7.2, 17, 1.6), (-8, 24, 1.8), (8.4, 28, 1.8)): house((x, y, gz(x, y)-.1), 0, sc, 'wall2', win='dim')
def s4():
    cam, bg, cr = start(DRY, dict(col='#b0a89b', start=8, end=42, amt=.88), .8); mat('dim', '#4c4a48', .6, .1, 4, 0); sunlight((3, -6, -6), 2.0, '#ffe6c6'); light('AREA', (-4, -5, 4), 130, '#c8d8e2', 4, tgt=(0, 0, .6)); d = Dry(); R = random.Random(2); d.b.arms((-.10, .40, .68), (.10, .40, .68), .14); c = Cloth(110, 13); S = np.linspace(0, 1, 110)
    P0 = spline([(7.5, -2.2, 1.7), (4.6, -1.9, .5), (2.9, -1.2, .16), (1.75, -.55, .14), (1.25, .35, .3), (.95, .65, .62), (.62, .55, .85)], 110)
    DU = [(ball(.012, mat('dust', '#cdb797', .9, .05, 3, 0, emit=.2), seg=6), R.uniform(-3, 3), R.uniform(-3, 5), R.uniform(.1, 2.4), R.random()*6) for _ in range(70)]
    def up(u, t):
        br = .010*math.sin(t*1.5); d.b.h.rotation_euler = (lerp(-.42, -.52, smooth(0, 4, t))+br+.30*smooth(7.2, 8.3, t), 0, .10*math.sin(t*.5)-.25*smooth(7.0, 8.2, t)); d.b.r.rotation_euler = (-.10+br, 0, 0)
        k = smooth(5.3, 8.2, t); V = []
        for i, s in enumerate(S): j = min(109, int(s*k*109)); p = P0[j]; fl = (1-smooth(.6, 1, s)*.6); V += [(p[0]+.03*math.sin(v*5), p[1]+v*.30*fl*(.35+.65*min(1, s*k*4+.3)), p[2]+.07*math.sin(s*k*16-t*3.2+v*1.5)+.05*math.sin(v*4+t*2)) for v in np.linspace(-1, 1, 13)]
        c.set(V); c.o.hide_render = k < .02
        for o, x, y, z, ph in DU: o.location = ((x+t*.28+3) % 6-3, y, z+.12*math.sin(t*.8+ph))
        q = smooth(0, 8.3, t); an = lerp(-.62, .42, q); D_ = lerp(7.2, 4.7, smooth(.1, .9, q)); aim(cam, (D_*math.sin(an), -D_*math.cos(an), lerp(2.0, 1.45, q)), (.0, .1, lerp(1.35, 1.32, q)), 42, D_, 2.8)
    return up
def water5():
    m = mat('riv', '#c98a78', .06, .12, 1.4, .30, 3.4, col2='#8f6d86'); nz = [x for x in m.node_tree.nodes if x.type == 'TEX_NOISE' and abs(x.inputs['Scale'].default_value-3.4) < .01][0]; nz.noise_dimensions = '4D'; return m, nz.inputs['W']
def s5():
    cam, bg, cr = start(DRY, dict(col='#b0a89b', start=8, end=42, amt=.88), .8); mat('dim', '#4c4a48', .6, .1, 4, 0); sn = sunlight((-3.2, -7, -3.4), .8, '#ffbf80'); ds = sunlight((3, -6, -6), 1.8, '#ffe6c6'); fl = light('AREA', (-3, -5, 4), 150, '#d6dce0', 4, tgt=(0, 0, .8)); d = Dry(); d.b.arms((-.10, .40, .68), (.12, .40, .68), .14); g = Girl((.98, .05, 0), pi/2-.25, .92); m, W_ = water5(); wt = add('w', [(-40, -8, 0), (40, -8, 0), (40, 70, 0), (-40, 70, 0)], [(0, 1, 2, 3)], m); c = Cloth(120, 15); S = np.linspace(0, 1, 120); a0 = [hexc(x[1]) for x in DRY]; a1 = [hexc(x[1]) for x in GOLD]; h0, h1 = hexc('#b0a89b'), hexc('#f0b184')
    P0 = spline([(1.1, -.10, 1.28), (1.28, -.22, .9), (1.42, -.42, .36), (1.25, -.95, .10), (.55, -1.5, .09), (-.6, -1.6, .09), (-1.7, -1.1, .09), (-2.4, .2, .09), (-2.6, 2.2, .09), (-1.8, 4.6, .09), (-.2, 7.4, .09), (1.2, 11, .09), (.6, 16, .09)], 120)
    def up(u, t):
        k = smooth(1.9, 3.5, t); W_.default_value = t*.5; wt.location[2] = lerp(-.12, .13, k)
        for e, x, y in zip(cr.elements, a0, a1): e.color = tuple(lerp(p, q, k*.9) for p, q in zip(x, y))+(1,)
        set_haze([lerp(p, q, k*.9) for p, q in zip(h0, h1)]); sn.data.energy = .8+2.6*k; ds.data.energy = 1.8*(1-k); fl.data.color = [lerp(p, q, k) for p, q in zip(hexc('#d6dce0'), hexc('#ffd6b0'))]
        d.b.h.rotation_euler = (lerp(-.34, .02, smooth(.4, 2.6, t)), 0, lerp(-.25, -.62, smooth(.3, 1.4, t))); d.bt.location[2] = -.03+.10*k; d.bt.rotation_euler = (.01*math.sin(t*2)*k, lerp(.10, .015, k), .25)
        a = smooth(.1, .9, t); g.arms((lerp(-.25, -.14, a), lerp(.1, .50, a), lerp(.85, 1.08, a)), (lerp(.25, .06, a), lerp(.1, .52, a), lerp(.85, .98, a)), .1); g.h.rotation_euler = (-.22, .10*a, .1); g.hair(t, .32+.1*math.sin(t*1.5)); ex = lerp(.38, 1, smooth(.6, 3.3, t)); V = []
        for s in S:
            p = P0[min(119, int(s*ex*119))]; far = s*ex; wd = lerp(.13, .62, smooth(.08, .45, far)); 
            for v in np.linspace(-1, 1, 15): V.append((p[0]+v*wd*(.25 if far > .12 else .5)*(1 if far < .6 else 3), p[1]+v*wd*(1 if far < .6 else .3), p[2]+.10*k*(far > .25)+.045*math.sin(far*34-t*5+v*2)*smooth(.15, .4, far)+.03))
        c.set(V); q = smooth(0, 3.6, t); an = lerp(.30, -.05, q); D_ = lerp(4.6, 6.2, smooth(.35, 1, q)); aim(cam, (.3+D_*math.sin(an), -D_*math.cos(an), lerp(1.5, 1.9, q)), (.3, .1, lerp(1.40, 1.5, q)), 42, D_, 3.0)
    return up

# ---------- 6. The dupatta is a sail ----------
def s6():
    cam, bg, cr = start([(0, '#ffdc9c'), (.05, '#ffc587'), (.15, '#f3a47c'), (.34, '#c4838b'), (.75, '#7d6e98')]); sn = sunlight((-2.2, -9, -2.9), 3.4); light('AREA', (-3, -6, 4), 260, '#ffd8b4', 5, tgt=(0, 0, 1)); m, W_ = water5(); add('w', [(-70, -20, .16), (70, -20, .16), (70, 110, .16), (-70, 110, .16)], [(0, 1, 2, 3)], m); ball((3.4, .2, 3.4), glow('sun', '#ffe2a2', 4.5), (6.5, 95, 9.5), 48); R = random.Random(9)
    for sd in (-1, 1):
        nx, ny = 60, 70; gz = lambda x, y: -.6+2.6*smooth(0, 9, x)+.35*math.sin(x*.7+y*.3)+.3*math.sin(y*.45); add('bank', [(sd*(6.2+.10*(4+70*j/(ny-1))+1.0*math.sin(j*.22)+20*i/(nx-1)), 4+70*j/(ny-1), gz(20*i/(nx-1), 70*j/(ny-1))) for j in range(ny) for i in range(nx)], grid_faces(ny, nx), M('hill'))
        for i in range(9): y = 8+i*6+R.uniform(-1, 1); x = 6.2+.10*y+1.0*math.sin((y-4)/70*69*.22)+R.uniform(2.6, 5); z = gz(x-6.2-.1*y, y-4); (house((sd*x, y, z-.1), -sd*.3, 1.5) if i % 2 == 0 else tree((sd*x, y, z-.1), R.uniform(2.6, 4), (('leaf', 'leaf2'), ('mari', 'leaf'), ('pink', 'pink2'))[i % 3], i, 900, .12))
    B = boat((0, 0, .03)); mast = tube([(0, 1.02, .3), (0, 1.02, 3.35)], .035, M('wood'), 10, parent=B); tube([(-1.02, 1.0, 3.02), (1.02, 1.0, 3.02)], .026, M('wood'), 8, parent=B); b = Boy((-.27, .03, .355-.62*.9), -.10, .9, True, B); g = Girl((.27, .06, .37), .10, .88, True, .62, B); c = Cloth(40, 31); c.o.parent = B
    A = np.linspace(-1, 1, 31)[None]*np.ones((40, 1)); Z = np.linspace(0, 1, 40)[:, None]*np.ones((1, 31)); st = Cloth(70, 11); st.o.parent = B; DY = []; lt = bpy.data.meshes.new('lot'); pr = [xf(petal_ring(9-2*i, .24-.05*i, .07, .06+.07*i, .02, .05, i*.4), (0, 0, 0)) for i in range(3)]; v, f, _ = merge(pr); lt.from_pydata([tuple(x) for x in v], [], f); lt.materials.append(M('pink2')); pd = bpy.data.meshes.new('pad'); a = np.linspace(.25, 6.03, 24); pd.from_pydata([(0, 0, 0)]+[(.32*math.cos(q), .32*math.sin(q), 0) for q in a], [], [(0, i, i+1) for i in range(1, 24)]); pd.materials.append(M('leaf2'))
    for i in range(46):
        x, y = R.uniform(-5.4, 5.4), R.uniform(-3.5, 24)
        if abs(x) < 1.5: x += 1.8*(1 if x > 0 else -1)
        if i % 2: DY.append((*diya((x, y, .17), s=1.35), y, R.random()*6, x))
        else: inst(pd, loc=(x, y, .175), rot=(0, 0, i), scale=R.uniform(.7, 1.3)); inst(lt, loc=(x+.1, y, .18), rot=(0, 0, i), scale=R.uniform(.7, 1.15)); inst(pd, loc=(x+.4, y+.2, .172), rot=(0, 0, i*2), scale=R.uniform(.6, 1))
    PL = [light('POINT', (x, y, .5), 6, '#ffb35c', .15) for x, y in ((-2.2, .5), (2.3, -.4), (1.8, 4.5))]
    def up(u, t):
        W_.default_value = 3+t*.32; bob = .025*math.sin(t*1.3); B.location = (.08*math.sin(t*.35), lerp(-.6, 1.2, u), .03+bob); B.rotation_euler = (.012*math.sin(t*1.1), .022*math.sin(t*.9), .05*math.sin(t*.3)); fil = lerp(.18, 1, smooth(-.3, 1.7, t))*(1+.08*math.sin(t*1.7))
        c.set(np.stack([A*(.98-.10*np.sin(Z*pi)), 1.06+fil*.62*np.sin(Z*pi)**.8*(1-A**2*.75)+.03*np.sin(A*8+t*4+Z*5), 3.0-1.62*Z-.05*np.cos(A*pi*3)*Z+.03*np.sin(A*6-t*3)*Z], -1))
        V = []
        for i, k in enumerate(np.linspace(0, 1, 70)):
            for v in np.linspace(-1, 1, 11): V.append((.98+1.5*k**1.2+.05*math.sin(k*9-t*3), 1.02-.7*k+.22*k*math.sin(k*7-t*2.6), 3.0-.35*k+.22*math.sin(k*8-t*2.9)*k+v*.15*(1-.45*k)+.25*k*math.sin(t*.8)))
        st.set(V); le = smooth(3.8, 6.2, t); b.arms((-.16, .34, .74), (lerp(.20, .62, le), lerp(.33, -.15, le), lerp(.76, 1.06, le)), .10); g.arms((lerp(-.2, -.34, le), .34, lerp(.98, 1.0, le)), (.18, .34, .98), .08); g.b.rotation_euler = (0, -.13*le, 0); g.h.rotation_euler = (.0, -.30*le, .22-.1*le); b.h.rotation_euler = (.04, .20*le, -.30+.15*le); g.hair(t, .42+.12*math.sin(t*1.2))
        for e, f, y, ph, x in DY: e.location[2] = .17+.012*math.sin(t*1.6+ph); e.location[0] = x+.08*math.sin(t*.3+ph); f.scale = (1+.12*math.sin(t*9+ph),)*3
        q = smooth(0, 9, t); D_ = lerp(5.0, 8.6, q); an = lerp(-.34, .10, q); aim(cam, (D_*math.sin(an), B.location[1]-D_*math.cos(an), lerp(1.75, 2.25, q)), (0, B.location[1]+.4, lerp(2.3, 2.75, q)), 42, D_, 3.2)
    return up
SCENES = [s1, s2, s3, s4, s5, s6]
