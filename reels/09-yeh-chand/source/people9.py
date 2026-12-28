"""Her and him, and the one camera they pass between them."""
import cast
from cast import *
import face9
from face9 import Head9, mats9
cast.Head = Head9
def cloths9():
    f = flat; cloth('kur9', '#f0e6d0', trans=.10); cloth('dup9', '#c27480', trans=.34); f('dupe', '#e2c08a', .5, .18, 40, .4, metal=.35, bs=90); cloth('churi9', '#dccbb0', trans=.05); cloth('shirt9', '#efe4cb', trans=.12); knit('vest9', '#74754c', sc=76); cloth('char9', '#3f3d42', trans=0); f('jutti', '#a4543f', .5, .15, 12, .2); f('shoe9', '#4a3224', .45, .12, 8, .1); f('btn', '#d9ccb0', .4)
    m, n, l = surf._start('emb9'); tc = n.new('ShaderNodeTexCoord'); ob = tc.outputs['Object']; v = n.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = 34; v.inputs['Randomness'].default_value = .35; l.new(ob, v.inputs['Vector']); mt = surf._math; d = v.outputs['Distance']; pet = mt(n, l, 'LESS_THAN', d, .30); core = mt(n, l, 'LESS_THAN', d, .13); vine = n.new('ShaderNodeTexWave'); vine.inputs['Scale'].default_value = 9; vine.inputs['Distortion'].default_value = 9; vine.inputs['Detail'].default_value = 1; l.new(ob, vine.inputs['Vector']); vn = mt(n, l, 'GREATER_THAN', vine.outputs['Fac'], .90); c = surf._mix(n, l, vn, hexc('#efe4cc'), hexc('#5d7a5c')); c = surf._mix(n, l, pet, c, hexc('#b8505c')); c = surf._mix(n, l, core, c, hexc('#e0ae4e')); surf._pbr(m, n, l, c, mt(n, l, 'ADD', pet, vn), .8, .5, .006, sheen=.2)
def shell(d, x0, x1, z0, z1, m, nx=9, nz=14, off=.0045, shape=None):
    """a panel lying on the chest (front), following the torso"""
    pr = d.tv.reshape(-1, 3); z_ = np.unique(np.round(pr[:, 2], 4)); r_ = np.array([np.abs(pr[np.abs(pr[:, 2]-z) < 6e-4][:, 0]).max() for z in z_]); V = []
    for i in range(nz):
        z = z0+(z1-z0)*i/(nz-1)
        for j in range(nx):
            u = j/(nx-1); x = x0+(x1-x0)*u
            if shape: x = shape(u*2-1, i/(nz-1))
            r = np.interp(z, z_, r_); V.append((x, .74*r*math.sqrt(max(.02, 1-(x/r)**2))+off, z))
    o = add('panel', V, grid_faces(nz, nx), M(m), parent=d.c); o.modifiers.new('s', 'SOLIDIFY').thickness = .003; return o
class Strands:
    """hair that hangs from the head but keeps its lower ends with the body"""
    def __init__(s, h, m, items, seg=6): s.h = h; s.it = items; s.seg = seg; v, f, _ = merge([tube_d(P, R, seg) for P, R in items]); s.o = add('strands', v, f, M(m), parent=h)
    def set(s, fn): setv(s.o, np.concatenate([tube_v(fn(P), R, s.seg) for P, R in s.it]))
def hair_her(d):
    h = d.f.h; R = random.Random(12); parts = [ball_d((.1500, .1560, .1570), 40, (0, -.020, .247))]
    for sd in (-1, 1):          # combed from the centre parting, over the temples and ears, gathered behind
        n = 46
        for i in range(n):
            u = i/(n-1); y0 = .100-.190*u; z0 = .381+.028*math.sin(min(1, u*1.35)*pi/2); a = R.uniform(-.004, .004); drop = 1-u; P = [(sd*.002, y0, z0), (sd*(.058+.012*u), y0+.004*(1-u)-.012-.02*u, z0-.016+.008*u+a), (sd*(.126+.014*u), .068-.126*u, .322-.004*u+a), (sd*(.157-.018*u), -.036-.075*u, .268-.030*drop+a), (sd*(.112-.06*u), -.142-.028*u, .238+.02*u), (sd*.012, -.186, .238+.035*u-.016*drop)]; parts.append(tube_d(spline(P, 15), np.array([.0030, .0052, .0066, .0070, .0072, .0074, .0074, .0074, .0074, .0072, .0070, .0066, .0060, .0050, .0030])*(1+.12*R.random()), 6))
    v, f, _ = merge(parts); add('hairtop', v, f, M('hair9w'), parent=h)
    v, f, mi = merge([(*xf(ball_d((.030, .008, .014), 16), (0, -.197, .252)), 0)]+[(*ball_d(.0055, 8, (x, -.204, .252)), 0) for x in (-.018, 0, .018)]); add('clip', v, f, M('silver9'), parent=h)
    it = []
    for i in range(120):        # the length, falling behind the shoulders
        a = R.uniform(-1, 1); rr = R.uniform(.55, 1); x = .148*math.sin(a*1.35)*rr; y = -.020-.150*math.cos(a*1.35)*rr; L = R.uniform(.88, 1.06); wv = R.uniform(0, TAU); P = [(x*.92, y*.9+.0, .235), (x*1.02, y, .12), (x*1.02+.004*math.sin(wv), y-.012, .00), (x*.98+.010*math.sin(wv), y-.018, -.14*L), (x*.90+.016*math.sin(wv+1), y-.012, -.27*L), (x*.78+.012*math.sin(wv+2.2), y+.002, -.40*L)]; it.append((spline(P, 12), np.array([.0050, .0082, .0094, .0096, .0096, .0094, .0092, .0086, .0076, .0062, .0044, .0012])))
    d.fall = Strands(h, 'hair9w', it)
    d.lock = Strands(h, 'hair9w', [(np.linspace((0, 0, .3), (0, 0, .1), 14), np.array([.0014, .0026, .0033, .0036, .0037, .0036, .0034, .0031, .0028, .0024, .0019, .0014, .0009, .0003])*k) for k in (1, .8, .62, .5)])
    def hair(T, tuck=0, wind=0, wy=0, gust=0):
        """tuck 0 = strand across the cheek to the lip, 1 = behind the ear; wind = sideways push in chest x; wy = forward push"""
        Ri = np.array(h.rotation_euler.to_matrix()).T
        def fall(P):
            u = np.clip((.20-P[:, 2])/.55, 0, 1)[:, None]; Q = P*(1-u)+(P @ Ri.T)*u; b = np.array([.075*wind+.006*math.sin(T*1.4+P[0, 0]*30), .055*wy, .02*abs(wind)]); f_ = (.012*(abs(wind)+.15))*np.sin(T*5.2-u*5+P[0, 0]*40+P[0, 1]*25); q = Q+u**1.4*b; q[:, 0:1] += u*f_; return q
        d.fall.set(fall); k = tuck; st = [0]
        def lock(P):
            i = st[0]; st[0] += 1; o = (i-1.5)*.0032; fl = .007*wind+.004*math.sin(T*2.3+i*.4)*(1+2.5*gust)
            A_ = [(-.050+o, .128, .343), (-.088+o, .142-.004*i, .305), (-.112+o*1.4+fl*.6, .136, .245), (-.108+o*1.5+fl*1.6, .138, .180), (-.066+o*2+fl*3.2, .160, .118+o)]; B_ = [(-.050+o, .128, .343), (-.108+o, .104, .312), (-.150, .040+o, .272), (-.166, -.016+o, .222), (-.140+o, -.055, .150)]; G_ = [(-.050+o, .128, .343), (-.104+o, .138, .318), (-.150+o, .118, .285), (-.196+o*2+fl, .085, .255+.01*math.sin(T*4.1+i)), (-.236+o*3+fl*2, .040, .236+.018*math.sin(T*4.7+i*.7))]
            return spline(A3(A_)*(1-k)*(1-gust)+A3(B_)*k*(1-gust)+A3(G_)*gust, 14)
        d.lock.set(lock)
    d.hair = hair
def hair_him(d):
    h = d.f.h; R = random.Random(7); parts = [ball_d((.1490, .1540, .1560), 36, (0, -.022, .248))]; px = -.058; k = 0
    while k < 330:
        a = R.uniform(0, TAU); z = R.uniform(-.62, 1); q = math.sqrt(1-z*z); e = np.array([q*math.cos(a), q*math.sin(a), z]); c = np.array([0, -.022, .250])+e*np.array([.150, .155, .157])
        if c[1] > .074 and c[2] < .338+.012*(c[0] > 0): continue
        if c[1] > .020 and c[2] < .245: continue
        if c[2] < .150 or (c[1] > -.055 and c[2] < .222): continue
        top = e[2] > .42; right = c[0] > px; f_ = np.array([.95, -.50, .10]) if top and right else np.array([-.75, -.55, -.4]) if top else np.array([.18*np.sign(c[0]), -.62, -.75]); t = f_-e*f_.dot(e); t /= np.linalg.norm(t); L = R.uniform(.055, .085) if top else R.uniform(.035, .055); up = .020 if top and right and c[1] > .02 else .009 if top else .004; parts.append(tube_d(spline([c-t*L*.45-e*.004, c+e*up*.8, c+t*L*.55+e*up, c+t*L*1.05+e*.001], 7), np.array([.0030, .0078, .0096, .0098, .0086, .0060, .0014])*(1 if top else .82), 6)); k += 1
    for i in range(15): u = i/14; x0 = px+.018+.105*u; parts.append(tube_d(spline([(px+.004+.03*u, .098-.03*u, .372+.006*u), (x0*.7, .128-.020*u, .392-.010*u), (x0+.022, .134-.050*u, .378-.028*u), (x0+.052*(1-u*.4), .110-.085*u, .350-.045*u)], 9), np.array([.003, .0075, .0098, .0108, .0108, .0100, .0084, .0056, .0014]), 6))
    v, f, _ = merge(parts); add('hairm', v, f, M('hair9m'), parent=h); d.curl_ = Strands(h, 'hair9m', [(np.linspace((0, 0, .3), (0, 0, .1), 16), np.array([.0030, .0052, .0062, .0066, .0068, .0068, .0066, .0064, .0060, .0056, .0050, .0044, .0036, .0028, .0018, .0006])*k_) for k_ in (1, .85, .7)])
    def curl(T, up=1., w=0):
        i_ = [0]
        def fn(P):
            i = i_[0]; i_[0] += 1; o = (i-1)*.0065; b = A3((.012+o, .108-.004*i, .386)); q = []
            for t in np.linspace(0, 1, 16): an = 1.9-5.0*t*(.92+.05*i); r = .026*(1-.55*t); q.append(b+A3((.030*t+r*math.cos(an)*.9+.004*w*t, .012*t+.006*math.sin(an), .012+.040*math.sin(min(1, t*1.6)*pi/2)+r*math.sin(an)*.62-.030*max(0, t-.6)))-A3((r*0, 0, .010)))
            F = [b+A3((.090*t, -.012*t, .012*math.sin(pi*t)-.020*t*t)) for t in np.linspace(0, 1, 16)]; return A3(q)*up+A3(F)*(1-up)
        d.curl_.set(fn)
    d.curl = curl
class Dupatta:
    NU, NV = 74, 15
    def __init__(s, d): s.d = d; mi = [1 if j in (0, s.NV-2) or i in (0, 1, s.NU-3, s.NU-2) else 0 for i in range(s.NU-1) for j in range(s.NV-1)]; s.o = add('dupatta', np.zeros((s.NU*s.NV, 3)), grid_faces(s.NU, s.NV), [M('dup9'), M('dupe')], parent=d.c, mi=mi); s.o.modifiers.new('s', 'SOLIDIFY').thickness = .0045
    def set(s, T, grab=None, g=1., wind=(0, 0), len_=1., spread=0., one=False):
        """grab: world point the front loop is lifted to (upper edge); wind: push of the two tails in chest x, y"""
        d = s.d; sm = A3((0, .168, 1.185)); up = A3((0, .30, .95)); wd = .060
        if grab is not None: q0 = d.C.T @ (d.I(grab)-d.cloc)
        def tail(q, k): w = abs(wind[0])+abs(wind[1]); lf = min(1, w); L = len_*(.62 if q < 0 else .56); a = 1.25*lf; dn = A3((wind[0]*math.sin(a)*1.0+q*.03, wind[1]*math.sin(a)-.10, -math.cos(a))); return A3((q*.128, -.115, 1.235))+dn*L*k+A3((0, -.03*math.sin(k*pi), -.10*lf*k*k))
        K = [tail(-1, 1), tail(-1, .66), tail(-1, .33), A3((-.130, -.105, 1.262)), A3((-.118, -.010, 1.366)), A3((-.088, .098, 1.300)), sm, A3((.088, .098, 1.300)), A3((.118, -.010, 1.366)), A3((.130, -.105, 1.262)), tail(1, .33), tail(1, .66), tail(1, 1)]
        D_ = [A3((1, .1, .0))]*3+[A3((1, .0, .25)), A3((.90, .1, .30)), A3((.45, .25, .80)), up, A3((-.45, .25, .80)), A3((-.90, .1, .30)), A3((-1, .0, .25))]+[A3((-1, .1, .0))]*3; W_ = [.150, .125, .095, .070, .058, .058, wd, .058, .058, .070, .095, .125, .150]
        if grab is not None and g > 0:      # held wide between two hands, hanging from its upper edge
            for i, x in ((4, -.128), (5, -.092), (6, 0), (7, .092), (8, .128)):
                c_ = q0+A3((x, -.055*(abs(x)/.092)**2 if abs(x) < .1 else -.115, -.074-(.09 if abs(x) > .1 else 0))); e_ = (g if abs(x) < .1 else .55*g)*(1 if not one or x < .05 else .12 if x > .1 else .22); K[i] = K[i]*(1-e_)+c_*e_; D_[i] = D_[i]*(1-e_)+A3((0, .10, 1))*e_; W_[i] = W_[i]*(1-e_)+.076*e_
        P = spline(K, s.NU); D = spline(D_, s.NU); D /= np.linalg.norm(D, axis=1)[:, None]; W = spline(np.array(W_)[:, None]*np.ones(3), s.NU)[:, 0]; Tn = np.gradient(P, axis=0); Tn /= np.linalg.norm(Tn, axis=1)[:, None]+1e-9; N = np.cross(Tn, D); N /= np.linalg.norm(N, axis=1)[:, None]+1e-9; u = np.linspace(0, 1, s.NU); e = np.clip(np.abs(u-.5)*2-.45, 0, 1)/.55; w = abs(wind[0])+abs(wind[1]); b = np.linspace(-1, 1, s.NV)
        fold = .0135*np.sin(b[None]*7.5+u[:, None]*5)*(1-.35*e[:, None])+.006*np.sin(b[None]*15+u[:, None]*9+1); fl = (.008+.040*w)*e[:, None]*np.sin(T*(3.0+2.5*w)-e[:, None]*5.5+b[None]*1.3); V = P[:, None]+D[:, None]*(b[None, :, None]*W[:, None, None])+N[:, None]*(fold+fl)[..., None]; r2 = V.reshape(-1, 3)
        # keep the cloth outside chest and back: follow the real torso profile
        if not hasattr(s, 'pz'): pr = d.tv; s.pz = np.unique(np.round(pr[:, 2], 4)); s.pr = np.array([np.abs(pr[np.abs(pr[:, 2]-z) < 6e-4][:, 0]).max() for z in s.pz])
        rx = np.interp(r2[:, 2], s.pz, s.pr)+.012; ry = .74*np.interp(r2[:, 2], s.pz, s.pr)+.014; m = r2[:, 2] < 1.40; k = np.hypot(r2[:, 0]/rx, r2[:, 1]/ry); f = np.where(m & (k < 1.0), (1.0+.10*np.clip(k, 0, 1))/1.1/np.maximum(k, .2)*1.02, 1); r2[:, 0] *= f; r2[:, 1] *= f; setv(s.o, r2)
class Skirt:
    """the lower half of the kurta: a loft along hip, knees and shins, so it sits and stands with her"""
    NU, NV = 30, 48
    def __init__(s, d, m='kur9', hem='emb9'): s.d = d; mi = [1 if i >= s.NU-4 else 0 for i in range(s.NU-1) for j in range(s.NV)]; s.o = add('kskirt', np.zeros((s.NU*s.NV, 3)), grid_faces(s.NU, s.NV, True), [M(m), M(hem)], parent=d.r, mi=mi); s.o.modifiers.new('s', 'SOLIDIFY').thickness = .008
    def set(s, T, sway=0, flare=1., hem=.62):
        d = s.d; hz = d.g['hip']; a, b = d.J; hj = (a[0]+b[0])/2; kn = (a[1]+b[1])/2; ft = (a[2]+b[2])/2; w = abs(a[1][0]-b[1][0])/2; bend = np.clip((kn[1]-hj[1])/.25, 0, 1); hm = kn+(ft-kn)*hem; dz = A3((0, .02, .0))
        K = [hj+A3((0, -.01*bend, .15)), hj+A3((0, -.012*bend, .06)), hj*.72+kn*.28+A3((0, 0, .012*bend)), hj*.40+kn*.60+A3((0, 0, .018*bend)), kn+A3((0, .016*bend, .004*bend)), kn*.55+hm*.45+A3((0, .030*bend, 0)), hm+A3((sway*.05, .030*bend, 0))]; Hx = [.176*d.wd_, .196*d.wd_, .196+w*.1, .176+w*.45, .150+w*.72, .168+w*.55+.012*flare, .190+w*.5+.035*flare]; Hy = [.134*d.wd_, .150*d.wd_, .128-.012*bend, .118-.020*bend, .108-.012*bend, .110+.01*flare, .122+.035*flare]
        P = spline(K, s.NU); X = spline(np.array(Hx)[:, None]*np.ones(3), s.NU)[:, 0]; Y = spline(np.array(Hy)[:, None]*np.ones(3), s.NU)[:, 0]; Tn = np.gradient(P, axis=0); Tn[:, 0] = 0; Tn /= np.linalg.norm(Tn, axis=1)[:, None]; N = np.stack([0*Tn[:, 0], -Tn[:, 2], Tn[:, 1]], 1); t = np.linspace(0, TAU, s.NV+1)[:-1]; u = np.linspace(0, 1, s.NU)[:, None]; pl = 1+(.016+.040*u)*u*np.sin(t[None]*11+u*1.4)+.010*u*np.sin(T*1.6+t[None]*3+u*4)
        V = P[:, None]+A3((1, 0, 0))*(X[:, None]*np.cos(t)[None]*pl)[..., None]+N[:, None]*(Y[:, None]*np.sin(t)[None]*pl)[..., None]; setv(s.o, V.reshape(-1, 3))
def her():
    d = Doll('adult', .47, 'kur9', 'churi9', 'skin9w', woman=True, hem=.10, hk=.90, aR=.86, wide=.90, hs=.98, shoe='jutti', cuff=.012); d.wd_ = .90; hair_her(d); d.dup = Dupatta(d); d.skirt = Skirt(d)
    for A in d.A: A['cu'].data.materials[0] = M('emb9')
    shell(d, -.032, .032, 1.10, 1.372, 'emb9', 9, 16); shell(d, -.0035, .0035, 1.12, 1.375, 'kur9', 3, 16, .0085)
    for i in range(4): ball((.0062, .0035, .0062), M('silver9'), (0, .158-.0085*i-.004*i*i, 1.16+.055*i), 10, parent=d.c)
    v, f, _ = merge([tube_d(np.array([(.071*math.cos(a), .004+.068*math.sin(a), 1.392+.004*math.sin(a)) for a in np.linspace(0, TAU, 28)]), .0095, 8)]); add('nk', v, f, M('emb9'), parent=d.c)
    def dress(T, grab=None, g=1., wind=(0, 0), tuck=0, gust=0, sway=0, spread=0, hw=None, one=False): d.dup.set(T, grab, g, wind, one=one); d.skirt.set(T, sway); d.hair(T, tuck, (hw or wind)[0], (hw or wind)[1], gust)
    d.dress = dress; return d
def him():
    d = Doll('adult', .49, 'vest9', 'char9', 'skin9m', hem=.06, hk=1.02, aR=.98, wide=.97, hs=.98, shoe='shoe9', sleeve=.62); d.wd_ = .97; d.roll = 1; hair_him(d)
    for A in d.A: A['sho'].data.materials[0] = M('shirt9'); A['sl'].data.materials[0] = M('shirt9')
    shell(d, 0, 0, 1.135, 1.385, 'shirt9', 11, 16, .0035, lambda u, v: u*(.004+.082*v)); P = [tube_d(np.array([(q*(.004+.086*v), .74*.0+[.160, .150, .132, .108, .072][i], 1.128+.262*v) for i, v in enumerate((0, .25, .5, .75, 1))]), .0085, 7) for q in (-1, 1)]; v, f, _ = merge(P); vv = np.array(v); 
    pr = d.tv; z_ = np.unique(np.round(pr[:, 2], 4)); r_ = np.array([np.abs(pr[np.abs(pr[:, 2]-z) < 6e-4][:, 0]).max() for z in z_])
    def onb(x, z, o=.005): r = np.interp(z, z_, r_); return (x, .74*r*math.sqrt(max(.02, 1-(x/r)**2))+o, z)
    v, f, _ = merge([tube_d(np.array([onb(q*(.002+.084*t), 1.128+.255*t) for t in np.linspace(0, 1, 12)]), .0090, 8) for q in (-1, 1)]); add('vneck', v, f, M('vest9'), parent=d.c)
    for q in (-1, 1):       # shirt collar, open at the throat
        V = []; 
        for i in range(12):
            a = pi/2+q*(-.30-2.75*i/11); c = np.array([.066*math.cos(a), .003+.064*math.sin(a), 1.412]); o = np.array([math.cos(a), math.sin(a), 0]); pt = max(0, 1-i/2.6)*.026
            for r, z in ((0, 0), (.007, .010), (.018, .004), (.030, -.018), (.036, -.036-pt)): V.append(tuple(c+o*r+A3((0, 0, z))))
        o = add('collar', V, grid_faces(12, 5), M('shirt9'), parent=d.c); o.modifiers.new('s', 'SOLIDIFY').thickness = .005
    [ball((.0055, .0030, .0055), M('btn'), onb(0, z, .0085), 10, parent=d.c) for z in (1.18, 1.25, 1.32)]
    return d
# ------------------------------------------------------------------ the camera. x = photographer's right, y = towards the subject, z = up
CW, CH_, CD = .100, .054, .027; EYE = A3((-.0345, -.0150, .0182)); REL = A3((.0275, .0005, .0345))
def camera():
    f = flat; f('sat9', '#cbc8c0', .30, .05, 9, .05, metal=.92, bs=120); f('peb9', '#17161a', .62, .15, 60, .9, bs=420); f('blk9', '#0d0d10', .25, .05, 5, 0, spec=.6); f('grv9', '#77746e', .4, .1, 20, .1, metal=.8); f('strap9', '#6b4128', .6, .15, 20, .3); f('gls9', '#05070d', .03, .1, 5, 0, spec=1.); f('coat9', '#5a3f86', .08, .1, 5, 0, spec=1.); f('win9', '#1a2430', .06, .1, 5, 0, spec=1.)
    e = empty(); hw, hd = CW/2, CD/2
    def slab(z0, z1, g=0, n=8, r=.0125):
        o = []; [o.extend([(sx*(hw-r+g)+(r)*math.cos(a0+pi/2*i/n), sy*(hd-r+g)+r*math.sin(a0+pi/2*i/n)) for i in range(n+1)]) for sx, sy, a0 in ((1, 1, 0), (-1, 1, pi/2), (-1, -1, pi), (1, -1, 1.5*pi))]; k = len(o); b = .0012; V = [(x*.985, y*.97, z0) for x, y in o]+[(x, y, z0+b) for x, y in o]+[(x, y, z1-b) for x, y in o]+[(x*.985, y*.97, z1) for x, y in o]; F = [(j*k+i, j*k+(i+1) % k, (j+1)*k+(i+1) % k, (j+1)*k+i) for j in range(3) for i in range(k)]+[tuple(range(k))[::-1], tuple(range(3*k, 4*k))]; return V, F
    def cyl(r, h, c, ax='z', k=0, seg=36): v, f_ = lathe_d([(.0001, 0), (r*.96, 0), (r, h*.08), (r, h*.92), (r*.96, h), (.0001, h)], seg, 1, 1, k, 18); v = np.array(v); v = v if ax == 'z' else np.stack([v[:, 0], v[:, 2], -v[:, 1]], 1); return v+A3(c), f_
    H2 = CH_/2; add('body', *slab(-H2+.0055, H2-.0135), M('peb9'), parent=e); vx = lambda V, c: (np.array(V)+A3(c)); top = [slab(H2-.0135, H2, .0006), slab(-H2, -H2+.0055, .0006), (vx(box_d(.054, CD*.80, .0052)[0], (-.0195, 0, H2+.0024)), box_d(1, 1, 1)[1])]; v, f_, _ = merge(top); o = add('plates', v, f_, M('sat9'), parent=e); o.modifiers.new('b', 'BEVEL').width = .0008
    v, f_, _ = merge([cyl(.0068, .0062, (.0100, .001, H2), k=.05), cyl(.0072, .0026, (.0275, .0005, H2)), cyl(.0036, .0050, (.0275, .0005, H2+.0006)), cyl(.0056, .0060, (-.0425, 0, H2-.001), k=.05), cyl(.0050, .0016, (.0410, 0, H2)), cyl(.0024, .0030, (-.013, .0, H2+.0050))]); add('dials', v, f_, M('sat9'), parent=e)
    lv = empty((.0275, .0005, H2+.0030), parent=e); v, f_, _ = merge([cyl(.0062, .0014, (0, 0, -.0008)), tube_d(np.array([(.003, -.004, 0), (.012, -.0105, .0002), (.020, -.0145, .0005)]), np.array([.0016, .0019, .0026]), 8)]); add('lever', v, f_, M('sat9'), parent=lv)
    # lens: silver barrel, knurled rings, black front glass
    ln = empty((-.0010, CD/2, -.0035), parent=e); prof = [(.0190, 0), (.0190, .0030), (.0172, .0035), (.0172, .0070), (.0186, .0074), (.0186, .0125), (.0170, .0130), (.0166, .0180), (.0174, .0184), (.0174, .0225), (.0160, .0232), (.0140, .0232)]; v, f_ = lathe_d(prof, 48); v = np.array(v); add('barrel', np.stack([v[:, 0], v[:, 2], -v[:, 1]], 1), f_, M('sat9'), parent=ln)
    K = [box_d(.0009, .0044, .0011, (0, 0, 0)) for _ in range(40)]; P = []
    for i in range(40): a = TAU*i/40; b = box_d(.0011, .0044, .0014); q = np.array(b[0]) @ roty(a).T; P.append((q+A3((.0188*math.sin(a), .0100, .0188*math.cos(a))), b[1]))
    v, f_, _ = merge(P); rg = add('knurl', v, f_, M('sat9'), parent=ln); v, f_ = lathe_d([(.0140, .0234), (.0128, .0205), (.0118, .0180)], 40); v = np.array(v); add('inner', np.stack([v[:, 0], v[:, 2], -v[:, 1]], 1), f_, M('blk9'), parent=ln); v, f_ = lathe_d([(.0119, .0176), (.0100, .0196), (.0070, .0212), (.0035, .0221), (.0001, .0224)], 40); v = np.array(v); add('glass', np.stack([v[:, 0], v[:, 2], -v[:, 1]], 1), f_, M('gls9'), parent=ln); ball((.0052, .0008, .0052), M('coat9'), (.0024, .0216, .0020), 16, parent=ln)
    # windows on the front, eyepiece behind
    fr = [box_d(.0150, .0020, .0100, (-.0345, CD/2+.0004, .0186)), box_d(.0120, .0018, .0088, (-.0145, CD/2+.0004, .0186)), box_d(.0060, .0018, .0056, (.0060, CD/2+.0004, .0186))]; v, f_, _ = merge(fr); add('frames', v, f_, M('sat9'), parent=e); v, f_, _ = merge([box_d(.0116, .0010, .0068, (-.0345, CD/2+.0014, .0186)), box_d(.0088, .0010, .0056, (-.0145, CD/2+.0013, .0186)), box_d(.0036, .0010, .0032, (.0060, CD/2+.0013, .0186))]); add('panes', v, f_, M('win9'), parent=e); v, f_, _ = merge([cyl(.0052, .0024, (-.0345, -CD/2-.0022, .0186), 'y')]); add('eyep', v, f_, M('sat9'), parent=e); v, f_, _ = merge([cyl(.0034, .0010, (-.0345, -CD/2-.0026, .0186), 'y')]); add('eyeg', v, f_, M('win9'), parent=e); add('bdoor', *box_d(.040, .0012, .020, (.004, -CD/2-.0002, -.006)), M('peb9'), parent=e)
    [tube(np.array([(q*(CW/2), 0, .012), (q*(CW/2+.0034), 0, .012)]), .0022, M('sat9'), 8, parent=e) for q in (-1, 1)]; st = add('strap9', np.zeros((24*8, 3)), grid_faces(24, 8, True), M('strap9'), parent=None); return dict(r=e, lever=lv, lens=ln, ring=rg, strap=st)
def strap_v(P): P = spline(P, 24); return tube_v(P, .0021, 8)
def hold(cam, R_, p, rel=1., press=0., T=0, left=True, sc=.5):
    """hands for a camera at p with axes R_ : right on body with index over the release, left under the lens. rel 0..1 index near button; press 1 = down"""
    f, n = R_ @ A3((-.10, .92, .22)), R_ @ A3((1, .10, .06)); hr = H(A3(p)+R_ @ A3((.0385, .004, -.0060)), f, n, (.55, .74, .78, .82, .62), 'palm'); hl = H(A3(p)+R_ @ A3((-.0040, .0230, -.0240)), R_ @ A3((.42, .72, .20)), R_ @ A3((-.30, .10, -1)), (.62, .66, .70, .74, .55), 'palm'); return hr, (hl if left else None)
POLE = ((-.80, .10, -.62), (.80, .10, -.62))
def index_on(d, i, cam_p, R_, lift):
    """aim the index fingertip at the release; lift = height above the button in world units"""
    A = d.A[i]['h']; W, R = d.palms[i]; t = d.I(A3(cam_p)+R_ @ (REL+A3((0, -.0005, .0052*.5+lift)))) ; ry = rotz(-d.r.rotation_euler[2]); A.ix = (R.T @ (t-W))/d.hk; A.iu = R.T @ (ry @ (R_ @ A3((0, .25, 1)))); A.iu = A.iu/np.linalg.norm(A.iu); c = d.lastc[i]; setv(A.o, A.mesh(c)[0]); A.ix = None
