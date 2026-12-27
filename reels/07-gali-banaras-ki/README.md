# Reel 07 – Tu banja gali Banaras ki

31.8 s (954 frames), 1080x1920, 30 fps, silent by request. One miniature neighbourhood of Banaras: carved lane gate, narrow lanes,
tamatar-chaat stall, vaulted passage, riverfront steps, Ganga, courtyard, and back to the same garland and bell.

Video 0:00 = start of the supplied recording. Word timing is measured from the audio (syllable onsets on a 3.08 s bar), not confirmed by
ear. Least certain: the first 0.4 s, 14.7-18.4 s, and everything after 26.7 s.

    DEPTH=1 PYTHONPATH=../shared python ../shared/render.py source FRAMES 1 30 31.8 100 8
    SCALE=2 node ../shared/text.js cues.json FONTDIR TEXT
    python source/finish.py cues.json FRAMES TEXT out.mp4 0 954

Frames 3306-3314 (stall camera) and 4300-4305 (river camera) are overlap frames, needed for the eyes-to-river dissolve.
Frames 858-881 are also rendered with `GHAT_OFF=29.5` into `FRAMES/ghat/`, so the riverside houses' shadow fades out instead of vanishing.

Final: `exports/gali-banaras-ki-silent.mp4` (no audio stream). "की" in lines 1 and 7 is shown 0.3 s before it is sung, for readability.

- `source/path.py` routes of the couple, camera, light through the day
- `source/archi.py` houses, balconies, palace, fort, temples, boats; `source/surf.py` materials; `source/folk.py` people
- `source/props.py` stall, flowers, laundry, steam, birds, water; `source/scenes.py` placement and performance
- `source/signs.js` painted Hindi shop signs (`signs/`)

Architecture was modelled by eye from photographs and text on dsource.in (Architecture of Varanasi, Typography from Varanasi) and the
Darbhanga and Assi ghat pages of kashi.gov.in. It is an imagined neighbourhood, not a survey of one real place. No photograph is used in the film.
