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
        """outer faces only; a step wall is built only where a cube stands prouder than its neighbour"""
        f = np.pad(s.f, 1); V, K = [], []; R = np.random.default_rng(seed); off = np.pad(R.uniform(-jit, jit, (*s.n, 3)).astype(np.float32), ((1, 1), (1, 1), (1, 1), (0, 0))); hh = .5-gap/2
        for ax in range(3):
            for sg in (-1, 1):
                out = f & ~np.roll(f, -sg, ax); I = np.argwhere(out)
                if not len(I): continue
                o = off[I[:, 0], I[:, 1], I[:, 2], ax]; ctr = (I-1+s.lo).astype(np.float32); a, b = [i for i in range(3) if i != ax]; col = s.c[I[:, 0]-1, I[:, 1]-1, I[:, 2]-1]; P = ((-hh, -hh), (hh, -hh), (hh, hh), (-hh, hh)); q = np.zeros((len(I), 4, 3), np.float32); fl = (sg > 0) == (ax == 1)
                for j, (x, y) in enumerate(P): q[:, j] = ctr; q[:, j, a] += x; q[:, j, b] += y; q[:, j, ax] += sg*.5+o
                V.append((q[:, ::-1] if fl else q).reshape(-1, 3)); K.append(np.repeat(col, 4, 0))
                for j, (dx, dy) in enumerate(((0, -1), (1, 0), (0, 1), (-1, 0))):
                    d = np.zeros(3, int); d[a], d[b] = dx, dy; N = I+d; same = out[N[:, 0], N[:, 1], N[:, 2]]; no = off[N[:, 0], N[:, 1], N[:, 2], ax]; w = np.where(same, (o-no)*sg, .12); m = w > .004
                    if not m.any(): continue
                    k = (j+1) % 4; b2 = q[m].copy(); b2[:, :, ax] -= sg*(w[m][:, None]+.01); q_ = q[m]; sd = np.stack([q_[:, k], q_[:, j], b2[:, j], b2[:, k]], 1); V.append((sd[:, ::-1] if fl else sd).reshape(-1, 3)); K.append(np.repeat(col[m], 4, 0))
        return np.concatenate(V)*u, np.concatenate(K)
    def obj(s, u, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), name='vox', m=None, **k):
        V, K = s.mesh(u, **k); n = len(V)//4; me = bpy.data.meshes.new(name); me.vertices.add(len(V)); me.vertices.foreach_set('co', V.astype(np.float32).ravel()); me.loops.add(len(V)); me.loops.foreach_set('vertex_index', np.arange(len(V), dtype=np.int32)); me.polygons.add(n); me.polygons.foreach_set('loop_start', np.arange(0, len(V), 4, dtype=np.int32)); me.polygons.foreach_set('loop_total', np.full(n, 4, np.int32)); a = me.color_attributes.new('Col', 'FLOAT_COLOR', 'CORNER'); a.data.foreach_set('color', K.astype(np.float32).ravel()); me.materials.append(m or vmat()); me.update(calc_edges=True); return inst(me, parent, loc, rot, 1, name)
def drain_mat():
    """same paint, for him alone: colour leaves from the feet up to height DR['z']; DR['cut'] = 1 turns him into a white hole in the picture"""
    if 'voxb' in MATS: return MATS['voxb']
    m = vmat().copy(); m.name = 'voxb'; MATS['voxb'] = m; n, l = m.node_tree.nodes, m.node_tree.links; p = next(x for x in n if x.type == 'BSDF_PRINCIPLED'); a = next(x for x in n if x.type == 'VERTEX_COLOR'); em = next(x for x in n if x.type == 'MATH'); g = n.new('ShaderNodeNewGeometry'); sp = n.new('ShaderNodeSeparateXYZ'); l.new(g.outputs['Position'], sp.inputs[0]); v = n.new('ShaderNodeValue'); v.name = 'Z'; v.outputs[0].default_value = -99; c = n.new('ShaderNodeValue'); c.name = 'CUT'; c.outputs[0].default_value = 0
    lt = n.new('ShaderNodeMath'); lt.operation = 'LESS_THAN'; l.new(sp.outputs[2], lt.inputs[0]); l.new(v.outputs[0], lt.inputs[1]); mx = n.new('ShaderNodeMix'); mx.data_type = 'RGBA'; I = [i for i in mx.inputs if i.type == 'RGBA']; l.new(lt.outputs[0], mx.inputs[0]); l.new(a.outputs[0], I[0]); bw = n.new('ShaderNodeRGBToBW'); l.new(a.outputs[0], bw.inputs[0]); pw = n.new('ShaderNodeMath'); pw.operation = 'POWER'; pw.inputs[1].default_value = .30; l.new(bw.outputs[0], pw.inputs[0]); mxx = n.new('ShaderNodeMath'); mxx.operation = 'MAXIMUM'; l.new(pw.outputs[0], mxx.inputs[0]); l.new(c.outputs[0], mxx.inputs[1]); tn = n.new('ShaderNodeVectorMath'); tn.operation = 'SCALE'; tn.inputs[0].default_value = (.92, .87, .80); l.new(mxx.outputs[0], tn.inputs['Scale']); l.new(tn.outputs[0], I[1]); o = [i for i in mx.outputs if i.type == 'RGBA'][0]; l.new(o, p.inputs['Base Color']); l.new(o, p.inputs['Emission Color'])
    ad = n.new('ShaderNodeMath'); ad.operation = 'ADD'; l.new(em.outputs[0], ad.inputs[0]); ml = n.new('ShaderNodeMath'); ml.operation = 'MULTIPLY'; ml.inputs[1].default_value = 1.3; l.new(c.outputs[0], ml.inputs[0]); l.new(ml.outputs[0], ad.inputs[1]); l.new(ad.outputs[0], p.inputs['Emission Strength']); return m
def drain(z=-99, cut=0): n = drain_mat().node_tree.nodes; n["Z"].outputs[0].default_value = z; n["CUT"].outputs[0].default_value = cut
# ------------------------------------------------------------------ faces: eyes, brows and mouth are painted, one head per expression
def face_paint(g, w, Y, skin, f):
    X, Z = g.X, g.Z; fr = g.f & (g.Y >= Y-2.6); ax = np.abs(X); ey, br, mo, lx, lz = f
    def P(m, c, gl=0): m = m & fr; g.c[m, :3] = C(c); g.c[m, 3] = gl
    bl = np.exp(-((ax-10.8)/3.0)**2-((Z+6.2)/2.2)**2)*(.80 if w else .55)*fr; g.c[..., :3] = g.c[..., :3]*(1-bl[..., None])+C('#e4504f' if w else '#a8512f')*bl[..., None]; K = '#120a10'
    for q in (-1, 1):
        x, z = X-q*6.6, Z+.5
        if ey in ('shut', 'happy'):
            c = (z-.2)+(.12*x*x-1.2 if ey == 'happy' else -.10*x*x+2.2); P((np.abs(c) < .95) & (np.abs(x) < 4.6), K)
            if w: P((np.abs(z-(-1.5 if ey == 'happy' else .2)-.5*(q*x-4.6)) < .8) & (q*x > 4) & (q*x < 7), K)
        else:
            e = 1.12 if ey == 'wide' else 1.; eye = (np.abs(x/(4.1*e))**2.6+np.abs(z/(4.4*e))**2.6 <= 1); up = z > {'open': 99, 'wide': 99, 'half': 1.2, 'cross': 3.0+.30*q*x}[ey]; P(eye, '#fffaf0'); ix, iz = lx*1.6, lz*1.3-.2-(.8 if ey == 'half' else 0); r = np.hypot(x-ix, (z-iz)*.92); ri = 2.7 if ey == 'wide' else 3.3
            P(eye & (r < ri), '#5a2a12' if w else '#3a1d10'); P(eye & (r < ri) & (z-iz < -.6), '#a3592a' if w else '#6d3a1c'); P(eye & (r < ri*.58), '#0a0507'); P(eye & (np.hypot(x-ix-1.3, z-iz-(1.6 if ey != 'half' else .6)) < 1.05), '#ffffff', .12); P(eye & (np.hypot(x-ix+1.2, z-iz+1.5) < .55), '#ffe9cf', .02)
            P(eye & up, skin if ey == 'cross' else ('#d98f63' if w else '#935732')); P(eye & up & ~(z > {'half': 2.2, 'cross': 4.0+.30*q*x}.get(ey, 99)), K); P((np.abs(x/(4.9*e))**2.6+np.abs(z/(5.3*e))**2.6 <= 1) & ~eye & (z > 1.2) & ((ey not in ('cross', 'half')) | (q*x > 2.0)), K)
            if w: P((np.abs(z-1.6-.45*(q*x-4)) < .8) & (q*x > 3.6) & (q*x < 7.4), K); P((np.abs(x/4.7)**2.6+np.abs(z/5.0)**2.6 <= 1) & ~eye & (z < -1.5), '#5a2a2a')
        bz = {'flat': 7.6-.030*x*x-.10*q*x, 'cross': 7.0-.030*x*x+.30*q*x, 'worry': 7.8-.035*x*x-.34*q*x, 'up': 9.0-.045*x*x}[br]; P((np.abs(z-bz) < (.72 if w else 1.1)) & (np.abs(x) < 4.7), '#1a0f14')
    P((ax < 1.6) & (np.abs(Z+5.6) < .7), '#c9845c' if w else '#8d5433'); L = '#c21f3f' if w else '#8a3a30'; D = '#4a0a16'; dz = 0 if w else -.6; m = Z+10.2-dz
    if mo == 'smile': c = m-.085*X*X; P((np.abs(c) < .9) & (ax < 4.6), L)
    elif mo == 'grin': c = m-.085*X*X; P((np.abs(c) < 1.6) & (ax < 5.4), L); P((np.abs(c-.1) < .8) & (ax < 4.4), '#ffffff')
    elif mo == 'laugh': P((ax/5.6)**2+((m-1.2)/4.4)**2 <= 1, L); In = ((ax/4.7)**2+((m-1.2)/3.6)**2 <= 1); P((m > 1.6), None) if 0 else None; P(In, D); P(In & (m < -.6), '#ff6a7a'); cut_ = ((ax/5.6)**2+((m-1.2)/4.4)**2 <= 1) & (m > 1.7); P(cut_, skin); P(In & (m <= 1.7) & (m > .5), '#ffffff')
    elif mo == 'open': P((ax/3.4)**2+(m/2.7)**2 <= 1, L); P((ax/2.6)**2+(m/2.0)**2 <= 1, D); P(((ax/2.4)**2+(m/2.0)**2 <= 1) & (m > .8), '#ffffff')
    elif mo == 'o': P(np.hypot(X, m) < 2.6, L); P(np.hypot(X, m) < 1.5, D)
    elif mo == 'pout': P((ax < 2.7) & (np.abs(m+.08*X*X) < 1.3), L); P((ax < 2.1) & (np.abs(m+.08*X*X) < .5), '#6d0f22')
    elif mo == 'frown': P((np.abs(m+1.0+.085*X*X-1) < .9) & (ax < 4.2), L)
    else: P((np.abs(m) < .8) & (ax < 3.6), L)
SKW, SKM = '#eeae7e', '#b06d42'
def head(w, f=('open', 'flat', 'smile', 0, 0), kind=''):
    """kind: '' lead, 'kid', 'old', 'bride' """
    g = Grid((-22, -22, -24), (22, 20, 30)); skin = SKW if w else SKM; X, Y, Z = g.X, g.Y, g.Z; k = 1-.10*np.clip((-Z-2)/12, 0, 1)**1.5; H_ = (np.abs(X/(15.2*k))**2.9+np.abs(Y/13.6)**2.9+np.abs(Z/14.2)**2.9 <= 1); g.put(H_, skin, var=.025); Yf = 13.6*np.clip(1-np.abs(np.clip(X/(15.2*k), -1, 1))**2.9-np.abs(np.clip(Z/14.2, -1, 1))**2.9, 0, 1)**(1/2.9)
    face_paint(g, w, Yf, skin, f); g.put(g.ell((0, 13.6, -3.6), (1.5, 1.6, 1.5)), skin, var=.02); HA, HB, HD = ('#d9d4cc', '#f1ede6', '#b9b3aa') if kind == 'old' else ('#21121c', '#33202c', '#1b1013')
    for q in (-1, 1): g.put(g.ell((q*15, -1, -2), (2, 2.6, 3.2)), skin, var=.02)
    if w:
        hr = np.abs(X/16.8)**2.7+np.abs((Y+1.5)/15.2)**2.7+np.abs((Z-1)/16.4)**2.7 <= 1; line = 9.6-.034*X*X; m = hr & ~H_ & (((Y < 1.5) & ((Z > -9) | (Y < -5))) | (Z > line)); st = (np.floor((np.abs(X)+Z*.35)/1.6) % 2) == 0; g.put(m, HA, var=.25); g.put(m & st, HB, var=.2); g.put(H_ & (Z > line) & (Y > 3), HA, var=.25)
        for q in (-1, 1): g.put(g.cap((q*14.6, 7.5, 6), (q*15.6, 8.6, -9), 1.3, .5), HA, var=.2); g.put(g.ell((q*16.2, 1.5, -7.6), (1.5, 1.5, 1.2)), '#ffc23d', .02); g.put(g.ell((q*16.2, 1.5, -10.4), (2.7, 2.7, 2.0)) & (Z < -9.6), '#ffb21f', .03); g.put(g.ell((q*16.2, 1.5, -13), (1.1, 1.1, .8)), '#ff3a55', .05)
        g.put((np.abs(X) < .8) & hr & (Z > 8.5) & (Y > -2) & ~np.roll(hr, -1, 2), '#ffc23d', .03); g.put(g.ell((0, 13.2, 8.2), (1.9, 1.6, 2.2)), '#ffc23d', .04); g.put(g.ell((0, 14.4, 7.8), (1, 1.2, 1)), '#ff2e4e', .10); fr = g.f & (Y > Yf-1.5) & (Y > 9); g.c[fr & (np.hypot(X, Z-4.6) < 1.1), :3] = C('#d3122f'); nr = np.hypot(X+2.9, Z+5.6); g.put((np.abs(nr-1.5) < .5) & (X < -2.0) & (np.abs(Y-14.6) < .8), '#ffd05a', .05)
        v = (np.abs(X/19.6)**2.5+np.abs((Y+3.2)/17.6)**2.5+np.abs((Z-1.5)/18.6)**2.5 <= 1); v2 = (np.abs(X/18.0)**2.5+np.abs((Y+3.2)/16.0)**2.5+np.abs((Z-1.5)/17.0)**2.5 <= 1); edge = -2.5+.10*(Z-2); sh = v & ~v2 & (Y < edge) & (Z > -14); g.put(sh, '#d0144a', var=.10); bt = ((np.floor(X/4)+np.floor(Z/4)) % 2 == 0) & (np.abs(X % 4-1.5) < .8) & (np.abs(Z % 4-1.5) < .8); g.put(sh & bt, '#ffb930', .02); g.put(sh & (Y > edge-2.0), '#ffbf3a', .03)
    else:
        R = np.random.default_rng(4); hr = np.abs(X/16.6)**2.7+np.abs((Y+1.5)/15.0)**2.7+np.abs((Z-1)/16)**2.7 <= 1; line = 8.4-.012*X*X; m = hr & ~H_ & ((Y < .5) | (Z > line)); g.put(m & (Z > -9), HD, var=.3)
        for i in range(90 if kind else 60):
            a = R.uniform(0, 6.28); zz = R.uniform(-.1, 1); q = math.sqrt(1-zz*zz); c = A3((q*math.cos(a)*16, q*math.sin(a)*14.6-1.5, zz*15.6+1))
            if c[1] > 6 and c[2] < 9: continue
            g.put(g.ell(c, (2.6,)*3), (HD, '#2c1a1c', '#3a2322')[i % 3] if kind != 'old' else (HA, HB, HD)[i % 3], var=.15)
        if kind != 'kid':       # pagdi: thick wound rolls, crossing over the brow, tail and gold plume
            for i in range(6):
                sg = 1 if i % 2 else -1; zc = 10.2+i*2.15; rr = 1.0-.030*i*i*.55
                for t in np.linspace(0, TAU_, 46, endpoint=False): p = (math.cos(t)*17.2*rr, math.sin(t)*15.6*rr-1, zc+sg*2.6*math.sin(t*1.0+.5)*.0+sg*2.8*math.cos(t)*(1 if math.sin(t) > -.2 else .3)); g.put(g.ell(p, (3.1, 3.1, 2.2)), ('#ff8a1e', '#ffb03a', '#e9660f', '#ffa02c', '#e2620f', '#ffb03a')[i], var=.06)
            g.put(g.ell((0, -1, 20), (12, 11, 5.4)), '#ff8a1e', var=.06); g.put(g.ell((0, 15.8, 15), (3.0, 2.0, 3.4)), '#ffcf4a', .05); g.put(g.ell((0, 17.6, 15), (1.4, 1.2, 1.6)), '#19c3a0', .15)
            for i in range(11): g.put(g.ell((.25*i*i*.12, 13.5-.25*i, 18+i), (1.9-abs(i-6)*.18, 1.0, 1.0)), ('#fff1cf', '#ffcf4a')[i % 2], .02)
        P = g.f & (Y > Yf-2) & (Y > 9); mst = P & (np.abs(Z+7.4+.045*X*X-.18*np.abs(X)) < .85) & (np.abs(X) < 5.6) & (np.abs(X) > .4)
        if kind != 'kid': g.c[mst, :3] = C('#1a0f12' if kind != 'old' else '#f1ede6')
        if kind == 'old': bd = g.f & (Y > 4) & (Z < -8.5-.0*X) & ~(np.hypot(X, Z+10.6) < 2.6); g.put(bd, '#efeae2', var=.06)
    return g
TAU_ = 2*math.pi
def torso_w():
    g = Grid((-11, -22, -30), (11, 10, 16)); X, Y = g.X, g.Y; Z = g.Z+26; g.put((np.abs(X/6.2)**3+np.abs(Y/5)**3+np.abs((Z-27)/2.6)**3 <= 1), SKW, var=.02); T = np.abs(X/7.2)**3+np.abs(Y/5.6)**3+np.abs((Z-33)/5.6)**3 <= 1; g.put(T, '#0c9c93', var=.05); g.put(T & (np.abs(Z-28.3) < .5), '#ffbf3a', .03); g.put(g.ell((0, 0, 13), (2.6, 2.6, 3)), SKW, var=.02); g.put(np.abs(X/3.4)**2+np.abs((Y-5)/2.2)**2+np.abs((Z-36.5)/2.6)**2 <= 1, SKW, var=.02)
    for i in range(24): t_ = i/23; g.put(g.ell((-6.5+13*t_, 5.6-1.8*abs(t_-.5), 11-1.5*math.sin(t_*pi)*2.2), (1.1,)*3), '#ffc23d', .04)
    R_ = np.hypot(X, Y*1.15); d = (Z-24)-(X+7)*.95; m = (R_ < 8.2) & (R_ > 6) & (Z > 24) & (Z < 39); g.put(m & (np.abs(d) < 2.6), '#d0144a', var=.08); g.put(m & (np.abs(d) < 3.2) & (np.abs(d) > 2.0), '#ffbf3a', .03)
    return g
def veil():
    g = Grid((-18, -9, -34), (18, 3, 2))
    for i in range(33): b = np.abs(g.X) < 9+i*.24; m = b & (np.abs(g.Y+i*.10+.8*np.sin(g.X*.8)) < 1.0) & (np.abs(g.Z+i*1.0) < .55); g.put(m, '#d0144a' if i < 29 else '#ffbf3a', 0 if i < 29 else .03); g.put(m & (np.abs(g.X) > 7.4+i*.24), '#ffbf3a', .03)
    return g
def skirt():
    g = Grid((-26, -26, -27), (26, 26, 1)); X, Y = g.X, g.Y; Z = g.Z+26; a = np.arctan2(Y, X); t = np.clip((26-Z)/26, 0, 1); r = 6.4+15.5*t**.85+.55*np.cos(a*22)*t; R_ = np.hypot(X, Y*1.08); sk = (R_ <= r) & (R_ > r-3.2) & (Z <= 26); g.put(sk, '#b80f45', var=.05); g.put(sk & (np.cos(a*22) > .35), '#dc1d58', var=.05); g.put(sk & (Z < 2.4), '#ffbf3a', .025); g.put(sk & (Z >= 3.4) & (Z < 5.4), '#0fa79b', var=.05); g.put(sk & (Z >= 6.4) & (Z < 7.3), '#ffbf3a', .025); g.put(sk & (np.abs((a*11/np.pi) % 1-.5) < .16) & ((np.abs(Z-11) < 1.2) | (np.abs(Z-17) < .9)), '#ffc84a', .03); return g
def torso_m():
    g = Grid((-13, -11, -7), (13, 12, 25)); X, Y = g.X, g.Y; Z = g.Z+16; t = np.clip((38-Z)/26, 0, 1); ks = (np.abs(X/(7.0+2.6*t))**3+np.abs(Y/(5.4+1.8*t))**3 <= 1) & (Z > 10) & (Z < 38); g.put(ks, '#fbf2df', var=.03); g.put(ks & (Z < 11.6), '#ffbf3a', .02); v = (np.abs(X/(7.9+2.0*t))**3+np.abs(Y/(6.2+1.5*t))**3 <= 1) & (Z > 17) & (Z < 38.5) & ~((Y > 0) & (np.abs(X) < 1.6+.14*(Z-17))); g.put(v, '#12805a', var=.06); g.put(v & (Z < 18.6), '#ffbf3a', .02); g.put(v & (np.abs(X % 5-2.2) < .7) & (np.abs(Z % 5-2.2) < .7), '#ffcf4a', .02); g.put(v & (Y > 0) & (np.abs(np.abs(X)-2.6-.14*(Z-17)) < .7), '#ffbf3a', .02)
    for z in (8, 12, 16): g.put(g.ell((0, 6.4, z), (.9, 1, .9)), '#ffc23d', .04)
    g.put((np.hypot(X/1.15, Y) < 8.4) & (np.hypot(X/1.15, Y) > 3) & (np.abs(Z-38.6+.10*Y) < 2.0), '#d11a45', var=.10); g.put(g.box((3, 6, 4), (7, 8.4, 21)), '#d11a45', var=.08)
    for a, b in ((5, 6), (8, 8.6)): g.put(g.box((3, 6, a), (7, 8.6, b)), '#ffcf4a', .02)
    g.put(g.ell((0, 0, 23), (2.8, 2.8, 3)), SKM, var=.02); return g
def limb(kind, w, q=1):
    """bones hang along -z from the joint"""
    g = Grid((-6, -6, -16), (6, 8, 4)); sk = SKW if w else SKM; sl = '#0c9c93' if w else '#fbf2df'
    if kind == 'up': g.put(g.cap((0, 0, 0), (0, 0, -9), 2.5, 2.1), sk, var=.02); g.put(g.cap((0, 0, 0), (0, 0, -5.5 if w else -9), 3.1, 2.8), sl, var=.05)
    if kind == 'fo':
        g.put(g.cap((0, 0, 0), (0, 0, -8), 2.1, 1.8), sk, var=.02)
        if w: [g.put(g.cap((0, 0, -5-i*1.2), (0, 0, -5.3-i*1.2), 2.7), ('#ffc23d', '#e0244e', '#ffc23d')[i], .03) for i in range(3)]
        else: g.put(g.cap((0, 0, 0), (0, 0, -5.6), 2.8, 2.7), sl, var=.04); g.put(g.cap((0, 0, -5.4), (0, 0, -6), 3.0), '#ffbf3a', .02)
        g.put(g.ell((0, 0, -10), (2.7, 1.9, 2.6)), sk, var=.02); [g.put(g.cap((j, 0, -11), (j*1.12, .5, -14.4+abs(j-.3)*.5), .8), sk, var=.03) for j in (-1.9, 0, 1.9)]; g.put(g.cap((-q*2, .5, -9.5), (-q*3.6, 1.5, -12), .95), sk, var=.03)
    if kind == 'th': g.put(g.cap((0, 0, 0), (0, 0, -8), 3.5, 3.1), '#f3e7cd', var=.03)
    if kind == 'sh': g.put(g.cap((0, 0, 0), (0, 0, -5.4), 3.1, 2.7), '#f3e7cd', var=.03); g.put(g.ell((0, 2, -6.6), (3.1, 5.0, 2.3)) & (g.Z > -8.5), '#8a2c1c', var=.08); g.put(g.ell((0, 6.2, -5.4), (1.4, 1.6, 1.4)), '#ffc23d', .03)
    return g
def wing(q):
    g = Grid((-2, -4, -34), (50, 4, 30)) if q > 0 else Grid((-50, -4, -34), (2, 4, 30)); R = random.Random(1)
    for row, (n, L, y, cols) in enumerate(((11, 46, 0, ('#0fb3a6', '#0a7f8c')), (9, 31, 1.4, ('#1f8fe0', '#1766b8')), (7, 18, 2.6, ('#ffbf3a', '#ff8a1e')))):
        for i in range(n):
            k = i/(n-1); a = 1.15-2.0*k; l = L*(.72+.28*math.sin(pi*(.15+.7*(1-k)))); d = A3((q*math.cos(a), 0, math.sin(a))); b = A3((q*(1+4*k*0), y, 4-8*k)); g.put(g.cap(b, b+d*l, 1.7, 2.6-row*.3), cols[i % 2], .02, var=.08); g.put(g.cap(b+d*(l-3), b+d*l, 2.4-row*.3), '#ffcf4a' if row < 2 else '#d0144a', .05)
    return g
# ------------------------------------------------------------------ the moving figure
def rotz(a): c, s = math.cos(a), math.sin(a); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
def eul(p=0, r=0, y=0): return np.array(Euler_((p, r, y)).to_matrix())
from mathutils import Euler as Euler_
def bone(d, hint):
    """axes for a limb lying along d (its -z), its front (+y) kept towards hint"""
    z = -nrm(d); y = A3(hint)-z*A3(hint).dot(z); y = nrm(y) if np.linalg.norm(y) > 1e-3 else nrm(np.cross(z, (1, .01, 0))); return np.stack([np.cross(y, z), y, z], 1)
def put(o, p, R=None, s=None):
    o.location = tuple(float(v) for v in p)
    if R is not None: o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Matrix(np.asarray(R).tolist()).to_quaternion()
    if s is not None: o.scale = (s,)*3 if np.isscalar(s) else tuple(s)
_mesh = {}
def cached(key, fn, u, m=None):
    if key not in _mesh: o = fn().obj(u, m=m); _mesh[key] = o.data; bpy.data.objects.remove(o)
    return _mesh[key]
def hide(r, h):
    h = bool(h)
    for o in (r, *r.children_recursive):
        if o.hide_render != h: o.hide_render = h
class Fig:
    U = .02
    def __init__(s, w, kind='', sc=1., m=None):
        s.w, s.kind, s.sc, s.m = w, kind, sc, m; u = s.U; t = (w, m.name if m else ''); r = s.r = empty(); s.S = A3((7.4 if w else 8.2, 0, 35.5)); s.hz = 26 if w else 16; mk = lambda k, f: inst(cached((k, *t), f, u, m), r)
        s.to = mk('torso', torso_w if w else torso_m); s.sk = mk('skirt', skirt) if w else None; s.ve = mk('veil', veil) if w else None; s.hd = inst(cached(('head', w, kind, ('open', 'flat', 'smile', 0, 0), t[1]), lambda: head(w, kind=kind), u, m), r)
        s.ua = [mk('up', lambda: limb('up', w)) for _ in range(2)]; s.fa = [mk('fo%d' % q, lambda q=q: limb('fo', w, q)) for q in (-1, 1)]; s.th = [] if w else [mk('th', lambda: limb('th', w)) for _ in range(2)]; s.sh = [] if w else [mk('sh', lambda: limb('sh', w)) for _ in range(2)]; s.wg = None; s.hand = [None, None]; s.off = None
    def wings(s): s.wg = [inst(cached(('wing%d' % q,), lambda q=q: wing(q), s.U), s.r) for q in (-1, 1)]
    def show(s, on): 
        if s.off != (not on): hide(s.r, not on); s.off = not on
    def world(s, p): return A3(s.r.location)+s.Rr @ (A3(p)*s.U*s.sc)
    def pose(s, x=0, y=0, z=0, yaw=0, pitch=0, roll=0, L=None, R=None, lean=0, tilt=0, twist=0, hy=0, hp=0, hr=0, face=('open', 'flat', 'smile', 0, 0), walk=0, stride=1., kneel=0, sit=0, sway=(0, 0), bob=0, sq=1., wing=None, veil=0, T=0, legs=None):
        """L / R = hand targets in cells (own space). walk = phase in cycles; veil = 0 hanging .. 1 streaming back"""
        u = s.U; s.show(True); sc = s.sc; s.Rr = eul(pitch, roll, yaw); put(s.r, (x, y, z), s.Rr, (sc*(2-sq)**.5, sc*(2-sq)**.5, sc*sq)); W = 2*pi*walk; st = min(1, stride); dz = -8.2*kneel-7.6*sit*(0 if s.w else 1)+bob+(abs(math.sin(W))*1.8*st if walk else 0)-(9*sit+9*kneel if s.w else 0); hz = s.hz; br = .25*math.sin(T*2.2+hz)
        Rt = rotz(twist+(.10*math.sin(W)*st if walk else 0)) @ eul(-lean, tilt); piv = A3((0, 0, hz+dz)); put(s.to, piv*u, Rt); tp = lambda p: piv+Rt @ (A3(p)-A3((0, 0, hz)))
        if s.w: k = 1-.35*sit-.35*kneel; put(s.sk, piv*u, eul(sway[1]-.25*lean+(.05*math.sin(W*2)*st if walk else 0), sway[0]+(.09*math.sin(W)*st if walk else 0)), (1+.12*(sit+kneel), 1+.12*(sit+kneel), k)); put(s.ve, tp((0, -10.5, 50))*u, Rt @ eul(-.10-1.25*veil+.05*math.sin(T*3)*(1+2*veil), .04*math.sin(T*2.3)))
        hc = tp((0, .5, 41)); Rh = Rt @ rotz(hy) @ eul(hp, hr); s.Rh = Rh; s.hc = hc+Rh @ A3((0, 0, 13.4)); put(s.hd, (hc+Rh @ A3((0, 0, 13.4+br*.3)))*u, Rh); key = ('head', s.w, s.kind, tuple(face), s.m.name if s.m else ''); me = cached(key, lambda: head(s.w, face, s.kind), u, s.m)
        if s.hd.data is not me: s.hd.data = me
        for i, q in enumerate((-1, 1)):
            S0 = tp(s.S*A3((q, 1, 1))); h = (L, R)[i]; swg = math.sin(W+(0 if q < 0 else pi))*st if walk else 0
            h = tp((q*(12.5 if s.w else 11.5), 1.5+13*swg, 19.5+(4*abs(swg)))) if h is None else A3(h); v = h-S0; a, b = 9., 11.5; D = min(np.linalg.norm(v), (a+b)*.995); D = max(D, 4.); d = nrm(v); k = (a*a-b*b+D*D)/(2*D); hh = math.sqrt(max(.01, a*a-k*k)); pl = Rt @ A3((q*.75, -.55, -.60)); pl = nrm(pl-d*pl.dot(d)); E = S0+d*k+pl*hh; H = S0+d*D; put(s.ua[i], S0*u, bone(E-S0, Rt @ A3((0, 1, .2)))); put(s.fa[i], E*u, bone(H-E, nrm(np.cross(d, pl))*q*.0+Rt @ A3((-q*.3, .6, 1)))); s.hand[i] = E+nrm(H-E)*12.5
        if not s.w:
            for i, q in enumerate((-1, 1)):
                J = A3((q*3.7, 0, 16+dz)); ph = W+(pi if q > 0 else 0)
                if legs is not None: a1, a2 = legs[i]
                elif sit: a1, a2 = 1.45*sit, .05
                elif kneel: a1, a2 = ((1.45*kneel, -.05) if q < 0 else (-.10, -1.5*kneel))
                elif walk: a1 = .85*math.sin(ph)*st+.15; a2 = a1-(.15+1.25*max(0, math.cos(ph)))*st
                else: a1 = a2 = 0
                d1 = A3((0, math.sin(a1), -math.cos(a1))); d2 = A3((0, math.sin(a2), -math.cos(a2))); put(s.th[i], J*u, bone(d1, (0, math.cos(a1), math.sin(a1)+.001))); put(s.sh[i], (J+d1*8)*u, bone(d2, (0, math.cos(a2), math.sin(a2)+.001)))
        if s.wg:
            on = wing is not None and wing[0] > .02
            for q, o in zip((-1, 1), s.wg):
                o.hide_render = not on
                if on: put(o, tp((q*3, -7, 33))*u, Rt @ rotz(-q*(.35+.55*wing[1])) @ eul(0, -q*(.30*wing[1])), wing[0]*.95)
    def face_at(s, p): return s.world(s.hc+s.Rh @ A3(p))
    def loc(s, p, x, y, z, yaw):
        """world point -> the figure's own cells (for reaching)"""
        return (rotz(yaw).T @ (A3(p)-A3((x, y, z))))/(s.U*s.sc)
    def at(s, i): return s.world(s.hand[i])
def heart(r=9, glow=.10):
    g = Grid((-13, -6, -13), (13, 6, 13)); x, y, z = g.X/r, g.Y/r*1.7, g.Z/r+.12; f = (x*x+1.35*y*y+z*z-1)**3-x*x*z**3-.1125*y*y*z**3; g.put(f <= 0, '#ff0f38', glow, var=.12); return g
