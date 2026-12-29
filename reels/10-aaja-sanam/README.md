# Reel 10 – आजा सनम

One girl on a swing made for two. He is never there: he exists only as a shadow drawn by the moon.

| Words | What the picture says |
|---|---|
| आजा सनम | flight over a dead land to one lamp, one girl, one empty seat she keeps stroking |
| मधुर चाँदनी में हम | a honey-coloured drop runs down from the moon into her palm; a second shadow walks in |
| तुम मिले तो / वीराने में भी | on "तो" the shadows join hands; flowers grow where his feet should be |
| आ जाएगी बहार | the whole waste comes into flower |
| झूमने लगेगा आसमाँ ×2 | the lens rides the swing, the stars hang and sway, the moon swings; then the shadows dance and the sky turns |
| कहता है दिल / मचलता है दिल | her heart comes out on a thread, whispers, then tugs like a child |
| मोरे साजन, ले चल मुझे तारों के पार | the swing leaves the ground, hung from two stars; beyond them two silhouettes before the moon |
| लगता नहीं है दिल यहाँ ×2 | back on the bare ground, alone; the heart will not stay with her and settles on his empty seat |

The last frame is the first one, so the reel loops. `source/path.py` is the single unbroken camera; `source/lettering.py` stands every word of `words.json` in the scene. Word times were measured by speech-recognition software (about 0.1 s), not by ear.
Render with `DEPTH=1`, frames 0–1083 at 30 fps. `NOTEXT=1` gives the film without words. The song is not stored here.
Frames 812-815: rendered twice (`HIM=1`, `HIM=0`) and mixed by `source/dissolve.py`.
