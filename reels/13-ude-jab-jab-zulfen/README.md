# Reel 13 – उड़े जब जब ज़ुल्फ़ें तेरी

Hand-drawn doodle style with our own characters: a street pup in a pagdi and a village goat in a pink dupatta. 85 seconds.

The song runs uncut, from 3:30.87 to its end ("तुझे चाँद के बहाने देखूँ" to "ये दिल तुझे दे जाएँगे"). An earlier version joined separate lines and broke the rhythm. Repeated lines get a new scene each time, and the 17-second music break is a bhangra party.

Similes are shown by what they mean: "नागिन जैसी चाल" is her graceful walk that makes the whole lane turn, and "जोगी" is the charmer who might win her away. One red thread ties the two of them wherever she travels. The last picture closes in a heart onto the first one, so the reel loops.

`source/chars.js` characters, `source/film.js` scenes, word times and renderer, `source/beats.json` measured beats that the dancing follows. The song is not stored here.
Needs Playwright and the Kalam font from `@fontsource/kalam` (`FONTS=` its `files` folder). `node film.js OUTDIR text|clean 0 1277` draws 15 pictures a second; encode at 30 fps. Word times come from speech-recognition software, not by ear.
