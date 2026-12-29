"""आजा सनम. T = seconds of the supplied song. One girl, a swing for two; he exists only as a shadow the moon draws."""
from stage10 import *
S = smooth
CUTS = [('call', 0), ('moon', 1.86), ('face', 2.68), ('comes', 3.36), ('grass', 5.16), ('bloom', 6.66), ('sway', 9.22)]
STEP = 5.22                                        # spring begins under his feet
def shot(T): return [n for n, t in CUTS if T >= t-1e-4][-1]
def bump(T, a, b, c, d): return S(a, b, T)*(1-S(c, d, T))
def bl(T, *ts): return max([0]+[1-abs(T-t)/.09 for t in ts if abs(T-t) < .09])
HX, HMX, DZ = .165, -.165, .10                     # her place, his place, height of a seated figure's origin
def world():
    cam, _, _ = reset([(0, '#38507a'), (1, '#0d1730')], dict(col='#465672', start=9, end=70, amt=.55), .8); palette(); palette8(); mats9(); cloths9(); sk = surf.sky(); G = build(STEP); SW = G['sw']; A, B = her(), him()
    A.r.parent = SW.r; B.r.parent = SW.r
    for o in [B.r, *B.r.children_recursive]: o.visible_camera = o.visible_glossy = o.visible_diffuse = o.visible_transmission = False      # only his shadow is ever seen
    sun = light('SUN', (0, 0, 9), 4.5, '#a9c4ff', .012); sun.rotation_euler = Vector(-MD).to_track_quat('-Z', 'Y').to_euler(); LI = [light('AREA', (0, 0, 2), 0, '#ffffff', .6) for _ in range(3)]; lamp = light('POINT', tuple(G['lamp']+A3((0, .03, .02))), .8, '#ff9440', .02)
    for o in LI: o.data.use_shadow = False
    sk([(p, hexc(c)) for p, c in ((0., '#6f86a8'), (.12, '#4d6890'), (.28, '#2f4670'), (.55, '#1c2c52'), (.95, '#111b3a'))], tuple(MD), hexc('#b9d0ff'), .22, .0, 0, .55); tt = {}
    def L(i, loc, tgt, e, col='#ffe2c0', size=.8): o = LI[i]; o.location = tuple(loc); o.data.energy = e; o.data.color = hexc(col); o.data.size = size; o.rotation_euler = (Vector(tuple(tgt))-Vector(tuple(loc))).to_track_quat('-Z', 'Y').to_euler()
    def K(loc, tgt, lens, focus=None, f=None, roll=0):
        aim(cam, tuple(loc), tuple(tgt), lens, None if focus is None else float(np.linalg.norm(A3(focus)-A3(loc))), f, roll); cam.data.dof.use_dof = focus is not None; tt['loc'] = A3(loc)
    def fill(at, e=.9, side=.5, h=.25, dist=1.1, col='#ffe0c4', rim=0, rc='#8fb6ff'):
        at = A3(at); v = tt['loc']-at; v[2] = 0; v = nrm(v); s_ = np.cross(v, (0, 0, 1)); L(0, at+v*dist+s_*side*dist+A3((0, 0, h*dist)), at, e*dist*dist, col, .9*dist); L(1, at-v*.9-s_*.7+A3((0, 0, .6)), at, rim, rc, .5); LI[2].data.energy = 0
    ST = {}
    def put_(d, x, y, z, yaw=0): ST[d] = (A3((x, y, z)), yaw)
    def LW(d, p): o, yw = ST[d]; return o+d.sc*(rotz(yw) @ A3(p))
    def HS(x, y, z, f=(0, 1, -.12), n=(0, 0, 1), c=.16, pole=None): return H((x, y, z), f, n, c, 'palm', pole)
    def rest(d, q): return H(LW(d, (q*.062, .262, .535)), (-q*.55, 1, -.20), (q*.10, .1, 1), .30, 'palm')
    def go(d, T, hands=(None, None), lean=0, look=None, face={}, legs=0, **k):
        o, yw = ST[d]; kw = dict(hip=(0, 0, -.315), feet=((-.045, .40+.16*legs, -.060+.10*max(0, legs), -.15-.5*legs), (.050, .36+.16*legs, -.070+.10*max(0, legs), -.15-.5*legs)), knee=((-.10, 1, .5), (.10, 1, .5))); kw.update(k); d.pose(T, *o, yw, hands=hands, lean=lean, look=look, face=face, **kw)
    def dress(T, w=.05, g=0, tuck=0): A.dress(T, None, 1, (-w*(1+.3*math.sin(T*1.7)), -w*.7*(1+.2*math.sin(T*2.3))), tuck, g)
    def him_(T):
        """walks along the wall from the right, turns, sits; then only small living movements"""
        a = S(3.86, 4.16, T); d = np.clip((T-3.05)/(3.98-3.05), 0, 1); d = d-.18*max(0, d-.6)**2/.16*.0; x = -.78+(HMX+.78)*d; s_ = S(4.10, 4.52, T); y = .27*(1-S(4.02, 4.46, T)); put_(B, x, y, .018*(1-s_)+DZ*s_, -pi/2*(1-a)-.22*a)
        if s_ <= 0: B.pose(T, *ST[B][0], ST[B][1], walk=((x+.78), .62*(1-S(3.90, 4.02, T))), lean=.03, face=dict(smile=.3))
        else:
            r = [rest(B, q) for q in (-1, 1)]; t_ = S(4.62, 4.98, T); r[1] = r[1].mix(HS(.018, .035, SZ+.050, c=.25), t_) if t_ > 0 else r[1]; f0 = [A3((q*.080, .02, .03)) for q in (-1, 1)]; f1 = [A3((q*.080, .33, -.11)) for q in (-1, 1)]; ft = [tuple(a_*(1-s_)+b_*s_) for a_, b_ in zip(f0, f1)]; ft = tuple((*p, -.2*s_) for p in ft)
            go(B, T, tuple(r), lean=.30*bump(T, 4.05, 4.28, 4.32, 4.62)+.02, tilt=.05*t_, look=(HX, .10, .74) if t_ > .2 else None, face=dict(smile=.4), hip=(0, 0, -.315*s_), feet=ft)
    def up(t, T):
        n = shot(T); u = T-dict(CUTS)[n]; show_b = n in ('comes', 'grass', 'bloom', 'sway'); br = math.sin(T*1.5)
        dip = S(4.36, 4.56, T); bounce = math.exp(-max(0, T-4.46)*3.2)*math.sin(max(0, T-4.46)*11)*(T > 4.46); am = .010+.05*S(6.7, 8.2, T)+.24*S(8.6, 9.7, T); ang = am*math.sin((T-6.7)*2.55); roll = .012*dip*0+.012*bounce+.040*S(8.9, 9.8, T)*math.sin((T-6.7)*1.6); SW.set(T, ang, roll, dip); wind = -.18*ang
        put_(A, HX, 0, DZ, .15 if n in ('moon', 'face') else .30 if n == 'sway' else .42); him_(T)
        lit = 1+.05*math.sin(T*17)+.04*math.sin(T*29+1); lamp.data.energy = 1.5*lit; [setattr(o, 'hide_render', n == 'moon') for o in G['back'] if o is not G['grow'][1].o]; G['fl'].scale = (1, 1, lit)
        for g in G['grow']: g.set(T)
        G['petals'](T, 7.15); G['stars'].set(T, .75*S(8.9, 9.9, T)*math.sin((T-6.7)*2.55))
        lap = [rest(A, q) for q in (-1, 1)]; seat = lambda dz=0, c=.14: HS(.022, .045, SZ+.046+dz, c=c, pole=(-.9, -.35, .1)); empty_ = A3((HMX, .12, .66)); moon = MD*30
        if n == 'call':          # she keeps half the seat for him: strokes it twice, asks, waits
            pat = .030*max(0, math.sin((T-.18)*TAU/.62))*(1-S(1.36, 1.46, T)); lk = empty_*(1-S(1.10, 1.45, T))+A3((-.55, 2.2, .80))*S(1.10, 1.45, T); K((-.02, 2.80-.10*S(0, 1.9, T), 1.02), (-.02, 0, .70), 60)
            go(A, T, (seat(pat), lap[1]), lean=.02+.008*br, tilt=-.13, look=lk, face=dict(smile=.52+.12*S(1.1, 1.5, T), brow=.35*bump(T, .95, 1.25, 1.6, 2.2), roll=-.10+.04*math.sin(T*2), blink=bl(T, 1.12), side=.15)); dress(T, tuck=.35); fill((HX, .1, .70), 1.45, side=-.4)
        elif n == 'moon':        # from behind: the moon, one girl, half a swing, one long shadow
            K((-.30+.05*u, -2.05, .98), (-.05, .4, .83), 31); go(A, T, (seat(), lap[1]), lean=-.03, tilt=-.06, look=moon, face=dict(smile=.4, roll=-.05)); dress(T, tuck=.35); fill((HX, 0, .70), .9, side=.7, col='#9db8ee', rim=1.2, rc='#dfe8ff')
        elif n == 'face':        # moonlight like something sweet on the face
            K((.52-.03*u, 1.28-.05*u, .74), (HX-.005, .02, .735), 60, (HX, .08, .72), 2.2); go(A, T, (seat(), lap[1]), lean=-.03, tilt=-.04, look=A3((.5, 3, 1.9)), face=dict(smile=.45+.25*S(2.7, 3.2, T), squint=.35*S(2.7, 3.1, T), blink=bump(T, 2.72, 2.92, 3.16, 3.34)*.96, roll=-.06, pitch=.06*S(2.7, 3.1, T))); dress(T, .10, tuck=.35); fill((HX, .1, .72), .9, side=-.4, rim=.8)
        elif n == 'comes':       # on the wall a second shadow walks in and sits down; the empty cushion sinks
            K((-.02-.05*S(3.4, 5.1, T), 2.72-.12*S(3.4, 5.1, T), 1.02), (-.04, 0, .695), 60); f_ = S(4.44, 4.74, T); lk = A3((.2, 2.6, 1.2))*(1-f_)+empty_*f_
            go(A, T, (seat(-.012*bounce, .14), lap[1]), lean=.015*bounce, tilt=-.05-.06*f_, look=lk, face=dict(smile=.45+.40*S(4.62, 5.0, T), brow=.75*bump(T, 4.42, 4.56, 4.8, 5.2), wide=.5*bump(T, 4.42, 4.54, 4.7, 5.0), squint=.4*S(4.75, 5.05, T), blink=bl(T, 3.72, 4.50), roll=-.05-.08*f_)); dress(T, tuck=.35); fill((HX, .1, .70), 1.45, side=-.4)
        elif n == 'grass':       # flowers where his feet should be
            K((-.44+.08*u, .98-.03*u, .30), (-.225, .06, .055), 48, (-.12, .18, .05), 4.); go(A, T, (seat(), lap[1]), look=empty_-A3((0, 0, .3)), tilt=-.08, face=dict(smile=.7), legs=.12*S(5.5, 6.4, T)); dress(T, tuck=.35); fill((0, .1, .10), .55, side=-.5, col='#dfe8ff')
        elif n == 'bloom':       # spring climbs the wall and the tree
            e = S(6.66, 8.7, T); K((.30-.34*e, 1.60+1.75*e, .62+.34*e), (.02-.03*e, 0, .70+.19*e), 40+4*e); lk = empty_*(1-S(6.9, 7.3, T))+A3((-.35, .9, 1.9))*S(6.9, 7.3, T); lk = lk*(1-S(8.35, 8.7, T))+empty_*S(8.35, 8.7, T)
            go(A, T, (seat(), lap[1]), lean=-.05*S(6.9, 7.4, T), tilt=-.05, look=lk, face=dict(smile=.80, open=.35*bump(T, 7.0, 7.4, 8.6, 9.0), brow=.5*bump(T, 6.9, 7.2, 7.8, 8.4), squint=.35, blink=bl(T, 8.40), roll=-.04), legs=.35*S(8.2, 9.0, T)); dress(T, .10+wind, tuck=.35); fill((HX, .1, .75), 1.45, side=-.4)
        else:                    # the lens rides on the swing, so it is the sky that rocks
            R_ = rotz(0) @ np.array(SW.piv.rotation_euler.to_matrix()); q = lambda p: A3((0, 0, ZP))+R_ @ (A3(p)-A3((0, 0, ZP))); rl = .085*math.sin((T-6.7)*2.55+.5)*S(9.1, 9.8, T); K(q((.0, 1.72, .52)), q((-.01, 0, .84)), 34, roll=rl)
            go(A, T, (seat(), H((SX+.030, .02, .53), (-.2, .3, 1), (1, .1, 0), .75, 'palm')), lean=-.06+.25*ang, tilt=-.02, look=q((-.25, 1.4, 1.1)), face=dict(smile=.95, open=.55, squint=.5, roll=-.05), legs=.7+1.0*ang); dress(T, .22+.8*ang, tuck=.35, g=.3); fill(q((HX, .1, .72)), 1.45, side=-.4)
        A.f.vis(); hidec(B.r, not show_b)
        if show_b: B.f.vis()
    def twice(t, T): up(t, T); up(t, T)
    return twice
SCENES = [world]
