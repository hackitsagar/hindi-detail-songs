"""finish.py CUES FRAMES_DIR TEXT_DIR OUT start end [stills]  -> graded silent 1080x1920 frames with lyrics placed in the 3D space.
Words arrive exactly as they are sung on a plane with real scene depth, so people, posts and boats can pass in front. No frame interpolation."""
import sys, json, os, subprocess
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import path as PT
cues, fr, tx, out, a, b = json.load(open(sys.argv[1])), *sys.argv[2:5], int(sys.argv[5]), int(sys.argv[6]); only = [int(v) for v in sys.argv[7].split(',')] if len(sys.argv) > 7 else None
W, H, FPS, S = 1080, 1920, 30, 2; cv2.setNumThreads(1); CW, CH = 1080*S, 440*S; PITCH = 134
ease = lambda u: (lambda q: q*q*(3-2*q))(min(1., max(0., u)))
def back(u, k=1.4): u = min(1., max(0., u))-1; return 1+(k+1)*u**3+k*u*u
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); vig = (1-.24*np.clip(((xx/W-.5)**2*1.5+(yy/H-.52)**2*1.15)*1.6, 0, 1)**1.2)[..., None]
rng = np.random.default_rng(1); grain = [cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), .8)[..., None]*.009 for _ in range(6)]
def grade(f, i):
    x = f.astype(np.float32)/255; s = cv2.resize(x, (W//8, H//8), interpolation=cv2.INTER_AREA); bl = cv2.resize(cv2.GaussianBlur(np.clip(s-.80, 0, 1), (0, 0), 6), (W, H)); x = np.clip(x, 0, 1)**.93; x = x+.34*x*(1-x)*(x-.42)*2.0; l = x.mean(2, keepdims=True); x = l+(x-l)*1.06; x = x*np.array([1.05, 1.01, .985], np.float32); x = 1-(1-np.clip(x, 0, 1))*(1-np.clip(bl*.55, 0, 1)); return x*vig+grain[(i//2) % 6]
# per line: plane depth, screen height of the block centre, arrival, colour (BGR), size
ST = dict(L01=(1.9, 420, 'swing', (.80, .955, 1.), 1.30), L02=(1.7, 400, 'step', (.80, .955, 1.), 1.24), L03=(1.6, 400, 'pop', (.72, .93, 1.), 1.26), L04=(30, 430, 'drift', (.84, .955, 1.), 1.26), L05=(26., 430, 'breathe', (.90, .95, 1.), 1.24), L06=(26., 420, 'rise', (.88, .97, 1.), 1.26), L07=(2.6, 420, 'swing', (.84, .96, 1.), 1.30), L08=(2.4, 385, 'step', (.82, .955, 1.), 1.24)); FREE = ('L01', 'L03', 'L04', 'L05', 'L06', 'L07', 'L08')
class Line:
    def __init__(s, l):
        s.id, s.s, s.e, s.words = l['id'], l['start'], l['end'], []
        for r, t in enumerate(l['text'].split('/')):
            al = cv2.imread(f"{tx}/{s.id}_{r}.png", cv2.IMREAD_UNCHANGED)[..., 3].astype(np.float32)/255; c = np.where(al.max(0) > .02)[0]; n = len(t.split()); gp = np.diff(c); cut = np.sort(np.argsort(gp)[::-1][:n-1]); L0 = np.r_[c[0], c[cut+1]]; R0 = np.r_[c[cut], c[-1]]; assert n == 1 or gp[cut].min() > np.sort(gp)[::-1][n-1]+2, (s.id, r)
            for x0, x1, tm in zip(L0, R0, l['words'][r]): x0 -= 4; x1 += 5; s.words.append((al[:, x0:x1], (x0+x1)/2, (140+PITCH*r)*S, tm))
    def canvas(s, T):
        C = np.zeros((CH, CW), np.float32); st = ST[s.id][2]
        for i, (al, cx, cy, tm) in enumerate(s.words):
            u = T-tm+.10
            if u <= 0: continue
            dx = dy = rot = 0.; sx = sy = 1.; o = ease(u/.26); g = 1 if i % 2 else -1
            if st == 'swing': k = np.exp(-u*3.2); rot = 13*k*np.cos(u*7.5)*g+.35*np.sin(T*1.5+i); dy = -30*S*(1-ease(u/.4))
            elif st == 'step': k = 1-ease(u/.55); dx = 70*S*k; dy = -5*S*abs(np.sin(min(u, .8)/.8*2*np.pi))*(u < .8)
            elif st == 'pop': k = max(.02, back(u/.42, 2.1)); sx = sy = k; rot = 5*(1-ease(u/.5))*g; dy = -4*S*np.exp(-u*2)*abs(np.sin(u*9))
            elif st == 'drift': k = 1-ease(u/.8); dy = 34*S*k; dx = 2.5*S*np.sin(T*.9+i)
            elif st == 'breathe': k = 1-ease(u/1.1); sx = sy = .94+.06*(1-k); o = ease(u/.7); dy = 2.5*S*np.sin(T*1.1+i*.6)
            elif st == 'rise': k = 1-ease(u/.8); dy = 60*S*k; o = ease(u/.45)
            h, w = al.shape; M = cv2.getRotationMatrix2D((w/2, h*.25 if st == 'swing' else h/2), rot, 1); M[0] *= sx; M[1] *= sy; M[:, 2] += [cx+dx-w/2*sx, cy+dy-h/2*sy]; C = np.maximum(C, cv2.warpAffine(al, M, (CW, CH), flags=cv2.INTER_AREA if sx < 1 else cv2.INTER_LINEAR)*o)
        if s.id == 'L04': gy, gx = np.mgrid[0:CH, 0:CW].astype(np.float32); C = cv2.remap(C, gx+1.0*S*np.sin(gy/46/S+T*2.2), gy+2.2*S*np.sin(gx/(120*S)-T*1.9), cv2.INTER_LINEAR)
        return C
    def draw(s, x, T, z):
        if not s.s-.1 <= T < s.e: return x
        D, cyp, _, colr, zoom = ST[s.id]; zoom *= 1.28; l, t, f = PT.cam(T); F = f/36*H; yaw = .05*np.sin(T*.7)+(.10 if D < 5 else 0)*np.sin((T-s.s)/(s.e-s.s)*np.pi-np.pi/2); P = []; ax = np.array([np.cos(yaw), np.sin(yaw)]); px = D/F
        for X, Y in ((0, 0), (CW, 0), (CW, CH), (0, CH)): u, v = (X/S-540)*zoom*px, (Y/S-207)*zoom*px; q = D+ax[1]*u; P.append((W/2+ax[0]*u/q*F, cyp+v/q*F, q))
        Hm = cv2.getPerspectiveTransform(np.float32([(0, 0), (CW, 0), (CW, CH), (0, CH)]), np.float32([p[:2] for p in P])); A = cv2.warpPerspective(s.canvas(T), Hm, (W, H), flags=cv2.INTER_AREA)
        if A.max() < .01: return x
        fade = ease((s.e-T)/(.30 if s.id in ('L02', 'L05', 'L08') else .18)); R = slice(110, 760)
        vis = np.ones((650, W), np.float32) if z is None or s.id in FREE else cv2.GaussianBlur(np.clip((z[R]-D)/(.05*D)+1, 0, 1), (0, 0), 1.2)
        if vis is not None and s.id not in FREE: vis = np.maximum(vis, 0.)
        if s.id == 'L02' and T > 4.6:   # the shop board falls out of focus behind the words, then sharpens as they leave
            q = x[R]; red = ((q[..., 2] > .28) & (q[..., 1] < .45*q[..., 2]) & (q[..., 0] < .45*q[..., 2])).astype(np.uint8); red = cv2.morphologyEx(red, cv2.MORPH_CLOSE, np.ones((41, 41), np.uint8)); red = np.clip(cv2.GaussianBlur(red.astype(np.float32), (0, 0), 10)*1.3-.15, 0, 1); near = np.clip(cv2.GaussianBlur(A[R], (0, 0), 45)*5, 0, 1); m = (red*near*fade*ease((T-4.6)/.2)*vis)[..., None]; x[R] = q*(1-m)+cv2.GaussianBlur(q, (0, 0), 13)*m
        A = A[R]*vis; ex = np.zeros_like(A)
        for j in range(1, 5): ex = np.maximum(ex, np.roll(np.roll(A, j, 0), j//2, 1))
        sh = np.clip(cv2.GaussianBlur(A, (0, 0), 18)*1.0+cv2.GaussianBlur(np.roll(A, 5, 0), (0, 0), 4)*.55, 0, .72)*fade*vis; y = x[R]*(1-sh[..., None]*np.array([.82, .90, .94], np.float32)); e = (ex*fade*.88)[..., None]; y = y*(1-e)+e*np.array([.10, .14, .36], np.float32); t_ = (A*fade)[..., None]; col = np.array(colr, np.float32)*(1.0-.10*((yy[R]-330)/300)[..., None]); x[R] = y*(1-t_)+t_*col; return x
def load(i):
    im = cv2.imread(f'{fr}/s1_{i:04d}.png'); k = f'{fr}/ghat/s1_{i:04d}.png'   # 28.6-29.4 s: the riverside houses leave the set, their shadow lifts slowly
    if os.path.exists(k): u = (i-857)/25; u = u*u*(3-2*u); im = cv2.addWeighted(cv2.imread(k), 1-u, im, u, 0)
    im = cv2.resize(im, (W, H), interpolation=cv2.INTER_LANCZOS4); return cv2.addWeighted(im, 1.45, cv2.GaussianBlur(im, (0, 0), 1.3), -.45, 0)
# her eyes open into the river: a slow lap dissolve seen through moving water (overlap frames 3000+i, camera of the stall shot)
X0, X1 = 300, 315
def eyes(i, river):
    p = f'{fr}/s1_{3000+i:04d}.png'; face = river
    if not X0 <= i < X1: return river
    if i >= 306:
        if not os.path.exists(p): return river
        face = load(3000+i)
    else:
        q = f'{fr}/s1_{4000+i:04d}.png'
        if not os.path.exists(q): return river
        river = load(4000+i)
    u = (i-X0+1)/(X1-X0+1); w = 7*np.sin(np.pi*u); mx, my = xx+w*np.sin(yy/21+i*.45), yy+w*.7*np.sin(xx/33+yy/90+i*.35); mx, my = mx.astype(np.float32), my.astype(np.float32); A = cv2.remap(face.astype(np.float32), mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); B = cv2.remap(river.astype(np.float32), mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); m = u*u*(3-2*u); m = np.clip(m+(B.mean(2)/255-.4)*.5*np.sin(np.pi*u), 0, 1)[..., None]; return A*(1-m)+B*m
if __name__ == '__main__':
    L = [Line(l) for l in cues['lines'] if 'words' in l]; os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
    if not only: enc = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-an', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-g', '60', out], stdin=subprocess.PIPE)
    for i in only or range(a, b):
        x = grade(eyes(i, load(i)), i); n = f'{fr}/s1_{i:04d}.npz'; T = i/FPS; z = None
        if any(l.s-.1 <= T < l.e for l in L) and os.path.exists(n): z = cv2.resize(np.load(n)['z'].astype(np.float32)/500, (W, H), interpolation=cv2.INTER_LINEAR)
        for l in L: x = l.draw(x, T, z)
        y = (np.clip(x, 0, 1)*255+.5).astype(np.uint8)
        if only: cv2.imwrite(f'{out}_{i:04d}.png', y)
        else: enc.stdin.write(y.tobytes())
    if not only: enc.stdin.close(); sys.exit(enc.wait())
