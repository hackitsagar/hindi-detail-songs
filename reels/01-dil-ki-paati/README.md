# Reel 01 – Dil ki paati

60 s, 1080x1920, 30 fps, **silent** (add the official song inside Instagram).
Style: miniature world + surreal poetry. Motif: letters and one red thread.

| Scene | Time | Lines | Picture |
|---|---|---|---|
| 1 | 0.0-12.2 | L01-L02 | Heart-pen writes; flowers grow from the ink |
| 2 | 12.2-21.9 | L03-L04 | Letters circle back; the thread cannot cross yet |
| 3 | 21.9-31.7 | L05-L06 | Quilt hills are his dream; still there at dawn |
| 4 | 31.7-40.75 | L07-L08 | Tangled thread becomes a mala of memories |
| 5 | 40.75-50.6 | L09-L10 | Cloud/lightning, sandalwood/water, the couple |
| 6 | 50.6-60.0 | L11 | Same couple in every birth, then one garden |

## Adding the song in Instagram
Video 0:00 = the first held note, just before the singing. The first lyric is sung at 2.7 s.
Timing was measured from the supplied recording (audio is not stored here) and still needs a check by ear.
L12 and L13 are not sung within that recording, so they are not shown.
To adjust, edit `cues.json` and rerun `../shared/text.js` and `../shared/compose.py`; the 3D frames are reused.

## Rebuild
Needs Python 3.13 with `bpy numpy opencv-python-headless`, Node with Playwright, FFmpeg, and the npm font
`@fontsource/tiro-devanagari-hindi` (OFL).
1. `python ../shared/render.py source FRAMES <scene 1-6> 15 <9.2, or 9.4 for scene 6> 100 8`
2. `node ../shared/text.js cues.json <font files dir> TEXT`
3. `python ../shared/compose.py cues.json FRAMES TEXT OUT <scene>`, then join the segments with FFmpeg concat.

3D is rendered at 720x1280, 15 fps, then motion-interpolated to 30 fps and upscaled; text is native 1080x1920.
