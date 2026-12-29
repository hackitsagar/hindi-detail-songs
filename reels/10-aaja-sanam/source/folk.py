"""People of the miniature city: the couple (posable, expressive), residents, animals."""
from surf import *
from people import dynarm, ARMS
import people
TAU = 2*pi
def curve_face(q, dz): return [(q*.058+.034*c, .160-.030*abs(q*.058+.034*c)/.09, .286+dz*(1-c*c)-.005*q*c) for c in np.linspace(-1, 1, 7)]
class Face:
    """round clay head with bead eyes, lids, brows and a mouth that can smile; set(...) every frame"""
    def __init__(s, b, woman):
        s.w = woman; S = M('skinw' if woman else 'skinm'); p = s.h = empty((0, 0, 1.44 if woman else 1.47), parent=b); tube([(0, 0, -.11), (0, .008, .08)], .050 if woman else .056, S, 12, parent=p)
        V, F = ball_d((.143, .156, .178), 32, (0, .01, .2)); V = np.array(V); k = np.clip((.17-V[:, 2])/.16, 0, 1); V[:, 0] *= 1-.16*k**1.5; V[:, 1] += .012*k*(V[:, 1] > .06); add('skull', V, F, S, parent=p)
        for q in (-1, 1): ball((.022, .032, .044), S, (q*.143, 0, .19), 12, parent=p)
        nose = merge([ball_d((.019, .024, .022), 14, (0, .170, .178)), ball_d((.012, .020, .034), 12, (0, .160, .205))]); add('nose', nose[0], nose[1], S, parent=p); s.e = []; R_ = .0275 if woman else .0250
        for q in (-1, 1):
            e = empty((q*.057, .148, .236), (0, 0, -q*.30), parent=p); wh = ball((R_*1.18, R_*.70, R_*.98), M('eyew'), (0, 0, 0), 20, parent=e); ir = ball((R_*.80, R_*.36, R_*.86), M('iris' if woman else 'irism'), (0, R_*.40, 0), 18, parent=e); c1 = ball((.0042, .0020, .0050), M('catch'), (-.0070, R_*.78, .0060), 10, parent=e)
            ld = []
            for sg in (1, -1):
                v, f = ball_d((R_*1.27, R_*.93, R_*1.10), 22); v = np.asarray(v); f = [tuple(x) for x in f if min(v[list(x)][:, 2]) > -.001]; l_ = empty(parent=e); add('lid', v*np.array([1, 1, sg]), [x[::sg] for x in f], S, parent=l_)
                if sg > 0:
                    ps = [tube_d(np.array([(R_*1.26*math.sin(a), R_*.93*math.cos(a), 0) for a in np.linspace(-1.45, 1.45, 14)]), np.full(14, .0030 if woman else .0017), 6)]
                    if woman: ps += [tube_d(np.array([(R_*1.24*math.sin(a), R_*.86*math.cos(a), 0), (R_*1.72*math.sin(a+.10*q), R_*1.28*math.cos(a), .006)]), np.array([.0016, .0005]), 5) for a in np.linspace(-1.15, 1.15, 9)]
                    v, f, _ = merge(ps); add('lash', v, f, M('hair'), parent=l_)
                ld.append(l_)
            br = tube(curve_face(q, .007), [.0025, .0055, .0065, .0068, .0062, .0048, .0022] if q > 0 else [.0022, .0048, .0062, .0068, .0065, .0055, .0025], M('hair'), 6, parent=p); s.e.append((q, ir, c1, ld, br))
        s.mo = tube(s.lip(.5), .006, M('lipw' if woman else 'lipm'), 8, parent=p); s.mi = add('mouthin', *ball_d((.026, .010, .012), 14), M('mouth'), parent=p); s.R_ = R_
        if woman:
            ball((.0095, .005, .0095), M('sindoor'), (0, .160, .283), 12, parent=p); ball((.0050,)*3, M('goldj'), (.018, .180, .176), 8, parent=p)
            for q in (-1, 1): s_ = [(*ball_d(.010, 10, (0, 0, -.045)), ), lathe_d([(.004, -.055), (.020, -.090), (.022, -.096), (.004, -.096)], 14), *[ball_d(.0045, 6, (.017*math.cos(a), .017*math.sin(a), -.103)) for a in np.linspace(0, TAU, 8)[:-1]]]; v, f, _ = merge(s_); j = add('jhumka', v, f, M('goldj'), parent=p, loc=(q*.158, .005, .185)); s.__dict__.setdefault('jh', []).append(j)
    def lip(s, sm, op=0): return np.array([(.040*c*(1-.15*op), .160-.012*c*c, .112+.010*op+(.004+.020*sm)*(c*c-.55)) for c in np.linspace(-1, 1, 11)])
    def set(s, yaw=0, pitch=0, roll=0, blink=0, lx=0, lz=0, smile=.5, talk=0, brow=0, joy=0, T=0):
        s.h.rotation_euler = (pitch, roll, yaw); R_ = s.R_
        for q, ir, c1, (up, lo), br in s.e:
            ir.location = (lx*.008, R_*.40-abs(lx)*.002, lz*.007); c1.location = (-.0070+lx*.0065, R_*.78, .0060+lz*.005); o = 1-max(blink, .28*joy); up.rotation_euler = (lerp(-1.25, .60, o), 0, 0); lo.rotation_euler = (lerp(0, -.42, 1-.55*joy)-(.0), 0, 0); setv(br, tube_v(curve_face(q, .007+.004*joy)+np.array([0, 0, .010*brow]), [.0018, .0036, .0044, .0046, .0042, .0033, .0016], 6))
        L = s.lip(smile, talk); setv(s.mo, tube_v(L, np.array([.0018, .0035, .0050, .0060, .0066, .0068, .0066, .0060, .0050, .0035, .0018])*(1 if s.w else .85), 8)); s.mi.location = (0, .152, .108-.012*talk); s.mi.scale = (1-.15*talk, 1, .02+1.0*talk)
        for j in getattr(s, 'jh', []): j.rotation_euler = (.16*math.sin(T*5.1+j.location.x*9)-pitch, .12*math.sin(T*4.3)-roll, 0)
def seat(b, drop, hip, lean, tilt, twist):
    """turn the upper body about the hips (not about the feet), so waist and legs stay joined"""
    b.rotation_euler = (-lean, tilt, twist); h = Vector((0, .03, hip)); b.location = Vector((0, .03, hip+drop))-b.rotation_euler.to_matrix() @ h
def lap(b, drop, p):
    """a hand target given for an upright seated body -> the leaning body's own space"""
    m = b.rotation_euler.to_matrix(); return tuple(m.transposed() @ (Vector(p)+Vector((0, 0, drop))-b.location))
class Legs:
    """feet planted by inverse kinematics"""
    def __init__(s, r, m, shoe, R=.060): s.R = R; s.L = [(q, tube(spline([(0, 0, .7), (0, .02, .4), (0, 0, .1)], 14), R, m, 10, parent=r), ball((.056, .118, .044), shoe, (0, 0, 0), 14, parent=r)) for q in (-1, 1)]
    def set(s, ph, w, bob, st=.40, hip=.72):
        for q, leg, foot in s.L:
            p = (ph+(.5 if q > 0 else 0)) % 1
            if p < .5: fy, fz, tilt = st*(.5-2*p), 0, 0
            else: k = (p-.5)*2; e = k*k*(3-2*k); fy, fz, tilt = st*(-.5+e), .13*math.sin(pi*k), -.5*math.sin(TAU*k)*(1-k*.4)
            s.put(q, leg, foot, np.array([q*.085, fy*w, .05+fz*w-bob]), tilt*w, hip)
    def put(s, q, leg, foot, A, tilt=0, hip=.72, H=None, knee=(0, 1, .0)):
        H = np.array([q*.085, 0, hip]) if H is None else np.asarray(H, float); v = A-H; D = min(.672, np.linalg.norm(v)); b = math.sqrt(max(1e-4, .34**2-(D/2)**2)); u = v/np.linalg.norm(v); kn = np.array(knee, float); kn -= u*kn.dot(u); kn /= np.linalg.norm(kn); K_ = H+u*D/2+kn*b; setv(leg, tube_v(spline([H, K_, H+u*D], 14), np.linspace(1.25, .9, 14)*s.R, 10)); foot.location = A+np.array([0, .032, 0]); foot.rotation_euler = (tilt, 0, 0)
class Man:
    """ivory kurta, soft beige stole-less, simple combed hair"""
    def __init__(s, sc=.5):
        s.sc = sc; r = s.r = empty(scale=sc); K = M('kurta'); s.legs = Legs(r, M('paja'), M('shoe')); s.b = empty(parent=r)
        v, f = lathe_d([(.02, .43), (.250, .43), (.247, .47), (.232, .66), (.206, .88), (.198, 1.03), (.212, 1.20), (.190, 1.32), (.110, 1.395), (.072, 1.43), (.068, 1.46), (.055, 1.46)], 48, 1, .70, .040, 10); s.kv = np.array(v); s.k = add('kurta', v, f, K, parent=s.b); add('plk', *box_d(.034, .010, .26, (0, .148, 1.27)), M('kurta2'), False, s.b); v, f, _ = merge([ball_d((.007, .005, .007), 8, (0, .156, z)) for z in (1.36, 1.29, 1.22)]); add('btn', v, f, M('goldj'), parent=s.b)
        for q in (-1, 1): dynarm(s.b, q, (q*.26, .05, .80), K, M('skinm'), .86, .10); ball((.068, .062, .066), K, (q*.180, 0, 1.285), 14, parent=s.b)
        s.f = Face(s.b, False); p = s.f.h; H = M('hair'); R = random.Random(8); parts = [ball_d((.153, .158, .160), 26, (0, -.024, .246))]
        for i in range(170):
            a = R.uniform(0, TAU); z = R.uniform(-.35, 1); q = math.sqrt(1-z*z); d = np.array([q*math.cos(a), q*math.sin(a), z])
            if d[1] > .42 and d[2] < .50: continue
            c = np.array([0, -.024, .252])+d*np.array([.150, .155, .158]); sw = np.array([.9, -.35 if d[1] < .3 else .25, .05]); t = sw-d*sw.dot(d); t /= np.linalg.norm(t); L = R.uniform(.05, .085); parts.append(tube_d(spline([c-t*L*.6, c+d*.016, c+t*L-d*.004], 6), [.006, .016, .019, .017, .012, .003], 6))
        v, f, _ = merge(parts); add('hairm', v, f, H, parent=p)
    def pose(s, T, x, y, z, yaw, d, spd, hands=None, lean=0, arms_m=1, face={}, sit=None, twist=0, tilt=0):
        ph = d/s.sc/.80; w = min(1, spd/.5); bob = .022*w*math.cos(4*pi*ph); s.r.location = (x, y, z+(bob*s.sc if sit is None else 0)); s.r.rotation_euler = (0, 0, yaw); br = .006*math.sin(T*2.1)
        if sit is None: s.b.location = (0, 0, 0); s.b.rotation_euler = (-.05*w-lean, .018*w*math.sin(TAU*ph)+tilt, twist+.05*w*math.sin(TAU*ph)); s.legs.set(ph, w, bob)
        else:   # seated on a step: hips drop, knees forward, feet one step down
            seat(s.b, sit['drop'], .66, lean-br, tilt, twist)
            for q, leg, foot in s.legs.L: s.legs.put(q, leg, foot, np.array([q*.105, .46+.03*q, sit['foot']]), 0, H=(q*.095, .04, .70+sit['drop']), knee=(q*.10, .35, 1))
        V = s.kv.copy(); k = np.clip((.98-V[:, 2])/.55, 0, 1)
        if sit is None: V[:, 1] += k*(.045*w*np.sin(TAU*2*ph+V[:, 0]*8)-.03*w+.012*math.sin(T*1.6)*np.sin(V[:, 0]*12)); V[:, 0] *= 1+.05*k*w*np.sin(TAU*2*ph)
        else: k2 = np.clip((.80-V[:, 2])/.37, 0, 1); V[:, 1] += k2*(.34+.10*np.abs(V[:, 0])); V[:, 2] += k2*(.24-.55*np.abs(V[:, 0])); V[:, 0] *= 1+.12*k2
        if sit is not None:   # the spine curves: cloth over the hips stays with the legs, the chest follows the lean
            w_ = 1-np.clip((V[:, 2]-.70)/.48, 0, 1); w_ = w_*w_*(3-2*w_); c_, s_ = np.cos(tilt*w_), np.sin(tilt*w_); X, Z = V[:, 0].copy(), V[:, 2]-.66; V[:, 0] = c_*X-s_*Z; V[:, 2] = .66+s_*X+c_*Z
        V[:, :2] *= 1+.010*np.sin(T*2.1)*np.exp(-((V[:, 2:3]-1.2)/.12)**2); setv(s.k, V); sw = .22*w*math.sin(TAU*ph); hl, hr = (-.265, .05+sw, .80+.05*abs(sw)), (.265, .05-sw, .80+.05*abs(sw))
        if hands and sit is not None: hands = tuple(lap(s.b, sit['drop'], h) for h in hands)
        if hands: m = arms_m; hl = tuple(lerp(a, b, m) for a, b in zip(hl, hands[0] or hl)); hr = tuple(lerp(a, b, m) for a, b in zip(hr, hands[1] or hr))
        ARMS[s.b.name][0](hl); ARMS[s.b.name][1](hr); s.f.set(T=T, **face)
class Woman:
    """dusty-rose Banarasi sari with gold border and buti, teal blouse, long braid with gajra"""
    def __init__(s, sc=.47):
        s.sc = sc; r = s.r = empty(scale=sc); A, G, B = M('sari'), M('zari'), M('choli7'); s.legs = Legs(r, M('petti'), M('shoew'), .05); s.b = empty(parent=r); prof = [(.02, .015), (.262, .015), (.258, .10), (.246, .28), (.236, .50), (.226, .72), (.206, .88), (.170, .99), (.155, 1.06)]
        v, f = lathe_d(prof, 96, 1, .80, .055, 17); s.sv = np.array(v); s.sk = add('sari', v, f, A, parent=r); v, f = lathe_d([(.264, .020), (.271, .020), (.269, .085), (.262, .085)], 96, 1, .80, .055, 17); s.bv = np.array(v); s.bd = add('sbord', v, f, G, parent=r)
        v, f = lathe_d([(.1, .98), (.156, .98), (.164, 1.08), (.182, 1.21), (.168, 1.31), (.095, 1.385), (.052, 1.41)], 40, 1, .70); add('blouse', v, f, B, parent=s.b); pl = [tube_d(np.array([(-.02+.022*i, .172+.004*(i % 2), 1.0), (-.035+.028*i, .196, .55), (-.05+.034*i, .200, .06)]), np.array([.012, .017, .020]), 6) for i in range(5)]; v, f, _ = merge(pl); s.pv = np.array(v); s.pl = add('pleat', v, f, A, parent=r)
        for q in (-1, 1): dynarm(s.b, q, (q*.25, .06, .82), B, M('skinw'), .42, .08); ball((.066, .060, .064), B, (q*.176, 0, 1.285), 14, parent=s.b)
        v, f, _ = merge([tube_d(np.array([(.043*math.cos(a), .043*math.sin(a), .012*i) for a in np.linspace(0, TAU, 14)]), .0045, 5) for i in range(5)]); s.ban = [add('bangle', v, f, M(k), parent=s.b) for k in ('goldj', 'bangle')]
        nu, nv = s.nu, s.nv = 26, 11; mi = [1 if j in (0, nv-2) or i >= nu-4 else 0 for i in range(nu-1) for j in range(nv-1)]; s.pal = add('pallu', np.zeros((nu*nv, 3)), grid_faces(nu, nv), [A, G], parent=s.b, mi=mi); s.pal.modifiers.new('s', 'SOLIDIFY').thickness = .008
        v, f, _ = merge([tube_d(spline([(-.150, .10, 1.02), (-.02, .168, 1.12), (.09, .135, 1.27), (.135, .02, 1.345)], 14), .05, 8)]); v = np.array(v); add('drape', v, f, A, parent=s.b)
        s.f = Face(s.b, True); p = s.f.h; H = M('hair'); parts = [ball_d((.154, .163, .176), 28, (0, -.026, .236))]
        for sd in (-1, 1):
            for i in range(9): a = .10+i*.13; parts.append(tube_d(spline([(sd*.004, .118-.012*i, .372-.002*i), (sd*(.085+.004*i), .108-.030*i, .335), (sd*(.150), .035-.030*i, .235), (sd*.110, -.085-.008*i, .15)], 9), [.004, .010, .013, .014, .014, .013, .011, .008, .004], 6))
        v, f, _ = merge(parts); add('hairw', v, f, H, parent=p); ball((.072, .055, .070), H, (0, -.182, .200), 18, parent=p); s.br = add('braid', *tube_d(np.zeros((22, 3))+np.linspace(0, 1, 22)[:, None], .03, 10), H, parent=p); parts = []
        for i in range(22): a = pi*1.25*i/21-.62*pi*1.0; parts.append(xf(petal_ring(6, .024, .011, .010), (.088*math.sin(a), -.205+.012*(i % 2), .205+.082*math.cos(a)), (pi/2+.5, a, 0)))
        v, f, _ = merge(parts); add('gajra', v, f, M('jasmine'), parent=p)
    def pose(s, T, x, y, z, yaw, d, spd, hands=None, arms_m=1, lean=0, face={}, sit=None, twist=0, wind=.5, tilt=0):
        ph = d/s.sc/.72; w = min(1, spd/.5); bob = .016*w*math.cos(4*pi*ph); s.r.location = (x, y, z+(bob*s.sc if sit is None else 0)); s.r.rotation_euler = (0, 0, yaw); br = .006*math.sin(T*1.9+1); q_ = np.sin(TAU*ph)
        def flow(V):
            V = V.copy()
            if sit is None: k = np.clip((.95-V[:, 2])/.9, 0, 1); V[:, 1] += k*(.075*w*q_*np.sign(V[:, 0]+1e-6)*np.minimum(1, np.abs(V[:, 0])*8)*(V[:, 1] > 0)-.05*w*(V[:, 1] < 0)); V[:, 0] += .018*k*w*np.sin(TAU*ph+V[:, 2]*3); return V
            z = V[:, 2]; a = np.clip((.95-z)/.42, 0, 1); b = np.clip((.53-z)/.52, 0, 1); hip = .72+sit['drop']; Y = V[:, 1]*(1-.25*a)+.44*a+.08*b; Z = np.where(z > .95, z+sit['drop'], hip+.10-.10*a+.0*z-(hip-.02-sit['foot'])*b); Z = Z+np.where(z < .95, np.clip(V[:, 1], -.2, .2)*.62*(1-b), 0); V[:, 0] *= 1+.10*a; V[:, 1] = Y; V[:, 2] = Z; return V
        setv(s.sk, flow(s.sv)); setv(s.bd, flow(s.bv)); setv(s.pl, flow(s.pv))
        if sit is None: s.b.location = (0, 0, 0); s.b.rotation_euler = (-.04*w-lean, .025*w*q_+tilt, twist-.05*w*q_); s.legs.set(ph, w*.8, bob, .34)
        else:
            seat(s.b, sit['drop'], .92, lean-br, tilt, twist)
            for q, leg, foot in s.legs.L: s.legs.put(q, leg, foot, np.array([q*.08, .52, sit['foot']]), 0, H=(q*.08, .10, .66+sit['drop']), knee=(0, .35, 1))
        sw = .15*w*q_; hl, hr = (-.245, .06-sw, .83), (.245, .06+sw, .83)
        if hands: hl = tuple(lerp(a, b, arms_m) for a, b in zip(hl, hands[0] or hl)); hr = tuple(lerp(a, b, arms_m) for a, b in zip(hr, hands[1] or hr))
        for i, h in enumerate((hl, hr)):
            ARMS[s.b.name][i](h, .08); a = np.array([(-1, 1)[i]*.19, 0, 1.29]); u = np.array(h)-a; u /= np.linalg.norm(u); s.ban[i].location = tuple(np.array(h)-u*.10); s.ban[i].rotation_euler = Vector(u).to_track_quat('Z', 'Y').to_euler()
        U = np.linspace(0, 1, s.nu); V = []; wd = wind+.8*w; c0 = spline([(.09, .135, 1.285), (.140, .00, 1.352), (.150, -.13, 1.28), (.150, -.20, 1.02), (.150, -.23, .72), (.155, -.245, .44)], s.nu)
        for u, c in zip(U, c0):
            wdt = lerp(.045, .150, smooth(.15, .75, u)); k = smooth(.35, 1, u)
            for v_ in np.linspace(-1, 1, s.nv): V.append((c[0]-.03*u+v_*wdt+.05*wd*k*math.sin(T*2.3+u*4), c[1]-.02*math.sin(v_*8+u*2)*(1-.4*u)-k*wd*(.15+.05*math.sin(T*2.9-u*5+v_*1.2)), c[2]+.02*v_+k*wd*(.10+.05*math.sin(T*2.6-u*6))+(0 if sit is None else .30*k*0)))
        V = np.array(V)
        if sit is not None: V[:, 2] = np.maximum(V[:, 2], .50+.0*V[:, 0]); V[:, 1] -= .10*np.clip((.8-V[:, 2])/.3, 0, 1)
        setv(s.pal, V); k = np.linspace(0, 1, 22); L = .80 if sit is None else .62; P = np.stack([.05*np.sin(T*2.2+k*3)*k*(.4+w)+.03*k, -.205-.055*np.sin(k*pi)-.02*k-.05*w*k*(1+.4*np.sin(T*3+k*3)), .185-L*k], 1); rr = (.036*(1-.55*k)*(1+.16*np.abs(np.sin(k*pi*9)))); rr[-3:] = (.020, .024, .008); setv(s.br, tube_v(P, rr, 10)); s.f.set(T=T, **face)
class Resident:
    """background person: kind man/woman/elder; walks, or works with the hands"""
    def __init__(s, kind='man', top='r1', low='r2', seed=0, sc=.5, basket=None, turban=None, seated=False, bag=None):
        R = random.Random(seed); s.kind = kind; s.sc = sc*R.uniform(.95, 1.04); r = s.r = empty(scale=s.sc); s.ph = R.random(); s.seated = seated; b = s.b = empty((0, 0, -.42 if seated else 0), parent=r); S = M(R.choice(('skinm', 'skinw', 'skind'))); s.L = []
        if kind == 'woman' and not seated: v, f = lathe_d([(.02, .02), (.25, .02), (.235, .4), (.205, .85), (.16, 1.0)], 40, 1, .8, .05, 11); s.sk = add('rs', v, f, M(low), parent=r)
        elif not seated:
            for q in (-1, 1): p = empty((q*.085, 0, .72), parent=r); v, f, _ = merge([tube_d(np.array([(0, 0, 0), (0, .01, -.35), (0, 0, -.66)]), np.array([.10, .082, .055]), 9)]); add('rl', v, f, M(low), parent=p); ball((.052, .11, .04), M('shoe'), (0, .03, -.68), 10, parent=p); s.L.append((q, p))
        else: v, f = lathe_d([(.02, .0), (.36, .0), (.38, .08), (.30, .20), (.20, .34), (.17, .45)], 30, 1, .95, .05, 7); add('rs', v, f, M(low), parent=r)
        bot = (.60 if kind == 'man' and not seated else .92); v, f = lathe_d([(.02, bot), (.225 if bot < .8 else .17, bot), (.20, 1.0), (.212, 1.2), (.185, 1.33), (.09, 1.40), (.05, 1.42)], 30, 1, .70, .03, 8); add('rt', v, f, M(top), parent=b)
        for q in (-1, 1): dynarm(b, q, (q*.26, .05, .82), M(top), S, .55 if kind == 'man' else .4, .09); ball((.07, .062, .066), M(top), (q*.180, 0, 1.285), 10, parent=b)
        h = s.h = empty((0, 0, 1.47), parent=b); v, f, _ = merge([tube_d(np.array([(0, 0, -.1), (0, .01, .08)]), .053, 8), ball_d((.14, .152, .175), 18, (0, .01, .2)), ball_d((.02, .028, .026), 8, (0, .165, .18)), ball_d((.023, .03, .045), 8, (.142, 0, .19)), ball_d((.023, .03, .045), 8, (-.142, 0, .19))]); add('rh', v, f, S, parent=h); v, f, _ = merge([ball_d((.017, .012, .019), 8, (q*.055, .150, .232)) for q in (-1, 1)]+[tube_d(np.array(curve_face(q, .006)), .005, 5) for q in (-1, 1)]); add('re', v, f, M('hair'), parent=h)
        ball((.152, .158, .165), M('hairg' if kind == 'elder' else 'hair'), (0, -.028, .248), 18, parent=h)
        if kind == 'woman' or turban == 'veil': v, f = ball_d((.172, .180, .200), 22, (0, -.035, .225)); v = np.array(v); ff = [q for q in f if not (np.mean(v[list(q)][:, 1]) > .055 and np.mean(v[list(q)][:, 2]) < .36)]; add('veil', v, ff, M(top), parent=h); v, f = lathe_d([(.165, .10), (.19, -.05), (.21, -.18), (.20, -.30)], 26, 1.05, .85, .06, 6); add('veil2', np.array(v)+np.array([0, -.03, 0]), f[:-2], M(top), parent=h)
        elif turban: v, f, _ = merge([tube_d(np.array([(.150*math.cos(a), -.020+.158*math.sin(a), .305+.020*math.sin(a+i)) for a in np.linspace(0, TAU, 20)]), .034, 7) for i in range(3)]+[ball_d((.13, .135, .10), 14, (0, -.02, .33))]); add('turban', v, f, M(turban), parent=h)
        else: v, f, _ = merge([tube_d(spline([(-.15, .06, 1.38), (-.12, -.12, 1.40), (.12, -.12, 1.40), (.15, .06, 1.38), (.13, .17, 1.12), (.12, .19, .90)], 18), .032, 6)]); add('gam', v, f, M('gamcha'), parent=b)
        if basket: e = empty((0, .0, 1.93), parent=b); add('bask', *lathe_d([(.10, 0), (.20, .04), (.25, .11), (.24, .115), (.19, .05), (.02, .04)], 20), M('cane'), parent=e); R2 = np.random.default_rng(seed); v, f, _ = merge([ball_d((.048, .048, .036), 7, (x*math.cos(a), x*math.sin(a), .10+.05*(1-x/.2)+.0)) for x, a in zip(R2.uniform(0, .19, 40), R2.uniform(0, TAU, 40))]); add('bf', v, f, M(basket), parent=e)
        if bag: v, f, _ = merge([box_d(.24, .10, .26, (.29, .03, .60)), tube_d(np.array([(.22, .03, .72), (.29, .05, .84), (.36, .03, .72)]), .008, 5)]); add('bag', v, f, M(bag), False, b)
        s.bask = basket
    def pose(s, T, x, y, z, yaw, d=0, spd=0, hands=None, head=(0, 0), lean=0, twist=0):
        ph = d/s.sc/.78+s.ph; w = min(1, spd/.4); s.r.location = (x, y, z+.018*w*s.sc*math.cos(4*pi*ph)); s.r.rotation_euler = (0, 0, yaw); s.b.rotation_euler = (-.04*w-lean, .02*w*math.sin(TAU*ph), twist+.012*math.sin(T*1.3+s.ph*9))
        for q, p in s.L: p.rotation_euler[0] = .40*w*math.sin(TAU*ph+(pi if q > 0 else 0))
        if s.kind == 'woman' and not s.seated and hasattr(s, 'sk'): s.sk.rotation_euler = (.05*w*math.sin(TAU*ph*2), .045*w*math.sin(TAU*ph), 0)
        sw = .20*w*math.sin(TAU*ph)
        if hands is None: hands = ((-.27, .05+sw, .82), (.27, .05-sw, .82)) if not s.bask else ((-.24, .02, 1.95), (.27, .05-sw, .82))
        ARMS[s.b.name][0](hands[0]); ARMS[s.b.name][1](hands[1]); s.h.rotation_euler = (head[0], 0, head[1]+.06*math.sin(T*.8+s.ph*20))
def cow(loc, rot, sc=.5):
    """resting white cow of the lanes; returns root + head + tail setter"""
    r = empty(loc, (0, 0, rot), sc); C = M('cow'); v, f, _ = merge([ball_d((.30, .62, .30), 26, (0, 0, .34)), ball_d((.18, .22, .20), 16, (0, .30, .60)), ball_d((.25, .28, .26), 18, (0, -.42, .34)), tube_d(spline([(.22, .40, .10), (.30, .68, .08), (.12, .82, .06)], 9), np.linspace(.09, .05, 9), 8), tube_d(spline([(-.22, .40, .10), (-.30, .66, .08), (-.10, .74, .06)], 9), np.linspace(.09, .05, 9), 8), tube_d(spline([(.26, -.40, .16), (.42, -.10, .08), (.34, .08, .06)], 9), np.linspace(.13, .05, 9), 8)]); add('cow', v, f, C, parent=r)
    h = empty((0, .56, .58), parent=r); v, f, _ = merge([tube_d(spline([(0, -.12, -.12), (0, .08, .08), (0, .20, .20)], 8), np.linspace(.19, .12, 8), 12), ball_d((.105, .17, .115), 16, (0, .33, .22)), ball_d((.085, .10, .08), 14, (0, .46, .16)), *[xf(ball_d((.10, .025, .05), 10), (q*.16, .22, .25), (0, q*.3, q*.3)) for q in (-1, 1)]]); add('cowh', v, f, C, parent=h); v, f, _ = merge([tube_d(spline([(q*.06, .22, .32), (q*.13, .22, .42), (q*.10, .25, .52)], 8), np.linspace(.024, .007, 8), 7) for q in (-1, 1)]+[ball_d((.018, .016, .02), 8, (q*.088, .36, .26)) for q in (-1, 1)]+[ball_d((.05, .02, .025), 8, (0, .55, .16))]); add('cowd', v, f, M('dark7'), parent=h); g = [ball_d(.034, 7, (.21*math.cos(a), .02+.10*math.sin(a), -.02+.21*math.sin(a)-.02)) for a in np.linspace(0, TAU, 22)]; v, f, _ = merge(g); add('cowg', v, f, M('mari7'), parent=h); return r, h
