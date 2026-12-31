import os
from vox import *
def style():
    reset([(0, '#3a1560'), (.50, '#3a1560'), (.535, '#8a2a78'), (.57, '#4a2182'), (.66, '#1b1a62'), (1, '#070a2e')], dict(col='#1a1450', start=30, end=90, amt=.3), .45); U = .02
    def person(w, loc, rz, arms, mood, look, hy=0, hp=0):
        r = empty(loc, (0, 0, rz)); body(w, arms).obj(U, r); head(w, mood, look).obj(U, r, (0, .01, 1.08 if w else 1.09), (hp, 0, hy)); return r
    person(True, (-.50, .0, .0), -.50, [((-13, 2, 28), (-8, 9.5, 29.5)), ((13, 2, 28), (8, 9.5, 31.5))], 'cross', (-1.0, .15), .30, .03)
    person(False, (.52, .04, .0), .46, [((-11, 7, 28), (-5, 16, 32)), ((11, 7, 28), (5, 16, 32))], 'sweet', (.9, .1), .22, .05); hb = (.27, .46, .80); heart(glow=.10).obj(U*.66, None, hb, (0, 0, .5))
    # terrace: inlaid floor
    g = Grid((-70, -60, -3), (70, 74, 0)); X, Y = g.X, g.Y; g.put(g.Z <= 0, '#f4e3cf', var=.05); g.put(((np.floor((X+Y)/14)+np.floor((X-Y)/14)) % 2 == 0), '#1f8f92', var=.08); ln = (np.abs((X+Y) % 14) < 1) | (np.abs((X-Y) % 14) < 1); g.put(ln, '#ffbf3a', .01); g.obj(.04)
    # pavilion: three cusped arches on carved pillars, domes, lamps
    W = 78; g = Grid((-W, -6, 0), (W, 6, 118)); X, Y, Z = g.X, g.Y, g.Z; g.put(np.abs(Y) <= 4, '#f0a878', var=.05)
    for cx, hw, zt in ((0, 24, 62), (-52, 18, 50), (52, 18, 50)):
        x = X-cx; ph = np.clip((Z-zt)/20, 0, 1.4); wv = hw*np.sqrt(np.clip(1-ph**1.6, 0, 1))*(1-.09*np.abs(np.sin(ph*9))*(Z > zt)); op = (np.abs(x) <= np.where(Z <= zt, hw, wv)); g.cut(op); rim = np.abs(x) <= np.where(Z <= zt, hw+2.6, wv+2.6+(Z > zt)*1.0); rm = rim & g.f & (Z < zt+24); g.put(rm & (np.abs(Y) <= 5), '#ffcf6a', .012, var=.05); 
    bd = np.abs(Y) <= 5; g.put(bd & (Z > 88) & (Z < 92), '#ffbf3a', .012); g.put(bd & (Z >= 92) & (Z < 102), '#c2255c', var=.06); g.put(bd & (Z >= 92) & (Z < 102) & (np.abs((np.abs((X % 10)-5)+np.abs(Z-97))-3) < 1.0), '#ffcf4a', .02); g.put((np.abs(Y) <= 6) & (Z >= 102) & (Z < 105), '#ffbf3a', .012); g.cut(Z >= 105)
    fl = (np.abs(Y) <= 4.6) & g.f & (Z < 86) & (np.hypot((X % 13)-6.5, (Z % 13)-6.5) < 2.2); g.put(fl, '#1f9d97', var=.08); g.obj(.04, None, (0, -1.9, 0))
    for cx, r in ((0, 24), (-52, 15), (52, 15)):
        g = Grid((-30, -30, 0), (30, 30, 62)); X, Y, Z = g.X, g.Y, g.Z; t = Z/(r*1.35); pr = r*np.where(t < .35, 1+.12*np.sin(np.clip(t/.35, 0, 1)*pi), np.sqrt(np.clip(1-((t-.35)/.68)**1.7, 0, 1))*1.0); R_ = np.hypot(X, Y); a = np.arctan2(Y, X); m = R_ <= pr; g.put(m, '#f7e6d4', var=.04); g.put(m & (np.cos(a*12) > .75), '#ffbf3a', .015); g.put(m & (Z < 3), '#c2255c'); g.put((R_ < 1.4) & (Z < r*1.35+12), '#ffc23d', .05); g.put(g.ell((0, 0, r*1.35+4), (3, 3, 3)), '#ffc23d', .05); g.obj(.04, None, (cx*.04, -1.9, 105*.04-.02))
    def diya(x, y, z=0, s=1.):
        g = Grid((-6, -6, 0), (6, 6, 14)); R_ = np.hypot(g.X, g.Y); g.put((R_ < 3+g.Z*.8) & (g.Z < 4), '#c4562a', var=.1); g.put((R_ < 1.9*np.sqrt(np.clip(1-(g.Z-4)/9, 0, 1))) & (g.Z >= 4), '#ff8a1c', .55); g.obj(.018*s, None, (x, y, z))
    R = random.Random(3)
    for i in range(26): a = pi*(.0+i/25); diya(2.15*math.cos(a)*-1, 2.0-2.0*math.sin(a)*.0+.95*(-1 if 0 else 1)-abs(math.cos(a))*0-2.55*abs(math.cos(a)), 0, .95)
    for cx in (-2.05, 0, 2.05):        # hanging lanterns
        g = Grid((-8, -8, -14), (8, 8, 40)); X, Y, Z = g.X, g.Y, g.Z; m = np.maximum(np.abs(X), np.abs(Y)) <= 6-.35*np.abs(Z); g.put(m & (np.abs(Z) < 9), '#ff8a1e', .24); g.put(m & (np.abs(Z) < 9) & ((np.abs(np.abs(Z)-8) < 1) | (np.abs(np.abs(X)-np.abs(Y)) < 1)), '#8a4a14'); g.put((np.hypot(X, Y) < .7) & (Z > 8), '#ffc23d'); g.obj(.026, None, (cx, -1.9, 2.75 if cx == 0 else 2.2))
    g = Grid((-60, -2, -60), (60, 2, 60)); rr = np.hypot(g.X, g.Z); g.put(rr < 56, '#ffdf9e', .16, var=.03); cr = (np.sin(g.X*.13+2)+np.sin(g.Z*.11+g.X*.05)+np.sin(g.X*.07-g.Z*.09) > 1.2) & (rr < 56); g.put(cr, '#f0bf78', .12); g.obj(.09, None, (3.4, -24, 13))
    for i in range(170): x, z = R.uniform(-14, 14), R.uniform(4, 28); s = R.choice((.03, .04, .06)); g = Grid((0, 0, 0), (0, 0, 0)); g.put(g.f | True, '#fff2d0', .6); g.obj(s, None, (x, -23.5, z))
    for i in range(15):                # letters on the wind
        g = Grid((-13, -1, -9), (13, 1, 9)); X, Z = g.X, g.Z; g.put(g.Y > -5, '#fff3da', .03, var=.03); ln = (g.Y >= 1) & (np.abs(np.abs(X)*.62-(8-Z)*1.0) < .9) & (Z > 0); g.put(ln, '#d8b98a'); g.put((g.Y >= 1) & (np.hypot(X, Z) < 2.9), '#e01642', .10); s = R.uniform(.010, .016); g.obj(s, None, (R.uniform(-1.9, 1.9), R.uniform(-1.4, 1.2), R.uniform(1.75, 3.6)), (R.uniform(-.7, .7), R.uniform(-.8, .8), R.uniform(-.8, .8)))
    P = [box_d(.020, .014, .006, (R.uniform(-1.8, 1.8), R.uniform(-1.2, 2.2), R.uniform(.05, 3.4)*R.random())) for _ in range(260)]; v, f, _ = merge(P); add('pet', v, f, glow('petg', '#ff3b63', .5), smoothf=False)
    light('AREA', (-1.2, 4.2, 2.6), 105, '#ffd9b0', 1.4, tgt=(0, 0, .8)); light('AREA', (3.4, .2, 2.6), 62, '#5f7bff', 1.4, tgt=(0, 0, .9)); light('AREA', (-3.2, -1.0, 2.4), 50, '#ff4f9a', 1.2, tgt=(0, 0, .9)); light('POINT', (hb[0], hb[1]+.05, hb[2]), 2.6, '#ff3355', .10); light('POINT', (0, -1.6, 2.4), 30, '#ff9a45', .3); light('AREA', (0, -4.5, 3.0), 60, '#ff8a4a', 3, tgt=(0, -1.9, 2.4))
    c = bpy.data.objects.new('C', bpy.data.cameras.new('C')); bpy.context.scene.collection.objects.link(c); bpy.context.scene.camera = c
    V = [((.12, 4.6, 1.22), (0, 0, 1.32), 42), ((-.10, 3.3, 1.22), (0, 0, 1.12), 40), ((1.9, 3.0, 1.15), (0, .1, 1.05), 40)]
    def up(p, T): l, t, le = V[int(round(T*30)) % 3]; aim(c, l, t, le, focus=float(np.linalg.norm(A3(l)-A3((0, .1, 1)))), fstop=2.4)
    return up
SCENES = [style]
