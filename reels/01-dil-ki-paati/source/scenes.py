"""Six scenes. Each builder returns update(u, t): u = 0..1 progress in shot, t = seconds in shot."""
from kit import *
import kit

# ---------- 1. The heart as a pen: flowers grow out of the written line ----------
def s1():
    cam, bg, cr = reset([(0, '#e9b48f'), (.03, '#e8a98f'), (.12, '#b98a97'), (.3, '#5f7487'), (.7, '#2c4a5c')], dict(col='#c99a92', start=12, end=48, amt=.85), .75)
    light('SUN', (0, 0, 9), 3.4, '#ffc58e', .12, tgt=(6, 5, 3.5)); light('AREA', (-5, -4, 7), 260, '#8fb6cc', 5, tgt=(0, 3, 0))
    # the letter itself is the ground
    nx, ny = 60, 110; V = []
    for j in range(ny):
        for i in range(nx):
            x = -5.2+10.4*i/(nx-1); y = -7+25*j/(ny-1); z = .045*math.sin(x*1.1+y*.5)+.03*math.sin(y*1.7)+.5*smooth(4.2, 5.4, abs(x))*(.6+.4*math.sin(y*.6)); V.append((x, y, z))
    gz = lambda x, y: .045*math.sin(x*1.1+y*.5)+.03*math.sin(y*1.7)
    add('page', V, grid_faces(ny, nx), M('paper')); box((60, 80, .3), M('wood_x'), (0, 20, -.5))
    px = lambda y: 1.0*math.sin(y*.52-.6)+.12*y*.5
    rl = [box_d(9.6, .014, .006, (0, -5.72+.52*i, .05)) for i in range(34)]+[box_d(.03, 25, .006, (-3.6, 5.5, .06))]; v, f, _ = merge(rl); add('rules', v, f, mat('rule', '#b98f8a', .8, .05, 3, 0), False)
    sv, sf = scribble(8.4, 34, 4, -5.6, .52, .021, lambda x, y: abs(x-px(y)) < 1.25 or y > 11.5); add('ink', sv, sf, M('ink'))
    house((1.0, 13.6, 0), .12, 1.9); light('POINT', (.6, 11.9, 1.2), 90, '#ffb35c', .4)
    tree((3.3, 13.8, 0), 3.6, ('pink', 'pink2'), 5, 2600, .1); tree((-1.7, 15.2, 0), 2.7, ('leaf', 'leaf2'), 8, 1800, .09)
    letter_stack((-3.4, 9.2, 0), 26, 2, 1.5, 1, .085); letter_stack((-3.9, 5.2, 0), 13, 1.8, 1.3, 2, .085); letter_stack((3.9, 8.7, 0), 17, 1.9, 1.4, 3, .085); letter_stack((3.6, 4.2, 0), 7, 1.7, 1.3, 6, .085)
    falling = [(envelope(s=2.6), (-3.4+.1*i, 9.2, 2.35+.06*i), 3.6+1.5*i) for i in range(4)]
    # line of ink + flowers
    ys = np.linspace(-6, 11.6, 240); path = np.array([(px(y), y, gz(px(y), y)+.02) for y in ys]); line = tube(path, .05, M('thread'), 8); full = tube_v(path, .05, 8).reshape(240, 8, 3)
    R = random.Random(11); kinds = [flower_mesh(k, h, R) for k, h in (('rose', .62), ('mari', .5), ('pink', .7), ('violet', .55), ('daisy', .62), ('rose', .8), ('mari', .7), ('pink', .5))]; fl = []
    for i in range(330):
        y = R.uniform(-5.4, 11.4); sd = R.choice((-1, 1)); x = px(y)+sd*(.16+abs(R.gauss(0, .42))); o = inst(kinds[R.randrange(8)], loc=(x, y, gz(x, y)), rot=(R.uniform(-.15, .15), R.uniform(-.15, .15), R.random()*6)); fl.append((o, y, R.uniform(.5, .98), R.random()*6))
    # giant pen, heart cut in the nib
    pen = empty(); b = [(.0, 0), (.035, .1), (.13, .42), (.17, .62)]
    v, f = lathe_d([(.01, 0), (.05, .16), (.16, .5), (.17, .62)], 24, 1, .35); add('nib', v, f, M('gold'), parent=pen)
    v, f = lathe_d([(.15, .55), (.2, .72), (.235, 1.1), (.25, 1.12), (.25, 1.2), (.235, 1.22), (.26, 2.2), (.25, 3.2), (.2, 3.7), (.06, 3.86)], 32); add('barrel', v, f, mat('lac', '#a3203a', .18, .12, 5, 0, spec=.6), parent=pen)
    for z in (1.16, 3.05): v, f = lathe_d([(.262, z-.05), (.275, z-.04), (.275, z+.04), (.262, z+.05)], 32); add('band', v, f, M('gold'), parent=pen)
    a = np.linspace(0, 2*pi, 40, endpoint=False); hv = [(.0045*16*math.sin(q)**3, -.075, .43+.0045*(13*math.cos(q)-5*math.cos(2*q)-2*math.cos(3*q)-math.cos(4*q))) for q in a]
    add('heart', hv, [tuple(range(40))], glow('heart', '#ff5a4a', 7), parent=pen)
    hl = light('POINT', (0, 0, 0), 14, '#ff7a55', .1)
    man, lg, hd = him((0, 0, 0), 0, 1.0, ((.12, .5, 1.2), (.36, .5, 1.0)))
    P = [(o, x, y, z, k) for o, x, y, z, k in [(envelope(s=.8), R.uniform(-2.5, 2.5), R.uniform(2, 9), R.uniform(2.2, 3.4), R.random()*6) for _ in range(5)]]
    def up(u, t):
        yp = lerp(-1.4, 4.4, u); xp = px(yp); g = gz(xp, yp); w = t*4.4
        pen.location = (xp, yp, g+.03); pen.rotation_euler = (.34+.02*math.sin(w), .13+.05*math.sin(t*2.6), .1); hl.location = (xp, yp-.3, .35)
        i = np.searchsorted(ys, yp); V = full.copy(); V[i:] = path[min(i, 239)]; setv(line, V.reshape(-1, 3))
        man.location = (xp-.3, yp-1.0, gz(xp, yp-1)+.03*abs(math.sin(w))); man.rotation_euler = (-.07, 0, -.1+.03*math.sin(w))
        lg[0].rotation_euler[0] = .38*math.sin(w); lg[1].rotation_euler[0] = -.38*math.sin(w)
        for o, y, s, p in fl:
            k = smooth(.15, 1.7, yp-y); k = k*(1+.25*math.sin(k*pi)); o.scale = (max(.001, s*k),)*3; o.rotation_euler[0] = .07*math.sin(t*1.6+p)+.04
        for o, (x, y, z), t0 in falling:
            d = max(0, t0-t); o.location = (x+.5*math.sin(d*2)*min(d, 1), y, z+d*1.6+.0); o.rotation_euler = (.25*math.sin(d*3)*min(1, d), .3*math.sin(d*2.2)*min(1, d), .2+z)
        for o, x, y, z, p in P: o.location = (x+.6*math.sin(t*.5+p), y+t*.35, z+.25*math.sin(t*.9+p)); o.rotation_euler = (.5+.3*math.sin(t+p), .4*math.sin(t*.8+p), p+t*.2)
        cy = lerp(-8.6, -4.6, u); aim(cam, (lerp(-.55, .5, u), cy, lerp(3.9, 4.6, u)), (lerp(.1, .75, u), cy+10, lerp(2.55, 2.75, u)), 42, 7.6, 3.2)
    return up

# ---------- 2. Two paper cliffs, letters that circle back ----------
def s2():
    cam, bg, cr = reset([(0, '#8b7793'), (.04, '#a98597'), (.13, '#6d6f91'), (.32, '#33486b'), (.7, '#182a48')], dict(col='#75749a', start=11, end=48, amt=.74), .7)
    light('SUN', (0, 0, 9), .9, '#a9b9f0', .3, tgt=(3, 4, -4)); light('AREA', (4, -4, 6), 300, '#8aa3d8', 4, tgt=(0, 1, 0))
    w = mat('water', '#24375c', .08, .2, 2, .35, 5); add('water', [(-60,-20,-3.6), (60,-20,-3.6), (60,90,-3.6), (-60,90,-3.6)], [(0,1,2,3)], w)
    wn = w.node_tree.nodes; wt = [x for x in wn if x.type == 'TEX_NOISE' and x.inputs['Scale'].default_value == 5][0]; wt.noise_dimensions = '4D'
    letter_stack((-1.1, .3, -3.9), 52, 3.5, 2.8, 1, .075, False, jitter=.16)
    house((-2.05, .75, 0), -.55, 1.15, 'wall2'); box((2.9, 1.9, .07), M('wood'), (-.55, .3, .02))
    rl = [box_d(2.6, .07, .06, (-.3, 1.2, .82)), box_d(2.6, .05, .04, (-.3, 1.2, .22)), box_d(.07, 1.7, .06, (.98, .37, .82))]
    for x in np.linspace(-1.55, .98, 14): rl.append(box_d(.045, .045, .8, (x, 1.2, .42)))
    for y in np.linspace(-.35, 1.0, 7): rl.append(box_d(.045, .045, .8, (.98, y, .42)))
    v, f, _ = merge(rl); add('rail', v, f, M('dark'), False)
    lamp = empty((.98, 1.2, .85)); ball((.09, .09, .12), glow('lamp', '#ffbf66', 14), (0, 0, .16), 14, parent=lamp); v, f = lathe_d([(.12, 0), (.12, .03), (.03, .04)], 16); add('b', v, f, M('dark'), parent=lamp); v, f = lathe_d([(.13, .29), (.05, .37), (.01, .42)], 16); add('c', v, f, M('dark'), parent=lamp)
    L = light('POINT', (.8, .9, 1.15), 34, '#ffae55', .12); light('POINT', (-1.3, -.7, 1.1), 26, '#ffb35c', .2)
    man, lg, hd = him((-.12, .72, .055), -.32, 1.0, ((-.2, .36, .86), (.24, .36, .86)))
    pot = [(-1.25, 1.02), (.72, -.25)]; R = random.Random(4); fk = [flower_mesh(k, .4, R) for k in ('rose', 'pink', 'daisy')]
    for x, y in pot:
        v, f = lathe_d([(.1, 0), (.15, .22), (.17, .23), (.17, .28), (.13, .28)], 20); add('pot', v, f, M('tile'), loc=(x, y, .05))
        for i in range(9): inst(R.choice(fk), loc=(x+R.uniform(-.09, .09), y+R.uniform(-.09, .09), .28), rot=(R.uniform(-.4, .4), R.uniform(-.4, .4), R.random()*6))
    # her side
    letter_stack((3.1, 14.5, -3.9), 58, 5, 4, 7, .075, False, jitter=.2); house((3.0, 14.6, .45), .12, 1.7); tree((4.9, 15.2, .45), 3.4, ('pink', 'pink2'), 4, 2000, .1); tree((1.3, 15.6, .45), 2.1, ('leaf', 'leaf2'), 6, 1200, .09)
    hl = light('POINT', (2.6, 12.9, 2.1), 80, '#ffb35c', .3); woman, pal, _ = her((3.0, 13.15, 1.95), pi+.15, .75)
    for i, (x, y, n, s) in enumerate([(-6.5, 20, 48, 1.2), (8.5, 24, 60, 1.3), (-2.5, 30, 50, 1.4), (4, 38, 66, 1.6), (-10, 34, 62, 1.6)]):
        letter_stack((x, y, -3.8), n, 5, 4, 20+i, .08, False, jitter=.25); house((x, y, -3.8+n*.08), R.uniform(-.4, .4), s); tree((x+1.7, y+.4, -3.8+n*.08), 2.6, ('leaf2',), i+30, 700, .13)
    # thread: reaches out from his rail, not yet across
    ths = tube(np.zeros((60, 3))+np.arange(60)[:, None]*.01, .022, M('thread'), 6)
    let = [fold_letter() for _ in range(24)]; pr = [(R.random(), R.uniform(.75, 1.7), R.uniform(-.6, 1.5), R.uniform(.5, .85), R.random()*6) for _ in let]
    def up(u, t):
        wt.inputs['W'].default_value = t*.35
        for i, ((e, a, b), (p, r, z, s, ph)) in enumerate(zip(let, pr)):
            q = (p+t*.075) % 1; out = smooth(0, .5, q)*smooth(1, .5, q)*(1-.62*smooth(.45, .95, u)); ang = q*2*pi+ph*.12
            x = .1+1.0*out+r*math.cos(ang*1.0-1.2)*.9; y = 1.0+10.2*out+r*math.sin(ang-1.2)*.8+.5; zz = 1.5+z*.8+.9*out+.12*math.sin(t*1.5+ph)
            e.location = (x, y, zz); e.scale = (s*smooth(0, .05, q)*smooth(1, .95, q)+.001,)*3; e.rotation_euler = (.35*math.sin(t+ph)+.25, .35*math.sin(t*.8+ph), -ang+ph); fl = .35+.5*math.sin(t*6.5+ph); a.rotation_euler[1] = fl; b.rotation_euler[1] = -fl
        end = np.array([lerp(1.3, 2.1, smooth(0, .8, u)), lerp(3, 8.6, smooth(0, .8, u)), .35+.15*math.sin(t*1.1)]); s0 = np.array([.55, 1.22, .86]); k = np.linspace(0, 1, 60)[:, None]
        P = s0*(1-k)+end*k; P[:, 2] -= 1.1*np.sin(k[:, 0]*pi)*.7; P[:, 0] += .16*np.sin(k[:, 0]*9+t*1.4)*k[:, 0]; P[-14:, 2] += .35*np.linspace(0, 1, 14)**2; setv(ths, tube_v(P, .022, 6))
        hd.rotation_euler = (-.05+.05*math.sin(t*.6), 0, -.28+.22*smooth(.3, .6, u)); setv(pal, pallu_v(t)); hl.data.energy = 80+45*smooth(.5, .8, u)
        L.data.energy = 34*(1+.05*math.sin(t*7)+.04*math.sin(t*11.3))
        aim(cam, (lerp(1.55, .95, u), lerp(-6.2, -5.1, u), lerp(2.0, 2.25, u)), (lerp(.75, .7, u), 4, lerp(1.55, 1.6, u)), 46, 6.6, 3.2)
    return up

# ---------- 3. The quilt is the dream; it is still there at dawn ----------
def quilt_mat():
    m = bpy.data.materials.new('quilt'); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.clear()
    tc = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1.9, 1.9, 0); l.new(tc.outputs['Object'], mp.inputs[0])
    fl = n.new('ShaderNodeVectorMath'); fl.operation = 'FLOOR'; l.new(mp.outputs[0], fl.inputs[0]); wn = n.new('ShaderNodeTexWhiteNoise'); l.new(fl.outputs[0], wn.inputs['Vector'])
    r = n.new('ShaderNodeValToRGB'); r.color_ramp.interpolation = 'CONSTANT'; l.new(wn.outputs[0], r.inputs[0]); cols = ['#3d6d72', '#b85a66', '#e2cfa8', '#d8953f', '#5b6f94', '#c98d86', '#6f8a58', '#efe0c4']
    while len(r.color_ramp.elements) < 8: r.color_ramp.elements.new(.5)
    for i, c in enumerate(cols): r.color_ramp.elements[i].position = i/8; r.color_ramp.elements[i].color = (*hexc(c), 1)
    fr = n.new('ShaderNodeVectorMath'); fr.operation = 'FRACTION'; l.new(mp.outputs[0], fr.inputs[0]); sp = n.new('ShaderNodeSeparateXYZ'); l.new(fr.outputs[0], sp.inputs[0])
    def mth(op, a, b):
        x = n.new('ShaderNodeMath'); x.operation = op
        for i, q in enumerate((a, b)):
            if isinstance(q, (int, float)): x.inputs[i].default_value = q
            else: l.new(q, x.inputs[i])
        return x.outputs[0]
    ds = [mth('ABSOLUTE', mth('SUBTRACT', sp.outputs[i], .5), 0) for i in (0, 1)]; ed = mth('MAXIMUM', *ds)
    vo = n.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 13; l.new(tc.outputs['Object'], vo.inputs['Vector']); dot = mth('LESS_THAN', vo.outputs['Distance'], .2)
    mx = n.new('ShaderNodeMix'); mx.data_type = 'RGBA'; l.new(mth('MULTIPLY', dot, .4), mx.inputs[0]); l.new(r.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = (*hexc('#f7ead0'), 1)
    p = n.new('ShaderNodeBsdfPrincipled'); p.inputs['Roughness'].default_value = .92; p.inputs['Sheen Weight'].default_value = .3; l.new(mx.outputs[2], p.inputs['Base Color'])
    nz = n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 45; l.new(tc.outputs['Object'], nz.inputs['Vector']); h = mth('SUBTRACT', mth('MULTIPLY', nz.outputs[0], .35), mth('MULTIPLY', mth('GREATER_THAN', ed, .455), .7))
    b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .8; b.inputs['Distance'].default_value = .035; l.new(h, b.inputs['Height']); l.new(b.outputs[0], p.inputs['Normal']); finish(m, p.outputs[0]); return m
def s3():
    cam, bg, cr = reset([(0, '#4a4a78'), (.05, '#46507f'), (.15, '#2c3d6b'), (.35, '#182a52'), (.7, '#0e1b3a')], dict(col='#46507f', start=8, end=34, amt=.8), .7)
    night = [hexc(c) for c in ('#4a4a78', '#46507f', '#2c3d6b', '#182a52', '#0e1b3a')]; dawn = [hexc(c) for c in ('#ffc98a', '#f7b088', '#d99a9c', '#8fa0bd', '#5a7fa6')]
    moon = light('SUN', (0, 0, 9), .9, '#9db4f5', .2, tgt=(4, 5, -4)); sun = light('SUN', (0, 0, 9), 0, '#ffb36b', .1, tgt=(-4, -6, 3.2)); sun.rotation_euler = Vector((-4, -8, -3.6)).to_track_quat('-Z', 'Y').to_euler(); fill = light('AREA', (-3, -4, 5), 60, '#8ea6e0', 4, tgt=(0, 0, 0))
    def hz(x, y):
        k = smooth(.7, 4, y); h = .42*math.sin(x*.9+1.2+y*.35)*math.sin(y*.62+.4)+.16*math.sin(x*1.7-y*.8)+1.0*math.exp(-((x-1.3)**2/5+(y-7.2)**2/6))+1.25*math.exp(-((x+2.6)**2/5+(y-9.5)**2/7))
        fold = .05*math.sin(x*5+math.sin(y*2.2)*1.2)*smooth(0, .5, y); return .34+.16*math.exp(-(x/.55)**2)*(1-k)+k*(h+.35)+fold-.95*smooth(3.4+.25*max(y-1, 0), 4.6+.25*max(y-1, 0), abs(x))
    nx, ny = 120, 150; V = [(-6+12*i/(nx-1), .12+16*j/(ny-1), 0) for j in range(ny) for i in range(nx)]; V = [(x, y, hz(x, y)) for x, y, _ in V]; add('quilt', V, grid_faces(ny, nx), quilt_mat())
    sh = M('ivory'); box((7.4, 6, .5), sh, (0, -.5, .02), .16); box((8, 18, .5), M('wood_x'), (0, 6, -.6)); box((60, 80, .2), mat('floor', '#4e3427', .5, .3, 3, .3, 9, stretch=(.6, 6, 6)), (0, 20, -1.6))
    for q in (-1, 1):
        v, f = lathe_d([(.13, -1.4), (.13, .7), (.18, .74), (.1, .86), (.17, 1.0), (.1, 1.12), (.09, 2.4), (.16, 2.5), (.09, 2.6), (.08, 5)], 20); add('post', v, f, M('wood'), loc=(q*1.95, -2.05, 0))
    # pillow
    n = 26; V = []; F = []
    for sd in (1, -1):
        for j in range(n):
            for i in range(n):
                a, b = 2*i/(n-1)-1, 2*j/(n-1)-1; e = (max(0, 1-a**4)*max(0, 1-b**4))**.42; V.append((a*.92*(1-.07*b*b), b*.5*(1-.09*a*a)-1.02, .36+sd*.2*e-(.09*math.exp(-(a*a/.06+b*b/.4)) if sd > 0 else 0)))
    F = grid_faces(n, n)+[x[::-1] for x in grid_faces(n, n, off=n*n)]; add('pillow', V, F, mat('pil', '#e8d8d2', .9, .05, 5, .4, 60, sheen=.3))
    hip = empty((0, .2, .42)); man, lg, hd = him((0, 0, -.72), 0, 1, ((-.29, .13, .76), (.29, .13, .76)), legs=False, parent=hip)
    R = random.Random(9); wins = glow('w3', '#ffb75a', 5); vill = [(1.5, 7.0, .5, .1), (.75, 5.5, .33, -.2), (2.3, 5.6, .36, .3), (-1.35, 5.9, .37, -.2), (-2.5, 8.7, .5, -.25), (-.55, 7.5, .42, .1), (2.9, 8.8, .46, .3), (.7, 9.6, .5, 0), (-1.75, 4.3, .29, .25), (-1.2, 9.9, .45, -.1)]; pl = []
    for i, (x, y, s, r) in enumerate(vill):
        house((x, y, min(hz(x+a*s, y+b*s) for a in (-.7, 0, .7) for b in (-.6, .6))-.01), r, s, ('wall', 'wall2')[i % 2], win='win' if False else 'win', floors=2 if i % 3 else 2); pl.append(light('POINT', (x-.1, y-.75*s-.25, hz(x, y)+.5*s), 8*s, '#ffb35c', .1))
    for i in range(26):
        x, y = R.uniform(-3.4, 3.6), R.uniform(3.3, 10.5)
        if min((x-a)**2+(y-b)**2 for a, b, *_ in vill) > .55 and abs(x-.2) > .35: tree((x, y, hz(x, y)-.04), R.uniform(.6, 1.05), R.choice([('leaf', 'leaf2'), ('leaf2',), ('pink', 'pink2')]), i, 420, .045)
    woman, pal, _ = her((.35, 3.35, hz(.35, 3.35)-.02), pi-.05, .52, ((-.16, .3, 1.05), (.3, .2, .8))); ln = empty((.4, 3.12, hz(.35, 3.35)+.48)); ball((.045, .045, .06), glow('ln', '#ffc268', 16), parent=ln); wl = light('POINT', (.42, 3.02, hz(.35, 3.35)+.5), 6, '#ffb860', .05)
    fk = [flower_mesh(k, .3, R) for k in ('rose', 'mari', 'pink', 'daisy', 'violet')]; fl = []
    for i in range(170):
        x, y = R.uniform(-3, 3), R.uniform(1.5, 7.5); fl.append((inst(R.choice(fk), loc=(x, y, hz(x, y)-.02), rot=(R.uniform(-.2, .2), R.uniform(-.2, .2), R.random()*6)), y, R.uniform(.45, .95)))
    st = []
    for i in range(70): st.append(ball_d(R.uniform(.05, .11), 6, (R.uniform(-22, 22), 60, R.uniform(6, 40))))
    v, f, _ = merge(st); sg = glow('stars', '#fff1d0', 5); so = add('stars', v, f, sg)
    def up(u, t):
        d = smooth(.47, .78, u)
        for e, a, b in zip(cr.elements, night, dawn): e.color = tuple(lerp(x, y, d) for x, y in zip(a, b))+(1,)
        set_haze([lerp(x, y, d) for x, y in zip(night[1], dawn[1])], lerp(.8, .85, d)); bg.inputs[1].default_value = lerp(.7, .72, d)
        sun.data.energy = 3.6*d; moon.data.energy = .9*(1-d); fill.data.energy = lerp(60, 130, d); fill.data.color = [lerp(a, b, d) for a, b in zip(hexc('#8ea6e0'), hexc('#ffd6b0'))]
        so.hide_render = d > .55; so.scale = (1, 1, 1)
        sg.node_tree.nodes['E'].inputs[1].default_value = 5*(1-d); MATS['win'].node_tree.nodes['E'].inputs[1].default_value = lerp(5.5, 1.6, d)
        for i, p in enumerate(pl): p.data.energy = 9*smooth(.02+.03*i, .12+.03*i, u+.12)*(1-.85*d)
        r = smooth(.50, .82, u); hip.rotation_euler[0] = lerp(1.44, .06, r)+.012*math.sin(t*1.6); hip.location[2] = .42+.012*math.sin(t*1.6); hd.rotation_euler[0] = lerp(-.12, .1, r)-.18*math.sin(pi*r)
        for o, y, s in fl: k = smooth(0, .14, u-.50-.035*y); o.scale = (max(.001, s*k*(1+.2*math.sin(pi*k))),)*3
        setv(pal, pallu_v(t)); wl.data.energy = 7*(1-.6*d)
        aim(cam, (lerp(-.5, .15, u), lerp(-5.0, -5.5, u), lerp(3.35, 2.55, smooth(.2, .9, u))), (lerp(.1, .2, u), 3.2, lerp(1.45, 2.15, smooth(.2, .9, u))), 41, lerp(6.2, 6.5, u), 3.5)
    return up

# ---------- 4. The tangle of thoughts becomes a mala ----------
def s4():
    cam, bg, cr = reset([(0, '#7a5a50'), (.06, '#8a6a5c'), (.2, '#3f5f66'), (.42, '#23464f'), (.8, '#14303a')], dict(col='#6f564e', start=13, end=34, amt=.92), .8)
    light('AREA', (-4, -4, 6), 820, '#ffcf98', 2.5, tgt=(0, 0, 1.4)); light('AREA', (5, 1, 4), 260, '#86c4cc', 3, tgt=(0, 0, 1.6)); light('AREA', (0, 5, 4), 260, '#ffb27a', 3, tgt=(0, 0, 1.5))
    box((60, 40, .3), M('wood_x'), (0, 8, -2.35)); R = random.Random(5)
    # spool stage
    v, f = lathe_d([(1.0, -2.2), (1.05, -2.15), (1.05, -1.98), (.95, -1.9), (.62, -1.86), (.62, -.55), (.95, -.5), (1.05, -.43), (1.05, -.27), (1.0, -.22)], 56); add('spool', v, f, M('wood'))
    P = [((.68+.03*math.sin(i*1.7))*math.cos(i*.35), (.68+.03*math.sin(i*1.7))*math.sin(i*.35), -1.83+1.25*(.5-.5*math.cos(i*.0125*pi*1.0))) for i in range(1300)]; tube(P, .034, M('thread'), 6)
    man, lg, hd = him((0, 0, -.22), .1, .92, ((-.33, .2, 1.02), (.33, .2, 1.02)))
    for x, y, s, r in ((-2.1, -.4, .8, .5), (2.0, .3, .9, -.6), (1.7, -1.2, .6, .2)): e = envelope(loc=(x, y, -2.17), rot=(0, 0, r), s=1.7*s)
    letter_stack((-2.5, 2.0, -2.2), 12, 1.6, 1.1, 5); fk = [flower_mesh(k, .5, R) for k in ('rose', 'mari', 'pink')]
    for i in range(16): inst(R.choice(fk), loc=(R.choice((-1, 1))*R.uniform(1.25, 2.4), R.uniform(-1.4, .6), -2.14), rot=(1.35, 0, R.random()*6), scale=.8)
    N = 520; k = np.linspace(0, 1, N); a = k*2*pi*9.0
    tang = np.stack([1.25*np.sin(a*1.0+.6)*np.cos(k*7), .95*np.cos(a*1.31)-.0, 1.05+1.05*np.sin(a*.77+k*9)*np.cos(a*.21)], 1)
    th = -pi/2+k*2*pi
    loop = np.stack([1.62*np.cos(th)*(1-.0*np.sin(th)), 0*th-.5, 1.15+1.95*np.sin(th)-.0], 1)  # closed mala, bottom at his feet
    loop[:, 2] = np.where(np.sin(th) < 0, 1.2+1.1*np.sin(th), 1.2+1.45*np.sin(th))
    ob = tube(tang, .026, M('thread'), 6)
    n = 14; bp = [(i+.5)/n for i in range(n)]; beads = []; g = bead_glass()
    for i, p in enumerate(bp):
        e = empty(); r = .3; ball(r, g, seg=32, parent=e); v, f = lathe_d([(.03, .27), (.07, .28), (.07, .33), (.03, .34)], 14)
        for q in (0, pi): add('cap', v, f, M('gold'), parent=e, rot=(q, 0, 0))
        c = empty(parent=e); beads.append((e, p, c)); z = -.17; kd = i % 7
        v, f = lathe_d([(.0, z-.06), (.16, z-.03), (.215, z), (.0, z+.005)], 20); add('gnd', v, f, M('grass'), parent=c)
        if kd == 0: house((0, 0, z), 0, .15, parent=c)
        elif kd == 1: tree((0, 0, z), .34, ('pink', 'pink2'), i, 500, .02, parent=c)
        elif kd == 2: envelope(c, (0, -.02, -.02), (1.25, .1, .1), .5)
        elif kd == 3: him((0, 0, z), .3, .17, parent=c)
        elif kd == 4: ball((.05, .05, .07), glow('lampb', '#ffbf66', 10), (0, 0, -.04), 12, parent=c); v, f = lathe_d([(.07, -.17), (.07, -.13), (.02, -.12), (.02, -.1)], 14); add('d', v, f, M('gold'), parent=c)
        elif kd == 5: her((0, 0, z), .4, .175, parent=c)
        else: [inst(fk[j], c, (.06*(j-1), 0, z), (0, .3*(j-1), j), .5) for j in range(3)]
    def up(u, t):
        m = np.clip((u-.30)/.36*1.5-k*.5, 0, 1); m = (m*m*(3-2*m))[:, None]
        sw = 1-.35*smooth(0, .3, u); ta = tang*np.array([1/sw if sw > .9 else 1.05, 1, 1])+.06*np.stack([np.sin(t*1.3+k*31), np.cos(t*1.1+k*27), np.sin(t*1.5+k*23)], 1); c, s = math.cos(t*.42), math.sin(t*.42)
        ta = np.stack([ta[:, 0]*c-ta[:, 1]*s, ta[:, 0]*s+ta[:, 1]*c, ta[:, 2]], 1); lp = loop+np.stack([.02*np.sin(t*1.2+k*6), .05*np.sin(t*.9+k*7), .015*np.sin(t*1.4+k*11)], 1)*1.0
        Q = ta*(1-m)+lp*m+np.array([0, 1, 0])*(-.5*np.sin(m*pi)); setv(ob, tube_v(Q, .026, 6))
        for i, (e, p, cc) in enumerate(beads):
            q = smooth(.52+.022*i, .62+.022*i, u); pp = (p+(1-q)*.10) % 1; j = min(N-2, int(pp*(N-1))); e.location = Q[j]; d = Vector(Q[min(j+3, N-1)]-Q[max(j-3, 0)]); e.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); e.scale = (max(.001, q*(1+.12*math.sin(pi*q))),)*3
            cc.rotation_euler = (e.rotation_euler.to_matrix().inverted() @ Matrix.Rotation(.35*math.sin(t*.5+i), 3, 'Z')).to_euler()
        hd.rotation_euler = (-.12*smooth(.2, .7, u), 0, .25*math.sin(t*.7)*(1-smooth(.4, .7, u)))
        an = lerp(-.32, .16, smooth(0, 1, u)); D = lerp(8.7, 9.6, smooth(0, .7, u)); aim(cam, (D*math.sin(an), -D*math.cos(an), 2.0), (0, 0, 1.35), 50, D, 1.7)
    return up

# ---------- 5. Cloud and lightning, sandalwood and water ----------
def s5():
    cam, bg, cr = reset([(0, '#c79a86'), (.05, '#b48c8c'), (.15, '#7d7f98'), (.35, '#48587a'), (.7, '#2a3b5a')], dict(col='#a98d92', start=13, end=45, amt=.85), .75)
    light('SUN', (0, 0, 9), 2.6, '#ffc18a', .12, tgt=(-6, 5, 4.2)).rotation_euler = Vector((5, 6, -5)).to_track_quat('-Z', 'Y').to_euler(); light('AREA', (4, -7, 5), 420, '#ffe0c0', 4, tgt=(0, 0, 0)); light('AREA', (0, 7, 5), 300, '#ffb27c', 4, tgt=(0, 0, 2))
    box((60, 60, .3), M('wood_x'), (0, 14, -1.75))
    v, f = lathe_d([(1.1, -1.6), (1.25, -1.55), (1.2, -1.45), (2.3, -.9), (2.95, -.2), (3.12, .3), (3.2, .34), (3.2, .4), (3.1, .42), (3.0, .3), (2.85, -.2)], 84); add('bowl', v, f[:-1], M('copper'))
    # water with golden sandalwood swirl
    m = bpy.data.materials.new('w5'); m.use_nodes = True; nn, l = m.node_tree.nodes, m.node_tree.links; nn.clear()
    tc = nn.new('ShaderNodeTexCoord'); nz = nn.new('ShaderNodeTexNoise'); nz.noise_dimensions = '4D'; nz.inputs['Scale'].default_value = .9; nz.inputs['Detail'].default_value = 5; nz.inputs['Distortion'].default_value = 2.6; l.new(tc.outputs['Object'], nz.inputs['Vector'])
    ln = nn.new('ShaderNodeVectorMath'); ln.operation = 'LENGTH'; l.new(tc.outputs['Object'], ln.inputs[0]); a = nn.new('ShaderNodeMath'); a.operation = 'MULTIPLY_ADD'; l.new(nz.outputs[0], a.inputs[0]); a.inputs[1].default_value = -3.4; l.new(ln.outputs['Value'], a.inputs[2])
    mr = nn.new('ShaderNodeMapRange'); mr.interpolation_type = 'SMOOTHSTEP'; l.new(a.outputs[0], mr.inputs[0]); mr.inputs[3].default_value = 1; mr.inputs[4].default_value = 0
    mx = nn.new('ShaderNodeMix'); mx.data_type = 'RGBA'; l.new(mr.outputs[0], mx.inputs[0]); mx.inputs[6].default_value = (*hexc('#1f5a68'), 1); mx.inputs[7].default_value = (*hexc('#e0a24a'), 1)
    p = nn.new('ShaderNodeBsdfPrincipled'); p.inputs['Roughness'].default_value = .07; l.new(mx.outputs[2], p.inputs['Base Color']); hs = None
    drops = [(2.0*math.cos(i*2.4)*(.8+.4*((i*7) % 5)/5), 2.0*math.sin(i*2.4)*(.8+.4*((i*7) % 5)/5)) for i in range(5)]; phs = []
    for x, y in drops:
        s = nn.new('ShaderNodeVectorMath'); s.operation = 'DISTANCE'; l.new(tc.outputs['Object'], s.inputs[0]); s.inputs[1].default_value = (x, y, 0)
        q = nn.new('ShaderNodeMath'); q.operation = 'MULTIPLY_ADD'; l.new(s.outputs['Value'], q.inputs[0]); q.inputs[1].default_value = 15; phs.append(q.inputs[2]); sn = nn.new('ShaderNodeMath'); sn.operation = 'SINE'; l.new(q.outputs[0], sn.inputs[0])
        dv = nn.new('ShaderNodeMath'); dv.operation = 'DIVIDE'; l.new(sn.outputs[0], dv.inputs[0]); ad = nn.new('ShaderNodeMath'); l.new(s.outputs['Value'], ad.inputs[0]); ad.inputs[1].default_value = .25; l.new(ad.outputs[0], dv.inputs[1])
        if hs: z = nn.new('ShaderNodeMath'); l.new(hs, z.inputs[0]); l.new(dv.outputs[0], z.inputs[1]); hs = z.outputs[0]
        else: hs = dv.outputs[0]
    b = nn.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .35; b.inputs['Distance'].default_value = .02; l.new(hs, b.inputs['Height']); l.new(b.outputs[0], p.inputs['Normal']); finish(m, p.outputs[0])
    v, f = lathe_d([(.01, 0), (1.4, 0), (3.02, 0)], 64); add('water', v, f[:128], m, loc=(0, 0, .16))
    # island
    R = random.Random(8); n = 40; V = []; iz = lambda r, a: .16+.52*(1-smooth(0, 1.62, r))**.8*1.0+.05*math.sin(a*3+r*5)*smooth(0, .4, r)-.2*smooth(1.25, 1.65, r)
    for i in range(24):
        for j in range(n): r = 1.65*i/23; a = 2*pi*j/n; V.append((r*math.cos(a)*1.1, r*math.sin(a), iz(r, a)))
    add('isle', V, grid_faces(24, n, True), M('grass'))
    for i in range(34): a = R.random()*6.28; r = R.uniform(1.25, 1.55); ball((R.uniform(.05, .16), R.uniform(.05, .13), R.uniform(.04, .1)), M('stone'), (r*math.cos(a)*1.1, r*math.sin(a), .17), 10)
    tree((.72, .55, .42), 2.35, ('leaf', 'leaf2'), 12, 2600, .07, 'wood')
    for i, (x, y, r) in enumerate([(-1.05, -.45, .5), (-.9, -.7, .25), (-.98, -.56, .4)]):  # sandalwood logs
        z = .42+(.17 if i == 2 else 0); d = np.array([math.cos(r), math.sin(r), 0])*.36; c = np.array([x, y, z]); tube([c-d, c+d], .1, mat('sandal', '#cf9a5c', .6, .2, 5, .4, 12, stretch=(6, 6, 1)), 16)
    fk = [flower_mesh(k, .3, R) for k in ('rose', 'mari', 'daisy', 'pink')]
    for i in range(46): a = R.random()*6.28; r = R.uniform(.55, 1.3); inst(R.choice(fk), loc=(r*math.cos(a)*1.1, r*math.sin(a), iz(r, a)-.02), rot=(R.uniform(-.2, .2), R.uniform(-.2, .2), a), scale=R.uniform(.5, .9))
    man, _, h1 = him((-.36, -.12, iz(.35, 3)-.02), -.22, .72, ((-.26, .05, .78), (.1, .24, 1.12))); woman, pal, h2 = her((.12, -.1, iz(.2, 0)-.02), .25, .7, ((-.2, .2, 1.0), (.25, .06, .82)))
    um = empty((-.13, .06, .98), (.05, -.04, 0)); tube([(0, 0, -.3), (0, 0, 1.42)], .016, M('dark'), 8, parent=um); V = []; mi = []
    for i in range(12):
        for j in range(48): r = .86*i/11; a = 2*pi*j/48; V.append((r*math.cos(a), r*math.sin(a), 1.44-.36*(i/11)**2-.05*(i/11)**2*abs(math.sin(a*4)))); 
    mi = [0 if (j//6) % 2 else 1 for i in range(11) for j in range(48)]; add('umb', V, grid_faces(12, 48, True), [M('mari'), M('rose')], parent=um, mi=mi); ball((.02, .02, .06), M('gold'), (0, 0, 1.47), 8, parent=um)
    # cotton cloud
    parts = []; cr2 = np.random.default_rng(3)
    for i in range(150):
        x = R.gauss(0, .85); x = max(-2.2, min(2.2, x)); y = R.gauss(0, .5); z = R.uniform(-.1, .45)+R.random()*1.0*math.exp(-x*x/1.1); r = R.uniform(.2, .5)*math.exp(-x*x/8); bv, bf = ball_d(r, 44, (x, y, z)); bv = np.array(bv); d = bv-np.array([x, y, z])
        nse = sum(np.sin(bv@(cr2.normal(size=3)*fq)+cr2.random()*6)*am for fq, am in ((5, .07), (5, .07), (13, .045), (13, .045), (27, .028), (31, .028))); parts.append((bv+d*nse[:, None], bf))
    v, f, _ = merge(parts); cl = add('cloud', v, f, mat('cotton', '#f4ecea', 1, .03, 3, 1, 30, sheen=.8, trans=.45), loc=(0, .5, 3.8)); inner = [light('POINT', (x, .3, 3.7), 0, '#dfe6ff', .2) for x in (-.8, .5)]; belly = light('POINT', (.3, -.2, 2.9), 0, '#cfdcff', .3)
    bg_m = glow('bolt', '#f4f0ff', 30); bolts = []
    for s, x0 in ((3, -.75), (7, .95)):
        rr = random.Random(s); P = [(x0, .5, 3.6)]
        for i in range(7): P.append((P[-1][0]+rr.uniform(-.17, .17), .5+rr.uniform(-.1, .1), P[-1][2]-.19))
        q, g, _ = merge([tube_d(P, np.linspace(.03, .008, 8), 6), tube_d([P[3], (P[3][0]+.2, .5, P[3][2]-.17), (P[3][0]+.26, .5, P[3][2]-.38)], [.016, .011, .004], 5)]); bolts.append(add('bolt', q, g, bg_m))
    rn = [(R.uniform(-1.9, 1.9), R.uniform(-.9, 1.7), R.random(), R.uniform(.85, 1.2)) for _ in range(150)]; rm = bpy.data.meshes.new('drop'); q, g = tube_d([(0, 0, 0), (0, 0, .13)], [.004, .009], 5); rm.from_pydata([tuple(x) for x in q], [], g); rm.materials.append(mat('rainm', '#dbe8f5', .1, .02, 3, 0, emit=.35)); ro = [inst(rm) for _ in rn]
    fl = [(.20, 0), (.235, 0), (.42, 1), (.70, 0), (.725, 1)]
    def up(u, t):
        nz.inputs['W'].default_value = t*.1; rad = lerp(.1, 2.3, smooth(.18, .95, u)); mr.inputs[1].default_value = rad-1.9; mr.inputs[2].default_value = rad-.9
        for h in phs: h.default_value = -t*5
        e = [sum(math.exp(-max(0, (u-c)*9.2)/.22) if u >= c else 0 for c, w in fl if w == k) for k in (0, 1)]
        for k in (0, 1): inner[k].data.energy = 260*e[k]; bolts[k].hide_render = not any(0 <= (u-c)*9.2 < .2 for c, w in fl if w == k)
        belly.data.energy = 50*sum(e); cl.location[0] = .1*math.sin(t*.4)
        for o, (x, y, p, s) in zip(ro, rn): q = (p+t*.75*s) % 1; o.location = (x, y, 3.4-3.15*q); o.hide_render = (x+.13)**2+(y-.06)**2 < .8 and 3.4-3.15*q < 2.3
        setv(pal, pallu_v(t, .6)); um.rotation_euler = (.05+.02*math.sin(t*1.1), -.04+.02*math.sin(t*.9), 0); h1.rotation_euler = (0, 0, -.55*smooth(.4, .6, u)); h2.rotation_euler = (0, .1*smooth(.55, .75, u), .5*smooth(.5, .68, u))
        an = lerp(-.3, .22, smooth(0, 1, u)); D = lerp(12.6, 11.6, u); aim(cam, (D*math.sin(an), -D*math.cos(an), lerp(3.7, 2.9, u)), (0, 0, lerp(2.95, 3.0, u)), 50, D, 3.2)
    return up

# ---------- 6. Many births: nested arches opening into one garden ----------
def s6():
    cam, bg, cr = reset([(0, '#ffd9a0'), (.05, '#fcc292'), (.15, '#eba693'), (.32, '#a9909f'), (.7, '#5f7f9b')], dict(col='#f3b793', start=14, end=52, amt=.75), .85)
    s = light('SUN', (0, 0, 9), 3.6, '#ffbd7a', .1); s.rotation_euler = Vector((-3.2, -9, -4.4)).to_track_quat('-Z', 'Y').to_euler(); light('AREA', (-2, 6, 9), 420, '#ffd2ae', 6, tgt=(0, 10, 0)); light('AREA', (-3.5, 15.5, 5), 560, '#ffd9b8', 3, tgt=(0, 23, 1))
    def arch(y, m, trim):
        n = 90; O = []
        for i in range(n):
            q = i/(n-1)
            if q < .25: p = (-1.35, lerp(0, 2.35, q/.25))
            elif q > .75: p = (1.35, lerp(2.35, 0, (q-.75)/.25))
            else:
                a = pi*(1-(q-.25)/.5); lob = 1-.085*abs(math.sin((a)*4.5)); pt = .32*math.exp(-((a-pi/2)/.16)**2); p = (1.42*math.cos(a)*lob, 2.35+(1.28*math.sin(a))*lob+pt*.7)
            O.append(p)
        def outer(p):
            x, z = p; q = O.index(p)/(n-1)
            return (-2.75, z*1.0) if q < .25 else (2.75, z) if q > .75 else ((lerp(-2.75, 2.75, (q-.25)/.5)), 4.75)
        V = []; th = .42
        for yy in (y-th/2, y+th/2):
            for p in O: V += [(p[0], yy, p[1]), (*[outer(p)[0], yy], outer(p)[1])]
        F = []; k = 2*n
        for i in range(n-1): a = 2*i; F += [(a, a+1, a+3, a+2), (a+k, a+2+k, a+3+k, a+1+k), (a, a+2, a+2+k, a+k), (a+1, a+1+k, a+3+k, a+3)]
        add('arch', V, F, m, False); tube([(p[0]*1.0, y-th/2-.01, p[1]) for p in O], .045, trim, 8); tube([(p[0]*1.09, y-th/2-.01, p[1]*1.025+.03) for p in O], .02, trim, 6); parts = []
        for sd in (-1, 1): parts += [xf(lathe_d([(.24, 0), (.24, .14), (.17, .18), (.14, .3), (.15, 1.9), (.12, 2.2), (.2, 2.28), (.2, 2.36)], 18), (sd*1.62, y-.26, 0))]
        q, g, _ = merge(parts); add('col', q, g, trim)
        for sd in (-1, 1): add('ros', *petal_ring(8, .26, .09, .05), M('gold'), loc=(sd*1.95, y-.24, 3.7), rot=(pi/2, 0, 0)); add('ros2', *petal_ring(8, .14, .05, .06), trim, loc=(sd*1.95, y-.27, 3.7), rot=(pi/2, 0, .3))
    th = [('#4f6f8c', '#dfe3e2', 'violet'), ('#b8606a', '#f0d2c0', 'rose'), ('#3f7a74', '#e6d8ae', 'daisy'), ('#d9953e', '#fbe6bf', 'mari'), ('#e6d3b4', '#c2576a', 'pink')]; R = random.Random(2); dolls = []
    for i, (w, tr, fk) in enumerate(th):
        y = 4.2*i; arch(y, mat('aw%d' % i, w, .9, .14, 2, .6, 18), mat('at%d' % i, tr, .6, .08, 4, .3, 25)); fm = [flower_mesh(fk, h, R) for h in (.5, .7)]
        for q in range(60): sd = R.choice((-1, 1)); inst(R.choice(fm), loc=(sd*R.uniform(1.15, 2.4), y+R.uniform(.5, 3.7), 0), rot=(R.uniform(-.2, .2), R.uniform(-.2, .2), R.random()*6), scale=R.uniform(.7, 1.15))
        for sd in (-1, 1): tree((sd*2.25, y+2.6, 0), 2.6, (('leaf', 'leaf2'), ('pink', 'pink2'), ('leaf', 'leaf2'), ('mari', 'leaf'), ('pink', 'white'))[i], 40+i*2+sd, 1100, .085)
        if i < 4:
            mat('kv%d' % i, w, .85, .12, 8, .6, 90, sheen=.3); mat('sr%d' % i, tr if i != 0 else '#c9b6e0', .8, .12, 5, .5, 90, sheen=.4); gap = (1.0, .86, .74, .62)[i]
            import kit as K
            a, _, h = him((-gap, y+2.1, 0), -pi/2+.25, .92, ((-.25, .05, .8), (.18, .3+.05*i, .95+.03*i)), vest='V%d' % i if False else ('teal', 'rose', 'mari', 'teal')[i]); b, pal, h2 = her((gap, y+2.1, 0), pi/2-.25, .9, ((-.18, .3+.05*i, .95+.03*i), (.25, .06, .82)), sari=('violet', 'mari', 'red', 'rose')[i], blouse=('rose', 'teal', 'mari', 'red')[i]); dolls.append((pal, i))
    box((5.5, 24, .2), mat('floor6', '#d6bfa0', .5, .16, 2, .5, 9), (0, 7.5, -.1), .01); tl = [box_d(.02, 24, .012, (x, 7.5, .002)) for x in np.linspace(-2.6, 2.6, 9)]+[box_d(5.4, .02, .012, (0, y, .002)) for y in np.arange(-4, 19.4, .65)]; v, f, _ = merge(tl); add('tl', v, f, M('dark'), False)
    # garden mound
    gz = lambda x, y: .55*math.exp(-((x)**2/14+(y-24.5)**2/14))+.06*math.sin(x*1.4+y)*math.sin(y*.9)-.05
    nx, ny = 80, 80; add('gdn', [(-16+32*i/79, 18.2+42*j/79, gz(-16+32*i/79, 18.2+42*j/79)-.8*smooth(12, 40, 42*j/79)) for j in range(ny) for i in range(nx)], grid_faces(ny, nx), M('grass'))
    box((12, 40, .1), M('grass'), (-9, 0, -.2)); box((12, 40, .1), M('grass'), (9, 0, -.2))
    gt = tree((1.15, 26.4, .4), 5.6, ('pink', 'pink2', 'white'), 21, 9000, .12, spread=1.25)
    for x, y, h in ((-5.5, 31, 3.6), (6.8, 33, 4.2), (-8.5, 38, 5), (3.5, 41, 4.6), (-2.5, 44, 4)): tree((x, y, -.3), h, ('leaf', 'leaf2'), int(y), 1300, .15)
    house((-3.6, 32.5, -.1), .2, 1.7); fk = [flower_mesh(k, .5, R) for k in ('rose', 'mari', 'pink', 'daisy', 'violet')]
    for i in range(330):
        x, y = R.uniform(-4.5, 4.5), R.uniform(18.4, 28)
        if abs(x-.05*math.sin(y)) > .5: inst(R.choice(fk), loc=(x, y, gz(x, y)-.02), rot=(R.uniform(-.2, .2), R.uniform(-.2, .2), R.random()*6), scale=R.uniform(.55, 1.05))
    man, _, h1 = him((-.27, 23, gz(0, 23)), -.06, 1, ((-.27, .04, .78), (.29, .05, .8))); woman, wp, h2 = her((.31, 23, gz(0, 23)), .06, .95, ((-.27, .05, .85), (.25, .06, .82)))
    T = spline([(-.2, -6, .03), (.35, -2, .03), (-.3, 3, .03), (.32, 8, .03), (-.28, 13, .03), (.2, 18, .04), (-.15, 20.6, gz(0, 20.6)+.03), (.12, 22.2, gz(0, 22.2)+.03), (0, 22.86, gz(0, 23)+.1), (0, 22.97, gz(0, 23)+.8)], 260); tube(T, .028, M('thread'), 7)
    pt = bpy.data.meshes.new('pt'); v, f = petal_ring(1, .1, .035, .02); pt.from_pydata(v, [], f); pt.materials.append(M('pink')); pet = [(inst(pt, scale=R.uniform(.7, 1.3)), R.uniform(-3.4, 3.4), R.uniform(12, 26), R.random(), R.random()*6) for _ in range(130)]
    def up(u, t):
        k = min(1, u/.66); k = .32*k+.68*(k*k*(3-2*k)) if k < 1 else 1; y = lerp(-6.2, 15.7, k)-.0; q = smooth(.66, 1, u); y += lerp(0, -1.5, q); 
        for p, i in dolls: setv(p, pallu_v(t+i))
        setv(wp, pallu_v(t, 1.3)); lean = smooth(.74, .9, u); h2.rotation_euler = (0, -.24*lean, .1*lean); h1.rotation_euler = (0, .16*lean, -.12*lean); gt.rotation_euler = (.006*math.sin(t*.9), .008*math.sin(t*.7), 0)
        for o, x, yy, p, ph in pet: z = (p-t*.045) % 1; o.location = (x+.5*math.sin(t*.8+ph)-1.2*(1-z), yy+.3*math.cos(t*.6+ph), .1+4.6*z); o.rotation_euler = (t*1.3+ph, t*.9+ph, ph); o.hide_render = o.location[1] < y+2.6
        aim(cam, (.12*math.sin(k*9)*(1-k), y, lerp(1.75, 1.95, k)+.35*q), (0, y+7.3, lerp(1.85, 2.5, k)+.25*q), lerp(42, 38, k), lerp(6.5, 7.4, k)+1.5*q, 3.6)
    return up
SCENES = [s1, s2, s3, s4, s5, s6]
