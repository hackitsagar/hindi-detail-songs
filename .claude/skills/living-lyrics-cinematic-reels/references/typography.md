# Typography and text integration

Use typography as a storytelling material, not a compulsory subtitle system. The primary content is cinematic visuals. Never invent or fetch missing song lyrics, translations or transliterations. Use exact user-provided text (or user requests for original non-lyrical text), and verify all supplied spelling and timing. For the preferred lyric-plus-meaning input package, display the exact supplied lines by default when making a lyric Reel. The line's meaning is creative guidance only, not additional on-screen text. If no exact lines were supplied, prefer no lyrics displayed, and ask for text if the user expects lyric typography. A title only when requested; avoid title card and creator watermark clutter by default.

## Language and shaping

- Devanagari: use a font with Hindi coverage and proper shaping (e.g. Noto Serif Devanagari, Noto Sans Devanagari if installed and licensed). Preserve syllable/grapheme clusters, conjuncts and pre/post-base matras; do not animate Unicode code points separately.
- Urdu: use shaping and correct right-to-left direction (e.g. Noto Nastaliq Urdu or appropriate installed Urdu font). Preserve joining, ligatures, diacritics and baseline; test mixed-script/numbers. Use right-aligned layout where appropriate.
- Latin / Romanized Hindi: use restrained serif for poetic lines or humanist sans for high readability; verify spelling user supplied, don't automatically change language or romanization.
- Font choices depend on available, properly licensed assets. Never assume font installed. Test glyph render and shaping via the actual renderer. Use cluster-aware text rendering and export as shaped paths/transparent layer if necessary. For rasterization, work at native or higher resolution, not low-res screenshots.

## Hierarchy and legibility

Use one primary type family and one complementary family at most per reel. Line breaks should follow phrase meaning, not automatic orphaning. Prefer 1–2 lines per reading group, size around 60–96px for prominent Devanagari/Latin at 1080 canvas when appropriate; adjust to actual shaping, reading distance and line length. Smaller supporting text only if necessary and legible on phone. Do not assume these values meet every script's x-height. Allow comfortable line spacing; Urdu Nastaliq can require more vertical space. Keep type within safe working guide x90–890/y220–1450 and test against real overlay. Use high contrast, soft local shadow or minimally darkened backing if needed. Typography must be clearly readable without pausing.

## Scene-integrated treatments

- Engraved/cutout words on physical material, projected onto wall/water, paper strips or a controlled foreground plane.
- Screen-space lyric overlay with sophisticated placement when 3D text would degrade reading.
- Reveal by mask, line emergence, moving light, gentle tracking or carefully controlled stagger by whole phrase or shaped cluster. No bouncing karaoke by default; no automatic word-for-word emphasis unless accurate timing and requested.
- Allow text to hold long enough; do not show future lines or reuse a phrase out of time unless user requests design exploration (label as such).
- Keep text composited in editable layer and use shaped text as the source. Never rely on image generation for exact lettering; manually proofread visible frames against user input.

If physical text wraps, curves, reflects or is partially occluded, retain one clearly readable presentation if requested. Avoid huge numbers of type sizes, ornamental badges, arbitrary English motivational lines, and non-lyrical caption filler.
