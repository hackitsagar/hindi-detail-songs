# Reel 08 – तुम्हारे लिए थोड़ी ज़्यादा (New Year film, 29 December 2026)

39.55 s (1187 frames), 1080x1920, 30 fps. A small boy steals the biggest laddoo so that his sister can have the bigger half.
Same clay miniature look, grade and lettering as reel 07. Places are imagined; no city is named.

The delivered MP4 carries the supplied song. The repository keeps no recording, only the silent film, so the song must be added again
when re-exporting (`ffmpeg -i silent.mp4 -i song.mp3 -c:v copy -c:a aac -b:a 320k`).

Lyric words and their times were checked against the recording with two offline speech models, not by a human ear.
11.55–15.2 s has no caption because the phrase is unclear.

    PYTHONPATH=../shared python ../shared/render.py source FRAMES 1 30 39.5667 100 8
    SCALE=2 node ../shared/text.js cues.json FONTDIR TEXT
    python source/finish.py cues.json FRAMES TEXT out.mp4 0 1187        (NOLYRICS=1 keeps only the New Year messages, NOTEXT=1 is a clean plate)

- `source/cast.py` people (hands, faces, scarf, glasses) · `source/stage.py` terrace, room, train, mirror, doorway, street, props
- `source/scenes.py` the performance, shot by shot, on song time · `source/finish.py` grade and lettering
- `source/surf.py folk.py archi.py props.py` materials and builders shared with reel 07
- `signs/photo_*.png` the living photograph and `signs/dad_*.png` the reflection: rendered from the same sets (times 500–501 and 600–602.8)
- `exports/` silent film, cover, Stories wish, contact sheet
