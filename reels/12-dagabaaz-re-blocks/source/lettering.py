"""lettering.py FRAMES TEXT_DIR OUT start end [stills] -> graded 1080x1920 film; every word is a board standing in the scene:
projected with the film's own camera, hidden by whatever stands in front of it, blown away as petals. NOTEXT=1 gives the clean film."""
import sys, json, os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np, cv2
import path
from path import S as ease_, camera, off
fr, tx, out, a, b = *sys.argv[1:4], int(sys.argv[4]), int(sys.argv[5]); only = [int(v) for v in sys.argv[6].split(',')] if len(sys.argv) > 6 else None
W, H, FPS = 1080, 1920, 30; cv2.setNumThreads(1); NOTEXT = os.environ.get('NOTEXT') == '1'; PS = 3.   # text pictures are drawn at 3x of 92 px type
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); vig = (1-.22*np.clip(((xx/W-.5)**2*1.5+(yy/H-.52)**2*1.15)*1.6, 0, 1)**1.2)[..., None]
rng = np.random.default_rng(1); grain = [cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), .8)[..., None]*.008 for _ in range(6)]
def grade(f, i):
    """rich night colour, lamp bloom, blur across the whips and a white blink on the beats"""
    T = i/FPS; x = f.astype(np.float32)/255; v = float(path.whip(T))
    if v > .02: n = max(3, int(620*v)) | 1; x = cv2.blur(x, (n, 1)); x = cv2.blur(x, (max(3, n//3) | 1, 1))
    s = cv2.resize(x, (W//8, H//8), interpolation=cv2.INTER_AREA); lum = s.max(2, keepdims=True); hot = s*np.clip((lum-.76)/.24, 0, 1); bl = cv2.resize(cv2.GaussianBlur(hot, (0, 0), 3)*.34+cv2.GaussianBlur(hot, (0, 0), 11)*.34, (W, H)); x = 1-(1-np.clip(x, 0, 1))*(1-np.clip(bl*np.array([.42, .70, 1.], np.float32), 0, 1)); x = x**.92; x = x+.34*x*(1-x)*(x-.40)*2.0; l = x.mean(2, keepdims=True); x = l+(x-l)*1.17
    k = float(path.flash(T)); x = x*(1-.92*k)+np.array([.86, .95, 1.], np.float32)*.92*k if k > .01 else x; return np.clip(x, 0, 1), i
COL = dict(ivory=(.88, .97, 1.), honey=(.30, .78, 1.), rose=(.80, .62, 1.), heart=(.16, .08, .86), night=(.36, .14, .10))   # BGR
class Word:
    def __init__(s, w):
        s.__dict__.update(dict(c='ivory', e='rise', swing=0)); s.__dict__.update(w); al = cv2.imread(f'{tx}/{s.id}_0.png', cv2.IMREAD_UNCHANGED)[..., 3]; r, c = np.where(al > 8); p = 40; al = al[r.min():r.max()+1, c.min():c.max()+1]; s.al = np.pad(al, p).astype(np.float32)/255; h, w_ = s.al.shape; s.h, s.w = h, w_
        l, R, lens = camera(s.ref); l = l-(off(s.ref) if s.swing else 0); f = lens/36*H; k = s.size/PS/f*s.depth; ctr = l+R @ np.array([(s.cx-W/2)/f*s.depth, -(s.cy-H/2)/f*s.depth, -s.depth]); s.ctr, s.R, s.k = ctr, R, k; q = np.random.default_rng(int(s.id[1:])); t = 15; ys, xs = np.mgrid[0:h:t, 0:w_:t]; s.t = t; m = [s.al[y:y+t, x:x+t].max() > .1 for y, x in zip(ys.ravel(), xs.ravel())]; s.tl = np.stack([ys.ravel()[m], xs.ravel()[m]], 1); s.rn = q.random((len(s.tl), 4))
    def picture(s, T):
        """the word itself: whole, or in petals while it leaves"""
        u = (T-(s.off-.32))/.32
        if u <= 0: return s.al, 1.
        o = np.zeros((s.h+260, s.w+420), np.float32); t = s.t
        for (y, x), r in zip(s.tl, s.rn):
            d = min(1., max(0., u*1.7-.7*(.75*x/s.w+.25*r[0]))); 
            if d >= 1: continue
            g = d*d; X, Y = int(210+x+g*(150+190*r[1])), int(130+y-g*(70+150*r[2])+30*np.sin(d*6+r[3]*6)*d); p = s.al[y:y+t, x:x+t]; n = max(2, int(t*(1-.65*d))); p = cv2.resize(p, (n, n), interpolation=cv2.INTER_AREA) if n < t else p
            hh, ww = p.shape; R = o[max(0, Y):Y+hh, max(0, X):X+ww]
            if R.shape == p.shape: np.maximum(R, p*(1-d*d*d), out=R)
        return o, 1.
    def board(s, T, shape, tc):
        """corner positions in the world"""
        u = T-s.on+.06; h, w = shape; dx = dy = rot = 0.; sc = 1.; A = 1.
        if s.e == 'swing': k = np.exp(-u*2.2); rot = .20*k*np.cos(u*7)+.045*np.sin(T*2.55); dy = -.35*s.h*(1-ease_(0, .3, u)); sc = .7+.3*ease_(0, .3, u)
        elif s.e == 'hang': dy = -2.2*s.h*(1-ease_(0, .55, u))**2; rot = .060*np.sin(T*2.2)
        elif s.e == 'beat': v = min(1., u/.28)-1; sc = max(.02, 1+2.9*v**3+1.9*v*v)*(1+.05*max(0, np.sin(T*2*np.pi*1.25))**3)
        elif s.e == 'jump': sc = .6+.4*ease_(0, .22, u); dy = -.30*s.h*abs(np.sin(T*8.6))*(u < 1.75); rot = .06*np.sin(T*9)
        else: v = ease_(0, .34, u); dy = .55*s.h*(1-v); sc = .86+.14*v
        P = np.array([(-w/2, -h/2), (w/2, -h/2), (w/2, h/2), (-w/2, h/2)])*sc; pv = -.9*s.h; c, q = np.cos(rot), np.sin(rot); P[:, 1] -= pv; P = np.stack([P[:, 0]*c-P[:, 1]*q, P[:, 0]*q+P[:, 1]*c+pv], 1)+(dx, dy); o = off(tc) if s.swing else 0
        return s.ctr+o+(P[:, :1]*s.R[:, 0]-P[:, 1:]*s.R[:, 1])*s.k, ease_(0, .20, u)
    def project(s, T, tc, shape):
        X, A = s.board(T, shape, tc); l, R, lens = camera(tc); q = (X-l) @ R; d = -q[:, 2]
        if d.min() < .15: return None
        f = lens/36*H; return np.stack([W/2+f*q[:, 0]/d, H/2-f*q[:, 1]/d], 1).astype(np.float32), A, d.mean()
    def draw(s, x, T, Z):
        if not s.on-.06 < T < s.off: return
        pic, _ = s.picture(T); h, w = pic.shape; src = np.float32([(0, 0), (w, 0), (w, h), (0, h)]); m = np.zeros((H, W), np.float32); n = 0; N = 1; p0 = s.project(T, T-.009, (h, w)); p1 = s.project(T, T+.009, (h, w))
        if p0 is None or p1 is None: return
        mv = np.abs(p0[0]-p1[0]).max(); N = int(np.clip(mv/5, 1, 14))
        for tc in np.linspace(T-.009, T+.009, N) if N > 1 else [T]:
            p = s.project(T, tc, (h, w))
            if p is None or p[0].min() < -6000 or p[0].max() > 7000: continue
            sz = np.linalg.norm(p[0][1]-p[0][0])/w; pc = pic
            if sz < .5: pc = cv2.GaussianBlur(pic, (0, 0), .35/max(sz, .05))
            m += cv2.warpPerspective(pc, cv2.getPerspectiveTransform(src, p[0]), (W, H), flags=cv2.INTER_LINEAR); n += 1
        if not n: return
        _, A, d = s.project(T, T, (h, w)); m = m/n*A
        if m.max() < .01: return
        r = np.where(m.max(1) > .004)[0]; y0, y1 = max(0, r[0]-70), min(H, r[-1]+70); R = slice(y0, y1); m = m[R]; vis = (Z[R] > d-.02).astype(np.float32); vis = cv2.GaussianBlur(vis, (0, 0), 1.1); sz = np.linalg.norm(p0[0][1]-p0[0][0])/w*PS; e = max(1, int(round(3.2*sz))); ex = m.copy()
        for j in range(1, e+1): ex = np.maximum(ex, np.roll(np.roll(m, j, 0), j//2, 1))
        lit = s.c != 'night'; sh = np.clip(cv2.GaussianBlur(m, (0, 0), 20)*1.15+cv2.GaussianBlur(np.roll(m, 7, 0), (0, 0), 6)*.6, 0, .74)*vis; y = x[R]
        y = y*(1-sh[..., None]*np.array([.80, .88, .92], np.float32)) if lit else 1-(1-y)*(1-sh[..., None]*.35); col = np.array(COL[s.c], np.float32); q = (ex*vis*.92)[..., None]; y = y*(1-q)+q*(col*np.array([.42, .30, .34], np.float32) if lit else col*.5+.35); rim = cv2.GaussianBlur(cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11) if s.c == 'heart' else (7, 7))), (0, 0), .8)*vis; q = rim[..., None]*(1. if s.c == 'heart' else .8); y = y*(1-q)+q*np.array([.84, .95, 1.] if s.c == 'heart' else [.22, .08, .12], np.float32); q = (m*vis)[..., None]; g = np.clip((np.arange(y0, y1)-r[0])/max(1, r[-1]-r[0]), 0, 1)[:, None, None].astype(np.float32); y = y*(1-q)+q*np.clip(col*(1.06-.16*g), 0, 1); g_ = cv2.resize(cv2.GaussianBlur(cv2.resize(m*vis, (W//4, (y1-y0)//4)), (0, 0), 7), (W, y1-y0)); y = 1-(1-np.clip(y, 0, 1))*(1-np.clip(g_[..., None]*col*.38*(1-q), 0, 1)); x[R] = y
def load(i): im = cv2.resize(cv2.imread(f'{fr}/s1_{i:04d}.png'), (W, H), interpolation=cv2.INTER_LANCZOS4); return cv2.addWeighted(im, 1.45, cv2.GaussianBlur(im, (0, 0), 1.3), -.45, 0)
def depth(i):
    p = f'{fr}/s1_{i:04d}.npz'; z = np.load(p)['z'].astype(np.float32)/500; z = np.where(z > 130, 1e4, z); return cv2.resize(z, (W, H), interpolation=cv2.INTER_NEAREST)
if __name__ == '__main__':
    L = [] if NOTEXT else [Word(w) for w in json.load(open(f'{HERE}/../words.json'))['lines']]; os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
    if not only: enc = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-an', '-c:v', 'libx264', '-preset', 'medium', '-crf', '15', '-pix_fmt', 'yuv420p', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-g', '60', out], stdin=subprocess.PIPE)
    for i in only or range(a, b):
        T = i/FPS; x, _ = grade(load(i), i); act = [w for w in L if w.on-.06 < T < w.off]
        if act: Z = depth(i); [w.draw(x, T, Z) for w in sorted(act, key=lambda w: -w.depth)]
        y = (np.clip(x*vig+grain[(i//2) % 6], 0, 1)*255+.5).astype(np.uint8)
        if only: cv2.imwrite(f'{out}_{i:04d}.png', y)
        else: enc.stdin.write(y.tobytes())
    if not only: enc.stdin.close(); sys.exit(enc.wait())
