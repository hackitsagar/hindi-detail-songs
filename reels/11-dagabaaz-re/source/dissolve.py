"""soft hand-over from the small world in his palms to the full-size one: python dissolve.py FRAMES SECOND_PASS
SECOND_PASS holds frames 756-766 rendered with SWAPF=755.5; run once, originals are kept as *.small"""
import sys, os, shutil, numpy as np
from PIL import Image
a, b = sys.argv[1:3]; F = range(756, 767)
for i in F:
    p, q = (f'{d}/s1_{i:04d}.png' for d in (a, b)); k = p+'.small'
    if not os.path.exists(k): shutil.copy(p, k)
    w = (i-755)/(len(F)+1); w = w*w*(3-2*w); x, y = (np.asarray(Image.open(open(f, 'rb')).convert('RGB'), float) for f in (k, q)); Image.fromarray(np.uint8(np.round(x*(1-w)+y*w))).save(p)
