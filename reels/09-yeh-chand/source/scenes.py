"""उसकी नज़र से. T = seconds of the supplied song. Two people, one camera, three nearly-photographs."""
from stage9 import *
import stage9
S = smooth
CUTS = [('fin1', 0), ('ots1', 2.35), ('arc', 4.55), ('eyes', 4.98), ('veil', 6.70), ('ins1', 7.50), ('amus', 7.98), ('earn', 8.45), ('two', 9.35), ('gaze', 11.05), ('two2', 12.70), ('wide', 13.15), ('give', 15.05), ('lens', 17.15), ('fin2', 17.95), ('cheek', 21.60), ('plate', 22.55), ('relax', 23.55), ('fin3', 24.75), ('ins2', 25.35), ('tease', 25.85), ('back', 27.0), ('shift', 28.75), ('shoul', 31.15), ('bow', 35.65), ('hand', 38.10), ('foot', 39.15), ('ver', 39.85), ('table', 40.50), ('gust', 42.25), ('port', 44.85), ('fin4', 49.15), ('ins3', 55.50), ('fin5', 57.0), ('drop', 57.85), ('rev', 59.20), ('end', 60.75)]
def shot(T): return [n for n, t in CUTS if T >= t-1e-4][-1]
def bump(T, a, b, c, d): return S(a, b, T)*(1-S(c, d, T))
def bl(T, *ts): return max([0]+[1-abs(T-t)/.09 for t in ts if abs(T-t) < .09])
def axes(f, up=(0, 0, 1)): f = nrm(f); r = nrm(np.cross(f, A3(up))); return np.stack([r, f, np.cross(r, f)], 1)
def slerp(a, b, t): q = lambda m: Matrix(np.asarray(m).tolist()).to_quaternion(); return np.array(q(a).slerp(q(b), float(t)).to_matrix())
VZ = HZ; HV, SV = A3((-2.56, 1.38, VZ)), A3((-1.83, 1.38, VZ)); E_, W_ = -pi/2, pi/2      # he looks +x, she looks -x
def world():
    cam, _, _ = reset([(0, '#c9b8a4'), (1, '#8fa0b8')], dict(col='#b9a7a6', start=10, end=120, amt=.72), .8); palette(); palette8(); mats9(); cloths9(); sk = surf.sky(); G = build(); SH, LK, HB = G['sh'], G['lk'], G['hb']; A, B = her(), him(); C = camera()
    sd = nrm((-.30, 1, .19)); sun = light('SUN', (0, 0, 9), 4.2, '#ffb873', .03); sun.rotation_euler = Vector(-sd).to_track_quat('-Z', 'Y').to_euler(); LI = [light('AREA', (0, 0, 2), 0, '#ffffff', .6) for _ in range(3)]; lamp = light('POINT', tuple(HB['lp']+A3((0, 0, .03))), 1.6, '#ffae5c', .03)
    rig = empty(); [setattr(o, 'parent', rig) for o in (A.r, B.r, C['r'], C['strap'])]
    rope = add('rope', np.zeros((30*7, 3)), grid_faces(30, 7, True), M('rope9')); leaf = lotus_leaf(); up_ = {}
    tt = {}
    def sky_(k): sk([(p, tuple(np.array(hexc(a))*(1-k)+np.array(hexc(b))*k)) for p, a, b in ((0., '#f3c08a', '#e6a87c'), (.10, '#eabf9a', '#d6aa96'), (.24, '#b9b4bd', '#a3a4b8'), (.5, '#8aa3c0', '#7690b4'), (.9, '#5f7fa8', '#51709c'))], tuple(sd), hexc('#ffb469'), .9, 0, 0, .8)
    def L(i, loc, tgt, e, col='#ffe2c0', size=.8): o = LI[i]; o.location = tuple(loc); o.data.energy = e; o.data.color = hexc(col); o.data.size = size; o.rotation_euler = (Vector(tuple(tgt))-Vector(tuple(loc))).to_track_quat('-Z', 'Y').to_euler()
    # ------------------------------------------------ people
    ST = {}
    def put_(d, x, y, z, yaw): ST[d] = (A3((x, y, z)), yaw)
    def LW(d, p): o, yw = ST[d]; return o+d.sc*(rotz(yw) @ A3(p))
    def LD(d, v): return rotz(ST[d][1]) @ A3(v)
    def HL(d, p, f=(0, 1, 0), n=(0, 0, 1), c=.35, at='palm', pole=None): return H(LW(d, p), LD(d, f), LD(d, n), c, at, pole)
    def rest(d, q, y=.24, z=.515, x=.105): return HL(d, (q*x, y, z), (-q*.15, 1, -.30), (q*.15, .1, 1), .32)
    SEAT = dict(hip=(0, 0, -.315), feet=((-.085, .36, .05), (.085, .33, .05)), knee=((-.12, .4, 1), (.12, .4, 1)))
    def eye(d, v=(.056, .155, .232)): h = d.f.h; R = np.array(h.rotation_euler.to_matrix()); return d.cw(A3(h.location)+R @ (A3(v)*d.f.hs))
    def face_c(d): return eye(d, (0, .10, .19))
    cp = {}
    def setcam(p, R, lever=0, strap='hang', wr=None, sway=0):
        cp['p'], cp['R'] = A3(p), R; C['r'].location = tuple(p); C['r'].rotation_mode = 'QUATERNION'; C['r'].rotation_quaternion = Matrix(R.tolist()).to_quaternion(); C['lever'].rotation_euler = (0, 0, -lever); a = A3(p)+R @ A3((.0535, 0, .012)); dn = A3((sway, 0, -1)); ot = R @ A3((1, 0, 0))
        if strap == 'wrist' and wr is not None: w, Rw = wr; y = Rw[:, 1]; x = Rw[:, 0]; z = Rw[:, 2]; m = w-y*.012; P = [a, a*.6+(m+x*.021)*.4+ot*.006, m+x*.021+z*.004, m+z*.021, m-x*.021, m-z*.021, m+x*.018-z*.010, a*.5+(m+x*.02)*.5+ot*.004, a]
        elif strap == 'table': o = A3((a[0], a[1], p[2]-CH_/2+.002)); q = A3((ot[0], ot[1], 0)); s_ = A3((-ot[1], ot[0], 0)); lie = sway; P = [a, a+q*.012+dn*A3((0, 0, .012)), o+q*.030+s_*.012+A3((0, 0, .010*lie)), o+q*.066+s_*.022+A3((0, 0, .030*lie)), o+q*.092+s_*(-.004)+A3((0, 0, .044*lie)), o+q*.066-s_*.022+A3((0, 0, .030*lie)), o+q*.030-s_*.010+A3((0, 0, .010*lie)), a+q*.010+dn*A3((0, 0, .012)), a]
        else: s_ = R @ A3((0, 1, 0)); P = [a, a+dn*.020+ot*.006, a+dn*.055+ot*.010+s_*.010, a+dn*.090+ot*.006+s_*.012, a+dn*.102, a+dn*.090-ot*.004-s_*.010, a+dn*.055+ot*.004-s_*.010, a+dn*.020+ot*.004, a]
        setv(C['strap'], strap_v(P))
    def go(d, T, hands=(None, None), sit=True, lean=0, look=None, face={}, **k):
        o, yw = ST[d]; kw = dict(SEAT) if sit else dict(); kw.update(k); d.pose(T, *o, yw, hands=hands, lean=lean, look=look, face=face, **kw)
    def shoot(d, T, r=1., at=None, lift=.006, lower=(0, .27, .86), lowaim=(0, 1, -.12), lever=0, thumb=None, left=True, lh=None, sit=True, look=None, face={}, roll=0, strap='wrist', **k):
        """hold the camera: r 1 = at the eye, 0 = lowered; at = what the lens points to"""
        hd = tuple(rest(d, q) for q in (-1, 1)) if sit else (None, None); fc = dict(face); fc['smile'] = fc.get('smile', .3); go(d, T, hd, sit=sit, look=look if look is not None else at, face=fc, **k); e = eye(d); at_ = A3(at) if at is not None else e+LD(d, (0, 1, 0)); R1 = axes(at_-e); p1 = e+R1 @ A3((.0345, .026, -.0182)); R0 = axes(LD(d, lowaim)); p0 = LW(d, lower); u = r; p = p0*(1-u)+p1*u+LD(d, (0, .05*math.sin(pi*u), 0)); R = slerp(R0, R1, u) @ roty(roll); hr, hl = hold(C, R, p)
        if thumb is not None: hr.c = hr.c.copy(); hr.c[4] = thumb
        hr.pole, hl.pole = POLE[1], POLE[0]; go(d, T, (hl if left else lh, hr), sit=sit, look=look if look is not None else at, face=fc, **k); index_on(d, 1, p, R, lift); w, Rw = d.palms[1]; setcam(p, R, lever, strap, (d.W(w), rotz(ST[d][1]) @ Rw)); return p, R
    def dress(T, w=.12, grab=None, g=1., tuck=1, gust=0, sway=0, one=False):
        q = rotz(-ST[A][1]) @ A3((.80, -.55, 0))*w*(1+.22*math.sin(T*1.7)+.10*math.sin(T*4.1)); A.dress(T, grab, g, (q[0], q[1]), tuck, gust, sway, one=one)
    # ------------------------------------------------ camera
    dx = [0.]
    def K(loc, tgt, lens, focus=None, f=None, roll=0, r=False):
        o = A3((dx[0], 0, 0)) if r else 0; aim(cam, tuple(A3(loc)+o), tuple(A3(tgt)+o), lens, None if focus is None else float(np.linalg.norm(A3(focus)-A3(loc))), f, roll)
        if focus is None: cam.data.dof.use_dof = False
        tt['loc'], tt['tgt'] = A3(loc)+o, A3(tgt)+o
    def fill(at, e=4., side=-.5, h=.45, dist=1.1, amb=1.2, T=0, col='#ffe6cb', k=0, kc='#9db8d8'):
        """soft key from the lens side, amber light thrown up by the water, a little cool sky"""
        at = A3(at)+A3((dx[0], 0, 0))*(tt.get('rig', 1)); v = tt['loc']-at; v[2] = 0; v = nrm(v); s_ = np.cross(v, (0, 0, 1)); L(0, at+v*dist+s_*side*dist+A3((0, 0, h*dist)), at, e*dist*dist, col, .8*dist); L(1, at+v*.7+s_*.35-A3((0, 0, .50)), at, amb*(1+.22*math.sin(T*3.1)+.12*math.sin(T*5.3+1)), '#ffae62', .5); L(2, at+v*.3-s_*1.2+A3((0, 0, .5)), at, k, kc, .7)
    # ------------------------------------------------ fixed places
    PH = A3((-.30, 0, .745)); PA = A3((.300, 0, .735)); SIT = dict(him=(-.36, 0, .055, E_), her=(.37, 0, .055, W_))
    def seats(): put_(B, *SIT['him']); put_(A, *SIT['her'])
    FAR = A3((8, .3, 1.6))
    def finder(T, who, u0, roll=0, dz=0, stand=False):
        """the same optical composition every time: ridge and water fall on the same lines"""
        br = .0016*math.sin(T*1.9); s_ = 1 if who == 'him' else -1; o = A3((HV[0]+.36, HV[1], VZ-.055+.170)) if stand else A3((0, 0, 0))
        if stand: o = o+A3((.012, 0, -.022))
        l = (A3((-.300, 0, .745)) if who == 'him' else A3((.300, 0, .755)))+o+A3((0, br*.6, br)); l = l+A3((0, -.015*s_, 0)); K(l, l+A3((s_, .0, -.020+dz)), 50, roll=roll, r=not stand); return l
    def up(t, T):
        n = shot(T); a = dict(CUTS)[n]; u = T-a; ALL = {'A', 'B', 'C'}; hide = set(); dx[0] = 0. if T < 35.65 else -.30-.70*S(35.65, 37.35, T)+.018*math.sin((T-37.35)*5)*math.exp(-(T-37.35)*1.6)*(T > 37.35); tt['rig'] = 1; ver = T >= 39.85; rk = 1+1.6*bump(T, 28.9, 30.2, 30.6, 33)+1.2*bump(T, 37.2, 37.4, 37.6, 39); wd = .35; lk = dict(k=.10); rope_on = T >= 35.65; leafp = None; only = None; exp = .6; dk = S(44, 62, T)*.6; sky_(dk)
        SH.set(T, dx[0], rk, wd); rig.location = tuple(SH.r.location) if not ver else (0, 0, 0); rig.rotation_euler = SH.r.rotation_euler if not ver else (0, 0, 0)
        if not ver: seats()
        breath = .008*math.sin(T*1.9)
        if n == 'fin1':
            hide = {'B', 'C'}; k = S(-.35, .60, T); y = -.265*(1-k); put_(A, .37-.035*k, y, .055, W_+.18*(1-k)); l = finder(T, 'him', 0); rec = S(1.05, 1.6, T)
            go(A, T, (rest(A, -1), rest(A, 1)), lean=.06+.06*k, tilt=-.32*(1-k)+.05*math.sin(T), look=l+A3((0, .010, 0)), face=dict(smile=.12+.50*rec, brow=.55*bump(T, .1, .5, .95, 1.5), roll=.20*(1-k)-.05*k+.06*rec, squint=.30*rec, wide=.35*bump(T, .2, .6, 1., 1.5), blink=bl(T, 1.02), open=.22*bump(T, .3, .6, 1.0, 1.4)*0)); dress(T, .10, tuck=0); fill((.30, 0, .70), 4.6, T=T, amb=2.0, k=1.5)
        elif n == 'ots1':
            put_(B, -.36, .0, .055, E_); shoot(B, T, 1, at=face_c(A)*0+A3((.30, 0, .70)), face=dict(smile=.4)); r_ = S(2.75, 3.25, T); tk = S(3.25, 3.62, T); dn = S(3.75, 4.25, T); tw = LW(A, (-.070, .175, 1.235)); 
            F0 = rest(A, -1); F1 = H(eye(A, (-.075, .178, .135)), LD(A, (.40, -.35, .75)), LD(A, (-.35, .85, .20)), (.18, .7, .8, .85, .6), 'point', (-.9, .1, -.6)); F2 = H(eye(A, (-.172, .020, .235)), LD(A, (.12, -.80, .50)), LD(A, (-.95, .1, .25)), (.22, .7, .8, .85, .6), 'point', (-.9, .1, -.6)); hl = F0.mix(F1, r_).mix(F2, tk) if dn <= 0 else F2.mix(F0, dn)
            go(A, T, (hl, rest(A, 1)), lean=.10, look=A3((-.30, .0, .735)) if T > 3.6 else A3((-.35, .10, .60)), face=dict(smile=.35+.2*S(3.5, 4, T), roll=-.10*bump(T, 2.9, 3.3, 3.7, 4.2), yaw=-.10, lz=-.3*bump(T, 2.6, 3., 3.3, 3.7), blink=bl(T, 3.02, 4.1), ear=1.0*math.exp(-max(0, T-3.70)*2.4)*math.sin(max(0, T-3.70)*8))); dress(T, .12, tuck=tk)
            K((-.485+.02*S(2.35, 4.55, T), -.195, .825), (.30, .040, .690), 46, face_c(A), 5.6, r=True); fill((.30, 0, .70), 4.2, T=T, amb=1.6, k=1.5)
        elif n == 'arc':
            hide = ALL; K((-.25+.05*u, .20, .46), (-.02+.05*u, .78, .0), 50); lk = dict(k=.30, rip=.8+u*1.6, amp=.010, c=(-.05, .85)); L(0, (-.2, 2.4, .7), (0, .7, 0), 10, '#ffd9a0', .10); L(1, (0, 0, -3), (0, 0, 0), 0); L(2, (0, 0, -3), (0, 0, 0), 0)
        elif n == 'eyes':
            hide = {'B', 'C'}; g = S(5.75, 6.0, T); l = A3((-.32, -.055*0, .735)); go(A, T, (rest(A, -1), rest(A, 1)), lean=.12, look=l+A3((0, .012-.050*g, .000+.012*g)), lk=.9, face=dict(smile=.40+.12*g, roll=.05, blink=bl(T, 5.72), squint=.12+.12*g)); dress(T, .12); K((-.36+.05*S(4.98, 6.7, T), -.13, .715), (.30, -.012, .708), 74, r=True); fill((.30, 0, .70), 4.8, T=T, amb=2.2, k=2.6)
        elif n in ('veil', 'amus'):
            k = S(6.98, 7.42, T); rc = S(6.70, 6.98, T); sl = .030*S(7.35, 7.7, T); hide = {'B', 'C'}; e = eye(A, (0, .196, .163-sl)); e = LW(A, (0, .225, 1.25))*(1-k)+A3(e)*k; hh = tuple(H(e+LD(A, (q*.064, -.012, -.034)), LD(A, (-q*.75, .10, .55)), LD(A, (q*.45, .85, -.15)), PINCH, 'palm', (q*.8, .1, -.7)) for q in (-1, 1)); hd = tuple(rest(A, q).mix(h, rc) for q, h in zip((-1, 1), hh)); l = A3((-.32, 0, .745))
            go(A, T, hd, lean=.10, look=l, face=dict(smile=.55+.35*k, browl=.15+.95*S(6.72, 6.95, T), brow=.10, roll=.08, squint=.25+.35*k, blink=bl(T, 8.22), pitch=-.05*k)); q0 = LW(A, (0, .168*.86, .93)); dress(T, .10, grab=e, g=S(6.90, 7.10, T)); K((-.40, -.045, .755), (.32, -.01, .680), 62, r=True); fill((.30, 0, .70), 4.6, T=T, amb=1.8, k=1.8)
        elif n in ('ins1', 'ins2', 'ins3'):
            d = B if n != 'ins2' else A; o_ = A if d is B else B
            if n == 'ins3': put_(B, *HV, E_); put_(A, *SV, W_); 
            t0 = dict(ins1=7.66, ins2=25.52, ins3=56.0)[n]; lift = .012-.012*S(t0-.10, t0, T)+.010*S(t0+.16, t0+.30, T) if n != 'ins3' else .007-.0055*S(55.55, 55.80, T)+.0012*math.sin(T*9)*(T < 55.9)+.034*S(55.95, 56.32, T)
            low = S(56.45, 57.0, T)*.30 if n == 'ins3' else 0; hide = {'A' if d is B else 'B'}; s_ = 1 if d is B else -1; st = n == 'ins3'; at = LW(o_, (0, .1, 1.345 if not st else 1.60)); p, R = shoot(d, T, 1-low, at=at, lift=max(0, lift), sit=not st, lean=.08 if not st else .03, face=dict(smile=.4)); c0 = p+R @ REL; 
            if d is A: dress(T, .12)
            if st:
                if 'pin' not in up_ or True: q = p
            K(c0+R @ A3((.090, -.088, .112)) if not low else c0+R @ A3((.090, -.088, .112+.02*low)), c0+R @ A3((-.016, .006, .000)), 46, c0, 5.6, r=not st); tt['rig'] = 0 if st else 1; fill(c0, 7, side=.5, dist=.8, T=T, amb=.5, k=2.)
            if n != 'ins3': C['r'].location = tuple(p)
        elif n == 'earn':
            hide = {'A'}; k = 1-S(8.45, 8.85, T); p, R = shoot(B, T, k, at=A3((.30, 0, .70)) if T < 8.6 else None, look=A3((.30, 0, .70))*k+A3((2.2, .75, 1.35))*(1-k), lean=.06-.06*(1-k), face=dict(smile=.18-.12*(1-k), brow=.7*S(8.7, 9., T), bi=.25*S(8.7, 9, T), blink=bl(T, 8.80), pout=.3)); B.curl(T); K((.34, -.24, .735), (-.33, 0, .707), 52, r=True); fill((-.30, 0, .70), 4.6, T=T, amb=1.6, k=1.5)
        elif n in ('two', 'gaze', 'two2'):
            tr = S(9.55, 10.35, T); bk = S(12.75, 13.3, T); w = bump(T, 11.55, 11.95, 12.05, 12.4); hm = S(10.35, 10.95, T); m = A3((2.4, .95, 1.25)); fa = face_c(A); put_(A, .37, 0, .055, W_-.18*tr); go(A, T, (rest(A, -1), rest(A, 1)), lean=.03, twist=-.42*tr, look=A3((-.3, 0, .7))*(1-tr)+LW(A, (1.6, .35, 1.7))*tr, face=dict(smile=.40, browl=.5*bump(T, 9.4, 9.8, 12.6, 13), blink=bl(T, 9.95, 12.1), yaw=-.10*tr)); dress(T, .14)
            shoot(B, T, 0, look=m*(1-hm)+A3((.30, 0, .69))*hm, lever=1.9*w, thumb=.62-.50*w, lean=.03+.04*hm, face=dict(smile=.08+.30*hm+.22*S(11.2, 11.9, T), squint=.22*S(11.3, 12, T), brow=.35*(1-hm), blink=bl(T, 10.5, 12.6), roll=.05*hm)); B.curl(T); z = S(9.35, 13.15, T); K((-.02, -1.62+.10*z, .70), (0, 0, .585), 37, r=True)
            if n == 'gaze': K((.50-.03*S(11.05, 12.7, T), -.33, .815), (-.30, .012, .690), 44, face_c(B), 5.6, r=True); fill((-.30, 0, .70), 4.8, T=T, amb=1.4, k=1.6)
            else: fill((0, 0, .65), 3.6, side=-.2, dist=1.5, T=T, amb=1.3)
        elif n == 'wide':
            tr = 1-S(13.15, 13.75, T); hm = 1; pl = S(14.05, 14.6, T); put_(A, .37, 0, .055, W_-.18*tr); ho = HL(A, (-.09, .44, .74), (.05, 1, .10), (0, .1, -1), .10); go(A, T, (rest(A, -1).mix(ho, pl), rest(A, 1)), lean=.03+.10*pl, twist=-.42*tr, look=A3((-.3, 0, .7))*(1-tr)+LW(A, (1.6, .35, 1.7))*tr, face=dict(smile=.45+.2*pl, browl=.9*S(13.8, 14.1, T))); dress(T, .14); shoot(B, T, 0, look=A3((.30, 0, .69)), lean=.06-.08*bump(T, 13.8, 14.05, 14.7, 15.2), face=dict(smile=.4, wide=.4*bump(T, 13.8, 14, 14.4, 14.7))); B.curl(T); z = S(13.15, 15.6, T); K(A3((2.05, -2.15, 1.02))+A3((-.18, .20, -.04))*z, (-.42, .30, .43), 36); fill((0, 0, .6), 3.0, side=-.3, dist=2.2, T=T, amb=2.)
        elif n == 'give':
            X = A3((.005, -.03, .455)); g = S(15.45, 16.0, T); hold2 = S(16.05, 16.25, T); rl = S(16.35, 16.75, T); tk = S(16.55, 17.1, T); grin = S(15.2, 15.6, T); RD = np.stack([A3((1, 0, 0)), A3((0, 0, -1)), A3((0, 1, 0))], 1); R0 = axes(LD(B, (0, 1, -.12))); p0 = LW(B, (0, .27, .86)); own = LW(A, (0, .30, .84)); R2 = axes(LD(A, (0, 1, -.1))); dip = .008*hold2*(1-rl)
            p = p0*(1-g)+X*g; p = p*(1-tk)+own*tk+A3((0, 0, .03*math.sin(pi*g)-dip)); R = slerp(slerp(R0, RD, g), R2, tk); hr0, hl0 = hold(C, R0, p0); gr = H(p+A3((-.052, -.002, .004)), (1, 0, -.18), (-.10, .15, 1), (.60, .62, .64, .66, .75)); sp = H(p+A3((-.018, .010, -.052)), (1, .1, .05), (0, 0, -1), .35)
            awr = HL(B, (.10, .33, .60), (0, 1, -.2), (.2, 0, 1), .25); hr = hr0.mix(gr, S(15.15, 15.5, T)).mix(rest(B, 1), rl); hl = hl0.mix(sp, S(15.35, 15.75, T)).mix(rest(B, -1), S(16.1, 16.5, T))
            ho = HL(A, (-.09, .44, .74), (.05, 1, .10), (0, .1, -1), .10); un = H(p+A3((.024-.020*rl, -.004, -.036)), (-1, .10, .10), (0, 0, -1), .42); hr2, hl2 = hold(C, R2, own); al = ho.mix(un, S(15.7, 16.1, T)).mix(hl2, tk); ar = rest(A, 1).mix(hr2, tk)
            go(B, T, (hl, hr), lean=.14*g*(1-rl)+.05, look=A3((.30, 0, .69)) if T < 15.6 or T > 16.7 else X, face=dict(smile=.35+.45*grin, squint=.35*grin, blink=bl(T, 15.25, 16.8), bi=.3*(1-grin))); B.curl(T); go(A, T, (al, ar), lean=.13*(1-tk)+.03, look=A3((-.30, 0, .70)) if T < 15.75 else X if T < 16.75 else A3((-.30, 0, .70)), face=dict(smile=.60, squint=.3, browl=.35*(1-grin), blink=bl(T, 15.7, 16.75))); dress(T, .12); w_, Rw = A.palms[1]; setcam(p, R, 0, 'hang', sway=.15*math.sin(T*5)*math.exp(-max(0, T-16)*.8)); K((.04, -1.62, .76), (.0, 0, .580), 37, r=True); fill((0, 0, .6), 3.8, side=-.3, dist=1.4, T=T, amb=1.1)
        elif n == 'lens':
            hide = {'B'}; k = S(17.2, 17.85, T); l = A3((-.30, 0, .745)); shoot(A, T, k, at=l if k > .02 else None, look=l, lean=.05+.09*k, lower=(0, .30, .84), face=dict(smile=.65, squint=.35, browl=.3)); dress(T, .12); K(A3((-.32, -.02, .745))+A3((.10, 0, 0))*k, A3((.33, 0, .665))+A3((0, .018, .045))*k, 56, r=True); fill((.30, 0, .70), 4.4, T=T, amb=1.6, k=1.5)
        elif n in ('fin2', 'fin3'):
            hide = {'A', 'C'}; f3 = n == 'fin3'; tl = .10*bump(T, 18.75, 19.1, 19.15, 19.6)-.02; l = finder(T, 'her', 0, roll=0 if f3 else -tl); st = S(17.95, 18.7, T); pr = bump(T, 20.10, 20.50, 20.95, 21.28); boing = S(21.05, 21.16, T); cu = 1.-.92*S(20.30, 20.50, T)*(1-boing)+.28*math.exp(-max(0, T-21.16)*5)*math.sin(max(0, T-21.16)*24)
            hh = HL(B, (.050, .085, 1.528), (-.75, .45, .02), (.0, -.10, 1), .22, 'palm', (.9, .1, -.4)); up1 = HL(B, (.23, .26, 1.18), (-.2, .3, 1), (.4, .8, .1), .3, 'palm', (.9, .1, -.5)); hr = rest(B, 1).mix(up1, S(19.55, 20.15, T)).mix(hh, S(19.95, 20.50, T)) if T < 20.92 else hh.mix(up1, S(20.92, 21.25, T)).mix(rest(B, 1), S(21.12, 21.62, T))
            if f3: go(B, T, (rest(B, -1), rest(B, 1)), lean=.07, look=l, face=dict(smile=.78, squint=.42, open=.10, roll=-.06, blink=bl(T, 25.0)))
            else: sf = 1-S(19.7, 20.3, T)*.2; go(B, T, (rest(B, -1), hr), lean=-.035*st, hip=(0, 0, -.315+.012*st), look=l, face=dict(smile=.34*st*sf+.05, pitch=.13*st*(1-.4*S(19.2, 19.6, T)), wide=.35*st, brow=.30*st+.35*bump(T, 21.1, 21.25, 21.4, 21.6), lz=-.15*st, blink=bl(T, 18.35, 19.35, 21.25), side=.0))
            B.curl(T, 1 if f3 else cu, 1); fill((-.30, 0, .70), 4.6, T=T, amb=1.8, k=1.6)
        elif n == 'cheek':
            hide = {'B'}; l = A3((-.30, 0, .70)); sq = .10*math.sin(u*17)*S(.15, .4, u)*(1-S(.6, .95, u)*.5); shoot(A, T, 1, at=l, lift=.014, lean=.05+.012*sq*3, face=dict(smile=.55+.45*S(.05, .4, u), squint=.35+.65*S(.05, .45, u), browl=.4, pitch=.02*sq*2, pout=0), hip=(0, 0, -.315+.012*sq)); dress(T, .12); K((.30-.05*u*0, -.62, .775), (.285, 0, .690), 66, r=True); fill((.28, 0, .70), 4.6, side=.4, T=T, amb=1.3)
        elif n == 'plate':
            hide = {'B'}; l = A3((-.32, 0, .735)); k = 1-.235*S(22.70, 23.10, T); shoot(A, T, k, at=l, look=l, lean=.08, lower=(0, .27, .80), lowaim=(0, 1, 0), lift=.016, face=dict(smile=.55-.12*S(22.9, 23.4, T), squint=.35*(1-S(22.8, 23.2, T)), brow=.25*S(22.8, 23.2, T), blink=bl(T, 22.78))); dress(T, .10); K((-.36, -.02, .750), (.30, .0, .685), 66, r=True); fill((.30, 0, .70), 4.6, T=T, amb=1.8, k=1.6)
        elif n == 'relax':
            hide = {'A', 'C'}; k = S(23.70, 24.35, T); l = A3((.33, 0, .72)); go(B, T, (rest(B, -1), rest(B, 1)), lean=.0+.07*k, hip=(0, 0, -.303-.012*k), look=l, face=dict(smile=.30-.10*S(23.55, 23.8, T)+.36*S(23.95, 24.6, T), wide=.30*(1-k), brow=.30*(1-k), pitch=.09*(1-k), roll=-.06*k, squint=.30*k, blink=bl(T, 23.82))); B.curl(T); K((.38-.03*u, -.05, .735), (-.33, 0, .741), 66, r=True); fill((-.30, 0, .70), 4.6, T=T, amb=1.8, k=1.6)
        elif n == 'tease':
            rc = bump(T, 25.95, 26.25, 26.48, 26.85); hd_ = S(25.92, 26.22, T); shk = bump(T, 26.2, 26.3, 26.55, 26.75)*math.sin((T-26.2)*15)*.24; op = HL(B, (.05, .50, .80), (0, 1, .05), (0, .1, -1), .10); go(B, T, (rest(B, -1), rest(B, 1).mix(op, rc)), lean=.05+.16*rc, look=A3((.30, 0, .69)), face=dict(smile=.72+.28*S(26.45, 26.7, T), open=.15+.6*S(26.45, 26.7, T), squint=.5, blink=bl(T, 26.5))); B.curl(T)
            R0 = axes(LD(A, (0, 1, 0))); p0 = LW(A, (0, .29, .90)); p1 = LW(A, (.30, -.03, 1.06)); R1 = axes(LD(A, (.35, .55, .8))); p = p0*(1-hd_)+p1*hd_+LD(A, (.04*math.sin(pi*hd_), .03*math.sin(pi*hd_), 0)); R = slerp(R0, R1, hd_); hr, hl = hold(C, R, p); hr.pole = (.9, -.2, -.4); go(A, T, (hl.mix(rest(A, -1), S(25.88, 26.1, T)), hr), lean=.02-.05*hd_, twist=-.22*hd_, look=A3((-.30, 0, .70)), face=dict(smile=.75, squint=.45, yaw=shk+.05, browl=.6, roll=.06)); dress(T, .12); w_, Rw = A.palms[1]; setcam(p, R, 0, 'wrist', (A.W(w_), rotz(ST[A][1]) @ Rw)); K((-.02, -1.62, .78), (.0, 0, .610), 37, r=True); fill((0, 0, .65), 3.8, side=-.2, dist=1.4, T=T, amb=1.2)
        elif n == 'back':
            X = A3((-.045, -.01, .465)); g = S(27.0, 27.45, T); rl = S(27.65, 27.95, T); tk = S(27.8, 28.2, T); w = bump(T, 28.28, 28.48, 28.54, 28.72); RD = np.stack([A3((0, -1, 0)), A3((1, 0, 0)), A3((0, 0, 1))], 1); p0 = LW(A, (.10, .28, .90)); own = LW(B, (0, .28, .82)); p = p0*(1-g)+X*g; p = p*(1-tk)+own*tk; R0 = axes(LD(A, (0, 1, .0))); RX = axes((.3, -1, 0)) @ np.eye(3); R2 = axes(LD(B, (0, 1, -.12))); R = slerp(slerp(R0, RX, g), R2, tk); ri = R[:, 0]
            hr2, hl2 = hold(C, R2, own); hr2.c = hr2.c.copy(); hr2.c[4] = .62-.5*w; cu_ = lambda q: H(p+A3((-.022, -q*.030, -.040)), (1, q*.12, .12), (-.1, 0, -1), .34); op = lambda q: HL(B, (q*.055, .44, .78), (0, 1, .10), (0, .1, -1), .15); bh = tuple(op(q).mix(cu_(q), g).mix(h2, tk) for q, h2 in ((-1, hl2), (1, hr2))); ah = tuple(H(p+A3((.022, q*.040, .010)), (-1, 0, -.12), (0, q*.8, .6), .50).mix(rest(A, q), rl) for q in (-1, 1))
            go(B, T, bh, lean=.13*(1-tk)+.02, look=X if .3 < u < 1.0 else A3((.30, 0, .69)) if u < 1.35 else p, face=dict(smile=.62, squint=.3, blink=bl(T, 27.35, 28.15))); B.curl(T); go(A, T, ah, lean=.15*(1-rl)+.02, look=X if u < .75 else A3((-.30, 0, .70)), face=dict(smile=.55, squint=.25, blink=bl(T, 27.8), roll=-.04)); dress(T, .12); setcam(p, R, 1.9*w, 'hang', sway=.10*math.sin(T*5)*math.exp(-u)); K((-.04, -1.62, .80), (-.02, 0, .585), 37, r=True); fill((0, 0, .6), 3.8, side=-.3, dist=1.4, T=T, amb=1.1)
        elif n == 'shift':
            k1 = S(28.95, 29.65, T); k2 = S(29.5, 30.35, T); my = -.125*S(28.95, 29.5, T); sm_ = bump(T, 29.0, 29.3, 29.75, 30.1); x = KF(T, [(28.85, -.36), (29.65, -.02), (30.35, .36)]); y = KF(T, [(28.85, 0.), (29.4, .175), (29.8, .175), (30.35, .125)]); yw = KF(T, [(28.85, E_), (29.5, -pi+.25), (30.35, -1.5*pi)]); hz = -.315+.045*bump(T, 28.9, 29.15, 29.9, 30.35); put_(B, x, y, .055, yw); put_(A, .37, my, .055, W_); p = LW(B, (.02, .26, .60)); R = axes(LD(B, (0, 1, -.35))); hr, hl = hold(C, R, p); go(B, T, (hl, hr), hip=(0, 0, hz), lean=.16*bump(T, 28.85, 29.1, 29.9, 30.3)+.02, look=A3((.40, .13, .30)) if T < 29.9 else A3((-.6, -.3, .62)), face=dict(smile=.55), feet=((-.085, .30, .05), (.085, .28, .05))); B.curl(T); w_, Rw = B.palms[1]; setcam(p, R, 0, 'wrist', (B.W(w_), rotz(ST[B][1]) @ Rw))
            sw = .05*math.sin((T-29.1)*9)*sm_; hs = H(A3((.33+sw, .15, .222)), (-.5, .8, -.1), (0, 0, 1), .10); go(A, T, (rest(A, -1), rest(A, 1).mix(hs, sm_)), tilt=.14*sm_, look=A3((.33, .16, .25)) if 29.0 < T < 29.9 else A3((-.1, .2, .70)) if T < 30.3 else A3((-.6, -.3, .62)), lean=.03, face=dict(smile=.6, squint=.2)); dress(T, .14); K((-1.02+.10*S(28.75, 31.15, T), -1.45, .92), (.13, .02, .46), 40, r=True); fill((.1, 0, .6), 3.6, side=.3, dist=1.7, T=T, amb=1.5)
        elif n == 'shoul':
            put_(B, .36, .118, .055, W_); put_(A, .37, -.118, .055, W_); d_ = S(31.35, 32.15, T); sf = S(32.1, 32.9, T); p = LW(B, (.02, .26, .575)); R = axes(LD(B, (0, 1, -.45))); hr, hl = hold(C, R, p); go(B, T, (hl, hr), lean=-.02, tilt=-.02, look=A3((-.75, -.25, .62)), lk=.8, face=dict(smile=.42+.18*sf, wide=.40*bump(T, 31.8, 32.0, 32.2, 32.6), brow=.6*bump(T, 31.8, 32.0, 32.2, 32.7), lx=-.4*bump(T, 31.9, 32.1, 32.5, 32.8), roll=-.20*sf, pitch=-.05*sf, blink=max(bl(T, 32.35), .25*sf), squint=.2*sf)); B.curl(T); w_, Rw = B.palms[1]; setcam(p, R, 0, 'wrist', (B.W(w_), rotz(ST[B][1]) @ Rw))
            go(A, T, (rest(A, -1), rest(A, 1)), tilt=.16*d_, lean=-.01, look=A3((-.8, -.25, .60)), lk=.8, face=dict(smile=.50+.1*d_, roll=.40*d_, pitch=-.03*d_, blink=max(bl(T, 31.4), .82*S(32.2, 32.7, T)), squint=.2)); dress(T, .10); q = S(32.95, 34.3, T); z = S(31.15, 33.0, T); K(A3((-.50, -1.18, .84))+A3((.03, .05, 0))*z+A3((.02, -.62, -.44))*q, A3((.30, 0, .615))*(1-q)+A3((-.10, -.98, .00))*q, 52-2*q, r=True); lk = dict(ior=2.6, k=.035, rip=max(0, T-34.15), amp=.0085*S(34.15, 34.4, T), c=(-.12, -1.08)); leafp = A3((.10+.022*u, -.90+.006*u, .004)); fill((.33, 0, .62), 4.2, side=.35, dist=1.3, T=T, amb=1.4)
        elif n == 'bow':
            put_(B, .36, .118, .055, W_); put_(A, .37, -.118, .055, W_); p = LW(B, (.02, .26, .575)); R = axes(LD(B, (0, 1, -.45))); hr, hl = hold(C, R, p); bob = .02*math.sin((T-37.35)*5)*math.exp(-max(0, T-37.35)*1.6)*(T > 37.35); go(B, T, (hl, hr), lean=-bob, look=A3((-1.2, .5, .5)), face=dict(smile=.55)); go(A, T, (rest(A, -1), rest(A, 1)), lean=-bob, tilt=.10, look=A3((-1.2, .5, .5)), face=dict(smile=.5, roll=.15)); dress(T, .14); B.curl(T); setcam(p, R); q = S(36.0, 37.2, T); K((-3.05, -.95, .72), A3((-2.10, .10, -.06))*(1-q)+A3((-1.28, .33, .52))*q, 44-11*q); lk = dict(ior=2.4, k=.05, rip=u+.5, amp=.007*(1-S(35.65, 37, T)), c=(-1.6, -.6)); tt['rig'] = 0; fill((-1.3, .3, .5), 3., side=.4, dist=2.0, T=T, amb=2.)
        elif n in ('hand', 'foot'):
            # world places on the landing; the boat rests at dx = -1
            o = A3(rig.location); G_ = lambda p: A3(p)-o; lz = .178; g = S(38.15, 38.6, T); st = S(39.2, 39.62, T); wt = S(39.5, 39.85, T); put_(B, *G_((-.98, .74, lz)), pi); bs = A3((-1.02, .245, .055)); top = A3((-1.02, .60, lz)); mid = bs*(1-wt)+top*wt; mid[2] = .055+(lz-.055)*S(39.35, 39.8, T); put_(A, *G_(mid), 0); J = G_(A3((-1.00, .47, .60))+A3((0, .06, .06))*wt)
            pst = H(G_((-1.335, .52, .615)), (-.6, -.5, .1), (.2, .1, 1), .55); hb = HL(B, (-.10, .44, 1.0), (0, 1, .1), (.0, .1, -1), .12).mix(H(J+A3((0, .015, -.018)), (0, -1, .10), (0, 0, -1), .45), g); C['r'].hide_render = False; go(B, T, (hb, pst), sit=False, lean=.16, look=LW(A, (0, .1, 1.5)), feet=((-.09, .0, .05), (.09, -.03, .05)), face=dict(smile=.55)); B.curl(T); setcam(LW(B, (.0, .20, .84))*0+A3((0, 0, -5)), np.eye(3)); hide = {'C'}
            r0 = LW(A, (.12, .25, 1.05)); ha = H(r0, (0, 1, .1), (0, 0, 1), .15).mix(H(J+A3((0, -.012, .020)), (0, 1, -.08), (0, 0, 1), .48), g); fw = lambda x_, y_, z_: rotz(0) @ ((G_((x_, y_, z_))-ST[A][0])/A.sc); arcz = .055*math.sin(pi*st); f1 = tuple(fw(-.985, .245+(.56-.245)*st, .055+.024+(lz-.055)*S(39.2, 39.45, T)+arcz)); f0 = tuple(fw(-1.055, .235, .079+.03*wt)); go(A, T, (HL(A, (-.20, .16, .70), (.2, .8, -.5), (-1, .2, .1), .5), ha), sit=False, lean=.05+.12*wt, look=LW(B, (0, .1, 1.5)) if n == 'hand' else G_((-1.0, .6, .2)), feet=(f0, f1), hip=(0, 0, -.04-.05*wt), face=dict(smile=.55)); dress(T, .10, sway=.2)
            if n == 'hand': K((-.02, .64-.03*u, .84), (-1.02, .455, .630), 36); at = A3((-1.0, .45, .6))
            else: K((-.22, .86, .46), (-1.02, .42, .22), 40); at = A3((-1.0, .5, .3))
            tt['rig'] = 0; fill(at, 4.2, side=.3, dist=1.2, T=T, amb=1.2)
        elif n == 'ver':
            tt['rig'] = 0; w = .55*u; put_(A, -2.12+w*.35, 1.22+w*.30, VZ, -pi/2+.35); put_(B, -2.42+w*.25, 1.08+w*.55, VZ, -pi/2+.75); p, R = LW(B, (.02, .27, .95)), axes(LD(B, (0, 1, -.1))); hr, hl = hold(C, R, p); go(B, T, (hl, hr), sit=False, walk=(w*1.0, .30), look=LW(A, (0, .1, 1.6)), face=dict(smile=.6)); B.curl(T); w_, Rw = B.palms[1]; setcam(p, R, 0, 'wrist', (B.W(w_), rotz(ST[B][1]) @ Rw)); go(A, T, (None, None), sit=False, walk=(w*.9+.2, .30), look=A3((2, 1.2, 1.2)), face=dict(smile=.6, yaw=.3*(1-S(.2, .6, u)))); dress(T, .30, sway=.2); K((-2.98, .28, 1.02), (-2.05, 1.30, .74), 30); fill((-2.2, 1.2, .9), 3.6, side=.3, dist=1.7, T=T, amb=1.5)
        elif n == 'table':
            tt['rig'] = 0; tp = A3((HB['tab'][0]+.035, HB['tab'][1]-.045, HB['tz']+CH_/2)); k = S(40.5, 41.0, T); off = S(41.12, 41.55, T); R = axes((.55, -1, 0)); p = tp+A3((-.02, -.03, .10))*(1-k); put_(B, tp[0]-.10, tp[1]-.33, VZ, -.20); hr, hl = hold(C, R, p); hr = H(p+R @ A3((.040, -.006, .014)), LD(B, (-.10, .9, -.55)), LD(B, (.25, .5, .9)), (.55, .60, .64, .68, .60), 'palm'); aw = HL(B, (.30, .22, .75), (0, .8, -.6), (.6, 0, .5), .3); go(B, T, (None, hr.mix(aw, off)), sit=False, lean=.42*(1-.5*off), look=tp, face=dict(smile=.4)); B.curl(T); setcam(p, R, 0, 'table', sway=1-S(40.95, 41.35, T)); q = S(40.75, 42.2, T); put_(A, -3.00+1.05*q, 2.00-.20*q, VZ, -pi/2-.15); go(A, T, (None, None), sit=False, walk=(q*1.02, .5), look=A3((3, 1.0, 1.2)), face=dict(smile=.5)); dress(T, .45, sway=.2); z = S(41.2, 42.25, T); K((-2.43, 1.20, .68), tp+A3((.0, .0, .045))+A3((.03, .02, .04))*z, 46, tp, 4.); fill(tp, 4.2, side=.4, dist=1.1, T=T, amb=.4)
        elif n == 'gust':
            tt['rig'] = 0; hd_ = S(42.55, 42.9, T); tk = S(42.95, 43.3, T); ri = S(43.4, 44.25, T); tn = S(44.10, 44.75, T); put_(B, -2.66, 1.46, VZ, E_-.10); put_(A, -1.86, 1.20, VZ, E_+(pi-.15)*tn); tp = A3((HB['tab'][0]+.035, HB['tab'][1]-.045, HB['tz']+CH_/2)); ga = .35+.60*bump(T, 42.3, 42.75, 44.2, 45); go(A, T, (None, None), sit=False, lean=.02, look=A3((3, 1.5, 1.4)) if T < 44.05 else LW(A, (.0, 1, 1.62))*(1-tn)+A3((-2.5, 1.46, 1.07))*tn, face=dict(smile=.4+.2*tn, yaw=.15*tn)); dress(T, ga, tuck=1-S(42.4, 42.8, T), gust=.8*S(42.4, 42.8, T)); la = LW(A, (0, 0, 1.6))
            if T < 43.3:
                R = axes((.55, -1, 0)); rh = H(tp+R @ A3((.040, -.006, .014)), (-.45, .75, -.4), (.2, .4, .9), .55); go(B, T, (rh.mix(rh, 0) if 0 else None, None), sit=False, look=la, face=dict(smile=.4)); r0 = HL(B, (-.25, .10, .78), (0, .4, -1), (-1, 0, 0), .3); hh = r0.mix(H(tp+A3((-.02, -.03, .035)), (-.25, .85, -.45), (0, .45, .9), .55), S(42.65, 43.05, T)); q = S(43.05, 43.35, T); p = tp*(1-q)+LW(B, (0, .27, .98))*q; go(B, T, (hh.off(p-tp) if q > 0 else hh, None), sit=False, twist=.40*S(42.6, 43, T)*(1-q), lean=.12*S(42.6, 43, T)*(1-q), look=la, face=dict(smile=.4+.2*hd_, brow=.5*hd_)); setcam(p, slerp(R, axes(LD(B, (0, 1, 0))), q), 0, 'table' if q <= 0 else 'hang', sway=0)
            else: shoot(B, T, .02+.93*ri, at=LW(A, (0, 0, 1.6)), look=la, sit=False, lower=(0, .27, .98), face=dict(smile=.5))
            B.curl(T, 1, 1); K((-3.17, 1.02+.04*u, 1.12), (-1.70, 1.27, .955), 34); fill((-2.0, 1.3, 1.0), 3.8, side=-.3, dist=1.25, T=T, amb=.8)
        elif n == 'port':
            tt['rig'] = 0; put_(A, *SV, W_-.30); put_(B, *HV, E_); l = A3((-2.45, 1.38, 1.07)); r_ = .72+.28*S(47.3, 48.4, T); go(A, T, (None, None), sit=False, lean=.0, look=A3((-2.2, .55, 1.02)) if T < 46.4 else l, lk=.9, face=dict(smile=.30+.18*S(46.3, 47.2, T), blink=bl(T, 46.42, 48.3), roll=.05+.03*math.sin(T*.9), lz=.05, browl=0)); dress(T, .55+.20*math.sin(T*1.1), tuck=0, gust=.55+.25*math.sin(T*1.3)); shoot(B, T, r_, at=face_c(A), sit=False, face=dict(smile=.4)); B.curl(T, 1, 1); z = S(44.85, 49.15, T); K((-2.68+.02*z, 1.20, 1.115), (-1.88, 1.415, 1.000), 58, face_c(A), 5.6); fill((-1.85, 1.38, 1.0), 4.4, dist=.9, T=T, amb=1.5, k=2.2)
        elif n in ('fin4', 'fin5', 'drop'):
            tt['rig'] = 0; hide = {'B', 'C'}; stp = S(49.1, 50.2, T); put_(A, SV[0]-.0, SV[1]-.25*(1-stp), VZ, W_+.10*(1-stp)); l = finder(T, 'him', 0, stand=True); bw = bump(T, 50.55, 50.95, 51.7, 52.4); lf = bump(T, 51.0, 51.55, 51.9, 52.75); s1 = S(53.6, 54.4, T); s2 = S(54.3, 55.3, T); br = S(54.9, 55.3, T)-S(55.3, 56.2, T); e = eye(A, (0, .196, .080)); hh = H(e+LD(A, (-.064, -.012, -.034)), LD(A, (.75, .10, .55)), LD(A, (-.45, .85, -.15)), PINCH, 'palm', (-.8, .1, -.7)); lo = HL(A, (-.22, .10, .80), (0, .3, -1), (-1, 0, 0), .3); tq = S(58.15, 58.7, T)
            go(A, T, (lo.mix(hh, lf), None), sit=False, lean=.02, walk=(.25*stp, .25*bump(T, 49.0, 49.3, 49.9, 50.2)), hip=(0, 0, .010*br), look=l, face=dict(smile=.30+.18*bw+.12*s1+.30*s2-.28*S(57.5, 58.1, T), squint=.10+.25*s1+.12*s2, browl=1.*bw, brow=.10+.30*tq, roll=.04+.05*bw-.19*tq, blink=bl(T, 49.95, 52.65, 54.15, 57.45, 58.95), pitch=.02*br, bi=.12*tq)); q0 = LW(A, (0, .20, 1.265)); dress(T, .30, one=True, grab=e, g=lf*.92, tuck=0, gust=.18)
            if n == 'drop':
                k = S(57.83, 58.60, T); hide = set(); only = 'arms'; put_(B, HV[0]-.02, HV[1], VZ, E_); go(B, T, sit=False, look=l+A3((1, 0, 0))); p = l+A3((.135, 0, -.012))+A3((-.02, 0, -.27))*k; R = axes((1, 0, -.35*k)); hr, hl = hold(C, R, p); hr.pole, hl.pole = POLE[1], POLE[0]; go(B, T, (hl, hr), sit=False, look=l+A3((1, 0, 0))); w_, Rw = B.palms[1]; setcam(p, R, 0, 'wrist', (B.W(w_), rotz(ST[B][1]) @ Rw))
            fill(SV+A3((-.07, 0, .78)), 4.6, T=T, amb=2.0, k=1.8)
        elif n == 'rev':
            tt['rig'] = 0; hide = {'A'}; put_(B, *HV, E_); k = S(59.35, 60.35, T); l = SV+A3((-.1, 0, .79)); shoot(B, T, 0, look=l, sit=False, lower=(0, .24, .90), face=dict(smile=.14+.42*k, squint=.08+.22*k, bi=.30*(1-k*.4), brow=.18, blink=bl(T, 59.75), roll=-.04*k, lz=.0)); B.curl(T, 1, 1); K(l+A3((.04-.03*u, -.12, .045)), HV+A3((.05, .0, .850)), 62); fill(HV+A3((.05, 0, .82)), 7.6, T=T, amb=1.0, k=4., col='#ffeeda')
        elif n == 'end':
            tt['rig'] = 0; put_(A, *SV, W_); put_(B, HV[0]-.0, HV[1], VZ, E_); l = LW(B, (0, .13, 1.62)); k = S(60.85, 61.45, T); sh_ = S(61.5, 62.4, T); shoot(B, T, 0, look=SV+A3((-.1, 0, .79)), sit=False, lower=(-.20, .30, 1.17), face=dict(smile=.5)); B.curl(T, 1, 1); go(A, T, (None, None), sit=False, lean=.02-.01*math.sin(u*2.2), look=l, face=dict(smile=.45+.50*k, squint=.15+.35*k, open=.30*k, roll=-.15*(1-k)+.05*k, brow=.12, blink=bl(T, 61.02, 61.95))); dress(T, .30, tuck=0, gust=.2); K((-3.00+.03*S(60.75, 62.4, T), 1.60, 1.125), (-1.9, 1.345, .985), 43+2*S(60.75, 62.4, T), face_c(A), 5.6); fill(SV+A3((-.07, 0, .78)), 4.6, T=T, amb=2.0, k=1.8)
        # ------------------------------------------------ who is on set
        bones = [B.t, B.pelv]+[x for l_ in B.L for x in l_[1:]]
        if up_.pop('arms', 0):
            for o in [B.c]+list(B.c.children_recursive)+bones: o.hide_render = False
            B.c.pop('h', None); cast._kids.clear()
        for k, o in (('A', A.r), ('B', B.r), ('C', C['r'])): hidec(o, k in hide)
        C['strap'].hide_render = 'C' in hide
        if only == 'arms': [setattr(o, 'hide_render', True) for o in list(B.c.children_recursive)+bones]; up_['arms'] = 1
        for d, k in ((A, 'A'), (B, 'B')):
            if k not in hide and not (only and d is B): d.f.vis()
        LK.set(T, **lk); leaf.hide_render = leafp is None
        if leafp is not None: leaf.location = tuple(leafp); leaf.rotation_euler = (0, 0, .3+.15*u)
        rope.hide_render = not rope_on
        if rope_on: a_ = A3((dx[0]-1.40, .03, .30+SH.r.location[2])) if 0 else A3((dx[0]-.30, .335, .235)); b_ = HB['moor']; sl = .16*(1-S(37.0, 37.5, T))+.012; s_ = np.linspace(0, 1, 30); setv(rope, tube_v(a_[None]*(1-s_[:, None])+b_[None]*s_[:, None]-A3((0, 0, 1))*(4*sl*s_*(1-s_))[:, None], .0055, 7))
        lamp.data.energy = 1.6 if ver else .6
    seats(); go(A, 0); go(B, 0)
    def twice(t, T): up(t, T); up(t, T)      # eyelines and grips read the other person's finished pose, so settle once before drawing
    return twice
def lotus_leaf():
    k = 26; V = [(0, 0, .002)]+[(.062*(1+.05*math.sin(3*a))*math.cos(a), .062*math.sin(a), .003+.004*(1+math.sin(5*a))) for a in np.linspace(.18, TAU-.18, k)]; return add('leaf1', V, [(0, j, j+1) for j in range(1, k)], M('lotl'))
SCENES = [world]
