# Reel 01 – Dil ki paati

60 s, 1080x1920, 30 fps, **silent** (add the official song inside Instagram).
Style: miniature world + surreal poetry. Motif: letters and one red thread.

| Scene | Time | Lines | Picture |
|---|---|---|---|
| 1 | 0.0–9.2 | L01–L02 | Heart-pen writes; flowers grow from the ink |
| 2 | 9.2–18.4 | L03–L04 | Letters circle back; the thread cannot cross yet |
| 3 | 18.4–27.6 | L05–L06 | Quilt hills are his dream; still there at dawn |
| 4 | 27.6–36.8 | L07–L08 | Tangled thread becomes a mala of memories |
| 5 | 36.8–46.0 | L09–L10 | Cloud/lightning, sandalwood/water, the couple |
| 6 | 46.0–60.0 | L11–L13 | Same couple in every birth, then one garden |

**Timing is provisional**: no audio was supplied, so lyrics are evenly paced, not synced.
To sync, edit `cues.json` and rerun `source/text.js` and `source/compose.py`; the 3D frames are reused.

## Rebuild
Needs Python 3.13 with `bpy numpy opencv-python-headless`, Node with Playwright, FFmpeg, and the npm font
`@fontsource/tiro-devanagari-hindi` (OFL).
1. `python source/render.py FRAMES <scene 1-6> 15 <9.2, or 14 for scene 6> 100 8`
2. `node source/text.js cues.json <font files dir> TEXT`
3. `python source/compose.py cues.json FRAMES TEXT OUT <scene>`, then join the segments with FFmpeg concat.

3D is rendered at 720x1280, 15 fps, then motion-interpolated to 30 fps and upscaled; text is native 1080x1920.
