"""Fine block art: every solid is painted voxel by voxel, only outer cubes are built, each cube a hair out of line so light catches it."""
from kit import *
import numpy as np
A3 = lambda v: np.asarray(v, float)
def nrm(v): v = A3(v); return v/(np.linalg.norm(v)+1e-9)
def C(h): return A3(hexc(h))
def vmat():
    if 'vox' in MATS: return MATS['vox']
    m = bpy.data.materials.new('vox'); m.use_nodes = True; MATS['vox'] = m; n, l = m.node_tree.nodes, m.node_tree.links; p = next(x for x in n if x.type == 'BSDF_PRINCIPLED'); a = n.new('ShaderNodeVertexColor'); a.layer_name = 'Col'; l.new(a.outputs[0], p.inputs['Base Color']); l.new(a.outputs[0], p.inputs['Emission Color']); e = n.new('ShaderNodeMath'); e.operation = 'MULTIPLY'; e.inputs[1].default_value = 5.; l.new(a.outputs[1], e.inputs[0]); l.new(e.outputs[0], p.inputs['Emission Strength']); p.inputs['Roughness'].default_value = .55; p.inputs['Specular IOR Level'].default_value = .35; return m
class Grid:
    """sparse canvas: integer cell -> (r, g, b, glow)"""
    def __init__(s, lo, hi): s.lo = np.array(lo, int); s.n = np.array(hi, int)-s.lo+1; s.f = np.zeros(s.n, bool); s.c = np.zeros((*s.n, 4), np.float32); ax = [np.arange(a, a+k, dtype=float) for a, k in zip(s.lo, s.n)]; s.X, s.Y, s.Z = np.meshgrid(*ax, indexing='ij')
    def put(s, mask, col, glow=0., var=.07, seed=0):
        c = C(col) if isinstance(col, str) else A3(col); s.f |= mask; k = int(mask.sum()); r = np.random.default_rng(seed+k); s.c[mask, :3] = c*(1+var*r.uniform(-1, 1, (k, 1))); s.c[mask, 3] = glow
    def cut(s, mask): s.f &= ~mask
    def ell(s, c, r, p=2.): return (np.abs((s.X-c[0])/r[0])**p+np.abs((s.Y-c[1])/r[1])**p+np.abs((s.Z-c[2])/r[2])**p) <= 1
    def cap(s, a, b, r0, r1=None):
        a, b = A3(a), A3(b); r1 = r0 if r1 is None else r1; d = b-a; P = np.stack([s.X, s.Y, s.Z], -1)-a; t = np.clip((P @ d)/(d @ d+1e-9), 0, 1); return np.linalg.norm(P-t[..., None]*d, axis=-1) <= r0+(r1-r0)*t
    def box(s, a, b): return (s.X >= a[0]) & (s.X <= b[0]) & (s.Y >= a[1]) & (s.Y <= b[1]) & (s.Z >= a[2]) & (s.Z <= b[2])
    def mesh(s, u, jit=.10, gap=.03, seed=1):
        f = np.pad(s.f, 1); V, F, K = [], [], []; R = np.random.default_rng(seed); off = R.uniform(-jit, jit, (*s.n, 3)); n0 = 0
        for ax in range(3):
            for sg in (-1, 1):
                nb = np.roll(f, -sg, ax)[1:-1, 1:-1, 1:-1]; I = np.argwhere(s.f & ~nb)
                if not len(I): continue
                o = off[I[:, 0], I[:, 1], I[:, 2]]; ctr = I+s.lo; a, b = [i for i in range(3) if i != ax]; q = np.zeros((len(I), 4, 3)); h = .5-gap/2
                for j, (x, y) in enumerate(((-h, -h), (h, -h), (h, h), (-h, h))): q[:, j] = ctr; q[:, j, a] += x; q[:, j, b] += y; q[:, j, ax] += sg*(.5+jit*0)+o[:, ax]
                if (sg > 0) == (ax == 1): q = q[:, ::-1]
                V.append(q.reshape(-1, 3)*u); K.append(np.repeat(s.c[I[:, 0], I[:, 1], I[:, 2]], 4, 0))
                # short sides, so steps between neighbours are closed
                b2 = q.copy(); b2[:, :, ax] -= sg*(.28+o[:, ax:ax+1]); 
                for j in range(4): k = (j+1) % 4; sd = np.stack([q[:, k], q[:, j], b2[:, j], b2[:, k]], 1); V.append(sd.reshape(-1, 3)*u); K.append(np.repeat(s.c[I[:, 0], I[:, 1], I[:, 2]], 4, 0))
        V = np.concatenate(V); K = np.concatenate(K); return V, K
    def obj(s, u, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), name='vox', **k):
        V, K = s.mesh(u, **k); n = len(V)//4; me = bpy.data.meshes.new(name); me.vertices.add(len(V)); me.vertices.foreach_set('co', V.astype(np.float32).ravel()); me.loops.add(len(V)); me.loops.foreach_set('vertex_index', np.arange(len(V), dtype=np.int32)); me.polygons.add(n); me.polygons.foreach_set('loop_start', np.arange(0, len(V), 4, dtype=np.int32)); me.polygons.foreach_set('loop_total', np.full(n, 4, np.int32)); a = me.color_attributes.new('Col', 'FLOAT_COLOR', 'CORNER'); a.data.foreach_set('color', K.astype(np.float32).ravel()); me.materials.append(vmat()); me.update(calc_edges=True); return inst(me, parent, loc, rot, 1, name)
# ------------------------------------------------------------------ faces
def face_paint(g, w, Y, skin, look=(0, 0), mood='sweet', u0=0):
    """paint the front cells of a head whose front surface is at y = Y(x, z)"""
    X, Z = g.X, g.Z; fr = g.f & (g.Y >= Y-2.6); ax = np.abs(X)
    def P(m, c, gl=0): m = m & fr; g.c[m, :3] = C(c); g.c[m, 3] = gl
    bl = np.exp(-((ax-10.5)/3.0)**2-((Z+6.0)/2.2)**2)*.75*fr; g.c[..., :3] = g.c[..., :3]*(1-bl[..., None])+C('#e0584e' if w else '#a8512f')*bl[..., None]
    for q in (-1, 1):
        x, z = X-q*6.6, Z+.5; eye = (np.abs(x/4.1)**2.6+np.abs(z/4.4)**2.6 <= 1); up = {'cross': z > 2.2-.55*q*x*-1*(-1), 'sweet': z > 9, 'shut': z > -9}[mood] if mood != 'cross' else (z > 3.0+.26*q*x)
        P(eye, '#fffaf0'); ix, iz = look[0]*1.5, look[1]*1.2-.2; r = np.hypot(x-ix, (z-iz)*.92); P(eye & (r < 3.35), '#5a2a12' if w else '#3a1d10'); P(eye & (r < 3.35) & (z-iz < -.6), '#a3592a' if w else '#6d3a1c'); P(eye & (r < 1.95), '#0a0507'); P(eye & (np.hypot(x-ix-1.3, z-iz-1.6) < 1.15), '#ffffff', .12); P(eye & (np.hypot(x-ix+1.2, z-iz+1.5) < .55), '#ffe9cf', .02)
        lid = eye & up if mood == 'cross' else np.zeros_like(eye); P(lid, skin); top = (np.abs(x/4.9)**2.6+np.abs(z/5.3)**2.6 <= 1) & ~eye & (z > 1.2)
        if mood == 'cross': ed = eye & ~up & np.roll(eye & up, -1, 2); P(ed, '#120a10'); P(top & (q*x > 1), '#120a10')
        else: P(top, '#120a10')
        if w: P((np.abs(z-1.6-.45*(q*x-4)) < .8) & (q*x > 3.6) & (q*x < 7.4), '#120a10'); P((np.abs(x/4.7)**2.6+np.abs(z/5.0)**2.6 <= 1) & ~eye & (z < -1.5), '#5a2a2a')
        bz = 7.6-.030*x*x+(.27*q*x-.3 if mood == 'cross' else -.10*q*x+.6); P((np.abs(z-bz) < (.72 if w else 1.1)) & (np.abs(x) < 4.7), '#1a0f14')
    sh = C(skin)*.80; P((ax < 1.6) & (np.abs(Z+5.6) < .7), sh if False else ('#c9845c' if w else '#8d5433'))
    if mood == 'cross': P((np.abs(ax) < 2.6) & (np.abs(Z+10.0-.10*ax*ax*-1) < 1.2), '#c21f3f' if w else '#8a3a30'); P((ax < 2.0) & (np.abs(Z+10.1) < .45), '#6d0f22')
    else: m = Z+10.2-.085*X*X; P((np.abs(m) < 1.5) & (ax < 5.2), '#c21f3f' if w else '#8a3a30'); P((np.abs(m-.2) < .7) & (ax < 4.2), '#ffffff')
def head(w, mood='sweet', look=(0, 0)):
    g = Grid((-22, -22, -24), (22, 20, 24)); skin = '#eeae7e' if w else '#b06d42'; X, Y, Z = g.X, g.Y, g.Z; k = 1-.10*np.clip((-Z-2)/12, 0, 1)**1.5; H = (np.abs(X/(15.2*k))**2.9+np.abs(Y/13.6)**2.9+np.abs(Z/14.2)**2.9 <= 1); g.put(H, skin, var=.025); Yf = 13.6*np.clip(1-np.abs(np.clip(X/(15.2*k), -1, 1))**2.9-np.abs(np.clip(Z/14.2, -1, 1))**2.9, 0, 1)**(1/2.9)
    face_paint(g, w, Yf, skin, look, mood); g.put(g.ell((0, 13.6, -3.6), (1.5, 1.6, 1.5)), skin, var=.02)
    for q in (-1, 1): g.put(g.ell((q*15, -1, -2), (2, 2.6, 3.2)), skin, var=.02)
    if w:
        hr = np.abs(X/16.8)**2.7+np.abs((Y+1.5)/15.2)**2.7+np.abs((Z-1)/16.4)**2.7 <= 1; line = 9.6-.034*X*X; m = hr & ~H & (((Y < 1.5) & ((Z > -9) | (Y < -5))) | (Z > line)); st = (np.floor((np.abs(X)+Z*.35)/1.6) % 2) == 0; g.put(m, '#21121c', var=.25); g.put(m & st, '#33202c', var=.2); g.put(H & (Z > line) & (Y > 3), '#21121c', var=.25)
        for q in (-1, 1): g.put(g.cap((q*14.6, 7.5, 6), (q*15.6, 8.6, -9), 1.3, .5), '#21121c', var=.2); g.put(g.ell((q*16.2, 1.5, -7.6), (1.5, 1.5, 1.2)), '#ffc23d', .02); g.put(g.ell((q*16.2, 1.5, -10.4), (2.7, 2.7, 2.0)) & (Z < -9.6), '#ffb21f', .03); g.put(g.ell((q*16.2, 1.5, -13), (1.1, 1.1, .8)), '#ff3a55', .05)
        g.put((np.abs(X) < .8) & hr & (Z > 8.5) & (Y > -2) & ~np.roll(hr, -1, 2), '#ffc23d', .03); g.put(g.ell((0, 13.2, 8.2), (1.9, 1.6, 2.2)), '#ffc23d', .04); g.put(g.ell((0, 14.4, 7.8), (1, 1.2, 1)), '#ff2e4e', .10); fr = g.f & (Y > Yf-1.5) & (Y > 9); g.c[fr & (np.hypot(X, Z-4.6) < 1.1), :3] = C('#d3122f')
        nr = np.hypot(X+2.9, Z+5.6); g.put((np.abs(nr-1.5) < .5) & (X < -2.0) & (np.abs(Y-14.6) < .8), '#ffd05a', .05)
        # veil over the back of the head, gold edge
        v = (np.abs(X/19.6)**2.5+np.abs((Y+3.2)/17.6)**2.5+np.abs((Z-1.5)/18.6)**2.5 <= 1); v2 = (np.abs(X/18.0)**2.5+np.abs((Y+3.2)/16.0)**2.5+np.abs((Z-1.5)/17.0)**2.5 <= 1); edge = -2.5+.10*(Z-2)+.0*X; side = np.where(Z < 1, (np.abs(X) < 19.6), True); sh = v & ~v2 & (Y < edge) & (Z > -14); g.put(sh, '#d0144a', var=.10); bt = ((np.floor(X/4)+np.floor(Z/4)) % 2 == 0) & (np.abs(X % 4-1.5) < .8) & (np.abs(Z % 4-1.5) < .8); g.put(sh & bt, '#ffb930', .02); g.put(sh & (Y > edge-2.0), '#ffbf3a', .03)
    else:
        R = np.random.default_rng(4); hr = np.abs(X/16.6)**2.7+np.abs((Y+1.5)/15.0)**2.7+np.abs((Z-1)/16)**2.7 <= 1; line = 8.4-.012*X*X; m = hr & ~H & ((Y < .5) | (Z > line)); g.put(m & (Z > -9), '#1b1013', var=.3)
        for i in range(60):       # curls
            a = R.uniform(0, 6.28); zz = R.uniform(-.1, 1); q = math.sqrt(1-zz*zz); c = A3((q*math.cos(a)*16, q*math.sin(a)*14.6-1.5, zz*15.6+1))
            if c[1] > 6 and c[2] < 9: continue
            g.put(g.ell(c, (2.6,)*3), ('#1b1013', '#2c1a1c', '#3a2322')[i % 3], var=.15)
        # saffron turban: wound bands
        tb = np.abs(X/18.6)**2.3+np.abs((Y+1)/17.2)**2.3+np.abs((Z-9.5)/10.8)**2.3 <= 1; ti = Z > 8.6+.16*Y*-1*0+.10*np.abs(X); band = np.floor((Z*1.0+.42*X*np.sign(Y+30)+2.0*np.sin(X*.18))/2.6) % 3; g.put(tb & ti, '#ff8a1e', var=.05); g.put(tb & ti & (band == 1), '#ffa52e', var=.05); g.put(tb & ti & (band == 2), '#e2620f', var=.05); g.put(tb & ti & (np.abs(Z-9.7-.10*np.abs(X)) < 1.1), '#d11a45', var=.05); g.put(g.ell((0, 15.6, 13), (2.6, 1.8, 2.6)), '#ffcf4a', .05); g.put(g.ell((0, 17.2, 13), (1.2, 1.2, 1.2)), '#19c3a0', .15)
        for i in range(9): z = 16+i*1.1; g.put((np.abs(X-6-1.0*i*.4) < 3.2-abs(i-6)*.25) & (np.abs(Y+2+.3*i) < 1.0) & (np.abs(Z-z) < .7), ('#ff8a1e', '#ffa52e', '#ffcf4a')[i % 3])
        P = g.f & (Y > Yf-2) & (Y > 9); mst = P & (np.abs(Z+7.6+.045*X*X-.35*np.abs(X)*.5) < .8) & (np.abs(X) < 5.6) & (np.abs(X) > .4); g.c[mst, :3] = C('#1a0f12')
    return g
def body(w, arms):
    """arms: [(elbow, hand)] left then right, in cells from the waist-centre; z = 0 at the ground"""
    g = Grid((-28, -26, 0), (28, 30, 46)); X, Y, Z = g.X, g.Y, g.Z; skin = '#eeae7e' if w else '#b06d42'; a = np.arctan2(Y, X)
    if w:
        t = np.clip((26-Z)/26, 0, 1); r = 6.4+15.5*t**.85+.55*np.cos(a*22)*t; R_ = np.hypot(X, Y*1.08); sk = (R_ <= r) & (Z <= 26); g.put(sk, '#b80f45', var=.05); g.put(sk & (np.cos(a*22) > .35), '#dc1d58', var=.05); k = Z
        g.put(sk & ((k < 2.4)), '#ffbf3a', .025); g.put(sk & (k >= 3.4) & (k < 5.4), '#0fa79b', var=.05); g.put(sk & (k >= 6.4) & (k < 7.3), '#ffbf3a', .025); s_ = np.round(a*22/np.pi/2*1.0); bt = (np.abs((a*11/np.pi) % 1-.5) < .16) & ((np.abs(Z-11) < 1.2) | (np.abs(Z-17) < .9)); g.put(sk & bt, '#ffc84a', .03)
        g.put(g.ell((0, 0, 27), (6.2, 5.0, 2.6), 3), skin, var=.02); g.put(g.ell((0, 0, 33), (7.2, 5.6, 5.6), 3), '#0c9c93', var=.05); g.put(g.box((-7, -6, 28), (7, 6, 28.6)) & g.f, '#ffbf3a', .03); g.put(g.ell((0, 5, 36.5), (3.4, 2.2, 2.6)), skin, var=.02)
        for i in range(24): t_ = i/23; p = A3((-6.5+13*t_, 5.6-1.8*abs(t_-.5), 37-1.5*math.sin(t_*pi)*2.2)); g.put(g.ell(p, (1.1, 1.1, 1.1)), '#ffc23d', .04)
        g.put((np.abs((Z-24)-(X+7)*.95) < 2.6) & (np.hypot(X, Y*1.15) < 8.2) & (np.hypot(X, Y*1.15) > 6.0) & (Z > 24) & (Z < 39), '#d0144a', var=.08); g.put((np.abs((Z-24)-(X+7)*.95) < 3.2) & (np.abs((Z-24)-(X+7)*.95) > 2.0) & (np.hypot(X, Y*1.15) < 8.3) & (np.hypot(X, Y*1.15) > 6.0) & (Z > 24) & (Z < 39), '#ffbf3a', .03)
        for i in range(30): z = 38-i*1.05; g.put((np.abs(X) < 9+i*.22) & (np.abs(Y+7.5+i*.36+.8*np.sin(X*.8)) < 1.0) & (np.abs(Z-z) < .6), '#d0144a' if i < 27 else '#ffbf3a', 0 if i < 27 else .03)
    else:
        for q in (-1, 1): g.put(g.cap((q*3.6, 0, 16), (q*3.8, 0, 4), 3.5, 2.9), '#f3e7cd', var=.03); g.put(g.ell((q*3.8, 2.0, 1.6), (3.1, 5.4, 2.4)), '#8a2c1c', var=.08); g.put(g.ell((q*3.8, 6.6, 3), (1.4, 1.6, 1.4)), '#ffc23d', .03)
        t = np.clip((38-Z)/26, 0, 1); ks = (np.abs(X/(7.0+2.6*t))**3+np.abs(Y/(5.4+1.8*t))**3 <= 1) & (Z > 11) & (Z < 38); g.put(ks, '#fbf2df', var=.03); g.put(ks & (Z < 12.6), '#ffbf3a', .02); v = (np.abs(X/(7.9+2.0*t))**3+np.abs(Y/(6.2+1.5*t))**3 <= 1) & (Z > 17) & (Z < 38.5) & ~((Y > 0) & (np.abs(X) < 1.6+.14*(Z-17))); g.put(v, '#12805a', var=.06); g.put(v & (Z < 18.6), '#ffbf3a', .02); bt = v & (np.abs(X % 5-2.2) < .7) & (np.abs(Z % 5-2.2) < .7); g.put(bt, '#ffcf4a', .02); g.put(v & (Y > 0) & (np.abs(np.abs(X)-2.6-.14*(Z-17)) < .7), '#ffbf3a', .02)
        for z in (24, 28, 32): g.put(g.ell((0, 6.4, z), (.9, 1, .9)), '#ffc23d', .04)
        g.put((np.hypot(X/1.15, Y) < 8.4) & (np.hypot(X/1.15, Y) > 3) & (np.abs(Z-38.6-.10*Y*-1) < 2.0), '#d11a45', var=.10); g.put(g.box((3, 6, 20), (7, 8.4, 37)), '#d11a45', var=.08); g.put(g.box((3, 6, 21), (7, 8.6, 22)), '#ffcf4a', .02); g.put(g.box((3, 6, 24), (7, 8.6, 24.6)), '#ffcf4a', .02)
    sl = '#0c9c93' if w else '#fbf2df'
    for q, (e, h) in zip((-1, 1), arms):
        s0 = A3((q*(7.4 if w else 8.2), 0, 35.5)); e, h = A3(e), A3(h); m = s0+(e-s0)*.62 if w else e; f = e+(h-e)*.72; g.put(g.cap(s0, e, 2.5, 2.1), skin, var=.02); g.put(g.cap(e, h, 2.1, 1.8), skin, var=.02); g.put(g.cap(s0, m, 3.1, 2.8), sl, var=.05)
        if not w: g.put(g.cap(e, f, 2.8, 2.7), sl, var=.04); g.put(g.cap(e+(h-e)*.66, f, 3.0), '#ffbf3a', .02)
        else:
            d = nrm(h-e); b = e+(h-e)*.72; [g.put(g.cap(b+d*i*1.2, b+d*(i*1.2+.3), 2.7), ('#ffc23d', '#e0244e', '#ffc23d')[i], .03) for i in range(3)]
        g.put(g.ell(h, (2.5, 2.5, 2.7)), skin, var=.02); d = nrm(h-e); s = nrm(np.cross(d, (0, 0, 1)) if abs(d[2]) < .9 else (1, 0, 0)); [g.put(g.cap(h, h+d*3.8+s*j*1.3, 1.0), skin, var=.03) for j in (-1.1, 0, 1.1)]; g.put(g.cap(h, h+s*2.4*-q+d*1.6+A3((0, 0, 1.4)), 1.0), skin, var=.03)
    return g
def heart(u=.02, r=9, glow=.35):
    g = Grid((-13, -6, -13), (13, 6, 13)); x, y, z = g.X/r, g.Y/r*1.7, g.Z/r+.12; f = (x*x+2.25*y*y*.6+z*z-1)**3-x*x*z**3-.1125*y*y*z**3; g.put(f <= 0, '#ff1f48', glow, var=.12); return g
