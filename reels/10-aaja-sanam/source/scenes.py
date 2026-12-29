"""आजा सनम. T = seconds of the supplied song. One girl, a swing for two; he exists only as a shadow the moon draws.
Everything on the swing is posed in the swing's own space, so the swing can leave the ground with her."""
from stage10 import *
import path
from path import S, keys, off, ang, camera, END
STEP = 5.22                                        # spring begins under his feet
def KK(T, *ks): return float(keys(T, *ks))
def bump(T, a, b, c, d): return S(a, b, T)*(1-S(c, d, T))
def bl(T, *ts): return max([0]+[1-abs(T-t)/.09 for t in ts if abs(T-t) < .09])
HX, HMX, DZ = .165, -.165, .10                     # her place, his place, height of a seated figure's origin
BACK = 27.26                                       # the instant the dream lets go
def shade():
    m = bpy.data.materials.new('shade10'); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.clear(); d = n.new('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value = (.012, .014, .022, 1); t = n.new('ShaderNodeBsdfTransparent'); x = n.new('ShaderNodeMixShader'); l.new(t.outputs[0], x.inputs[1]); l.new(d.outputs[0], x.inputs[2]); o = n.new('ShaderNodeOutputMaterial'); l.new(x.outputs[0], o.inputs[0]); return m, x.inputs[0]
def world():
    cam, _, _ = reset([(0, '#38507a'), (1, '#0d1730')], dict(col='#465672', start=9, end=70, amt=.55), .8); palette(); palette8(); mats9(); cloths9(); sk = surf.sky(); G = build(STEP); SW = G['sw']; A, B = her(), him()
    A.r.parent = SW.r; B.r.parent = SW.r; sm_, sa = shade(); bk = [B.r, *B.r.children_recursive]
    for o in bk:
        if o.type == 'MESH':
            for i in range(len(o.data.materials)): o.data.materials[i] = sm_
    def him_seen(v):
        for o in bk: o.visible_camera = v; o.visible_glossy = o.visible_diffuse = o.visible_transmission = False
    him_seen(False)
    sun = light('SUN', (0, 0, 9), 4.5, '#a9c4ff', .012); LI = [light('AREA', (0, 0, 2), 0, '#ffffff', .6) for _ in range(3)]; lamp = light('POINT', tuple(G['lamp']+A3((0, .03, .02))), .8, '#ff9440', .02); pl = light('POINT', (0, 0, 0), 0, '#fff0c0', .03)
    for o in LI: o.data.use_shadow = False
    SKY = [(p, hexc(c)) for p, c in ((0., '#6f86a8'), (.12, '#4d6890'), (.28, '#2f4670'), (.55, '#1c2c52'), (.95, '#111b3a'))]
    HT, HG, TR, HV = Heart(), HangStars(), Trails(), Heaven(SW); HT.r.parent = HT.th.parent = HT.l.parent = SW.r; pl.parent = SW.r; mo = G['moon']; m0 = A3(mo.location); mr = add('moonrope', *merge([tube_d(np.array([(q*2.3, 0, 2.6), (q*2.3, 0, 45)]), .055, 6) for q in (-1, 1)])[:2], M('rope10'), parent=mo); mr.visible_shadow = False
    SPR = M('earth').node_tree.nodes['spring']; glow('honey', '#ffe0a0', 2.6); glow('pearl', '#ffdc94', 1.7); pearl = ball(.0185, M('pearl'), (0, 0, 0), 28, parent=SW.r); pearl.visible_shadow = False; dv, df = lathe_d([(.0002, .032), (.0040, .020), (.0085, .006), (.0110, -.006), (.0085, -.017), (.0002, -.021)], 18); drop = add('drop', dv, df, M('honey'), parent=SW.r); beam = add('beam', np.zeros((30*6, 3)), grid_faces(30, 6, True), M('honey'), parent=SW.r); beam.visible_shadow = drop.visible_shadow = False
    glow('tear', '#e8f2ff', 1.5); tear = ball((.0050, .0030, .0072), M('tear'), (0, 0, 0), 14, parent=A.f.h); s_ = bpy.context.scene; s_.render.use_motion_blur = True; s_.render.motion_blur_shutter = .55; cam.rotation_mode = 'QUATERNION'; s_.frame_set(1)
    def key(o, paths, f): [o.keyframe_insert(p, frame=f) for p in paths]
    def linear(o):
        ac = o.animation_data.action
        for c in (ac.fcurves if hasattr(ac, 'fcurves') else [c for l in ac.layers for st in l.strips for b in st.channelbags for c in b.fcurves]):
            for k in c.keyframe_points: k.interpolation = 'LINEAR'
    def swing(T): SW.piv.location = tuple(A3((0, 0, ZP))+off(T)); SW.piv.rotation_euler = (ang(T), ROLL(T), 0)
    def ROLL(T): bounce = math.exp(-max(0, T-4.72)*3.2)*math.sin(max(0, T-4.72)*11)*(T > 4.72); return .012*bounce+.040*bump(T, 8.9, 9.8, 13.3, 14.4)*math.sin((T-6.7)*1.6)
    def setcam(T): l, R, lens = camera(T); q = Matrix(R.tolist()).to_quaternion(); cam.location = tuple(l); cam.rotation_quaternion = q if q.dot(cam.rotation_quaternion) >= 0 else -q; cam.data.lens = lens
    def L(i, loc, tgt, e, col='#ffe2c0', size=.8): o = LI[i]; o.location = tuple(loc); o.data.energy = e; o.data.color = hexc(col); o.data.size = size; o.rotation_euler = (Vector(tuple(tgt))-Vector(tuple(loc))).to_track_quat('-Z', 'Y').to_euler()
    ST = {}
    def put_(d, x, y, z, yaw=0): ST[d] = (A3((x, y, z)), yaw)
    def LW(d, p): o, yw = ST[d]; return o+d.sc*(rotz(yw) @ A3(p))
    def HS(x, y, z, f=(0, 1, -.12), n=(0, 0, 1), c=.16, pole=None): return H((x, y, z), f, n, c, 'palm', pole)
    def rest(d, q): return H(LW(d, (q*.062, .262, .535)), (-q*.55, 1, -.20), (q*.10, .1, 1), .30, 'palm')
    def go(d, T, hands=(None, None), lean=0, look=None, face={}, legs=0, **k):
        o, yw = ST[d]; kw = dict(hip=(0, 0, -.315), feet=((-.045, .40+.16*legs, -.060+.10*max(0, legs), -.15-.5*legs), (.050, .36+.16*legs, -.070+.10*max(0, legs), -.15-.5*legs)), knee=((-.10, 1, .5), (.10, 1, .5))); kw.update(k); d.pose(T, *o, yw, hands=hands, lean=lean, look=look, face=face, **kw)
    def him_(T):
        """walks along the wall from the right, turns, sits; then only small living movements"""
        a = S(4.02, 4.34, T); d = float(np.clip((T-3.30)/(4.18-3.30), 0, 1)); x = -.86+(HMX+.86)*d; s_ = S(4.32, 4.74, T); y = .27*(1-S(4.24, 4.66, T)); put_(B, x, y, .018*(1-s_)+DZ*s_, -pi/2*(1-a)-.22*a); dn = bump(T, 13.8, 14.6, 17.0, 17.8); fl = S(26.1, 26.6, T)
        if s_ <= 0: B.pose(T, *ST[B][0], ST[B][1], walk=((x+.86), .70*(1-S(4.10, 4.24, T))), lean=.03, face=dict(smile=.3))
        else:
            r = [rest(B, q) for q in (-1, 1)]; t_ = S(4.86, 5.12, T); r[1] = r[1].mix(HS(.018, .035, SZ+.050, c=.25), t_) if t_ > 0 else r[1]; f0 = [A3((q*.080, .02, .03)) for q in (-1, 1)]; f1 = [A3((q*.080, .33, -.11)) for q in (-1, 1)]; ft = [tuple(a_*(1-s_)+b_*s_) for a_, b_ in zip(f0, f1)]; ft = tuple((*p, -.2*s_) for p in ft)
            go(B, T, tuple(r), lean=.30*bump(T, 4.27, 4.50, 4.54, 4.84)+.02, tilt=.05*t_+.13*dn+.05*math.sin((T-13.9)*2.6)*dn, look=(HX, .10, .74) if t_ > .2 else None, face=dict(smile=.4, roll=.12*dn), hip=(0, 0, -.315*s_), feet=ft)
    # ---- her acting, one continuous line of keys in the swing's space
    seat = lambda x=.022, dz=0, c=.14: HS(x, .045, SZ+.046+dz, c=c, pole=(-.9, -.35, .1)); EM = A3((HMX, .12, .66)); FAR = A3((-.55, 2.2, .80)); MO = A3((MD*30)); CUP = A3((.045, .27, .66))
    cup = H(CUP, (-.15, 1, .10), (0, .05, -1), .30, 'palm', (-.9, -.2, -.6)); star_ = A3((.40, .20, 1.03))
    def heart(T):
        """position, scale, tilt, glow, beat"""
        j = bump(T, 20.35, 20.7, 21.9, 22.4); p = keys(T, (17.95, (.165, .115, .62)), (18.55, (.10, .27, .70)), (19.05, (.030, .185, .765)), (20.10, (.030, .185, .765)), (20.45, (-.09, .22, .92)), (21.75, (-.10, .24, 1.00)), (22.15, (-.14, .30, 1.12)), (22.65, (.0, .20, .52)), (23.55, (.0, .20, .54)), (24.05, (.0, .22, 1.02)), (26.9, (.0, .10, 1.00)), (27.5, (.02, .10, .96)), (28.05, (.02, .16, .92)), (28.62, (.05, .27, .56)), (28.95, (.03, .27, .57)), (29.45, (-.20, .22, 1.02)), (29.8, (-.24, .20, 1.08)), (30.45, (HMX-.02, .02, .74)), (33.45, (HMX-.02, .02, .74)), (34.05, (HMX, .02, .312)))
        p = p+j*A3((.13*math.sin(T*7.3), .04*math.sin(T*5), .10*abs(math.sin(T*8.6))-.04)); st = bump(T, 29.3, 29.6, 29.9, 30.3); p = p+st*A3((.010*math.sin(T*31), 0, .010*math.sin(T*26)))+A3((0, 0, .006*math.sin(T*2.6)))*(T < 33.6)
        w = bump(T, 18.95, 19.1, 19.9, 20.1); return p, S(17.95, 18.35, T)*(1-S(35.2, 35.8, T)), (0, .5*j*math.sin(T*9)+.25*w*math.sin(T*10)-.35*st, .4*math.sin(T*1.7)*(1-w)), KK(T, (18, 1.), (24, 1.), (27, .9), (28.5, .55), (34, .42)), max(0, math.sin(T*TAU*1.25))**3*(1+j)
    def hands_(T, hp):
        lap = [rest(A, q) for q in (-1, 1)]; pat = .030*max(0, math.sin((T-.18)*TAU/.62))*(1-S(1.36, 1.46, T)); pat2 = .026*max(0, math.sin((T-34.25)*TAU/.70))*S(34.25, 34.35, T)*(1-S(35.6, 35.7, T)); s0 = seat(dz=pat); pull = H(A3((.035, .25, .62))+(hp-A3((-.05, .22, .85)))*.42, (.1, .55, .85), (-.3, 1, -.4), .80, 'palm'); down = H((.035, .26, .47), (-.1, .8, .5), (-.2, .9, -.3), .82, 'palm'); reach = HS(-.150, .11, .43, (-.55, .8, .12), (0, 0, 1), .22, (-.9, -.35, .1)); low = seat(.022, pat2)
        h0 = KF(T, [(1.90, s0), (2.40, cup), (3.95, cup), (4.38, seat()), (20.05, seat()), (20.42, pull), (22.18, pull), (22.62, seat(.018)), (27.6, seat(.018)), (28.10, pull), (28.62, down), (28.95, down), (29.42, pull), (29.86, pull), (30.55, reach), (31.40, reach), (31.80, seat()), (34.0, seat()), (34.24, low)])
        rope = H((SX+.030, .02, .53), (-.2, .3, 1), (1, .1, 0), .75, 'palm'); chest = H((HX+.006, .135, .615), (-1, .25, .25), (0, 1, .1), .22, 'palm', (.9, -.1, -.6)); up_ = H(star_-(0, 0, .05), (.1, .3, 1), (.2, -1, .2), .35, 'palm')
        h1 = KF(T, [(9.0, lap[1]), (9.46, rope), (13.4, rope), (13.86, lap[1]), (17.7, lap[1]), (18.05, chest), (18.8, chest), (19.2, lap[1]), (23.5, lap[1]), (23.88, rope), (25.10, rope), (25.42, up_), (25.75, up_), (26.15, rope), (26.95, rope), (27.40, lap[1])]); return (h0, h1)
    def up(t, T):
        T = min(T, END); D = T < BACK; o3 = off(T); fly = 23.7 < T < 27.5; l, R, lens = camera(T); loc = l-o3; an = ang(T); dance = bump(T, 10.95, 11.6, 13.2, 13.7); dip = S(4.58, 4.78, T)*(1-S(BACK-.1, BACK, T))+.35*S(33.95, 34.15, T)*(1-S(35.2, 35.8, T))
        SW.set(T, 0, 0, dip)
        for f, t_ in ((0, T-1/30), (2, T+1/30), (1, T)): swing(t_); key(SW.piv, ('location', 'rotation_euler'), f); setcam(t_); key(cam, ('location', 'rotation_quaternion'), f)
        linear(cam); linear(SW.piv); s_.frame_set(1)
        # the moon, its light, and the sky
        ph = .30*(dance*math.sin((T-11.0)*2.2)); big = 1+2.1*S(25.9, 26.5, T)*(1-S(27.12, 27.5, T)); mo.location = tuple(m0+o3+A3((15*math.sin(ph)-3.9*(big-1), 0, 15*(1-math.cos(ph))+4.0*S(10.9, 11.3, T)*(1-S(13.4, 13.8, T))-2.1*(big-1)))); mo.scale = (big,)*3; mr.hide_render = not 10.9 < T < 13.9
        md = nrm(A3(mo.location)-l); sk(SKY, tuple(md), hexc('#b9d0ff'), .22, .0, 0, .55)
        sd = nrm(MD+A3((.13*bump(T, 13.8, 14.3, 15.2, 16)*math.sin((T-13.9)*2.6), 0, 0))); sun.rotation_euler = Vector(-sd).to_track_quat('-Z', 'Y').to_euler(); HG.set(T, S(10.75, 11.6, T)*(1-S(13.45, 13.9, T)), 1.); TR.set(T, .85*S(15.2, 16.4, T)*(1-S(17.2, 17.7, T))); G['stars'].o.hide_render = False
        G['stars'].set(T, .75*bump(T, 8.9, 9.9, 10.8, 11.2)*math.sin((T-6.7)*2.55)); G['stars'].o.location = (0, 0, float(o3[2])); G['stars'].o.hide_render = 15.6 < T < 17.4
        lit = 1+.05*math.sin(T*17)+.04*math.sin(T*29+1); lamp.data.energy = 1.5*lit; G['fl'].scale = (1, 1, lit); behind = bool(loc[1] < -.35) or (24.6 < T < 27.45); [setattr(o, 'hide_render', behind) for o in G['back'] if o is not G['grow'][1].o]
        for g in G['grow']: g.set(T if D else 0)
        if behind: G['grow'][1].o.hide_render = True
        SPR.outputs[0].default_value = (KK(T, (5.4, 0), (7.6, 2.0), (9.0, 16.), (10, 30)) if D else 0)+.0
        G['petals'](T if D else 0, 7.15); near = bump(T, 25.0, 25.4, 25.95, 26.2); HV.set(T, 23.85 < T < 27.45, bump(T, 23.35, 23.75, 27.1, 27.3), near, star_+A3((0, 0, .012)))
        # honey of the moon: one bright drop runs down a thread of light into her palm
        u = float(np.clip((T-2.02)/(2.90-2.02), 0, 1))**1.7; src = A3((.62, 7.0, 2.62)); pq = CUP+A3((-.004, .004, .030)); cur = lambda k: src*(1-k)+pq*k+A3((0, 0, -.55))*k*(1-k); on = 1.98 < T < 3.98; drop.hide_render = beam.hide_render = not on; pearl.hide_render = not 2.90 < T < 3.98
        if on:
            k = u; land = S(2.90, 3.05, T); gone = S(3.55, 3.95, T); drop.location = tuple(cur(k)); drop.scale = tuple(A3((1.7+.5*land, 1.7+.5*land, 1.7-.7*land))*(1-land+.001)*(1+2.2*(1-k))); pearl.location = tuple(pq+A3((0, 0, .003*math.sin(T*5)))); pearl.scale = (max(.01, land*(1-gone)*(1+.05*math.sin(T*9))),)*3; K_ = np.linspace(max(0, k-.55)*(1-land)+land*.999, k, 30); setv(beam, tube_v(A3([cur(x) for x in K_]), np.linspace(.0010, .0036, 30)*(1-land)*(1+2.0*(1-K_))+1e-5, 6))
        pl.location = tuple(CUP+A3((0, .05, .07))); pl.data.energy = .75*S(2.80, 3.05, T)*(1-S(3.55, 4.05, T))
        # him
        a_ = 1-S(27.04, 27.20, T); HIM = __import__('os').environ.get('HIM'); a_ = float(HIM) if HIM else a_; show_b = 3.2 < T < 27.2 and HIM != '0'; sa.default_value = a_; him_seen(25.95 < T < 27.2 and HIM != '0' and bool(loc[1] < -.8)); hidec(B.r, not show_b)
        if show_b: him_(T); B.f.vis()
        # her
        hp, hk, hr, he, hb = heart(T); yaw = KK(T, (1.75, .42), (2.15, .15), (3.0, .25), (4.1, .42), (8.9, .42), (9.5, .30), (10.9, .30), (11.3, .15), (13.5, .15), (13.95, .38), (17.2, .30), (17.8, .22), (22.15, .20), (22.55, .52), (23.6, .45), (24.1, .26), (25.9, .20), (26.3, .12), (27.95, .12), (28.35, .28), (30.0, .42), (31.5, .40), (31.95, .26), (33.4, .26), (33.7, .42)); put_(A, HX, 0, DZ, yaw)
        lk = keys(T, (1.10, EM), (1.42, FAR), (1.80, FAR), (2.15, (1.0, 5, 2.4)), (2.80, (.3, 1.6, .95)), (3.05, CUP+(0, .1, .0)), (3.62, CUP+(0, .25, .10)), (4.0, (.2, 2.6, 1.0)), (4.62, (.0, 2.4, 1.0)), (4.92, EM), (6.95, EM), (7.35, (-.35, .9, 1.9)), (8.6, (-.25, 1.4, 1.4)), (10.8, (-.25, 1.4, 1.1)), (11.4, (1.2, 5, 3.0)), (13.4, (1.2, 5, 3.0)), (13.95, EM), (15.4, EM), (16.2, (-.3, 1.2, 2.0)), (17.6, (.05, 1.2, .72)), (18.1, (.10, .60, .62)), (18.6, (.10, .60, .70)), (19.1, (.45, 1.6, .80)), (20.0, (.45, 1.6, .74)), (20.4, (-.1, .5, 1.1)), (22.2, (-.2, .6, 1.4)), (22.55, EM), (23.6, EM), (24.0, (-.1, .9, 1.6)), (24.9, (-.2, .8, 1.35)), (25.25, star_), (25.8, star_), (26.3, (.6, 5, 1.5)), (26.75, EM+(0, .05, .02)), (27.35, EM+(0, .05, 0)), (27.8, (.4, 4, 1.5)), (28.3, (.05, .45, .50)), (28.95, (.03, .5, .56)), (29.4, (-.25, .6, 1.25)), (30.1, (-.25, .5, 1.0)), (30.5, EM-(0, 0, .12)), (31.5, EM-(0, 0, .16)), (32.0, (-.10, 1.6, .60)), (32.7, (-.15, 1.6, .52)), (33.3, (-.3, 1.6, .74)), (33.75, EM-(0, .02, .32)), (34.5, EM-(0, 0, .30)), (35.2, FAR))
        sm = KK(T, (.9, .52), (1.5, .64), (2.3, .45), (3.1, .72), (4.0, .5), (4.95, .55), (5.2, .88), (10, .95), (11.3, .7), (14, .85), (17.5, .6), (18.4, .55), (19.3, .75), (20.4, .9), (22.2, .85), (22.7, .6), (24.4, .9), (25.6, .95), (26.4, .75), (27.0, .35), (27.4, .15), (28.4, .26), (28.95, .30), (29.5, .06), (31.5, .06), (32.0, .10), (33.2, .16), (34.2, .30), (35.3, .50))
        op = max(.35*bump(T, 7.1, 7.5, 8.6, 9.0), .55*bump(T, 9.2, 9.6, 10.8, 11.2), .25*bump(T, 15.4, 15.9, 16.8, 17.3), .45*bump(T, 20.4, 20.7, 21.8, 22.2), .35*bump(T, 24.1, 24.5, 25.8, 26.2), .12*bump(T, 29.3, 29.5, 29.8, 30.1)); br = max(.35*bump(T, .95, 1.25, 1.6, 2.2), .75*bump(T, 4.78, 4.95, 5.2, 5.7), .5*bump(T, 6.9, 7.2, 7.8, 8.4), .55*bump(T, 18.05, 18.4, 18.8, 19.2), .5*bump(T, 24.1, 24.6, 25.8, 26.2)); bi = max(.55*bump(T, 26.95, 27.3, 28.2, 28.6), .75*bump(T, 29.2, 29.6, 34.0, 35.0)); cl = max(bl(T, 1.12, 4.55, 6.2, 8.75, 10.35, 14.2, 18.75, 21.3, 23.1, 25.05, 28.35, 29.15, 30.9, 32.05, 34.6), .96*bump(T, 3.30, 3.50, 3.86, 4.08), .92*bump(T, 19.35, 19.5, 19.85, 20.05), .94*bump(T, 14.55, 14.75, 15.4, 15.7), .94*bump(T, 32.62, 32.86, 33.05, 33.28)); sq = KK(T, (3.0, 0), (3.4, .35), (4.2, 0), (5.3, .35), (9.6, .5), (11.2, .3), (17.5, .2), (20.6, .45), (22.3, .2), (24.6, .4), (26.4, .25), (27.2, 0)); wd = .45*bump(T, 4.80, 4.95, 5.05, 5.3)
        listen = bump(T, 18.8, 19.15, 20.0, 20.3); tl = KK(T, (1.7, -.13), (2.2, -.05), (4.3, -.05), (5.1, -.11), (9.3, -.05), (13.6, -.03), (14.3, -.12), (17.2, -.10), (17.8, -.04), (22.2, -.03), (22.7, -.09), (24.2, -.03), (26.3, -.07), (27.3, -.03), (29.9, -.03), (30.5, -.09), (31.5, -.09), (31.9, -.03), (33.7, -.08)); ro = KK(T, (1.8, -.10), (2.2, -.05), (4.9, -.10), (9.5, -.05), (14.2, -.14), (17.2, -.08), (17.9, -.03), (18.9, .13), (20.0, .13), (20.4, -.03), (22.7, -.10), (24.2, -.03), (26.6, -.13), (27.3, -.04), (30.6, -.10), (31.6, -.04), (34.0, -.11)); lg = KK(T, (8.2, 0), (9.2, .7), (10.8, .7), (11.4, .3), (13.8, .15), (20.2, .12), (20.7, .4), (22.1, .4), (22.6, .1), (23.7, .4), (24.3, .5), (26, .3), (27.2, 0))+an*KK(T, (8.6, .2), (9.4, 1.), (13.4, .9), (14.4, .3))
        ln = KK(T, (1.8, .02), (2.2, -.02), (6.9, .0), (7.4, -.05), (9.3, -.06), (13.4, -.05), (14, .0), (20.4, -.02), (21.2, -.06), (22.2, -.04), (22.7, .03), (24, -.05), (26, -.04), (27.4, .03), (28.7, .05), (29.5, -.02), (30.6, .06), (31.5, .06), (32, .02))+.25*an+.006*math.sin(T*1.5)
        hs_ = hands_(T, hp); go(A, T, hs_, lean=ln, tilt=tl, look=lk, face=dict(smile=sm, open=op, brow=br, bi=bi, blink=cl, squint=sq, wide=wd, roll=ro+.02*math.sin(T*1.6), pitch=.05*bump(T, 3.3, 3.5, 3.9, 4.1)-.05*bump(T, 32.6, 32.9, 33.1, 33.4)), legs=lg)
        w = .05+.12*bump(T, 9.2, 9.8, 13.2, 13.9)+.16*bump(T, 23.8, 24.3, 26.0, 26.6)+.05*bump(T, 6.9, 7.4, 8.8, 9.2)-.18*an*(1-S(9, 9.6, T))+.8*an*bump(T, 9.0, 9.6, 13.2, 13.9); g_ = max(.3*bump(T, 9.2, 9.8, 13.2, 13.9), .35*bump(T, 24, 24.4, 25.9, 26.4)); A.dress(T, None, 1, (-w*(1+.3*math.sin(T*1.7)), -abs(w)*.7*(1+.2*math.sin(T*2.3))), .35, g_)
        A.f.vis(); hidec(A.r, False); hw = A.grip(0) if hk > .02 and (T > 20.0) else None; HT.set(hp, hk, None if hw is None else hw[0], hr, he*(.45 if T < 30 else .35), hb, T > 33.5)
        # a tear, the same colour as the drop of moonlight
        q = float(np.clip((T-32.95)/.85, 0, 1)); tear.hide_render = not 32.90 < T < 34.0; z = .204-.080*q**1.3; x = -.060-.008*q; tear.location = (x, float(A.f.Y((x, z)))+.0022+.006*S(0, .4, q), z); k = S(32.9, 33.05, T)*(1-S(33.75, 34.0, T)); tear.scale = (max(.01, k),)*3
        # soft fill that follows the lens
        F = keys(T, (9.0, (HX, .1, .70)), (9.5, (HX, .1, .72))); at = SW_pt(F, T); v = l-at; v[2] = 0; v = nrm(v); sd_ = np.cross(v, (0, 0, 1)); beh = S(-.2, -1.0, loc[1]); side = KK(T, (1.8, -.4), (2.2, .6), (3.0, -.4)); e = 1.45*(1-beh)+.55*beh; e *= KK(T, (3.3, 1), (3.6, .85), (4.2, 1), (17.4, 1), (18, .72), (20.1, .72), (20.5, 1), (31.6, 1), (32, .70), (33.3, .70), (33.8, 1)); wide = float(np.linalg.norm(v)); L(0, at+v*1.1+sd_*side*1.1+A3((0, 0, .27)), at, e*1.21, '#ffe0c4' if beh < .5 else '#9db8ee', .99); L(1, at-v*.9-sd_*.7+A3((0, 0, .6)), at, 1.3*beh+.5, '#cfdcff', .5); LI[2].data.energy = 0
        cam.data.dof.use_dof = False
    def SW_pt(p, T): R_ = path.rx(ang(T)); return A3((0, 0, ZP))+off(T)+R_ @ (A3(p)-A3((0, 0, ZP)))
    def twice(t, T): up(t, T); up(t, T)
    return twice
SCENES = [world]
