"""One unbroken camera flight round one tree. Both the scene and the lettering read it.
A shot = (from, to, A, B); A/B = azimuth (0 front, + over screen left; it keeps growing as we circle the tree), distance, camera height, target x y z, lens, roll."""
import math, os
import numpy as np
pi = math.pi; A3 = lambda v: np.asarray(v, float); END = 51.1
def S(a, b, x): u = min(1., max(0., (x-a)/(b-a))); return u*u*(3-2*u)
def nrm(v): v = A3(v); return v/(np.linalg.norm(v)+1e-9)
def keys(T, *ks):
    if T <= ks[0][0]: return A3(ks[0][1])
    for (a, u), (b, v) in zip(ks, ks[1:]):
        if T <= b: return A3(u)+(A3(v)-A3(u))*S(a, b, T)
    return A3(ks[-1][1])
def P(f, r, z=0.): return A3((r*math.sin(f), r*math.cos(f), z))
OM, MS = A3((.585, -.495, .520)), .085              # his whole life, held in two palms: place and scale
def tom(s): return (s[0], s[1]/MS, (s[2]-OM[2])/MS, (s[3]-OM[0])/MS, (s[4]-OM[1])/MS, (s[5]-OM[2])/MS, s[6], s[7])
TP = 2*pi; AER = (.16, 7.4, 1.05, 0, 0, 1.55, 33, 0); AER2 = (AER[0]+TP, *AER[1:]); LIFE = (2.42, 1.58, .80, .55, -.54, .655, 44, 0)
SH = [(0, .05, AER, AER),
 (.98, 2.50, (.50, 1.90, .80, .21, .36, .78, 50, 0), (.40, 1.80, .80, .21, .36, .78, 50, 0)),
 (2.90, 4.65, (.04, 2.55, .86, 0, .25, .74, 48, 0), (-.06, 2.45, .84, 0, .25, .74, 48, 0)),
 (5.15, 6.75, (-1.02, 1.95, .98, .04, .32, .72, 44, 0), (-.80, 1.85, .94, .06, .32, .72, 44, 0)),
 (7.20, 8.75, (.46, 1.72, .74, .20, .36, .74, 46, 0), (.34, 1.62, .74, .20, .36, .74, 46, 0)),
 (9.15, 10.20, (.02, 2.75, .46, 0, .30, .68, 46, 0), (.05, 2.70, .48, 0, .30, .68, 46, 0)),
 (10.75, 12.70, (.62, 2.75, .70, *P(.62, .62, .70), 46, 0), (2.22, 2.70, .74, *P(2.22, .62, .70), 46, 0)),
 (13.02, 14.75, (2.36, 2.35, .72, *P(2.36, .74, .72), 46, 0), (2.30, 2.20, .74, *P(2.36, .74, .74), 46, 0)),
 (15.08, 16.05, (1.78, 1.55, .80, .33, -.76, .80, 54, 0), (1.74, 1.45, .80, .33, -.76, .80, 54, 0)),
 (16.55, 18.80, (.92, .98, .76, .66, -.44, .635, 38, 0), (1.02, .90, .72, .66, -.44, .625, 38, 0)),
 (19.40, 23.45, (2.30, 2.20, .84, .54, -.55, .70, 44, 0), LIFE),
 (23.45, 23.475, LIFE, LIFE), (23.475, 23.52, tom(LIFE), tom(LIFE)),          # no gap here: the change of scale must happen in one instant
 (27.20, 28.40, (1.92, 1.42, .82, .33, -.76, .84, 52, 0), (1.98, 1.36, .82, .33, -.76, .84, 52, 0)),
 (28.86, 31.42, (2.36, 2.25, .74, *P(2.36, .74, .74), 46, 0), (2.52, 2.12, .74, *P(2.36, .74, .74), 46, 0)),
 (31.98, 33.55, (TP-.14, 2.75, .74, .02, .62, .72, 46, 0), (TP+.04, 2.55, .72, .02, .62, .72, 46, 0)),
 (34.10, 35.70, (TP+.30, 1.62, .66, -.02, .80, .66, 48, 0), (TP+.18, 1.42, .66, -.03, .80, .68, 48, 0)),
 (36.12, 37.72, (TP-.80, 1.30, .80, .40, .86, .84, 52, 0), (TP-.86, 1.02, .80, .41, .86, .82, 54, 0)),
 (38.10, 40.75, (TP+.34, 2.40, .80, .05, .46, .73, 46, 0), (TP+.22, 2.30, .80, .05, .46, .73, 46, 0)),
 (41.25, 43.45, (TP-.02, 2.60, .80, 0, .28, .74, 46, 0), (TP+.02, 2.50, .80, 0, .28, .74, 46, 0)),
 (43.85, 46.25, (TP+.10, 2.20, .76, .05, .30, .75, 46, 0), (TP+.16, 1.80, .76, .10, .32, .76, 46, 0)),
 (46.72, 48.10, (TP+.24, 1.02, .77, .20, .37, .785, 60, 0), (TP+.30, .90, .77, .20, .37, .775, 60, 0)),
 (48.62, 49.72, (TP+.62, 1.06, .86, .27, .47, .665, 44, 0), (TP+.60, .98, .84, .27, .47, .655, 44, 0)),
 (51.05, 70, AER2, AER2)]
def cyl(T):
    for i, (a, b, A, B) in enumerate(SH):
        if T <= b:
            if T >= a: return A3(A)+(A3(B)-A3(A))*((T-a)/(b-a))
            p = SH[i-1]; u = (T-p[1])/(a-p[1]); u = u*u*u*(u*(6*u-15)+10); Q0, Q = A3(p[3]), A3(A); r = Q0+(Q-Q0)*u; r[1] = math.exp(math.log(Q0[1])*(1-u)+math.log(Q[1])*u)
            return r
    return A3(SH[-1][3])
def raw(T):
    az, d, cz, x, y, z, lens, roll = cyl(T); return A3((x+d*math.sin(az), y+d*math.cos(az), cz)), A3((x, y, z)), lens, roll
lo, hi = 23.6, 27.1
for _ in range(40): SWAP = (lo+hi)/2; lo, hi = (SWAP, hi) if cyl(SWAP)[1] > 4.0 else (lo, SWAP)
SWAP = round(SWAP*30-.5)/30+.5/30                    # between two frames: here the small world becomes the world
if os.environ.get('SWAPF'): SWAP = float(os.environ['SWAPF'])/30      # second pass of a few frames, for the soft hand-over (dissolve.py)
def camera(T, small=None):
    """location, 3x3 axes (right, up, back), lens; small = force the side of the change of scale"""
    l, t, lens, roll = raw(T); f = nrm(t-l); r = nrm(np.cross(f, (0, 0, 1))); u = np.cross(r, f); c, s = math.cos(roll), math.sin(roll); small = (23.475 < T < SWAP) if small is None else small
    if small and T > 23.475: w = min(1, (T-23.475)/(25.40-23.475)); l = OM+l*MS+A3((-.03862, -.03916, 0))*w*w*(3-2*w)      # the small world was held out to her: follow it
    return l, np.stack([r*c+u*s, u*c-r*s, -f], 1), lens
def off(T): return A3((0, 0, 0))
