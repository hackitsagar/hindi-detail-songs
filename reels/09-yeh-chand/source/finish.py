"""finish.py CUES FRAMES_DIR TEXT_DIR OUT start end [stills]  -> graded 1080x1920 frames with lettering (same clay lettering and grade as the Banaras film)."""
import sys, json, os, subprocess
import numpy as np, cv2
cues, fr, tx, out, a, b = json.load(open(sys.argv[1])), *sys.argv[2:5], int(sys.argv[5]), int(sys.argv[6]); only = [int(v) for v in sys.argv[7].split(',')] if len(sys.argv) > 7 else None
NOTEXT, NOLYRICS = (os.environ.get(k) == '1' for k in ('NOTEXT', 'NOLYRICS'))   # clean plate
W, H, FPS, S = 1080, 1920, 30, 2; cv2.setNumThreads(1); CW, CH = 1080*S, 440*S; PITCH = 134
ease = lambda u: (lambda q: q*q*(3-2*q))(min(1., max(0., u)))
def back(u, k=1.4): u = min(1., max(0., u))-1; return 1+(k+1)*u**3+k*u*u
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); vig = (1-.24*np.clip(((xx/W-.5)**2*1.5+(yy/H-.52)**2*1.15)*1.6, 0, 1)**1.2)[..., None]
rng = np.random.default_rng(1); grain = [cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), .8)[..., None]*.009 for _ in range(6)]
def grade(f, i):
    x = f.astype(np.float32)/255; s = cv2.resize(x, (W//8, H//8), interpolation=cv2.INTER_AREA); bl = cv2.resize(cv2.GaussianBlur(np.clip(s-.80, 0, 1), (0, 0), 6), (W, H)); x = np.clip(x, 0, 1)**.88; x = x+.34*x*(1-x)*(x-.42)*2.0; l = x.mean(2, keepdims=True); x = l+(x-l)*1.06; x = x*np.array([1.02, 1.01, .995], np.float32); x = 1-(1-np.clip(x, 0, 1))*(1-np.clip(bl*np.array([.30, .45, .62], np.float32), 0, 1)); return x*vig+grain[(i//2) % 6]
IV, WA = (.84, .955, 1.), (.72, .93, 1.)
# id: screen height of the block centre, arrival, colour (BGR), size
K_ = ('drift', 'breathe', 'rise', 'swing', 'drift', 'breathe', 'drift', 'swing', 'breathe', 'rise', 'drift', 'breathe', 'rise', 'drift', 'breathe', 'still')
ST = {f'L{i+1:02d}': (345, k, IV, 1.44) for i, k in enumerate(K_)}
# the optical finder: only while we look through their eye. (from, to, patch focus keys: time -> px of double image)
FIN = [(0, 2.35, ((0, 34), (.18, 34), (.66, 0))), (17.95, 21.6, ((17.95, -30), (18.25, -30), (18.95, 0))), (24.75, 25.35, ((24.75, 14), (24.80, 14), (25.05, 0))), (49.15, 55.5, ((49.15, 40), (49.9, 22), (50.5, 13), (54.2, 13), (55.0, 0))), (57.0, 57.85, ((57.0, 0),))]
PX, PY, PW, PH_ = 540, 1165, 150, 96; BW, BH = 860, 574
def key(ks, T):
    if T <= ks[0][0]: return ks[0][1]
    for (a, u), (b, v) in zip(ks, ks[1:]):
        if T <= b: return u+(v-u)*ease((T-a)/(b-a))
    return ks[-1][1]
def _lines():
    m = np.zeros((H, W), np.float32); x0, x1, y0, y1 = PX-BW//2, PX+BW//2, PY-BH//2, PY+BH//2; c = 92
    for y in (y0, y1): cv2.line(m, (x0, y), (x1, y), .42, 2, cv2.LINE_AA)
    for x in (x0, x1): cv2.line(m, (x, y0), (x, y1), .42, 2, cv2.LINE_AA)
    for x, sx in ((x0, 1), (x1, -1)):
        for y, sy in ((y0, 1), (y1, -1)): cv2.line(m, (x, y), (x+sx*c, y), 1., 4, cv2.LINE_AA); cv2.line(m, (x, y), (x, y+sy*c), 1., 4, cv2.LINE_AA)
    return cv2.GaussianBlur(m, (0, 0), .9)
BL = _lines(); PM = np.zeros((H, W), np.float32); cv2.rectangle(PM, (PX-PW//2, PY-PH_//2), (PX+PW//2, PY+PH_//2), 1., -1); PM = cv2.GaussianBlur(PM, (0, 0), 2.2)[..., None]; WW = np.array([.80, .95, 1.], np.float32)
def finder(x, T):
    for a, b, ks in FIN:
        if a-1e-4 <= T < b-1e-4:
            d = key(ks, T); g = cv2.warpAffine(x, np.float32([[1, 0, d], [0, 1, 0]]), (W, H), borderMode=cv2.BORDER_REPLICATE); p = (.5*x+.5*g)*np.array([.90, 1.02, 1.08], np.float32)*1.12+.04; x = x*(1-PM)+p*PM; return x*(1-BL[..., None]*.80)+WW*BL[..., None]*.80
    return x
class Line:
    def __init__(s, l):
        s.id, s.s, s.e, s.words = l['id'], l['start'], l['end'], []; rows = l['text'].split('/'); s.n = len(rows); wd = l.get('words')
        for r, t in enumerate(rows):
            al = cv2.imread(f"{tx}/{s.id}_{r}.png", cv2.IMREAD_UNCHANGED)[..., 3].astype(np.float32)/255; c = np.where(al.max(0) > .02)[0]
            if wd: n = len(t.split()); gp = np.diff(c); cut = np.sort(np.argsort(gp)[::-1][:n-1]); L0 = np.r_[c[0], c[cut+1]]; R0 = np.r_[c[cut], c[-1]]; tm = wd[r]; assert len(tm) == n
            else: L0, R0, tm = [c[0]], [c[-1]], [s.s+.02]
            for x0, x1, t_ in zip(L0, R0, tm): x0 -= 4; x1 += 5; s.words.append((al[:, x0:x1], (x0+x1)/2, (220+PITCH*(r-(s.n-1)/2))*S, t_))
    def canvas(s, T):
        C = np.zeros((CH, CW), np.float32); st = ST[s.id][1]
        for i, (al, cx, cy, tm) in enumerate(s.words):
            u = T-tm+.10
            if u <= 0: continue
            dx = dy = rot = 0.; sx = sy = 1.; o = ease(u/.24); g = 1 if i % 2 else -1
            if st == 'swing': k = np.exp(-u*3.4); rot = 9*k*np.cos(u*7.5)*g; dy = -26*S*(1-ease(u/.4))
            elif st == 'step': k = 1-ease(u/.5); dx = 60*S*k; dy = -5*S*abs(np.sin(min(u, .8)/.8*2*np.pi))*(u < .8)
            elif st == 'pop': k = max(.02, back(u/.40, 1.7)); sx = sy = k
            elif st == 'drift': k = 1-ease(u/.7); dy = 28*S*k; dx = 1.5*S*np.sin(T*.9+i)
            elif st == 'breathe': k = 1-ease(u/.9); sx = sy = .94+.06*(1-k); o = ease(u/.5); dy = 1.5*S*np.sin(T*1.1+i*.6)
            elif st == 'rise': k = 1-ease(u/.6); dy = 60*S*k; o = ease(u/.4)
            elif st == 'still': k = 1-ease(u/.34); dy = 10*S*k
            h, w = al.shape; M = cv2.getRotationMatrix2D((w/2, h*.25 if st == 'swing' else h/2), rot, 1); M[0] *= sx; M[1] *= sy; M[:, 2] += [cx+dx-w/2*sx, cy+dy-h/2*sy]; C = np.maximum(C, cv2.warpAffine(al, M, (CW, CH), flags=cv2.INTER_AREA if sx < 1 else cv2.INTER_LINEAR)*o)
        return C
    def draw(s, x, T):
        if not s.s-.1 <= T < s.e: return x
        cy, _, colr, zoom = ST[s.id]; k = zoom/S; M = np.float32([[k, 0, W/2-CW/2*k], [0, k, cy-CH/2*k]]); A = cv2.warpAffine(s.canvas(T), M, (W, H), flags=cv2.INTER_AREA)
        if A.max() < .01: return x
        fade = ease((s.e-T)/.20); y0 = max(0, int(cy-300)); R = slice(y0, min(H, int(cy+300))); A = A[R]; ex = np.zeros_like(A); sg = zoom/1.5; d = 4 if zoom > .8 else 2
        for j in range(1, d+1): ex = np.maximum(ex, np.roll(np.roll(A, j, 0), j//2, 1))
        sh = np.clip(cv2.GaussianBlur(A, (0, 0), 18*sg)*1.0+cv2.GaussianBlur(np.roll(A, int(5*sg)+1, 0), (0, 0), 4*sg)*.55, 0, .72)*fade; y = x[R]*(1-sh[..., None]*np.array([.82, .90, .94], np.float32)); e = (ex*fade*.88)[..., None]; y = y*(1-e)+e*np.array([.10, .14, .36], np.float32); t_ = (A*fade)[..., None]; col = np.array(colr, np.float32)*(1.0-.10*np.clip((yy[R]-cy+80)/300, -.3, 1)[..., None]); x[R] = y*(1-t_)+t_*col; return x
def load(i): im = cv2.resize(cv2.imread(f'{fr}/s1_{i:04d}.png'), (W, H), interpolation=cv2.INTER_LANCZOS4); return cv2.addWeighted(im, 1.45, cv2.GaussianBlur(im, (0, 0), 1.3), -.45, 0)
if __name__ == '__main__':
    L = [] if NOTEXT else [Line(l) for l in cues['lines'] if not (NOLYRICS and l['id'][0] == 'L')]; os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
    if not only: enc = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-an', '-c:v', 'libx264', '-preset', 'medium', '-crf', '15', '-pix_fmt', 'yuv420p', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-g', '60', out], stdin=subprocess.PIPE)
    for i in only or range(a, b):
        T = i/FPS; x = finder(grade(load(i), i), T)
        for l in L: x = l.draw(x, T)
        y = (np.clip(x, 0, 1)*255+.5).astype(np.uint8)
        if only: cv2.imwrite(f'{out}_{i:04d}.png', y)
        else: enc.stdin.write(y.tobytes())
    if not only: enc.stdin.close(); sys.exit(enc.wait())
