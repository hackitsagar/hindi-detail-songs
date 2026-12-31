"""render.py REEL/source OUTDIR SCENE(1-6) FPS SECONDS [res%] [samples] [frame,frame,...]  -- resumable: skips frames already on disk."""
import sys, os, time, bpy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.abspath(sys.argv.pop(1)))
import scenes
out, sc, fps, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]); pct = int(sys.argv[5]) if len(sys.argv) > 5 else 100; spp = int(sys.argv[6]) if len(sys.argv) > 6 else 20
n = round(fps*secs)+1; fr = [int(x) for x in sys.argv[7].split(',')] if len(sys.argv) > 7 else range(n)
t0 = time.time(); up = scenes.SCENES[sc-1](); s = bpy.context.scene; s.render.engine = 'CYCLES'; c = s.cycles
c.samples = spp; c.use_adaptive_sampling = True; c.adaptive_threshold = .04; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_quality = 'FAST'; c.denoising_prefilter = 'FAST'; c.max_bounces = 5; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.transmission_bounces = 2; c.transparent_max_bounces = 32

if os.environ.get('LIGHT') == '1': c.max_bounces = 3; c.diffuse_bounces = 1; c.glossy_bounces = 1   # quicker light for scenes with many lamps
c.sample_clamp_indirect = 4; c.caustics_reflective = False; c.caustics_refractive = False; c.blur_glossy = 1; c.seed = 7
s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = 720, 1280, pct; s.render.use_persistent_data = True
s.view_settings.view_transform = 'AgX'; s.view_settings.look = 'AgX - Medium High Contrast'; s.view_settings.exposure = .6
s.render.image_settings.file_format = 'PNG'; s.render.image_settings.compression = 20; os.makedirs(out, exist_ok=True); DEPTH = os.environ.get('DEPTH') == '1'   # also save camera depth (uint16, 1/500 unit) so typography can stand behind scene objects
if DEPTH: s.view_layers[0].use_pass_z = True; import numpy as np, OpenEXR
def fmt(png):
    f = s.render.image_settings; f.media_type = 'IMAGE' if png else 'MULTI_LAYER_IMAGE'; f.file_format = 'PNG' if png else 'OPEN_EXR_MULTILAYER'
    if not png: f.color_depth = '32'
print('BUILD %.1f' % (time.time()-t0), flush=True)
for i in fr:
    p = f'{out}/s{sc}_{i:04d}.png'
    if os.path.exists(p) and len(sys.argv) <= 7: continue
    t = time.time(); up(min(1, i/(fps*secs)), i/fps); 
    if DEPTH:
        x = p[:-4]+'.exr'; fmt(False); s.render.filepath = x; bpy.ops.render.render(write_still=True); fmt(True); bpy.data.images['Render Result'].save_render(p+'.tmp.png', scene=s); z = np.asarray([p_ for p_ in OpenEXR.File(x).parts if 'Depth' in p_.header['name']][0].channels['ViewLayer.Depth.Z'].pixels); np.savez_compressed(p[:-4]+'.npz', z=np.clip(z.astype(np.float32)*500, 0, 65535).astype(np.uint16)); os.remove(x); os.replace(p+'.tmp.png', p)
    else: s.render.filepath = p; bpy.ops.render.render(write_still=True)
    print(f'FRAME s{sc} {i} {time.time()-t:.1f}s', flush=True)
