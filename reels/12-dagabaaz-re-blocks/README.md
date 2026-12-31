# Reel 12 – दगाबाज़ रे (new version, block world)

Replaces reel 11. The whole quarrel lives inside a love letter: the heart seal breaks, a city of small blocks stands up, and at the end the letter closes on the first frame again (loop).

| Words | What the picture says |
|---|---|
| काहे ख़फ़ा ऐसे, चुलबुल से बुलबुल | she sulks with folded arms; her dupatta becomes wings and she flies to the top of the tower |
| काहे ना तू माने बतियाँ, हाय | his words become steps; he climbs, she blows, he falls |
| काहे पड़ा पीछे, जाने दे बैरी | he chases her through the lanes; the city folds shut between them |
| मैं जानूँ क्या तोरी खतियाँ, हाय | a door opens and a flood of his own letters carries him away |
| ज़िंदगी अपनी हम तोहका दान दई दें | his life on a tray (home, school, wedding, old age), given to her |
| मुस्कुरा के जो माँगे, परान दई दें | she smiles, flowers burst; he gives his heart and loses his colour |
| कल मिले / हो कल मिले / हाय कल मिले | umbrella in the rain, giant wheel, boat among diyas |
| ई हमका भूल गए आज रे | the same three places with only a white cut-out of him, which falls to pieces |
| हाय दगाबाज़ रे ×2 | a thread of her kajal ties his heart and pulls him in |
| तोरे नैना बड़े दगाबाज़ रे | every eye of her peacock fan turns to him; she laughs and his colour comes back |

`source/vox.py` block modelling and figures, `sets.py` worlds, `scenes.py` action, `path.py` camera, `lettering.py` words (`layout.py` makes `words.json`).
Render with `reels/shared/render.py`, `DEPTH=1 LIGHT=1`, 6 samples, frames 0–1532 at 30 fps. `NOTEXT=1` gives the film without words. Word times come from speech-recognition software (about 0.1 s), not by ear. The song is not stored here.
