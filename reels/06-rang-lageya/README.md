# Reel 06 – Rang lageya

35.53 s (1066 frames), 1080x1920, 30 fps, silent by request. One continuous take through one fixed city: broken quay,
self-building bridge, waking street, heart-shaped island, waves of sunlight, clock-tower square, living colour.

Video 0:00 = start of the supplied recording; the first word is sung immediately. Timing is measured from the audio, not confirmed by ear.

Every frame is rendered (no frame interpolation). A depth map is saved beside each frame so lyrics sit inside the scene.

    DEPTH=1 PYTHONPATH=../shared python ../shared/render.py source FRAMES 1 30 35.5333 100 8
    SCALE=2 node ../shared/text.js cues.json FONTDIR TEXT
    python source/finish.py cues.json FRAMES TEXT out.mp4 0 1066

`source/path.py` holds the camera, walking route and colour-wave timing. `source/banner.js` makes the printed banner for line 3;
the other lyrics can be retimed without a 3D render. Needs the OpenEXR Python package.
