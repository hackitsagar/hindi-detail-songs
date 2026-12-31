import os, warnings; warnings.simplefilter('ignore')
from sets import *; import path; np.seterr(all='ignore')
def K(T, *k):
    """eased track through (time, value) keys"""
    if T <= k[0][0]: return k[0][1] if np.isscalar(k[0][1]) else A3(k[0][1])
    for (a, x), (b, y) in zip(k, k[1:]):
        if T < b: t = S(a, b, T); return x*(1-t)+y*t if np.isscalar(x) else L_(x, y, t)
    return k[-1][1] if np.isscalar(k[-1][1]) else A3(k[-1][1])
def spl(T, keys):
    """smooth path through timed points, still at both ends"""
    t = [k[0] for k in keys]; P = [np.concatenate([np.atleast_1d(A3(v)) for v in k[1:]]) for k in keys]
    if T <= t[0]: return P[0]
    if T >= t[-1]: return P[-1]
    i = max(j for j in range(len(t)-1) if t[j] <= T); m = [np.zeros_like(P[0])]+[(P[j+1]-P[j-1])/(t[j+1]-t[j-1]) for j in range(1, len(t)-1)]+[np.zeros_like(P[0])]
    for j in range(1, len(t)-1):      # no overshoot
        a, b = (P[j]-P[j-1])/(t[j]-t[j-1]), (P[j+1]-P[j])/(t[j+1]-t[j]); m[j] = np.where(a*b <= 0, 0, np.sign(m[j])*np.minimum(np.abs(m[j]), 2.6*np.minimum(np.abs(a), np.abs(b))))
    h = t[i+1]-t[i]; u = (T-t[i])/h; return (2*u**3-3*u*u+1)*P[i]+(u**3-2*u*u+u)*h*m[i]+(-2*u**3+3*u*u)*P[i+1]+(u**3-u*u)*h*m[i+1]
def F_(T, *k):
    """face at time T: last (time, face) reached; blinks on open eyes"""
    f = [v for t, v in k if t <= T] or [k[0][1]]; f = f[-1]
    if f[0] in ('open', 'half') and (T % 2.9) > 2.78: f = ('shut', *f[1:])
    return f
CROSS = dict(L=(5, 9, 30), R=(-5, 10, 31))
def film():
    w = World(); A, B = Fig(True), Fig(False, m=drain_mat()); A.wings()
    want = os.environ.get('SETS', 'ABCDFG')
    for q in want: w.add(q, globals()['set_'+q])
    w.add('P', set_P); P = w.sets['P'][0]; cam = w.cam
    for o in w.sets['P'][1]: o.parent = cam
    s = {k: v[0] for k, v in w.sets.items()}
    def cam_(v, focus=None, fstop=None, roll=0): aim(cam, v[:3], v[3:6], float(v[6]), focus=focus if focus else float(np.linalg.norm(A3(v[:3])-A3(v[3:6]))), fstop=fstop or 8, roll=roll)
    def lens(T):
        e = P.env; e.hide_render = True
        for tw in (10.36, 19.40, 31.88):
            if abs(T-tw) < .34: u = (T-tw)/.34; e.hide_render = False; e.location = (1.25*u**3+.03*u, -.9*u**3, -.42+.05*abs(u)); e.rotation_euler = (.9*u**3, -1.1*u**3, .10+1.2*u**3)
        c = S(50.12, 50.52, T); on = 50.12 < T < 50.62
        for o, d in zip(P.f, ((0, 1), (0, -1), (1, 0), (-1, 0))): o.hide_render = not on; k = (1-c)*(.34 if d[1] else .26); o.location = (d[0]*k, d[1]*k, -.45-.004*(d[1] < 0)); o.rotation_euler = (0, 0, 0)
        P.seal.hide_render = not (on and T > 50.40); P.seal.scale = (pop(50.40, .2, T),)*3; P.seal.location = (0, 0, -.435); P.seal.rotation_euler = (0, 0, pi)
    # ---------------------------------------------------------------- A
    CA = [(0, (0, .02, 6.2), (0, 0, 0), 40), (.42, (0, .02, 6.0), (0, 0, 0), 40), (.95, (0, 8.2, 9.6), (0, -2.2, .8), 27), (1.8, (.15, 4.4, 1.6), (0, 0, .95), 38), (2.75, (0, 3.5, 1.25), (0, 0, .85), 38), (3.30, (.8, 3.9, .9), (-.25, -.8, 1.9), 28), (3.72, (5.0, -1.2, 8.8), (.3, -4.2, 8.8), 28), (3.98, (4.4, -7.4, 14.0), (0, -6.0, 13.6), 30), (4.32, (1.9, -9.6, 16.0), (0, -6.4, 15.05), 34), (4.85, (1.1, -9.6, 15.9), (0, -6.4, 15.05), 36), (5.42, (2.6, -7.6, 18.2), (.75, -2.5, 6.6), 36), (5.80, (3.0, -4.0, 14.0), (.8, -.6, 2.5), 34), (6.35, (3.0, 3.3, 2.9), (2.0, -.4, 2.0), 32), (6.9, (6.2, 2.0, 6.0), (3.6, -1.3, 5.0), 32), (7.4, (7.7, -1.5, 8.7), (3.9, -2.5, 7.9), 32), (8.15, (6.2, -5.8, 13.2), (2.3, -4.5, 12.2), 33), (8.85, (3.6, -7.7, 15.9), (.3, -5.8, 15.05), 36), (9.32, (3.5, -5.9, 16.0), (.25, -5.75, 15.1), 34), (9.75, (1.5, -4.4, 17.4), (.1, -4.8, 12.6), 30), (10.5, (.7, -4.0, 11.5), (.25, -4.3, 4.0), 30)]
    N0 = np.arange(46); sp = step_pos(N0); t_in = 5.42+N0/46*2.6; rn = np.random.default_rng(2).random((46, 6)); tan = np.gradient(sp, axis=0); syaw = np.arctan2(tan[:, 0], -tan[:, 1])
    def do_A(T):
        a = s['A']; fresh = T >= 50.62; Tt = 0 if fresh else T; w.sky('fair', k=.6); beat = 1+.05*max(0, math.sin(T*2*pi*1.4+(1.2 if fresh else 0)))**3
        a.seal[0].hide_render = Tt > .36; k = S(.34, .62, Tt); fly = S(.42, 1.05, Tt)
        a.seal[0].scale = (beat,)*3
        for q, o in zip((-1, 1), a.seal[1:]): o.hide_render = Tt <= .36 or Tt > 1.1; o.location = (q*(.35*k+5.5*fly), -.4*fly, .3+2.6*fly); o.rotation_euler = (0, q*(.35*k+2.2*fly), -q*.25*k)
        fl = S(.44, .95, Tt); a.flap.rotation_euler = (2.6*fl, 0, 0); a.flap.hide_render = Tt > 1.5; g = pop(.50, .75, Tt); a.floor.scale = (g, g, 1); a.floor.hide_render = Tt < .5; a.paper.hide_render = Tt > 2.2
        for o, r, h in a.b: v = pop(.46+r*.034, .5, Tt); o.scale = (min(1, v*1.0), min(1, v), h*v); o.hide_render = v < .01
        v = pop(.55, .7, Tt); a.tow.scale = (min(1, v), min(1, v), v); a.tow.hide_render = v < .01; [setattr(o, 'hide_render', Tt < 1.5) for o in a.lan]; a.moon.hide_render = Tt < 1.; a.moon2.hide_render = Tt < 3.2
        # words that turn into steps, and the breath that scatters them
        q = S(0, 1, 0); up_ = np.clip((T-t_in)/.45, 0, 1); e = 1-(1-up_)**3; src = A3((.5, .3, 1.0)); X = src+(sp-src)*e[:, None]; X[:, 2] += .9*np.sin(e*pi)*(1-e); sc = .74*np.where(up_ > 0, .25+.75*e, 0)*np.where(T < 5.1, 0, 1); d = np.clip(T-(9.22+(45-N0)*.011), 0, 9); X = X+np.stack([(rn[:, 0]-.3)*7*d, (rn[:, 1]*3.5+1.0)*d, (rn[:, 2]*3)*d-5.5*d*d], -1); ph = 1-e; a.steps.set(X, rots(ph*4+d*(rn[:, 3]-.5)*14, ph*3+d*(rn[:, 4]-.5)*14, syaw+pi*0+d*4*(rn[:, 5]-.5)), sc)
        # her
        al = pop(.95, .4, T); A.sc = max(.01, al)
        if T < .95 or fresh: A.show(False); B.show(False)
        else:
            u = S(3.15, 4.12, T); p = np.stack([-.55*(1-u)+.0*u+1.5*math.sin(u*pi), -6.35*u**1.4, TH*u+.7*math.sin(u*pi)]); hop = .10*abs(math.sin(T*8.6))*(2.75 < T < 3.2); ya = K(T, (0, -.42), (3.1, -.42), (3.5, -1.2), (4.15, -3.5), (8.92, -3.4), (9.12, -.10+0)); wing = K(T, (2.62, 0.), (2.95, 1.), (4.55, 1.), (4.9, .0)); fl_ = math.sin(T*22)*(3.1 < T < 4.2)+.3*math.sin(T*7)*(T < 3.1 or T > 4.2); blow = S(9.12, 9.24, T)*(1-S(9.55, 9.7, T))
            f = F_(T, (0, ('cross', 'cross', 'pout', -1, 0)), (2.7, ('happy', 'up', 'laugh', 0, 0)), (4.15, ('cross', 'cross', 'pout', -1, .3)), (4.75, ('shut', 'cross', 'pout', 0, 0)), (8.96, ('open', 'flat', 'smile', 0, -.6)), (9.14, ('half', 'flat', 'o', 0, -.8)), (9.5, ('happy', 'up', 'laugh', 0, -.5)))
            arms = dict(CROSS) if not (2.65 < T < 4.25 or T > 8.96) else dict(L=(-18, 4, 38+4*fl_), R=(18, 4, 38+4*fl_)) if T < 8 else dict(L=(-3*blow-12*(1-blow), 13, 26+18*blow), R=None)
            A.pose(p[0], p[1], p[2]+hop, ya, L=arms['L'], R=arms['R'], hy=K(T, (0, .30), (2.7, .30), (2.9, 0.), (9, 0.)), hp=.05 if T < 3 else K(T, (4, 0.), (9.1, 0.), (9.2, -.22), (9.6, -.1)), lean=.30*math.sin(u*pi)+.12*blow, face=f, wing=(wing, fl_), veil=math.sin(u*pi), T=T, sq=1+.05*math.sin(T*17)*(2.75 < T < 3.2))
            # him
            B.sc = max(.01, pop(1.05, .4, T)); drain(-99, 0); c = S(5.95, 6.4, T)*0+np.clip((T-5.95)/2.85, 0, 1); c = c*c*(3-2*c)*.35+c*.65; i = c*44.6; j = int(i); fr_ = i-j
            if T < 5.95: B.pose(.6, 0, 0, K(T, (3.1, .46), (3.6, 2.6)), L=(-12, 13, 34+3*math.sin(T*5)) if T < 3.2 else (-14, 5, 50+3*math.sin(T*9)), R=(12, 13, 34-3*math.sin(T*5)) if T < 3.2 else (14, 5, 52+3*math.sin(T*9+1)), hp=K(T, (3.1, .02), (3.6, .45)), hy=0, face=F_(T, (0, ('open', 'worry', 'open', .8, 0)), (2.75, ('wide', 'up', 'o', .5, 0)), (4.9, ('open', 'worry', 'laugh', 0, .8))), T=T, bob=1.2*abs(math.sin(T*8))*(T > 4.9))
            elif T < 9.34: q_ = sp[j]+(sp[min(45, j+1)]-sp[j])*fr_; ya = syaw[j]+pi+0; ya = math.atan2(-tan[j][0], tan[j][1]); reach = S(8.35, 8.85, T); B.pose(q_[0], q_[1], q_[2]+.06, ya*(1-reach)+(3.05 if ya > 0 else -3.23)*reach, lean=.16*(1-reach), walk=T*2.9 if T < 8.8 else 0, stride=.8, L=None if reach < .5 else (-6, 14, 34), R=None if reach < .5 else (6, 14, 34), face=F_(T, (0, ('open', 'up', 'grin', 0, .5)), (8.3, ('happy', 'up', 'laugh', 0, 0)), (9.2, ('wide', 'worry', 'o', 0, 0))), hp=.06, hy=.62*(1-reach)*S(5.95, 6.3, T), T=T)
            else: d = T-9.34; q_ = sp[44]; z = q_[2]-7.0*max(0, d-.12)**2+.1*math.sin(min(1, d/.24)*pi); r = S(0, .6, d); B.pose(q_[0]+.25*d, q_[1]+1.0*d, z, -3.23*(1-r*0)+.4*d, pitch=1.25*r, roll=.3*math.sin(d*6), L=(-15, 8+6*math.sin(T*19), 48), R=(15, 8+6*math.sin(T*19+2), 48), legs=((.9+.5*math.sin(T*17), .2), (.5-.5*math.sin(T*17), -.6)), face=('wide', 'worry', 'laugh' if d > .3 else 'o', 0, 0), T=T)
        a.l[1].data.energy = 260*S(.5, 1.2, Tt); a.l[0].data.energy = 60*S(.45, 1.3, Tt); v = spl(Tt, CA); cam_(v); F = A3(v[3:6]); w.lights(F, 1.0+1.4*(1-S(1.0, 1.75, Tt)), tuple(L_((165, 3, 8), (100, 60, 48), S(.4, 1.2, Tt))), yaw=math.atan2(-(v[0]-F[0]), v[1]-F[1])*.8 if Tt > 1.8 else 0); a.l[2].data.energy = 40
    # ---------------------------------------------------------------- B
    V_ = 4.7; run = lambda T: V_*(min(T, 13.35)-10.3)+V_*.36*(1-math.exp(-max(0, T-13.35)/.36))
    def do_B(T):
        b = s['B']; w.sky('fair', k=.7); yh = run(T); b.l.data.energy = 45; ys = yh+K(T, (10.3, 1.55), (12.6, 1.95), (13.4, 1.55), (13.95, 1.20))
        for o, q, i in b.w: y = lane_y(i)+4.2; tv = (yh-y-.55)/V_; tc = T-tv; c = np.clip((tv+.34)/.42, 0, 1)**2.4; sh = .05*math.sin((T-tc)*60)*math.exp(-(T-tc)*9) if T > tc+.08 else 0; x = 3.1*(1-c)+1.17*c+sh; o.location = (q*x, y, 0); o.rotation_euler = (0, 0, q*pi/2)
        ph = T*2.7; jump = lambda y: .34*max(0, math.sin((y % 4.8)/4.8*2*pi))**1.0; go = T < 13.5; wob = .22*math.sin(T*3.3)
        stop = S(13.45, 13.75, T); A.sc = B.sc = 1.; ex = S(14.22, 14.62, T); A.pose(-.30+wob-.30*stop-1.25*ex, ys+1.9*ex, (jump(ys) if go else 0), K(T, (13.4, .0), (13.7, -1.30), (14.18, -1.30), (14.35, -.3)), walk=ph if go or ex > .02 else 0, hy=K(T, (10.4, 0.), (10.8, -.75), (11.4, -.75), (11.6, 0.), (12.4, 0.), (12.7, .7), (13.3, .7), (13.5, 0.)), lean=.16 if go else .05, veil=1-stop, T=T, face=F_(T, (0, ('open', 'cross', 'open', .8, 0)), (11.5, ('cross', 'cross', 'pout', 0, 0)), (12.4, ('open', 'cross', 'open', -.8, 0)), (13.6, ('cross', 'cross', 'open', 0, 0)), (14.3, ('happy', 'up', 'laugh', 0, 0))), L=None if go or ex > .3 else (-2, 19, 42), R=None if go or ex > .3 else (9, 6, 27))
        sq = 0.
        for i in range(16): d = abs(yh-(lane_y(i)+4.2)); sq = max(sq, 1-min(1, d/.75))
        drain(-99, 0); B.pose(.28+.38*stop+wob*.8*(1-sq)-.28*sq*(1-stop), yh, jump(yh) if go else 0, 1.15*sq*(1 if int(yh/2.4) % 2 else -1)*(go), walk=ph+.3 if T < 13.55 else 0, lean=.24 if go else -.16*(1-S(13.6, 14, T)), T=T, face=F_(T, (0, ('open', 'worry', 'open', -.6, .2)), (11.2, ('wide', 'worry', 'laugh', 0, 0)), (12.2, ('happy', 'up', 'grin', 0, 0)), (12.8, ('open', 'worry', 'open', -.6, .1)), (13.55, ('wide', 'worry', 'o', -.4, 0)), (14.2, ('open', 'worry', 'frown', -.4, 0))), L=(-10, 13, 38) if T > 11.6 and T < 13.4 else None if go else (-13, 10, 40), R=(10, 14, 36) if T > 11.6 and T < 13.4 else None if go else (13, 10, 40))
        cy = K(T, (13.35, 0.), (13.9, .55)); y = yh+4.3-cy; cam_((.25*math.sin(T*1.7), y, 1.12+.05*math.sin(T*5.4*pi)*go, .05*math.sin(T*1.1), yh+.9, .92, 28)); F = (0, yh+.9, .9); w.lights(F, 1, (95, 70, 60)); b.l.location = (0, yh-1.5, 3.6); c = 1-S(14.42, 14.66, T)
        for q, o in zip((-1, 1), b.leaf): o.hide_render = T < 14.36; o.location = (q*(1.6+1.7*c), y-1.75, 0); o.rotation_euler = (0, 0, 0)
    # ---------------------------------------------------------------- C
    rc = s['C'].env.rnd if 'C' in s else None
    def do_C(T):
        c = s['C']; w.sky('fair', k=.7); X0 = 17.04; shake = .05*math.sin(T*46)*S(16.5, 17.0, T)*(T < X0); op = S(X0, X0+.20, T)
        for q, o in zip((-1, 1), c.leaf): o.rotation_euler = (0, 0, -q*(2.0*op+.05*S(16.45, 17, T)+shake*.8))
        c.l[0].data.energy = 60+500*S(16.4, 17.1, T); yf = -4.4+5.2*(T-X0); H = lambda y: 1.95*np.exp(-.085*(np.asarray(y)+4))*np.clip((yf-np.asarray(y))/1.1, 0, 1)**.55
        r = rc; ti = X0-.05+2.45*r[:, 0]**.9; d = T-ti; y = -4.9+(3.1+1.5*r[:, 1])*np.clip(d, 0, 9); wd = np.clip(1.35+.50*(y+4), 1.35, 3.6); h = H(y); z = r[:, 2]**.55*h+.08+.10*np.sin(T*5+r[:, 3]*20); fr_ = np.clip(1-(yf-y)/1.2, 0, 1); z = z+fr_*r[:, 4]*1.3; tb = .35+1.6*fr_; c.env.set(np.stack([(r[:, 5]-.5)*2*wd, y, z], -1), rots((r[:, 6]-.5)*3*tb+T*2*fr_+.35, (r[:, 7]-.5)*3*tb+T*1.5*fr_, r[:, 3]*6.28+T*.6), np.where(d > 0, .27+.17*r[:, 4], 0))
        fly = S(16.98, 17.55, T); A.sc = 1.; fl_ = math.sin(T*20)*fly; shr = S(14.98, 15.25, T)*(1-S(16.2, 16.45, T)); A.pose(-.84-.62*fly, -2.95+.8*fly, 1.55*fly+.08*math.sin(T*6)*fly, K(T, (14.7, -.35), (16.2, -.35), (16.5, 2.2), (17.0, 2.2), (17.4, -.35)), roll=.0, face=F_(T, (0, ('open', 'up', 'smile', -.8, .6)), (15.2, ('happy', 'up', 'grin', 0, 0)), (15.95, ('half', 'up', 'smile', 1, 0)), (17.1, ('happy', 'up', 'laugh', 0, 0))), hr=.16*math.sin(T*3)*shr, hp=.06, L=(-17, 8, 36) if shr > .3 else (-6, 14, 34) if 16.35 < T < 17.05 else (-17, 5, 40+4*fl_) if fly > 0 else None, R=(17, 8, 36) if shr > .3 else (3, 15, 36) if 16.35 < T < 17.05 else (17, 5, 40+4*fl_) if fly > 0 else None, wing=(fly, fl_), T=T, veil=.6*fly)
        hit = 17.72; d = max(0, T-hit); yb = -1.75+1.05*S(17.08, 17.80, T)+1.9*d; zb = (float(H(yb-.35))-.12)*S(0, .35, d); drain(-99, 0); B.sc = 1.
        if T < hit: B.pose(.62-.30*S(17.08, 17.6, T), yb, 0, K(T, (14.7, .75), (16.3, .75), (16.6, 2.5), (17.05, 2.5), (17.2, 0.)), face=F_(T, (0, ('open', 'worry', 'open', .6, 0)), (16.1, ('wide', 'worry', 'frown', 0, 0)), (17.08, ('wide', 'worry', 'laugh', 0, 0))), L=(-9, 13, 33) if T < 16.4 else None if T < 17.08 else (-14, 9, 50), R=(9, 13, 36) if T < 16.4 else None if T < 17.08 else (14, 9, 50), walk=T*3.4 if T > 17.1 else 0, lean=.2*(T > 17.1), T=T)
        else: B.pose(.32-.3*S(0, 1.4, d)+.25*math.sin(d*2.4), yb, max(0, zb)+.10*math.sin(d*7), .55*math.sin(d*2.6), pitch=.42*S(0, .3, d)+.22*math.sin(d*3.1), roll=.35*math.sin(d*3.7), L=(-15, 10+5*math.sin(T*13), 46), R=(15, 10-5*math.sin(T*13), 46), legs=((1.1+.3*math.sin(T*12), .6), (.9-.3*math.sin(T*12), .3)), face=F_(d, (0, ('wide', 'worry', 'laugh', 0, 0)), (1.2, ('wide', 'worry', 'o', 0, .5))), T=T)
        v = spl(T, [(14.70, (0, -2.05, 1.12), (0, -5.45, .92), 28), (15.35, (.55, 1.45, 1.40), (.02, -2.6, 1.10), 32), (16.6, (-.50, 1.15, 1.22), (0, -2.6, 1.12), 32), (17.25, (0, 2.0, 1.5), (0, -2.4, 1.2), 28), (18.2, (.2, 4.0, 2.5), (0, -.5, 1.45), 28), (19.6, (.1, 5.6, 2.9), (0, 1.6, 1.6), 28)]); cam_(v); F = A3(v[3:6]); w.lights((F[0], F[1]+.3, 1.1), 1, (100, 60, 55))
    # ---------------------------------------------------------------- D / E
    r_ = np.random.default_rng(3).random((420, 8))
    def do_D(T):
        c = s['D']; day = S(27.12, 28.3, T); w.sky('void', 'dawn', day, .6+.05*day); give = S(23.05, 24.1, T); A.sc = B.sc = 1.
        tc = A3((.26-.52*give, .24, .60+.10*math.sin(give*pi)+.012*math.sin(T*2))); hug = S(27.05, 27.75, T); tc = tc*(1-hug)+A3((-.60, .22, .66))*hug; c.tray.location = tuple(tc); a = -(pi/2)*(S(20.28, 20.62, T)+S(21.20, 21.54, T)+S(22.08, 22.42, T))-(max(0, T-23.0))*.55; c.tray.rotation_euler = (0, 0, a); c.tray.scale = (max(.001, 1-hug),)*3; [setattr(o, 'hide_render', T > 27.75) for o in (c.tray, *c.tray.children_recursive)]
        for i, e in enumerate(c.d): e.scale = (pop((19.42, 20.30, 21.22, 22.10)[i], .42, T),)*3
        c.tl.data.energy = (3-1.7*give)*(1-hug)
        # flowers run outwards from her feet
        for o, r, k in c.fw: v = pop(27.15+r*.16, .55, T)*k; o.hide_render = v < .02; o.scale = (v,)*3
        for i, o in enumerate(c.tr): v = pop(27.45+.13*i, .7, T); o.hide_render = v < .02; o.scale = (v*(1, 1.1, 1.35, 1.2, 1.2)[i],)*3
        g = S(27.12, 28.4, T); c.gr.hide_render = T < 27.12; c.fl.hide_render = g > .97; c.gr.scale = (max(.01, g), max(.01, g), 1); c.st.o.hide_render = day > .6
        q = r_; d = np.clip(T-27.2-q[:, 6]*3.2, 0, 9); an = q[:, 0]*6.28+d*.8; ra = .5+3.2*q[:, 1]; c.pt.set(np.stack([ra*np.cos(an)-.2, ra*np.sin(an)*.8, .2+d*(.5+.6*q[:, 2])+.2*np.sin(T*2+q[:, 3]*9)], -1), rots(T*2+q[:, 3]*6, T*1.6+q[:, 4]*6, an), np.where((d > 0) & (d < 4.6), .8+.6*q[:, 5], 0))
        # him: first he holds the tray, then the heart
        ph = S(28.75, 29.25, T); hx = .72-.12*S(28.7, 29.4, T); yb = .92; chest = A3((hx-.14, .15, .60)); hp_ = L_(chest, (.10, .30, .82), S(29.05, 29.75, T)); hp_ = L_(hp_, (-.30, .26, .76), S(30.35, 30.95, T)); bt = 1+.09*max(0, math.sin(T*2*pi*1.3))**3; v = pop(28.85, .5, T)*bt; c.heart.hide_render = T < 28.86; c.heart.scale = (v,)*3; c.heart.location = tuple(hp_); c.heart.rotation_euler = (0, 0, .3*math.sin(T)); c.hl.location = tuple(hp_+A3((0, .2, 0))); c.hl.data.energy = 3.5*(T > 28.9)
        lo = lambda F, p, x, ya: F.loc(p, x, 0, 0, ya); tr = 1-S(24.05, 24.45, T); hold = S(28.95, 29.15, T)*(1-S(30.95, 31.3, T))
        if tr > .5: L, R = [lo(B, tc+A3((.24*0+qx, qy, -.06)), hx, yb) for qx, qy in ((.10, -.22), (.10, .24))]; L, R = (R, L) if L[0] > R[0] else (L, R)
        elif hold > .5: L, R = [lo(B, hp_+A3((.05, qy, -.12)), hx, yb) for qy in (-.10, .10)]; L, R = (R, L) if L[0] > R[0] else (L, R)
        elif T > 28.6: L, R = (-2, 9, 29), (3, 9, 29)
        else: L, R = None, (3, 9, 31)
        drain(K(T, (30.6, -.1), (31.7, 1.75)), 0); B.pose(hx, 0, 0, yb, L=L, R=R, hp=K(T, (24, -.10), (24.6, .02), (29, -.12), (29.8, .03)), hy=.10, face=F_(T, (0, ('open', 'up', 'smile', .4, -.5)), (22.9, ('open', 'worry', 'smile', .6, 0)), (24.5, ('open', 'up', 'grin', .6, 0)), (27.2, ('wide', 'up', 'laugh', .5, .3)), (28.8, ('open', 'flat', 'smile', .3, -.8)), (29.7, ('happy', 'up', 'grin', 0, 0)), (30.9, ('happy', 'up', 'smile', 0, 0))), T=T, kneel=0, bob=1.5*abs(math.sin(T*6))*(27.3 < T < 28.4))
        got = S(23.75, 24.1, T)*(1-S(27.75, 27.95, T)); tk = S(30.55, 30.85, T); ya = -.90
        if got > .3: hh = tc if T < 27.05 else A3((-.55, .22, .60)); L, R = [lo(A, hh+A3((-.08, qy, -.06)), -.72, ya) for qy in (.24, -.22)]; k = 1-.6*hug; L, R = (R, L) if L[0] > R[0] else (L, R)
        elif tk > .3: L, R = [lo(A, hp_+A3((-.05, qy, -.12)), -.72, ya) for qy in (.10, -.10)]; L, R = (R, L) if L[0] > R[0] else (L, R)
        elif 27.9 < T < 28.7: L, R = (-17, 6, 38), (17, 6, 38)
        else: L, R = (-4, 10, 29), (4, 10, 30)
        A.pose(-.72, 0, 0, ya, L=L, R=R, hy=-.05, hp=K(T, (23.6, .02), (24.2, -.16), (26.3, -.16), (26.9, .03)), hr=.06*math.sin(T*1.6), face=F_(T, (0, ('open', 'flat', 'line', -.5, -.2)), (23.3, ('wide', 'up', 'o', -.4, -.5)), (25.2, ('open', 'worry', 'open', -.3, -.7)), (26.6, ('open', 'up', 'smile', -.6, .1)), (27.10, ('happy', 'up', 'laugh', 0, 0)), (28.7, ('open', 'up', 'smile', -.6, 0)), (30.0, ('wide', 'up', 'o', -.5, 0)), (30.9, ('open', 'worry', 'open', -.6, 0))), T=T, veil=.25*S(27.1, 27.5, T), bob=1.5*abs(math.sin(T*6+1))*(27.3 < T < 28.4))
        C_ = [(19.3, (.26, 1.26, .90), (.26, .46, .665), 42), (22.45, (.26, 1.22, .86), (.26, .46, .665), 42), (23.3, (.25, 3.9, 1.3), (0, .1, .84), 40), (24.3, (-.1, 3.8, 1.25), (-.02, .1, .86), 40), (26.6, (.70, 2.75, 1.22), (-.36, .1, .90), 40), (27.05, (.66, 2.8, 1.2), (-.38, .1, .92), 40), (28.2, (0, 5.3, 1.75), (0, 0, 1.15), 36), (29.0, (-.2, 3.9, 1.25), (.0, 0, .94), 38), (30.0, (-.35, 3.6, 1.15), (.0, 0, .92), 38), (31.1, (.20, 3.6, 1.1), (.02, 0, .92), 38), (32.0, (.55, 2.7, 1.05), (.40, 0, .94), 38)]
        v = spl(T, C_); near = 1-S(22.4, 23.2, T); cam_(v, fstop=5.6 if near > .5 else 8); k = 1-.0*near; w.lights((v[3], .1, .85), 1, (82+50*day, 62, 50)); c.tl.location = (0, .1, .55)
    # ---------------------------------------------------------------- F
    if 'F' in s: fr0 = s['F'].rain.rnd
    def do_F(T):
        c = s['F']; gone = T >= 37.90; n = (0 if T < 38.70 else 1 if T < 39.42 else 2) if gone else (0 if T < 34.0 else 1 if T < 36.12 else 2); x0 = (F1, F2, F3)[n]; w.sky(('rain', 'fair', 'river')[n], k=.7); A.sc = B.sc = 1.; drain(9 if gone else -99, 1 if gone else 0); sad = gone
        # rain
        r = c.rain.rnd; z = 3.6-((T*6.5+r[:, 0]*3.6) % 3.6); X = np.stack([F1+(r[:, 1]-.5)*6, (r[:, 2]*4.7-3.1), z], -1); um = A3((F1+(.0 if gone else -.02), .12, 1.72)); u_ = (np.hypot(X[:, 0]-um[0], X[:, 1]-um[1]) < .74) & (z < 1.85); c.rain.set(X, rots(r[:, 0]*0+.06, r[:, 0]*0, r[:, 0]*0), np.where(u_ | (n != 0), 0, 1.)); q = c.spl.rnd; ph = (T*2.6+q[:, 0]) % 1; sd = np.floor(T*2.6+q[:, 0]); xx, yy = [((q[:, i]*97.3+sd*.618*(i+1)) % 1-.5)*5.6 for i in (1, 2)]; an = q[:, 3]*6.28; c.spl.set(np.stack([F1+xx+.12*ph*np.cos(an), yy+.12*ph*np.sin(an), .03+.30*ph*(1-ph)*1.4], -1), rots(an, an, an), np.where((np.hypot(xx, yy-.12) < .7) | (n != 0), 0, .9)); c.umb.location = tuple(um+A3((.03, 0, .02*math.sin(T*2)))); c.umb.rotation_euler = (0, -.14 if not gone else -.05, T*.0)
        # wheel
        wa = T*.35; c.wh.rotation_euler = (0, wa, 0)
        for i, o in enumerate(c.cab):
            if i: a = i*pi/4+.4; a -= wa*1.0; o.location = (F2+3.9*math.cos(a), -1.5, 4.6+3.9*math.sin(a)-1.0); o.rotation_euler = (0, .06*math.sin(T*2+i), 0)
        cz = 4.1+.30*(T-34 if not gone else T-37.2); sw = .05*math.sin(T*2.1); c.cab[0].location = (F2, .1, cz); c.cab[0].rotation_euler = (0, sw, 0); q = c.bal.rnd; c.bal.set(np.stack([F2+(q[:, 0]-.5)*9, -4.5+q[:, 1]*2.5, 1+((q[:, 2]*8+T*.7) % 8)], -1), rots(q[:, 0]*0, .1*np.sin(T+q[:, 1]*9), q[:, 3]*6), .8+.9*q[:, 4])
        # river
        bz = .30+.025*math.sin(T*1.9); br = .028*math.sin(T*1.6); c.boat.location = (F3, 0, bz); c.boat.rotation_euler = (0, br, 0); [setattr(o, 'location', (F3+x, y+.10*math.sin(T*.7+k*9), .02+.012*math.sin(T*2.2+k*20))) for o, x, y, k in c.dy]; MATS['wat'].node_tree.nodes['FLOW'].inputs['Location'].default_value = (T*.12, T*.22, T*.25); q = c.fly.rnd; c.fly.set(np.stack([F3+(q[:, 0]-.5)*7+.2*np.sin(T+q[:, 3]*9), (q[:, 1]-.6)*6, .5+q[:, 2]*3+.2*np.sin(T*1.3+q[:, 4]*9)], -1), rots(q[:, 0], q[:, 1], q[:, 2]), .5+.9*np.maximum(0, np.sin(T*3+q[:, 5]*20)))
        if n == 0:
            A.pose(F1-.40, 0, .03, -.55, hr=-.05, hy=-.10, face=('open', 'worry', 'frown', .7, .1) if sad else F_(T, (0, ('open', 'up', 'smile', .9, .1)), (32.7, ('happy', 'up', 'grin', 0, 0))), L=(-6, 11, 30), R=(5, 11, 31) if not sad else (13, 14, 34), T=T); B.pose(F1+.42, 0, .03, .55, L=B.loc(um+A3((0, .02, -.72)), F1+.42, 0, .03, .55), R=(12, 11, 34) if 33 < T else None, hy=.15, face=('happy', 'up', 'grin', 0, 0) if T > 32.4 else ('open', 'up', 'smile', .8, 0), T=T); v = K(T, (31.7, (F1+.5, 3.7, 1.15, F1, 0, .98, 38)), (34.0, (F1-.2, 3.3, 1.1, F1, 0, 1.0, 38))) if not gone else K(T, (37.8, (F1, 3.5, 1.15, F1, 0, .98, 38)), (38.8, (F1-.1, 3.2, 1.15, F1-.05, 0, .98, 38)))
        elif n == 1:
            up_ = .5+.5*math.sin(T*5); A.pose(F2-.40, .08, cz+.03, -.42, roll=sw, sit=.35, face=('open', 'worry', 'frown', .7, -.1) if sad else F_(T, (0, ('wide', 'up', 'laugh', 0, 0)), (35.1, ('happy', 'up', 'laugh', 0, 0))), L=(-15, 8, 46+4*up_) if not sad else (-6, 12, 30), R=(9, 12, 36) if not sad else (6, 12, 30), T=T, veil=.5, hy=0 if not sad else -.2); B.pose(F2+.42, .08, cz+.03, .42, roll=sw, sit=1, face=('happy', 'up', 'laugh', 0, 0), L=(-9, 12, 36), R=(15, 8, 48-4*up_), T=T); v = K(T, (33.8, (F2+.7, 4.1, 0, F2, 0, 0, 34)), (36.2, (F2-.5, 3.7, 0, F2, 0, 0, 34))) if not gone else K(T, (38.6, (F2, 3.9, 0, F2, 0, 0, 34)), (39.5, (F2-.2, 3.5, 0, F2, 0, 0, 34))); v = v+A3((0, 0, cz+1.15, 0, 0, cz+.98, 0))
        else:
            sit = dict(sit=.8); off_ = S(40.15, 40.35, T) if gone else 0; A.pose(F3-.46, 0, bz+.02, -.55, roll=br, face=(('open', 'worry', 'frown', .8, 0) if T < 40.5 else ('shut', 'worry', 'frown', 0, 0)) if sad else F_(T, (0, ('open', 'up', 'smile', .8, .1)), (36.9, ('happy', 'flat', 'smile', 0, 0))), L=(-5, 11, 28), R=(5, 12, 29) if not sad or T < 39.9 else (15, 13, 34), hp=-.02 if not sad else K(T, (40.3, -.02), (40.8, -.28)), hr=0 if sad else -.10*S(36.8, 37.2, T), T=T, **sit); B.pose(F3+.46, 0, bz+.10, .55, roll=br, sit=1, face=('open', 'up', 'smile', .8, .1) if T < 36.9 else ('happy', 'up', 'smile', 0, 0), L=(-5, 13, 28), R=(5, 13, 28), hr=.10*S(36.8, 37.2, T), T=T); B.show(not (gone and T > 40.25)); v = K(T, (36.0, (F3+.5, 3.9, 1.35, F3, 0, .95, 36)), (37.9, (F3-.2, 3.4, 1.2, F3, 0, .95, 36))) if not gone else K(T, (39.4, (F3, 3.5, 1.25, F3, 0, .95, 36)), (40.2, (F3, 3.6, 1.3, F3, 0, .95, 36)), (41.2, (F3, 5.6, 2.2, F3, -.4, 1.1, 36)))
        q = c.dust.rnd; d = T-40.22-q[:, 6]*.25; e = np.clip(d, 0, 9); hd_ = q[:, 0] < .55; ax = (q[:, 1]-.5); ay = (q[:, 2]-.5); P0 = np.where(hd_[:, None], np.stack([F3+.46+ax*.66, ay*.6, .95+q[:, 3]*.65], -1), np.stack([F3+.46+ax*.38, ay*.3, .35+q[:, 3]*.6], -1)); c.dust.set(P0+np.stack([(ax*1.6+.5)*e, (ay-.1)*1.2*e, e*(.5+1.5*q[:, 4])+.25*e*e], -1), rots(e*4*q[:, 1], e*5*q[:, 2], q[:, 3]*6), np.where((T > 40.2) & (n == 2) & gone, 1.7*np.clip(1-e/1.1, 0, 1), 0))
        # whip across from one day to the next
        if not gone:
            for (a, b), xa, xb in zip(path.WHIP, (F1, F2), (F2, F3)):
                if a < T < b: u = (T-a)/(b-a); k = u*u*u*(u*(6*u-15)+10); x = xa+(xb-xa)*k; v = A3(v); v[0] += x-x0; v[3] += x-x0
        cam_(v); w.lights((x0, .1, v[5]), 1, ((80, 70, 50), (100, 62, 60), (80, 62, 56))[n])
    # ---------------------------------------------------------------- G / H
    def do_G(T):
        c = s['G']; w.sky('fair', k=.65); A.sc = B.sc = 1.; p1 = S(43.02, 43.42, T); p2 = S(44.30, 44.62, T); p3 = S(45.42, 45.8, T); bx = .98-.24*p1-.18*p2-.06*p3; hop = .07*(math.sin(p1*pi)+math.sin(p2*pi)); by = .85-.25*p3; ax = -.56; tug = .22*(math.sin(p1*pi)+math.sin(p2*pi)); far = K(T, (41, 0.), (50, 0.)); q9 = S(48.95, 49.55, T)
        peek = S(43.55, 43.8, T); hid = S(46.45, 46.75, T); low = S(48.30, 48.70, T); clo = S(49.5, 50.1, T); hy = K(T, (41, .38), (43.55, .38), (43.85, .12), (45.40, .12), (45.6, -.12), (46.5, -.05)); ya = K(T, (41, .22), (43.6, .22), (44.6, -.18), (46.5, -.22), (49.6, -.45))
        fc = F_(T, (0, ('cross', 'cross', 'pout', -.8, 0)), (43.0, ('shut', 'cross', 'pout', 0, 0)), (43.62, ('half', 'cross', 'pout', 1, 0)), (44.35, ('half', 'up', 'smile', 1, 0)), (45.42, ('wide', 'up', 'o', .9, 0)), (46.2, ('open', 'worry', 'open', -.6, 0)), (46.8, ('open', 'up', 'smile', .9, 0)), (48.45, ('open', 'up', 'smile', .9, 0)), (49.15, ('happy', 'up', 'laugh', 0, 0)))
        hand = A3((ax+.10-.36*low, .52-.04*low, .78-.16*low)); arms = dict(CROSS) if T < 46.35 else dict(L=(-5, 12, 28), R=A.loc(hand, ax, 0, 0, ya)); A.pose(ax, 0, 0, ya, hy=hy, hp=.03, hr=.05*math.sin(T*2.2)+.08*q9*math.sin(T*9), lean=-.10*S(45.45, 45.7, T)*(1-hid), face=fc, T=T, bob=1.2*abs(math.sin(T*7))*(49.2 < T < 50), **arms)
        h0 = A3((bx-.22, .36, .74)); hp_ = h0+A3((-tug-.10*S(44.3, 44.6, T), 0, .03*math.sin(T*3))); hp_ = L_(hp_, (ax+.52, .42, .74), S(49.2, 49.9, T)); bt = 1+.10*max(0, math.sin(T*2*pi*1.35))**3; c.heart.location = tuple(hp_); c.heart.scale = (bt,)*3; c.heart.rotation_euler = (0, 0, .25); c.hl.location = tuple(hp_+A3((0, .22, 0))); drain(1.75*(1-q9)-.1, 0)
        L, R = [B.loc(hp_+A3((.05, y_, -.12)), bx, 0, 0, by) for y_ in (-.10, .10)]; L, R = (R, L) if L[0] > R[0] else (L, R); B.pose(bx, 0, hop, by, lean=.10+.22*(math.sin(p1*pi)+math.sin(p2*pi)), L=L, R=R, hy=.08, face=F_(T, (0, ('open', 'worry', 'frown', .5, 0)), (42.75, ('open', 'up', 'o', .4, -.7)), (43.05, ('wide', 'up', 'o', .5, 0)), (43.7, ('open', 'up', 'smile', .6, 0)), (44.35, ('wide', 'up', 'laugh', .5, 0)), (45.4, ('happy', 'up', 'grin', 0, 0)), (47.0, ('wide', 'up', 'o', .5, 0)), (48.6, ('open', 'up', 'smile', .6, 0)), (49.3, ('happy', 'up', 'laugh', 0, 0))), T=T, bob=1.2*abs(math.sin(T*7+1))*(49.4 < T < 50))
        # kajal: a black line slips off her eye, crosses over and ties his heart
        eye = A.face_at((11.5, 13.2, .6)); out = eye+A3((.10, .14, .06)); g = S(41.5, 42.95, T); ten = S(42.95, 43.1, T); n = np.linspace(0, 1, 420); m0 = .62; t1 = np.clip(n/m0, 0, 1); mid = (out+hp_)/2+A3((0, .20, -.30*(1-ten)-.02)); p_ = ((1-t1)**2)[:, None]*eye+(2*t1*(1-t1))[:, None]*mid+(t1**2)[:, None]*(hp_+A3((-.17, .05, .03))); p_[:, 2] += .06*np.sin(t1*14-T*5)*np.sin(t1*pi)*(1-ten*.85); p_[:, 1] += .05*np.sin(t1*9-T*4)*np.sin(t1*pi)*(1-ten*.8); t2 = np.clip((n-m0)/(1-m0), 0, 1); an = pi+t2*2*pi*2.6; lp = hp_+np.stack([.172*np.cos(an), .095*np.sin(an)+.0, .055-.115*t2+.03*np.cos(an)], -1); X = np.where((n < m0)[:, None], p_, lp); vis = (n < g) & (T < 46.75+n*0); th = .021*(1-.35*np.exp(-n*40))*(1+.25*np.sin(n*90)); c.th.set(X, rots(n*40, n*30, n*20), np.where(vis, th, 0)); c.tg.set(X[::6][:70]+A3((0, 0, .018)), rots(n[::6]*50, n[::6]*40, n[::6]*30), np.where(vis[::6], .0075, 0))
        # peacock fan
        op = S(46.86, 47.45, T); v = pop(46.42, .35, T); c.fan.location = tuple(hand); c.fan.scale = (v,)*3; turn = S(47.50, 47.72, T); c.fan.rotation_euler = (-.10, -1.25*low, .05*math.sin(T*3))
        for f, p, k in c.fe: f.hide_render = p.hide_render = v < .02 or T > 50.6; f.rotation_euler = (0, k*1.42*op+.02*math.sin(T*4+k*5), 0); f.location = (0, .012*abs(k)*0+.010*k, 0); a = f.rotation_euler[1]; dx, dz = (.030*turn, .004*turn); p.location = (dx*math.cos(a)-dz*math.sin(a), .043, .62+dx*math.sin(a)+dz*math.cos(a)); p.rotation_euler = (0, -a+1.25*low, 0)
        q = c.pt.rnd; fall = (q[:, 0]*3.6-T*.28) % 3.6; c.pt.set(np.stack([(q[:, 1]-.5)*4.4+.15*np.sin(T+q[:, 2]*9), (q[:, 3]-.55)*3.6, fall], -1), rots(T*1.5+q[:, 4]*6, T+q[:, 5]*6, q[:, 6]*6), .7+.7*q[:, 7])
        v = spl(T, [(41.0, (.3, 4.7, 1.3), (.20, 0, 1.02), 38), (42.3, (.05, 4.2, 1.2), (.17, 0, .98), 38), (43.1, (.12, 4.1, 1.15), (.16, 0, .96), 38), (44.3, (.0, 3.75, 1.15), (.06, .1, .98), 38), (45.5, (0, 3.55, 1.15), (.0, .1, .98), 38), (46.5, (0, 3.6, 1.18), (-.02, .1, 1.0), 38), (47.4, (-.05, 3.55, 1.2), (-.02, .1, 1.04), 38), (48.3, (-.06, 3.5, 1.2), (-.02, .1, 1.04), 38), (49.2, (0, 3.5, 1.15), (-.06, .1, .98), 38), (50.6, (.0, 3.6, 1.15), (-.04, .1, .96), 38)]); cam_(v); w.lights((v[3], .1, .95), 1)
    def up(p, T):
        n = 'A' if T < 10.36 or T >= 50.62 else 'B' if T < 14.69 else 'C' if T < 19.40 else 'D' if T < 31.88 else 'F' if T < 41.12 else 'G'
        w.go(n); A.off = B.off = None; dict(A=do_A, B=do_B, C=do_C, D=do_D, F=do_F, G=do_G)[n](T); lens(T); bpy.context.view_layer.update()
    return up
SCENES = [film]
