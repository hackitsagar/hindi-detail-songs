"""compose.py CUES FRAMES_DIR TEXT_DIR OUT_DIR SCENE -> silent graded 1080x1920 segment. Scenes are time-stretched to the cue sheet, so
retiming lyrics never needs a 3D re-render. Join with: ffmpeg -f concat ... -c copy -an"""
import math, sys, json, subprocess, os, glob
import numpy as np, cv2
cues, fr, tx, out, k = json.load(open(sys.argv[1])), sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5])
W, H, FPS, SRC = 1080, 1920, cues['fps'], 15; cv2.setNumThreads(1)
st = [s['start'] for s in cues['scenes']]+[cues['duration']]; A0 = 0; a, b = round(st[k-1]*FPS), round(st[k]*FPS); N = b-a
S = 'frames'
ease = lambda u: (lambda q: q*q*(3-2*q))(min(1, max(0, u)))
def ld(sc, i):
    i = max(0, i); p = f'{S}/fr5n/s{sc}_{i:04d}.png'
    if not os.path.exists(p):
        p = f'{S}/fr5i/s{sc}_{i:04d}.png'
        while not os.path.exists(p): i -= 1; p = f'{S}/fr5i/s{sc}_{i:04d}.png'
    return cv2.imread(p).astype(np.float32)
def up2(g): g = cv2.resize(g, (W, H), interpolation=cv2.INTER_LANCZOS4); return np.clip(g*1.5-.5*cv2.GaussianBlur(g, (5, 5), 0), 0, 255)
EX, EY, B0, B1 = 540, 1190, 2.35, 3.20                                   # iris position on screen; seconds in s5 over which the reflection blooms
Y2, X2 = np.mgrid[0:H, 0:W].astype(np.float32); RR = np.hypot(X2-EX, Y2-EY); ED = np.clip(np.minimum(np.minimum(X2, W-1-X2), np.minimum(Y2, H-1-Y2))/330, 0, 1); ED = ED*ED*(3-2*ED); HALO = (1.55*ED*np.exp(-((X2-540)/520)**2-((Y2-1180)/560)**2)+.60)[..., None]
def world(i):
    r = cv2.imread(f'{S}/fr5w/s6_{min(182, max(72, i)):04d}.png').astype(np.float32); nv = np.median(r[600:1280, :12].reshape(-1, 3), 0); bx = np.zeros(r.shape[:2], bool); bx[(1090 if i < 130 else 1150):, :] = True
    bad = cv2.dilate((bx & (np.abs(r-nv).max(2) > 10) & (r.max(2) < 60)).astype(np.uint8), np.ones((7, 7), np.uint8)) > 0; r[bad] = nv; g = up2(r); m = np.clip((g[..., 0:1]-g[..., 2:3])/30, 0, 1)*np.clip((120-g.max(2, keepdims=True))/40, 0, 1); return np.clip(g*(1-m+m*HALO), 0, 255)
def frames(sc, n):
    for i in range(n):
        if i < A0-a and not NX: yield None; continue
        t = i/30
        if sc == 1: g = up2(ld(1, i)*(1+.45*(1-ease((t-3.7)/.9))))
        elif sc == 4 and t > 7.3:
            q = (7.3+(t-7.3)*.55)*30; j = int(q); g = up2(ld(4, j)*(1-q+j)+ld(4, j+1)*(q-j))
        elif sc == 5 and t >= B0:
            u = (t-B0)/(B1-B0)
            if u >= 1: g = world(i)
            else:
                e = u*u*(3-2*u); R = 58*math.exp(e*math.log(1750/58)); k = min(1, R/1150); f = up2(ld(5, i))
                wf = world(i).copy()
                for c_ in (0, 1, W-2, W-1): wf[:, c_] = np.median(np.lib.stride_tricks.sliding_window_view(np.pad(wf[:, c_], ((60, 60), (0, 0)), 'edge'), 121, 0), -1)
                w = cv2.warpAffine(wf, np.float32([[k, 0, EX-k*540], [0, k, EY*(1-k)]]), (W, H), flags=cv2.INTER_AREA if k > .5 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
                sf = 5+R*.10; m = np.clip((R-RR)/sf+.5, 0, 1)[..., None]*min(1, u/.12); ring = np.exp(-((RR-R)/(sf*.8))**2)[..., None]*.55*math.sin(math.pi*min(1, u*1.05)); g = np.clip(f*(1-m)+w*m+ring*np.float32([120, 190, 255]), 0, 255)
        else: g = up2(ld(sc, i))
        yield g
NX = False
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); vig = 1-.30*np.clip(((xx/W-.5)**2*1.5+(yy/H-.52)**2*1.15)*1.6, 0, 1)**1.2
top = 1-.30*np.exp(-((yy-385)/210)**2); mult = (vig*top)[..., None]
rng = np.random.default_rng(1); grain = [cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), .8)[..., None]*.011 for _ in range(6)]
def grade(f, i):
    x = f.astype(np.float32)/255; s = cv2.resize(x, (W//8, H//8), interpolation=cv2.INTER_AREA); hi = np.clip(s-.72, 0, 1); bl = cv2.resize(cv2.GaussianBlur(hi, (0, 0), 7), (W, H))
    x = x*1.07; x = x+.42*x*(1-x)*(x-.42)*2.0; l = x.mean(2, keepdims=True); x = l+(x-l)*1.14; x = 1-(1-np.clip(x, 0, 1))*(1-np.clip(bl*.9, 0, 1)); return x*mult+grain[(i//2) % 6]
ease_ = lambda u: (lambda q: q*q*(3-2*q))(min(1, max(0, u)))
class Line:
    def __init__(s, l):
        s.s, s.e = l['start']*FPS, l['end']*FPS; s.rows = []; s.t = l['rows']
        for r, t in enumerate(l['text'].split('/')):
            im = cv2.imread(f"{tx}/{l['id']}_{r}.png", cv2.IMREAD_UNCHANGED); al = im[..., 3].astype(np.float32)/255; c = np.where(al.max(0) > .02)[0]; s.rows.append((al, c[0], c[-1]))
        s.y0 = 385-58*len(s.rows)-52+l.get('dy', 0)
        w = max(r[2]-r[1] for r in s.rows)*.5; xs = np.linspace(540-w/2, 540+w/2, 90); s.th = np.stack([xs, s.y0+116*len(s.rows)+76+4.5*np.sin((xs-540)/26)*np.sin((xs-540+w/2)/w*np.pi)], 1)
    def draw(s, x, f):
        if not s.s-3 <= f < s.e: return x
        fade = ease((s.e-f)/(.32*FPS)); A = np.zeros((H, W), np.float32); T = np.zeros((H, W), np.float32)
        for r, (al, c0, c1) in enumerate(s.rows):
            u = f/FPS-s.t[r]+.10; g = min(1, max(0, u/.8)); fr_ = c0-90+(c1-c0+180)*(g*(2-g)); m = np.clip((fr_-np.arange(W))/90, 0, 1); y = s.y0+116*r+round(12*(1-ease(u/.9))); A[y:y+220] = np.maximum(A[y:y+220], al*m)
        q = ease((f/FPS-s.t[-1]-.5)/1.0); n = int(q*90)
        if n > 1: cv2.polylines(T, [np.round(s.th[:n]*16).astype(np.int32)], False, 1.0, 5, cv2.LINE_AA, 4)
        R = slice(150, 720); a = np.maximum(A, T)[R]; sh = np.clip(cv2.GaussianBlur(a, (0, 0), 14)*1.05+cv2.GaussianBlur(np.roll(a, 4, 0), (0, 0), 3.5)*.55, 0, .78)*fade
        z = x[R]*(1-sh[..., None]*np.array([.86, .92, .94], np.float32)); t = T[R][..., None]*fade; z = z*(1-t)+t*np.array(cues.get('accent_bgr', [.19, .16, .80]), np.float32); t = A[R][..., None]*fade; x[R] = z*(1-t)+t*np.array([.885, .955, 1.0], np.float32); return x
L = [Line(l) for l in cues['lines'] if l['start']*FPS < b and l['end']*FPS > a]; X = 9
NX = True
nxt = grade(next(frames(k+1, round(st[k+1]*FPS)-b)), b) if k < len(cues['scenes']) and glob.glob(f'{S}/fr5i/s{k+1}_0000.png') else None
NX = False
os.makedirs(out, exist_ok=True)
only = [int(v) for v in sys.argv[6].split(',')] if len(sys.argv) > 6 else None
if not only: enc = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-an', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-g', '60', f'{out}/seg{k}.mp4'], stdin=subprocess.PIPE)
for i, f in enumerate(frames(k, N)):
    if f is None or (only and i not in only): continue
    x = grade(f, a+i)
    if nxt is not None and i >= N-X: w = (i-(N-X)+1)/(X+1); x = x*(1-w)+nxt*w
    for l in L: x = l.draw(x, a+i)
    y = (np.clip(x, 0, 1)*255+.5).astype(np.uint8)
    if only: cv2.imwrite(f'{out}/c{k}_{i:04d}.png', y)
    else: enc.stdin.write(y.tobytes())
if not only: enc.stdin.close(); enc.wait()
