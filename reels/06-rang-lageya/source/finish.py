"""finish.py CUES FRAMES_DIR TEXT_DIR OUT start end [stills]  -> graded silent 1080x1920 frames with lyrics placed in the 3D space.
Words live on a plane in front of / behind real scene depth, turn with the camera, and arrive as they are sung. No frame interpolation."""
import sys, json, os, subprocess
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import path as PT
cues, fr, tx, out, a, b = json.load(open(sys.argv[1])), *sys.argv[2:5], int(sys.argv[5]), int(sys.argv[6]); only = [int(v) for v in sys.argv[7].split(',')] if len(sys.argv) > 7 else None
W, H, FPS, S = 1080, 1920, 30, 2; cv2.setNumThreads(1); CW, CH = 1080*S, 400*S; PITCH = 122; ZOOM = 1.32   # canvas units; ZOOM = size on screen
ease = lambda u: (lambda q: q*q*(3-2*q))(min(1., max(0., u)))
def back(u, k=1.4): u = min(1., max(0., u))-1; return 1+(k+1)*u**3+k*u*u
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); vig = (1-.26*np.clip(((xx/W-.5)**2*1.5+(yy/H-.52)**2*1.15)*1.6, 0, 1)**1.2)[..., None]
rng = np.random.default_rng(1); grain = [cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), .8)[..., None]*.010 for _ in range(6)]
def grade(f, i):
    x = f.astype(np.float32)/255; s = cv2.resize(x, (W//8, H//8), interpolation=cv2.INTER_AREA); bl = cv2.resize(cv2.GaussianBlur(np.clip(s-.74, 0, 1), (0, 0), 7), (W, H)); x = x*1.05; x = x+.40*x*(1-x)*(x-.42)*2.0; l = x.mean(2, keepdims=True); x = l+(x-l)*1.10; x = 1-(1-np.clip(x, 0, 1))*(1-np.clip(bl*.8, 0, 1)); return x*vig+grain[(i//2) % 6]
DEPTH = dict(L01=4.4, L02=.5, L04=1.9, L05=26., L06=7., L07=4.2, L08=1.7); STYLE = dict(L01='drift', L02='stone', L04='bloom', L05='rise', L06='wave', L07='turn', L08='paint')
class Line:
    def __init__(s, l):
        s.id, s.s, s.e, s.words = l['id'], l['start'], l['end'], []
        for r, t in enumerate(l['text'].split('/')):
            al = cv2.imread(f"{tx}/{s.id}_{r}.png", cv2.IMREAD_UNCHANGED)[..., 3].astype(np.float32)/255; c = np.where(al.max(0) > .02)[0]; cut = np.where(np.diff(c) > 11*S)[0]; L0 = np.r_[c[0], c[cut+1]]; R0 = np.r_[c[cut], c[-1]]; n = len(t.split()); assert len(L0) == n, (s.id, r, len(L0), n)
            for x0, x1, tm in zip(L0, R0, l['words'][r]): x0 -= 4; x1 += 5; s.words.append((al[:, x0:x1], (x0+x1)/2, (110+30+PITCH*r)*S, tm))
        s.tm = (s.s+s.e)/2; h = PT.basis(s.tm)[3]; s.h0 = np.arctan2(h[0], h[1])
    def canvas(s, T):
        C = np.zeros((CH, CW), np.float32); st = STYLE[s.id]
        for i, (al, cx, cy, tm) in enumerate(s.words):
            u = (T-tm+.10); 
            if u <= 0: continue
            dx = dy = rot = 0.; sx = sy = 1.; o = ease(u/.28)
            if st == 'drift': k = 1-ease(u/.9); dx, dy, rot = 46*S*k*(1 if i % 2 else -1), -26*S*k+2.2*S*np.sin(T*1.3+i*1.7), 9*k*(1 if i % 2 else -1)+.5*np.sin(T*1.1+i)
            elif st == 'stone': k = back(u/.5, 1.3); dy, rot = -90*S*(1-k), 14*(1-k)*(1 if i % 2 else -1)
            elif st == 'bloom': k = max(.02, back(u/.55, 2.0)); sx = sy = k; dy = -3*S*abs(np.sin(np.pi*(T-14.23)/.56))
            elif st == 'rise': k = 1-ease(u/.7); dy = 60*S*k
            elif st == 'turn': k = ease(u/.7); sx = max(.03, abs(np.cos((1-k)*np.pi*.95)))
            elif st == 'paint': k = 1-ease(u/.45); sx = sy = 1+.18*k
            h, w = al.shape; M = cv2.getRotationMatrix2D((w/2, h/2), rot, 1); M[0] *= sx; M[1] *= sy; M[:, 2] += [cx+dx-w/2*sx, cy+dy-h/2*sy]; C = np.maximum(C, cv2.warpAffine(al, M, (CW, CH), flags=cv2.INTER_AREA if sx < 1 else cv2.INTER_LINEAR)*o)
        if st == 'wave': gy, gx = np.mgrid[0:CH, 0:CW].astype(np.float32); C = cv2.remap(C, gx+1.2*S*np.sin(gy/60/S+T*2.4), gy+5.5*S*np.sin(gx/(95*S)-T*2.5), cv2.INTER_LINEAR)
        return C
    def draw(s, x, T, z):
        if not s.s-.1 <= T < s.e: return x
        l, r, u, d, f = PT.basis(T); D = DEPTH[s.id]; dh = (np.arctan2(d[0], d[1])-s.h0+np.pi) % (2*np.pi)-np.pi; yaw = np.clip(-.45*dh, -.42, .42)+.05*np.sin(T*.8); pit = .06*np.sin(T*.6+1); F = f/36*H; px = D/F   # plane unit per output pixel
        c = np.array([-np.clip(dh, -1, 1)*22*px+4*px*np.sin(T*.7), (H/2-400)*px+4*px*np.sin(T*.9), D]); ax = np.array([np.cos(yaw), 0, np.sin(yaw)]); ay = np.array([0, np.cos(pit), np.sin(pit)]); P = []
        for X, Y in ((0, 0), (CW, 0), (CW, CH), (0, CH)): q = c+ax*(X/S-540)*px*ZOOM+ay*(200-Y/S)*px*ZOOM; P.append((W/2+q[0]/q[2]*F, H/2-q[1]/q[2]*F, q[2]))
        Hm = cv2.getPerspectiveTransform(np.float32([(0, 0), (CW, 0), (CW, CH), (0, CH)]), np.float32([p[:2] for p in P])); C = s.canvas(T); A = cv2.warpPerspective(C, Hm, (W, H), flags=cv2.INTER_AREA)
        if A.max() < .01: return x
        fade = ease((s.e-T)/.30); w = P[0][2]+(P[1][2]-P[0][2])*np.clip((xx-P[0][0])/(P[1][0]-P[0][0]), 0, 1); vis = np.clip((z-w)/(.04*D)+1, 0, 1) if z is not None and s.id != 'L05' else np.ones((H, W), np.float32); R = slice(90, 790); A = (A*vis)[R]; vis = vis[R]
        ex = np.zeros_like(A); k = 1 if yaw >= 0 else -1
        for j in range(1, 5): ex = np.maximum(ex, np.roll(np.roll(A, j, 0), k*(j//2), 1))
        sh = np.clip(cv2.GaussianBlur(A, (0, 0), 16)*1.0+cv2.GaussianBlur(np.roll(A, 5, 0), (0, 0), 4)*.55, 0, .74)*fade*vis; y = x[R]*(1-sh[..., None]*np.array([.84, .90, .93], np.float32)); e = (ex*fade*.85)[..., None]; y = y*(1-e)+e*np.array([.20, .13, .30], np.float32); t = (A*fade)[..., None]; col = np.array([.87, .955, 1.0], np.float32)*(1.0-.10*((yy[R]-300)/300)[..., None])
        if s.id == 'L08':   # the colour that floods the city also runs through the letters
            q = np.clip((T-31.6)/2.0*1.5-(xx[R]-140)/800*.5, 0, 1)[..., None]; g = (xx[R]/420+yy[R]/700+.12*np.sin(yy[R]/40+T*2)-T*.18) % 1; K = np.float32([(.56, .40, 1.), (.32, .68, 1.), (.42, .90, 1.), (.80, .86, .32), (.95, .60, .80), (.56, .40, 1.)]); gi = g*5; i0 = gi.astype(int); ff = (gi-i0)[..., None]; rb = K[i0]*(1-ff)+K[np.minimum(i0+1, 5)]*ff; col = col*(1-.72*q)+rb*.72*q
        x[R] = y*(1-t)+t*col; return x
L = [Line(l) for l in cues['lines'] if 'words' in l]; os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
if not only: enc = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-an', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-g', '60', out], stdin=subprocess.PIPE)
for i in only or range(a, b):
    im = cv2.imread(f'{fr}/s1_{i:04d}.png'); im = cv2.resize(im, (W, H), interpolation=cv2.INTER_LANCZOS4); im = cv2.addWeighted(im, 1.5, cv2.GaussianBlur(im, (0, 0), 1.3), -.5, 0); x = grade(im, i); n = f'{fr}/s1_{i:04d}.npz'; T = i/FPS; z = None
    if any(l.s-.1 <= T < l.e for l in L) and os.path.exists(n): z = cv2.resize(np.load(n)['z'].astype(np.float32)/500, (W, H), interpolation=cv2.INTER_LINEAR)
    for l in L: x = l.draw(x, T, z)
    y = (np.clip(x, 0, 1)*255+.5).astype(np.uint8)
    if only: cv2.imwrite(f'{out}_{i:04d}.png', y)
    else: enc.stdin.write(y.tobytes())
if not only: enc.stdin.close(); sys.exit(enc.wait())
