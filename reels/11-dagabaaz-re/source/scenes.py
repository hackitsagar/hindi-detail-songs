"""दगाबाज़ रे. T = seconds of the supplied song. He talks, she sulks, round and round one tree;
each of them hides the same flower from yesterday. Her small bad mood is a cloud that changes owners."""
from stage11 import *
import path
from path import S, keys, camera, raw, END, SWAP, P as PO, OM, MS
def KK(T, *ks): return float(keys(T, *ks))
def bump(T, a, b, c, d): return S(a, b, T)*(1-S(c, d, T))
def bl(T, *ts): return max([0]+[1-abs(T-t)/.09 for t in ts if abs(T-t) < .09])
DZ = .10; Y0, Y1 = 31.72, 37.90                         # yesterday begins, yesterday ends
FA, FB = 2.75, 1.95                                     # where the chase stops
def lin(T, *ks): return float(np.interp(T, [k[0] for k in ks], [k[1] for k in ks]))
def track_a(T):
    """angle round the tree, radius, yaw, sitting 0..1, distance walked, pace"""
    if T < Y0:
        s = 1-S(10.12, 10.55, T); u = float(np.clip((T-10.52)/(12.72-10.52), 0, 1)); u = u*u*(3-2*u)*.35+u*.65; f = .55+(FA-.55)*u; w = S(10.5, 10.7, T)*(1-S(12.60, 12.76, T)); tg = -(f+pi/2); yw = KK(T, (0, -.98), (4.9, -.98), (5.6, -.82), (9.6, -.90), (10.2, -.75)) if T < 10.3 else -.75+(tg+.75)*S(10.3, 10.7, T); yw = yw+(-7.06-yw)*S(12.72, 13.02, T); return f, .40+.30*(1-s)+.17*S(10.5, 10.9, T), yw, s, .87*(f-.55), w
    if T < Y1:
        u = float(np.clip((T-Y0)/(34.75-Y0), 0, 1)); u = u if u < .85 else u-(u-.85)**2/.3; f = -.98+1.46*u/.925; return f, .96, -(f+pi/2)+2.05*S(35.95, 36.55, T), 0, .96*(f+.98), 1-S(34.4, 34.7, T)
    return .55, .40, KK(T, (38, -.80), (41.0, -.98), (41.6, -.90), (43.6, -.85), (46, -.72), (49.9, -.72), (50.4, -.98)), 1, 0, 0
def track_b(T):
    if T < Y0:
        s = 1-S(10.36, 10.72, T); u = float(np.clip((T-10.70)/(13.02-10.70), 0, 1)); f = -.55+(FB+.55)*u; w = S(10.68, 10.85, T)*(1-S(12.9, 13.04, T)); tg = -(f+pi/2); yw = KK(T, (0, .10), (1.3, .10), (1.9, -.55), (3.2, -.30), (4.9, -.30), (5.4, -.62), (10.2, -.62)); yw = yw+(tg-yw)*S(10.36, 10.8, T); yw = yw+(-3.92-yw)*S(12.95, 13.12, T); return f, .40+.30*(1-s)+.16*S(10.7, 11.1, T), yw, s, .86*(f+.55), w
    if T < Y1:
        u = float(np.clip((T-Y0)/(33.95-Y0), 0, 1)); f = 1.02-1.30*u; r = KK(T, (33.6, .69), (34.6, .80)); return f, r, (pi/2-f)+(4.55-(pi/2-f))*S(33.75, 34.25, T), 0, .69*(1.02-f), 1-S(33.7, 33.95, T)
    f = KK(T, (41.0, -.26), (41.75, -.55)); s = S(41.72, 42.15, T); return f, .74-.34*s, KK(T, (41.0, -1.28), (41.5, -5.2), (41.9, .62-TP_), (43.0, .62-TP_), (43.12, .30-TP_), (43.9, .62-TP_), (45.28, .62-TP_), (45.45, .22-TP_), (46.6, .30-TP_), (50, .10-TP_)), s, .72*abs(f+.26), bump(T, 41.05, 41.15, 41.65, 41.78)
TP_ = 2*pi
SKIES = dict(gold=(((0., '#f0a95c'), (.12, '#f6c787'), (.28, '#cfc7b0'), (.55, '#7faac6'), (.95, '#4a7bb0')), '#ffc98a', '#f0cfa6', 5.4, '#ffd6a2', .92, .42), rose=(((0., '#f28a4a'), (.12, '#f7ab74'), (.28, '#e8a094'), (.55, '#9582b4'), (.95, '#4c60a0')), '#ffa765', '#eab296', 5.0, '#ffb27c', .98, .34), morn=(((0., '#e6efef'), (.12, '#c6e0ec'), (.28, '#98c8e6'), (.55, '#5ea0d8'), (.95, '#3a7cc0')), '#fff0c8', '#cfe2ea', 5.6, '#fff0d2', 1.0, .85), dusk=(((0., '#d0745a'), (.12, '#a86a86'), (.28, '#5f5a98'), (.55, '#303c78'), (.95, '#151f48')), '#ff9a70', '#6d6494', 1.7, '#b9a6ea', .74, .55))
ORDER = [(0, 'gold'), (18.6, 'gold'), (23.6, 'rose'), (31.55, 'rose'), (31.95, 'morn'), (37.70, 'morn'), (38.05, 'dusk'), (49.95, 'dusk'), (50.75, 'gold')]
def mood_of_day(T):
    i = max(k for k, (t, _) in enumerate(ORDER) if t <= T); a = SKIES[ORDER[i][1]]; b = SKIES[ORDER[min(i+1, len(ORDER)-1)][1]]; t0 = ORDER[i][0]; t1 = ORDER[min(i+1, len(ORDER)-1)][0]; u = S(t0, t1, T) if t1 > t0 else 0; mx = lambda p, q: tuple(np.asarray(hexc(p))*(1-u)+np.asarray(hexc(q))*u); return [(p, mx(c, d)) for (p, c), (_, d) in zip(a[0], b[0])], mx(a[1], b[1]), mx(a[2], b[2]), a[3]*(1-u)+b[3]*u, mx(a[4], b[4]), a[5]*(1-u)+b[5]*u, a[6]*(1-u)+b[6]*u
def drainable(d):
    """his own copies of every material, each with a tap: 1 = all colour gone to clay"""
    v = []; C = {}
    for o in d.r.children_recursive:
        if o.type != 'MESH': continue
        for i in range(len(o.data.materials)):
            m = o.data.materials[i]
            if m is None: continue
            if m.name not in C:
                c = m.copy(); n, l = c.node_tree.nodes, c.node_tree.links; out = next(x for x in n if x.type == 'OUTPUT_MATERIAL'); src = out.inputs[0].links[0].from_socket; g = n.new('ShaderNodeBsdfDiffuse'); g.inputs[0].default_value = (.30, .29, .29, 1); x = n.new('ShaderNodeMixShader'); x.inputs[0].default_value = 0; l.new(src, x.inputs[1]); l.new(g.outputs[0], x.inputs[2]); l.new(x.outputs[0], out.inputs[0]); C[m.name] = c; v.append(x.inputs[0])
            o.data.materials[i] = C[m.name]
    return v
def world():
    cam, _, _ = reset([(0, '#f0c594'), (1, '#4a7bb0')], dict(col='#f0c594', start=7, end=62, amt=.62), .8); palette(); palette8(); mats9(); cloths9(); sk = surf.sky(); G = build(); A, B = her(), him()
    for d, mp in ((A, dict(kur9='kurT', dup9='dupR', dupe='dupG')), (B, dict(vest9='vestI', char9='chW', shirt9='shW'))):
        for o in d.r.children_recursive:
            if o.type == 'MESH':
                for i in range(len(o.data.materials)):
                    k = o.data.materials[i].name.split('.')[0]
                    if k in mp: o.data.materials[i] = M(mp[k])
    gm = Scarf(B, 'gamR', .40, 1); drain = drainable(B)
    CL, CB = Cloud(), Cloud(); WD = Words(); BU = Bulbul(); FL, F1, F2, FBk, FAh = Bloom(.050), Bloom(.034, A.f.h), Bloom(.034, A.f.h), Bloom(.046), Bloom(.046); SP = Dots('spark11', 22, 'spark'); FY = Dots('fly11', 46, 'fly'); PT = Flakes(110, 'pinkp', .016); PH = Flakes(16, 'hib', .012)
    pv, pf = lathe_d([(.0002, .040), (.006, .022), (.0125, .004), (.0135, -.006), (.009, -.016), (.0002, -.020)], 20); PR = add('pran', pv, pf, M('pran')); PHl = ball((.022, .022, .032), M('pranh'), (0, 0, 0), 18); PHl.data.materials.clear(); hm = bpy.data.materials.new('halo'); hm.use_nodes = True; n, l = hm.node_tree.nodes, hm.node_tree.links; n.clear(); lw = n.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .5; em = n.new('ShaderNodeEmission'); em.inputs[0].default_value = (1, .38, .05, 1); em.inputs[1].default_value = .9; tr = n.new('ShaderNodeBsdfTransparent'); x = n.new('ShaderNodeMixShader'); iv = n.new('ShaderNodeMath'); iv.operation = 'SUBTRACT'; iv.inputs[0].default_value = .75; l.new(lw.outputs['Facing'], iv.inputs[1]); l.new(iv.outputs[0], x.inputs[0]); l.new(tr.outputs[0], x.inputs[1]); l.new(em.outputs[0], x.inputs[2]); o_ = n.new('ShaderNodeOutputMaterial'); l.new(x.outputs[0], o_.inputs[0]); PHl.data.materials.append(hm); PHl.visible_shadow = PR.visible_shadow = False
    trail = add('ptrail', np.zeros((24*6, 3)), grid_faces(24, 6, True), M('pran')); trail.visible_shadow = False
    small = empty(); small.instance_type = 'COLLECTION'; small.instance_collection = G['W']
    for d in (A.r, B.r): [G['W'].objects.link(o) for o in (d, *d.children_recursive)]
    for o in (CL.o, *BU.r.children_recursive, BU.r): G['W'].objects.link(o)
    sun = light('SUN', (0, 0, 9), 5, '#ffc98c', .02); LI = [light('AREA', (0, 0, 2), 0, '#ffffff', .8) for _ in range(2)]; lamp = light('POINT', tuple(G['lamp']+A3((0, 0, -.02))), 0, '#ff9a48', .03); pl = light('POINT', (0, 0, 0), 0, '#ffb45a', .03); ml = light('POINT', (0, 0, 0), 0, '#ffd9a0', .05)
    for o in LI: o.data.use_shadow = False
    s_ = bpy.context.scene; s_.render.use_motion_blur = True; s_.render.motion_blur_shutter = .55; cam.rotation_mode = 'QUATERNION'; s_.frame_set(1)
    def key(o, paths, f): [o.keyframe_insert(p, frame=f) for p in paths]
    def linear(o):
        ac = o.animation_data.action
        for c in (ac.fcurves if hasattr(ac, 'fcurves') else [c for l in ac.layers for st in l.strips for b in st.channelbags for c in b.fcurves]):
            for k in c.keyframe_points: k.interpolation = 'LINEAR'
    def setcam(T, sm): l, R, lens = camera(T, sm); q = Matrix(R.tolist()).to_quaternion(); cam.location = tuple(l); cam.rotation_quaternion = q if q.dot(cam.rotation_quaternion) >= 0 else -q; cam.data.lens = lens
    def L(i, loc, tgt, e, col, size): o = LI[i]; o.location = tuple(loc); o.data.energy = e; o.data.color = hexc(col) if isinstance(col, str) else col; o.data.size = size; o.rotation_euler = (Vector(tuple(tgt))-Vector(tuple(loc))).to_track_quat('-Z', 'Y').to_euler()
    ST = {}
    def LW(d, p): o, yw = ST[d]; return o+d.sc*(rotz(yw) @ A3(p))
    def LD(d, v): return rotz(ST[d][1]) @ A3(v)
    def HB(d, p, f, n, c=.3, pole=None): return H(LW(d, p), LD(d, f), LD(d, n), c, 'palm', pole)
    def HU(d, s, p, *a, **k): return HB(d, (p[0], p[1], p[2]-.315*s), *a, **k)
    def seat_pose(d, T, trk, hands, lean, tilt, look, face, legs=0, **k):
        f, r, yw, s, dist, pace = trk; ps = PO(f, r, DZ*s); ST[d] = (ps, yw); f0 = [A3((q*.080, .02, .03)) for q in (-1, 1)]; f1 = [A3((-.048, .375+.10*legs, -.150+.05*legs)), A3((.055, .345-.04*legs, -.152))]; feet = None if s <= 0 else tuple((*(a*(1-s)+b*s), -.10*s-.25*legs*s) for a, b in zip(f0, f1))
        d.pose(T, *ps, yw, hands=hands(d, T, s), lean=lean+.22*bump(s, .05, .4, .6, .98), tilt=tilt, look=look, face=face, hip=(0, 0, -.315*s+.027*(1-s)*(1-.45*pace)), feet=feet, walk=(dist, .62*pace) if s <= 0 else (0, 0), knee=((-.10, 1, .5), (.10, 1, .5)) if s > 0 else ((-.12, 1, .15), (.12, 1, .15)), **k)
    def head_at(trk): f, r, yw, s = trk[:4]; return PO(f, r+.02*s, .775+(DZ-.148)*s)
    # ------------------------------------------------ hands
    def ha(d, T, s):
        up = 1-s; fist = HB(d, (-.075, .262, .520), (.35, 1, .05), (0, .05, -1), 1.02, (-.9, -.3, -.5)); opn = HB(d, (-.055, .285, .555), (.15, 1, .12), (0, .10, -1), .16, (-.9, -.3, -.5)); lap = HB(d, (.062, .262, .535), (-.55, 1, -.20), (.10, .1, 1), .30); side = HB(d, (-.235, .06, .80), (.05, .25, -1), (-1, .2, 0), 1.0); sw = .16*math.sin(TAU*track_a(T)[4]/.40)*track_a(T)[5]; side = side.off(LD(d, (0, sw*.5, .02*abs(sw)))); sid2 = HB(d, (.235, .06-sw, .80), (-.05, .25, -1), (1, .2, 0), .45)
        ear = HU(d, s, (.200, .045, 1.52), (-.25, .10, 1), (1, .1, .1), .25, (1, -.2, -.5)); flick = HU(d, s, (.30, .30, 1.20), (.6, .8, .35), (.3, -.5, .8), .15, (.8, -.3, -.6)); stop = HU(d, s, (.085, .47, 1.40), (.02, .10, 1), (0, -1, .1), .06, (.8, -.3, -.7)); chin = HU(d, s, (.060, .175, 1.40), (-.35, .15, 1), (.9, .4, .1), .80, (.8, .1, -.8)); hip_ = HU(d, s, (.225, .035, .93), (-.6, .75, -.2), (.7, .6, .3), .55, (1, -.5, 0)); ask = HU(d, s, (.075, .43, 1.02), (-.05, 1, .06), (0, .05, -1), .16, (.8, -.3, -.6)); cl2 = HU(d, s, (.060, .36, 1.06), (-.05, 1, .15), (0, .05, -1), .62, (.8, -.3, -.6)); toss = HU(d, s, (.10, .46, 1.20), (0, .9, .5), (0, .3, -1), .10, (.8, -.3, -.6)); hair_ = HU(d, s, (.165, .02, 1.60), (-.3, .1, 1), (.9, .2, .1), .4, (1, -.2, -.5)); lips = HU(d, s, (.050, .185, 1.375), (-.5, .1, .9), (.4, .9, .1), .55, (.8, .1, -.8))
        h0 = fist.mix(side, S(0, 1, up)) if 0 < up < 1 else side if up else fist
        if up and T > 32 and T < 38: h0 = None
        if T > 48: h0 = KF(T, [(48.45, fist), (48.95, opn), (49.62, opn), (49.95, fist)])
        if T < 10.12: h1 = KF(T, [(6.35, lap), (6.75, ear), (8.55, ear), (8.80, flick.off((0, 0, .02))), (9.02, flick.off(LD(d, (.06, .08, -.10)))), (9.5, lap)])
        elif T < Y0: h1 = KF(T, [(10.15, lap), (10.55, sid2), (12.62, sid2), (12.92, stop), (14.62, stop), (15.0, hip_), (15.5, chin), (16.3, chin), (19.4, chin), (19.8, chin), (22.8, chin), (23.4, sid2), (28.42, sid2), (28.80, ask), (30.95, ask), (31.22, cl2), (31.40, cl2), (31.56, toss), (31.8, sid2)])
        elif T < Y1: h1 = KF(T, [(33.2, None), (33.3, None)]) if T < 35.3 else KF(T, [(35.3, sid2), (36.1, hair_), (37.9, hair_)])
        else: h1 = KF(T, [(43.05, lap), (43.40, hair_), (43.85, lap), (45.36, lap), (45.62, lips), (46.5, lips), (47.0, lap)])
        return h0, h1
    def hb(d, T, s):
        up = 1-s; r = [HB(d, (q*.070, .262, .535), (-q*.55, 1, -.20), (q*.10, .1, 1), .30) for q in (-1, 1)]; sw = track_b(T)[4]; talk = [HU(d, s, (q*(.17+.03*math.sin(T*3+q)), .33, 1.02+.05*math.sin(T*4.1+q*1.3)), (q*.25, .9, .45), (q*.3, .2, -1), .22, (q*.8, -.4, -.5)) for q in (-1, 1)]; let = [HU(d, s, (q*.10, .36, 1.10+.02*math.sin(T*6)), (q*.2, .7, .75), (0, .5, -1), .15, (q*.8, -.4, -.5)) for q in (-1, 1)]; hrt = HU(d, s, (-.035, .185, 1.17), (.85, .1, .35), (0, 1, .1), .25, (-.9, 0, -.6)); bk = [HB(d, (q*.050, -.185, .86-.03*q), (-q*.9, -.05, -.25), (0, -1, -.1), .55, (q*1., -.7, 0)) for q in (-1, 1)]; run = [None, None]
        ex = .055*S(22.55, 23.1, T); cup = [H(OM+LD(d, (q*.050, ex-.012, -.034)), LD(d, (-q*.22, 1, .10)), LD(d, (q*.25, .05, -1)), .28, 'palm', (q*.8, -.4, -.6)) for q in (-1, 1)]; surr = [HB(d, (q*.24, .20, 1.42), (q*.12, .1, 1), (q*.1, -1, .1), .10, (q*.9, -.3, -.6)) for q in (-1, 1)]; hang = [HB(d, (q*.235, .05, .82), (0, .2, -1), (q, .1, 0), .45) for q in (-1, 1)]
        if T < 10.36: h = [KF(T, [(2.72, r[i]), (3.05, let[i].off((0, 0, -.12))), (3.55, let[i]), (4.6, let[i]), (5.0, talk[i]), (8.7, talk[i]), (9.10, hrt if i == 0 else r[1]), (9.8, hrt if i == 0 else r[1]), (10.2, r[i])]) for i in (0, 1)]
        elif T < 12.9: h = run if T > 10.72 else [r[i].mix(hang[i], S(10.36, 10.70, T)) for i in (0, 1)]
        elif T < Y0: h = [KF(T, [(12.9, hang[i]), (13.2, hang[i]), (13.92, hang[i]), (14.06, surr[i]), (14.7, surr[i]), (15.25, bk[i]), (18.95, bk[i]), (19.35, cup[i]), (26.6, cup[i]), (27.0, hang[i]), (29.55, hang[i]), (29.85, hrt if i == 0 else hang[1]), (30.6, hrt if i == 0 else hang[1]), (31.3, hang[i])]) for i in (0, 1)]
        elif T < Y1:
            g = H(CATCH-(0, 0, .030), LD(d, (.1, 1, .15)), (0, 0, -1), .30, 'palm', (-.8, -.4, -.6)); near = H(CATCH-A3((0, .02, .020)), LD(d, (.0, 1, .15)), (0, 0, -1), .40, 'palm', (-.8, -.4, -.6)); h1 = HB(d, (-.05, .30, 1.10), (.2, 1, .3), (0, .1, -1), .45, (-.8, -.3, -.6))
            h = [None, None] if T < 33.95 else [KF(T, [(33.95, hang[0]), (34.55, g), (35.10, g), (35.7, h1)]), hang[1]]
        elif T < 41.72:
            o_ = HB(d, (-.09, .42, 1.06), (.1, 1, .1), (0, .1, -1), .42, (-.8, -.3, -.6)); wv = HB(d, (.17+.10*math.sin(T*9), .34, 1.50), (.25*math.sin(T*9+.6), .15, 1), (0, -1, .1), .06, (.8, -.3, -.6)); q_ = HB(d, (.16, .34, 1.10), (.2, .9, .5), (0, .2, -1), .18, (.8, -.4, -.5)); h = [KF(T, [(39.9, o_), (40.6, o_.off((0, 0, -.06))), (41.2, hang[0])]), KF(T, [(37.95, wv), (39.15, wv), (39.45, q_), (40.3, q_), (40.9, hang[1])])]
        else: x = HB(d, (-.055, .215, 1.02), (.95, .25, .1), (0, 1, .15), .55, (-.9, .1, -.5)); y = HB(d, (.055, .235, .99), (-.95, .25, .1), (0, 1, .15), .55, (.9, .1, -.5)); h = [KF(T, [(41.72, hang[0]), (42.3, r[0]), (46.8, r[0])]), KF(T, [(41.72, hang[1]), (42.3, r[1]), (46.8, r[1])])]
        return tuple(h)
    CATCH = PO(.00, .86, .585); DROP0 = 33.62; DROP1 = 35.02
    st = dict()
    def up(t, T):
        T = min(T, END); sm = 23.475 < T < SWAP; l, R, lens = camera(T, sm); loc = l
        for f, t_ in ((0, T-1/30), (2, T+1/30), (1, T)): setcam(t_ if not (T > 23.475 and t_ < 23.48 and sm) else T, sm); key(cam, ('location', 'rotation_quaternion'), f)
        linear(cam); s_.frame_set(1); cam.data.clip_start = .004 if sm else .02
        # ---------------- time of day
        stops, glowc, hz, se, sc, kw, el = mood_of_day(T); az = .30 if not Y0 < T < Y1 else .95; rew = bump(T, 31.55, 31.75, 31.75, 31.98)+bump(T, 37.68, 37.85, 37.85, 38.05); sd = nrm((math.sin(az)*math.cos(el*.9), math.cos(az)*math.cos(el*.9), math.sin(el*.9)+.10+.0*rew)); sk(stops, tuple(nrm((sd[0], sd[1], sd[2]*.62))), glowc, .34, .9*(S(38, 39, T)*(1-S(49.9, 50.4, T))), T*1.0+30*S(31.5, 32.0, T)*(-1)+30*S(37.7, 38.05, T), kw); set_haze(hz, .95*kw+.1); sun.rotation_euler = Vector(-sd).to_track_quat('-Z', 'Y').to_euler(); sun.data.energy = se; sun.data.color = sc; ni = S(37.8, 38.1, T)*(1-S(50.0, 50.6, T)); G['kites'].set(T); lamp.data.energy = 5.5*ni*(1+.05*math.sin(T*19)); hidec(G['lant'], T < Y1)
        for i, q in enumerate(G['puffs']): k = [1, .55, .5, .6][i]*(S(23.3, 24.1, T) if i == 0 else S(19.6, 20.6, T))*(1-S(26.2, 26.9, T)); q.hide_render = k < .02 or (T > SWAP+.35 and i == 0); q.scale = (max(.01, k),)*3
        ta, tb = track_a(T), track_b(T); hA, hB = head_at(ta), head_at(tb)
        # ---------------- she
        away = PO(1.35, 2.2, 1.05); EB = hB+(0, 0, .0); mA = head_at(track_a(T))
        ask_ = LWp(ta, (.075, .43, 1.02)); fistp = LWp(ta, (-.06, .27, .54))
        lk = keys(T, (0, away), (4.0, away), (4.35, PO(.35, 1.5, .45)), (4.9, PO(.9, 2, .9)), (6.2, PO(1.0, 2, .95)), (7.0, PO(.45, 2, .95)), (8.7, PO(.3, 2, .85)), (9.4, away), (10.2, PO(1.8, 2, .7)), (12.7, PO(3.6, 1.6, .75)), (13.0, EB), (14.9, EB), (15.4, EB+(0, 0, .02)), (16.3, EB+A3((0, 0, -.10))), (16.9, PO(1.5, 1.1, .50)), (18.6, PO(1.4, 1.0, .52)), (19.3, OM), (19.9, OM+(0, 0, .08)), (23.0, OM+(0, 0, .12)), (26.9, OM+(0, 0, .12))) if T < 26.9 else keys(T, (26.9, OM), (27.25, EB+(0, 0, .02)), (28.4, EB), (29.9, EB-(0, 0, .12)), (30.6, ask_+(0, 0, .05)), (31.3, ask_+(0, 0, .05)), (31.55, EB)) if T < Y0 else keys(T, (32.4, PO(1.2, 2.2, .8)), (33.0, PO(.6, 1.2, .78)), (33.5, PO(1.4, 2.4, .8)), (35.9, PO(1.6, 2.4, .85)), (36.40, EB+A3((-.10, .42, .04))), (37.9, EB+A3((-.10, .42, .04)))) if T < Y1 else keys(T, (37.9, PO(1.1, 2, 1.0)), (39.0, PO(1.2, 2, 1.05)), (39.6, PO(1.4, 2, 1.25)), (41.2, PO(1.35, 2, 1.15)), (41.8, PO(1.0, 2, .9)), (42.3, PO(.45, 2.0, .80)), (42.98, PO(.42, 2.0, .80)), (43.10, PO(1.3, 2, 1.0)), (43.9, PO(1.2, 2, 1.1)), (44.5, PO(.30, 2.0, .80)), (45.32, PO(.28, 2.0, .80)), (45.44, PO(1.2, 2, 1.0)), (46.3, PO(.9, 2, .85)), (46.9, PO(.50, 2.2, .82)), (48.1, PO(.42, 2.2, .80)), (48.6, fistp), (49.55, fistp), (49.9, away))
        lx = KK(T, (41.7, 0), (42.05, -.95), (42.98, -.95), (43.08, .7), (43.7, .4), (44.3, -1), (45.32, -1), (45.42, .8), (46.2, .3), (46.75, -.2), (46.95, -.95), (48.2, -.95), (48.5, 0))+KK(T, (2.6, 0), (2.9, -.7), (3.7, -.7), (4.0, 0), (15.3, 0), (15.6, .5), (15.95, -.5), (16.3, 0)); 
        sm_ = KK(T, (0, .03), (4.1, .05), (4.5, .22), (5.0, .06), (13, .02), (19.2, .06), (20.2, .28), (23, .42), (26.6, .20), (27.02, .30), (27.32, .98), (28.6, .85), (30.4, .75), (31.4, .8), (32, .55), (36.2, .55), (36.8, .92), (37.8, .85), (37.92, .04), (41.7, .06), (42.4, .62), (42.98, .70), (43.1, .10), (43.6, .02), (44.3, .55), (45.3, .80), (45.44, .16), (45.8, .55), (46.7, .62), (48.0, .85), (49.6, .80), (49.95, .04)); pout = max(KK(T, (0, 1), (4.1, 1), (4.5, .3), (5.0, .9), (12, .8), (13, 1), (15, .5), (19, .4), (20, 0))*(T < 27), .9*bump(T, 37.9, 38.0, 41.5, 42.0), .9*bump(T, 43.05, 43.15, 43.7, 44.2), .9*S(49.8, 50.1, T))
        cross = max(1-S(4.2, 4.5, T)+.8*bump(T, 4.9, 5.3, 12.6, 12.9)+1.0*bump(T, 12.7, 13.0, 14.8, 15.3)+.45*bump(T, 15.2, 15.6, 18.9, 19.6), .6*bump(T, 37.9, 38.1, 41.4, 42), .5*bump(T, 43.06, 43.14, 43.7, 44.2), S(49.8, 50.1, T)); br = .85*bump(T, 19.7, 20.2, 23.0, 24.5)+.5*bump(T, 27.1, 27.5, 29.5, 30.3)+.6*bump(T, 30.6, 30.9, 31.4, 31.7)+.35*bump(T, 36.3, 36.7, 37.7, 37.9)+.5*bump(T, 43.06, 43.12, 43.6, 43.9)+.55*bump(T, 45.4, 45.48, 45.9, 46.3)+.3*bump(T, 46.8, 47.0, 48.1, 48.5); op = max(.38*bump(T, 19.8, 20.3, 22.6, 23.4), .30*bump(T, 27.2, 27.5, 28.5, 29.2), .30*bump(T, 30.8, 31.0, 31.5, 31.7), .9*max(0, math.sin(T*15))**1*.45*(bump(T, 10.6, 10.8, 12.2, 12.5)+bump(T, 12.7, 12.85, 14.2, 14.5)+bump(T, 14.95, 15.1, 17.6, 17.9))); cl = max(bl(T, 1.9, 3.75, 6.0, 9.6, 13.3, 15.75, 17.6, 20.6, 22.5, 28.1, 30.4, 34.2, 36.05, 40.2, 41.6, 43.09, 45.43, 46.6, 47.55, 49.75), .95*bump(T, 7.15, 7.3, 8.35, 8.5), .92*bump(T, 38.9, 39.05, 39.7, 39.95)); sq = .5*sm_*(sm_ > .5)+.30*bump(T, 15.3, 15.7, 18.6, 19.2)
        tl = KK(T, (0, .06), (2.6, .06), (4.3, .02), (5, .05), (10, .03), (15.2, .02), (16.2, -.07), (18.7, -.07), (19.6, 0), (27, 0), (27.5, .04), (31, .03), (36.2, 0), (36.8, .05), (37.85, .04), (38, .05), (42, .02), (46.8, .03), (49.9, .06)); ro = KK(T, (0, .10), (4.4, .02), (5, .10), (10.3, 0), (15.2, .04), (16.2, -.14), (18.7, -.14), (19.6, .05), (27.2, .02), (27.6, .13), (28.6, .10), (31, .06), (32, 0), (36.3, .04), (36.9, .13), (37.85, .12), (38, .08), (42, .04), (43, .06), (46.8, .10), (48.3, .06), (49.9, .10)); ln = KK(T, (0, -.03), (4.5, 0), (5, -.03), (10, 0), (12.8, -.02), (15.2, .02), (16.2, .06), (18.8, .06), (19.5, .03), (27.2, 0), (28.6, .03), (31.4, .02), (32, 0), (38, -.04), (42, 0), (47, .02), (48.5, .06), (49.6, .06), (49.9, -.03)); huff = .05*bump(T, 1.05, 1.2, 1.3, 1.6)+.05*bump(T, 9.3, 9.5, 9.6, 10); pt = .07*(cross if T < 12 or T > 37.9 else 0)+.0
        seat_pose(A, T, ta, ha, ln-huff, tl, lk, dict(smile=sm_, pout=pout, brow=br, bi=-.85*min(1, cross), blink=min(1, cl), squint=sq, open=op, roll=ro, pitch=pt, lx=lx, wide=.5*bump(T, 19.7, 20.0, 21.5, 22.5)+.6*bump(T, 43.05, 43.1, 43.4, 43.7)+.6*bump(T, 45.4, 45.46, 45.8, 46.1)), legs=.25*math.sin(T*3.2)*(bump(T, 42, 42.5, 46, 46.6)))
        wk = ta[5]; w_ = .05+.30*wk+.10*bump(T, 26.9, 27.2, 28.6, 29.5)+.12*bump(T, 36.0, 36.3, 37.0, 37.7); A.dress(T, None, 1, (.25*w_*math.sin(T*1.7)-.05, -w_*1.0), .30 if T < 36 else .15, .30*bump(T, 36.0, 36.25, 36.9, 37.8), sway=.4*wk*math.sin(TAU*ta[4]/.40)); A.f.vis(); hidec(A.r, False)
        # ---------------- he
        ea = hA; h_om = OM+(0, 0, .05); lk = keys(T, (0, PO(-.2, 2, .75)), (1.2, PO(-.1, 2, .75)), (1.7, ea+PO(0, .35)), (2.8, ea+PO(0, .35)), (3.2, PO(-.35, .9, .95)), (3.9, PO(.05, .7, .80)), (4.6, ea+PO(0, .3)), (9.0, ea+PO(0, .3)), (9.4, PO(-.6, 2.0, 1.5)), (10.1, ea+PO(0, .3)), (11, ea), (13.9, ea), (14.1, ea+(0, 0, .28)), (14.7, ea+(0, 0, .28)), (15.2, ea), (19.2, ea), (19.7, h_om), (20.6, h_om+(0, 0, .08)), (21.3, ea), (26.9, ea), (30.0, ea), (31.7, ea)) if T < Y0 else keys(T, (Y0, PO(.2, 2, .75)), (32.6, ea+(0, .15, 0)), (33.5, ea), (34.0, DROPP(T)), (35.4, CATCH), (35.9, CATCH), (36.35, ea), (37.9, ea)) if T < Y1 else keys(T, (37.9, ea), (40.4, ea), (40.9, PO(-.3, 1.1, .35)), (41.6, PO(-.8, 1.5, .4)), (42.95, PO(-.9, 1.5, .42)), (43.06, ea+PO(0, .30)), (43.75, ea+PO(0, .30)), (44.0, PO(-1.0, 1.6, .6)), (45.30, PO(-1.0, 1.6, .55)), (45.40, ea+PO(0, .25)), (46.7, ea+PO(0, .25)), (47.2, PO(-.8, 1.6, .7)), (49.9, PO(-.6, 1.6, .75)), (50.4, PO(-.2, 2, .75)))
        d_ = S(30.05, 30.75, T)*(1-S(31.55, 31.70, T)); [setattr(q, 'default_value', .92*d_) for q in drain]; sad = max(bump(T, 9.0, 9.3, 9.8, 10.2), S(39.9, 40.6, T)*(1-S(46.9, 47.6, T))*(.0 if 43.06 < T < 43.8 else 1)); tk = max(0, math.sin(T*16.5))*(bump(T, .30, .4, 2.4, 2.6)+bump(T, 2.8, 2.9, 4.8, 5.0)+bump(T, 5.0, 5.1, 9.4, 9.8)+bump(T, 19.5, 19.7, 24.0, 24.3)+bump(T, 27.0, 27.2, 29.6, 29.8)+bump(T, 37.95, 38.1, 40.6, 41)+bump(T, 41.8, 42, 42.9, 43)+bump(T, 44.3, 44.5, 45.2, 45.4)); smb = KK(T, (0, .5), (2.8, .7), (3.6, .95), (8.8, .7), (9.2, .15), (10.4, .5), (13.0, .5), (14.0, .1), (14.9, .35), (15.6, .85), (18.8, .85), (19.8, .6), (23, .7), (27.1, .35), (27.6, .85), (30, .7), (30.8, .55), (31.5, .55), (32, .5), (35.4, .8), (36.6, .95), (37.85, .95), (38, .6), (39.4, .3), (40.4, .02), (43.05, .05), (43.4, .15), (45.6, .10), (46.6, .3), (49.9, .5)); bob = .045*bump(T, 2.85, 3.0, 4.5, 4.8)*math.sin(T*11)
        seat_pose(B, T, tb, hb, KK(T, (0, .02), (1.8, .05), (5, .05), (9.1, -.03), (10.2, .04), (13.0, .02), (14.02, .02), (14.10, -.10), (14.7, -.07), (15.3, -.02), (19.4, .05), (23, .06), (27.2, .02), (34, .02), (34.6, .08), (35.4, .04), (36, .0), (38, .06), (39.5, .05), (40.5, .07), (42.2, .08), (46.8, .05), (50, .02)), .03*math.sin(T*2.1)*(T < 9)+bob, lk, dict(smile=smb, open=.42*tk, bi=.75*sad, brow=.5*bump(T, 1.5, 1.8, 4.8, 5.2)+.7*bump(T, 5.2, 5.6, 8.6, 9)+.9*bump(T, 13.95, 14.05, 14.5, 14.9)+.5*bump(T, 15.4, 15.7, 18.4, 18.9)+.4*bump(T, 27.2, 27.5, 28.6, 29)+.7*bump(T, 36.4, 36.7, 37.6, 37.9)+.6*bump(T, 38, 38.2, 39.5, 40), browl=.8*bump(T, 43.06, 43.2, 43.6, 43.8)+.8*bump(T, 45.4, 45.5, 46.3, 46.7), blink=min(1, max(bl(T, 1.4, 4.2, 7.6, 11.8, 13.6, 16.6, 18.1, 21.2, 23.3, 28.5, 34.4, 38.6, 42.6, 44.8, 47.5), .9*bump(T, 30.3, 30.6, 31.45, 31.6), bl(T, 36.95)*1.)), wide=.8*bump(T, 13.95, 14.03, 14.5, 14.8), roll=.06*math.sin(T*1.9)*(T < 9)+.10*bump(T, 27.3, 27.7, 28.8, 29.4)+.12*bump(T, 36.5, 36.9, 37.6, 37.85), pitch=0), legs=.30*math.sin(T*5.5)*bump(T, 2.8, 3.1, 4.6, 5.0))
        B.curl(T, 1.-.0*sad, .4*tb[5]); gm.set(T, .3*tb[5]*math.sin(TAU*tb[4]/.4), .3*tb[5]); B.f.vis(); hidec(B.r, False)
        # ---------------- the bad mood
        full = 1-S(27.12, 27.34, T); back = S(49.86, 50.12, T); cp = head_at(track_a(max(0, T-.13)) if T < Y0 else ta)+A3((0, 0, .235)); cp = cp+(hB-hA)*.52*bump(T, 13.55, 13.9, 14.35, 14.8)+(0, 0, .10*bump(T, 13.55, 13.9, 14.35, 14.8)); 
        if T < 27.5: CL.set(T, cp, (.80+.32*bump(T, .95, 1.18, 2.4, 3.2)+.25*bump(T, 12.7, 13.0, 14.6, 15.2)-.15*S(20, 22, T))*full, max(.35*(T < .9), bump(T, 1.05, 1.25, 4.0, 4.4), bump(T, 9.2, 9.5, 12.4, 12.8), .7*bump(T, 5.0, 5.3, 6.6, 7.1)), (hB+(0, 0, .11) if 13.96 < T < 14.30 else None), (1 if int(T*30) % 3 else .25), loc)
        else: CL.set(T, cp, 1.0*back, back, None, 0, loc)
        CB.set(T, hB+A3((0, 0, .235)), .95*S(41.75, 42.15, T)*(1-S(49.70, 49.90, T)), bump(T, 42.0, 42.3, 46.6, 47.4), None, 0, loc)
        P_, A_, k_ = [], [], []; Rr = random.Random(2)       # the cloud bursts into petals at her smile
        for i in range(110):
            a, e, v, w, sp = Rr.uniform(0, TAU), Rr.uniform(-.2, .8), Rr.uniform(.10, .55), Rr.uniform(0, TAU), Rr.uniform(.7, 1.3); u = max(0, T-27.14); c = head_at(track_a(27.2))+(0, 0, .235); g = 1-math.exp(-3.2*u); P_.append(c+A3((math.cos(a)*v*g+.03*math.sin(T*3+w), math.sin(a)*v*g, e*.30*g-.115*sp*u*min(1, u*1.2)))); A_.append(w+T*3*sp); k_.append((T > 27.14)*S(27.12, 27.25, T)*(1-S(31.2, 31.7, T))*sp*1.1)
        PT.set(P_, A_, k_)
        # ---------------- his words
        W_, D_, f_, k_ = [], [], [], []; mou = hB+PO(tb[0]*.2, .10, -.03)
        def flock(i, t):
            q = random.Random(i+50); t0 = 5.05+.235*i; m0 = head_at(track_b(t0))+A3((.05, .09, -.04)); u = (t-t0)/1.35; ha_ = head_at(track_a(t)); ph = i*TAU/14*3+t*(2.2+.3*q.random()); orb = ha_+A3(((.17+.05*q.random())*math.cos(ph)*1.15, (.17+.05*q.random())*math.sin(ph), .02+.10*math.sin(ph*1.3+i)+.05*(q.random()-.5)))
            if u < 0: return m0, 0, 0
            e = ease(0, 1, u); p = m0*(1-e)+orb*e+A3((0, .12*math.sin(pi*min(1, u)), .10*math.sin(pi*min(1, u)))); fl = 1.; k = ease(0, .25, u)
            tf = 8.98+.045*i; gx = PO(.55+q.uniform(-.55, .45), .74+q.uniform(-.10, .28), .022)
            if t > tf: v = min(1, (t-tf)/.62); p0 = flock(i, tf)[0] if t > tf+1e-6 else p; p = p0*(1-v)+gx*v; p[2] = p0[2]*(1-v*v)+gx[2]*v*v+(.06*abs(math.sin(min(1, max(0, (t-tf-.62)/.35))*pi)) if t > tf+.62 else 0); fl = 1-v
            tr = 10.65+.07*i; tb_ = track_b(max(0, t-.16*(i+2)-.05)); 
            if t > tr: v = ease(tr, tr+.6, t); fo = track_b(t-.105*(i+2.2))[0]; pp = PO(fo, .90+.05*math.sin(i*2.1), .42+.05*math.sin(t*5+i)+.02*(i % 3)); p = gx*(1-v)+pp*v; fl = v
            if t > 14.0: v = ease(14.0, 14.7, t); p = p+A3((q.uniform(-.8, .8), q.uniform(-.8, .3), .9+.8*q.random()))*v*1.6; k = k*(1-ease(14.35, 14.9, t))
            return p, fl, k
        if 5 < T < 15:
            for i in range(14): p, a, k = flock(i, T); p2 = flock(i, T-.03)[0]; W_.append(p); D_.append((p-p2) if np.linalg.norm(p-p2) > .002 else (math.cos(i), math.sin(i), 0)); f_.append(a); k_.append(k)
            WD.set(T, W_, D_, f_, k_)
        else: WD.o.hide_render = True
        # ---------------- the songbird: from his open hands to her side, and just as cross
        s0 = PO(.02, .40, SZ+.012); a0 = LWp(tb, (0, .44, .90)); u = S(3.55, 4.30, T); pb = a0*(1-u)+s0*u+A3((.06*math.sin(pi*u), .20*math.sin(pi*u), .10*math.sin(pi*u))); hop = abs(math.sin((T-10.9)*7)); 
        if 10.6 < T < 20: v = S(10.6, 11.0, T); f = track_a(max(10.52, T-.42))[0] if T < 13 else track_a(12.72)[0]-.42; pb = s0*(1-v)+PO(f if T < 13 else FA-.42+.0*T, .66, .02+.05*hop*(T < 13.0))*v; yb = -.75*(1-v)+(-(f+pi/2))*v; fly = .8*v*(T < 13.0)*hop
        elif T < Y0: f = FA-.42; pb = PO(f, .66, .02) if T > 10.6 else pb; yb = (KK(T, (3.5, -1.4), (4.3, -1.3), (4.75, -.95)) if T < 10.6 else -(f+pi/2)); fly = u*(1-u)*4 if T < 5 else 0
        elif T < Y1: pb = PO(.10, 1.0, 1.05)+A3((.5*math.cos(T*1.1), .3*math.sin(T*1.1), .05*math.sin(T*3))); yb = T*1.1; fly = 1.
        else: pb = s0; yb = KK(T, (41, -.75), (42.0, -.2), (42.98, .1), (43.1, -.8), (43.9, -.6), (44.5, -.1), (45.35, .1), (45.45, -.9), (46.5, -.6), (49.8, -.4), (50.2, -.95)); fly = 0
        BU.set(T, pb, yb, fly, max(0, math.sin(T*4.1))**6 if fly < .1 else 0, (3.15 < T < 26) or (T > 37.9))
        # ---------------- his life in two palms
        gk = S(19.62, 20.75, T); gk = gk*(1+.12*math.sin(pi*min(1, max(0, (T-19.62)/1.13)))); small.hide_render = not 19.6 < T < SWAP; small.scale = (MS*max(.01, gk),)*3; small.location = tuple(OM+LDt(tb, (0, .055*S(22.55, 23.1, T), 0))*(1 if T < 23.47 else 1)); ml.location = tuple(OM+(0, 0, .30)); ml.data.energy = .55*gk*(T < SWAP)
        # ---------------- the flower of yesterday, and its twin
        two = Y0 < T; F1.set((.128, -.035, .345), (.75, .35, .55), 1, 0, Y0 < T < DROP0); F2.set((.150, -.060, .290), (.85, .1, .35), 1, 1.3, Y0 < T < Y1)
        FBk.set(LWp(tb, (.02, -.215, .905)), LDt(tb, (.15, -.8, .6)), 1.0, 0, 13.2 < T < 19.3)
        if Y0 < T < Y1:
            if T < DROP1: FL.set(DROPP(T), (.5*math.sin(T*5), 1, .5+.4*math.cos(T*4)), 1., T*3, T >= DROP0)
            else: g_ = B.grip(0); FL.set(g_[0]-g_[1][:, 2]*.020, -g_[1][:, 2]*.7+(0, .9, 0), 1, 0, True)
        elif Y1 <= T < 42.2: g_ = B.grip(0); FL.set(g_[0]-g_[1][:, 2]*.020+(0, 0, .012), -g_[1][:, 2]*.6+(0, .9, .2), 1-.25*S(39.9, 40.8, T), 0, T < 41.6)
        else: FL.set((0, 0, -3), on=False)
        k = S(48.55, 49.0, T)*(1-S(49.62, 49.85, T)); g_ = A.grip(0); FAh.set(g_[0]-g_[1][:, 2]*.012+(.012, .016, .022*k), (.50, .72, .62), .15+.85*k, .6*k, 48.5 < T < 49.86)
        Q, a_, k_ = [], [], []
        for i in range(16): u = max(0, T-39.75-.05*i); p = LWp(tb, (-.09, .44, 1.06)); Q.append(p+A3((.05*math.sin(i*2.4+T*2), .05*math.cos(i*1.7), -.10*u-.12*u*u))); a_.append(i+T*3); k_.append((u > 0)*(1-S(41.0, 41.6, T))*1.)
        PH.set(Q, a_, k_)
        # ---------------- his breath: out of his chest, into her palm, tossed back
        ch = LWp(tb, (0, .17, 1.12)); hd = LWp(ta, (.075, .44, 1.09)); path_ = lambda u: ch*(1-u)+hd*u+A3((0, 0, .13*math.sin(pi*u))); u = S(30.0, 30.95, T)*(1-S(31.52, 31.70, T)); on = 29.80 < T < 31.72; pp = path_(u)+A3((0, 0, .004*math.sin(T*6))); k = S(29.80, 30.05, T); PR.hide_render = PHl.hide_render = trail.hide_render = not on; PR.location = PHl.location = tuple(pp); fk = 1+.10*math.sin(T*23)+.06*math.sin(T*37); PR.scale = (k*.95, k*.95, k*fk*1.1); PHl.scale = (1.5*k*fk,)*3; pl.location = tuple(pp+A3((0, 0, .02))); pl.data.energy = 1.5*k*on*fk
        gl_ = S(48.55, 49.0, T)*(1-S(49.62, 49.85, T)); ey = bump(T, 46.4, 46.9, 48.2, 48.6)
        if T > 45: q = hA+nrm(loc-hA)*.42+(0, 0, .16) if ey > 0 else A3(FAh.o.location)+(.09, .13, .14); pl.location = tuple(q); pl.data.energy = 1.1*ey+.9*gl_
        if on: us = np.linspace(max(0, u-.38*(bump(T, 30.05, 30.3, 30.75, 31.05)+.001)), u, 24); setv(trail, tube_v(A3([path_(q) for q in us])+(0, 0, -.004), np.linspace(.0002, .0045, 24), 6))
        # ---------------- a glance crosses the air; stars and fireflies
        Q, r_ = [], []
        for i in range(22):
            if 36.4 < T < 37.9: t0 = 36.62+.040*i; u = (T-t0)/.62; e0 = hA+LDt(ta, (0, 0, 0))+nrm(hB-hA)*.09+(0, 0, .02); e1 = LWp(tb, (0, .16, 1.10)); v = min(1, max(0, u)); Q.append(e0*(1-v)+e1*v+A3((0, .02*math.sin(i*2.1)*math.sin(pi*v), (.05+.03*math.sin(i*3.7))*math.sin(pi*v)))); r_.append(.010*(.5+.5*math.sin(i*5.1)**2)*(0 < u < 1)*math.sin(pi*v)**.5)
            elif 46.6 < T < 48.6: u = ((T-46.75)*.9+i*.137) % 1; c = hA+nrm(l-hA)*.10; Q.append(c+R @ A3(((-.12 if i % 2 else .12)*(1+.4*math.sin(i*3.1)), .06*math.sin(i*1.9)+.05*u, .0))); r_.append(.0055*math.sin(pi*u)*bump(T, 46.7, 47.0, 48.2, 48.5)*(.5+.5*math.sin(i*4.3)**2))
            elif 48.5 < T < 49.95: u = ((T-48.6)*.8+i*.137) % 1; Q.append(A3(FAh.o.location)+A3((.055*math.cos(i*2.4), .055*math.sin(i*2.4), .01+.10*u))); r_.append(.0050*math.sin(pi*u)*bump(T, 48.7, 49.0, 49.55, 49.8))
            else: Q.append((0, 0, -3)); r_.append(0)
        SP.set(Q, r_, R); Q, r_ = [], []
        for i in range(46): q = random.Random(i); f = q.uniform(0, TAU); r = q.uniform(.8, 2.6); Q.append(PO(f+.12*math.sin(T*.7+i), r+.12*math.sin(T*.5+i*2), .25+q.random()*1.1+.10*math.sin(T*.9+i*3))); r_.append((.0075+.003*q.random())*ni*max(0, math.sin(T*(1.1+q.random())+i*2.3))**1.5)
        FY.set(Q, r_, R)
        # ---------------- soft fill that follows the lens
        at = A3(raw(T)[1]); 
        if sm: at = OM+(0, 0, .1)
        else: at = A3((at[0], at[1], .70))
        v = raw(T)[0]-raw(T)[1]; v[2] = 0; v = nrm(v); sd_ = np.cross(v, (0, 0, 1)); face_sun = float(v @ nrm((sd[0], sd[1], 0))); e = (2.3-1.1*face_sun)*(1+.55*bump(T, 18.8, 19.8, 31.3, 31.8))*(1+.35*ni)*(1-.45*bump(T, 46.4, 46.8, 48.2, 48.6)); wide = max(0, min(1, (cyl_d(T)-3)/3)) if not sm else 0; L(0, at+v*1.15+sd_*.75+A3((0, 0, .32)), at, e*(1-.4*wide), '#ffe6cc' if ni < .5 else '#ffe2d2', 1.0); L(1, at-v*1.0-sd_*.8+A3((0, 0, .75)), at, 2.0, sc, .6); cam.data.dof.use_dof = False
    def cyl_d(T): return float(path.cyl(T)[1])
    def LWp(trk, p): f, r, yw, s = trk[:4]; return PO(f, r, DZ*s)+.48*(rotz(yw) @ A3(p))-A3((0, 0, .48*.0))
    def LDt(trk, v): return rotz(trk[2]) @ A3(v)
    HQ = head_at(track_a(DROP0))+A3((.02, .03, .07))
    def DROPP(T): u = float(np.clip((T-DROP0)/(DROP1-DROP0), 0, 1)); q = HQ*(1-u)+CATCH*u; return q+A3((.05*math.sin(u*9)*(1-u), .05*math.sin(u*6)*(1-u), .10*math.sin(pi*u*.8)*(1-u)))
    def twice(t, T): up(t, T); up(t, T)
    return twice
SCENES = [world]
