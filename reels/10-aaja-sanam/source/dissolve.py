"""dissolve.py SOLID GONE OUT - frames 812-815: he fades as one clean shape (film rendered with HIM=1 and HIM=0, mixed), never as layers."""
import sys, shutil, cv2, numpy as np
a, b, o = sys.argv[1:4]
for i in range(812, 816):
    t = np.clip((i/30-27.04)/.16, 0, 1); t = t*t*(3-2*t); n = f'/s1_{i:04d}'
    x, y = [np.power(cv2.imread(d+n+'.png').astype(np.float32)/255, 2.2) for d in (a, b)]
    cv2.imwrite(o+n+'.png', (np.power(x*(1-t)+y*t, 1/2.2)*255+.5).astype(np.uint8)); shutil.copy(a+n+'.npz', o+n+'.npz')
