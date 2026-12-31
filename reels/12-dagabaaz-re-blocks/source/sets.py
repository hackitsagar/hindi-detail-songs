"""worlds of the reel, all block-built. Camera stands at +y looking to -y, so picture-right is -x."""
from vox import *
def S(a, b, x): x = max(0., min(1., (x-a)/(b-a))); return x*x*(3-2*x)
def L_(a, b, t): return A3(a)*(1-t)+A3(b)*t
def pop(a, d, x): u = max(0, min(1, (x-a)/d))-1; return max(.001, 1+2.7*u**3+1.7*u*u)
def cube_t(sx, sy, sz, c=(0, 0, 0)): V = np.array([[(-1, -1, -1), (-1, 1, -1), (1, 1, -1), (1, -1, -1)], [(-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1)], [(-1, -1, -1), (1, -1, -1), (1, -1, 1), (-1, -1, 1)], [(1, 1, -1), (-1, 1, -1), (-1, 1, 1), (1, 1, 1)], [(1, -1, -1), (1, 1, -1), (1, 1, 1), (1, -1, 1)], [(-1, 1, -1), (-1, -1, -1), (-1, -1, 1), (-1, 1, 1)]], float).reshape(-1, 3); return V*(sx/2, sy/2, sz/2)+A3(c)
def tmpl(parts): return np.concatenate([p[0] for p in parts]), np.concatenate([np.tile((*(C(p[1])*(p[3] if len(p) > 3 else 1)), p[2]), (len(p[0]), 1)) for p in parts])
def rot2(d, a): c, s = math.cos(a), math.sin(a); return d @ np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]]).T
ENV = lambda: tmpl([(cube_t(1.5, 1.0, .07), '#fff1d6', .015), (rot2(cube_t(.86, .035, .02), .56)+(-.37, .25, .04), '#c99f66', 0), (rot2(cube_t(.86, .035, .02), -.56)+(.37, .25, .04), '#c99f66', 0), (cube_t(.24, .24, .06, (0, .03, .05)), '#e01642', .06), (cube_t(.5, .03, .02, (-.4, -.3, .04)), '#9a86a8', 0), (cube_t(.3, .03, .02, (-.5, -.38, .04)), '#9a86a8', 0)])
def rots(a, b, c):
    ca, sa, cb, sb, cc, sc = np.cos(a), np.sin(a), np.cos(b), np.sin(b), np.cos(c), np.sin(c); return np.stack([np.stack([cc*cb, cc*sb*sa-sc*ca, cc*sb*ca+sc*sa], -1), np.stack([sc*cb, sc*sb*sa+cc*ca, sc*sb*ca-cc*sa], -1), np.stack([-sb, cb*sa, cb*ca], -1)], -2)
class Swarm:
    """many small copies in one mesh, moved every frame"""
    def __init__(s, t, N, tint=.08, seed=0):
        V, K = t; s.V, s.N = V.astype(np.float32), N; n = len(V)*N; me = bpy.data.meshes.new('sw'); me.vertices.add(n); me.loops.add(n); me.loops.foreach_set('vertex_index', np.arange(n, dtype=np.int32)); me.polygons.add(n//4); me.polygons.foreach_set('loop_start', np.arange(0, n, 4, dtype=np.int32)); me.polygons.foreach_set('loop_total', np.full(n//4, 4, np.int32)); a = me.color_attributes.new('Col', 'FLOAT_COLOR', 'CORNER'); r = np.random.default_rng(seed); k = np.tile(K, (N, 1, 1)); k[..., :3] *= 1+tint*r.uniform(-1, 1, (N, 1, 1)); a.data.foreach_set('color', k.astype(np.float32).ravel()); me.materials.append(vmat()); me.update(calc_edges=True); s.me = me; s.o = inst(me); s.R = np.random.default_rng(seed+1); s.rnd = s.R.random((N, 8))
    def set(s, P, R, k): k = np.broadcast_to(np.asarray(k, np.float32), (s.N,)); X = np.einsum('nij,vj->nvi', np.asarray(R, np.float32), s.V)*k[:, None, None]+np.asarray(P, np.float32)[:, None]; s.me.vertices.foreach_set('co', X.ravel()); s.me.update()
SKY = dict(night=['#2a1050', '#3a1560', '#8a2a78', '#4a2182', '#1b1a62', '#070a2e'], void=['#0a0a30', '#0d0d3a', '#2a1a66', '#1a1550', '#0d0e3c', '#05061c'], dawn=['#ffb45e', '#d8307e', '#a030b0', '#6a2cc0', '#3a2ab0', '#2020a0'], rain=['#22306c', '#101c48', '#2c3c88', '#1c2a6a', '#101a4c', '#060b26'], fair=['#5c2268', '#5a1858', '#c0407a', '#6a2a8a', '#26206c', '#0a0c34'], river=['#34388c', '#1c2a66', '#6a4aa0', '#36348c', '#16205c', '#070c2c'])
class World:
    def __init__(s): s.cam, s.bg, s.cr = reset([(p, '#000000') for p in (0, .49, .53, .58, .70, 1)], dict(col='#1a1450', start=30, end=90, amt=.3), .6); s.sets = {}; s.now = None; s.key = light('AREA', (0, 0, 0), 1, '#ffd9b0', 1.4); s.rimb = light('AREA', (0, 0, 0), 1, '#5f7bff', 1.4); s.rimp = light('AREA', (0, 0, 0), 1, '#ff4f9a', 1.2)
    def sky(s, a, b=None, t=0, k=.6):
        for e, x, y in zip(s.cr.elements, SKY[a], SKY[b or a]): e.color = (*(C(x)*(1-t)+C(y)*t), 1)
        s.bg.inputs[1].default_value = k
    def lights(s, F, d=1., k=(105, 62, 50), yaw=0.):
        """soft key and two rims that travel with the actors"""
        F = A3(F); Rz = rotz(yaw)
        for o, p, e in zip((s.key, s.rimb, s.rimp), ((-1.2, 4.2, 1.9), (3.4, .2, 1.9), (-3.2, -1.0, 1.7)), k): v = Rz @ A3(p)*d; o.location = tuple(F+v); o.rotation_euler = Vector(-v).to_track_quat('-Z', 'Y').to_euler(); o.data.energy = e*d*d; o.data.size = 1.4*d
    def add(s, name, fn): o0 = set(bpy.data.objects); r = fn(); s.sets[name] = (r, [o for o in bpy.data.objects if o not in o0]); [setattr(o, 'hide_render', True) for o in s.sets[name][1]]
    def go(s, name):
        if name != s.now:
            if s.now: [setattr(o, 'hide_render', True) for o in s.sets[s.now][1]]
            [setattr(o, 'hide_render', False) for o in s.sets[name][1]]; s.now = name; return True
        return False
def moon(loc, r=56, u=.09):
    g = Grid((-60, -1, -60), (60, 1, 60)); rr = np.hypot(g.X, g.Z); g.put(rr < r, '#ffdf9e', .15, var=.03); g.put((np.sin(g.X*.13+2)+np.sin(g.Z*.11+g.X*.05)+np.sin(g.X*.07-g.Z*.09) > 1.2) & (rr < r), '#f0bf78', .11); return g.obj(u, None, loc)
def stars(n, box_, seed=3, s=(.03, .06), col='#fff2d0'):
    sw = Swarm(tmpl([(cube_t(1, 1, 1), col, .7)]), n, seed=seed); r = sw.rnd; P = A3(box_[0])+(A3(box_[1])-A3(box_[0]))*r[:, :3]; sw.set(P, rots(r[:, 3]*6, r[:, 4]*6, r[:, 5]*6), s[0]+(s[1]-s[0])*r[:, 6]**2); return sw
def dome(g, cx, cy, z0, r, col='#f7e6d4', rib='#ffbf3a'):
    X, Y, Z = g.X-cx, g.Y-cy, g.Z-z0; t = Z/(r*1.35); pr = np.where((t < 0) | (t > 1.02), -1, r*np.where(t < .35, 1+.12*np.sin(np.clip(t/.35, 0, 1)*pi), np.sqrt(np.clip(1-np.clip((t-.35)/.68, 0, 2)**1.7, 0, 1)))); R_ = np.hypot(X, Y); g.put(R_ <= pr, col, var=.05); g.put((R_ <= pr) & (np.cos(np.arctan2(Y, X)*8) > .75), rib, .015); g.put((R_ < 1) & (Z > 0) & (Z < r*1.35+max(3, r*.5)), '#ffc23d', .06)
WALLS = [('#f0987a', '#0fa79b', '#ffcf6a'), ('#ffb35a', '#c2255c', '#fff0d0'), ('#e86a8a', '#ffbf3a', '#fff0d0'), ('#48b0a8', '#ff8a3a', '#ffe0a0'), ('#8a6ad0', '#ffbf3a', '#ffd9f0'), ('#f5d9b0', '#d0144a', '#ffbf3a')]
def building(seed, u=.09):
    R = random.Random(seed); a, b, c = WALLS[seed % 6]; w = R.choice((9, 11, 13)); h = R.choice((38, 48, 58, 68)); g = Grid((-w-3, -w-3, 0), (w+3, w+3, h+34)); X, Y, Z = g.X, g.Y, g.Z; m = (np.abs(X) <= w) & (np.abs(Y) <= w) & (Z < h); g.put(m, a, var=.07); fh = 12
    for f in range(h//fh+1): g.put((np.abs(X) <= w+1) & (np.abs(Y) <= w+1) & (np.abs(Z-f*fh) < 1) & (Z < h), c, .006)
    for A, B, in ((X, Y), (Y, X)):
        z = (Z-1) % fh; n = 8 if w != 13 else 9; x = (A+n/2) % n-n/2; ar = (np.abs(x) <= 2.2) & (z > 1.5) & (z < 9-np.abs(x)*.9) & (np.abs(A) < w-1.5) & (Z < h-1); fr = (np.abs(x) <= 3.2) & (z > .8) & (z < 10.6-np.abs(x)*.9) & (np.abs(A) < w-.5) & (Z < h-1); sf = np.abs(np.abs(B)-w) < .6; g.put(sf & fr, b, var=.06); lit = (np.sin(np.floor((A+n/2)/n)*12.9+np.floor(Z/fh)*78.2+seed) > -.25); g.put(sf & ar & lit, '#ffa52e', .14); g.put(sf & ar & ~lit, '#2a1c5a')
    for q in (-1, 1): jz = fh*(1+(seed % 2)); g.put((np.abs(X) < 4.6) & (np.abs(q*Y-w-1.5) < 1.6) & (Z > jz) & (Z < jz+3), c, .01); g.put((np.abs(X) < 5.2) & (np.abs(q*Y-w-1.5) < 2) & (np.abs(Z-jz-11) < 1), b)
    g.put((np.abs(X) <= w+1) & (np.abs(Y) <= w+1) & (Z >= h) & (Z < h+3) & ((np.abs(X) > w-1) | (np.abs(Y) > w-1)) & (((X+Y) % 4 < 2.5) | (Z < h+1.5)), c, .01); g.put((np.abs(X) <= w) & (np.abs(Y) <= w) & (np.abs(Z-h) < 1), a)
    if seed % 3: dome(g, 0, 0, h, w*.72, c if seed % 2 else '#f7e6d4')
    else: [dome(g, q*(w-3), p*(w-3), h, 3.5) for q in (-1, 1) for p in (-1, 1)]
    return g.obj(u)
def tiles(n, u, c1='#f4e3cf', c2='#1f8f92', ln='#ffbf3a', p=14, disc=True, z=2):
    g = Grid((-n, -n, -z), (n, n, 0)); X, Y = g.X, g.Y; m = (np.hypot(X, Y) < n) if disc else np.ones_like(g.f); g.put(m, c1, var=.05); g.put(m & ((np.floor((X+Y)/p)+np.floor((X-Y)/p)) % 2 == 0), c2, var=.08); g.put(m & ((np.abs((X+Y) % p) < 1) | (np.abs((X-Y) % p) < 1)), ln, .01); return g
def diya_g():
    g = Grid((-6, -6, 0), (6, 6, 14)); R_ = np.hypot(g.X, g.Y); g.put((R_ < 3+g.Z*.8) & (g.Z < 4), '#c4562a', var=.1); g.put((R_ < 1.9*np.sqrt(np.clip(1-(g.Z-4)/9, 0, 1))) & (g.Z >= 4), '#ff8a1c', .55); return g
def lantern_g():
    g = Grid((-8, -8, -14), (8, 8, 40)); X, Y, Z = g.X, g.Y, g.Z; m = (np.maximum(np.abs(X), np.abs(Y)) <= 6-.35*np.abs(Z)) & (np.abs(Z) < 9); g.put(m, '#ff8a1e', .24); g.put(m & ((np.abs(np.abs(Z)-8) < 1) | (np.abs(np.abs(X)-np.abs(Y)) < 1)), '#8a4a14'); g.put((np.hypot(X, Y) < .7) & (Z > 8), '#ffc23d'); return g
class O: pass
# ---------------------------------------------------------------- A  letter, pop-up city, tower, steps of words
TOW = (0, -6.5); TH = 14.4
def seal_g(half=0):
    g = Grid((-26, -26, -4), (26, 26, 12)); X, Y, Z = g.X, -g.Y, g.Z; a = np.arctan2(Y, X); R_ = np.hypot(X, Y); g.put((R_ < 23+1.6*np.sin(a*9+1)+.9*np.sin(a*5)) & (Z < 2), '#a00c2e', var=.05); g.put((np.abs(R_-19.5) < 1.0) & (Z < 3), '#d2173f', var=.05); x, y = X/14, Y/14+.08; f = (x*x+y*y-1)**3-x*x*y**3; ht = 7.5*np.clip(-f, 0, 1)**.4; g.put((f <= 0) & (Z < 2+ht), '#ff0f38', .018, var=.10)
    if half: zz = 2.6*np.sign(np.sin(Y*.55)); g.cut((X-zz)*half < 0)
    return g
def set_A():
    s = O(); g = Grid((-90, -80, -1), (90, 80, 0)); X, Y = g.X, g.Y; g.put(g.f | True, '#f6e2bd', var=.035); g.put((np.abs(np.abs(X)-Y*1.25) < 1.1) & (Y > 0), '#c9a26a'); s.paper = g.obj(.2, None, (0, 0, -.12))
    g = Grid((-75, 0, 0), (75, 62, 1)); g.put(np.abs(g.X) < 1.24*(60-g.Y)*1.0, '#fbeacb', var=.03); g.put((np.abs(np.abs(g.X)-1.24*(60-g.Y)) < 1.8) & g.f, '#d9b276'); s.flap = g.obj(.2, None, (0, -11.7, .02)); s.seal = [seal_g(h).obj(.055, None, (0, 0, .3)) for h in (0, -1, 1)]
    s.floor = tiles(92, .1).obj(.1, None, (0, -1.2, 0)); s.b = []; R = random.Random(5); me = [building(i) for i in range(8)]
    for o in me: o.hide_viewport = False
    k = 0
    for ring, n, off_ in ((6.4, 9, .35), (9.6, 15, .1), (13.2, 20, .2)):
        for i in range(n):
            a = 2*pi*i/n+off_; x, y = ring*math.cos(a)*.98, ring*math.sin(a)-1.2
            if abs(x) < 2.9 or (math.hypot(x-TOW[0], y-TOW[1]) < 2.6) or (ring < 7 and x > 0 and -6 < y < 3.6): continue
            o = inst(me[k % 8].data, None, (x, y, 0), (0, 0, round(a/(pi/2))*pi/2+R.uniform(-.1, .1))); s.b.append((o, ring, R.uniform(.8, 1.15))); k += 1
    [bpy.data.objects.remove(o) for o in me]
    n = 180; g = Grid((-19, -19, 0), (19, 19, n)); X, Y, Z = g.X, g.Y, g.Z; a = np.arctan2(Y, X); R_ = np.maximum(np.maximum(np.abs(X), np.abs(Y)), .72*(np.abs(X)+np.abs(Y))); r = 14-4.5*Z/n; m = R_ <= r; g.put(m, '#f3a07c', var=.06); z = Z % 24; g.put((R_ <= r+3.4-(z % 24)*1.0) & (z < 3), '#ffcf6a', .015); g.put(m & (z > 20) & (R_ > r-1), '#c2255c', var=.06)
    for A, B in ((X, Y), (Y, X)): sf = (np.abs(B) > r-1.2) & m; g.put(sf & (np.abs(A) < 5) & (z > 4) & (z < 20.5-np.abs(A)*.9), '#0fa79b'); g.put(sf & (np.abs(A) < 3.4) & (z > 5) & (z < 18.5-np.abs(A)*.9), '#ffa632', .22)
    g.put((R_ <= 15) & (Z > n-6), '#ffcf6a', .015); g.put((R_ <= 13) & (Z > n-1), '#c2255c'); s.tow = g.obj(.08, None, (*TOW, 0)); s.moon = moon((2.2, 26, 21), u=.10); s.moon2 = moon((-3.4, -34, 19), u=.12); s.st = stars(320, ((-34, -34, 3), (34, 34, 46)), s=(.05, .13)); r = s.st.rnd; a = r[:, 0]*2*pi; ph = np.arcsin(r[:, 1]*.96+.02); s.st.set(np.stack([np.cos(a)*np.cos(ph), np.sin(a)*np.cos(ph), np.sin(ph)], -1)*36+A3((0, -1, 0)), rots(a, a, a), .05+.09*r[:, 2]**2)
    s.NS = 46; s.steps = Swarm(tmpl([(cube_t(1.5, 1.0, .10), '#ffcf78', .07), (rot2(cube_t(.86, .05, .03), .56)+(-.37, .25, .06), '#e8892a', .05), (rot2(cube_t(.86, .05, .03), -.56)+(.37, .25, .06), '#e8892a', .05), (cube_t(.24, .24, .08, (0, .03, .06)), '#ff2450', .15)]), s.NS); s.l = [light('POINT', (0, .3, 1.2), 60, '#ff9a45', .3), light('AREA', (0, 0, 10), 260, '#8a7bff', 9), light('POINT', (TOW[0]+1.3, TOW[1]-1.4, TH+1.8), 40, '#ffb45a', .4)]
    s.lan = [inst(cached(('lan',), lantern_g, .022), None, p) for p in ((2.3, -1.8, 1.7), (-2.3, -1.8, 1.7))]; return s
def step_pos(i, NS=46):
    """a stair of words sweeping out from the plaza and up to the tower top"""
    k = i/(NS-1); return np.stack([.55*(1-k)+4.3*np.sin(k*pi)**.9, -5.35*(k*.55+.45*k*k*(3-2*k)), .05+(TH-.25)*k], -1)
# ---------------------------------------------------------------- B  chase lane
def leaf_g(q):
    g = Grid((-32, -2, 0), (0, 3, 84)) if q > 0 else Grid((0, -2, 0), (32, 3, 84)); X, Y, Z = g.X+32 if q > 0 else 32-g.X, g.Y, g.Z; g.put(Y <= 0, '#0c7f86', var=.07); g.put((Y <= 1) & ((X < 2.5) | (X > 29.5) | ((Z % 28) < 3) | (Z > 81)), '#ffbf3a', .012); x, z = (X-1.5) % 10-5, (Z-3) % 9.33-4.6; g.put((Y <= 2) & (np.hypot(x, z) < 1.8) & (Z < 81) & (X < 29), '#ffcf4a', .02); g.put((Y <= 1) & (np.abs(np.abs(x)+np.abs(z)-4) < .8), '#d0144a', var=.06); g.put((np.abs(np.hypot(X-3.5, Z-34)-3) < 1) & (Y > 0), '#ffe08a', .04); return g
def set_B():
    s = O(); g = Grid((-34, 0, -2), (34, 47, 0)); X, Y = g.X, g.Y; g.put(g.f | True, '#7a4a78', var=.10); br = ((Y+np.floor(X/12)*3) % 6 < 1) | (X % 12 < 1); g.put(br, '#4a2a5a'); g.put(np.abs(np.abs(X)-20) < 1.5, '#ffbf3a', .02); g.put((np.abs(X) < 9) & ((np.abs(X)+np.abs((Y % 16)-8)) < 6), '#d0144a', var=.08); me = g.obj(.1); s.fl = [inst(me.data, None, (0, i*4.8-12, 0)) for i in range(12)]; bpy.data.objects.remove(me); bs = [building(i+20, .075) for i in range(6)]
    s.w = [(inst(bs[(i*2+(q > 0)) % 6].data, None, (0, 0, 0)), q, i) for i in range(16) for q in (-1, 1)]; s.far = [inst(bs[(i+3) % 6].data, None, (q*(4.6+.4*(i % 2)), i*2.2-10, 0), (0, 0, 0), 1.25) for i in range(24) for q in (-1, 1)]; [bpy.data.objects.remove(o) for o in bs]
    s.lan = [inst(cached(('lan',), lantern_g, .022), None, (((-1)**i)*1.25, i*2.4-6+1.2, 2.5)) for i in range(16)]; s.leaf = [inst(cached(('leaf%d' % q,), lambda q=q: leaf_g(q), .05)) for q in (-1, 1)]; s.l = light('AREA', (0, 0, 4), 90, '#ff9a55', 2); s.st = stars(120, ((-12, -30, 5), (12, -22, 24)), 8); s.moon = moon((2.4, -28, 12), u=.06); return s
def lane_y(i): return i*2.4-6
# ---------------------------------------------------------------- C  the door and the flood
def set_C():
    s = O(); s.fl = tiles(80, .1, '#e8c8a8', '#7a3a78', '#ffbf3a', 12).obj(.1, None, (0, 1, 0)); W_ = 72; g = Grid((-W_, -5, 0), (W_, 5, 150)); X, Y, Z = g.X, g.Y, g.Z; g.put(np.abs(Y) <= 4, '#e8607c', var=.06); fl = (np.hypot((X % 14)-7, (Z % 14)-7) < 2.4); g.put(fl & (np.abs(Y) <= 4.6), '#ffbf3a', .012); hw = 32; op = (np.abs(X) <= hw) & (Z < 86+18*np.sqrt(np.clip(1-(X/hw)**2, 0, 1))-3*np.abs(np.sin(X*.2))); rim = (np.abs(X) <= hw+6) & (Z < 94+18*np.sqrt(np.clip(1-(X/(hw+6))**2, 0, 1))); g.put(rim & (np.abs(Y) <= 5), '#fff0d0', .01); g.put(rim & (np.abs(Y) <= 5) & (np.abs(X) > hw+2) & (Z % 8 < 3), '#0fa79b'); g.cut(op); g.put((Z > 128) & (Z < 132), '#ffcf6a', .015); g.put((Z >= 132) & (Z < 142) & (np.abs((np.abs((X % 10)-5)+np.abs(Z-137))-3) < 1.2), '#0fa79b'); s.wall = g.obj(.05, None, (0, -4, 0))
    s.leaf = [inst(cached(('leaf%d' % q,), lambda q=q: leaf_g(q), .05), None, (q*1.6, -3.8, 0)) for q in (-1, 1)]; bs = [building(i+40, .08) for i in range(3)]; s.b = [inst(bs[i % 3].data, None, p, (0, 0, 0), 1.2) for i, p in enumerate(((5.6, -5, 0), (-5.6, -5, 0), (4.8, -1.4, 0), (-4.8, -1.4, 0), (4.9, 1.6, 0), (-4.9, 1.6, 0)))]; [bpy.data.objects.remove(o) for o in bs]
    s.env = Swarm(ENV(), 1500, seed=4); s.l = [light('POINT', (0, -5.4, 2.4), 420, '#ffb050', .8), light('POINT', (1.9, -3.0, 3.2), 40, '#ff9a45', .3), light('POINT', (-1.9, -3.0, 3.2), 40, '#ff9a45', .3)]; s.lan = [inst(cached(('lan',), lantern_g, .022), None, (q*2.15, -3.4, 3.0)) for q in (-1, 1)]; s.st = stars(120, ((-14, -20, 7), (14, -16, 24)), 9); return s
# ---------------------------------------------------------------- D/E  his life on a tray, then flowers
def set_D():
    s = O(); s.fl = tiles(70, .12, '#241a5c', '#1a1348', '#6a4ab0', 12).obj(.12); s.st = stars(260, ((-9, -9, .4), (9, -5, 13)), 11, (.02, .05)); t = s.tray = empty(); u = .0085; g = Grid((-58, -58, -7), (58, 58, 0)); R_ = np.hypot(g.X, g.Y); g.put((R_ < 56+g.Z*1.2) & (R_ > 0), '#c98a24', .004, var=.06); g.put((R_ < 51) & (g.Z > -1), '#d0144a', var=.05); g.put((np.abs(R_-53.5) < 2.6) & (g.Z > -2), '#ffcf4a', .02); g.obj(u, t); s.d = []; un = .0085
    def dio(i, fn): a = i*pi/2; e = empty((-math.sin(a)*.27, math.cos(a)*.27, .004), (0, 0, a), 1, t); fn(e); s.d.append(e)
    def base(e, col): g = Grid((-21, -20, 0), (21, 20, 1)); g.put((np.abs(g.X/21)**4+np.abs(g.Y/20)**4 <= 1), col, var=.10); g.obj(un, e)
    def fig(e, w, kind, sc, x, y, yaw, **k): f = Fig(w, kind, sc); f.pose(x, y, k.pop('z', .012), yaw, **k); f.r.parent = e; return f
    def home(e):
        base(e, '#6fae4a'); g = Grid((-18, -14, 0), (18, 14, 40)); X, Y, Z = g.X, g.Y, g.Z; g.put((np.abs(X) < 15) & (np.abs(Y) < 10) & (Z < 18), '#fff0dc', var=.05); rf = (np.abs(X) < 18-(Z-17)*.35) & (np.abs(Y) < 14-(Z-17)*1.0) & (Z >= 17); g.put(rf, '#e2571f', var=.10); g.put(rf & (Z % 3 < 1), '#b23c12', var=.1); f = np.abs(Y-10) < 1.4; g.put(f & (np.abs(X) < 3.2) & (Z < 12), '#0c7f86'); g.put(f & (np.abs(np.abs(X)-9.5) < 2.4) & (np.abs(Z-9) < 2.8), '#ffae3a', .22); g.obj(un, e, (0, -.085, .008)); fig(e, True, '', .092, .06, .095, .25, face=('happy', 'flat', 'smile', 0, 0), R=(7, 12, 27)); fig(e, False, 'kid', .062, -.055, .105, -.3, face=('open', 'up', 'laugh', 0, 0), L=(-14, 6, 46), R=(14, 6, 46))
    def school(e):
        base(e, '#d9a860'); g = Grid((-19, -12, 0), (19, 12, 52)); X, Y, Z = g.X, g.Y, g.Z; g.put((np.abs(X) < 18) & (np.abs(Y) < 8) & (Z < 20), '#ffc23d', var=.05); g.put((np.abs(X) < 6) & (np.abs(Y) < 9) & (Z < 27), '#ffd76a', var=.05); g.put((np.abs(X) < 19) & (np.abs(Y) < 9) & (np.abs(Z-20) < 1.2), '#c2255c'); g.put((np.abs(X) < 7) & (np.abs(Y) < 10) & (np.abs(Z-27) < 1.2), '#c2255c'); f = np.abs(Y-8) < 1.6; g.put(f & (np.abs(X) < 3) & (Z < 11), '#7a3a1c'); g.put(f & (np.abs((np.abs(X)-12)) < 3.6) & (np.abs(Z-10) < 3), '#8fe0ff', .10); g.put((np.hypot(X, Z-22) < 3) & (np.abs(Y-9) < 1.4), '#fff6e0', .05); g.put((np.abs(X) < 1) & (np.abs(Y) < 1) & (Z >= 27), '#dddddd'); [g.put((X > 0) & (X < 11) & (np.abs(Y) < .8) & (np.abs(Z-z) < 1.2), c) for z, c in ((49, '#ff8a1e'), (46.6, '#ffffff'), (44.2, '#12905a'))]; g.obj(un, e, (0, -.085, .008))
        f = fig(e, False, 'kid', .070, .045, .10, .15, face=('open', 'up', 'grin', 0, 0), walk=.18); g = Grid((-7, -4, -8), (7, 4, 8)); g.put(g.f | True, '#2f6fe0'); g.put(g.box((-7, -4, 0), (7, -4, 1)), '#ffcf4a'); fig(e, False, 'kid', .062, -.06, .115, -.2, face=('happy', 'flat', 'laugh', 0, 0), R=(12, 4, 48)); g.obj(.02*.07, e, (.045, .083, .045))
    def wed(e):
        base(e, '#c2255c'); g = Grid((-20, -16, 0), (20, 16, 50)); X, Y, Z = g.X, g.Y, g.Z; pl = (np.hypot(np.abs(X)-16, np.abs(Y)-12) < 1.8) & (Z < 34); g.put(pl, '#ffbf3a', .02); g.put(pl & (Z % 6 < 3), '#d0144a'); g.put((np.abs(X) < 19) & (np.abs(Y) < 15) & (np.abs(Z-34) < 1.4), '#ffcf4a', .02); dome(g, 0, 0, 35, 10, '#d0144a', '#ffcf4a'); dr = (np.abs(Y-14) < 1.2) & (np.abs(X) < 17) & (Z < 33) & (Z > 32-7*np.abs(np.sin(X*.19))**.5+0*X); g.put(dr & (Z < 33), '#ff9a1e', .04, var=.15); g.obj(un, e, (0, -.05, .008)); fig(e, True, '', .092, -.05, .045, -.45, face=('shut', 'flat', 'smile', 0, 0), L=(-3, 11, 33), R=(3, 11, 33)); fig(e, False, '', .092, .05, .045, .45, face=('happy', 'up', 'grin', 0, 0), L=(-3, 13, 33), R=(3, 13, 33)); inst(cached(('diya',), diya_g, .018), e, (0, .125, .008), (0, 0, 0), .28)
    def old(e):
        base(e, '#8a7ac8'); g = Grid((-20, -14, 0), (20, 14, 56)); X, Y, Z = g.X, g.Y, g.Z; g.put(g.cap((0, -4, 0), (1, -4, 30), 3.4, 2.2), '#6a3a22', var=.12); R = np.random.default_rng(2)
        for i in range(26): p = R.normal(0, 1, 3); p = p/np.linalg.norm(p)*R.uniform(.5, 1); g.put(g.ell((p[0]*14, -4+p[1]*8, 40+p[2]*10), (5.2,)*3), ('#ff8fae', '#ffb0c8', '#ff6a96')[i % 3], .01, var=.12)
        g.put((np.abs(X) < 15) & (np.abs(Y-5) < 3.4) & (np.abs(Z-7) < 1.2), '#b06a2a', var=.1); g.put((np.abs(np.abs(X)-13) < 1.2) & (np.abs(Y-5) < 3) & (Z < 7), '#7a431a'); g.put((np.abs(X) < 15) & (np.abs(Y-1.6) < 1) & (Z > 8) & (Z < 17) & (Z % 4 < 2.4), '#b06a2a'); g.obj(un, e, (0, -.04, .008)); fig(e, True, 'old', .088, -.052, .015, -.35, face=('happy', 'flat', 'smile', 0, 0), sit=.7, z=.062, R=(5, 11, 28)); fig(e, False, 'old', .088, .052, .02, .35, face=('happy', 'flat', 'grin', 0, 0), sit=1, z=.05, L=(-4, 13, 28))
    dio(0, home); dio(1, school); dio(2, wed); dio(3, old); s.tl = light('POINT', (0, 0, 1), 3, '#ffd08a', .08); s.tl.parent = t; s.tl.location = (0, .12, .55)
    s.heart = heart(9, .035).obj(.0135); s.hl = light('POINT', (0, 0, 0), 3, '#ff3355', .08)
    def flw(kind):
        g = Grid((-9, -9, 0), (9, 9, 30)); X, Y, Z = g.X, g.Y, g.Z; h = 14+kind*2 % 7; g.put((np.hypot(X, Y) < 1.1) & (Z < h), '#1f9a4a', var=.1); g.put(g.ell((3, 0, h*.45), (3.6, 1.3, 1.6)) | g.ell((-3, 1, h*.6), (3.4, 1.3, 1.5)), '#35b85a', var=.1); a = np.arctan2(Y, X); R_ = np.hypot(X, Y); c1, c2 = [('#ff8a1e', '#ffc23d'), ('#ff3f7e', '#ffd0dc'), ('#ffffff', '#ffc23d'), ('#b04af0', '#ffd76a'), ('#ff2e4e', '#ffb03a')][kind]
        if kind in (0, 4): g.put(g.ell((0, 0, h+3), (6.4, 6.4, 5)), c1, var=.16); g.put(g.ell((0, 0, h+3), (6.6, 6.6, 5.2)) & ((X+Y+Z) % 4 < 1.6) & (Z > h), c2, .01, var=.1)
        else: rr = 4.2+3.6*np.abs(np.cos(a*2.5)); g.put((R_ < rr) & (Z > h+R_*.42-1) & (Z < h+R_*.42+1.6), c1, .01, var=.08); g.put(g.ell((0, 0, h+1.6), (2.4, 2.4, 2)), c2, .05)
        return g
    s.fw = []; R = random.Random(8)
    for i in range(900):
        r = .75+7.2*math.sqrt(R.random()); a = R.uniform(0, 2*pi); x, y = r*math.cos(a), r*math.sin(a)
        if (y > .55 and abs(x) < 1.25+.12*y) or (abs(y) < .55 and abs(x) < 1.05): continue
        o = inst(cached(('flw%d' % (i % 5),), lambda i=i: flw(i % 5), .022), None, (x, y, 0), (0, 0, R.uniform(0, 6))); s.fw.append((o, math.hypot(x+.5, y), R.uniform(.65, 1.25)*(1.35 if y < -2 else 1)))
    for i in range(110):
        x, y = R.uniform(-1.7, 1.7), R.uniform(.62, 2.5); o = inst(cached(('flw%d' % (i % 5),), lambda i=i: flw(i % 5), .022), None, (x, y, 0), (0, 0, R.uniform(0, 6))); s.fw.append((o, math.hypot(x+.5, y), R.uniform(.22, .42)*(1.25-.2*y)))
    g = Grid((-30, -30, 0), (30, 30, 78)); q = np.random.default_rng(6); g.put(g.cap((0, 0, 0), (2, 0, 34), 4.5, 3), '#6a3a2a', var=.12); [g.put(g.cap((1, 0, 26), p, 2.6, 1.4), '#6a3a2a') for p in ((-15, 4, 50), (16, -4, 52), (3, 10, 56))]
    for i in range(70): p = q.normal(0, 1, 3); p = p/np.linalg.norm(p)*q.uniform(.6, 1); g.put(g.ell((p[0]*21, p[1]*20, 53+p[2]*15), (6,)*3), ('#ff8fb8', '#ffc0d8', '#ff5f98', '#fff0f4')[i % 4], .008, var=.10)
    m = g.obj(.055); s.tr = [inst(m.data, None, p, (0, 0, i*1.3), k) for i, (p, k) in enumerate((((2.7, -2.6, 0), 1.), ((-2.8, -2.9, 0), 1.1), ((.4, -6.4, 0), 1.35), ((5.6, -5.4, 0), 1.2), ((-5.8, -5.2, 0), 1.2)))]; bpy.data.objects.remove(m)
    g = tiles(70, .12, '#58b85a', '#46a350', '#7ad06a', 9); s.gr = g.obj(.12, None, (0, 0, .022)); s.pt = Swarm(tmpl([(cube_t(.05, .035, .01), '#ff5f98', .03)]), 420, .5, 5); return s
# ---------------------------------------------------------------- F  three yesterdays
F1, F2, F3 = 0., -16., -32.
def water(loc, sx, sy, col='#0a1c5a'):
    if 'wat' not in MATS:
        m = bpy.data.materials.new('wat'); m.use_nodes = True; MATS['wat'] = m; n, l = m.node_tree.nodes, m.node_tree.links; p = next(x for x in n if x.type == 'BSDF_PRINCIPLED'); p.inputs['Base Color'].default_value = (*C(col), 1); p.inputs['Roughness'].default_value = .12; tc = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping'); mp.name = 'FLOW'; l.new(tc.outputs['Object'], mp.inputs[0]); nz = n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 3.2; nz.inputs['Detail'].default_value = 2; l.new(mp.outputs[0], nz.inputs['Vector']); b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .22; l.new(nz.outputs[0], b.inputs['Height']); l.new(b.outputs[0], p.inputs['Normal'])
    return add('water', [(-sx, -sy, 0), (sx, -sy, 0), (sx, sy, 0), (-sx, sy, 0)], [(0, 1, 2, 3)], MATS['wat'], smoothf=False, loc=loc)
def set_F():
    s = O(); bs = [building(i+60, .075) for i in range(5)]
    # rain
    water((F1, 0, 0), 5.2, 5.2); g = Grid((-52, -52, -1), (52, 40, 0)); X, Y = g.X, g.Y; R_ = np.random.default_rng(3); g.put(((np.sin(X*.16+1)+np.sin(Y*.21)+np.sin((X+Y)*.09+2)) < 1.0), '#3a4a86', var=.12); g.cut(((Y % 8) < 1) | (((X+np.floor(Y/8)*5) % 11) < 1)); g.obj(.1, None, (F1, 0, .03)); [inst(bs[i % 5].data, None, (F1+x, y, 0), (0, 0, 0), 1.1) for i, (x, y) in enumerate(((-2.9, -3.2), (-.8, -4.6), (1.4, -4.4), (3.4, -3.0), (4.3, -.8), (-4.4, -.8)))]
    g = Grid((-10, -10, 0), (22, 10, 124)); X, Y, Z = g.X, g.Y, g.Z; g.put((np.hypot(X, Y) < 2.2+3*(Z < 6)) & (Z < 110), '#2a2a4a', var=.1); g.put(g.cap((0, 0, 108), (14, 0, 114), 1.4), '#2a2a4a'); g.put((np.maximum(np.abs(X-14), np.abs(Y)) < 5-.0*Z) & (np.abs(Z-104) < 6), '#ff9a2e', .45); g.put((np.maximum(np.abs(X-14), np.abs(Y)) < 7-(Z-110)) & (Z >= 110) & (Z < 117), '#2a2a4a'); g.obj(.022, None, (F1-1.5, -.7, 0), (0, 0, 0)); light('POINT', (F1-1.2, -.5, 2.2), 70, '#ffa040', .12)
    u = s.umb = empty(); g = Grid((-34, -34, -64), (34, 34, 14)); X, Y, Z = g.X, g.Y, g.Z; a = np.arctan2(Y, X); R_ = np.hypot(X, Y); rim = 32-2.2*np.abs(np.cos(a*4)); zt = 11-13*(R_/32)**2; g.put((R_ < rim) & (np.abs(Z-zt) < 1.0), '#d0144a', var=.05); g.put((R_ < rim) & (np.abs(Z-zt) < 1.0) & (np.floor(a/(pi/4)) % 2 == 0), '#ffb52e', var=.05); g.put((R_ < rim) & (R_ > rim-1.8) & (np.abs(Z-zt) < 1.2), '#0fa79b'); g.put((R_ < 1.0) & (Z < 14), '#8a4a1a'); g.obj(.022, u); s.rain = Swarm(tmpl([(cube_t(.008, .008, .20), '#bcd4ff', .12)]), 620, seed=7); s.spl = Swarm(tmpl([(cube_t(.02, .02, .02), '#d8e6ff', .16)]), 260, seed=8)
    # wheel
    g = Grid((-150, -5, -150), (150, 5, 150)); X, Y, Z = g.X, g.Y, g.Z; R_ = np.hypot(X, Z); a = np.arctan2(Z, X); rg = (np.abs(R_-146) < 2.6) | (np.abs(R_-132) < 1.6); g.put(rg & (np.abs(np.abs(Y)-3) < 1.5), '#ff3f7e', var=.06); g.put(rg & (np.abs(np.abs(Y)-3) < 2) & ((a*R_/9) % 1 < .30), '#ffd25a', .55); sp = np.abs(((a/(pi/8)+.5) % 1)-.5)*pi/8*R_ < 1.5; g.put(sp & (R_ < 146) & (np.abs(np.abs(Y)-3) < 1.2), '#8a6af0', var=.05); g.put(sp & (R_ < 130) & (np.abs(np.abs(Y)-3) < 1.6) & (R_ % 12 < 2.4), '#6ae8ff', .4); g.put(R_ < 14, '#ffbf3a', .06); s.wh = g.obj(.028, None, (F2, -1.6, 4.6)); s.cab = []
    def cab_g(front):
        g = Grid((-42, -22, -8), (42, 24, 96)); X, Y, Z = g.X, g.Y, g.Z; sh = np.abs(X/40)**3+np.abs(Y/21)**3 <= 1; inn = np.abs(X/37)**3+np.abs(Y/18)**3 <= 1; g.put(sh & (Z < 0), '#c2255c', var=.05); lip = 24-0*X; g.put(sh & ~inn & (Z >= 0) & (Z < 24), '#0fa79b', var=.05); g.put(sh & ~inn & (np.abs(Z-24) < 2), '#ffcf4a', .03); x = (X % 14)-7; g.put(sh & ~inn & (np.abs(x)+np.abs(Z-12) < 4.5), '#ffbf3a', .02); g.put((np.hypot(np.abs(X)-36, Y) < 1.6) & (Z > 20) & (Z < 78), '#ffcf4a', .03); rf = np.hypot(X/1.35, Y*1.35) < 33-(Z-78)*1.8; g.put(rf & (Z >= 78), '#d0144a', var=.05); g.put(rf & (Z >= 78) & (np.floor(np.arctan2(Y*1.8, X)/(pi/8)) % 2 == 0), '#fff0d0', var=.04); g.put(rf & (np.abs(Z-79) < 1.5) & (np.hypot(X/1.35, Y*1.35) > 29) & (X % 8 < 2.6), '#ffd25a', .6); return g
    for i in range(8): s.cab.append(inst(cached(('cab',), lambda: cab_g(1), .022), None, (0, 0, 0), (0, 0, 0), .55 if i else 1.)); 
    s.st = stars(240, ((F2-10, -14, 2), (F2+10, -11, 18)), 12, (.03, .08)); [inst(bs[i % 5].data, None, (F2+x, y, -3.4), (0, 0, 0), 1.1) for i, (x, y) in enumerate(((-4, -6), (-1.6, -7), (1, -6.5), (3.6, -6), (-6.4, -5), (6.4, -5)))]; s.fl = light('POINT', (F2, .5, 5.6), 34, '#ffb45a', .3); s.bal = Swarm(tmpl([(cube_t(.16, .16, .20), '#ff5f98', .02), (cube_t(.01, .01, .3, (0, 0, -.25)), '#ffffff', 0)]), 34, .9, 3)
    # boat
    s.wat = water((F3, 0, 0), 9, 12); g = Grid((-62, -20, -12), (62, 20, 26)); X, Y, Z = g.X, g.Y, g.Z; k = 1-(np.abs(X)/60)**2.6; zb = -10+17*(np.abs(X)/60)**3; hw = 17*np.sqrt(np.clip(k, 0, 1))*np.clip(.72+.03*(Z+10), 0, 1.15); hull = (np.abs(Y) <= hw) & (Z >= zb) & (Z <= 3+15*(np.abs(X)/60)**4); inn = (np.abs(Y) <= hw-2.4) & (Z >= zb+3) & (np.abs(X) < 55); g.put(hull & ~inn, '#a5562a', var=.10); g.put(hull & ~inn & (Z % 5 < 1), '#7a3a1a'); g.put(hull & ~inn & (Z > 0+15*(np.abs(X)/60)**4), '#0fa79b', var=.05); g.put(hull & ~inn & (np.abs(Z-3-15*(np.abs(X)/60)**4) < 1.2), '#ffcf4a', .03); g.put((np.abs(np.abs(X)-20) < 5) & (np.abs(Y) < 15) & (np.abs(Z+1) < 1.2), '#c97a3a', var=.08); s.boat = g.obj(.024); s.dy = []; R = random.Random(4)
    for i in range(80):
        x, y = R.uniform(-5, 5), R.uniform(-9, 2.4)
        if abs(x) < 1.75 and -.7 < y < .8: continue
        s.dy.append((inst(cached(('diyaf',), lambda: float_diya(), .02), None, (F3+x, y, 0)), x, y, R.random()))
    s.moon = moon((F3+1.6, -17, 7.6), u=.045); s.st3 = stars(130, ((F3-9, -18, 3), (F3+9, -17.5, 17)), 13, (.03, .07)); g = Grid((-90, -14, 0), (90, 6, 60)); X, Y, Z = g.X, g.Y, g.Z
    for i in range(9): g.put((Z <= i*2) & (Y < 5-i*2), ('#c98a6a', '#d99a78')[i % 2], var=.06)
    for i, x in enumerate(range(-80, 90, 20)): h = 14+(i*7) % 12; g.put((np.abs(X-x) < 8) & (Y < -10) & (Z < 18+h), WALLS[i % 6][0], var=.06); [g.put((np.abs(X-x-q) < 1.6) & (np.abs(Y+10) < 1) & (np.abs(Z-z) < 2.4), '#ffae3a', .3) for q in (-4, 0, 4) for z in range(23, 16+h, 7)]; dome(g, x, -13, 18+h, 5)
    g.obj(.11, None, (F3, -13.5, 0)); s.fly = Swarm(tmpl([(cube_t(.02, .02, .02), '#ffe08a', .9)]), 90, .2, 14); light('AREA', (F3, .5, 3.6), 30, '#ffb060', 2.4); s.dust = Swarm(tmpl([(cube_t(.028, .028, .028), '#ffffff', .22)]), 700, .02, 15); [bpy.data.objects.remove(o) for o in bs]; return s
def float_diya():
    g = Grid((-10, -10, -1), (10, 10, 16)); R_ = np.hypot(g.X, g.Y); a = np.arctan2(g.Y, g.X); g.put((R_ < 5+4*np.abs(np.cos(a*4))) & (g.Z < 1+R_*.28) & (g.Z > R_*.28-2), '#ff5f98', .015, var=.08); g.put((R_ < 4) & (g.Z < 5) & (g.Z > 0), '#c4562a', var=.1); g.put((R_ < 2.1*np.sqrt(np.clip(1-(g.Z-5)/10, 0, 1))) & (g.Z >= 5), '#ff8a1c', .6); return g
# ---------------------------------------------------------------- G/H  pavilion, kajal thread, peacock fan
def set_G():
    s = O(); tiles(70, .04).obj(.04, None, (0, 0, 0)); g = tiles(70, .08, '#3a2a78', '#2a2068', '#6a4ab0', 14); g.obj(.08, None, (0, 0, -.05)); W_ = 78; g = Grid((-W_, -6, 0), (W_, 6, 118)); X, Y, Z = g.X, g.Y, g.Z; g.put(np.abs(Y) <= 4, '#f0a878', var=.05)
    for cx, hw, zt in ((0, 24, 62), (-52, 18, 50), (52, 18, 50)):
        x = X-cx; ph = np.clip((Z-zt)/20, 0, 1.4); wv = hw*np.sqrt(np.clip(1-ph**1.6, 0, 1))*(1-.09*np.abs(np.sin(ph*9))*(Z > zt)); g.cut(np.abs(x) <= np.where(Z <= zt, hw, wv)); rm = (np.abs(x) <= np.where(Z <= zt, hw+2.6, wv+2.6+(Z > zt)*1.0)) & g.f & (Z < zt+24); g.put(rm, '#ffcf6a', .012, var=.05)
    bd = np.abs(Y) <= 5; g.put(bd & (Z > 88) & (Z < 92), '#ffbf3a', .012); g.put(bd & (Z >= 92) & (Z < 102), '#c2255c', var=.06); g.put(bd & (Z >= 92) & (Z < 102) & (np.abs((np.abs((X % 10)-5)+np.abs(Z-97))-3) < 1.0), '#ffcf4a', .02); g.put((np.abs(Y) <= 6) & (Z >= 102) & (Z < 105), '#ffbf3a', .012); g.cut(Z >= 105); fl = (np.abs(Y) <= 4.6) & g.f & (Z < 86) & (np.hypot((X % 13)-6.5, (Z % 13)-6.5) < 2.2); g.put(fl, '#1f9d97', var=.08); g.obj(.04, None, (0, -1.9, 0)); g = Grid((-90, -30, 0), (90, 30, 62)); [dome(g, cx, 0, 0, r) for cx, r in ((0, 24), (-52, 15), (52, 15))]; g.obj(.04, None, (0, -1.9, 4.18))
    for i in range(20): a = pi*i/19; inst(cached(('diya',), diya_g, .018), None, (-2.3*math.cos(a), .9-1.4*math.sin(a), 0))
    s.lan = [inst(cached(('lan',), lantern_g, .022), None, (x, -1.9, z), (0, 0, 0), 1.15) for x, z in ((0, 2.75), (-2.05, 2.2), (2.05, 2.2))]; moon((.9, -24, 7.4), u=.05); stars(170, ((-14, -23.6, 2), (14, -23.5, 26)), 16, (.03, .06)); light('POINT', (0, -1.6, 2.4), 30, '#ff9a45', .3); s.heart = heart(9, .035).obj(.0132); s.hl = light('POINT', (0, 0, 0), 2.6, '#ff3355', .1); s.th = Swarm(tmpl([(cube_t(1, 1, 1), '#0a0510', .0)]), 420, .0, 17); s.tg = Swarm(tmpl([(cube_t(1, 1, 1), '#b04af0', .35)]), 70, .1, 18); s.pt = Swarm(tmpl([(cube_t(.028, .02, .006), '#ff3b63', .03)]), 260, .3, 19); s.fan = empty(); s.fe = []
    g = Grid((-11, -3, 0), (11, 3, 60)); X, Y, Z = g.X, g.Y, g.Z; g.put((np.abs(X) < .9) & (np.abs(Y) < 1.5), '#e8c46a', .01); w = 9.5*np.clip((Z-8)/40, 0, 1)**.7*np.sqrt(np.clip(1-((Z-44)/15), 0, 1)); ft = (np.abs(X) < w) & (np.abs(Y) < 1); g.put(ft, '#0d8f5e', var=.12); g.put(ft & ((Z-np.abs(X)*1.1) % 5 < 1.5), '#19c37a', .01, var=.1)
    for r, c, gl in ((8.6, '#d9a520', .02), (7.2, '#1f7a3a', 0), (6.0, '#19c3d0', .06)): g.put((np.hypot(X, (Z-46)*.86) < r) & (np.abs(Y) < 2.6), c, gl, var=.06)
    fm = g.obj(.0135); g = Grid((-4, -1, -5), (4, 1, 5)); e = np.hypot(g.X, g.Z*.86); g.put(e < 3.6, '#101a7a', .02); g.put(e < 2.4, '#07061e'); g.put(np.hypot(g.X-1.2, g.Z-1.4) < 1.0, '#ffffff', .15); pm = g.obj(.0135)
    for i in range(15): f = inst(fm.data, s.fan); p = inst(pm.data, f, (0, .043, .62)); s.fe.append((f, p, (i-7)/7))
    bpy.data.objects.remove(fm); bpy.data.objects.remove(pm); return s

def set_P():
    """what lives on the lens: a letter that wipes the picture, and the envelope that closes at the end"""
    s = O(); s.env = inst(cached(('wipe',), wipe_g, .012)); s.f = []; u = .0036
    for k in range(4):
        g = Grid((-64, -80, 0), (64, 80, 1)); X, Y = g.X, g.Y; a = np.abs(X) < 1.25*np.abs(Y); m = [a & (Y >= 0), a & (Y <= 0), ~a & (X >= 0), ~a & (X <= 0)][k]; g.put(m, '#fbeacb' if k == 0 else '#f6e2bd', .02, var=.03); g.put(m & (np.abs(np.abs(X)-1.25*np.abs(Y)) < 2), '#c9a26a', .01); s.f.append(g.obj(u))
    s.seal = seal_g().obj(.0042); return s
def wipe_g():
    g = Grid((-60, -44, 0), (60, 44, 3)); X, Y = g.X, g.Y; g.put(g.Z < 3, '#fff1d6', .02, var=.03); g.put((g.Z < 3) & (np.abs(np.abs(X)*.72-(42-Y)*1.0) < 1.4) & (Y > 0), '#c99f66', .01); R_ = np.hypot(X, Y); g.put(R_ < 13+np.sin(np.arctan2(Y, X)*9), '#a80c2e', .008); x, y = X/8, Y/8+.1; g.put((x*x+y*y-1)**3-x*x*y**3 <= 0, '#f0143c', .02); return g
