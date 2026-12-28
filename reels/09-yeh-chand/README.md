# Reel 09 – उसकी नज़र से (ये चाँद सा रोशन चेहरा)

62.4 s (1872 frames), 1080x1920, 30 fps. Dal Lake at dusk: two people, one old camera. He photographs her; she takes the camera and
photographs him; at the end he lifts his finger off the shutter, lowers the camera and only looks. Same clay look and grade as reel 07.

The delivered MP4 carries the supplied song. The repository keeps no recording, only the silent film
(`ffmpeg -i silent.mp4 -i song.mp3 -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k out.mp4` adds it back).
Word times were measured from the recording by software (about 0.1 s), not confirmed by a human ear.

    PYTHONPATH=../shared python ../shared/render.py source FRAMES 1 30 62.4 100 8
    SCALE=2 node ../shared/text.js cues.json FONTDIR TEXT
    python source/finish.py cues.json FRAMES TEXT out.mp4 0 1872        (NOTEXT=1 leaves out lyrics)

- `source/face9.py` sculpted heads and expressions · `source/people9.py` hair, clothes, scarf, camera prop, grips
- `source/stage9.py` lake, shikara, houseboat · `source/scenes.py` the performance, shot by shot, on song time
- `source/finish.py` grade, lettering and viewfinder frame · `source/cast.py folk.py surf.py archi.py props.py` shared builders
