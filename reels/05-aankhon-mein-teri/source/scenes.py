"""Reel 05 - an open-air cinema of the heart. Motif: film, projector light, her gaze. update(u, t), t = seconds in the scene."""
from people import *
NIGHT = [(0, '#6b3a55'), (.05, '#54304f'), (.16, '#36254a'), (.38, '#1f1a3a'), (.8, '#120f28')]
def nsm(a, b, x): q = np.clip((x-a)/(b-a), 0, 1); return q*q*(3-2*q)
def E_(n): return MATS[n].node_tree.nodes['E'].inputs
def start(sky=NIGHT, haze=dict(col='#5a3550', start=16, end=70, amt=.85), k=.9):
    ARMS.clear(); r = reset(sky, dict(haze), k); mat('ivory', '#3a3550', .9, .1, 8, .5, 90, sheen=.2); mat('ochre', '#2f7a7d', .9, .1, 8, .6, 90, sheen=.3); mat('maroon', '#8f2f3b', .9, .12, 8, .6, 90, sheen=.3); mat('emer', '#c3b2ea', .6, .08, 6, .4, 80, sheen=.6); mat('choli', '#7a4fb0', .7, .1, 6, .5, 80, sheen=.5)
    mat('velvet', '#9c1f33', .85, .12, 6, .35, 60, sheen=.7); mat('film', '#17131c', .35, .1, 5, 0, spec=.6, haze=False); glow('frame', '#ffc67d', 1.15); glow('perf', '#ffe2b0', 1.6); return r
def beam(name, col, s):
    m = bpy.data.materials.new(name); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.clear(); e = n.new('ShaderNodeEmission'); e.name = 'E'; e.inputs[0].default_value = (*hexc(col), 1); e.inputs[1].default_value = s; tr = n.new('ShaderNodeBsdfTransparent'); a = n.new('ShaderNodeAddShader'); l.new(e.outputs[0], a.inputs[0]); l.new(tr.outputs[0], a.inputs[1]); finish(m, a.outputs[0], False); MATS[name] = m; return m
def cone(p0, p1, r0, r1, m, k=2):
    for i in range(k): q = (i+1)/k; o = add('cone', *tube_d(np.array([p0, p1], float), np.array([r0*q, r1*q]), 40), m); o.visible_shadow = False
class Film:
    """ribbon of film with lit frames; set(P, S) takes centre points and half-width vectors."""
    VV = np.array([-1, -.93, -.80, -.68, .68, .80, .93, 1.])
    def __init__(s, n, step=8):
        s.n = n; mi = [0 if j in (0, 2, 4, 6) else (1 if i % 2 else 0) if j != 3 else (2 if i % step else 0) for i in range(n-1) for j in range(7)]; s.o = add('film', np.zeros((n*8, 3)), grid_faces(n, 8), [M('film'), M('perf'), M('frame')], mi=mi)
    def set(s, P, S): setv(s.o, (P[:, None]+S[:, None]*s.VV[None, :, None]).reshape(-1, 3))
def reel(loc, r, E=2.2, parent=None):
    """film reel: rim, hub, spokes over a glowing disc. Faces -Y."""
    e = empty(loc, parent=parent); m = mat('reelm', '#d9b98a', .4, .15, 5, .1, 30, metal=.5, haze=False); g = glow('moon', '#ffe3b0', E); a = np.linspace(0, 2*pi, 73); ring = lambda R, w: tube_d(np.stack([R*np.cos(a), 0*a, R*np.sin(a)], 1), np.full(73, w), 10); P = [ring(r, r*.05), ring(r*.24, r*.05), ring(r*.72, r*.02)]
    for i in range(5): q = 2*pi*i/5; P.append(tube_d(np.array([(r*.2*math.cos(q), 0, r*.2*math.sin(q)), (r*math.cos(q), 0, r*math.sin(q))]), np.array([r*.10, r*.05]), 10))
    v, f, _ = merge(P); add('rl', v, f, m, parent=e); q = a[:-1]; add('dsk', [(r*.98*math.cos(x), r*.05, r*.98*math.sin(x)) for x in q], [tuple(range(72))], g, parent=e); return e
def chairs(spots):
    P = []; Q = []
    for x, y, r in spots:
        w = lambda d: xf(d, (x, y, 0), (0, 0, r)); Q += [w(box_d(.52, .46, .07, (0, 0, .46))), w(box_d(.52, .06, .5, (0, -.24, .82)))]
        for a in (-.23, .23): P += [w(box_d(.05, .05, .46, (a, .2, .23))), w(box_d(.05, .05, 1.08, (a, -.24, .54)))]
    v, f, _ = merge(P); add('cl', v, f, M('wood')); v, f, _ = merge(Q); add('cs', v, f, M('velvet'))
def ground(m='stone', z=0): add('gr', [(-80, -20, z), (80, -20, z), (80, 120, z), (-80, 120, z)], [(0, 1, 2, 3)], M(m) if isinstance(m, str) else m)
def town(R, y0=16, y1=34, n=16, gap=0):
    for i in range(n): x = lerp(-17, 17, i/(n-1))+R.uniform(-.6, .6); y = R.uniform(y0, y1); (house((x, y, -.1), R.uniform(-.3, .3), R.uniform(1.0, 1.5)) if abs(x) > gap else None)
def flower(parent, loc=(0, 0, 0), s=.5): return inst(flower_mesh('rose', .5, random.Random(3)), parent, loc, (0, 0, 0), s)
def bulbs(a, b, n, sag, m): 
    P = [np.array(a)*(1-k)+np.array(b)*k-np.array([0, 0, sag*4*k*(1-k)]) for k in np.linspace(0, 1, n)]; tube(P, .012, M('dark'), 5)
    for p in P: ball(.06, m, tuple(p-np.array([0, 0, .07])), 8)
def star_field(n, E, lo, hi, seed=3):
    r = np.random.default_rng(seed); b = np.array([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)], float); f = np.array([(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)]); P = np.stack([r.uniform(-50, 50, n), np.full(n, 105.), r.uniform(lo, hi, n)], 1); S = r.uniform(.03, .13, n); add('st', (P[:, None]+b[None]*S[:, None, None]).reshape(-1, 3), (f[None]+6*np.arange(n)[:, None, None]).reshape(-1, 3), glow('stars', '#ffe9d6', E), False)

# 1. The night itself is a projector, and it finds him
def s1():
    cam, bg, cr = start(); ground(); R = random.Random(3); star_field(420, 2, 12, 75); town(R, 17, 30, 15); light('AREA', (-5, -5, 6), 90, '#b9a0ff', 4, tgt=(0, 1, .5)); mo = reel((3.0, 46, 6.3), 4.2); sp = [(x*.86, y*1.15, 0) for x in range(-5, 6) for y in range(0, 7) if not (x == 0 and y == 0) and not (x == 0 and y > 0)]; chairs(sp+[(0, 0, 0)]); b = Boy((0, .02, -.10), 0, 1, True); bm = beam('beam', '#ffd9a0', .0); cone((3.0, 45, 6.3), (0, .1, 0), .5, 1.15, bm); key = light('SPOT', (1.4, 15, 7.2), 0, '#ffdca8', .3, tgt=(0, .1, .7)); key.data.spot_size = .22; key.data.spot_blend = .5; back = light('SPOT', (-1.2, -4.5, 5), 0, '#ffcf96', .5, tgt=(0, .1, .9)); back.data.spot_size = .55
    F = Film(230); K = np.linspace(0, 1, 230); bl = glow('bulb', '#ffb765', 5); [bulbs((-9, y, 4.4), (9, y, 4.4), 23, 1.0, bl) for y in (9.5, 14.5)]
    P0 = spline([(3.0, 44, 2.6), (5.2, 36, 1.5), (2.5, 27, .7), (-1.6, 19, .10), (.9, 12, .06), (-.35, 6, .05), (.05, 1.2, .05)], 230)
    def up(u, t):
        mo.rotation_euler = (0, -t*.45, 0); k = smooth(.3, 3.6, t); j = np.minimum((K*229*k).astype(int), 229); P = P0[j].copy(); P[:, 2] += .05*np.sin(K*40-t*3)*nsm(0, .1, 1-K)+.02; S = np.zeros((230, 3)); S[:, 0] = lerp(.9, .36, nsm(0, .8, K)); F.set(P, S); F.o.hide_render = k < .02
        g = smooth(3.5, 4.6, t); E_('beam')[1].default_value = .07*g*(1+.10*math.sin(t*11)+.06*math.sin(t*17)); key.data.energy = 2600*g; back.data.energy = 260*g; b.h.rotation_euler = (lerp(-.35, .16, smooth(1.0, 4.4, t)), 0, -.12*smooth(3, 4.6, t)); a = smooth(4.6, 6.0, t); b.arms((-.14, lerp(.36, .20, a), lerp(.70, 1.14, a)), (lerp(.14, .03, a), lerp(.36, .27, a), lerp(.70, 1.17, a)), .14)
        q = smooth(0, 7.7, t); aim(cam, (lerp(-1.3, -.3, q), lerp(-7.4, -5.6, q), lerp(2.7, 2.1, q)), (lerp(.2, .35, q), 6, lerp(2.7, 2.7, q)), 42, lerp(7.5, 5.8, q), 3.2)
    return up

# 2. The world watches her from afar; she steps out of the screen to him
def s2():
    cam, bg, cr = start(); ground(); R = random.Random(5); star_field(300, 2, 24, 75); light('AREA', (-4, -6, 5), 110, '#b9a0ff', 4, tgt=(0, 1, 1)); sy = 25.5; L, H, z0 = 3.9, 9.2, .7; glow('scr', '#ffcf98', 1.15); add('scr', [(-L, sy+3, z0), (L, sy+3, z0), (L, sy+3, z0+H), (-L, sy+3, z0+H)], [(0, 1, 2, 3)], MATS['scr'])
    for x in (-L-.25, L+.25): box((.5, 1.0, H+.9), M('film'), (x, sy, z0+H/2), .05); [ball((.10, .05, .13), M('perf'), (x, sy-.52, z0+.2+.55*i), 8) for i in range(17)]
    for z in (z0-.35, z0+H+.25): box((2*L+1, 1.0, .5), M('film'), (0, sy, z), .05)
    for sd in (-1, 1): v, f = lathe_d([(1.25, 0), (1.15, 3), (1.0, 6), (1.2, H+.6)], 90, 1, .3, .10, 13); add('cur', v, f, M('velvet'), loc=(sd*(L+1.2), sy-.7, 0))
    P = []; Q = []; LM = []; cr_ = empty()
    for j in range(15):
        for i in range(-11, 12):
            x = i*.95+R.uniform(-.2, .2)+(.45 if j % 2 else 0); y = 3.4+j*1.35+R.uniform(-.2, .2)
            if abs(x) < 1.35+.02*y: continue
            s = R.uniform(.82, 1.02); P.append(xf(lathe_d([(.02, 0), (.25, 0), (.23, .5), (.17, 1.05), (.19, 1.22), (.06, 1.36), (.02, 1.37)], 12), (x, y, 0), s=s)); Q.append(ball_d((.15*s, .16*s, .18*s), 10, (x, y, 1.53*s))); 
            if R.random() < .5: LM.append(ball_d((.05, .05, .075), 8, (x+.27, y+.1, 1.62*s)))
    v, f, _ = merge(P); add('cb', v, f, mat('crowd', '#4a3557', .9, .5, 2.2, 0), parent=cr_); v, f, _ = merge(Q); add('ch', v, f, M('hair'), parent=cr_); v, f, _ = merge(LM); add('cl', v, f, glow('lamps', '#ffb45a', 7), parent=cr_)
    b = Boy((-.55, 0, 0), 0, 1); g = Girl((0, sy, z0), pi, 4.4); gl = light('AREA', (0, 0, 0), 0, '#ffe0b8', 1.5); scl = light('AREA', (0, sy-2, 6), 900, '#ffcf98', 7, tgt=(0, 0, 1)); fl = flower(b.b if hasattr(b, 'b') else b.r, (0, 0, 0), .001); bm = beam('beam', '#ffd9a0', .012); cone((0, sy-.4, 5), (0, 1.0, .9), 3.6, .9, bm)
    def up(u, t):
        k = smooth(4.1, 6.4, t); y = lerp(sy, 1.0, k**.8); s = lerp(4.4, .94, k**.8); g.r.location = (lerp(0, .62, smooth(.5, 1, k)), y, z0*(1-smooth(0, .4, k))+.10*math.sin(pi*k)); g.r.scale = (s,)*3; tn = smooth(6.2, 7.4, t); g.r.rotation_euler = (0, 0, lerp(pi, pi*.70, tn)+.06*math.sin(t*1.2)*(1-k)); b.r.rotation_euler = (0, 0, -.5*tn)
        w = smooth(.3, 1.2, t)*(1-smooth(3.2, 4.0, t)); g.arms((lerp(-.26, -.36, w), lerp(.12, .2, w), lerp(.86, 1.62+.05*math.sin(t*5), w)), (.25, .12, .86)); g.hair(t, .35+.15*math.sin(t)+.35*math.sin(pi*k)); g.h.rotation_euler = (.12*(1-k), 0, .1*math.sin(t*.9)*(1-k)); b.h.rotation_euler = (lerp(.20, .02, smooth(4.4, 6.3, t)), 0, -.25*tn)
        a = smooth(5.4, 6.8, t); b.arms((-.27, .05, .78), (lerp(.27, .06, a), lerp(.05, .28, a), lerp(.78, 1.16, a)), .14); cr_.location = (0, 0, -2.4*smooth(4.5, 6.6, t)); E_('lamps')[1].default_value = 7*(1-smooth(4.3, 6.0, t)); E_('scr')[1].default_value = 1.15-.55*smooth(4.4, 6.5, t); E_('beam')[1].default_value = (.022+.05*math.sin(pi*k))*(1+.1*math.sin(t*13))
        gl.location = (-1.1*s, y-1.5*s, 1.9*s); gl.rotation_euler = Vector((1.1*s, 1.5*s, -.8*s)).to_track_quat('-Z', 'Y').to_euler(); gl.data.energy = 85*s*s; gl.data.size = .9*s
        q = smooth(4.2, 8.1, t); q0 = smooth(0, 4.2, t); aim(cam, (lerp(-.2, .3, q), lerp(-8.8, -5.3, q)+.5*q0*(1-q), lerp(2.3, 1.75, q)), (lerp(0, .05, q), lerp(sy, 1.0, q), lerp(5.3, 1.75, q)), 42, lerp(18, 6, q), lerp(6, 3, q))
    return up

# 3. Everything he wants to say unspools from his heart and curls into a question
def s3():
    cam, bg, cr = start(); ground(mat('floor', '#3c2a40', .22, .15, 1.2, .1, 6, spec=.5)); star_field(350, 2, 10, 75); R = random.Random(8); town(R, 24, 38, 14); light('AREA', (-4, -6, 5), 210, '#ffd0a4', 3, tgt=(0, 0, 1)); light('AREA', (4, 5, 5), 180, '#a58cff', 3, tgt=(0, 0, 1)); hl = light('POINT', (-1, .3, 1.2), 0, '#ffc27a', .15); ql = light('AREA', (0, -1.0, 2.8), 0, '#ffcf8f', 2, tgt=(0, 1.2, .8))
    b = Boy((-1.12, .1, 0), -pi/2+.45, 1); g = Girl((1.12, .1, 0), pi/2-.45, .94); n = 420; F = Film(n); K = np.linspace(0, 1, n); hx = np.array([-1.0, .28, 1.12]); dot = empty((.0, 2.4, .62)); dr = reel((0, 0, 0), .27, 3, dot)
    # loops round the pair
    th = K*2*pi*3.6; r = .25+K*2.0; A = np.stack([-.95+r*np.cos(th+.4)*(.55+.45*K)+K*.9, .5+1.3*K+.9*np.sin(th+.4)*K**.5, 1.15+.55*np.sin(th*1.5+1)*K+.45*K], 1); A[0] = hx
    q = np.linspace(0, 1, n); a = pi*1.02-q*pi*1.42; arc = np.stack([.78*np.cos(a), 0*a, 2.52+.70*np.sin(a)], 1); m = int(n*.74); a2 = np.linspace(0, 1, m); a = pi*1.02-a2*pi*1.45; top = np.stack([.74*np.cos(a), 0*a, 2.55+.66*np.sin(a)], 1); e = top[-1]; tl = spline([tuple(e), (.16, 0, 1.93), (.03, 0, 1.62), (0, 0, 1.18)], n-m+1)[1:]; Q = np.vstack([top, tl]); Q[:, 1] = 2.4; Q[:, 0] += 0
    def up(u, t):
        grow = smooth(.2, 4.0, t)**.9; mo = smooth(3.9, 5.4, t); k = np.minimum(K, grow); idx = k*(n-1); i0 = idx.astype(int); fr = (idx-i0)[:, None]; i1 = np.minimum(i0+1, n-1); P = A[i0]*(1-fr)+A[i1]*fr
        P = P+np.stack([.05*np.sin(k*22-t*2), .05*np.cos(k*17-t*1.6), .06*np.sin(k*26-t*2.4)], 1)*np.minimum(1, k*6)[:, None]; T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]+1e-6; up_ = np.array([.15, -.35, .92]); S1 = np.cross(T, np.cross(up_, T)); S1 = np.tile(up_, (n, 1))-T*(T@up_)[:, None]; S1 /= np.linalg.norm(S1, axis=1)[:, None]+1e-6
        Qw = Q+np.stack([.02*np.sin(K*9-t*1.6), 0*K, .02*np.cos(K*8-t*1.3)], 1); T2 = np.gradient(Qw, axis=0); T2 /= np.linalg.norm(T2, axis=1)[:, None]+1e-6; S2 = np.stack([-T2[:, 2], 0*K, T2[:, 0]], 1); mk = np.clip(mo*1.6-.6*(1-K), 0, 1)[:, None]; mk = mk*mk*(3-2*mk); S = S1*(1-mk)+S2*mk*np.sign((S1*S2).sum(1))[:, None]; S /= np.linalg.norm(S, axis=1)[:, None]+1e-6; F.set(P*(1-mk)+Qw*mk, S*np.minimum(.02+k*2, .14+.06*mk[:, 0])[:, None])
        d = smooth(5.0, 5.7, t); dot.scale = (max(.001, d*(1+.25*math.sin(pi*d))),)*3; dr.rotation_euler = (0, -t*1.2, 0); hl.data.energy = 24*smooth(.1, .8, t)*(1-.6*mo); ql.data.energy = 90*smooth(4.8, 6, t)
        sp = smooth(.4, 1.4, t)*(1-smooth(3.8, 4.8, t)); b.arms((lerp(-.27, -.2, sp), lerp(.05, .12, sp), lerp(.78, .86, sp)), (lerp(.08, .30, sp), lerp(.24, .40, sp), lerp(1.12, 1.20+.05*math.sin(t*4), sp)), .13); b.h.rotation_euler = (lerp(.02, -.25, smooth(4.2, 5.4, t))+.35*smooth(5.6, 6.6, t), 0, .25*smooth(5.4, 6.4, t)); g.h.rotation_euler = (.08*smooth(1, 3, t)+.14*smooth(5.2, 6.4, t), .12*smooth(5.6, 7, t), -.2*smooth(5.2, 6.4, t)); g.arms((-.16, .28, .92), (.16, .28, .92)); g.hair(t, .25+.12*math.sin(t*1.2))
        q = smooth(0, 8, t); aim(cam, (lerp(-.8, .3, q), lerp(-5.8, -6.9, q), lerp(1.5, 1.7, q)), (0, .6, lerp(2.05, 2.25, q)), 42, lerp(6.0, 7.6, q), 3.6)
    return up

# 4. In dreams he says it every night; awake, the flower stays behind his back
def s4():
    cam, bg, cr = start(); ground(mat('floor', '#3c2a40', .22, .15, 1.2, .1, 6, spec=.5)); star_field(350, 2, 10, 75); amb = light('AREA', (0, -7, 6), 200, '#ffd2a8', 4, tgt=(0, 0, 1)); amb.data.energy = 0; FR = []; fx = [-12.6, -9.5, -6.4, -3.3]; hw, hh = 1.32, 1.9
    AC = [((-.15, .45, 1.10), (.15, .48, 1.16), .42, 1), ((-.45, .20, 1.75), (.45, .20, 1.75), .62, 0), ((-.10, .52, 1.12), (.10, .52, 1.12), .36, 0), ((.0, .30, 1.15), (.35, .45, 1.45), .5, 1)]
    for i, x in enumerate(fx):
        e = empty((x, 1.0, 0)); g_ = glow('fr%d' % i, ('#ffc98a', '#f7a9b8', '#ffd9a0', '#c9b0ff')[i], 0); add('bk', [(-hw, .75, .18), (hw, .75, .18), (hw, .75, .18+2*hh-.4), (-hw, .75, .18+2*hh-.4)], [(0, 1, 2, 3)], g_, parent=e); box((2*hw, 1.4, .12), M('film'), (0, .1, .10), .02, parent=e); box((2*hw+.5, 1.4, .22), M('film'), (0, .1, 2*hh-.1), .02, parent=e)
        for sd in (-1, 1): box((.26, 1.4, 2*hh), M('film'), (sd*(hw+.12), .1, hh), .02, parent=e); [ball((.055, .03, .075), M('perf'), (sd*(hw+.12), -.61, .22+.29*j), 8, parent=e) for j in range(13)]
        l, r, dx, fw = AC[i]; bb = Boy((-dx, .05, .16), -pi/2+.2, .92, parent=e); bb.arms(l, r, .1); gg = Girl((dx, .05, .16), pi/2-.2, .87, parent=e, strands=16); gg.arms(*(((-.2, .35, 1.1), (.2, .35, 1.1)) if i != 1 else ((-.42, .2, 1.7), (.42, .2, 1.7)))); gg.hair(i, .35); 
        if fw: flower(bb.r, (r[0], r[1]+.05, r[2]-.18), .75)
        pl = light('AREA', (0, -1.1, 3.0), 0, '#ffe0b8', 1.2); pl.parent = e; pl.rotation_euler = Vector((0, 1.1, -2)).to_track_quat('-Z', 'Y').to_euler(); FR.append((g_, pl, gg, bb, e))
    b = Boy((.75, .5, 0), -pi/2+.35, 1); g = Girl((2.35, .5, 0), pi/2-.35, .94); fl = flower(b.r, (0, 0, 0), .85); sp = light('SPOT', (.8, -3.6, 6.5), 0, '#ffd6a0', .5, tgt=(1.55, .5, .7)); sp.data.spot_size = .52; sp.data.spot_blend = .6; rim = light('AREA', (3.5, 4.5, 4), 60, '#a58cff', 2, tgt=(1.5, .5, 1))
    def up(u, t):
        q = smooth(-.8, 4.4, t); cx = lerp(-13.4, 1.55, q); D = lerp(5.8, 5.7, q)-.55*smooth(5.5, 9, t); aim(cam, (cx-.35*(1-q), .5-D, 1.7), (cx+.25*(1-q), 1, 2.05), 42, D, 3.6)
        for i, (gm, pl, gg, bb, e) in enumerate(FR):
            on = smooth(-.4+.45*i, .0+.45*i, t)*(1-smooth(5.4+.3*i, 5.7+.3*i, t)); gm.node_tree.nodes['E'].inputs[1].default_value = 1.0*on*(1+.05*math.sin(t*15+i)); pl.data.energy = 70*on; gg.hair(t+i, .35+.12*math.sin(t*1.5+i))
            e.location[2] = .03*math.sin(t*1.2+i)
            if i == 1: bb.r.rotation_euler[2] = -pi/2+.2+.18*math.sin(t*2.6); gg.r.rotation_euler[2] = pi/2-.2-.18*math.sin(t*2.6)
        dim = smooth(7.3, 9.5, t); sp.data.energy = 900*smooth(2.4, 3.8, t)*(1-.90*dim); rim.data.energy = 60*(1-.7*dim); E_('perf')[1].default_value = 1.6*(1-.85*smooth(5.6, 7, t)); E_('stars')[1].default_value = 2*(1-.75*dim); bg.inputs[1].default_value = .9*(1-.72*dim)
        a = smooth(4.4, 5.3, t)*(1-smooth(5.7, 6.5, t))+.35*smooth(6.9, 7.4, t)*(1-smooth(7.6, 8.4, t)); H = np.array([lerp(.10, .34, a), lerp(-.27, .30, a), lerp(.92, 1.02, a)]); b.arms((-.26, .06, .79), tuple(H), .20); fl.location = (H[0], H[1]-.05*(1-a), H[2]-.10); b.r.location[0] = .75+.13*a; b.h.rotation_euler = (-.05-.28*smooth(6.0, 7.2, t), 0, .12*math.sin(t*.8)); g.h.rotation_euler = (.04, .14*smooth(5.2, 6.4, t), .1*math.sin(t*.7)); g.hair(t, .24+.1*math.sin(t*1.1)); g.arms((-.15, .28, .93), (.15, .28, .93))
    return up

# 5. Her gaze opens like a second sky
class Eye:
    A, NA, NR = 3.35, 96, 12
    def __init__(s, sd, y, z):
        s.sd = sd; s.e = empty((sd*2.95, y, z), (0, 0, 0), .76); s.x = np.linspace(-1, 1, 61); s.w = add('scl', np.zeros((61*5, 3)), grid_faces(61, 5), MATS['sclera'], parent=s.e); rr = [0, .10, .20, .34, .40, .52, .64, .76, .86, .93, 1.0, 1.03]; s.rr = np.array(rr); s.a = np.linspace(0, 2*pi, s.NA, endpoint=False); mi = []; F = []
        for i in range(11):
            for j in range(s.NA): F.append((i*s.NA+j, i*s.NA+(j+1) % s.NA, (i+1)*s.NA+(j+1) % s.NA, (i+1)*s.NA+j)); mi.append(0 if i < 3 else 1 if i == 3 else (2 if (j*7 % 5) < 3 else 3) if i < 6 else (3 if (j*3 % 4) < 2 else 4) if i < 9 else 5)
        s.i = add('iris', np.zeros((12*s.NA, 3)), F, [MATS[k] for k in ('pupil', 'ir1', 'ir2', 'ir3', 'ir4', 'pupil')], False, s.e, mi=mi); s.up = add('k1', *tube_d(np.zeros((61, 3))+np.arange(61)[:, None], np.full(61, .05), 8), M('kohl'), parent=s.e); s.lo = add('k2', *tube_d(np.zeros((61, 3))+np.arange(61)[:, None], np.full(61, .05), 8), M('kohl'), parent=s.e); s.br = add('br', *tube_d(np.zeros((40, 3))+np.arange(40)[:, None], np.full(40, .05), 8), M('kohl'), parent=s.e); s.NL = 19; v, f, _ = merge([tube_d(np.zeros((8, 3))+np.arange(8)[:, None], np.full(8, .03), 6)]*s.NL); s.la = add('la', v, f, M('kohl'), parent=s.e); s.hi = [ball((.20, .05, .24), glow('spark', '#fff4e0', 6), (0, 0, 0), 14, parent=s.e), ball((.09, .04, .10), MATS['spark'], (0, 0, 0), 10, parent=s.e)]
    def lid(s, x, o): b = np.clip(1-np.abs(x)**2.2, 0, 1)**.85; tilt = .10*x*s.sd; return -.55*b*(.6+.4*o)+(2.12*b*o)+tilt-.10, -.62*b*(.75+.25*o)+tilt-.10
    def set(s, o, gx, gz, pulse):
        A = s.A; x = s.x; hi, lo = s.lid(x, o); setv(s.w, np.stack([np.stack([x*A, .02+0*x, lo+(hi-lo)*k], 1) for k in np.linspace(0, 1, 5)], 1).reshape(-1, 3)); R = 1.08*(1+.03*pulse); rr = s.rr.copy(); rr[:4] *= 1-.12*pulse; X = gx+R*rr[:, None]*np.cos(s.a)[None]; Z = .16+gz+R*rr[:, None]*np.sin(s.a)[None]; h, l = s.lid(X/A, o); setv(s.i, np.stack([X, -.06-0*X-.012*np.arange(12)[::-1, None]*np.ones_like(X), np.maximum(np.minimum(Z, h), l)], -1).reshape(-1, 3))
        wd = .035+.085*np.clip(1-np.abs(x)**3, 0, 1); setv(s.up, tube_v(np.stack([x*A, -.12+0*x, hi], 1), wd, 8)); setv(s.lo, tube_v(np.stack([x*A, -.12+0*x, lo], 1), wd*.45, 8)); xb = np.linspace(-1, 1, 40); setv(s.br, tube_v(np.stack([xb*A*.96, 0*xb, 2.02+.85*(1-(xb*.95-.10*s.sd)**2)+.16*o-.10*xb*s.sd], 1), .012+.075*np.clip(1-np.abs(xb+.2*s.sd)**2, 0, 1), 8)); V = []
        for i in range(s.NL):
            q = lerp(-.80, .97, i/(s.NL-1))*s.sd; h = float(s.lid(np.array(q), o)[0]); L = .42+.40*smooth(-.4, .95, q*s.sd); d = np.array([.55*q+.18*s.sd, -.15, lerp(-.75, .85, o)]); d /= np.linalg.norm(d); k = np.linspace(0, 1, 8)[:, None]; V.append(tube_v(np.array([q*A, -.13, h])+d*L*k+np.array([.10*s.sd, 0, .22*(1 if o > .35 else -.2)])*k**2*L, .036*(1-k[:, 0])+.006, 6))
        setv(s.la, np.vstack(V)); vis = smooth(.45, .7, o); s.hi[0].location = (gx-.34, -.34, .16+gz+.36); s.hi[1].location = (gx+.30, -.34, .16+gz-.34); [setattr(q, 'scale', (max(.001, vis),)*3) for q in s.hi]
def s5():
    cam, bg, cr = start([(0, '#7a3f5c'), (.05, '#5f3459'), (.16, '#3a2750'), (.38, '#1f1a3e'), (.8, '#120f28')], dict(col='#5a3550', start=30, end=90, amt=.8)); wm = mat('lake', '#4a2f55', .07, .1, 1.3, .22, 2.6, col2='#2c2348'); ground(wm); star_field(420, 2.2, 6, 75); mat('kohl', '#e9b25f', .3, .1, 5, 0, metal=.7, emit=.55, haze=False); mat('sclera', '#f3dfd0', .6, .04, 2, 0, emit=.42, haze=False); mat('pupil', '#1a0f14', .12, .1, 3, 0, spec=.7, haze=False); glow('ir1', '#ffd27a', 1.9); glow('ir2', '#e08a34', 1.15); glow('ir3', '#a84e22', .9); glow('ir4', '#5f2618', .7)
    ball((.15, .05, .15), glow('bindi', '#ff4a3d', 4), (0, 16.6, 7.35), 16); E = [Eye(sd, 17, 6.0) for sd in (-1, 1)]; b = Boy((0, 0, .02), 0, 1); fl = flower(b.r, (0, 0, 0), .85); LL = [light('AREA', (0, 12, 7), 700, '#ffc890', 6, tgt=(0, 0, 1)), light('AREA', (-3, -5, 4), 170, '#ffc9a8', 3, tgt=(0, 0, 1))]; [setattr(q, 'visible_glossy', False) for q in LL]; refl = []
    for ey in E: d = Boy((0, 0, 0), pi, .27, parent=ey.e); refl.append(d); d.arms((-.1, .4, 1.1), (.1, .4, 1.1)); pl = light('POINT', (0, -.9, .4), 5, '#ffd9a8', .1); pl.parent = ey.e
    R = random.Random(4); pm = [add('pt', *petal_ring(1, .09, .06, .02, 0, .04), M(k)) for k in ('rose', 'pink')]; [setattr(o, 'hide_render', True) for o in pm]; PT = [(inst(pm[i % 2].data, None), R.uniform(-3.2, 3.2), R.uniform(.5, 12), R.uniform(.2, 5.5), R.random()*6.28) for i in range(46)]; DY = [ball((.05, .05, .07), glow('fly', '#ffcf7e', 8), (0, 0, 0), 8) for _ in range(26)]; DP = [(R.uniform(-4, 4), R.uniform(1.5, 13), R.random()*6.28) for _ in DY]
    def up(u, t):
        o = smooth(.0, 1.0, t)*.98+.02; o *= 1-.93*math.exp(-((t-2.05)/.10)**2); o *= 1-.42*smooth(3.9, 4.6, t)*(1-smooth(5.1, 5.9, t)); gx = .28*smooth(2.3, 2.7, t)*(1-smooth(3.1, 3.5, t))-.10*smooth(3.9, 4.6, t); gz = -.14*smooth(.6, 1.4, t); pu = .5+.5*math.sin(t*2.4)
        for ey, d in zip(E, refl): ey.set(o, gx, gz, pu); q = smooth(.55, .8, o); d.r.scale = (.27*max(.004, q),)*3; d.r.location = (gx, -.42, .16+gz-.25)
        a = smooth(2.4, 4.2, t); H = (lerp(.27, .12, a), lerp(.06, .42, a), lerp(.80, 1.22, a)); b.arms((-.27, .05, .78), H, .12); fl.location = (H[0], H[1]+.03, H[2]-.10); b.h.rotation_euler = (lerp(-.05, .24, smooth(.2, 1.4, t)), 0, 0); b.r.location[1] = .35*smooth(.8, 3.4, t); b.walk(t*4, .16*smooth(.8, 1.1, t)*(1-smooth(3, 3.4, t)))
        for o_, x, y, z, ph in PT: o_.location = (x+.35*math.sin(t*.7+ph), y, (z-t*.22) % 5.5+.05); o_.rotation_euler = (t*.8+ph, t*.6, ph)
        for d, (x, y, ph) in zip(DY, DP): d.location = (x+.3*math.sin(t*.6+ph), y, .6+1.0*(1+math.sin(t*.5+ph*2))*.8); d.scale = (.6+.4*math.sin(t*2.2+ph),)*3
        k = smooth(0, 6.4, t); aim(cam, (0, lerp(-8.6, -7.0, k), lerp(1.9, 1.7, k)), (0, 17, lerp(4.9, 5.0, k)), 38, lerp(20, 20, k), 6)
    return up
SCENES = [s1, s2, s3, s4, s5]
