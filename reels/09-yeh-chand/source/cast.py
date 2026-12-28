"""The people of the New Year film. Same clay faces as the Banaras film, now with real elbows and chunky fingers.
All poses are given in world space; hands can be placed by wrist, palm or pinch point."""
from folk import *
import numpy as np
A3 = lambda v: np.asarray(v, float)
def nrm(v): v = A3(v); return v/(np.linalg.norm(v)+1e-9)
def rotx(a): c, s = math.cos(a), math.sin(a); return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
def roty(a): c, s = math.cos(a), math.sin(a); return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
def rotz(a): c, s = math.cos(a), math.sin(a); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
def frame(f, n):
    """hand axes in world: Y = fingers, Z = back of the hand"""
    y = nrm(f); z = A3(n)-y*A3(n).dot(y); z = nrm(z); return np.stack([np.cross(y, z), y, z], 1)
class H:
    """hand target. at: 'wrist' | 'palm' (inside of the closed hand) | 'span' (thumb tip and index tip, 'gap' apart: f = thumb->index, n = towards the wrist) | 'point' (index fingertip)"""
    def __init__(s, p, f=(0, 1, 0), n=(0, 0, 1), c=.35, at='palm', pole=None, gap=None): s.p, s.f, s.n, s.at, s.pole, s.gap = A3(p), nrm(f), nrm(n), at, pole, gap; s.c = np.full(5, float(c)) if np.isscalar(c) else A3(c)
    def off(s, d): return H(s.p+A3(d), s.f, s.n, s.c, s.at, s.pole, s.gap)
    def mix(a, b, t): return Mix(a, b, t)
    def solve(s, q, k):
        """wrist position, hand axes, finger curls (world); k = world size of one hand unit"""
        if s.at == 'span':
            g = s.gap/k; lo, hi = 0., 1.
            for _ in range(18):
                m = (lo+hi)/2; th, ix = tips(q, CUR(m)); lo, hi = (m, hi) if np.linalg.norm(ix-th) > g else (lo, m)
            c = CUR(lo); th, ix = tips(q, c); mid = (th+ix)/2; R0 = tri(ix-th, -mid); R = tri(s.f, s.n) @ R0.T; return s.p-R @ mid*k, R, c
        R = frame(s.f, s.n); o = tips(q, s.c)[1]+A3((0, .004, -.009)) if s.at == 'point' else OFF[s.at]*A3((q, 1, 1)); return s.p-R @ o*k, R, s.c
class Mix:
    def __init__(s, a, b, t): s.a, s.b, s.t = a, b, t; s.pole = a.pole if b.pole is None or (t < .5 and a.pole is not None) else b.pole
    def solve(s, q, k):
        a, b = s.a.solve(q, k), s.b.solve(q, k); t = s.t; return a[0]*(1-t)+b[0]*t, np.array(Matrix(a[1].tolist()).to_quaternion().slerp(Matrix(b[1].tolist()).to_quaternion(), t).to_matrix()), a[2]*(1-t)+b[2]*t
    def off(s, d): return Mix(s.a.off(d), s.b.off(d), s.t)
    def mix(a, b, t): return Mix(a, b, t)
def tri(a, b): x = nrm(a); y = nrm(A3(b)-x*A3(b).dot(x)); return np.stack([x, y, np.cross(x, y)], 1)
CUR = lambda m: np.array([.10+.85*m, .80+.16*m, .92+.06*m, .97+.03*m, .95*m])
def finger(q, i, a):
    """chain of points of finger i (0 index .. 3 little, 4 thumb) for curl a"""
    t = -q
    if i == 4: b = A3((t*.026, .022, -.008)); d1 = nrm(A3((t*.85, .55, -.15))*(1-a)+A3((t*.42, .62, -.78))*a); d2 = nrm(A3((t*.55, .85, -.15))*(1-a)+A3((t*.02, .82, -.62))*a); return [b, b+d1*.036, b+d1*.036+d2*.040]
    x, L = ((.029, .064), (.010, .071), (-.010, .066), (-.028, .052))[i]; p = A3((t*x, .082-.006*(i == 3)-.003*(i == 0), -.002)); ang = .10; pts = [p-A3((0, .02, 0)), p]
    for kk, l in ((.95, .42), (1.25, .33), (.9, .25)): ang += a*kk; p = p+A3((t*(.05*(1.5-i))*(1-a)*L*l, math.cos(ang)*L*l, -math.sin(ang)*L*l)); pts.append(p)
    return pts
def tips(q, c): return finger(q, 4, c[4])[-1], finger(q, 0, c[0])[-1]
OPEN, RELAX, FIST, GRIP = .08, .35, .95, .62
PINCH = (.50, .56, .74, .84, .80); CALIPER = (.38, .92, .97, 1.0, .30); CLOSED2 = (.60, .92, .97, 1.0, .88); POINT = (.05, .92, .97, 1., .8)
OFF = {'wrist': A3((0, 0, 0)), 'palm': A3((0, .070, -.040))}
def KF(T, ks):
    """eased keys: [(t, number | tuple | H), ...]"""
    if T <= ks[0][0]: return ks[0][1]
    for (a, u), (b, v) in zip(ks, ks[1:]):
        if T <= b:
            t = (T-a)/(b-a); t = t*t*(3-2*t)
            return u.mix(v, t) if isinstance(u, (H, Mix)) else (u+(v-u)*t if np.isscalar(u) else tuple(A3(u)+(A3(v)-A3(u))*t))
    return ks[-1][1]
class Hand:
    def __init__(s, r, q, skin, k=1.):
        s.q, s.k = q, k; s.r = empty(parent=r); s.r.rotation_mode = 'QUATERNION'; v, f = s.mesh(np.full(5, .3)); s.o = add('hand', v, f, skin, parent=s.r)
    def mesh(s, c):
        t = -s.q; P = [ball_d((.043, .050, .025), 16, (0, .044, -.003)), ball_d((.020, .030, .020), 12, (t*.026, .034, -.012)), ball_d((.031, .034, .027), 12, (0, .004, 0))]
        for i in range(4):
            pts = finger(s.q, i, c[i])
            if i == 0 and getattr(s, 'ix', None) is not None:      # index fingertip placed exactly (shutter button); knuckle stays, joints arch between
                a, z = pts[1], s.ix; up = s.iu; L_ = np.linalg.norm(z-a); h_ = math.sqrt(max(1e-6, (.074/2)**2-(min(L_, .073)/2)**2)); pts = [pts[0], a, a+(z-a)*.36+up*(h_*1.05+.004), a+(z-a)*.74+up*(h_*.80+.004), z]
            P.append(tube_d(spline(pts, 9), [.0118, .0128, .0130, .0126, .0126, .0122, .0118, .0104, .0050], 8))
        P.append(tube_d(spline(finger(s.q, 4, c[4]), 8), [.0140, .0148, .0146, .0142, .0140, .0132, .0112, .0050], 8))
        v, f, _ = merge(P); return v*s.k, f
    def set(s, w, R, c):
        s.r.location = tuple(w); s.r.rotation_quaternion = Matrix(R.tolist()).to_quaternion(); setv(s.o, s.mesh(c)[0]); s.ix = None
class Head(Face):
    def __init__(s, b, woman, skin, z, hs=1., eye=1., lips=None):
        old = {k: MATS.get(k) for k in ('skinm', 'skinw')}; MATS['skinm'] = MATS['skinw'] = M(skin); super().__init__(b, woman); MATS.update(old); s.h.location = (0, 0, z+.045*hs); s.h.scale = (hs,)*3; s.hs = hs; s.w0 = 0
        old = min((o for o in s.h.children if o.type == 'MESH' and len(o.data.vertices) == 24), key=lambda o: min(v.co.z for v in o.data.vertices)); bpy.data.objects.remove(old); s.nk = add('neck', *tube_d(np.linspace((0, 0, -.11), (0, .008, .08), 12), .056, 12), M(skin), parent=s.h)      # replaces Face's rigid neck tube
        for q, ir, c1, ld, br in s.e: ir.parent.scale = (eye,)*3; [setattr(x, 'scale', (1.02, 1.10, 1.02)) for x in ld]
    def lip(s, sm, op=0):      # laid on the skull's own curve, so it stays on the face in profile
        L = Face.lip(s, sm, op); z = L[:, 2]; k = np.clip((.17-z)/.16, 0, 1); L[:, 1] = .010+.156*np.sqrt(np.clip(1-((z-.2)/.178)**2-(L[:, 0]/(.143*(1-.16*k**1.5)))**2, .05, 1))+.012*k+.0010; return L
    def set(s, wide=0, blink=0, joy=0, brow=0, bi=0, **k):
        wide += s.w0*(1-min(1, blink*1.5)); super().set(blink=blink, joy=joy, brow=brow, **k)
        Ri = np.array(s.h.rotation_euler.to_matrix()).T; setv(s.nk, tube_v(spline([Ri @ A3((0, 0, -.11)), Ri @ A3((0, 0, -.045)), A3((0, .004, .02)), A3((0, .008, .08))], 12), .050 if s.w else .056, 12))      # neck stays rooted in the collar when the head bows
        for q, ir, c1, (up, lo), br in s.e:
            if wide and blink < .3: up.rotation_euler = (up.rotation_euler[0]+.42*wide, 0, 0); lo.rotation_euler = (lo.rotation_euler[0]-.18*wide, 0, 0)
            if bi: br.rotation_euler = (0, bi*q*.5, 0); br.location = (0, 0, abs(bi)*.004-bi*.028)
            else: br.rotation_euler = (0, 0, 0); br.location = (0, 0, 0)
def tufts(p, n, seed, m, L=(.05, .085), top=.50, back=-.35, grow=1., bald=False, fringe=0):
    R = random.Random(seed); parts = [] if bald else [ball_d((.153, .158, .160), 26, (0, -.024, .246))]
    for i in range(n):
        a = R.uniform(0, TAU); z = R.uniform(back, 1); q = math.sqrt(1-z*z); d = np.array([q*math.cos(a), q*math.sin(a), z])
        if d[1] > .42 and d[2] < top: continue
        if bald and (z > .42 or d[1] > .30): continue
        c = np.array([0, -.024, .252])+d*np.array([.150, .155, .158])*(1 if not bald else .985); sw = np.array([.9, -.35 if d[1] < .3 else .25, .05]); t = sw-d*sw.dot(d); t /= np.linalg.norm(t); l = R.uniform(*L); parts.append(tube_d(spline([c-t*l*.6, c+d*.016*grow, c+t*l-d*.004+d*.012*(grow-1)], 6), [.006, .016, .019, .017, .012, .003], 6))
    for i in range(fringe): x = -.10+.20*i/max(1, fringe-1); parts.append(tube_d(spline([(x*.8, .080, .385), (x+.01, .148, .345), (x+.025+R.uniform(-.01, .01), .160, .300+R.uniform(-.012, .012))], 7), [.012, .019, .021, .019, .015, .010, .003], 6))
    v, f, _ = merge(parts); return add('hair8', v, f, M(m), parent=p)
def ladyhair(p, style, m='hair'):
    parts = [ball_d((.154, .163, .176), 28, (0, -.026, .236))]
    for sd in (-1, 1):
        for i in range(9): parts.append(tube_d(spline([(sd*.004, .118-.012*i, .372-.002*i), (sd*(.085+.004*i), .108-.030*i, .335), (sd*(.150), .035-.030*i, .235), (sd*.110, -.085-.008*i, .15)], 9), [.004, .010, .013, .014, .014, .013, .011, .008, .004], 6))
    if style == 'bun': parts += [ball_d((.078, .066, .076), 18, (0, -.196, .190))]+[tube_d(spline([(.06*math.cos(a), -.215-.02*math.sin(a*2), .19+.06*math.sin(a)), (.03*math.cos(a+1), -.262, .19+.03*math.sin(a+1)), (.05*math.cos(a+2.2), -.225, .19+.05*math.sin(a+2.2))], 7), .013, 6) for a in np.linspace(0, TAU, 8)[:-1]]
    v, f, _ = merge(parts); add('hairw', v, f, M(m), parent=p)
    if style == 'pony':
        parts = []; R = random.Random(4)
        for i in range(26): a = R.uniform(0, TAU); r = R.uniform(.2, 1)**.5; o = np.array([r*math.cos(a), r*math.sin(a)]); parts.append(tube_d(spline([(o[0]*.022, -.17+o[1]*.02, .235), (o[0]*.050, -.245+o[1]*.035, .17), (o[0]*.062, -.235+o[1]*.040, -.02), (o[0]*.035+.01, -.205+o[1]*.03, -.19-R.uniform(0, .05))], 10), [.010, .015, .017, .018, .018, .017, .015, .012, .008, .003], 6))
        parts.append(ball_d((.030, .026, .030), 12, (0, -.178, .230))); e = empty((0, 0, 0), parent=p); v, f, _ = merge(parts); add('pony', v, f, M(m), parent=e); return e
def knit(name, col, col2=None, sc=58):
    if name in MATS: return MATS[name]
    m, n, l = surf._start(name); tc = n.new('ShaderNodeTexCoord'); ob = tc.outputs['Object']; w = n.new('ShaderNodeTexWave'); w.bands_direction = 'Z'; w.inputs['Scale'].default_value = sc/4; w.inputs['Distortion'].default_value = 1.2; w.inputs['Detail'].default_value = 1; l.new(ob, w.inputs['Vector']); f = surf._noise(n, l, ob, 7, 4); b = hexc(col); c = surf._mix(n, l, f, tuple(x*.72 for x in b), b); c = surf._mix(n, l, surf._math(n, l, 'MULTIPLY', w.outputs['Fac'], .28), c, tuple(x*.55 for x in b)); 
    if col2: sp = n.new('ShaderNodeSeparateXYZ'); l.new(ob, sp.inputs[0]); k = surf._math(n, l, 'LESS_THAN', surf._math(n, l, 'PINGPONG', sp.outputs[2], .085), .018); c = surf._mix(n, l, k, c, col2)
    return surf._pbr(m, n, l, c, surf._math(n, l, 'ADD', w.outputs['Fac'], surf._math(n, l, 'MULTIPLY', surf._noise(n, l, ob, 90, 2), .5)), .92, .5, .012, sheen=.4)
import surf
GEO = dict(adult=dict(hip=.72, sh=1.29, sw=.185, neck=1.385, arm=.55, thigh=.34, r=(.215, .205, .212)), kid=dict(hip=.43, sh=.79, sw=.128, neck=.865, arm=.40, thigh=.195, r=(.165, .160, .158)), tot=dict(hip=.31, sh=.585, sw=.112, neck=.645, arm=.31, thigh=.14, r=(.150, .150, .140)))
class Doll:
    def __init__(s, geo='adult', sc=.5, top='r_blue', low='r_grey', skin='skinm', woman=False, hs=1., eye=1., shoe='shoe', sleeve=1., cuff=0., belly=0., hem=.10, hk=1., sari=None, wide=1., aR=1.):
        g = s.g = dict(GEO[geo]); s.sc = sc; r = s.r = empty(scale=sc); s.sari = sari; s.hk = hk; s.top = top; s.aR = aR*(1 if geo == 'adult' else .80 if geo == 'kid' else .72); g['sw'] *= wide; hz, sh, nk = g['hip'], g['sh'], g['neck']; a, b, c = [x*wide for x in g['r']]
        v, f = lathe_d([(.02, hz-hem), (a, hz-hem), (a*1.03, hz-hem+.035), (a*.99, hz+.04), (b, hz+(sh-hz)*.45), (c, sh-.08), (c*.90, sh+.02), (c*.52, nk-.02), (.066, nk+.012), (.062, nk+.035), (.05, nk+.035)], 44, 1, .74, .018, 9); v = np.array(v); k = np.exp(-((v[:, 2]-hz-.10)/.17)**2)*belly; v[:, 1] += k*np.clip(v[:, 1]/.12, -.15, 1)*.13; v[:, 0] *= 1+.25*k; s.tv = v; s.t = add('torso', v, f, M(top), parent=r); s.c = empty(parent=r); s.c.rotation_mode = 'XYZ'
        s.pelv = ball((a*.94, a*.74, .115 if geo == 'adult' else .085), M(low), (0, 0, hz-.06), 18, parent=r); s.L = []
        if sari: v, f = lathe_d([(.02, .012), (.275, .012), (.268, .10), (.252, .30), (.240, .52), (.232, .74), (.212, .86), (.180, .96)], 90, 1, .82, .05, 15); s.sv = np.array(v); s.sk = add('sari8', v, f, M(sari), parent=r); v, f = lathe_d([(.277, .014), (.284, .014), (.279, .075), (.272, .075)], 90, 1, .82, .05, 15); s.bv = np.array(v); s.bd = add('sbord8', v, f, M('zari'), parent=r)
        for q in (-1, 1): s.L.append((q, add('leg', *tube_d(np.linspace((0, 0, 1), (0, 0, 0), 16), .07, 10), M(low), parent=r), ball(((.056, .112, .046) if geo == 'adult' else (.050, .088, .042)), M(shoe), (0, 0, 0), 14, parent=r)))
        s.A = []; s.sleeve, s.cuff = sleeve, cuff; s.nS = max(5, int(18*sleeve))
        for q in (-1, 1): P = np.linspace((0, 0, 1), (0, 0, 0), 18); s.A.append(dict(q=q, sl=add('sleeve', *tube_d(P[:s.nS], .05, 12), M(top), parent=r), fo=add('fore', *tube_d(P[max(s.nS-2, 0):] if s.nS < 17 else P[-4:], .03, 9), M(skin), parent=r), sho=ball((.072*s.aR, .066*s.aR, .070*s.aR), M(top), (0, 0, 0), 28, parent=s.c), h=Hand(r, q, M(skin), hk), cu=add('cuff', *tube_d(P[:4], .04, 12), M(top), parent=r)))
        s.f = Head(s.c, woman, skin, nk, hs, eye); s.last = None; s.C = np.eye(3); s.palms = [None, None]
    def W(s, p): return A3(s.r.location)+s.sc*(rotz(s.r.rotation_euler[2]) @ A3(p))        # own space -> world
    def I(s, p): return rotz(-s.r.rotation_euler[2]) @ (A3(p)-A3(s.r.location))/s.sc
    def D(s, d): return rotz(-s.r.rotation_euler[2]) @ A3(d)
    def cw(s, p): return s.W(s.cloc+s.C @ A3(p))                                          # chest space -> world
    def pose(s, T, x, y, z, yaw, hands=(None, None), hip=(0, 0, 0), lean=0, tilt=0, twist=0, walk=(0, 0), feet=None, look=None, lk=1., face={}, stride=1., pole=((-.55, -.55, -.75), (.55, -.55, -.75)), knee=((-.12, 1, .15), (.12, 1, .15))):
        g = s.g; r = s.r; r.location = (x, y, z); r.rotation_euler = (0, 0, yaw); d, sp = walk; ll = g['thigh']*2; st = ll*.62*stride; ph = d/s.sc/(st*2); w = min(1, sp/.35); hz = g['hip']; bob = .022*w*math.cos(4*pi*ph)*(ll/.68); hp = A3(hip)+A3((0, 0, bob)); br = .005*math.sin(T*2.1+hz*9); lean = lean+.05*w+br
        s.C = rotz(twist+.06*w*math.sin(TAU*ph)) @ rotx(-lean) @ roty(tilt+.015*w*math.sin(TAU*ph)); piv = A3((0, 0, hz)); s.cloc = hp+piv-s.C @ piv; s.c.location = tuple(s.cloc); s.c.rotation_euler = Matrix(s.C.tolist()).to_euler('XYZ')
        V = s.tv; k = np.clip((V[:, 2]-hz+.04)/(.30*(g['sh']-hz)/.57), 0, 1); k = (k*k*(3-2*k))[:, None]; setv(s.t, (V+hp)*(1-k)+(V @ s.C.T+s.cloc)*k); s.pelv.location = tuple(hp+A3((0, 0, hz-.06))); s.J = []; s.hp = hp
        if s.sari:
            q_ = math.sin(TAU*ph)
            for o, v0 in ((s.sk, s.sv), (s.bd, s.bv)): v = v0.copy(); k = np.clip((.95-v[:, 2])/.9, 0, 1); v[:, 1] += k*(.06*w*q_*np.sign(v[:, 0]+1e-6)*np.minimum(1, np.abs(v[:, 0])*8)); v[:, 0] += .010*k*np.sin(T*1.7+v[:, 2]*4)+.015*k*w*np.sin(TAU*ph); v += hp*(1-k)[:, None]; setv(o, v)
        for i, (q, leg, foot) in enumerate(s.L):
            hj = hp+A3((q*.085*g['r'][0]/.215, 0, hz-.02)); tl = 0
            if feet is not None and feet[i] is not None: F = feet[i]; a = A3(F[:3]) if len(F) < 5 else s.I(F[:3]); tl = F[3] if len(F) > 3 else 0
            else:
                p = (ph+(.5 if q > 0 else 0)) % 1
                if p < .5: fy, fz = st*(.5-2*p), 0
                else: k = (p-.5)*2; e = k*k*(3-2*k); fy, fz, tl = st*(-.5+e), .12*math.sin(pi*k)*(ll/.68), -.5*math.sin(TAU*k)*(1-k*.4)*w
                a = A3((q*.085*g['r'][0]/.215, fy*w, .05+fz*w))
            v = a-hj; D = min(ll*.995, np.linalg.norm(v)); u = v/np.linalg.norm(v); b = math.sqrt(max(1e-4, g['thigh']**2-(D/2)**2)); kn = A3(knee[i]); kn = nrm(kn-u*kn.dot(u)); K_ = hj+u*D/2+kn*b; s.J.append((hj, K_, hj+u*D)); P = np.concatenate([np.linspace(hj, K_, 7)[:-1], np.linspace(K_, hj+u*D, 7)]); P = spline([P[0], P[3], P[5]*.6+P[6]*.4, P[7]*.6+P[6]*.4, P[9], P[12]], 16); rr = np.linspace(.088, .056, 16)*(g['r'][0]/.215)**.7; setv(leg, tube_v(P, rr, 10)); foot.location = tuple(hj+u*D+A3((0, .036*(ll/.68), -.004))); foot.rotation_euler = (tl, 0, 0)
        L2 = g['arm']/2
        for i, A in enumerate(s.A):
            q = A['q']; S0 = A3((q*g['sw'], 0, g['sh']-.005)); S = s.cloc+s.C @ S0; A['sho'].location = tuple(S0*A3((.97, 1, 1))); hh = hands[i]
            if hh is None:
                sw = .55*w*math.sin(TAU*ph)*(-q); W = s.cloc+s.C @ (S0+A3((q*.075, .03+g['arm']*.9*math.sin(sw), -g['arm']*.93*math.cos(sw)))); R = frame(s.C @ A3((q*.02, math.sin(sw+.25), -1)), s.C @ A3((q, .15, 0))); c = np.full(5, RELAX+.1); pl = (q*.4, -.9, -.2)
            else: Ww, Rw, c = hh.solve(q, s.sc*s.hk); W = s.I(Ww); R = rotz(-yaw) @ Rw; pl = pole[i] if hh.pole is None else hh.pole
            v = W-S; D = np.linalg.norm(v); st_ = max(1., D/(L2*2*.995)); s.reach = st_; st_ = min(st_, 1.12); D = min(D, 2*L2*st_*.995); u = nrm(v); W = S+u*D; l2 = L2*st_; b = math.sqrt(max(1e-5, l2*l2-(D/2)**2)); p = A3(pl); p = nrm(p-u*p.dot(u)); E = S+u*D/2+p*b
            P = spline([S, S*.35+E*.65, E*.88+(S+W)*.06, W*.65+E*.35, W], 18); aR = s.aR; n = s.nS; R1 = np.linspace(.070, .050 if s.sleeve >= 1 else .058, n)*aR
            if s.sleeve >= 1: R1[-1] *= 1.03
            if getattr(s, 'roll', 0): R1[-4:] = .066*aR; R1[-5] = .056*aR
            setv(A['sl'], tube_v(P[:n], R1, 12)); setv(A['fo'], tube_v(P[max(n-2, 0):] if n < 17 else P[-4:]+0, .036*aR*np.linspace(1.05, .88, 18-max(n-2, 0) if n < 17 else 4), 9)); y = R[:, 1]; cl = s.cuff
            a0 = W-nrm(P[-1]-P[-3])*.045*aR; setv(A['cu'], tube_v(np.array([a0, W, W+y*(.012+cl*.35), W+y*(.022+cl)]), np.array([.050, .055, .057, .052])*aR*(1+.25*(cl > 0)) if s.sleeve >= 1 else np.full(4, .002), 12)); A['h'].set(W, R, c); s.palms[i] = (W, R); s.lastc = getattr(s, 'lastc', {}); s.lastc[i] = c
        fc = dict(yaw=0, pitch=0, roll=0, lx=0, lz=0); fc.update(face)
        if look is not None:
            hw = s.cloc+s.C @ (A3(s.f.h.location)+A3((0, 0, .22*s.f.hs))); v = s.C.T @ (s.I(look)-hw); ya = math.atan2(-v[0], v[1]); pi_ = math.atan2(v[2], math.hypot(v[0], v[1])); y1, p1 = np.clip(ya, -1.05, 1.05)*.80*lk, np.clip(pi_, -.65, .55)*.75*lk; fc['yaw'] += y1; fc['pitch'] += p1; fc['lx'] += float(np.clip(-(ya-y1)*1.6, -1, 1)); fc['lz'] += float(np.clip((pi_-p1)*1.6, -1, 1))
        s.f.set(T=T, **fc)
    def grip(s, i, o='palm'):
        """world position and axes of a hand's holding point"""
        W, R = s.palms[i]; k = OFF[o].copy() if isinstance(o, str) else A3(o); k[0] *= (-1, 1)[i]; return s.W(W+R @ (k*s.hk)), rotz(s.r.rotation_euler[2]) @ R
    def hide(s, h): hidec(s.r, h)
_kids = {}
def hidec(e, h):
    h = bool(h); k = e.name
    if k not in _kids: _kids[k] = [[e, *e.children_recursive], None]
    if _kids[k][1] != h:
        for o in _kids[k][0]: o.hide_render = h
        _kids[k][1] = h
def put(o, p, R=None):
    o.location = tuple(p)
    if R is not None: o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Matrix(np.asarray(R).tolist()).to_quaternion()
def sun_patch(parent, loc, rot=(0, 0, 0), s=1.):
    """the small embroidered sun"""
    P = [xf(ball_d((.018, .018, .005), 14))]
    for i in range(10): a = TAU*i/10; P.append(tube_d(np.array([(.024*math.cos(a), .024*math.sin(a), .001), (.036*math.cos(a+.08), .036*math.sin(a+.08), .001)]), np.array([.0042, .0018]), 6))
    v, f, _ = merge(P); return add('sun', v, f, M('sunth'), parent=parent, loc=loc, rot=rot, scale=s)
class Scarf:
    """wound twice around the neck; one loose end that lags behind the body"""
    def __init__(s, d, m='scarf', L=.46, side=1):
        s.d, s.L, s.side = d, L, side; g = d.g; k = d.g['sw']/.185; z = g['neck']-.005; P = [tube_d(np.array([(k*(.098+.012*i)*math.cos(a), .010+k*(.088+.012*i)*math.sin(a)*(1.12 if math.sin(a) > 0 else 1), z+(.036-.040*i)*k-.020*math.sin(a)+.010*math.sin(a*2+i)) for a in np.linspace(0, TAU, 26)]), np.array([.036, .034, .038]*8+[.036, .036])*k, 9) for i in range(2)]; v, f, _ = merge(P); add('scarf', v, f, M(m), parent=d.c); s.nu, s.nv = 14, 7; s.o = add('scarfend', np.zeros((s.nu*s.nv, 3)), grid_faces(s.nu, s.nv), M(m), parent=d.c); s.o.modifiers.new('s', 'SOLIDIFY').thickness = .014; v, f, _ = merge([tube_d(np.array([(x, 0, 0), (x*1.05, .004, -.045)]), .0045, 5) for x in np.linspace(-.055, .055, 8)]); s.fr = add('fringe', v, f, M(m), parent=d.c)
    def set(s, T, sway=0, lift=0):
        k = s.d.g['sw']/.185; V = []; bz = s.d.g['neck']
        for i in range(s.nu):
            u = i/(s.nu-1); c = A3((s.side*(.060+.028*u)*k+(sway*.22+.010*math.sin(T*1.9+u*3))*u*u, (.105+.055*math.sin(min(1, u*2.2)*pi/2)+.03*lift*u+.008*math.sin(T*2.3-u*4)*u)*k, bz-.03*k-s.L*u*(1-.35*abs(sway)*u)+.10*lift*u*u))
            for j in range(s.nv): b = -1+2*j/(s.nv-1); V.append((c[0]+b*(.030+.028*min(1, u*3))*k, c[1]-.012*b*b+.007*math.sin(b*5+u*7), c[2]))
        setv(s.o, np.array(V)); s.fr.location = tuple(c); s.fr.rotation_euler = (0, -.6*sway, 0)
def palette8():
    f = flat; f('skink', '#c58a60', .55, .05, 5, .06, bs=60); f('skins', '#c98d62', .53, .05, 5, .06, bs=60); f('skind2', '#a56b45', .56, .06, 5, .08, bs=60); f('skino', '#b27a54', .60, .08, 7, .14, bs=50); f('skiny', '#bd8155', .55, .06, 5, .08, bs=60)
    knit('kn_boy', '#d9902f', '#7d2f2a'); knit('kn_sis', '#2f5d63'); knit('kn_dad', '#6f3a34'); knit('kn_gp', '#7c7a55'); knit('kn_yng', '#54606e'); knit('scarf', '#a32a2c', sc=40); knit('kn_ma', '#8a5a6a'); knit('kn_sell', '#4d6a55'); knit('kn_stu', '#7b4b6b'); knit('kn_unc', '#41506e'); knit('cap', '#7d2f2a', '#e2c79a', 50)
    cloth('denim', '#34435e', trans=0); cloth('khaki', '#8f7a58', trans=0); cloth('whitep', '#e8e0cf', trans=.05); cloth('charc', '#3b3a40', trans=0); cloth('canvas', '#c8b48c', trans=.05); cloth('sari_g', '#3f6d52', '#dfb45c', 26, .55, .12); cloth('sari_m', '#93406a', '#e3ae55', 26, .55, .12); cloth('bl_g', '#7d2f2a', trans=.03); cloth('bl_m', '#33557a', trans=.03); cloth('shawl', '#6b4a3c', trans=.05); cloth('shirt', '#c9d8e4', trans=.15); cloth('ribbon', '#b3222c', trans=.15); cloth('tcloth', '#e6d6b8', '#a8434a', 24, .55, .05)
    f('sunth', '#e39a1f', .6, .12, 30, .4); f('boondi', '#e08a18', .38, .20, 30, .25, spec=.5, trans=.12, bs=80); f('boondi2', '#c96f10', .5, .2, 30, .3, trans=.1); f('pista', '#7fa04a', .6, .1); f('enamel', '#2c6fc0', .18, .05, 5, 0, spec=.7); f('glassf', '#2b211d', .3, .05, 5, 0); f('white8', '#efe9de', .4, .04, 5, .1); f('cupw', '#e9dfcf', .3, .06, 5, .1, spec=.6); f('tea', '#8f4f22', .2, .1, 5, 0, spec=.6); f('plastic', '#23262b', .45, .1, 5, .1); f('suit', '#39607a', .45, .12, 6, .2); f('photo', '#efe6d2', .5, .05, 5, .1)
class Glasses:
    def __init__(s, h, r=.034):
        P = []
        for q in (-1, 1): P += [tube_d(np.array([(q*.057+r*math.cos(a), .186-.12*abs(q*.057+r*math.cos(a))**1.6*2.0, .236+r*.92*math.sin(a)) for a in np.linspace(0, TAU, 20)]), .0036, 6), tube_d(np.array([(q*(.057+r), .168, .240), (q*.146, .06, .235), (q*.150, -.02, .215)]), .0032, 5)]
        P.append(tube_d(np.array([(-.024, .186, .240), (0, .190, .246), (.024, .186, .240)]), .0034, 5)); v, f, _ = merge(P); add('spec', v, f, M('glassf'), parent=h)
def tache(h, m, w=.052, d=.016):
    P = [tube_d(spline([(0, .172, .142), (q*w*.5, .166, .144), (q*w, .146, .130)], 8), np.array([.6, 1, 1.05, 1, .85, .65, .4, .15])*d, 8) for q in (-1, 1)]; v, f, _ = merge(P); add('tache', v, f, M(m), parent=h)
# ------------------------------------------------------------------ the cast
def boy(): d = Doll('kid', .5, 'kn_boy', 'denim', 'skink', hs=.98, eye=1.26, cuff=.030, hk=.86, hem=.07, aR=1.15); d.f.w0 = .55; tufts(d.f.h, 190, 11, 'hair', (.05, .095), .52, -.30, 1.5, fringe=9); return d
def tot(): d = Doll('tot', .5, 'cap', 'charc', 'skink', hs=.88, eye=1.30, hk=.78, hem=.05, aR=1.1); d.f.w0 = .6; tufts(d.f.h, 130, 5, 'hair', (.04, .07), .55, -.2, 1.2, fringe=7); return d
def sister(top='kn_sis', scarf=True):
    d = Doll('adult', .47, top, 'denim', 'skins', woman=True, hem=.16, hk=.92, aR=.90, wide=.92, hs=.98); d.f.w0 = .25; d.pony = ladyhair(d.f.h, 'pony'); d.scarf = Scarf(d) if scarf else None; return d
def dad(): d = Doll('adult', .52, 'kn_dad', 'khaki', 'skind2', belly=1.0, wide=1.10, aR=1.12, hk=1.10, hem=.09); tufts(d.f.h, 150, 21, 'hair', (.05, .08), .60, -.25, .8); tache(d.f.h, 'hair', .060, .019); v, f, _ = merge([box_d(.10, .02, .11, (.09, .172, 1.10))]); return d
def grandpa():
    d = Doll('adult', .50, 'kn_gp', 'whitep', 'skino', wide=.92, aR=.90, hem=.12, hs=1.0); tufts(d.f.h, 260, 31, 'white8', (.035, .06), .5, -.45, .7, bald=True); tache(d.f.h, 'white8', .066, .021); Glasses(d.f.h)
    k = 26; V = []       # shawl over both shoulders
    for i in range(k):
        a = -2.35+4.7*i/(k-1)
        for j in range(10): u = j/9; rr = .105+.165*min(1, u*1.7)**.8; z = 1.375-.10*u-.52*max(0, u-.30)*(1.1+.25*math.cos(a)); V.append((rr*math.sin(a)*1.13*(1+.03*math.sin(a*9)*u), -rr*math.cos(a)*.86, z+.014*abs(math.sin(a))*min(1, u*3)+.012*math.sin(a*7)*u))
    o = add('shawl', V, grid_faces(k, 10), M('shawl'), parent=d.c); o.modifiers.new('s', 'SOLIDIFY').thickness = .016; return d
def seller(top='kn_sell', cap=True):
    d = Doll('adult', .50, top, 'charc', 'skino', wide=1.0, hem=.09); tufts(d.f.h, 120, 41, 'hairg', (.04, .07), .55, -.35, .7); tache(d.f.h, 'hairg', .050, .013); return d
def young(top='kn_yng'): d = Doll('adult', .51, top, 'charc', 'skiny', hem=.10, wide=.96, aR=.96); d.f.w0 = .2; tufts(d.f.h, 190, 8, 'hair', (.05, .09), .48, -.35, 1.1, fringe=0); return d
def mother(col='sari_g', bl='bl_g', hair='hair', sc=.47):
    d = Doll('adult', sc, bl, 'petti', 'skinw', woman=True, sleeve=.45, sari=col, hem=.02, hk=.94, aR=.92, wide=.98, hs=.98); ladyhair(d.f.h, 'bun', hair); ball((.0095, .005, .0095), M('sindoor'), (0, .160, .283), 12, parent=d.f.h)
    v, f, _ = merge([tube_d(spline([(-.165, .10, .92), (-.05, .172, 1.06), (.08, .150, 1.24), (.130, .03, 1.350), (.140, -.10, 1.30)], 16), np.linspace(.055, .075, 16), 8)]); v = np.array(v); v[:, 1] = np.where(v[:, 1] > .05, v[:, 1]*.90+.012, v[:, 1]); add('drape8', v, f, M(col), parent=d.c)
    nu, nv = 20, 9; V = [(.115+.02*math.sin(u*3)+b*(.055+.06*u), -.115-.075*u+.012*math.sin(b*6+u*3), 1.335-.78*u) for u in np.linspace(0, 1, nu) for b in np.linspace(-1, 1, nv)]; mi = [1 if j in (0, nv-2) or i >= nu-3 else 0 for i in range(nu-1) for j in range(nv-1)]; o = add('pallu8', V, grid_faces(nu, nv), [M(col), M('zari')], parent=d.c, mi=mi); o.modifiers.new('s', 'SOLIDIFY').thickness = .01; return d
