"""Reel 02 - the last night. Six scenes; each builder returns update(u, t)."""
from kit import *
import kit
ARMS = {}
def dynarm(e, sd, hand, m, skin, sleeve=1, bend=.1):
    def shape(h, b=bend, drop=.05):
        a = np.array([sd*.19, 0, 1.29]); h = np.array(h, float); return spline([a, (a+h)/2+np.array([sd*b, -.03, -drop]), h], 14)
    n = max(int(14*sleeve), 4); P = shape(hand); R1 = np.linspace(.068, .05 if sleeve == 1 else .058, n); a = tube(P[:n], R1, m, 10, parent=e); f = tube(P[max(n-2, 0):], .036, skin, 8, parent=e); b = ball((.045, .05, .05), skin, tuple(hand), 12, parent=e)
    def st(h, b_=bend, drop=.05):
        P = shape(h, b_, drop); setv(a, tube_v(P[:n], R1, 10)); setv(f, tube_v(P[max(n-2, 0):], .036, 8)); b.location = tuple(h)
    ARMS.setdefault(e.name, []).append(st)
kit.arm = dynarm
NIGHT = [(0, '#5b6a94'), (.04, '#4c5d8c'), (.13, '#2b3c6c'), (.34, '#162448'), (.75, '#0a1430')]
HZ = dict(col='#46568a', start=13, end=60, amt=.86)
def start(sky=NIGHT, haze=HZ, k=.85):
    ARMS.clear(); r = reset(sky, dict(haze), k)
    mat('navy', '#27365f', .85, .14, 8, .6, 90, sheen=.35); mat('ivory', '#2a2c38', .9, .1, 8, .5, 90, sheen=.2); mat('silver', '#d9d6d8', .7, .08, 5, .45, 90, sheen=.5); mat('plum', '#6a2f55', .8, .12, 8, .5, 90, sheen=.35)
    mat('shawl', '#d0703a', .85, .16, 9, .7, 80, sheen=.5); mat('stonew', '#8f8a99', .9, .2, 3, .7, 14); mat('stoned', '#5d5a70', .9, .2, 3, .7, 14); mat('floor', '#6f6a78', .32, .22, 2.2, .5, 8); mat('brass', '#c79043', .3, .15, 6, .2, 30, metal=.85)
    return r
def ending(e): return ARMS[e.name]

# ---------- architecture ----------
def arch_poly(w, h, n=14):
    P = [(-w/2, 0), (w/2, 0)]; s = h-w*.62
    for i in range(n+1): a = pi*i/n; P.append((w/2*math.cos(a), s+w*.5*math.sin(a)+.12*w*math.exp(-((a-pi/2)/.3)**2)))
    return P
def face(parts, P, y, dx=0, dz=0, rot=0, dy=0):
    parts.append(xf(([(x+dx, y, z+dz) for x, z in P], [tuple(range(len(P)))]), (0, dy, 0), (0, 0, rot)))
def terrace(loc, w=3.2, d=2.6, h=3.4, glowm='win', seed=1, open_side=0, dome=True):
    """Haveli block with a walkable roof at local z=0, body going down to -h. open_side: -1/+1 leaves that parapet open."""
    e = empty(loc); box((w, d, h), M('stonew'), (0, 0, -h/2), .02, parent=e); box((w+.24, d+.24, .12), M('stoned'), (0, 0, -.07), .03, parent=e); box((w+.02, d+.02, .03), M('floor'), (0, 0, .0), .005, parent=e)
    gl, fr = [], []
    for sd, L, rot in ((0, w, 0), (1, d, pi/2), (-1, d, -pi/2)):
        off = d/2 if sd == 0 else w/2; n = 3 if sd == 0 else 2
        for r in range(int(h/1.25)):
            for i in range(n):
                x = (i-(n-1)/2)*L/n; z = -1.15-1.2*r; P = arch_poly(.42, .78)
                face(gl, P, -off-.012, x, z, rot); q = [(a*1.0, b) for a, b in P]; T = [(a+x, -off-.02, b+z) for a, b in q]+[(q[0][0]+x, -off-.02, q[0][1]+z)]; fr.append(xf(tube_d(T, .032, 6), rot=(0, 0, rot)))
                fr.append(xf(box_d(.66, .16, .05, (x, -off-.06, z-.04)), rot=(0, 0, rot))); fr.append(xf(box_d(.02, .03, .7, (x, -off-.02, z+.36)), rot=(0, 0, rot))); fr.append(xf(box_d(.4, .03, .02, (x, -off-.02, z+.42)), rot=(0, 0, rot)))
    pr = []; sides = [((0, d/2), w, 0)]+[((sd*w/2, 0), d, pi/2) for sd in (-1, 1) if sd != open_side]
    for (cx, cy), L, rot in sides:
        pr.append(xf(box_d(L, .1, .07, (0, 0, .5)), (cx, cy, 0), (0, 0, rot))); n = int(L/.2)
        for i in range(n+1): x = -L/2+L*i/n; pr.append(xf(lathe_d([(.03, 0), (.045, .12), (.025, .25), (.045, .38), (.03, .48)], 8), (cx+(x if rot == 0 else 0), cy+(x if rot else 0), 0)))
    for a, m in ((gl, M(glowm)), (fr, M('stoned')), (pr, M('stonew'))): v, f, _ = merge(a); add('t', v, f, m, m is not M(glowm), e)
    if dome:
        c = empty((0, d/2-.62, 0), parent=e); cp = [xf(lathe_d([(.06, 0), (.06, .1), (.035, .16), (.035, 1.45), (.065, 1.55), (.065, 1.62)], 12), (x, y, 0)) for x in (-.5, .5) for y in (-.45, .45)]
        cp.append(box_d(1.28, 1.18, .07, (0, 0, 1.66))); v, f, _ = merge(cp); add('k', v, f, M('stonew'), parent=c); v, f = lathe_d([(.56, 1.69), (.58, 1.76), (.5, 1.98), (.32, 2.2), (.1, 2.36), (.03, 2.42)], 32); add('dm', v, f, M('stoned'), parent=c); v, f = lathe_d([(.02, 2.4), (.05, 2.46), (.015, 2.52), (.03, 2.57), (.002, 2.72)], 10); add('fn', v, f, M('brass'), parent=c)
    return e
def lantern(parent, loc, s=1, E=16, name='lan'):
    e = empty(loc, scale=s, parent=parent); g = glow(name, '#ffb860', 9); ball((.07, .07, .1), g, (0, 0, .17), 12, parent=e); P = [lathe_d([(.11, 0), (.11, .04), (.06, .06)], 8), lathe_d([(.12, .3), (.06, .38), (.015, .43)], 8)]+[tube_d([(.09*math.cos(a), .09*math.sin(a), .04), (.09*math.cos(a), .09*math.sin(a), .31)], .01, 5) for a in np.arange(4)*pi/2]; v, f, _ = merge(P); add('lf', v, f, M('brass'), parent=e)
    l = light('POINT', (0, 0, .2), E, '#ffae5a', .08); l.parent = e; return e, l
def pots(parent, spots, seed=1, kinds=('white', 'daisy')):
    R = random.Random(seed); fk = [flower_mesh('daisy', .4, R), flower_mesh('violet', .34, R), flower_mesh('daisy', .5, R)]
    for x, y in spots:
        v, f = lathe_d([(.1, 0), (.15, .22), (.17, .23), (.17, .28), (.13, .28)], 18); add('pot', v, f, M('tile'), loc=(x, y, .01), parent=parent)
        for i in range(10): inst(R.choice(fk), parent, (x+R.uniform(-.1, .1), y+R.uniform(-.1, .1), .26), (R.uniform(-.45, .45), R.uniform(-.45, .45), R.random()*6), R.uniform(.7, 1.1))
def city(y0=14, y1=48, n=60, seed=3, z=-3.4, gap=None, groups=1):
    R = random.Random(seed); W = [[] for _ in range(groups)]; B = [[], []]
    for i in range(n):
        y = R.uniform(y0, y1); x = R.uniform(-.46, .46)*(y+9); w = R.uniform(1.4, 3); h = R.uniform(2.0, 4.6)+(y-y0)*.05
        if gap and abs(x) < gap*(1-(y-y0)/(y1-y0)*.7): h *= .45
        q = B[i % 2]; q.append(box_d(w, w*.8, h, (x, y, z+h/2))); q.append(box_d(w+.18, w*.8+.18, .1, (x, y, z+h)))
        if R.random() < .55: s = R.uniform(.3, .6); q.append(xf(lathe_d([(s, 0), (s*1.05, .1*s), (s*.95, .5*s), (s*.6, 1.0*s), (s*.15, 1.35*s), (.02, 1.7*s)], 14), (x+R.uniform(-.3, .3), y, z+h)))
        for r in range(int(h/.62)):
            for c in range(int(w/.5)):
                if R.random() < .5: face(W[R.randrange(groups)], arch_poly(.17, .32, 6), 0, x-w/2+.32+c*.5, z+.2+r*.6, 0, y-w*.4-.015)
    for q, m in zip(B, ('stonew', 'stoned')): v, f, _ = merge(q); add('city', v, f, M(m), False)
    G = []
    for i, q in enumerate(W): g = glow('cw%d' % i, '#ffb65c', 3.2, True); v, f, _ = merge(q); add('cwin', v, f, g, False); G.append(g.node_tree.nodes['E'].inputs[1])
    return G
def sea(z=-3.4):
    m = mat('sea', '#1a2748', .07, .2, 1.5, .28, 3.2, col2='#121c38'); add('sea', [(-90, -25, z), (90, -25, z), (90, 130, z), (-90, 130, z)], [(0, 1, 2, 3)], m); nz = [x for x in m.node_tree.nodes if x.type == 'TEX_NOISE' and abs(x.inputs['Scale'].default_value-3.2) < .01][0]; nz.noise_dimensions = '4D'; return nz.inputs['W']
def stars(n, E, seed=4, y=78, lo=9, name='stars'):
    St = random.Random(seed); v, f, _ = merge([ball_d(St.uniform(.05, .13), 6, (St.uniform(-26, 26), y, St.uniform(lo, 52))) for _ in range(n)]); sg = glow(name, '#e8ecff', E); add('stars', v, f, sg); return sg.node_tree.nodes['E'].inputs[1]
def moonclock(loc, r, E=1.7, hands=True):
    m = bpy.data.materials.new('moon'); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.clear(); tc = n.new('ShaderNodeTexCoord'); nz = n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 2.3/r*2; nz.inputs['Detail'].default_value = 6; l.new(tc.outputs['Object'], nz.inputs['Vector']); rp = n.new('ShaderNodeValToRGB'); l.new(nz.outputs[0], rp.inputs[0])
    rp.color_ramp.elements[0].position = .36; rp.color_ramp.elements[1].position = .6; rp.color_ramp.elements[0].color = (*hexc('#b9b3ae'), 1); rp.color_ramp.elements[1].color = (*hexc('#fff0d2'), 1); em = n.new('ShaderNodeEmission'); em.name = 'E'; em.inputs[1].default_value = E; l.new(rp.outputs[0], em.inputs[0]); finish(m, em.outputs[0], False)
    e = empty(loc); a = np.linspace(0, 2*pi, 96, endpoint=False); add('moon', [(r*math.cos(q), 0, r*math.sin(q)) for q in a], [tuple(range(96))], m, parent=e); k = mat('clockink', '#3a3550', .6, .1, 4, 0, haze=False); T = []
    for i in range(60):
        q = i*pi/30; L = .11 if i % 5 == 0 else .035; T.append(tube_d([(r*(.95-L)*math.sin(q), -.05, r*(.95-L)*math.cos(q)), (r*.95*math.sin(q), -.05, r*.95*math.cos(q))], r*(.011 if i % 5 == 0 else .004), 5))
    T.append(tube_d([(r*.975*math.cos(q), -.05, r*.975*math.sin(q)) for q in np.linspace(0, 2*pi, 97)], r*.006, 5)); v, f, _ = merge(T); add('ticks', v, f, k, parent=e); H = []
    if hands:
        for L, w in ((.5, .028), (.78, .018)):
            v = [(-w*r, -.1, -.1*r), (w*r, -.1, -.1*r), (w*r*1.5, -.1, L*r*.7), (0, -.1, L*r), (-w*r*1.5, -.1, L*r*.7)]; H.append(add('hand', v, [(0, 1, 2, 3, 4)], k, False, e))
        ball((r*.045, .05, r*.045), k, (0, -.1, 0), 14, parent=e)
    return e, H, em.inputs[1]

# ---------- people ----------
class Pair:
    """Two dolls that can move from apart into an embrace. q: 0 apart .. 1 embracing."""
    def __init__(s, loc=(0, 0, 0), sc=1, rot=0, shawl=False):
        s.r = empty(loc, (0, 0, rot), sc); s.m, s.ml, s.mh = him((0, 0, 0), -pi/2, 1, vest='navy', kurta='navy', parent=s.r, seed=8); s.w, s.pal, s.wh = her((0, 0, 0), pi/2, .95, sari='silver', blouse='plum', parent=s.r); s.wrap = None
        if shawl:
            V = []; n = 72; Z = np.linspace(0, 1, 14)
            for z in Z:
                for j in range(n):
                    a = 2*pi*j/n; k = 1+.035*math.sin(9*a+3*z)+.02*math.sin(17*a); h = .80+.52*z+.05*math.sin(3*a)*(1-z); g = lerp(1.0, .80, smooth(.55, 1, z)); V.append((.43*g*k*math.cos(a), .275*g*k*math.sin(a)+.03, h))
            o = add('wrap', V, grid_faces(14, n, True), M('shawl'), parent=s.r); o.modifiers.new('s', 'SOLIDIFY').thickness = .02; T = []
            for j in range(0, n): x, y, z = V[j]; T.append(tube_d([(x, y, z), (x*1.02, y*1.02, z-.07)], .006, 4))
            v, f, _ = merge(T); add('fr', v, f, M('gold'), parent=s.r)
        s.pose(1, 0)
    def pose(s, q, t, gap=1.6, walk=0, reach=None):
        x = lerp(gap/2, .165, q); br = .006*math.sin(t*1.5); s.m.location = (-x, 0, 0); s.w.location = (x, .05*q, 0); r = q if reach is None else max(q, reach)
        for st, sd in zip(ending(s.m), (-1, 1)): st((lerp(sd*.27, sd*.13, r), lerp(.05, .50, r), lerp(.78, 1.02+.10*(sd > 0), r)+br), lerp(.1, .17, r), lerp(.05, .0, r))
        for st, sd in zip(ending(s.w), (-1, 1)): st((lerp(sd*.25, sd*.13, r), lerp(.06, .47, r), lerp(.82, 1.27+.08*(sd < 0), r)+br), lerp(.08, .16, r), lerp(.05, .0, r))
        s.mh.rotation_euler = (-.30*q+br, .16*q, .5*q); s.wh.rotation_euler = (-.24*q-br, .14*q, .55*q); setv(s.pal, pallu_v(t, .8))
        for i, l in enumerate(s.ml): l.rotation_euler[0] = (.34*math.sin(walk*6+pi*i))*(1 if 0 < walk < 1 else 0)
def shawl_strip(n=40): return add('strip', np.zeros((n*7, 3)), grid_faces(n, 7), M('shawl'))
def strip_v(a, b, sag, t, n=40, w=.2, amp=.05):
    a, b = np.array(a), np.array(b); V = []
    for i, k in enumerate(np.linspace(0, 1, n)):
        c = a*(1-k)+b*k; ww = w*(.45+.55*math.sin(pi*k)); 
        for j, v in enumerate(np.linspace(-1, 1, 7)): V.append((c[0], c[1]+.05*math.sin(v*4+k*8+t*2)+amp*math.sin(k*7+t*1.9)*math.sin(pi*k), c[2]-sag*math.sin(pi*k)+v*ww+.4*amp*math.sin(k*11-t*2.3)*math.sin(pi*k)))
    return np.array(V)
def moonlight(E=1.5, d=(-3, -7, -5)):
    s = light('SUN', (0, 0, 9), E, '#b6c6f5', .12); s.rotation_euler = Vector(d).to_track_quat('-Z', 'Y').to_euler(); return s
def lampstring(a, b, n=9, sag=.35, name='bulb', E=7):
    P = spline([a, ((np.array(a)+np.array(b))/2-np.array([0, 0, sag])), b], 40); tube(P, .008, M('dark'), 5); g = glow(name, '#ffc070', E); v, f, _ = merge([ball_d(.04, 8, tuple(P[int((i+.5)/n*39)]-np.array([0, 0, .05]))) for i in range(n)]); add('bulbs', v, f, g)

# ---------- 1. Two terraces drift together ----------
def twin(shawl=False):
    L = terrace((-1.62, 0, 0), open_side=1, seed=1); R = terrace((1.62, 0, 0), open_side=-1, seed=2); a = lantern(L, (-1.25, -1.0, 0), 1.3, 22); b = lantern(R, (1.25, -1.0, 0), 1.3, 22); pots(L, [(-1.25, -.4), (-1.3, .95)], 3); pots(R, [(1.3, -.45), (1.25, .95)], 4); return L, R, a, b
def s1():
    cam, bg, cr = start(); moonlight(1.5); light('AREA', (1, -6, 5), 200, '#8ba3de', 5, tgt=(0, 0, 0)); w = sea(); city(gap=3); L, R, a, b = twin(); stars(46, 2.2)
    p = Pair((0, -.25, .02)); wl = light('POINT', (-.2, -1.7, 1.7), 9, '#ffb060', .3)
    def up(u, t):
        w.default_value = t*.22; k = smooth(-.14, .30, u); g = lerp(2.1, 0, k); L.location = (-1.62-g/2, 0, .05*math.sin(t*.8)*(1-k)); R.location = (1.62+g/2, 0, .05*math.sin(t*.8+2)*(1-k)); q = smooth(.24, .48, u); wk = min(1, max(0, (u-.23)/.23))
        p.pose(q, t, lerp(2.2, 2.0, k)+g, wk if wk < .85 else 0, smooth(.18, .42, u)*.9); wl.data.energy = 16+16*q
        c = smooth(.18, .95, u); aim(cam, (lerp(-1.2, .25, c), lerp(-11.8, -5.6, c), lerp(2.6, 1.55, c)), (0, 0, lerp(1.05, 1.42, c)), 44, lerp(11.8, 5.6, c), 3.2)
    return up

# ---------- 2. Tears rise as lights; then the rain answers ----------
def s2():
    cam, bg, cr = start([(0, '#4d6388'), (.05, '#40567f'), (.15, '#274066'), (.36, '#172a4a'), (.75, '#0b1730')], dict(col='#3f5680', start=8, end=44, amt=.88)); moonlight(1.0, (4, -6, -5)); sea(); city(12, 46, 60, 9); T = terrace((0, .3, 0), 5.6, 3.4); lantern(T, (-1.15, -.75, 0), 1.5, 20); lantern(T, (1.5, .3, 0), 1.3, 14, 'lan'); pots(T, [(1.35, -.8), (-1.75, .4), (2.1, .9)], 7)
    lampstring((-2.8, 1.9, 2.7), (.0, 1.7, 2.45), 9); lampstring((.0, 1.7, 2.45), (2.8, 1.9, 2.8), 9); p = Pair((0, -.35, .02)); rim = light('AREA', (0, 3, 3.5), 90, '#9fb8f0', 2, tgt=(0, -.3, 1)); wl = light('POINT', (.1, -1.5, 1.5), 12, '#ffb878', .4); R = random.Random(3)
    g = glow('tear', '#ff9c45', 5); dm = bpy.data.meshes.new('d'); v, f = lathe_d([(.001, -.05), (.026, -.035), (.036, -.008), (.028, .022), (.012, .055), (.001, .09)], 10); dm.from_pydata([tuple(x) for x in v], [], f); dm.materials.append(g); D = [(inst(dm), R.uniform(0, 1), R.random()*6.28, R.uniform(.3, 1.7), R.uniform(.35, .95), R.uniform(.34, .72)) for _ in range(130)]
    rm = bpy.data.meshes.new('r'); v, f = tube_d([(0, 0, 0), (0, 0, .3)], [.003, .007], 5); rm.from_pydata([tuple(x) for x in v], [], f); rm.materials.append(mat('rainm', '#cfdcf5', .1, .02, 3, 0, emit=.8)); RN = [(inst(rm), R.uniform(-2.6, 2.6), R.uniform(-1.4, 3.4), R.random(), R.uniform(.9, 1.2)) for _ in range(230)]
    rg = bpy.data.meshes.new('ring'); a = np.linspace(0, 2*pi, 25); v, f = tube_d([(math.cos(q), math.sin(q), 0) for q in a], .03, 5); rg.from_pydata([tuple(x) for x in v], [], f); rg.materials.append(MATS['rainm']); RG = [(inst(rg), R.uniform(-2, 2), R.uniform(-1.3, 1.5), R.random()) for _ in range(46)]
    def up(u, t):
        p.pose(1, t); rn = smooth(.5, .64, u)
        for o, ph, a, r, h, s in D:
            q = (ph+t*.085*s); on = smooth(ph*.25, ph*.25+.05, u); q = q % 1; z = .75+q*4.4; rr = .25+r*q**.8; o.location = (rr*math.cos(a+t*.12), -.35+rr*.8*math.sin(a+t*.12), z); o.scale = (max(.001, on*s*smooth(0, .10, q)*smooth(1, .8, q)),)*3
        for o, x, y, ph, s in RN: q = (ph+t*1.25*s) % 1; o.location = (x, y, 4.6-4.5*q); o.hide_render = ph > rn*1.02 or (abs(x) < .5 and abs(y+.35) < .45)
        for o, x, y, ph in RG: q = (ph+t*1.1) % 1; o.location = (x, y, .025); o.scale = (.02+.13*q, .02+.13*q, .12*(1-q)); o.hide_render = ph > rn*1.02
        wl.data.energy = 12+5*math.sin(t*.9); an = lerp(-.42, .30, smooth(-.1, 1.1, u)); D_ = lerp(5.3, 6.3, smooth(.2, 1, u)); aim(cam, (D_*math.sin(an), -.35-D_*math.cos(an), 1.7), (0, -.3, lerp(1.45, 1.6, u)), 46, D_, 2.4)
    return up

# ---------- 3. The hourglass ----------
def s3():
    cam, bg, cr = start([(0, '#6a5470'), (.05, '#5a4b72'), (.16, '#35376a'), (.36, '#1b2650'), (.75, '#0d1634')], dict(col='#4d4672', start=10, end=40, amt=.88)); moonlight(1.0, (3, -5, -5)); light('AREA', (-4, -4, 5), 330, '#ffc890', 2.5, tgt=(0, 0, .3)); light('AREA', (3.5, 3, 4), 260, '#8fa8f0', 2.5, tgt=(0, 0, .5)); box((60, 60, .3), M('wood_x'), (0, 14, -3.15)); R = random.Random(6)
    def Rg(z): s = abs(z)/2.6; return .055+1.42*smooth(0, .55, s)*(1-.42*smooth(.68, 1.0, s))
    Z = np.linspace(-2.6, 2.6, 90); V = []; n = 72
    for z in Z:
        for j in range(n): a = 2*pi*j/n; V.append((Rg(z)*math.cos(a), Rg(z)*math.sin(a), z))
    add('glass', V, grid_faces(90, n, True), bead_glass('hg', '#eef2fa'))
    for s in (-1, 1): v, f = lathe_d([(1.0, 0), (1.72, 0), (1.78, .06), (1.78, .16), (1.7, .22), (1.5, .24), (1.45, .33), (1.0, .34)] if s < 0 else [(1.0, 0), (1.45, .01), (1.5, .1), (1.7, .12), (1.78, .18), (1.78, .28), (1.72, .34), (1.0, .34)], 60); add('cap', v, f, M('wood'), loc=(0, 0, -2.94 if s < 0 else 2.6))
    for a in (.55, pi-.55, -pi/2+pi): v, f = lathe_d([(.09, -2.6), (.09, -2.4), (.055, -2.3), (.05, -1.3), (.1, -.12), (.06, 0), (.1, .12), (.05, 1.3), (.055, 2.3), (.09, 2.4), (.09, 2.6)], 16); add('col', v, f, M('brass'), loc=(1.6*math.cos(a), 1.6*math.sin(a), 0))
    sm = mat('sand', '#e8b877', .95, .1, 14, .9, 120, emit=.06); nr, ns = 30, 48
    def top(L):
        V = []
        for i in range(nr):
            k = i/(nr-1)
            if k < .5: r = Rg(L)*.985*(k*2); z = L-.16*math.exp(-(r/.35)**2)
            else: z = lerp(L, .02, (k-.5)*2); r = Rg(z)*.985
            for j in range(ns): a = 2*pi*j/ns; V.append((r*math.cos(a), r*math.sin(a), z))
        return V
    def bot(h):
        V = []; base = -2.58
        for i in range(nr): k = i/(nr-1); r = Rg(-2.2)*.93*k; z = min(base+.42+h*(1-k)**1.15+.02*math.sin(k*30), -.05); V += [(r*math.cos(2*pi*j/ns), r*math.sin(2*pi*j/ns), z) for j in range(ns)]
        return V
    ts = add('ts', top(1.5), grid_faces(nr, ns, True), sm); bs = add('bs', bot(.3), grid_faces(nr, ns, True), sm); st = tube([(0, 0, .1), (0, 0, -1), (0, 0, -2.4)], [.05, .028, .035], sm, 8); base = ts.data
    for i, (x, y, s, r) in enumerate([(-.62, -.25, .36, .2), (.6, -.1, .4, -.2), (.1, .55, .42, 0), (-.35, .5, .3, .4), (.45, .45, .3, -.3)]): house((x, y, -2.3), r, s, ('wall', 'wall2')[i % 2])
    light('POINT', (0, -.65, -1.75), 5, '#ffb35c', .1); p = Pair((0, 0, 1.4), .74, shawl=True); wl = light('POINT', (.05, -.75, 2.0), 13, '#ffc080', .15); GR = [(ball(.012, sm, seg=6), R.random(), R.uniform(-.03, .03), R.uniform(-.03, .03)) for _ in range(40)]
    for x, y, r in ((-2.5, -.5, .4), (2.4, .3, -.5)): letter_stack((x, y, -3), 6, 1.2, .9, int(r*10)+9, .08)
    k = empty((2.15, -1.35, -2.99), (0, 0, .5)); v, f = lathe_d([(.3, 0), (.34, .02), (.34, .07), (.3, .09)], 40); add('w', v, f, M('brass'), parent=k); lantern(None, (-1.95, -1.4, -3.0), 1.9, 26)
    def up(u, t):
        L = lerp(1.22, .82, u); setv(ts, top(L)); setv(bs, bot(lerp(.25, .95, u))); p.pose(1, t); p.r.location = (0, 0, L-.17); p.r.rotation_euler = (0, 0, .15*math.sin(t*.25)); wl.location = (.05, -.7, L+.62)
        for o, ph, x, y in GR: q = (ph+t*.9) % 1; o.location = (x*(1+q), y*(1+q), -.05-2.0*q*q)
        an = lerp(-.38, .28, smooth(-.1, 1.1, u)); D_ = lerp(10.6, 9.0, smooth(.1, 1, u)); aim(cam, (D_*math.sin(an), -D_*math.cos(an), lerp(1.5, 1.8, u)), (0, 0, lerp(1.35, 1.5, u)), 44, D_-.1, 3.0)
    return up

# ---------- 4. The moon is a clock; it stops ----------
def s4():
    cam, bg, cr = start([(0, '#6c78a8'), (.05, '#56669a'), (.16, '#2f4278'), (.36, '#182850'), (.75, '#0b1632')]); moonlight(1.3, (-2, -8, -3.4)); w = sea(-5); city(20, 60, 60, 5, -5); T = terrace((0, .3, 0), 5.8, 3.2, dome=False); mc, H, E = moonclock((0, 44, 8.0), 8.0, .85); light('AREA', (0, 8, 5), 320, '#ffe9c8', 3.5, tgt=(0, 0, 1)); light('AREA', (-3, -5, 3), 170, '#ffb984', 2, tgt=(0, 0, 1)); a = lantern(T, (-1.5, -.8, 0), 1.5, 24); lantern(T, (1.75, .6, 0), 1.3, 16); pots(T, [(1.6, -.6), (-2.1, .7), (-1.1, 1.1), (2.3, 1.0)], 5); p = Pair((0, -.2, .02), shawl=True); R = random.Random(8)
    for x in (-2.75, 2.75): tree((x, 1.55, 0), 2.9, ('white', 'leaf2'), 11+int(x), 900, .07)
    pt = bpy.data.meshes.new('pt'); v, f = petal_ring(1, .09, .032, .02); pt.from_pydata(v, [], f); pt.materials.append(M('white')); P = [(inst(pt), R.uniform(-2.6, 2.6), R.uniform(-2.2, 2.5), R.random(), R.random()*6, R.uniform(.7, 1.3)) for _ in range(120)]
    def up(u, t):
        # time runs down and stops as the night is held (u ~ .78)
        k = min(1, u/.78); s = t if k < .0 else (10.8*.78)*(k-.0)*(1-.5*k)*1.0; w.default_value = s*.25; p.pose(1, t); stop = smooth(.72, .84, u)
        H[1].rotation_euler = (0, -1.1+s*.62, 0); H[0].rotation_euler = (0, .35+s*.05, 0); E.default_value = (.8+.3*stop)
        for o, x, y, ph, a, z in P: q = (ph+s*.10*z) % 1; o.location = (x+.35*math.sin(s*.9+a), y+.2*math.cos(s*.7+a), 4.4*(1-q)); o.rotation_euler = (s*1.4+a, s+a, a); o.scale = (z,)*3
        aim(cam, (lerp(-.5, .15, smooth(0, 1, u)), lerp(-5.9, -7.6, smooth(0, 1, u)), lerp(1.0, 1.15, u)), (0, 0, lerp(1.6, 1.85, u)), 42, lerp(5.8, 7.5, smooth(0, 1, u)), 4.5)
    return up

# ---------- 5. The terraces pull away; the shawl holds ----------
def s5():
    cam, bg, cr = start([(0, '#5a6890'), (.05, '#4a5a86'), (.15, '#293a66'), (.35, '#152242'), (.75, '#09122a')]); moonlight(1.4, (3, -6, -5)); light('AREA', (-1, -6, 5), 170, '#8ba3de', 5, tgt=(0, 0, 0)); w = sea(); G = city(gap=3, seed=12, groups=4); L, R, a, b = twin(); stars(46, 2.2, 7); p = Pair((0, -.3, .02)); sh = shawl_strip(); wl = light('POINT', (0, -2.0, 1.8), 42, '#ffb060', .3)
    def up(u, t):
        w.default_value = t*.22+4; g = 1.5*smooth(.04, .55, u)-.55*smooth(.60, .98, u); br = .06*math.sin(t*1.0); L.location = (-1.62-g/2, 0, .4*br); R.location = (1.62+g/2, 0, -.4*br); d = lerp(1.0, 1.15, smooth(0, .4, u))+g; p.pose(0, t, d, 0, .82); ten = smooth(.35, .62, u); x = d/2-.47
        y0 = -.3; setv(sh, strip_v((-x, y0-.02, 1.08), (x, y0-.02, 1.13), lerp(.38, .05, ten), t, w=lerp(.24, .15, ten), amp=lerp(.07, .035, ten)))
        p.mh.rotation_euler = (-.05, 0, .1); p.wh.rotation_euler = (-.05, 0, -.1); lean = .07*smooth(.5, .7, u); p.m.rotation_euler = (lean, 0, -pi/2); p.w.rotation_euler = (lean, 0, pi/2)
        for i, e in enumerate(G): e.default_value = 3.2*(1-.85*smooth(.15+.2*i, .22+.2*i, u))
        c = smooth(0, 1, u); aim(cam, (lerp(1.5, -.6, c), lerp(-6.8, -9.2, c), lerp(1.75, 1.9, c)), (0, 0, lerp(1.35, 1.4, c)), 44, lerp(6.9, 9.0, c), 3.2)
    return up

# ---------- 6. One lamp left ----------
def s6():
    cam, bg, cr = start(); mo = moonlight(1.3); fl = light('AREA', (1, -6, 5), 130, '#8ba3de', 5, tgt=(0, 0, 0)); w = sea(); G = city(gap=3, seed=3, groups=6); L, R, a, b = twin(); mc, H, E = moonclock((1.6, 70, 18.5), 6.2, 1.05); H[1].rotation_euler = (0, .6, 0); H[0].rotation_euler = (0, .1, 0); p = Pair((0, -.25, .02), shawl=True); wl = light('POINT', (-.7, -1.4, 1.7), 22, '#ffb878', .25); wn = MATS['win'].node_tree.nodes['E'].inputs[1]
    se = stars(80, 0)
    def up(u, t):
        w.default_value = t*.2+9; p.pose(1, t); c = smooth(.05, .88, u)
        for i, e in enumerate(G): e.default_value = 3.2*(1-smooth(.28+.07*i, .33+.07*i, u))
        wn.default_value = 5*(1-.93*smooth(.6, .72, u)); b[1].data.energy = 22*(1-smooth(.66, .72, u)); a[1].data.energy = 24; se.default_value = 5*smooth(.45, .8, u); bpy.data.objects['stars'].hide_render = bool(se.default_value < .25); mo.data.energy = 1.3-.35*c
        aim(cam, (lerp(.55, -.5, c), lerp(-3.3, -12.2, c), lerp(1.55, 2.7, c)), (lerp(.02, 0, c), 0, lerp(1.62, 3.2, c)), 44, lerp(3.1, 12, c), 3.0)
    return up
SCENES = [s1, s2, s3, s4, s5, s6]
