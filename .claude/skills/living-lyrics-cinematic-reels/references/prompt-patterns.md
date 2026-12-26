# Prompt patterns for original assets and production

Prompts are specifications adaptable to available tools, not substitutes for animation. Build a clean vertical keyframe plus separated components or geometry. Avoid prompts asking to copy an existing video, movie scene, protected character or artist's specific artwork, or to bake copyrighted lyrics or generated fake text into imagery.

## Anchor frame

"Original vertical 9:16 cinematic miniature diorama of [unique setting], [small anonymous original character or object] at [precise position], emotional premise [theme]. Main physical metaphor [single meaningful impossible relationship]. Materials [wood/paper/stone etc.], scale cue [specific object], foreground [occluder], midground [hero], background [distant geography]. Motivated [light direction/source] with [palette and grade]. Camera [angle-lens/focus]. Soft atmosphere, precise details, clean silhouette, negative space [placement] for optional editable text. No baked text, logos, watermarks, existing film frames or unrelated fantasy clutter. Preserve coherent physical contact and light."

## Separated production layers

"Use the approved anchor frame's original world design. Produce [specific layer asset] with consistent camera perspective, lighting, palette, scale and material. [Isolated alpha where supported / clean extended background without hero for later parallax / intermediate transformation state]. Keep edges intact and permit [motion]. No text, no duplicated hero, no extra props. Match previous reference only for design continuity."

## Shot animation

"Shot [id], [start,end) frames. Primary action [specific change]. Camera [move/hold with start/end composition]. Animate independent layers: foreground [action], actor/object [action], background [action], light/atmosphere [action]; natural phase offsets, easing and contact shadows. Keep the motif readable at portrait size. Maintain supplied design lock. Transition via [object/occluder/material] within allocated frames. Respect provided timing cues only; no audio or generated lyrics."

## Motion implementation instruction to Claude

"Build the shot in the renderer available in this project. Separate editable layer/mesh objects, define data-driven timeline, generate assets or construct them procedurally where supported, implement animation with deterministic timing, render a low-resolution preview and inspect the transition. Rework if result is a static slideshow or cannot match direction. Deliver the verified silent MP4 and source; explicitly report actual limits if a renderer is unavailable."

## Batch variation

"Keep the founding miniature/surreal identity, visual quality, language/shaping, source naming, render settings and quality gates from pilot. Change premise, motif, composition, setting and color/lighting according to the new broad emotional theme. Don't reuse a scene or change style arbitrarily. Provide distinct visual concepts and timing statuses for each reel; never retrieve music or fill missing lyrics."

## Preferred input handoff prompt

"Use Living Lyrics. I am providing the selected song audio reference (for synchronization only), exact lyric text I want shown, and a line-by-line meaning sheet. Follow the meanings as the creative brief; map every line ID to a visual action or sustained meaningful state, grouping lines into scenes when natural. Keep the two visual pillars consistent. Match timing to the supplied reference if tools permit, proofread the user-provided text, and create genuine independent layered motion. Deliver silent MP4 plus scene plan, source when possible, and alignment handoff. Do not generate or retrieve music, additional lyrics or narration. If reference timing is uncertain, flag the precise uncertainty."
