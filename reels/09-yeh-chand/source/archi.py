"""Architecture of the miniature Banaras. Every facade is one mesh: fronts face -Y at y=0, body extends to +y.
Vocabulary taken from photographs of Darbhanga / Munshi ghat (clustered columns, crowned round towers), Chet Singh ghat (red fort,
domed corner kiosks), Man Mandir (bracketed stone balconies), and the painted, peeling houses of the lanes."""
from surf import *
TAU = 2*pi
W_, T_, D_, P_, K_, G_, A_ = range(7)          # wall, trim, dark wood, painted wood, void, lit window, accent
def bx(m, sx, sy, sz, x, y, z): return (*box_d(sx, sy, sz, (x, y, z)), m)
def col_d(m, x, y, z0, h, r=.035, seg=10, cap=1.6):
    v, f = lathe_d([(r*cap, 0), (r*cap, h*.05), (r*1.15, h*.08), (r, h*.14), (r*.86, h*.80), (r*1.1, h*.84), (r*cap, h*.92), (r*cap*1.1, h)], seg); return (np.array(v)+np.array([x, y, z0]), f, m)
def outline(w, h, cusp=0, n=18, pointed=.0):
    r = w/2; s = h-r*(1+pointed); P = [(-r, 0), (-r, s*.5), (-r, s)]
    for t in np.linspace(pi, 0, n+1)[1:-1]: k = 1-(.13*abs(math.sin(cusp*t)) if cusp else 0); P.append((r*math.cos(t)*k, s+r*(1+pointed*math.sin(t))*math.sin(t)*k))
    return np.array(P+[(r, s), (r, s*.5), (r, 0)])
def opening(x, z, w, h, y=0, cusp=0, t=.05, dep=.05, fill=K_, frame=T_, pointed=.12):
    """arched void with a moulded frame standing proud of the wall"""
    I = outline(w, h, cusp, pointed=pointed); O = outline(w+2*t, h+t, 0, pointed=pointed); n = len(I); L = lambda P, yy: [(x+a, yy, z+b) for a, b in P]; V = L(I, y-dep)+L(O, y-dep)+L(I, y+.01)+L(O, y+.01); F = []
    for i in range(n-1): F += [(i, i+1, n+i+1, n+i), (2*n+i, 2*n+i+1, i+1, i), (n+i, n+i+1, 3*n+i+1, 3*n+i)]
    return [(V, F, frame), ([(x+a, y-.006, z+b) for a, b in I], [tuple(range(n))], fill)]+([bx(D_, .011, .010, h*.97, x+q*w/4, y-.014, z+h*.485) for q in (-1, 0, 1)]+[bx(D_, w, .012, .013, x, y-.016, z+h*k) for k in (.34, .66)] if fill == G_ else [])
def shutters(x, z, w, h, y=0, op=.8, m=P_):
    P = []
    for s in (-1, 1): d = xf(merge([box_d(w/2, .018, h, (-s*w/4, 0, h/2)), *[box_d(w/2*.72, .030, h*.24, (-s*w/4, 0, h*(.2+.3*i))) for i in range(3)]])[:2], (x+s*w/2, y-.045, z), (0, 0, -s*op)); P.append((*d, m))
    return P
def bars(x, z, w, h, y=0): return [bx(D_, .010, .010, h*.92, x+q*w/6, y-.022, z+h*.46) for q in (-2, -1, 0, 1, 2)]+[bx(D_, w, .012, .012, x, y-.024, z+h*k) for k in (.3, .62)]
def window(x, z, w=.30, h=.50, y=0, kind=0, lit=True, op=.9):
    P = opening(x, z, w, h, y, (0, 3, 0)[kind % 3], .035, .035, G_ if lit else K_)
    P += [bx(T_, w+.14, .09, .03, x, y-.045, z-.015), bx(T_, w+.16, .12, .025, x, y-.06, z+h+.07)]
    return P+(shutters(x, z, w, h*.72, y, op) if kind != 1 else bars(x, z, w, h*.8, y))
def door(x, z, w=.46, h=.92, y=0, op=0.):
    P = opening(x, z, w, h, y, 5, .075, .075, K_)+opening(x, z, w+.19, h+.12, y+.03, 0, .035, .075, K_, D_); s0 = h*.70
    for s in (-1, 1): d = merge([box_d(w/2-.006, .022, s0, (-s*w/4, 0, s0/2)), *[box_d(w/2*.70, .036, s0*.22, (-s*w/4, 0, s0*(.17+.30*i))) for i in range(3)]])[:2]; P.append((*xf(d, (x+s*(w/2-.004), y-.03, z+.01), (0, 0, -s*op)), P_)); st = merge([ball_d(.010, 5, (-s*(w/4+q*w/9), -.022, s0*k)) for q in (-1, 0, 1) for k in (.03, .33, .63, .95)])[:2]; P.append((*xf(st, (x+s*(w/2-.004), y-.03, z+.01), (0, 0, -s*op)), A_))
    P += [bx(D_, w, .03, .035, x, y-.035, z+s0+.02), bx(T_, w+.26, .20, .06, x, y-.10, z-.0), bx(T_, w+.40, .30, .06, x, y-.15, z-.06)]; return P
def rail(x0, x1, z, y, h=.20, m=T_, n=None, r=.011):
    n = n or max(3, int(abs(x1-x0)/.075)); return [bx(m, abs(x1-x0)+.04, .045, .03, (x0+x1)/2, y, z+h), bx(m, abs(x1-x0)+.04, .045, .025, (x0+x1)/2, y, z+.0125)]+[(np.array(lathe_d([(r*1.4, 0), (r*.7, h*.25), (r*1.7, h*.55), (r*.7, h*.85), (r*1.4, h)], 6)[0])+np.array([x, y, z]), grid_faces(5, 6, True), m) for x in np.linspace(x0+.03, x1-.03, n)]
def bracket(x, z, y=0, d=.26, h=.24, m=T_, w=.045): V = [(x+q*w/2, a, z+b) for q in (-1, 1) for a, b in ((y, 0), (y-d, 0), (y-d, -h*.16), (y-d*.62, -h*.42), (y-d*.34, -h*.55), (y-d*.18, -h*.86), (y, -h))]; n = 7; return [(V, [tuple(range(n)), tuple(range(n, 2*n))[::-1]]+[(i, n+i, n+(i+1) % n, (i+1) % n) for i in range(n)], m)]
def chajja(x, z, w, d=.22, y=0, m=T_, drop=.07, th=.022): return [([(x-w/2, y, z), (x+w/2, y, z), (x+w/2+.03, y-d, z-drop), (x-w/2-.03, y-d, z-drop), (x-w/2, y, z+th), (x+w/2, y, z+th), (x+w/2+.03, y-d, z-drop+th), (x-w/2-.03, y-d, z-drop+th)], [(0, 1, 2, 3), (7, 6, 5, 4), (3, 2, 6, 7), (0, 3, 7, 4), (1, 5, 6, 2), (0, 4, 5, 1)], m)]
def balcony(x, z, w, y=0, d=.30, h=.78, m=T_, posts=4, wood=False, roof=True, back=True):
    """projecting jharokha: brackets, slab, turned rail, slim columns, cusped heads, sloping stone eave"""
    P = [bx(m, w+.06, d+.03, .05, x, y-d/2, z)]+[q for i in np.linspace(-w/2+.05, w/2-.05, max(2, posts-1)) for q in bracket(x+i, z-.025, y, d*.92, .26, m)]; f = y-d+.03; P += rail(x-w/2+.02, x+w/2-.02, z+.025, f, .20, m)
    for sd in (-1, 1): P += [bx(m, .035, d-.03, .025, x+sd*(w/2-.02), y-d/2, z+.22)]+[bx(m, .016, .016, .18, x+sd*(w/2-.02), y-d*k, z+.12) for k in (.25, .5, .75)]
    X = np.linspace(-w/2+.03, w/2-.03, posts); P += [col_d(m, x+q, f, z+.02, h, .020, 8) for q in X]
    if not wood:
        for a, b in zip(X[:-1], X[1:]):
            c, r = (a+b)/2, (b-a)/2-.012; O = outline(2*r, r*1.25+.02, 3, 12); n = len(O); zt = z+.02+h; V = [(x+c+p, f-.012, zt-r*1.25-.05+q) for p, q in O]+[(x+c+p, f-.012, zt) for p, q in O]; P.append((V, [(i, i+1, n+i+1, n+i) for i in range(n-1)], m))
    P.append(bx(m, w+.05, .07, .05, x, f, z+h+.035))
    if roof: P += chajja(x, z+h+.10, w+.22, d+.16, y, m, .11, .026)
    if back: P += opening(x, z+.03, min(w*.42, .34), h*.80, y, 0, .03, .03, G_)
    return P
def parapet(x0, x1, z, y=0, h=.22, m=T_, kind=0):
    P = [bx(m, x1-x0+.06, .10, .045, (x0+x1)/2, y-.02, z+.02)]
    if kind == 0: P += [bx(m, x1-x0, .05, .035, (x0+x1)/2, y, z+h)]+[bx(m, .06, .04, h*.8, x, y, z+h*.5) for x in np.linspace(x0+.04, x1-.04, max(3, int((x1-x0)/.14)))]
    elif kind == 1:
        for x in np.linspace(x0+.09, x1-.09, max(2, int((x1-x0)/.19))): O = outline(.15, h, 0, 8, pointed=.5); n = len(O); P.append(([(x+a, y-.03, z+.04+b) for a, b in O]+[(x+a, y+.03, z+.04+b) for a, b in O], [tuple(range(n)), tuple(range(n, 2*n))[::-1]]+[(i, i+1, n+i+1, n+i) for i in range(n-1)], m))
    else: P += [bx(W_, x1-x0, .07, h, (x0+x1)/2, y+.02, z+h/2)]
    return P
def build(name, parts, mats, loc=(0, 0, 0), **k):
    k['loc'] = (*loc, 0) if len(loc) == 2 else loc; v, f, mi = merge(parts); o = add(name, v, f, mats, False, mi=mi, **k); return o
def house(loc, rot=0, w=2.0, d=1.6, floors=3, col='p_ochre', paint='doorb', seed=0, fh=.95, shop=None, trim='trim', style=None, dr=True, s=1, win='win7', top=None):
    R = random.Random(seed); H = fh*floors+.10; P = [bx(W_, w, d, H, 0, d/2, H/2), bx(T_, w+.03, .05, .20, 0, -.012, .10)]; mats = [M(col), M(trim), M('woodd'), M(paint), M('dark9'), M(win), M('brass')]
    for fl in range(1, floors): P += [bx(T_, w+.03, .05, .045, 0, -.02, fl*fh+.03)]
    n = max(1, int(round(w/.72))); xs = [(-w/2+w*(i+.5)/n) for i in range(n)]
    if shop is not None: x, sw = shop, min(w*.62, 1.05); P += [bx(K_, sw, .02, .78, x, -.008, .56), bx(T_, sw+.10, .24, .17, x, -.10, .085), bx(D_, .05, .06, .86, x-sw/2, -.03, .53), bx(D_, .05, .06, .86, x+sw/2, -.03, .53), bx(D_, sw+.10, .07, .06, x, -.03, .97)]+[bx(D_, sw-.06, .13, .018, x, -.035, z) for z in (.42, .62, .80)]
    used = [shop] if shop is not None else []; dx = R.choice(xs) if shop is None else (-w/2+.32 if shop > 0 else w/2-.32)
    if dr and (shop is None or w > 1.7): P += door(dx, .16, y=0, op=R.choice((0, .0, .5))); used.append(dx)
    for x in xs:
        if all(abs(x-u) > .55 for u in used): P += window(x, .42, .26, .42, kind=1, lit=False)
    for fl in range(1, floors):
        z = fl*fh; st = style[fl-1] if style else R.choice(('b', 'w', 'w', 'j', 'v'))
        if st == 'j' and n >= 2: c = R.choice((-1, 1))*w*.16; P += balcony(c, z+.14, min(w*.46, 1.0), posts=4)+[q for x in xs if abs(x-c) > w*.23+.22 for q in window(x, z+.22, kind=0, op=R.uniform(.5, 1.6))]
        elif st == 'b': P += balcony(0, z+.10, w*.90, posts=max(4, int(w/.36)), d=.28, m=D_, wood=True, back=False, h=.70)+[q for x in xs for q in opening(x, z+.13, .27, .60, 0, 0, .03, .03, G_ if R.random() < .7 else K_)+shutters(x, z+.13, .27, .44, 0, R.uniform(.6, 1.5))]
        elif st == 'v': P += [q for x in xs for q in window(x, z+.22, .30, .50, kind=1)]
        else: P += [q for x in xs for q in window(x, z+.22, kind=R.choice((0, 0, 2)), op=R.uniform(.3, 1.7))]
    P += chajja(0, H+.03, w+.10, .16, 0, T_, .04)+parapet(-w/2, w/2, H+.02, .03, .22, T_ if R.random() < .6 else W_, R.choice((0, 0, 1, 2)))
    for q in (-1, 1): P += [bx(T_, .045, d, .24, q*(w/2-.02), d/2, H+.12)]
    if (top if top is not None else R.random() < .55): k = R.choice((-1, 1)); P += [bx(W_, w*.42, d*.5, .62, k*w*.25, d*.62, H+.31), bx(T_, w*.48, d*.56, .05, k*w*.25, d*.62, H+.63)]+window(k*w*.25, H+.10, .22, .36, y=d*.37, kind=1)
    pipe = w/2-.07; P += [(*tube_d(np.array([(pipe, -.03, .1), (pipe, -.03, H)]), .018, 6), D_)]
    return build('house', P, mats, loc=loc, rot=(0, 0, rot), scale=s)
def dome(m, x, y, z, r, ribs=16, fin=A_, h=1.0):
    v, f = lathe_d([(r*1.12, 0), (r*1.12, r*.08), (r*.96, r*.12), (r*1.03, r*.38*h), (r*.98, r*.62*h), (r*.80, r*.92*h), (r*.48, r*1.16*h), (r*.16, r*1.30*h), (r*.07, r*1.38*h)], ribs*2); v = np.array(v); a = np.arctan2(v[:, 1], v[:, 0]); v[:, :2] *= (1+.035*np.cos(a*ribs))[:, None]; k = lathe_d([(r*.02, 0), (r*.12, r*.05), (r*.05, r*.14), (r*.10, r*.24), (r*.03, r*.34), (r*.005, r*.58)], 10); return [(v+np.array([x, y, z]), f, m), (np.array(k[0])+np.array([x, y, z+r*1.36*h]), k[1], fin)]
def chhatri(m, x, y, z, r, h=.62, n=8, dm=None):
    P = [(np.array(lathe_d([(r*1.18, 0), (r*1.18, .05), (r*1.05, .07)], n)[0])+np.array([x, y, z]), lathe_d([(1, 0), (1, 1), (1, 2)], n)[1], m)]; A = [TAU*(i+.5)/n for i in range(n)]; P += [col_d(m, x+r*.88*math.cos(a), y+r*.88*math.sin(a), z+.06, h, r*.075, 8) for a in A]
    for a, b in zip(A, A[1:]+A[:1]):
        p, q = np.array([math.cos(a), math.sin(a)])*r*.90, np.array([math.cos(b), math.sin(b)])*r*.90; O = outline(.96, .55, 3, 12); k = len(O); L = np.linalg.norm(q-p); V = [(*(np.array([x, y])+(p+q)/2+(q-p)*o[0]), z+h+.06-L*.62+o[1]*L*.98) for o in O]+[(*(np.array([x, y])+(p+q)/2+(q-p)*o[0]), z+h+.07) for o in O]; P.append((V, [(i, i+1, k+i+1, k+i) for i in range(k-1)], m))
    v, f = lathe_d([(r*.9, 0), (r*1.42, -.05), (r*1.42, -.03), (r*1.02, .05), (r*.98, .10)], n*2); P.append((np.array(v)+np.array([x, y, z+h+.09]), f, m)); return P+dome(dm if dm is not None else m, x, y, z+h+.17, r*.86)
def tower(m, x, y, z0, h, r, crown=True, flutes=0, dm=None, wins=2, bands=4):
    pr = [(r*1.10, 0), (r*1.10, h*.03), (r*1.0, h*.05)]
    for i in range(1, bands+1): zz = h*i/(bands+1); pr += [(r*(1-.03*i/bands), zz-.03), (r*1.055, zz-.02), (r*1.055, zz+.02), (r*(1-.03*i/bands), zz+.03)]
    pr += [(r*.97, h*.97), (r*1.04, h)]; v, f = lathe_d(pr, 48); v = np.array(v)
    if flutes: a = np.arctan2(v[:, 1], v[:, 0]); v[:, :2] *= (1+.10*np.abs(np.cos(a*flutes/2))**.5-.05)[:, None]
    P = [(v+np.array([x, y, z0]), f, m)]; z = z0+h
    if crown:
        P += [(np.array(lathe_d([(r*.95, -.16), (r*1.10, -.12), (r*1.30, 0), (r*1.34, .02), (r*1.34, .06), (r*1.0, .07)], 40)[0])+np.array([x, y, z]), lathe_d([(1, i) for i in range(6)], 40)[1], T_)]; n = max(12, int(r*42))
        for i in range(n): a = TAU*i/n; P += [bx(T_, .05, .05, .10, x+r*1.18*math.cos(a), y+r*1.18*math.sin(a), z-.07), bx(T_, .035, .035, .16, x+r*1.30*math.cos(a), y+r*1.30*math.sin(a), z+.13)]
        P.append((np.array(lathe_d([(r*1.26, .20), (r*1.35, .20), (r*1.35, .235), (r*1.26, .235)], 40)[0])+np.array([x, y, z]), lathe_d([(1, i) for i in range(4)], 40)[1], T_))
    if wins: P += [q for k in range(wins) for a in (-.55, .55) for q in [(*xf(merge(opening(0, 0, r*.32, r*.75, 0, 0, .025, .03, K_ if k else G_))[:2], (x+r*1.0*math.sin(a), y-r*1.0*math.cos(a), z0+h*(.62-.30*k)), (0, 0, a)), G_ if k == 0 else K_)]]
    return P
def ground_plan(r): p = [(1, .34), (.90, .34), (.90, .62), (.74, .62), (.74, .74), (.62, .74), (.62, .90), (.34, .90), (.34, 1)]; Q = []; [Q.extend([(r*(a*c-b*s), r*(a*s+b*c)) for a, b in p]) for c, s in ((1, 0), (0, 1), (-1, 0), (0, -1))]; return np.array(Q)
def spire(m, x, y, z, r, h, lean=0, side=True, fin=A_, n=26):
    """nagara shikhara: stepped plan, curving ribbed tower, ring stone, pot finial"""
    G = ground_plan(1); k = len(G); V = []; 
    for i in range(n):
        u = i/(n-1); q = r*(1-u**1.9*.72)*(1.0 if i % 2 else .955); V += [(a*q, b*q, u*h) for a, b in G]
    F = grid_faces(n, k, True)+[tuple(range((n-1)*k, n*k))]; P = [(V, F, m)]; t = r*.30; am = lathe_d([(t*.7, 0), (t*1.25, t*.18), (t*1.25, t*.42), (t*.7, t*.6)], 28); av = np.array(am[0]); a = np.arctan2(av[:, 1], av[:, 0]); av[:, :2] *= (1+.07*np.cos(a*14))[:, None]; P.append((av+np.array([0, 0, h]), am[1], m)); kl = lathe_d([(t*.2, 0), (t*.62, t*.35), (t*.62, t*.65), (t*.18, t*1.0), (t*.30, t*1.2), (t*.04, t*2.0)], 12); P.append((np.array(kl[0])+np.array([0, 0, h+t*.6]), kl[1], fin))
    if side:
        for j in range(4):
            a = j*pi/2; P += [(np.array(v)+np.array([math.cos(a)*r*.62, math.sin(a)*r*.62, 0]), f, mm) for v, f, mm in spire(m, 0, 0, 0, r*.50, h*.58, 0, False, fin, 16)]
            a += pi/4; P += [(np.array(v)+np.array([math.cos(a)*r*.86, math.sin(a)*r*.86, 0]), f, mm) for v, f, mm in spire(m, 0, 0, 0, r*.30, h*.36, 0, False, fin, 12)]
    if lean or x or y or z: P = [(*xf((v, f), (x, y, z), (0, lean, 0)), mm) for v, f, mm in P]
    return P
def temple(loc, rot=0, r=.8, h=2.6, col='p_terra', base=.8, lean=0, fin='brass'):
    G = ground_plan(r*1.06); k = len(G); V = [(a*s, b*s, z) for s, z in ((1.10, 0), (1.10, .10), (1.0, .14), (1.0, base-.10), (1.09, base-.06), (1.09, base))  for a, b in G]; P = [(V, grid_faces(6, k, True)+[tuple(range(5*k, 6*k))], W_)]+spire(W_, 0, 0, base, r, h); P += opening(0, .12, r*.55, base*.74, -r*1.07, 5, .05, .06, G_)
    if lean: P = [(*xf((v, f), rot=(0, lean, 0)), m) for v, f, m in P]
    return build('temple', P, [M(col), M('trim'), M('woodd'), M('doorr'), M('dark9'), M('win7'), M(fin)], loc=loc, rot=(0, 0, rot))
def darbhanga(loc, rot=0):
    """the great sandstone palace: battered base, two pairs of clustered columns, crowned towers, clock-like tall tower, roof colonnade"""
    w, H = 7.2, 5.4; P = [bx(W_, w, 2.4, H, 0, 1.2, H/2), bx(T_, w+.08, .10, .10, 0, -.02, 1.55), bx(T_, w+.08, .12, .10, 0, -.02, 3.1), bx(T_, w+.08, .16, .10, 0, -.03, 4.35)]
    for i in range(6): P.append(bx(W_, w+.5-.08*i, .5-.08*i, .16, 0, -.0, .08+.16*i))
    for x in (-w/2+.35, w/2-.35): P += tower(W_, x, -.05, 0, H+.05, .58, wins=2, bands=5)+chhatri(T_, x, -.05, H+.12, .36, .44)
    for cx in (-1.15, 1.15):
        for q in (-.44, -.22, 0, .22, .44): P += tower(W_, cx+q, -.10-.12*math.cos(q*3), 0, H-.35, .135, crown=False, wins=0, bands=6)
        P += [(np.array(lathe_d([(.60, 0), (.66, .06), (.80, .16), (.80, .22), (.70, .24)], 36, 1, .72)[0])+np.array([cx, -.05, H-.42]), lathe_d([(1, i) for i in range(5)], 36)[1], T_)]+[bx(T_, .035, .035, .18, cx+.76*math.cos(a), -.05+.55*math.sin(a), H-.10) for a in np.linspace(-pi, 0, 15)]+[(*tube_d(np.array([(cx+.76*math.cos(a), -.05+.55*math.sin(a), H+.0) for a in np.linspace(-pi, 0, 24)]), .022, 6), T_)]
    P += opening(0, .95, .72, 1.42, -.02, 7, .10, .12, K_)+opening(0, .92, 1.02, 1.62, 0, 0, .05, .06, K_)+balcony(0, 3.18, 1.1, 0, .40, .86, posts=5)
    for x in (-2.35, 2.35): P += balcony(x, 3.18, .95, 0, .40, .86, posts=4)+window(x, 1.85, .34, .66, kind=0)+window(x, .75, .24, .42, kind=1, lit=False)
    for x in (-2.0, -2.7, 2.0, 2.7, -.45, 0, .45): P += opening(x, 4.52, .30, .56, 0, 3, .03, .04, G_)
    P += parapet(-w/2, w/2, H, -.02, .26, T_, 0)+[bx(W_, 3.6, 1.2, .90, .1, 1.3, H+.45), bx(T_, 3.8, 1.35, .06, .1, 1.3, H+.93)]
    for x in np.linspace(-1.5, 1.7, 8): P += opening(x, H+.14, .26, .56, .70, 0, .03, .04, G_)
    P += parapet(-1.7, 1.9, H+.95, .66, .16, T_, 1); x = 2.05; P += [bx(W_, .52, .52, 2.7, x, .75, H+1.35), bx(T_, .66, .66, .06, x, .75, H+1.75), bx(T_, .74, .74, .07, x, .75, H+2.7)]+opening(x, H+1.95, .24, .48, .49, 3, .03, .04, K_)+opening(x, H+1.15, .20, .38, .49, 0, .03, .04, K_)+chhatri(T_, x, .75, H+2.74, .26, .34)
    return build('darbhanga', P, [M('ghat'), M('trim'), M('woodd'), M('doorg'), M('dark9'), M('win7'), M('brass')], loc=loc, rot=(0, 0, rot))
def manmandir(loc, rot=0):
    """dark dressed stone with heavy bracketed balconies above a blind plinth"""
    w, H = 4.6, 4.5; P = [bx(W_, w, 2.2, H, 0, 1.1, H/2), bx(T_, w+.06, .10, .09, 0, -.02, 1.75)]+[q for x in np.linspace(-w/2+.15, w/2-.15, 13) for q in bracket(x, 1.72, 0, .24, .24)]+[bx(T_, w, .28, .05, 0, -.14, 1.76)]+rail(-w/2+.05, w/2-.05, 1.79, -.25, .22)
    P += balcony(-1.45, 2.55, 1.25, 0, .46, .92, posts=5)+balcony(.35, 2.55, .72, 0, .42, .86, posts=3)+balcony(1.65, 2.55, .72, 0, .42, .86, posts=3)
    for x in (-.45, 1.0, 2.1): P += window(x, 2.10, .22, .34, kind=1)
    for x in np.linspace(-1.9, 1.9, 7): P += opening(x, 3.80, .26, .42, 0, 3, .03, .03, K_ if x > 0 else G_)
    for x in (-1.6, .1, 1.6): P += window(x, .85, .26, .44, kind=1, lit=False)
    P += chajja(0, H, w+.1, .26, 0, T_, .06)+parapet(-w/2, w/2, H, 0, .28, T_, 1)+chhatri(T_, -w/2+.45, .5, H+.05, .34, .5)+chhatri(T_, w/2-.45, .5, H+.05, .34, .5); return build('manmandir', P, [M('ghat2'), M('trim'), M('woodd'), M('doorb'), M('dark9'), M('win7'), M('brass')], loc=loc, rot=(0, 0, rot))
def chetsingh(loc, rot=0):
    """red fort wall: great pointed gate, octagonal corner towers with domed kiosks, pavilion row on the roof"""
    w, H = 5.4, 3.7; P = [bx(W_, w, 2.4, H, 0, 1.2, H/2), bx(T_, w+.06, .12, .08, 0, -.03, 2.75), bx(W_, 2.0, .34, H+.32, 0, -.1, (H+.32)/2)]+opening(0, .30, .95, 1.75, -.27, 7, .10, .09, K_, pointed=.4)+opening(0, .26, 1.30, 2.05, -.25, 0, .05, .06, W_, pointed=.4)
    for x in (-w/2, w/2): P += tower(W_, x, .1, 0, H+.1, .52, wins=2, bands=3)+chhatri(T_, x, .1, H+.18, .44, .62)
    for x in (-2.0, -1.45, 1.45, 2.0): P += opening(x, 1.0, .32, .74, 0, 5, .05, .05, K_, pointed=.3)+opening(x, 2.95, .26, .48, 0, 3, .03, .04, G_)
    for x in (-.6, 0, .6): P += opening(x, H-.62, .26, .52, -.27, 3, .03, .04, G_)
    P += parapet(-w/2+.5, w/2-.5, H, 0, .26, T_, 1)+parapet(-1, 1, H+.32, -.27, .22, T_, 1)
    for x in (-.62, 0, .62): P += chhatri(T_, x, .35, H+.34, .27, .40)
    return build('chetsingh', P, [M('fort'), M('fort2'), M('woodd'), M('doorr'), M('dark9'), M('win7'), M('brass')], loc=loc, rot=(0, 0, rot))
def gateway(loc, rot=0, w=2.7, H=3.6, dep=2.0, aw=1.05, ah=1.95):
    """building pierced by the vaulted passage that joins the lanes to the river steps"""
    O = outline(aw, ah, 0, 18, .15); n = len(O); P = []
    for y, sg in ((0, 1), (dep, -1)):   # both faces, with the arch cut out
        top = [(max(-w/2, min(w/2, a*2.2)), H) for a, b in O]; V = [(a, y, b) for a, b in O]+[(-w/2, y, 0)]+[(-w/2, y, ah*.5)]+[(-w/2, y, H)]; E = [(-w/2, 0), (-w/2, H*.5), (-w/2, H)]+[(t, H) for t in np.linspace(-w/2, w/2, n-4)[1:-1]]+[(w/2, H), (w/2, H*.5), (w/2, 0)]; V = [(a, y, b) for a, b in O]+[(a, y, b) for a, b in E]; m = min(len(O), len(E)); P.append((V, [(i, i+1, n+i+1, n+i) for i in range(m-1)], W_)); fr = opening(0, 0, aw, ah, 0, 0, .09, .07, K_, pointed=.15)[0]; v = np.array(fr[0], float); v = v if sg > 0 else v*np.array([-1, -1, 1])+np.array([0, dep, 0]); P.append((v, fr[1], T_))
    P.append(([(a, 0, b) for a, b in O]+[(a, dep, b) for a, b in O], [(i, i+1, n+i+1, n+i) for i in range(n-1)], W_)); P += [bx(W_, .02, dep, H, q*w/2, dep/2, H/2) for q in (-1, 1)]+[bx(W_, w, dep, .05, 0, dep/2, H)]+[bx(T_, aw+.02, .12, .05, 0, y, ah+.02) for y in (dep*.33, dep*.66)]
    for y, sg in ((0, 1), (dep, -1)):
        Q = balcony(0, ah+.46, 1.5, 0, .30, .78, posts=5)+chajja(0, H, w+.12, .2, 0, T_, .05)+parapet(-w/2, w/2, H, .0, .24, T_, 1)+[q for x in (-1.02, 1.02) for q in window(x, ah+.52, .22, .42, kind=1)]
        for v, f, mm in Q: v = np.array(v, float); P.append((v if sg > 0 else v*np.array([-1, -1, 1])+np.array([0, dep, 0]), f, mm))
    return build('gateway', P, [M('ghat'), M('trim'), M('woodd'), M('doorb'), M('dark9'), M('win7'), M('brass')], loc=loc, rot=(0, 0, rot))
def toran(loc, w=1.62, H=2.15):
    """the carved lane-gate with the garland and bell that opens and closes the film (spans x, thickness along y)"""
    aw, ah = w-.42, 1.62; O = outline(aw, ah, 9, 36, .12); n = len(O); E = [(-w/2, 0), (-w/2, H*.4), (-w/2, H)]+[(t, H) for t in np.linspace(-w/2, w/2, n-4)[1:-1]]+[(w/2, H), (w/2, H*.4), (w/2, 0)]; P = []; t = .16
    for y in (-t/2, t/2): P.append(([(a, y, b) for a, b in O]+[(a, y, b) for a, b in E], [(i, i+1, n+i+1, n+i) for i in range(n-1)], W_))
    P.append(([(a, -t/2, b) for a, b in O]+[(a, t/2, b) for a, b in O], [(i, i+1, n+i+1, n+i) for i in range(n-1)], T_)); P += [bx(T_, w+.16, t+.12, .07, 0, 0, H), bx(T_, w+.06, t+.06, .05, 0, 0, H-.09), bx(W_, w*.8, t*.8, .22, 0, 0, H+.14), bx(T_, w*.88, t+.06, .05, 0, 0, H+.27)]
    for q in (-1, 1):
        P += [col_d(T_, q*(aw/2+.085), y, .12, ah*.74, .042, 12) for y in (-t/2-.03, t/2+.03)]+[bx(T_, .19, t+.20, .13, q*(aw/2+.09), 0, .065)]
        for y in (-t/2-.012, t/2+.012): v, f = lathe_d([(.085, 0), (.085, .014), (.055, .020), (.050, .008), (.02, .03)], 18); P.append((*xf((v, f), (q*w*.33, y, H-.32), (pi/2 if y < 0 else -pi/2, 0, 0)), T_))
    return build('toran', P, [M('p_terra'), M('trim'), M('woodd'), M('doorb'), M('dark9'), M('win7'), M('brass')], loc=loc)
# ---- things that hang, float and stand on the steps ----
def garland_pts(a, b, sag, n=26): t = np.linspace(0, 1, n); return np.array(a)*(1-t)[:, None]+np.array(b)*t[:, None]-np.array([0, 0, 1])*(4*sag*t*(1-t))[:, None]
_BL = {}
def bloom_mesh(k='mari7', r=.034, lod=2):
    key = (k, round(r, 4), lod)
    if key not in _BL:
        if lod == 2: parts = [xf(petal_ring(13-2*i, r*(1.05-.17*i), r*.30, r*(.10+.20*i), r*(.02+.20*i), .10, i*.5, 2)) for i in range(4)]+[xf(petal_ring(11-2*i, r*(.98-.17*i), r*.30, r*(.10+.20*i), r*(.02+.18*i), .10, i*.5+.2, 2), rot=(pi, 0, 0)) for i in range(3)]; v, f, _ = merge(parts)
        else: v, f = ball_d((r, r, r*.8), 8); v = np.array(v); v *= (1+.16*np.sin(np.arange(len(v))*2.4))[:, None]
        o = add('bl', v, f, M(k)); _BL[key] = o.data; bpy.data.objects.remove(o)
    return _BL[key]
class Garland:
    """string of separate blossoms that swings; hang=True hangs straight down from a"""
    def __init__(s, a, b, sag=.2, n=26, kinds=('mari7', 'mari8'), r=.034, lod=2, tail=0, ph=0):
        s.P = garland_pts(a, b, sag, n); s.ph = ph; s.n = n; R = random.Random(int(ph*100)+n); s.o = [inst(bloom_mesh(kinds[(i//3) % len(kinds)], r, lod), None, tuple(p), (R.uniform(0, 6), R.uniform(0, 6), R.uniform(0, 6)), R.uniform(.88, 1.12)) for i, p in enumerate(s.P)]; d = np.linalg.norm(np.array(b)-np.array(a)); s.hang = d < 1e-6 or tail; s.k = (4*np.linspace(0, 1, n)*(1-np.linspace(0, 1, n))) if not tail else np.linspace(0, 1, n)
    def set(s, T, wind=.02, push=(0, 0, 0)):
        for i, (o, p, k) in enumerate(zip(s.o, s.P, s.k)): o.location = (p[0]+k*(wind*math.sin(T*1.9+s.ph+k*1.2)+push[0]), p[1]+k*(wind*.8*math.sin(T*1.5+s.ph*2+k)+push[1]), p[2]+k*push[2])
def hull(L=2.4, B=.30, D=.26, n=26):
    """wooden river boat, raised pointed ends; returns outer shell parts with painted strakes"""
    U = np.linspace(-1, 1, n); prof = [(0, 0), (.42, .02), (.78, .22), (.95, .55), (1.0, .78), (1.04, 1.0)]; V = []
    for u in U:
        b = B*max(.02, (1-abs(u)**2.6))**.75; z0 = .10*abs(u)**3; rise = .20*abs(u)**3.2
        for sg in (-1, 1):
            for w_, h_ in (prof if sg > 0 else prof[::-1]): V.append((sg*b*w_, u*L/2*(1+.05*h_), z0+h_*D+rise*h_))
    m = len(prof)*2; F, mi = [], []
    for i in range(n-1):
        for j in range(m-1): F.append((i*m+j, i*m+j+1, (i+1)*m+j+1, (i+1)*m+j)); q = min(j, m-2-j); mi.append({0: 1, 1: 2, 2: 0, 3: 0, 4: 0, 5: 0}[q])
    return V, F, mi
class Boat:
    def __init__(s, loc, rot=0, L=2.4, cols=('boatb', 'boaty'), awn=False, rower=None, folk=0, seed=0, lamp=False):
        s.r = empty(loc, (0, 0, rot)); V, F, mi = hull(L, .30*L/2.4*1.05); a, b = [M(c) for c in cols]; o = add('hull', V, F, [b, a, M('boatv')], True, s.r, mi=mi); o.modifiers.new('s', 'SOLIDIFY').thickness = .022; P = [box_d(.52*k, .13, .022, (0, y*L/2, .20)) for y, k in ((-.62, .72), (-.3, .98), (.05, 1.02), (.40, .95), (.68, .66))]+[box_d(.36, L*.62, .012, (0, 0, .055))]; v, f, _ = merge(P); add('thw', v, f, M('boatw'), False, s.r); s.L = L; s.ph = seed*1.7; s.loc = loc; s.oar = []; s.lamp = None
        if awn:
            v = [(x, y, .80+.12*(1-(x/.30)**2)) for y in np.linspace(-.55, .55, 6) for x in np.linspace(-.30, .30, 7)]; o = add('awn', v, grid_faces(6, 7), M(awn), parent=s.r); o.modifiers.new('s', 'SOLIDIFY').thickness = .012; v, f, _ = merge([tube_d(np.array([(x, y, .18), (x, y, .82)]), .013, 6) for x in (-.27, .27) for y in (-.5, .5)]); add('awp', v, f, M('straw'), parent=s.r)
        for q in (-1, 1):
            e = empty((q*.29, .28*L/2, .27), parent=s.r); v, f, m_ = merge([(*tube_d(np.array([(-q*.18, 0, .06), (q*.62, 0, -.17)]), .012, 6), 0), (*box_d(.20, .07, .012, (q*.68, 0, -.19)), 0)]); add('oar', v, f, M('straw'), parent=e); s.oar.append((q, e))
        if lamp: ball(.030, M('flame'), (0, -.72*L/2, .50), 10, parent=s.r); tube(np.array([(0, -.72*L/2, .2), (0, -.72*L/2, .47)]), .01, M('iron'), 6, parent=s.r)
    def set(s, T, loc=None, rot=None, row=0, rock=1):
        x, y, z = loc or s.loc; s.r.location = (x, y, z+.018*rock*math.sin(T*1.5+s.ph)); r = s.r.rotation_euler; s.r.rotation_euler = (.022*rock*math.sin(T*1.25+s.ph)+.02*row*math.sin(T*3.1), .050*rock*math.sin(T*1.05+s.ph*2), rot if rot is not None else r[2])
        for q, e in s.oar: a = T*3.1; e.rotation_euler = (0, q*(.16-.16*row*max(-.6, math.sin(a))), q*.55*row*math.cos(a)+(0 if row else q*1.25))
def umbrella(loc, r=.62, h=1.05, tilt=.12, a=0, m='straw'):
    """the big bamboo-leaf parasol of the ghats"""
    v, f = lathe_d([(.01, .17), (r*.35, .125), (r*.72, .055), (r, -.03), (r*1.0, -.045), (r*.70, .035), (r*.33, .105), (.01, .15)], 30); v = np.array(v); an = np.arctan2(v[:, 1], v[:, 0]); v[:, 2] -= .018*np.abs(np.sin(an*8))*np.hypot(v[:, 0], v[:, 1])/r; e = empty(loc, (tilt*math.cos(a), tilt*math.sin(a), a)); add('umb', v, f, M(m), parent=e, loc=(0, 0, h)); tube(np.array([(0, 0, -.1), (0, 0, h+.15)]), .018, M('straw'), 7, parent=e); return e
