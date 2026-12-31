# Reel 11 – दगाबाज़ रे

A lovers' quarrel under a village tree: she sulks, he tries everything, and her own eyes give her away.

| Words | What the picture says |
|---|---|
| काहे ख़फ़ा ऐसे, चुलबुल से बुलबुल | she turns her back on him; a real bulbul hops out of his hands to win her over |
| काहे ना तू माने बतियाँ, हाय | his words fly to her as paper birds; she shuts her eyes and covers her ear |
| काहे पड़ा पीछे, जाने दे बैरी | she walks off round the tree, he follows; her raised palm stops him |
| मैं जानूँ क्या तोरी घटियाँ | she looks him over; behind his back he is hiding only a flower |
| ज़िंदगी अपनी हम तोहका दान दई दें | he holds out his whole life, a small world in his palms with the two of them in it; the camera dives in |
| मुस्कुरा के जो माँगे, परान दई दें | she smiles and the tree showers petals; he gives her the flame of his life and turns to clay |
| कल मिले, हो कल मिले / हाय कल मिले | yesterday, in clear daylight: they pass, her flower falls to him, she looks back |
| ई हमका भूल गए आज रे | today, at dusk: he waves, she looks away, the flower in his hand comes apart |
| हाय दगाबाज़ रे / तोरे नैना बड़े दगाबाज़ रे | her face says no but her eyes keep stealing back to him; in her palm she has kept the flower all along, and the quarrel ends side by side under the tree |

`source/path.py` is the camera; `source/lettering.py` stands every word of `words.json` in the scene (`source/layout.py` makes that file). Word times were measured by speech-recognition software (about 0.1 s), not by ear.
Render with `DEPTH=1`, frames 0–1532 at 30 fps. `NOTEXT=1` gives the film without words. The song is not stored here.
Frames 756–766: rendered a second time with a later `SWAPF` and mixed by `source/dissolve.py`, so the small world becomes the full one softly.
