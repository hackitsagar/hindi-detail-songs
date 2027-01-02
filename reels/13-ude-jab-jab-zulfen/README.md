# Reel 13 – उड़े जब जब ज़ुल्फ़ें तेरी

Hand-drawn doodle style with our own characters: a street pup in a pagdi and a village goat in a pink dupatta. 45.5 seconds, 12 lines, each sung once.

Similes are shown by what they mean: "नागिन जैसी चाल" is her graceful walk that makes the whole lane turn, and "जोगी" is the charmer who might win her away. One red thread ties the two of them while she travels, and brings her heart down to him.

`source/chars.js` characters, `source/film.js` scenes, word times and renderer, `source/song_cut.py` the cut of the song (the song is not stored here).
Needs Playwright and the Kalam font from `@fontsource/kalam` (`FONTS=` its `files` folder). `node film.js OUTDIR text|clean 0 683` draws 15 pictures a second; encode at 30 fps. Takes about two minutes for both versions. Word times come from speech-recognition software, not by ear.
