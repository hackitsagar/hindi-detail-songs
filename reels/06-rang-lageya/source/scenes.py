"""Reel 06 - Rang lageya. One unbroken take: broken quay -> self-building bridge -> waking street -> heart-shaped city ->
waves of sunlight -> clock-tower square -> living colour. update(u, T), T = seconds."""
import os
from people import *
import path as PT
from path import sm, deck
HERE = os.path.dirname(os.path.abspath(__file__)); TAU = 2*pi
PAL = ['#f2a65a', '#e8697d', '#4fb3b0', '#f4cf6b', '#9a86d6', '#f08a5d', '#7cc6a4', '#5d9fd6', '#f3a9b8', '#e3c08f']; ROOF = ['#c4503c', '#2f7f8c', '#8a4a9c', '#d97a34', '#3f6fae', '#b33f62']
def back(x, k=1.5): x = min(1, max(0, x))-1; return 1+(k+1)*x**3+k*x*x                      # settles with a small overshoot
def mix(a, b, t): return tuple(lerp(p, q, t) for p, q in zip(a, b))
def objcol(name, var=.10, **k):
    """painted surface whose hue comes from the object's own colour"""
    m = mat(name, '#ffffff', var=var, **k); n, l = m.node_tree.nodes, m.node_tree.links; p = n[m['bsdf']]; o = n.new('ShaderNodeObjectInfo'); x = n.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1
    l.new(n[m['ramp']].outputs[0], x.inputs[6]); l.new(o.outputs['Color'], x.inputs[7]); l.new(x.outputs[2], p.inputs['Base Color']); return m
def life_group():
    """Shared by every surface: grey-blue sleep -> first awakening (R1) -> living colour (R2) with a wet bright rim."""
    g = bpy.data.node_groups.new('LIFE', 'ShaderNodeTree'); I = g.interface; I.new_socket('Color', in_out='INPUT', socket_type='NodeSocketColor'); I.new_socket('Tint', in_out='INPUT', socket_type='NodeSocketFloat'); I.new_socket('Color', in_out='OUTPUT', socket_type='NodeSocketColor'); I.new_socket('Rim', in_out='OUTPUT', socket_type='NodeSocketColor'); I.new_socket('RimE', in_out='OUTPUT', socket_type='NodeSocketFloat')
    n, l = g.nodes, g.links; gi, go = n.new('NodeGroupInput'), n.new('NodeGroupOutput'); ge = n.new('ShaderNodeNewGeometry'); V = {}
    def val(k, v): q = n.new('ShaderNodeValue'); q.name = k; q.outputs[0].default_value = v; V[k] = q.outputs[0]; return q.outputs[0]
    def ma(op, a, b=None, c=None, clamp=False):
        q = n.new('ShaderNodeMath'); q.operation = op; q.use_clamp = clamp
        for i, x in enumerate((a, b, c)):
            if x is None: continue
            if isinstance(x, (int, float)): q.inputs[i].default_value = x
            else: l.new(x, q.inputs[i])
        return q.outputs[0]
    def dist(cx, cy):
        s = n.new('ShaderNodeVectorMath'); s.operation = 'SUBTRACT'; l.new(ge.outputs['Position'], s.inputs[0]); s.inputs[1].default_value = (cx, cy, .5); q = n.new('ShaderNodeVectorMath'); q.operation = 'LENGTH'; l.new(s.outputs[0], q.inputs[0]); return q.outputs['Value']
    nz = n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = .55; nz.inputs['Detail'].default_value = 4; l.new(ge.outputs['Position'], nz.inputs['Vector']); wob = ma('MULTIPLY_ADD', nz.outputs[0], 4.2, -2.1)
    w1 = ma('MULTIPLY_ADD', ma('SUBTRACT', val('R1', 0), ma('ADD', dist(0, -14.6), wob)), .30, .0, True); e2 = ma('SUBTRACT', val('R2', -3), ma('ADD', dist(0, -1), wob)); w2 = ma('MULTIPLY', e2, 1.6, clamp=True)
    s = ma('ADD', ma('MULTIPLY_ADD', w1, val('A1', .5), val('A0', .10)), 0); sat = ma('MULTIPLY_ADD', w2, ma('SUBTRACT', 1.12, s), s)
    bw = n.new('ShaderNodeRGBToBW'); l.new(gi.outputs[0], bw.inputs[0]); cb = n.new('ShaderNodeCombineColor')
    for i, k in enumerate((.60, .68, .80)): l.new(ma('MULTIPLY', ma('POWER', bw.outputs[0], .9), k), cb.inputs[i])
    x = n.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.clamp_factor = False; l.new(sat, x.inputs[0]); l.new(cb.outputs[0], x.inputs[6]); l.new(gi.outputs[0], x.inputs[7]); 
    n2 = n.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = .30; l.new(ge.outputs['Position'], n2.inputs['Vector']); r = n.new('ShaderNodeValToRGB'); l.new(n2.outputs[0], r.inputs[0]); cr = r.color_ramp; cr.elements[0].position = .32; cr.elements[1].position = .68; cr.elements[0].color = (*hexc('#ff3f86'), 1); cr.elements[1].color = (*hexc('#25c4c0'), 1)
    for p, c in ((.44, '#ff9a2e'), (.55, '#ffd84a')): e = cr.elements.new(p); e.color = (*hexc(c), 1)
    l.new(r.outputs[0], go.inputs[1]); y = n.new('ShaderNodeMix'); y.data_type = 'RGBA'; l.new(ma('MULTIPLY', w2, gi.outputs[1]), y.inputs[0]); l.new(x.outputs[2], y.inputs[6]); l.new(r.outputs[0], y.inputs[7]); l.new(y.outputs[2], go.inputs[0]); a = ma('MULTIPLY', ma('ABSOLUTE', ma('SUBTRACT', e2, .5)), 1.0); rim = ma('POWER', ma('SUBTRACT', 1, ma('MULTIPLY', a, .75), clamp=True), 2.); l.new(ma('MULTIPLY', rim, val('RE', 1.5)), go.inputs[2]); return g, V
def enliven(g, skip):
    for k, m in MATS.items():
        if k in skip or 'bsdf' not in m: continue
        n, l = m.node_tree.nodes, m.node_tree.links; p = n[m['bsdf']]; b = p.inputs['Base Color']; q = n.new('ShaderNodeGroup'); q.node_tree = g; q.inputs[1].default_value = {'road': .62, 'cobble': .62, 'pave': .50, 'quay': .35, 'trim': .30}.get(k, 0)
        if b.is_linked: l.new(b.links[0].from_socket, q.inputs[0])
        l.new(q.outputs[0], b); l.new(q.outputs[1], p.inputs['Emission Color']); l.new(q.outputs[2], p.inputs['Emission Strength'])
def heart(s=.88, n=120): t = np.linspace(0, TAU, n, endpoint=False); return np.stack([16*np.sin(t)**3, 13*np.cos(t)-5*np.cos(2*t)-2*np.cos(3*t)-np.cos(4*t)], 1)*s
def inside(x, y, P): a, b = P, np.roll(P, -1, 0); c = (a[:, 1] > y) != (b[:, 1] > y); return bool(np.sum(c & (x < (b[:, 0]-a[:, 0])*(y-a[:, 1])/(b[:, 1]-a[:, 1]+1e-9)+a[:, 0])) % 2)
def mesh(d, mats, name='m', smoothf=True):
    o = add(name, d[0], d[1], mats, smoothf, mi=d[2] if len(d) > 2 else None); me = o.data; bpy.data.objects.remove(o); return me
def paint(o, c): o.color = (*hexc(c), 1); return o
def arch_d(w, h, t, d, n=18, half=0):
    """gate arch in the XZ plane; half=-1/+1 keeps one side"""
    parts = []; s = h-w/2
    for sd in (-1, 1):
        if half and sd != half: continue
        parts += [box_d(t, d, s, (sd*(w/2+t/2), 0, s/2)), box_d(t*1.35, d*1.2, .12, (sd*(w/2+t/2), 0, .06)), box_d(t*1.3, d*1.2, .09, (sd*(w/2+t/2), 0, s))]; A = np.linspace(0, pi/2, n//2+1)
        for a, b in zip(A[:-1], A[1:]): m = (a+b)/2; parts.append(xf(box_d(t, d, (w/2+t/2)*(b-a)*1.02), (sd*(w/2+t/2)*math.cos(m), 0, s+(w/2+t/2)*math.sin(m)), (0, -sd*m, 0)))
    return merge(parts)[:2]
class Eyes:
    """bead eyes with lids; set(open, look)"""
    def __init__(s, h, lash=False, hero=0):
        s.b = []; s.l = []; bead = mat('bead', '#130c10', .06, .1, 3, 0, spec=.8, haze=False); R_ = .026
        for q in (-1, 1):
            e = empty((q*.056, .151, .234), (0, 0, -q*.30), parent=h)
            if q != hero: b = ball((R_, R_*.72, R_*1.08), bead, (0, 0, 0), 18, parent=e); k = ball((.0052, .004, .0062), glow('catch', '#ffe6bd', 1.1), (-.008, .0165, .010), 8, parent=e); s.b.append((b, k))
            v, f = ball_d((R_*1.16, R_*(.9 if q != hero else 1.12), R_*1.2), 20); v = np.asarray(v); f = [tuple(x) for x in f if min(v[list(x)][:, 2]) > -.001]; l = empty(parent=e); add('lid', v, f, M('skin'), parent=l)
            if lash:
                P = [tube_d(np.array([(R_*1.12*math.sin(a), R_*.92*math.cos(a), 0), (R_*1.75*math.sin(a+.12*q), R_*1.5*math.cos(a), .004)]), np.array([.0013, .0004]), 5) for a in np.linspace(-1.15, 1.15, 9)]; P.append(tube_d(np.array([(R_*1.17*math.sin(a), R_*.93*math.cos(a), 0) for a in np.linspace(-1.4, 1.4, 14)]), np.full(14, .0018), 5)); v, f, _ = merge(P); add('lash', v, f, M('hair'), parent=l)
            s.l.append(l); tube([(q*.056+.030*c, .163-.022*abs(q*.056+.03*c)/.09, .284+.007*(1-c*c)) for c in np.linspace(-1, 1, 7)], .0045 if lash else .0065, M('hair'), 5, parent=h)
    def set(s, o=1, lx=0, lz=0):
        for l in s.l: l.rotation_euler = (lerp(-1.05, .42, o), 0, 0)
        for b, k in s.b: b.location = (lx*.006, 0, lz*.006); k.location = (-.008+lx*.006, .0165, .010+lz*.006)
def blink(t, *at): return 1-sum(math.exp(-((t-a)/.075)**2) for a in at)
class Walker:
    """The traveller: feet planted by inverse kinematics, knees bend, arms swing, scarf and kurta trail."""
    def __init__(s, sc=.5):
        s.r, _, s.h = him((0, 0, 0), 0, sc, vest='maroon', kurta='ochre', legs=False, seed=12); s.L = []; s.sc = sc
        for q in (-1, 1): s.L.append((q, tube(spline([(0, 0, .7), (0, .02, .4), (0, 0, .1)], 14), .062, M('ivory'), 10, parent=s.r), ball((.06, .125, .05), M('dark'), (0, 0, 0), 14, parent=s.r)))
        s.k = [o for o in s.r.children if o.name.startswith('kurta')][0]; s.kv = np.array([v.co[:] for v in s.k.data.vertices]); s.sf = add('scarf', np.zeros((16*5, 3)), grid_faces(16, 5), M('scarf'), parent=s.r); s.sf.modifiers.new('s', 'SOLIDIFY').thickness = .018
        tube([(.115*math.cos(a), .10*math.sin(a)-.005, 1.415+.02*math.sin(2*a)) for a in np.linspace(0, TAU, 20)], .045, M('scarf'), 8, parent=s.r)
        ball((.17, .10, .20), M('bag'), (.0, -.22, 1.04), 16, parent=s.r); [tube([(q*.13, .13, 1.30), (q*.17, -.06, 1.35), (q*.11, -.2, 1.18)], .016, M('dark'), 6, parent=s.r) for q in (-1, 1)]
    def pose(s, T, x, y, z, yaw, d, spd, hop=0, hands=None, head=(0, 0), lean=0):
        st = .46; ph = d/s.sc/(2*st); w = min(1, spd/.55); bob = .03*w*math.cos(4*pi*ph)+hop; s.r.location = (x, y, z+bob*s.sc); s.r.rotation_euler = (-.07*w-lean, .02*w*math.sin(TAU*ph), yaw)
        for q, leg, foot in s.L:
            p = (ph+(.5 if q > 0 else 0)) % 1
            if p < .5: fy, fz, tilt = st*(.5-2*p), 0, 0
            else: k = (p-.5)*2; e = k*k*(3-2*k); fy, fz, tilt = st*(-.5+e), .17*math.sin(pi*k), -.55*math.sin(TAU*k)*(1-k*.4)
            fy *= w; fz = fz*w-bob*(hop == 0)+.05*(hop > .02)*(1 if q > 0 else 2.2); A = np.array([q*.085, fy, .05+fz]); H = np.array([q*.085, 0, .72]); v = A-H; D = min(.665, np.linalg.norm(v)); b = math.sqrt(max(1e-4, .34**2-(D/2)**2)); u = v/np.linalg.norm(v); K_ = H+u*D/2+np.array([0, -u[2], u[1]])*b; setv(leg, tube_v(spline([H, K_, H+u*D], 14), .062, 10)); foot.location = A+np.array([0, .035, -.0]); foot.rotation_euler = (tilt*w, 0, 0)
        V = s.kv.copy(); k = np.clip((1.0-V[:, 2])/.55, 0, 1); V[:, 1] += k*(.05*w*np.sin(TAU*2*ph+V[:, 0]*8)-.05*w); V[:, 0] *= 1+.05*k*w*np.sin(TAU*2*ph); setv(s.k, V); sw = .26*w*math.sin(TAU*ph)
        if hands is None: hands = ((-.27, .05+sw, .80+.05*abs(sw)), (.27, .05-sw, .80+.05*abs(sw)), 0)
        l, r, m = hands; bl = lambda a, b: tuple(lerp(p, q, m) for p, q in zip(a, b)); ARMS[s.r.name][0](bl((-.27, .05+sw, .80+.05*abs(sw)), l)); ARMS[s.r.name][1](bl((.27, .05-sw, .80+.05*abs(sw)), r)); s.h.rotation_euler = (head[0]+.03*w*math.sin(2*TAU*ph), 0, head[1])
        U = np.linspace(0, 1, 16); wv = .35+.65*w; S = []
        for i, u in enumerate(U):
            for v in np.linspace(-1, 1, 5): S.append((.12+.10*u+.05*u*math.sin(T*3.1+u*5), -.09-u*(.30+.42*wv)+.04*u*math.sin(T*4+u*7), 1.40-u*(.62-.46*wv)+v*(.05+.035*u)+.05*u*math.sin(T*4.6-u*8)))
        setv(s.sf, S)
def wheel_d(r, w, spokes=8):
    a = np.linspace(0, TAU, 25); P = [tube_d([(0, r*.86*math.cos(q), r*.86*math.sin(q)) for q in a], r*.15, 6)+(0,), (*xf(lathe_d([(.01, -w/2), (r*.24, -w/2), (r*.24, w/2), (.01, w/2)], 12), rot=(0, pi/2, 0)), 1)]
    for i in range(spokes): P.append((*tube_d([(0, 0, 0), (0, r*.8*math.cos(TAU*i/spokes), r*.8*math.sin(TAU*i/spokes))], r*.05, 5), 1))
    return merge(P)
class Vehicle:
    def __init__(s, kind, col):
        s.r = empty(); s.b = empty(parent=s.r); P = M('paint'); D, G, C = M('dark'), M('chrome'), M('canopy'); s.w = []; s.kind = kind
        if kind == 'auto':
            paint(box((.58, .92, .30), P, (0, -.05, .30), .10, parent=s.b), col); paint(box((.40, .34, .34), P, (0, .44, .32), .12, parent=s.b), col); paint(box((.62, .84, .10), C, (0, -.06, .88), .05, parent=s.b), '#f4c33c')
            v, f, _ = merge([box_d(.03, .03, .46, (x, y, .64)) for x in (-.27, .27) for y in (-.42, .30)]+[box_d(.54, .02, .03, (0, .31, .50)), box_d(.50, .16, .26, (0, -.32, .56))]); add('p', v, f, D, False, s.b); W = [(0, .54, .13), (-.27, -.34, .13), (.27, -.34, .13)]; hl = [(0, .62, .42)]
        else:
            paint(box((.62, 1.30, .26), P, (0, 0, .29), .10, parent=s.b), col); paint(box((.54, .66, .26), P, (0, -.06, .52), .11, parent=s.b), col); v, f, _ = merge([box_d(.545, .50, .15, (0, -.06, .53)), box_d(.44, .67, .14, (0, -.06, .53))]); add('g', v, f, M('glassd'), False, s.b); v, f, _ = merge([box_d(.60, .05, .05, (0, y, .20)) for y in (-.67, .67)]); add('bm', v, f, G, False, s.b); box((.44, .40, .10), M('wood'), (0, -.08, .70), .02, parent=s.b); R = random.Random(3); fk = [flower_mesh('mari', .2, R), flower_mesh('pink', .2, R)]
            for i in range(12): inst(fk[i % 2], s.b, (R.uniform(-.17, .17), -.08+R.uniform(-.15, .15), .70), (R.uniform(-.5, .5), R.uniform(-.5, .5), i), .7)
            W = [(x, y, .13) for x in (-.29, .29) for y in (-.41, .41)]; hl = [(-.2, .655, .33), (.2, .655, .33)]
        v, f, _ = merge([ball_d((.055, .03, .055), 12, c) for c in hl]); add('hl', v, f, M('lamp'), parent=s.b); me = mesh(wheel_d(.13, .09), [D, G], 'wh'); s.w = [inst(me, s.r, c) for c in W]
    def set(s, x, y, z, yaw, d, T, v):
        s.r.location = (x, y, z); s.r.rotation_euler = (0, 0, yaw); s.b.location = (0, 0, .008*math.sin(T*23)*min(1, v)+.012*math.sin(d*7)); s.b.rotation_euler = (.02*math.sin(d*5), .02*math.sin(d*3.7), 0)
        for w in s.w: w.rotation_euler = (-d/.13, 0, 0)

def world():
    ARMS.clear(); cam, bg, cr = reset([(0, '#aab3c2'), (.07, '#a2adbf'), (.22, '#8c9bb3'), (.5, '#6d80a0'), (.8, '#566a8e')], dict(col='#a7b1c1', start=3, end=22, amt=.93), .9); R = random.Random(5); rs = np.random.default_rng(3)
    # ---- materials: the traveller keeps his colour; the world has lost its own ----
    mat('ochre', '#f3e7cf', .9, .07, 8, .6, 90, sheen=.3); mat('maroon', '#d9862b', .9, .12, 8, .6, 90, sheen=.3); mat('ivory', '#4a4f66', .9, .1, 8, .5, 90); mat('scarf', '#d0263f', .8, .12, 9, .6, 80, sheen=.4); mat('bag', '#7d5a3c', .8, .2, 8, .6, 40); mat('emer', '#e84f7a', .7, .1, 6, .45, 80, sheen=.5); mat('choli', '#2b9a94', .8, .1, 6, .5, 80, sheen=.4); [M(k) for k in ('skin', 'hair', 'dark')]
    CH = {'ochre', 'maroon', 'ivory', 'scarf', 'bag', 'skin', 'hair', 'dark', 'emer', 'choli'}
    objcol('paint', rough=.85, scale=4, bump=.5, bscale=25); objcol('roofp', .2, rough=.8, scale=7, bump=.5, bscale=25); objcol('canopy', rough=.7); mat('chrome', '#d8d4cc', .25, .1, 5, .1, 20, metal=.8); mat('glassd', '#26344a', .15, .1, 5, 0, spec=.7); mat('lamp', '#fff0c8', .4, .05, 5, 0); mat('pave', '#cdb79a', .8, .18, 5, .6, 9); mat('road', '#a08a78', .8, .2, 3, .5, 16); mat('lawn', '#86ad55', .95, .22, 1.2, .8, 12); mat('quay', '#c3a98c', .9, .22, 2.4, .9, 8); mat('trim', '#f6e6c6', .8, .08, 5, .3, 40); mat('cloth', '#f7ead0', .85, .06, 6, .4, 90, sheen=.3, trans=.35)
    sea_ = mat('sea', '#2fa6b8', .10, .14, .7, .30, 1.6, col2='#1f7fa6'); nz = [x for x in sea_.node_tree.nodes if x.type == 'TEX_NOISE' and abs(x.inputs['Scale'].default_value-1.6) < .01][0]; nz.noise_dimensions = '4D'; W4 = nz.inputs['W']; wins = [glow('wg%d' % i, '#ffb860', .05, True) for i in range(5)]; winE = [m.node_tree.nodes['E'].inputs[1] for m in wins]
    add('sea', [(-160, -60, 0), (160, -60, 0), (160, 260, 0), (-160, 260, 0)], [(0, 1, 2, 3)], sea_)
    # ---- the heart-shaped island ----
    P = heart(); n = len(P); Q = P*1.03; V = [(x, y, .46) for x, y in P]+[(x, y, .40) for x, y in Q]+[(x, y, -.6) for x, y in Q]; add('isle', V, [tuple(range(n))[::-1]], M('lawn'), False); add('edge', V, [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)]+[(n+i, n+(i+1) % n, 2*n+(i+1) % n, 2*n+i) for i in range(n)], M('quay')); box((4.6, 4.4, 1.2), M('quay'), (0, -13.0, -.10), .05); box((4.4, 4.2, .05), M('pave'), (0, -13.0, .485), .01)
    box((4.1, 9.2, .05), M('pave'), (0, -7.6, .48), .01); box((2.0, 11.6, .05), M('road'), (.35, -8.8, .492), .01); v, f = lathe_d([(3.6, .47), (3.6, .503), (5.0, .503), (5.0, .47)], 72); add('ring', v, f[:-2], M('road'), loc=(0, .8, 0)); v, f = lathe_d([(.01, .47), (3.6, .51), (3.62, .45)], 72); add('plaza', v, f, M('pave'), loc=(0, .8, 0)); parts = []
    for i in range(24): a = TAU*i/24; parts.append(xf(box_d(.05, .9, .008, (0, 2.6, 0)), (0, .8, .514), (0, 0, a)))
    v, f, _ = merge(parts); add('inlay', v, f, M('trim'), False)
    cb_ = [box_d(R.uniform(.20, .25), .16, .02, (.35-.87+.27*i+.13*(j % 2)-.06, -14.5+.19*j, .515+R.uniform(-.006, .006))) for j in range(60) for i in range(7)]; v, f, _ = merge(cb_); add('cob', v, f, mat('cobble', '#b59a84', .75, .30, 1.6, .5, 14), False); fl_ = [box_d(.40, .40, .02, (sd*(1.0+.44*i), -11.9+.44*j, .511)) for sd in (-1, 1) for i in range(1, 3) for j in range(20)]; v, f, _ = merge(fl_); add('flag', v, f, M('pave'), False)
    # ---- houses ----
    HV = []
    for i, (fl, w) in enumerate(((1, 1.5), (2, 1.3), (2, 1.6), (3, 1.3), (3, 1.5))):
        e = house((0, 0, 0), 0, 1, 'paint', 'roofp', fl, 'wg%d' % i, None, w, 1.2); HV.append([(c.data, c.matrix_local.copy()) for c in e.children]); [bpy.data.objects.remove(c) for c in list(e.children)]; bpy.data.objects.remove(e)
    def put(k, loc, rot, s, c, rc):
        e = empty(loc, (0, 0, rot), s)
        for me, mx in HV[k]: o = inst(me, e); o.matrix_local = mx; paint(o, rc if me.materials[0].name.startswith('roofp') else c)
        return e
    street = []; ys = [-10.0, -8.1, -6.2, -4.3]
    for j, y in enumerate(ys):
        for sd in (-1, 1): k = [1, 3, 2, 4][(j+(sd > 0)*2) % 4]; w = (1.5, 1.3, 1.6, 1.3, 1.5)[k]; e = put(k, (sd*2.72, y+.08*sd, .5), -sd*pi/2, 1.12, PAL[(j*2+(sd > 0)*3) % 10], ROOF[(j+(sd > 0)*2) % 6]); street.append((e, k, w, y, sd))
    taken = []; far = []
    for s in (.86, .70, .53, .36):
        B = heart(.88*s, 400)+np.array([0, .8*(1-s)*3]); acc = 0
        for i in range(1, 400):
            acc += np.linalg.norm(B[i]-B[i-1]); x, y = B[i]
            if acc < 1.9 or (abs(x) < 4.0 and y < -2.5) or math.hypot(x, y-.8) < 6.0 or any((x-a)**2+(y-b)**2 < 3.6 for a, b in taken): continue
            acc = 0; taken.append((x, y)); k = R.choice((0, 1, 2, 3, 3, 4)) if y > -4 else R.choice((0, 1, 2)); far.append(put(k, (x, y, .46), R.uniform(-.4, .4)-.02*x, R.uniform(1.0, 1.2), R.choice(PAL), R.choice(ROOF)))
    # ---- clock tower ----
    tw = empty((0, 3.3, .5)); parts = [box_d(1.7, 1.7, .25, (0, 0, .12)), box_d(1.6, 1.6, .12, (0, 0, 1.75)), box_d(1.62, 1.62, .14, (0, 0, 5.05)), box_d(1.5, 1.5, .10, (0, 0, 3.2))]; paint(box((1.4, 1.4, 5.0), M('paint'), (0, 0, 2.5), .04, parent=tw), '#f0b45e'); parts += [xf(arch_d(.62, 1.25, .10, .14), (0, -.70, .12))]+[xf(lathe_d([(.09, 0), (.09, .1), (.05, .16), (.05, .9), (.09, 1.0)], 12), (sx*.6, sy*.6, 5.1)) for sx in (-1, 1) for sy in (-1, 1)]+[box_d(1.5, 1.5, .1, (0, 0, 6.12))]; v, f, _ = merge(parts); add('tt', v, f, M('trim'), False, tw)
    add('door', [(-.31, -.712, .12), (.31, -.712, .12), (.31, -.712, 1.05), (.18, -.712, 1.32), (0, -.712, 1.37), (-.18, -.712, 1.32), (-.31, -.712, 1.05)], [tuple(range(7))], wins[2], False, tw); v, f = lathe_d([(.72, 6.15), (.76, 6.25), (.66, 6.6), (.42, 6.95), (.14, 7.2), (.03, 7.3)], 32); paint(add('dome', v, f, M('roofp'), parent=tw), '#2f7f8c'); v, f = lathe_d([(.02, 7.25), (.07, 7.36), (.02, 7.45), (.004, 7.8)], 12); add('fin', v, f, M('gold'), parent=tw); bell = empty((0, 0, 6.05), parent=tw); v, f = lathe_d([(.02, 0), (.12, -.02), (.16, -.25), (.24, -.42), (.25, -.46), (.2, -.46)], 24); add('bell', v, f, M('gold'), parent=bell)
    fc = empty((0, -.715, 4.1), parent=tw); v, f = lathe_d([(.01, 0), (.62, 0), (.62, .03), (.70, .03), (.70, -.02)], 48); add('face', v, f, M('trim'), parent=fc, rot=(pi/2, 0, 0)); tk = [xf(box_d(.035 if i % 3 else .06, .02, .12, (0, 0, .52)), (0, -.02, 0), (0, TAU*i/12, 0)) for i in range(12)]; v, f, _ = merge(tk); add('tk', v, f, M('dark'), False, fc); v, f = tube_d([(.66*math.cos(a), -.03, .66*math.sin(a)) for a in np.linspace(0, TAU, 49)], .035, 8); add('rm', v, f, M('gold'), parent=fc)
    hm = add('hm', *box_d(.045, .02, .56, (0, -.05, .24)), M('dark'), False, fc); hh = add('hh', *box_d(.07, .02, .40, (0, -.035, .16)), M('dark'), False, fc); ball(.05, M('gold'), (0, -.05, 0), 12, parent=fc)
    # ---- fountains, lamps ----
    for sx in (-1, 1): v, f = lathe_d([(.75, 0), (.80, .05), (.80, .26), (.70, .26), (.68, .1), (.01, .1)], 40); add('fb', v, f, M('trim'), loc=(sx*2.35, .7, .5)); v, f = lathe_d([(.10, .1), (.07, .5), (.30, .62), (.34, .68), (.05, .66), (.04, .9)], 24); add('fc', v, f, M('trim'), loc=(sx*2.35, .7, .5))
    dv, df = ball_d(1, 6); dv = np.array(dv); ND = 260; F0 = [tuple(i+len(dv)*k for i in f) for k in range(ND) for f in df]; wat = mat('water', '#bfeaf2', .08, .05, 3, 0, emit=.12, spec=.7); jets = add('jets', np.zeros((ND*len(dv), 3)), F0, wat); jp = rs.uniform(0, 1, ND); ja = rs.uniform(0, TAU, ND); js = np.where(np.arange(ND) % 2, 1, -1); jr = rs.uniform(.35, .58, ND)
    lp = []; LB = []
    for x, y in [(sd*1.62, y) for y in (-12.2, -9.05, -5.25) for sd in (-1, 1)]+[(3.4*math.cos(a), .8+3.4*math.sin(a)) for a in (-.5, pi+.5, .7, pi-.7)]: lp += [xf(lathe_d([(.07, 0), (.07, .08), (.025, .14), (.02, 1.45), (.05, 1.5)], 10), (x, y, .5))]; LB.append(ball_d(.075, 10, (x, y, 2.07)))
    v, f, _ = merge(lp); add('lps', v, f, M('dark')); lg = glow('lampg', '#ffcf85', .1); LE = lg.node_tree.nodes['E'].inputs[1]; v, f, _ = merge(LB); add('lpb', v, f, lg)
    # ---- shutters, curtains, flower boxes of the street ----
    sh_d = merge([box_d(.17, .025, .44, (.085, 0, 0))]+[box_d(.13, .035, .02, (.085, 0, -.16+.06*i)) for i in range(6)]); shm = mesh(sh_d[:2], [M('paint')], 'sh', False); SH = []; CU = []; FL = []; fk = [flower_mesh(k, h, R) for k, h in (('mari', .34), ('pink', .36), ('rose', .38), ('daisy', .34), ('violet', .32), ('mari', .42))]
    for i, (e, k, w, y, sd) in enumerate(street):
        MW = Matrix.Translation(e.location) @ Matrix.Rotation(-sd*pi/2, 4, 'Z') @ Matrix.Scale(1.12, 4); fl = (1, 2, 2, 3, 3)[k]; t0 = 12.35+.56*([0, 1, 2, 3][i//2])*1.55+(.28 if sd > 0 else 0)
        for q in range(1, fl):
            for x in (-.42, .42):
                x *= w/1.5; z = q*.85+.47; tt = t0+R.uniform(0, .5)
                for h in (-1, 1): o = inst(shm, e, (x+h*.16, -.63, z), (0, 0, 0), (h*-1, 1, 1)); paint(o, ROOF[(i+q) % 6]); SH.append((o, h, tt))
                CU.append((MW, x, z, tt+.25, R.random()*6))
            box((w*.86, .13, .10), M('wood'), (0, -1.03, (q-1)*.85+.86+.24), .01, parent=e) if q == 1 else None
        for j in range(9): FL.append((inst(R.choice(fk), e, ((j-4)*w*.095, -1.03, .85+.26), (R.uniform(-.25, .25), R.uniform(-.2, .3), R.random()*6)), t0+.1+R.uniform(0, 1.2), R.uniform(.75, 1.05)))
    nc = len(CU); cur = add('cur', np.zeros((nc*7*5, 3)), [f for c in range(nc) for f in grid_faces(7, 5, off=c*35)], M('cloth')); GF = []
    for i in range(170):   # beds and cracks of the pavement
        sd = R.choice((-1, 1)); y = R.uniform(-14.6, -3.4); x = sd*R.uniform(1.68, 2.02) if y > -11 else sd*R.uniform(1.5, 2.15); t = max(9.3, 9.2+(y+14.6)*.48)+R.uniform(0, 1.3) if i % 5 == 0 else 12.3+(y+14.6)*.30+R.uniform(0, 1.6); GF.append((inst(R.choice(fk), None, (x, y, .49), (R.uniform(-.25, .25), R.uniform(-.25, .25), R.random()*6)), t, R.uniform(.55, 1.0)))
    for i in range(90): a = R.uniform(0, TAU); GF.append((inst(R.choice(fk), None, (3.42*math.cos(a), .8+3.42*math.sin(a), .5), (0, 0, a)), 15+R.uniform(0, 3), R.uniform(.5, .9)) if abs(3.42*math.cos(a)) > 1.3 else (inst(fk[0], None, (0, 3.9, .3)), 99, .1))
    # ---- trees: bare, then in leaf ----
    TR = []
    for q, (mn, sd) in enumerate((('leaf', 1), ('pinkt', 2), ('mari', 3))):
        if mn == 'pinkt': mat('pinkt', '#f08bab', .7, .1, 5, .15, 30, trans=.3)
        e = tree((0, 0, 0), 2.3, (mn,), 20+q, 520, .125, 'dark'); tr, lf = e.children; V = np.array([v.co[:] for v in lf.data.vertices]).reshape(-1, 4, 3); C = V.mean(1, keepdims=True); TR.append((tr.data, lf.data, C, V-C, rs.uniform(0, 1, len(C)))); [bpy.data.objects.remove(o) for o in (tr, lf, e)]
    trees = []; spots = [(1.85, -13.9), (-1.95, -12.2), (1.95, -11.7), (-3.9, -1.9), (3.9, -1.9), (-2.4, 3.6), (2.5, 3.6), (-5.6, 1), (5.7, .6), (-4, 5.6), (4.1, 5.4)]
    for i in range(420):
        x, y = R.uniform(-14, 14), R.uniform(-13, 11)
        if len(spots) > 62: break
        if inside(x, y, heart(.84)) and math.hypot(x, y-.8) > 5.6 and not (abs(x) < 4 and y < -2) and all((x-a)**2+(y-b)**2 > 1.5 for a, b in taken+spots): spots.append((x, y))
    for i, (x, y) in enumerate(spots): e = empty((x, y, .48), (0, 0, R.random()*6), R.uniform(.62, .95) if i > 10 else (.62 if i in (0, 1, 2) else .8)); q = i % 3; inst(TR[q][0], e); inst(TR[q][1], e); trees.append((e, R.random()*6))
    # ---- floating fragments of an unfinished city ----
    FR = []
    def frag(loc, rot, parts=None, amp=.07): e = empty(loc, rot); FR.append((e, Vector(loc), Vector(rot), amp, R.random()*6)); return e
    rock = lambda e, r, h=.7, z=0: add('rock', *(lambda d: ([(x*(1+.16*math.sin(7*math.atan2(y, x)+z_*3)), y*(1+.16*math.cos(5*math.atan2(y, x)+z_*4)), z_) for x, y, z_ in d[0]], d[1]))(lathe_d([(.02, -h), (r*.35, -h*.8), (r*.75, -h*.4), (r, -.06), (r*.97, 0), (.02, .01)], 26)), M('quay'), parent=e, loc=(0, 0, z))
    q0 = empty((0, -21.9, 0)); box((2.7, 3.2, .9), M('quay'), (0, 0, .03), .06, parent=q0); box((2.6, 3.1, .05), M('pave'), (0, 0, .485), .01, parent=q0)
    for i in range(7): box((R.uniform(.25, .5), R.uniform(.2, .4), R.uniform(.12, .3)), M('quay'), (R.choice((-1, 1))*R.uniform(.9, 1.35), 1.5+R.uniform(-.3, .4), .45), .04, parent=q0, rot=(R.uniform(-.3, .3), R.uniform(-.3, .3), R.random()*3))
    e = frag((.33, -26.2, .15), (0, .03, .05), amp=.02); fr = merge([box_d(.10, .14, 2.5, (sx*.78, 0, 1.15)) for sx in (-1, 1)]+[box_d(1.7, .16, .11, (0, 0, 2.42)), box_d(.55, .14, .11, (-.52, 0, -.08)), box_d(.30, .14, .11, (.66, 0, -.08))]); add('wf', *fr[:2], M('wood'), False, e); rock(e, 1.0, .6, -.12)
    lh = empty((.30, 0, 2.36), parent=e); add('lch', *tube_d([(0, 0, 0), (0, 0, -.30)], .01, 5), M('dark'), parent=lh); ball((.09, .09, .12), glow('lan', '#ffb45c', 5), (0, 0, -.42), 14, parent=lh); v, f, _ = merge([lathe_d([(.13, -.32), (.03, -.25)], 10), lathe_d([(.11, -.56), (.13, -.53)], 10)]); add('lc', v, f, M('dark'), parent=lh); wc = add('wcur', np.zeros((14*9, 3)), grid_faces(14, 9), M('cloth'), parent=e)
    for (x, y, z, rz, k, tilt) in ((-3.1, -21.2, .25, .5, 2, .10), (7.4, -19.2, .1, -.6, 1, -.09), (-3.4, -16.0, .5, .9, 3, -.07), (4.6, -23.3, .0, -.3, 0, .12), (-6.3, -18.6, .3, .2, 4, .06), (6.9, -14.8, .4, -.4, 3, -.06)):
        e = frag((x, y, z), (tilt, tilt*.6, rz)); rock(e, 1.25, .9); h = put(k, (0, 0, 0), 0, .95, R.choice(PAL), R.choice(ROOF)); h.parent = e
    e = frag((-1.9, -24.3, .1), (0, -.06, .5)); add('ab', *arch_d(1.1, 2.0, .24, .34, half=-1), M('trim'), False, e); rock(e, .85, .6); e = frag((-2.7, -20.4, .05), (0, .08, .3)); [box((.8, .28, .16*(i+1)), M('trim'), (0, -.6+.28*i, .08*(i+1)), .01, parent=e) for i in range(6)]; rock(e, .95, .6)
    for x, y in ((-2.4, -18.4), (3.1, -25.4), (-1.75, -19.4)): e = frag((x, y, .05), (R.uniform(-.2, .2), R.uniform(-.2, .2), 0)); v, f = lathe_d([(.24, 0), (.24, .1), (.15, .18), (.14, R.uniform(.9, 1.5)), (.17, 1.55), (.06, 1.6)], 16); add('col', v, f, M('trim'), parent=e); rock(e, .42, .5)
    gate = [add('gate', *arch_d(1.9, 2.75, .34, .40, half=sd), M('trim'), False) for sd in (-1, 1)]; gt = [add('gt', *merge([ball_d(.12, 12, (sd*1.12, 0, 2.95)), box_d(.30, .46, .08, (sd*1.12, 0, 2.84))])[:2], M('gold'), parent=g) for sd, g in zip((-1, 1), gate)]
    # ---- the bridge: separate stones that find their place just ahead of his step ----
    NS = 18; dy = (PT.Y1-PT.Y0)/NS; BR = []; ts = np.linspace(0, 12, 2401); by = np.array([PT.BY(t) for t in ts])
    for i in range(NS):
        y = PT.Y0+dy*(i+.5); z = float(deck(y)); sl = math.atan2(float(deck(y+dy/2)-deck(y-dy/2)), dy); L = dy/math.cos(sl)*1.02; o = add('stone', *merge([box_d(1.5, L, .10, (0, 0, -.05)), box_d(1.36, L*.97, .22, (0, 0, -.20))]+[box_d(.11, L*1.12, .06, (sx*.70, 0, .21)) for sx in (-1, 1)]+[box_d(.08, .08, .18, (sx*.70, 0, .09)) for sx in (-1, 1)])[:2], M('trim' if i % 3 else 'quay'), False)
        ta = float(np.interp(y-.75, by, ts)); a = R.uniform(0, TAU); q = R.uniform(1.4, 3.4); BR.append((o, Vector((0, y, z)), sl, max(4.35, ta-.62)+.0, Vector((q*math.cos(a)*1.2, y+q*.35*math.sin(a), R.choice((-.35, .0, 1.9, 2.6)))), Vector((R.uniform(-2, 2), R.uniform(-2, 2), R.uniform(-3, 3)))))
    # ---- banner that carries line 3, bunting, laundry ----
    im = bpy.data.images.load(HERE+'/banner.png'); bm = mat('banner', '#f6e3bd', .85, .06, 6, .4, 90, sheen=.3, trans=.25); nn, ll = bm.node_tree.nodes, bm.node_tree.links; it = nn.new('ShaderNodeTexImage'); it.image = im; uvn = nn.new('ShaderNodeUVMap'); uvn.uv_map = 'uv'; ll.new(uvn.outputs[0], it.inputs[0]); mx = nn.new('ShaderNodeMix'); mx.data_type = 'RGBA'; ll.new(it.outputs['Alpha'], mx.inputs[0]); pb = nn[bm['bsdf']]; ll.new(pb.inputs['Base Color'].links[0].from_socket, mx.inputs[6]); mx.inputs[7].default_value = (*hexc('#7d1230'), 1); ll.new(mx.outputs[2], pb.inputs['Base Color']); CH.add('banner')
    bn = add('ban', np.zeros((33*9, 3)), grid_faces(9, 33), bm); uv = bn.data.uv_layers.new(name='uv'); vi = np.array([l.vertex_index for l in bn.data.loops]); uv.data.foreach_set('uv', np.stack([(vi % 33)/32, 1-(vi//33)/8], 1).ravel().astype(np.float32)); tube([(-2.1, -6.6, 3.02), (0, -6.6, 2.96), (2.1, -6.6, 3.02)], .014, M('dark'), 6)
    BU = []; bv = []
    for j, (y, z) in enumerate(((-9.4, 3.45), (-4.6, 3.1))):
        S = spline([(-2.1, y, z), (0, y+.1, z-.32), (2.1, y, z)], 60); tube(S, .009, M('dark'), 5)
        for i in range(13): p = S[int((i+.6)/13.2*59)]; BU.append((p, R.random()*6)); 
    pc = [mat('fl%d' % i, c, .8, .08, 5, .2, 40, trans=.35) for i, c in enumerate(('#ff5d8f', '#ffc145', '#2ec4b6', '#8d6bd1', '#ff8a3d'))]; bu = add('bunt', np.zeros((len(BU)*6, 3)), [f for i in range(len(BU)) for f in ((6*i, 6*i+1, 6*i+3, 6*i+2), (6*i+2, 6*i+3, 6*i+5, 6*i+4))], pc, mi=[i % 5 for i in range(len(BU)) for _ in (0, 1)])
    # ---- small signs of life ----
    sm_ = empty(); BO = []
    for i, (x, y, c) in enumerate(((-7.5, -14, '#e8697d'), (8.2, -13, '#f4cf6b'), (-3.6, -27, '#4fb3b0'), (11.5, -19, '#f08a5d'), (-13, -9, '#5d9fd6'), (14.5, -6, '#e8697d'))):
        e = empty((x, y, 0)); v, f = lathe_d([(.02, -.12), (.22, -.10), (.36, .06), (.42, .20), (.36, .20), (.3, .1), (.02, .06)], 28, 1, 2.1); paint(add('hull', v, f, M('paint'), parent=e), c); tube([(0, .1, .05), (0, .1, 1.65)], .022, M('wood'), 6, parent=e); sl_ = add('sail', np.zeros((9*7, 3)), grid_faces(9, 7), M('cloth'), parent=e); BO.append((e, sl_, x, y, R.random()*6, i))
    NB = 16; bd = [merge([ball_d((.030, .066, .029), 10), ball_d((.021, .028, .022), 8, (0, .046, .020)), ball_d(.0185, 10, (0, .066, .038)), ball_d((.020, .046, .006), 8, (0, -.082, .004))])]; bvN = len(bd[0][0]); birds = add('birds', np.zeros((NB*(bvN+8), 3)), [f2 for b in range(NB) for f2 in [tuple(i+b*(bvN+8) for i in f) for f in bd[0][1]]+[tuple(i+b*(bvN+8)+bvN for i in q) for q in ((0, 1, 2, 3), (4, 5, 6, 7))]], mat('bird', '#fbf3e6', .8, .05, 5, 0)); bk = merge([ball_d((.0055, .015, .0050), 6, (0, .087, .036))]); lg = merge([box_d(.005, .005, .030, (x, .004, -.034)) for x in (-.011, .011)]); bkN = len(bk[0]); lgN = len(lg[0]); beaks = add('beaks', np.zeros((NB*(bkN+lgN), 3)), [tuple(i+b*(bkN+lgN) for i in f) for b in range(NB) for f in list(bk[1])+[tuple(i+bkN for i in g) for g in lg[1]]], mat('beak', '#e08a3c', .7, .05, 5, 0)); bp = rs.uniform(0, TAU, NB); br = rs.uniform(2.2, 9, NB); bh = rs.uniform(3.4, 7.5, NB); bs = np.stack([rs.uniform(-2, 2, NB), rs.uniform(-14.6, -12.4, NB), np.full(NB, .56)], 1)
    # ---- sunlight that becomes water ----
    wm = bpy.data.materials.new('sunwave'); wm.use_nodes = True; n_, l_ = wm.node_tree.nodes, wm.node_tree.links; n_.clear(); lw = n_.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .30; ns = n_.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value = .45; ns.inputs['Detail'].default_value = 3; tcn = n_.new('ShaderNodeTexCoord'); mpn = n_.new('ShaderNodeMapping'); mpn.inputs['Scale'].default_value = (.35, 1.6, 1); l_.new(tcn.outputs['Object'], mpn.inputs[0]); l_.new(mpn.outputs[0], ns.inputs[0]); rp = n_.new('ShaderNodeValToRGB'); l_.new(ns.outputs[0], rp.inputs[0]); rp.color_ramp.elements[0].position = .38; rp.color_ramp.elements[0].color = (*hexc('#58d3e6'), 1); rp.color_ramp.elements[1].position = .62; rp.color_ramp.elements[1].color = (*hexc('#ffdc8a'), 1); em = n_.new('ShaderNodeEmission'); em.inputs[1].default_value = 1.0; l_.new(rp.outputs[0], em.inputs[0]); tp = n_.new('ShaderNodeBsdfTransparent'); mf = n_.new('ShaderNodeMath'); mf.operation = 'MULTIPLY_ADD'; l_.new(lw.outputs[1], mf.inputs[0]); mf.inputs[1].default_value = .50; mf.inputs[2].default_value = .035; mk = n_.new('ShaderNodeMath'); mk.operation = 'MULTIPLY'; l_.new(mf.outputs[0], mk.inputs[0]); WA = mk.inputs[1]; mxs = n_.new('ShaderNodeMixShader'); l_.new(mk.outputs[0], mxs.inputs[0]); l_.new(tp.outputs[0], mxs.inputs[1]); l_.new(em.outputs[0], mxs.inputs[2]); finish(wm, mxs.outputs[0], False)
    NX, NY = 64, 46; wx = np.linspace(-17, 17, NX); wv = [add('wave', np.zeros((NX*NY, 3)), grid_faces(NY, NX), wm) for _ in range(2)]
    for o in wv: o.visible_shadow = False
    NM = 90; mo = glow('mote', '#ffe7b0', 3); mts = add('motes', np.zeros((NM*len(dv), 3)), [tuple(i+len(dv)*k for i in f) for k in range(NM) for f in df], mo); mp_ = rs.uniform(0, 1, (NM, 4))
    # ---- living colour: wet front, thrown pigment, petals ----
    liq = mat('liquid', '#ff3f86', .14, .02, .9, 0, spec=.8, emit=.35); le = liq.node_tree.nodes[liq['ramp']].color_ramp; le.elements[0].color = (*hexc('#ff3f86'), 1); le.elements[1].color = (*hexc('#25c4c0'), 1); CH.add('liquid')
    for p_, c_ in ((.44, '#ff9a2e'), (.54, '#ffd84a')): e_ = le.elements.new(p_); e_.color = (*hexc(c_), 1)
    NF = 220; cf = add('front', np.zeros((NF*7, 3)), grid_faces(NF, 7)+[((NF-1)*7+j, (NF-1)*7+j+1, j+1, j) for j in range(6)], liq); NG = 1100; gc = [mat('gul%d' % i, c, .55, .05, 5, 0, emit=.22) for i, c in enumerate(('#ff3f86', '#ff9a2e', '#ffd84a', '#25c4c0', '#8f6be0'))]; gul = add('gul', np.zeros((NG*len(dv), 3)), [tuple(i+len(dv)*k for i in f) for k in range(NG) for f in df], gc, mi=[k % 5 for k in range(NG) for _ in df]); gu = rs.uniform(0, 1, (NG, 6)); CH |= {'gul%d' % i for i in range(5)}
    NP = 420; pet = add('pet', np.zeros((NP*4, 3)), [(4*i, 4*i+1, 4*i+2, 4*i+3) for i in range(NP)], pc[:3], mi=[i % 3 for i in range(NP)]); pu = rs.uniform(0, 1, (NP, 6))
    # ---- people ----
    him_ = Walker(.5); she = Girl((0, 1.75, .5), pi, .47); ey = Eyes(him_.h); ey2 = Eyes(she.h, lash=True); VL = []
    for i, (x, y, r, k) in enumerate(((-1.75, -7.15, -1.2, 0), (1.80, -5.2, 1.3, 1), (-3.2, -.6, -1.0, 1), (3.0, -.9, 1.1, 0))): e, *_ = (him if k == 0 else her)((x, y, .5), r, .46, **({'vest': 'teal', 'kurta': 'wall', 'seed': i} if k == 0 else {'sari': ('rose', 'violet')[i % 2], 'blouse': 'mari'})); VL.append((e, 13.2+i*1.1, i))
    A1, A2, C1, C2 = Vehicle('auto', '#2f9d6a'), Vehicle('auto', '#2f7fc0'), Vehicle('car', '#f3e2bd'), Vehicle('car', '#e8697d'); RP = [(1.55, -14.2), (1.5, -13.2), (1.0, -12.2), (.86, -11), (.86, -5.4), (1.2, -3.9)]+[(4.3*math.cos(a), .8+4.3*math.sin(a)) for a in np.linspace(-1.05, TAU*2-1.05, 60)]; RS = spline([(x, y, .515) for x, y in RP], 1800); RD = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(RS, axis=0), axis=1))])
    _tt = np.linspace(0, 36, 3601); _tv = np.cumsum((1-sm(27.4, 28.6, _tt)+sm(31.7, 32.7, _tt)))*.01-.01   # rickshaws wait while the couple meet
    def drive(vh, d, T, v): p = np.array([np.interp(d, RD, RS[:, i]) for i in range(3)]); q = np.array([np.interp(d+.12, RD, RS[:, i]) for i in range(3)])-p; vh.set(*p, math.atan2(q[1], q[0])-pi/2, d, T, v)
    puff = add('puff', np.zeros((60*len(dv), 3)), [tuple(i+len(dv)*k for i in f) for k in range(60) for f in df], mat('steam', '#ffffff', .9, .03, 3, 0, trans=.6)); pf = rs.uniform(0, 1, (60, 3)); chim = [Vector((sd*(2.72+.15*1.12), y, .5+(.85*(1, 2, 2, 3, 3)[k]+.85)*1.12)) for e, k, w, y, sd in street]
    # ---- light ----
    sun = light('SUN', (0, 0, 9), 1.5, '#ffffff', .03); fill = light('AREA', (-6, -14, 9), 200, '#b9c8ea', 7, tgt=(0, -8, 0)); wl = light('POINT', (0, -1.1, 1.0), 0, '#ffc98a', .15); key = light('POINT', (0, 0, 3), 0, '#ffdcb4', .7); g, LV = life_group(); enliven(g, CH); hz = []
    for m in bpy.data.materials:
        if m.node_tree and m.node_tree.nodes.get('HazeE'): hz.append([x for x in m.node_tree.nodes if x.type == 'MAP_RANGE'][-1])
    ST = [(0, ('#aab3c2', '#a2adbf', '#8c9bb3', '#6d80a0', '#566a8e'), 1.7, '#dfe6f5', (.55, .62, -.62), .90, (3, 20, .93)), (8.8, ('#c3c6cc', '#b5bcc8', '#98a7bd', '#778cad', '#5c7299'), 2.0, '#f2ead9', (.50, .60, -.60), .92, (8, 46, .80)), (13, ('#e6d8c4', '#ccd0d0', '#9dbad0', '#6f9cc6', '#4c7fb4'), 3.0, '#ffe9c4', (.45, .55, -.70), .95, (12, 60, .74)), (18.5, ('#f0e4cc', '#cfe0e2', '#92c4de', '#5ea3d4', '#3c82c0'), 3.6, '#fff0cf', (.30, .45, -.85), .95, (45, 170, .42)), (24, ('#fbeccb', '#d4ecea', '#8fd0e4', '#54a8d8', '#357fc0'), 4.0, '#ffe9b8', (.05, .40, -.92), .95, (45, 170, .40)), (28.5, ('#ffd49a', '#f8c39a', '#c4acc0', '#7f8fc4', '#4a68ac'), 3.6, '#ffc27a', (-.62, .32, -.52), .85, (32, 150, .48)), (30.8, ('#f6a27c', '#dd8f94', '#a57fae', '#6d6cae', '#3f4a8c'), 2.5, '#ff9e62', (-.80, .22, -.34), .72, (28, 130, .5)), (33.5, ('#ffbd86', '#f9a79a', '#c493c2', '#7f86cc', '#4a63b4'), 3.7, '#ffc07c', (-.72, .42, -.46), .92, (48, 180, .34)), (36, ('#ffc48c', '#f9ae9c', '#c79ac4', '#828bd0', '#4c67b8'), 3.8, '#ffc583', (-.70, .44, -.48), .92, (48, 180, .34))]
    ST = [(a, [hexc(c) for c in b], e, hexc(c2), Vector(d), w, h) for a, b, e, c2, d, w, h in ST]
    def blobs(C, S): return (dv[None]*np.asarray(S)[:, None, None]+C[:, None]).reshape(-1, 3)
    def seas(x, y, T): return .035*math.sin(x*.9+T*1.3)+.03*math.sin(y*1.1-T*1.1)
    def up(u, T):
        i = max(j for j in range(len(ST)-1) if ST[j][0] <= T); a, b = ST[i], ST[i+1]; k = smooth(a[0], b[0], T)
        for e, p, q in zip(cr.elements, a[1], b[1]): e.color = (*mix(p, q, k), 1)
        hc = mix(a[1][1], b[1][1], k); bg.inputs[1].default_value = lerp(a[5], b[5], k); set_haze(hc, .95); h = mix(a[6], b[6], k)
        for m in hz: m.inputs[1].default_value, m.inputs[2].default_value, m.inputs[4].default_value = h
        sun.data.energy = lerp(a[2], b[2], k); sun.data.color = mix(a[3], b[3], k); sun.rotation_euler = a[4].lerp(b[4], k).to_track_quat('-Z', 'Y').to_euler(); ev = smooth(27.8, 30.6, T); r1, r2 = PT.R1(T), PT.R2(T); LV['R1'].default_value = r1; LV['R2'].default_value = r2; LV['A1'].default_value = lerp(.24, .40, smooth(12.3, 18, T)); LV['A0'].default_value = .10; LV['RE'].default_value = 1.0*smooth(31.2, 31.5, T)*(1-smooth(34, 34.6, T)); W4.default_value = T*.45; dk = max(.0, 1-smooth(2, 9, T))
        for i, e in enumerate(winE): e.default_value = .04+2.4*smooth(9.6+.9*i, 10.0+.9*i, T)*(1-.72*smooth(15, 19, T))+3.8*smooth(28.6+.3*i, 29.2+.3*i, T)
        LE.default_value = .2+7*smooth(28.9, 29.7, T); wave = smooth(22.6, 24.0, T)*(1-smooth(27.0, 28.4, T)); gust = .5+.5*math.sin(T*.9)+1.7*wave
        # fragments drift, bridge stones and the gate find their places
        go = smooth(5, 10, T)
        for e, l0, r0, am, ph in FR: e.location = l0+Vector((.10*math.sin(T*.5+ph), .10*math.cos(T*.43+ph), am*math.sin(T*1.1+ph)*1.4)); e.rotation_euler = (r0.x+.035*math.sin(T*.8+ph)*am/.07, r0.y+.04*math.sin(T*.66+ph*2)*am/.07, r0.z)
        q0.location = (0, -21.9, .012*math.sin(T*1.1)); lh.rotation_euler = (.16*math.sin(T*2.3), .20*math.sin(T*1.9), 0); V = []
        for a_ in np.linspace(0, 1, 14):
            for b_ in np.linspace(0, 1, 9): V.append((-.72+b_*(.62-.18*math.sin(a_*2.2))+.07*a_*math.sin(T*2.2+a_*4), -.02-.35*a_*(.5+.5*math.sin(T*1.6+a_*3+b_))+.035*math.sin(b_*20+a_*2), 2.36-2.1*a_+.05*math.sin(T*2+b_*5)*a_))
        setv(wc, V)
        for o, p, sl, ta, src, rr in BR:
            q = (T-ta)/.62; fl = Vector((.06*math.sin(T*.9+rr.x), .05*math.cos(T*.8+rr.y), .08*math.sin(T*1.2+rr.z)))
            if q <= 0: o.location = src+fl; o.rotation_euler = (rr.x*.25+.06*math.sin(T+rr.x), rr.y*.25+.06*math.sin(T*.9+rr.y), rr.z*.3)
            else: k = min(1, q); e = back(k, .9); m_ = src.lerp(p, e); m_.z += .75*math.sin(pi*k)*(1-k); m_.z -= .05*math.exp(-max(0, q-1)*6)*math.sin(max(0, q-1)*16)*(q > 1); o.location = m_; w = (1-smooth(0, .92, k)); o.rotation_euler = (sl+(rr.x*.25-sl)*w, rr.y*.25*w, rr.z*.3*w)
        for sd, o in zip((-1, 1), gate): k = back(smooth(6.4, 8.25, T), .5); o.location = (sd*lerp(3.4, 0, k), lerp(-16.6, -14.6, k), lerp(-.5, .5, k)+.06*math.sin(T*1.1+sd)*(1-smooth(7.9, 8.3, T))); o.rotation_euler = (0, sd*.16*(1-k), sd*.9*(1-k))
        # the traveller
        x, y, z = PT.boy(T); dT = 1/60; x2, y2, _ = PT.boy(T+dT); x1, y1, _ = PT.boy(T-dT) if T > dT else (x, y, z); sp = math.hypot(x2-x1, y2-y1)/(2*dT if T > dT else dT); d = PT.bdist(T); on = smooth(14.35, 14.7, T)*(1-smooth(17.0, 17.8, T)); spin = TAU*smooth(14.75, 16.15, T); hop = .16*abs(math.sin(pi*(T-14.23)/.56))*smooth(14.2, 14.4, T)*(1-smooth(17.0, 17.4, T)); look = .55*math.sin((T-2.1)*2.2)*smooth(2.1, 2.5, T)*(1-smooth(3.9, 4.3, T)); reach = smooth(3.1, 3.7, T)*(1-smooth(4.25, 4.6, T)); sway = .15*math.sin(T*2.6)
        up2 = smooth(23.8, 24.6, T)*(1-smooth(27.0, 27.8, T)); hold = smooth(29.7, 31.15, T); H = (((-.42-.1*sway, .10, 1.62), (.42-.1*sway, .10, 1.62+sway*.3), on) if on > 0 else ((-.25, .12, .82), (.24, .50, 1.22), reach) if reach > 0 else ((-.44, .16, 1.30+.10*sway), (.44, .16, 1.30-.10*sway), up2) if up2 > 0 else ((-.13, .50, 1.05), (.13, .50, 1.05), hold)); him_.pose(T, x, y, z, spin+.12*look, d, sp, hop, H, (.16*on+.18*up2-.10*reach+.22*smooth(9.4, 10.2, T)*(1-smooth(11.6, 12.4, T))+.05*hold+.02*math.sin(T*1.6), look+.35*math.sin(T*1.1)*smooth(9.2, 10, T)*(1-smooth(12, 13, T))), .05*hold-.05*up2)
        # she comes out to meet him
        ey.set(1.15*blink(T, 1.9, 5.2, 8.6, 12.7, 15.0, 16.55, 19.6, 24.4, 28.6, 30.3, 32.9, 34.4)); ey2.set(1.1*blink(T, 11.8, 17.3, 21.0, 26.2, 28.9, 30.9, 33.4, 34.9))
        gx, gy = PT.girl(T); gv = abs(PT.girl(T+.05)[1]-PT.girl(T-.05)[1])/.1; w = min(1, gv/.5); she.r.location = (0, gy, .505+.012*w*abs(math.sin(T*7.5))); she.r.rotation_euler = (-.05*w+.03*hold, .025*w*math.sin(T*7.5), pi); s_ = .16*w*math.sin(T*7.5); she.arms((lerp(-.25, -.13, hold), lerp(.10+s_, .50, hold), lerp(.85, 1.08, hold)), (lerp(.25, .13, hold), lerp(.10-s_, .50, hold), lerp(.85, 1.08, hold))); she.h.rotation_euler = (.10*hold+.02*math.sin(T*1.4), 0, .04*math.sin(T*.9)); she.hair(T, .30+.16*math.sin(T*1.3)+.35*smooth(31.2, 31.6, T))
        kl = PT.cam(T)[0]; key.location = (kl[0], kl[1], kl[2]+.7); key.data.energy = 11*smooth(12.4, 13.4, T)*(1-smooth(17.6, 18.6, T))+15*smooth(27.4, 29.6, T)*(1-smooth(31.8, 32.6, T)); wl.location = (0, (y+gy)/2, 1.06); wl.data.energy = 5*smooth(30.0, 31.1, T)+9*smooth(31.15, 31.35, T)*(1-smooth(32.2, 33.4, T))
        for e, t0, i in VL: k = smooth(t0, t0+.5, T); e.rotation_euler = (0, .05*math.sin(T*3.2+i)*k, e.rotation_euler.z); [ARMS[e.name][1]((lerp(.27, .36, k)+.09*k*math.sin(T*8+i), .08, lerp(.80, 1.62, k)))]
        # streets wake: shutters, curtains, flowers, leaves
        for o, h_, tt in SH: o.rotation_euler = (0, 0, h_*2.75*back((T-tt)/.55, 1.1)+h_*.05*math.sin(T*2+tt*9)*(T > tt+.5))
        V = np.zeros((nc, 7, 5, 3)); A_, B_ = np.linspace(0, 1, 7)[:, None], np.linspace(0, 1, 5)[None]
        for c, (MW, cx, cz, tt, ph) in enumerate(CU):
            o_ = smooth(tt, tt+.6, T); L = np.stack(np.broadcast_arrays(cx-.13+.26*B_*(1-.25*o_*A_)+.03*o_*A_*np.sin(T*2.5+ph), -.60-.02-o_*A_**1.3*(.20+.12*np.sin(T*2.3+ph+A_*3)*(1+.5*gust))-.012*np.sin(B_*19+A_), cz+.19-.38*A_+o_*.10*A_*(1+.4*np.sin(T*2.1+ph))), -1); mw = np.array(MW); V[c] = L @ mw[:3, :3].T+mw[:3, 3]
        setv(cur, V)
        for o, t0, s in FL+GF: k = max(.001, s*back((T-t0)/.7, 1.8)) if T > t0 else .001; o.scale = (k,)*3; o.hide_render = T <= t0; o.rotation_euler.x = .10*math.sin(T*2.2+t0*7)*(1+.6*gust)
        gr = 1.08*smooth(12.6, 17.4, T)+.10*smooth(9.4, 11.8, T)
        for _, lm, C, D, ph in TR: k = np.clip((gr*1.6-ph*.6), 0, 1); s = (k*(1.25-.25*k))[:, None, None]; W_ = .035*np.sin(T*2.4+C[..., 0:1]*2+C[..., 2:3]*3)*np.array([1, .4, .6])*(1+gust)*np.clip(C[..., 2:3]/2, 0, 1); lm.vertices.foreach_set('co', (C+D*np.maximum(s, .001)+W_).astype(np.float32).ravel()); lm.update()
        for e, ph in trees: e.rotation_euler = (.018*math.sin(T*1.3+ph)*(1+gust), .018*math.sin(T*1.1+ph*2)*(1+gust), e.rotation_euler.z)
        dr = back(smooth(9.05, 9.95, T), .7)*(1-smooth(12.7, 13.9, T)); V = []
        for r_ in range(9):
            for c in range(33): a_ = c/32; b_ = r_/8; V.append((-1.72+3.44*a_, -6.6+.05*math.sin(a_*9+T*1.7)*b_+.09*b_*math.sin(T*1.25)*(1+.4*gust), 2.98-.05*math.sin(pi*a_)-.80*b_*max(.05, dr)+.012*math.sin(a_*13+T*2.1)*b_))
        setv(bn, V); bn.hide_render = T > 14.6; V = []
        for p, ph in BU:
            for r_ in range(3): s_ = .05*r_/2*math.sin(T*3+ph+r_)*(1+gust); w = .085*(1-r_/2)+.004; V += [(p[0]-w, p[1]+s_, p[2]-.12*r_), (p[0]+w, p[1]+s_*1.2, p[2]-.12*r_)]
        setv(bu, V)
        # traffic: wheels turn exactly with the distance travelled
        t_ = lambda t0, v, T=T: v*max(0, T-t0-.45*(1-math.exp(-max(0, T-t0)/.45))); TV = float(np.interp(T, _tt, _tv)); v1 = smooth(13.9, 14.8, T); drive(A1, .35+t_(13.7, 2.15, TV), T, v1); drive(A2, t_(16.0, 2.25, TV)+1.45, T, smooth(16.0, 16.8, T)); L0 = float(RD[-1]); drive(C1, 28.0+t_(13.0, 1.55), T, 1 if T > 13 else 0); drive(C2, 22.0+t_(13.0, 1.55), T, 1 if T > 13 else 0)
        # water, steam, birds, boats
        q = (jp+T*.95) % 1; fo = smooth(16.0, 17.2, T); C = np.stack([js*2.35+jr*q*np.cos(ja), .7+jr*q*np.sin(ja), 1.40+fo*(1.75*q-2.55*q*q)], 1); setv(jets, blobs(C, .030*fo*np.sin(np.pi*np.clip(q, .04, .96))**.4+.0002)); q = (pf[:, 0]+T*.16) % 1; C = np.array([chim[i % 8] for i in range(60)])+np.stack([.45*q*q+.08*np.sin(T+pf[:, 1]*6), .1*np.sin(T*.8+pf[:, 2]*6)*q, 1.25*q], 1); setv(puff, blobs(C, .11*np.sqrt(q)*(1-q)*2*smooth(9.8, 11, T)*(1-.6*smooth(17, 20, T))+.0002))
        fl = np.clip((T-10.6-bp/TAU*2.0)/2.2, 0, 1); fl = fl*fl*(3-2*fl); an = bp+T*.55; cy = np.interp(T, [12, 18, 24, 36], [-9, -5, -3, 0]); O = np.stack([br*np.cos(an), cy+br*np.sin(an)*.9, bh+.4*np.sin(T+bp)], 1); C = bs*(1-fl[:, None])+O*fl[:, None]; hd = np.where(fl > .02, an, bp); V = []; BK = []
        for b in range(NB):
            g_ = 1-float(np.clip(fl[b]/.05, 0, 1)); c_, s_ = math.cos(hd[b]), math.sin(hd[b]); Rm = np.array([[c_, -s_, 0], [s_, c_, 0], [0, 0, 1]]); f_ = math.sin(T*15+bp[b])*.75; W_ = []
            pi_ = g_*(.30-1.05*smooth(.55, .95, math.sin(T*1.7+bp[b]*3))*(.75+.25*math.sin(T*13+bp[b]))); cp, sp = math.cos(pi_), math.sin(pi_); Rx = np.array([[1, 0, 0], [0, cp, -sp], [0, sp, cp]])   # standing birds lift their chest and dip to peck
            for sd in (-1, 1):
                cx, cz = .20*math.cos(f_), .20*math.sin(f_); op = np.array([(sd*.02, .05, .015), (sd*cx*.55, .060, .015+cz*.55), (sd*cx*1.12, -.065, cz*1.12), (sd*.02, -.035, .015)]); W_ += list(op*(1-g_)+g_*np.array([(sd*.024, .040, .022), (sd*.036, .020, .002), (sd*.022, -.088, .004), (sd*.010, -.070, .022)]))
            up = np.array([0, 0, .012*g_]); V.append(((np.vstack([bd[0][0], W_]) @ Rx.T)*1.25+up) @ Rm.T+C[b]); BK.append(((np.vstack([np.array(bk[0]) @ Rx.T, np.array(lg[0])*(g_ if g_ > .01 else 0)]))*1.25+up) @ Rm.T+C[b])
        setv(beaks, np.vstack(BK))
        setv(birds, np.vstack(V))
        for e, s_, x_, y_, ph, i in BO:
            dr_ = .28*max(0, T-9)*(1 if i % 2 else -1)*.6; e.location = (x_+dr_, y_+.2*math.sin(T*.4+ph), .06+seas(x_, y_, T)*(1+2*wave)); e.rotation_euler = (.05*math.sin(T*1.2+ph)*(1+1.5*wave), .09*math.sin(T*1.0+ph)*(1+1.5*wave), (-pi/2 if i % 2 else pi/2)+.1*math.sin(T*.3+ph)); V = []
            for a_ in np.linspace(0, 1, 9):
                for b_ in np.linspace(0, 1, 7): w = (1-a_)*.95+.03; V.append((.16*math.sin(pi*b_)*(1-a_*.6)*(1+.4*math.sin(T*1.4+ph)), .08-b_*w, .35+1.25*a_))
            setv(s_, V)
        # sunlight becomes waves that roll over the roofs
        W_on = smooth(22.9, 23.8, T)*(1-smooth(26.9, 28.0, T)); WA.default_value = 1.05*W_on*(1-.5*smooth(25.6, 26.4, T))
        for i, o in enumerate(wv):
            o.hide_render = W_on < .01
            if W_on < .01: continue
            yy = np.linspace(-15, 13, NY); X, Y = np.meshgrid(wx, yy); ph = Y*.62-T*2.5+i*2.4+.5*np.sin(X*.25+T*.5+i); Z = 3.55+1.1*i+(.70+.2*i)*np.sin(ph)+.28*np.sin(X*.55+T*1.3+i*2)+.10*np.sin(X*1.7-Y*1.3+T*2.2); Y2 = Y+.55*np.cos(ph); setv(o, np.stack([X, Y2, Z], -1))
        q = (mp_[:, 0]+T*.10) % 1; C = np.stack([(mp_[:, 1]-.5)*9+.5*np.sin(T+mp_[:, 2]*6), -9+11*mp_[:, 2]+q*2, .9+4.6*mp_[:, 3]+.35*np.sin(T*1.4+mp_[:, 0]*6)], 1); setv(mts, blobs(C, .020*np.sin(np.pi*q)*max(W_on, .55*ev*(T < 34))+.0002))
        # the clock and the bell
        hrs = lerp(9.6, 10.1, min(1, T/27.4)); hrs += 8.1*smooth(27.45, 30.55, T)+.02*max(0, T-31.2); hm.rotation_euler = (0, TAU*(hrs % 1), 0); hh.rotation_euler = (0, TAU*hrs/12, 0); bell.rotation_euler = (.5*math.sin((T-31.2)*5.6)*smooth(31.2, 31.3, T)*math.exp(-max(0, T-31.2)*.35)+.10*math.sin(T*4)*wave, 0, 0)
        # living colour
        th = np.linspace(0, TAU, NF, endpoint=False); lv = T > 31.2 and r2 > .1; cf.hide_render = not lv or r2 > 20
        if lv:
            rr = max(.05, r2)*(1+.10*np.sin(th*3+1)+.07*np.sin(th*7+T*2)+.03*np.sin(th*17-T*5)); hgt = (.34+.14*np.sin(th*9+T*6)+.08*np.sin(th*23-T*9))*min(1, r2/1.2); pr = np.array([(-1.5, .012), (-.8, .05), (-.28, .45), (.02, 1.0), (.20, .72), (.24, .25), (.30, .0)]); V = np.zeros((NF, 7, 3))
            for j, (a_, b_) in enumerate(pr): r_ = np.maximum(.01, rr+a_*min(1, r2)); V[:, j] = np.stack([r_*np.cos(th), -1+r_*np.sin(th), .515+b_*hgt], 1)
            setv(cf, V)
        t0 = 31.2+2.7*gu[:, 0]**1.2; a_ = TAU*gu[:, 1]; near = gu[:, 0] < .28; t0 = np.where(near, 31.18+.25*gu[:, 0], t0); rr = np.array([max(.1, PT.R2(t)) for t in t0]); rr = np.where(near, .05, rr); q = T-t0; vz = 2.0+2.4*gu[:, 2]; vr = np.where(near, .5+2.2*gu[:, 3], 1.0+2.0*gu[:, 3]); C = np.stack([(rr+vr*q)*np.cos(a_), -1+(rr+vr*q)*np.sin(a_), np.where(near, 1.05, .55)+vz*q-2.6*q*q], 1); s = np.where((q > 0) & (C[:, 2] > .5), (.016+.026*gu[:, 4])*np.where(near, .42, 1+.10*rr), .0002); setv(gul, blobs(C, s)); gul.hide_render = T < 31.2
        ep = smooth(31.3, 32.6, T); q = (pu[:, 0]+T*.085) % 1; C = np.stack([(pu[:, 1]-.5)*24+.8*np.sin(T*.9+pu[:, 2]*6), (pu[:, 3]-.5)*26-3+.6*np.cos(T*.8+pu[:, 4]*6), .5+9*(1-q)], 1); a_ = T*2+pu[:, 5]*TAU; ax = np.stack([np.cos(a_), np.sin(a_), .5*np.sin(a_*1.3)], 1)*.085; bx = np.stack([-.5*np.sin(a_), .5*np.cos(a_), .8*np.cos(a_*.7)], 1)*.06; ax, bx = ax*ep, bx*ep; setv(pet, np.stack([C-ax, C-bx, C+ax, C+bx], 1)); pet.hide_render = ep < .01
        l, t, f_ = PT.cam(T); aim(cam, tuple(l), tuple(t), f_)
    return up
SCENES = [world]
