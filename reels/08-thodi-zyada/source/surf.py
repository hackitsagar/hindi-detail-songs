"""Surfaces for the miniature Banaras: jointed sandstone, peeling plaster, painted wood, woven cloth, river, sky."""
from kit import *
import kit
def _n(m): return m.node_tree.nodes, m.node_tree.links
def _start(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; MATS[name] = m; n, l = _n(m); n.clear(); return m, n, l
def _math(n, l, op, a, b=None, c=None, clamp=False):
    x = n.new('ShaderNodeMath'); x.operation = op; x.use_clamp = clamp
    for i, v in enumerate((a, b, c)):
        if v is None: continue
        if isinstance(v, (int, float)): x.inputs[i].default_value = v
        else: l.new(v, x.inputs[i])
    return x.outputs[0]
def _noise(n, l, vec, scale, detail=4, rough=.6, stretch=None):
    if stretch: mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = stretch; l.new(vec, mp.inputs[0]); vec = mp.outputs[0]
    x = n.new('ShaderNodeTexNoise'); x.inputs['Scale'].default_value = scale; x.inputs['Detail'].default_value = detail; x.inputs['Roughness'].default_value = rough; l.new(vec, x.inputs['Vector']); return x.outputs[0]
def _ramp(n, l, f, stops):
    r = n.new('ShaderNodeValToRGB'); l.new(f, r.inputs[0]); e = r.color_ramp.elements
    while len(e) < len(stops): e.new(.5)
    for q, (p, c) in zip(e, stops): q.position = p; q.color = (*(hexc(c) if isinstance(c, str) else c), 1)
    return r.outputs[0]
def _mix(n, l, f, a, b, mode='MIX'):
    x = n.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = mode; s = [i for i in x.inputs if i.type == 'RGBA']
    if isinstance(f, (int, float)): x.inputs[0].default_value = f
    else: l.new(f, x.inputs[0])
    for i, v in zip(s, (a, b)):
        if isinstance(v, str): i.default_value = (*hexc(v), 1)
        elif isinstance(v, tuple): i.default_value = (*v, 1)
        else: l.new(v, i)
    return [o for o in x.outputs if o.type == 'RGBA'][0]
def _wallvec(n, l):
    """brick coordinates that work on walls of any axis and on flat tops"""
    tc = n.new('ShaderNodeTexCoord'); sp = n.new('ShaderNodeSeparateXYZ'); l.new(tc.outputs['Object'], sp.inputs[0]); g = n.new('ShaderNodeNewGeometry'); sn = n.new('ShaderNodeSeparateXYZ'); l.new(g.outputs['True Normal'], sn.inputs[0])
    top = _math(n, l, 'GREATER_THAN', _math(n, l, 'ABSOLUTE', sn.outputs[2]), .7); xy = _math(n, l, 'ADD', sp.outputs[0], sp.outputs[1])
    a = n.new('ShaderNodeCombineXYZ'); l.new(xy, a.inputs[0]); l.new(sp.outputs[2], a.inputs[1]); b = n.new('ShaderNodeCombineXYZ'); l.new(sp.outputs[0], b.inputs[0]); l.new(sp.outputs[1], b.inputs[1])
    mx = n.new('ShaderNodeMix'); mx.data_type = 'VECTOR'; v = [i for i in mx.inputs if i.type == 'VECTOR']; l.new(top, mx.inputs[0]); l.new(a.outputs[0], v[-2]); l.new(b.outputs[0], v[-1]); return tc.outputs['Object'], [o for o in mx.outputs if o.type == 'VECTOR'][0]
def _brick(n, l, vec, w, h, mortar=.012, off=.5):
    b = n.new('ShaderNodeTexBrick'); l.new(vec, b.inputs['Vector']); b.offset = off
    for k, v in (('Scale', 1), ('Mortar Size', mortar), ('Mortar Smooth', .25), ('Brick Width', w), ('Row Height', h), ('Bias', 0)): b.inputs[k].default_value = v
    b.inputs['Color1'].default_value = (0, 0, 0, 1); b.inputs['Color2'].default_value = (1, 1, 1, 1); b.inputs['Mortar'].default_value = (.5, .5, .5, 1); return b.outputs['Color'], b.outputs['Fac']
def _pbr(m, n, l, col, height, rough=.85, bump=.5, dist=.02, sheen=0, trans=0, spec=.3, metal=0, haze=True):
    p = n.new('ShaderNodeBsdfPrincipled'); l.new(col, p.inputs['Base Color']); p.inputs['Metallic'].default_value = metal; p.inputs['Specular IOR Level'].default_value = spec
    if isinstance(rough, (int, float)): p.inputs['Roughness'].default_value = rough
    else: l.new(rough, p.inputs['Roughness'])
    if sheen: p.inputs['Sheen Weight'].default_value = sheen
    if height is not None: b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = bump; b.inputs['Distance'].default_value = dist; l.new(height, b.inputs['Height']); l.new(b.outputs[0], p.inputs['Normal'])
    o = p.outputs[0]
    if trans: t = n.new('ShaderNodeBsdfTranslucent'); l.new(col, t.inputs[0]); x = n.new('ShaderNodeMixShader'); x.inputs[0].default_value = trans; l.new(o, x.inputs[1]); l.new(t.outputs[0], x.inputs[2]); o = x.outputs[0]
    finish(m, o, haze); return m
def sandstone(name, col='#d9a878', col2='#b57f58', w=.42, h=.17, joint=.010, dark='#6d4a38'):
    """individual ashlar blocks, each a little different, stained by water and hands"""
    if name in MATS: return MATS[name]
    m, n, l = _start(name); ob, wv = _wallvec(n, l); tint, mort = _brick(n, l, wv, w, h, joint); big = _noise(n, l, ob, 1.1, 4); fine = _noise(n, l, ob, 26, 3); st = _noise(n, l, ob, 2.2, 4, .65, (3.0, 3.0, .35))
    c = _ramp(n, l, big, [(.30, col2), (.62, col)]); c = _mix(n, l, .30, c, _ramp(n, l, tint, [(0, col2), (.5, col), (1, '#efcfa6')])); c = _mix(n, l, _math(n, l, 'MULTIPLY', _ramp(n, l, st, [(.52, (0, 0, 0)), (.72, (1, 1, 1))]), .45), c, dark); c = _mix(n, l, _math(n, l, 'MULTIPLY', mort, .60), c, dark)
    hgt = _math(n, l, 'ADD', _math(n, l, 'MULTIPLY', mort, -1.0), _math(n, l, 'MULTIPLY', fine, .55)); return _pbr(m, n, l, c, hgt, .88, .55, .018)
def plaster(name, col, under='#a5583c', old=None, peel=.5, wash=.3):
    """limewash over older paint over brick; peels in patches, streaked by monsoon"""
    if name in MATS: return MATS[name]
    m, n, l = _start(name); ob, wv = _wallvec(n, l); oi = n.new('ShaderNodeObjectInfo'); mv = n.new('ShaderNodeVectorMath'); mv.operation = 'ADD'; l.new(ob, mv.inputs[0]); l.new(_math(n, l, 'MULTIPLY', oi.outputs['Random'], 37.), mv.inputs[1]); ob2 = mv.outputs[0]
    tint, mort = _brick(n, l, wv, .15, .05, .007); base = hexc(col); old = old or tuple(min(1, x*.55+.30*sum(base)/3) for x in base); a = _noise(n, l, ob2, .95, 6, .68); b = _noise(n, l, ob2, 2.3, 6, .7); fine = _noise(n, l, ob, 34, 3); st = _noise(n, l, ob2, 2.6, 4, .6, (3.4, 3.4, .28))
    c = _mix(n, l, _ramp(n, l, b, [(.35, (0, 0, 0)), (.65, (1, 1, 1))]), tuple(x*.80 for x in base), base); br = _mix(n, l, _math(n, l, 'MULTIPLY', mort, .8), _ramp(n, l, tint, [(0, '#8d4630'), (1, under)]), '#c9b092')
    p1 = _ramp(n, l, a, [(peel+.055, (0, 0, 0)), (peel+.075, (1, 1, 1))]); p2 = _ramp(n, l, a, [(peel+.125, (0, 0, 0)), (peel+.145, (1, 1, 1))]); c = _mix(n, l, p1, c, old if isinstance(old, tuple) else old); c = _mix(n, l, p2, c, br); c = _mix(n, l, _math(n, l, 'MULTIPLY', _ramp(n, l, st, [(.50, (0, 0, 0)), (.74, (1, 1, 1))]), wash), c, '#4c3a34')
    h = _math(n, l, 'ADD', _math(n, l, 'MULTIPLY', p1, -.5), _math(n, l, 'ADD', _math(n, l, 'MULTIPLY', p2, _math(n, l, 'SUBTRACT', -.4, mort)), _math(n, l, 'MULTIPLY', fine, .35))); return _pbr(m, n, l, c, h, .92, .6, .02)
def timber(name, col, chip='#7a5236', amt=.60, grain=(9, 9, 1.0)):
    """old enamel paint worn through to wood"""
    if name in MATS: return MATS[name]
    m, n, l = _start(name); tc = n.new('ShaderNodeTexCoord'); ob = tc.outputs['Object']; g = _noise(n, l, ob, 5, 4, .6, grain); a = _noise(n, l, ob, 7, 5, .7); base = hexc(col); c = _mix(n, l, _ramp(n, l, g, [(.35, (0, 0, 0)), (.65, (1, 1, 1))]), tuple(x*.68 for x in base), base); k = _ramp(n, l, a, [(amt, (0, 0, 0)), (amt+.05, (1, 1, 1))]); c = _mix(n, l, k, c, chip); return _pbr(m, n, l, c, _math(n, l, 'ADD', g, _math(n, l, 'MULTIPLY', k, -.8)), .55, .4, .012, spec=.4)
def cloth(name, col, zari=None, scale=30, amt=.70, trans=.18, col2=None):
    """woven cloth; zari = small repeating gold buti"""
    if name in MATS: return MATS[name]
    m, n, l = _start(name); tc = n.new('ShaderNodeTexCoord'); ob = tc.outputs['Object']; base = hexc(col); f = _noise(n, l, ob, 5, 3); c = _mix(n, l, f, tuple(x*.74 for x in base), base if not col2 else hexc(col2)); w = _noise(n, l, ob, 120, 2)
    if zari:
        v = n.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = scale; v.inputs['Randomness'].default_value = 0; l.new(ob, v.inputs['Vector']); k = _math(n, l, 'LESS_THAN', v.outputs['Distance'], .24); c = _mix(n, l, _math(n, l, 'MULTIPLY', k, amt), c, zari)
    return _pbr(m, n, l, c, w, .82, .25, .01, sheen=.35, trans=trans)
def flat(name, col, rough=.7, var=.12, scale=8, bump=.2, trans=0, metal=0, spec=.35, bs=40, sheen=0): return mat(name, col, rough, var, scale, bump, bs, metal, trans=trans, spec=spec, sheen=sheen)
def picture(name, path, emit=0, rough=.8, haze=True):
    if name in MATS: return MATS[name]
    m, n, l = _start(name); tc = n.new('ShaderNodeTexCoord'); im = n.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(path); im.extension = 'EXTEND'; l.new(tc.outputs['UV'], im.inputs[0])
    if emit: e = n.new('ShaderNodeEmission'); e.name = 'E'; l.new(im.outputs[0], e.inputs[0]); e.inputs[1].default_value = emit; finish(m, e.outputs[0], haze); return m
    ob = tc.outputs['Object']; k = _noise(n, l, ob, 9, 5, .7); c = _mix(n, l, _math(n, l, 'MULTIPLY', _ramp(n, l, k, [(.52, (0, 0, 0)), (.75, (1, 1, 1))]), .5), im.outputs[0], '#a08468'); return _pbr(m, n, l, c, k, rough, .15)
def river():
    """returns material + handles: deep, sky tint, ripple clock"""
    m, n, l = _start('river'); g = n.new('ShaderNodeNewGeometry'); hs = []
    for sc, st, k in ((1.5, (1, 2.4, 1), 1.0), (5.5, (1, 2.0, 1), .42)):
        mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = st; l.new(g.outputs['Position'], mp.inputs[0]); x = n.new('ShaderNodeTexNoise'); x.noise_dimensions = '4D'; x.inputs['Scale'].default_value = sc; x.inputs['Detail'].default_value = 2; l.new(mp.outputs[0], x.inputs['Vector']); hs.append((x.inputs['W'], mp.inputs['Location'], _math(n, l, 'MULTIPLY', x.outputs[0], k)))
    h = _math(n, l, 'ADD', hs[0][2], hs[1][2]); p = n.new('ShaderNodeBsdfPrincipled'); p.inputs['Roughness'].default_value = .07; p.inputs['IOR'].default_value = 1.33; p.inputs['Specular IOR Level'].default_value = .85; b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .20; b.inputs['Distance'].default_value = .10; l.new(h, b.inputs['Height']); l.new(b.outputs[0], p.inputs['Normal']); finish(m, p.outputs[0], True)
    def set_(T, col, k=.20): 
        p.inputs['Base Color'].default_value = (*col, 1); b.inputs['Strength'].default_value = k
        for i, (w, loc, _) in enumerate(hs): w.default_value = T*(.45+.35*i); loc.default_value = (T*.05*(1+i), -T*.10*(1+i), 0)
    return m, set_
def sky():
    """gradient sky with drifting cloud streaks and a sun glow that can face any way; returns set(stops, sun_dir, glow_col, glow, stars, T)"""
    w = bpy.context.scene.world; n, l = w.node_tree.nodes, w.node_tree.links; n.clear(); tc = n.new('ShaderNodeTexCoord'); d = tc.outputs['Generated']; sp = n.new('ShaderNodeSeparateXYZ'); l.new(d, sp.inputs[0]); mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1.4, 1.4, 11); l.new(d, mp.inputs[0]); nz = n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.7; nz.inputs['Detail'].default_value = 6; l.new(mp.outputs[0], nz.inputs['Vector'])
    z = _math(n, l, 'ADD', sp.outputs[2], _math(n, l, 'MULTIPLY_ADD', nz.outputs[0], .14, -.07)); r = n.new('ShaderNodeValToRGB'); l.new(z, r.inputs[0]); e = r.color_ramp.elements
    while len(e) < 5: e.new(.5)
    dt = n.new('ShaderNodeVectorMath'); dt.operation = 'DOT_PRODUCT'; l.new(d, dt.inputs[0]); q = _math(n, l, 'MAXIMUM', dt.outputs['Value'], 0.); g1 = _math(n, l, 'POWER', q, 9.); g2 = _math(n, l, 'POWER', q, 220.); g3 = _math(n, l, 'GREATER_THAN', q, .99955); gs = _math(n, l, 'ADD', _math(n, l, 'MULTIPLY', g1, .55), _math(n, l, 'ADD', _math(n, l, 'MULTIPLY', g2, 1.2), _math(n, l, 'MULTIPLY', g3, 7.)))
    st = n.new('ShaderNodeTexVoronoi'); st.inputs['Scale'].default_value = 90; l.new(d, st.inputs['Vector']); sk = _math(n, l, 'MULTIPLY', _math(n, l, 'LESS_THAN', st.outputs['Distance'], .07), _math(n, l, 'GREATER_THAN', sp.outputs[2], .16)); stv = n.new('ShaderNodeValue'); sa = _math(n, l, 'MULTIPLY', sk, stv.outputs[0])
    b0 = n.new('ShaderNodeBackground'); l.new(r.outputs[0], b0.inputs[0]); b1 = n.new('ShaderNodeBackground'); gm = n.new('ShaderNodeValue'); l.new(_math(n, l, 'MULTIPLY', gs, gm.outputs[0]), b1.inputs[1]); b2 = n.new('ShaderNodeBackground'); b2.inputs[0].default_value = (.85, .9, 1, 1); l.new(sa, b2.inputs[1]); a1 = n.new('ShaderNodeAddShader'); l.new(b0.outputs[0], a1.inputs[0]); l.new(b1.outputs[0], a1.inputs[1]); a2 = n.new('ShaderNodeAddShader'); l.new(a1.outputs[0], a2.inputs[0]); l.new(b2.outputs[0], a2.inputs[1]); o = n.new('ShaderNodeOutputWorld'); l.new(a2.outputs[0], o.inputs[0])
    def set_(stops, sun, gcol, glow, stars, T, k=1.):
        for q_, (p, c) in zip(e, stops): q_.position = p; q_.color = (*c, 1)
        dt.inputs[1].default_value = sun; b1.inputs[0].default_value = (*gcol, 1); gm.outputs[0].default_value = glow; stv.outputs[0].default_value = stars; mp.inputs['Location'].default_value = (T*.010, 0, T*.004); b0.inputs[1].default_value = k
    return set_
def palette():
    """every named surface of the film"""
    f = flat; f('skinm', '#b97c52', .55, .06, 5, .08, bs=60); f('skinw', '#cf9367', .52, .05, 5, .06, bs=60); f('skind', '#7f4c30', .6, .06, 5, .1); f('blushm', '#b9744f', .6, .05); f('blushw', '#d28a68', .6, .05); f('eyew', '#d9ccb8', .35, .03, 5, 0, spec=.6); f('iris', '#170b08', .32, .05, 5, 0, spec=.25); f('irism', '#1c0e0a', .08, .05, 5, 0, spec=.9); glow('catch', '#ffe9c8', 1.1); f('lipw', '#a53f42', .45, .08); f('lipm', '#8a4a3a', .55, .08); f('mouth', '#4a1518', .7, .05); f('sindoor', '#b3182a', .5, .05); f('goldj', '#e0a63c', .25, .1, 8, .1, metal=.85)
    f('hair', '#1a1210', .62, .2, 22, .4, bs=60, spec=.2); f('hairg', '#8f8a84', .6, .15, 22, .5); f('jasmine', '#fbf6ea', .7, .04, 5, .1, trans=.35); f('shoe', '#5a3521', .5); f('shoew', '#b8863b', .45); f('petti', '#8a3a48', .85); f('bangle', '#1f7f74', .2, .1, 5, 0, spec=.7)
    cloth('kurta', '#ece0c6', trans=.1); cloth('kurta2', '#d9c7a2', trans=.05); cloth('paja', '#f0e8d6', trans=.1); cloth('sari', '#a8434a', '#e3ae55', 26, .62, .16); f('zari', '#d9a13c', .38, .22, 40, .5, metal=.55, bs=90); cloth('choli7', '#1f6a66', '#d9a13c', 40, .35, .05)
    for k, c in dict(r_ivory='#e8dcc2', r_white='#f2ecdf', r_saff='#d97a28', r_blue='#3f6f9c', r_green='#4d7f57', r_plum='#7a3b62', r_mari='#dca032', r_brick='#a34a34', r_sky='#8fb3c0', r_indigo='#37406e', r_pink='#d98a92', r_grey='#8c8a86').items(): cloth(k, c, trans=.12)
    m, n, l = _start('gamcha'); tc = n.new('ShaderNodeTexCoord'); wv = n.new('ShaderNodeTexChecker'); wv.inputs['Scale'].default_value = 26; l.new(tc.outputs['Object'], wv.inputs['Vector']); c = _mix(n, l, wv.outputs['Fac'], '#b5303a', '#f0e4d0'); _pbr(m, n, l, c, None, .9, trans=.1)
    f('cow', '#e9e2d6', .85, .12, 4, .4); f('dark7', '#3a2a24', .6); f('mari7', '#f09a1e', .75, .18, 14, .3, trans=.3); f('mari8', '#e8631a', .75, .18, 14, .3, trans=.3); f('rosep', '#c22f4a', .7, .15, 8, .2, trans=.3); f('leaf8', '#3f6b34', .5, .3, 14, .4, trans=.25); f('leaf7', '#4c7a3a', .7, .2, 6, .2, trans=.3); f('cane', '#b98a4c', .8, .25, 20, .7); f('clay', '#b5673f', .85, .15, 8, .3); f('brass', '#d9a545', .22, .18, 7, .15, metal=.95, bs=16); f('steel', '#c9c6c0', .24, .12, 6, .12, metal=.95, bs=14); f('iron', '#3a3532', .5, .25, 8, .4, metal=.6); f('soot', '#241d1a', .8, .2, 8, .4)
    f('tomato', '#c8321c', .22, .22, 9, .18, spec=.6); f('gravy', '#b4411a', .18, .30, 16, .9, spec=.7, bs=30); f('coriander', '#4f9a35', .6, .2, 9, .2, trans=.3); f('sev', '#efb52e', .6, .12, 9, .2); f('namak', '#dba55a', .7, .15, 9, .3); f('potato', '#e6c878', .5, .12, 9, .3); f('dona', '#7f8a45', .7, .22, 12, .5, bs=22); f('curd', '#f7f0e2', .35, .03, 5, .1); f('greenp', '#6d9c3c', .5, .15, 8, .2)
    timber('doorb', '#2f6f9f'); timber('doorg', '#3f7d62'); timber('doorr', '#8d3b2c'); timber('woodd', '#5b3723', '#8a6040', .66); timber('woodl', '#94643a', '#c09468', .62); timber('boatw', '#7a4f30', '#a98058', .60); timber('boatb', '#2d79a8', '#8a6040', .62); timber('boatr', '#b23c2e', '#8a6040', .62); timber('boaty', '#e3b03e', '#8a6040', .62); timber('boatg', '#3b8a6a', '#8a6040', .62); timber('boatv', '#efe6d2', '#8a6040', .60)
    sandstone('ghat'); sandstone('ghat2', '#cf9a72', '#a87150', .36, .15); sandstone('fort', '#bd6a4a', '#8f4632', .34, .13); sandstone('fort2', '#d8a584', '#b0705a', .9, .5, .004); glow('flame', '#ffb04a', 9); glow('win7', '#ff9d42', 1.0); sandstone('trim', '#e3bd92', '#bd8c62', .9, .5, .004); sandstone('slab', '#c7a489', '#96715b', .5, .5, .004, '#5c443a')
    plaster('p_ochre', '#dca04a'); plaster('p_terra', '#c4694a', old='#d8b48a'); plaster('p_ivory', '#e9d8b4', old='#a8c0b4', peel=.52); plaster('p_blue', '#6fa3b5', old='#d9c7a0', peel=.50); plaster('p_pink', '#d99583', old='#e6cfa6', peel=.52); plaster('p_green', '#8fae8a', old='#d9c08e', peel=.51); plaster('p_sand', '#cda277', old='#b98663', peel=.54, wash=.45)
    f('dark9', '#1a1312', .95, .1, 5, 0); f('kesari', '#e0661c', .8, .12, 6, .2, trans=.35); f('vermil', '#c8451c', .8, .2, 9, .5); f('straw', '#cda766', .85, .25, 25, .7); f('sandb', '#dcc6a4', .95, .12, .7, .3)
