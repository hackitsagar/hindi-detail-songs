"""Portrait-quality version of the Banaras clay face: one seamless sculpted head, true eyeballs that aim, hinged lids,
separate brows, sculpted lips that part, cheeks that lift. Units match cast.Doll heads (front = +y, eyes near z .236)."""
from folk import *
import numpy as np
from skimage.measure import marching_cubes
from scipy.interpolate import RegularGridInterpolator
A3 = lambda v: np.asarray(v, float)
def ell(P, c, r): q = (P-A3(c))/A3(r); k = np.linalg.norm(q, axis=-1); return (k-1)*min(r)*np.clip(k, .6, 3)**.0
def cap(P, a, b, ra, rb): a, b = A3(a), A3(b); d = b-a; t = np.clip(((P-a)@d)/d.dot(d), 0, 1); return np.linalg.norm(P-a-t[..., None]*d, axis=-1)-(ra+(rb-ra)*t)
def su(a, b, k): h = np.clip(.5+.5*(b-a)/k, 0, 1); return b*(1-h)+a*h-k*h*(1-h)
def sd(a, b, k): return -su(-a, b, k)
EY = dict(x=.0560, y=.1130, z=.232, R=.0375)
def sculpt(w):
    g = .0040; xs, ys, zs = np.arange(-.178, .1781, g), np.arange(-.175, .2151, g), np.arange(-.012, .402, g); P = np.stack(np.meshgrid(xs, ys, zs, indexing='ij'), -1)
    d = ell(P, (0, -.008, .236), (.143, .152, .150)); d = su(d, ell(P, (0, .040, .290), (.108, .100, .080)), .05); d = su(d, ell(P, (0, .026, .158), (.122 if w else .126, .112, .116)), .05); d = su(d, ell(P, (0, .030, .094), (.088 if w else .098, .092, .056)), .045)
    d = su(d, ell(P, (0, .082, .078), (.052 if w else .064, .050, .040 if w else .042)), .05); d = su(d, ell(P, (0, .114, .062), (.022 if w else .030, .021, .017 if w else .020)), .032)
    for q in (-1, 1):
        d = su(d, ell(P, (q*.064, .080, .150 if w else .148), (.046, .050, .044)), .045)
        d = su(d, ell(P, (q*(.140 if w else .144), -.008, .196), (.016, .030, .040)), .012); d = sd(d, ell(P, (q*.158, .002, .200), (.010, .015, .023)), .010)
        d = su(d, ell(P, (q*.034, .124, .282), (.032, .012, .012)), .04); d = sd(d, ell(P, (q*EY['x'], EY['y']+.038, EY['z']), (.036, .020, .025)), .018)
    d = su(d, ell(P, (0, .118, .108), (.040, .024, .030)), .03)
    n = cap(P, (0, .128, .245), (0, .1640 if w else .1680, .172), .0080 if w else .0100, .0115 if w else .0150); n = su(n, ell(P, (0, .1680 if w else .1715, .1680), (.0128 if w else .0162, .0132, .0115 if w else .0132)), .012)
    for q in (-1, 1): n = su(n, ell(P, (q*(.0130 if w else .0172), .1515, .1625), (.0088 if w else .0110, .0120, .0085)), .008)
    d = su(d, n, .014)
    for q in (-1, 1): d = sd(d, ell(P, (q*.0066, .1630, .1545), (.0036, .0060, .0040)), .003)
    v, f, _, _ = marching_cubes(d, 0, spacing=(g,)*3); v = v+A3((xs[0], ys[0], zs[0])); f = f[:, ::-1]
    # depth of the face seen from the front, for laying brows, lips and bindi on it
    Y = np.full((len(xs), len(zs)), -.1); ins = d < 0
    for j in range(len(ys)-1, 0, -1):
        k = ins[:, j-1] & ~ins[:, j] & (Y < -.09); a, b = d[:, j-1], d[:, j]; Y = np.where(k, ys[j-1]+g*(-a/(b-a+1e-9)), Y)
    return v, f, RegularGridInterpolator((xs, zs), Y, bounds_error=False, fill_value=.0)
_SC = {}
def sc_(w):
    if w not in _SC: _SC[w] = sculpt(w)
    return _SC[w]
def lidshell(R, ang, seg=26, n=9):
    """quarter bowl: from the hinge line up and over the back; edge at angle 0 points forward"""
    V = []; F = []
    for i in range(n+1):
        a = ang*i/n
        for j in range(seg+1): t = pi*j/seg; V.append((R*math.cos(t), R*math.sin(t)*math.cos(a), R*math.sin(t)*math.sin(a)))
    for i in range(n): F += [(i*(seg+1)+j, i*(seg+1)+j+1, (i+1)*(seg+1)+j+1, (i+1)*(seg+1)+j) for j in range(seg)]
    return np.array(V), F
class Head9:
    def __init__(s, b, woman, skin, z, hs=1., eye=1., lips=None):
        s.w = w = woman; s.hs = hs; s.w0 = 0; S = M(skin); h = s.h = empty((0, 0, z+.045*hs), scale=hs, parent=b); s.jh = []; s.e = []; v, f, s.Y = sc_(w); s.V = v
        s.sk = add('head9', v, [tuple(x) for x in f], S, parent=h); s.nk = add('neck', *tube_d(np.linspace((0, 0, -.11), (0, .008, .08), 14), .050 if w else .057, 18), S, parent=h)
        x, z_ = v[:, 0], v[:, 2]; fr = np.clip((v[:, 1]-.02)/.06, 0, 1); s.ck = fr*(np.exp(-((np.abs(x)-.066)/.030)**2-((z_-.150)/.028)**2)); s.cn = fr*np.exp(-((np.abs(x)-.055)/.014)**2-((z_-.122)/.018)**2); s.jw = np.clip((.105-z_)/.07, 0, 1)*fr; s.sx = np.sign(x)
        R = EY['R']
        for q in (-1, 1):
            o = empty((q*EY['x'], EY['y'], EY['z']), parent=h); g = empty(parent=o); ball(R, M('eye9'), (0, 0, 0), 36, parent=g)
            def disc(r, k, m, c=(0, 0)):
                P = [(0+c[0], 0, 0+c[1])]+[(c[0]+r*a*math.cos(t), 0, c[1]+r*a*math.sin(t)) for a in (.5, 1) for t in np.linspace(0, TAU, 25)[:-1]]; P = np.array(P); P[:, 1] = np.sqrt((R*k)**2-P[:, 0]**2-P[:, 2]**2); F = [(0, 1+(i+1) % 24, 1+i) for i in range(24)]+[(1+i, 1+(i+1) % 24, 25+(i+1) % 24, 25+i) for i in range(24)]; return add('iris', P, F, M(m), parent=g)
            disc(R*.625, 1.012, 'limb9'); disc(R*.565, 1.020, 'iris9'); disc(R*.285, 1.027, 'pup9'); cl = ball((.0043, .0014, .0050), M('catch'), (-.0085, R*1.000, .0095), 12, parent=o); c2 = ball((.0020, .0010, .0022), M('catchb'), (.0080, R*1.005, -.0075), 8, parent=o)
            up = empty(parent=o); vv, ff = lidshell(R*1.060, 2.2); add('lidu', vv, ff, S, parent=up).modifiers.new('s', 'SOLIDIFY').thickness = .0022
            lo = empty(parent=o); vv = vv*A3((1, 1, -1))*.975; add('lidl', vv, [x[::-1] for x in ff], S, parent=lo).modifiers.new('s', 'SOLIDIFY').thickness = .0018
            T_ = np.linspace(.10, pi-.10, 18); r = R*1.075; ln = [tube_d(np.array([(r*math.cos(t), r*math.sin(t), .0004) for t in T_]), np.interp(T_, [0, .4, pi/2, pi-.4, pi], [.0004, .0015, .0021, .0015, .0004] if w else [.0003, .0008, .0011, .0008, .0003]), 7)]
            if w:
                for t in np.linspace(.16, pi-.22, 17): d = A3((math.cos(t), math.sin(t), 0)); out = max(0, d[0]*q); p = r*d; L = .0075+.0075*out; ln.append(tube_d(spline([p, p+d*L*.55+A3((q*.0012, 0, .0008)), p+d*L*.85+A3((q*.0035, 0, .0050))], 5), [.0010, .0009, .0007, .0005, .0002], 5))
                a = A3((q*r*.955, r*.30, 0)); ln.append(tube_d(np.array([a*.98, a+A3((q*.004, -.002, .0012)), a+A3((q*.010, -.007, .0042))]), [.0016, .0013, .0002], 6))
            vv, ff, _ = merge(ln); add('lash9', vv, ff, M('kohl'), parent=up); br = add('brow9', *tube_d(np.zeros((12, 3))+np.linspace(0, 1, 12)[:, None], .003, 8), M('brow9'), parent=h); s.e.append((q, g, cl, up, lo, br, c2))
        s.nu = 27; s.nv = 7; z0 = np.zeros((s.nu*s.nv, 3)); F = grid_faces(s.nv, s.nu); s.lu = add('lipu', z0, F, M('lip9w' if w else 'lip9m'), parent=h); s.ll = add('lipl', z0, [x[::-1] for x in F], M('lip9w' if w else 'lip9m'), parent=h); s.mo = add('mouth9', np.zeros((s.nu*2, 3)), grid_faces(2, s.nu), M('mouth'), parent=h); s.te = add('teeth9', np.zeros((s.nu*4, 3)), grid_faces(4, s.nu), M('teeth9'), parent=h)
        if w:
            ball((.0062, .0026, .0062), M('sindoor'), (0, float(s.Y((0, .292)))+.0008, .292), 14, parent=h)
            for q in (-1, 1):
                j = empty((q*.147, .004, .158), parent=h); P = [xf(ball_d(.0062, 10), (0, 0, .002)), lathe_d([(.001, -.008), (.006, -.010), (.0125, -.022), (.0158, -.032), (.0150, -.034), (.001, -.030)], 20)]+[ball_d(.0026, 6, (.0125*math.cos(a), .0125*math.sin(a), -.0375)) for a in np.linspace(0, TAU, 11)[:-1]]; vv, ff, _ = merge(P); add('jhumka9', vv, ff, M('silver9'), parent=j); s.jh.append((q, j))
    def set(s, T=0, yaw=0, pitch=0, roll=0, lx=0, lz=0, blink=0, squint=0, wide=0, smile=.3, open=0, brow=0, browl=0, browr=0, bi=0, joy=0, talk=0, side=0, ear=0, pout=0):
        """smile 0..1, open 0..1 (lips part, teeth), brow up, browl/browr = extra lift of her left / right brow, bi = worry, squint = smiling eyes, side = crooked smile"""
        s.f_last = None; s.vis = lambda: [setattr(x, 'hide_render', blink > .55) for e in s.e for x in (e[2], e[6])]+[setattr(x, 'hide_render', max(open, talk) < .03) for x in (s.te, s.mo)]
        s.h.rotation_euler = (pitch, roll, yaw); w = s.w; open = max(open, talk); squint = max(squint, .45*joy); Y = lambda x, z: s.Y(np.stack(np.broadcast_arrays(x, z), -1))
        Ri = np.array(s.h.rotation_euler.to_matrix()).T; setv(s.nk, tube_v(spline([Ri @ A3((0, 0, -.11))/s.hs, Ri @ A3((0, 0, -.045))/s.hs, A3((0, .004, .02)), A3((0, .008, .08))], 14), .050 if w else .057, 18))
        sm = smile; k = s.ck*(.0115*sm+.004*open); V = s.V.copy(); V[:, 1] += k*.65+s.cn*(-.0035*sm); V[:, 2] += k*.9-s.jw*.016*open; V[:, 0] += s.sx*k*.35; setv(s.sk, V)
        for q, g, cl, up, lo, br, c2 in s.e:
            gx, gz = .52*lx, .36*lz; g.rotation_euler = (gz, 0, -gx); R = EY['R']; b = min(1, max(0, blink)); up_ = .46+.20*wide+.20*max(0, lz)*.7-.26*max(0, -lz)-.16*squint; lo_ = -.52+.24*squint+.09*sm-.06*wide; e0 = -.30; up.rotation_euler = (up_*(1-b)+e0*b, -q*.10, 0); lo.rotation_euler = (lo_*(1-b)+(e0-.02)*b, -q*.05, 0)
            d = A3((math.sin(gx), math.cos(gx)*math.cos(gz), math.sin(gz))); u = d+A3((-.20, 0, .27)); u /= np.linalg.norm(u); cl.location = tuple(u*R*1.030); u = d+A3((.20, 0, -.20)); u /= np.linalg.norm(u); c2.location = tuple(u*R*1.028); cl.hide_render = c2.hide_render = b > .55
            t = np.linspace(0, 1, 12); lift = .010*brow+.012*(browr if q > 0 else browl); x = q*(.022+.070*t); z = .2790+(.0125 if w else .0090)*np.sin(pi*(t*.86+.02))**1.0-.0030*t+lift*(.65+.5*np.sin(pi*t))+bi*(.012*(1-t)-.004); setv(br, tube_v(np.stack([x, Y(x, z)+.0010, z], 1), (np.array([.0016, .0033, .0040, .0042, .0041, .0039, .0036, .0032, .0027, .0021, .0014, .0005]) if w else np.array([.0026, .0046, .0055, .0058, .0058, .0056, .0053, .0048, .0041, .0033, .0023, .0010]))*1., 8))
        u = np.linspace(-1, 1, s.nu); c = u*u; W = (.0310 if w else .0345)+.0165*sm-.004*pout+.002*open; x = W*np.sin(u*pi/2*.96); zc = .1130+.0025*sm; cr = side*.006*u; mid = zc+(-.0010+.0345*sm)*(c**.95-.40)+cr; op = open*.0190*(1-c)**.75; hu = (.0098 if w else .0066)*(1-c**1.6)*(1-.12*np.exp(-(u/.16)**2))*(1-.25*sm)+.0004; hl = (.0126 if w else .0088)*(1-c**1.9)*(1-.22*sm)+.0004
        zu, zl = mid+op*.25, mid-op*.75; vv = np.linspace(0, 1, s.nv)
        def lip(z_in, z_out, th): Z = z_in[None]*(1-vv[:, None])+z_out[None]*vv[:, None]; X = np.broadcast_to(x, Z.shape); B = np.sin(pi*(.10+.86*vv))[:, None]*th*(1-c**2)[None]; base = Y(X, np.clip((zc+Z)/2, .08, .13)); return np.stack([X, base+B+.0006-.004*(1-vv[:, None])*open, Z], -1).reshape(-1, 3)
        setv(s.lu, lip(zu, zu+hu, .0062 if w else .0045)); setv(s.ll, lip(zl, zl-hl, .0078 if w else .0055)); y0 = Y(x, np.full_like(x, zc)); setv(s.mo, np.concatenate([np.stack([x, y0+.0006, zu+.0006], 1), np.stack([x, y0+.0006, zl-.0006], 1)])); ht = np.minimum(zu-zl, .0125)*.95; setv(s.te, np.concatenate([np.stack([x*.93, y0+.0012+.0006*math.sin(pi*k), zu+.0008-ht*k], 1) for k in np.linspace(0, 1, 4)])); s.te.hide_render = s.mo.hide_render = open < .03
        for q, j in s.jh: j.rotation_euler = (-pitch+.05*math.sin(T*2.1+q)+.5*ear, -roll+.05*math.sin(T*1.7)+.35*ear*q, 0)
def mats9():
    f = flat; glow('catchb', '#9fd0e2', 1.6); f('skin9w', '#cc8f66', .50, .05, 5, .05, bs=70, trans=0); f('skin9m', '#a97650', .52, .05, 5, .06, bs=70)
    for k, c in (('skin9w', '#c4604a'), ('skin9m', '#a04a30')):   # a little light travels under the surface; blush on the cheeks
        m = M(k); p = next(x for x in m.node_tree.nodes if x.type == 'BSDF_PRINCIPLED'); p.inputs['Subsurface Weight'].default_value = .18; p.inputs['Subsurface Radius'].default_value = (.020, .007, .004); p.inputs['Subsurface Scale'].default_value = .5
        n, l = m.node_tree.nodes, m.node_tree.links; tc = n.new('ShaderNodeTexCoord'); sp = n.new('ShaderNodeSeparateXYZ'); l.new(tc.outputs['Object'], sp.inputs[0]); mt = surf._math; ax = mt(n, l, 'ABSOLUTE', sp.outputs[0]); a = mt(n, l, 'POWER', mt(n, l, 'DIVIDE', mt(n, l, 'SUBTRACT', ax, .078), .034), 2.); b = mt(n, l, 'POWER', mt(n, l, 'DIVIDE', mt(n, l, 'SUBTRACT', sp.outputs[2], .150), .030), 2.); y = mt(n, l, 'GREATER_THAN', sp.outputs[1], .03); g = mt(n, l, 'MULTIPLY', mt(n, l, 'MULTIPLY', mt(n, l, 'EXPONENT', mt(n, l, 'MULTIPLY', mt(n, l, 'ADD', a, b), -1.)), y), .42 if k[-1] == 'w' else .22); old = p.inputs['Base Color'].links[0].from_socket; l.new(surf._mix(n, l, g, old, hexc(c)), p.inputs['Base Color'])
    f('eye9', '#efe5d6', .20, .02, 5, 0, spec=.6); f('limb9', '#1c0d08', .2, .05, 5, 0, spec=.6); f('iris9', '#4a2412', .12, .30, 60, 0, spec=.8); f('pup9', '#080403', .08, .0, 5, 0, spec=.9); f('kohl', '#120b0a', .6, .05); f('brow9', '#21140f', .8, .2, 40, .5, bs=120); f('lip9w', '#b04a4c', .36, .06, 9, .06, spec=.5, bs=120); f('lip9m', '#94543f', .5, .06, 9, .06, bs=120); f('teeth9', '#efe6d8', .3, .02); f('silver9', '#cfcac0', .22, .12, 9, .1, metal=.95, bs=60)
    for k, c, r in (('hair9w', '#24130d', '#b4602a'), ('hair9m', '#1c110d', '#8a4a26')):   # dark brown, copper at grazing light
        m, n, l = surf._start(k); tc = n.new('ShaderNodeTexCoord'); nz = surf._noise(n, l, tc.outputs['Object'], 60, 3); lw = n.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .30; b = hexc(c); c1 = surf._mix(n, l, nz, tuple(x*.65 for x in b), tuple(min(1, x*1.5) for x in b)); c2 = surf._mix(n, l, surf._math(n, l, 'MULTIPLY', surf._math(n, l, 'POWER', lw.outputs['Facing'], 2.2), .75), c1, hexc(r)); surf._pbr(m, n, l, c2, nz, .42, .25, .004, spec=.45, trans=.10)
import surf
