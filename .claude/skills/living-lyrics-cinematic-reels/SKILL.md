---
name: living-lyrics-cinematic-reels
description: Create original, silent, cinematic vertical music-inspired Reels for Instagram from a song title, mood, user-supplied audio, exact lyrics and line-by-line meanings, or user-provided lyric/timing cues. Use for cinematic lyric visuals, miniature emotional worlds, surreal visual poetry, 2D/3D motion design, detailed scene planning, typography, animation, or rendering 15–60 second reels for later official Instagram audio pairing.
---

# Living Lyrics — Cinematic Music Reels

Create visually exceptional, emotionally legible, original Reels that belong to one recognizable artistic universe. Convert the emotion into an animated world, not a caption over unrelated stock footage. The user adds matching official audio inside Instagram after export.

## Start here: approval first

For every new song read [approval-first-workflow.md](references/approval-first-workflow.md). Send the meaning and visual plan, wait for approval, then build. Where it differs from the text below (including the look, which may change from song to song), it wins.

## Core identity (mandatory)

- **Miniature Emotional Worlds** define how the world looks: believable handcrafted scenes, architectural and personal details, tactile material, intimate human scale, cinematic depth and motivated light.
- **Surreal Visual Poetry** defines how it behaves: impossible but meaningful scale, perspective, spatial connections and transformations that make an emotional idea visible.
- Use either foundation as the dominant treatment, preferably with complementary elements from the other. Support with limited living-memory collage, illustration, sculptural typography and other techniques. Never turn the project into an unrelated art style for each song.
- Preserve the same design DNA across the feed: warm/cool light relationships, tangible surfaces, controlled cinematic composition, small environmental motions, intentional typography and emotional symbolism. Do not repeat the same train, moon, couple, palette, floating island or camera movement by default.
- Every frame should be carefully composed; every scene must be designed for actual animation. Zooming a flat image is not sufficient. Animate independent foreground, subject, midground and background layers plus motivated lighting or transformation.
- Favor restraint: meaningful details, calm negative space, clear silhouette, precise hierarchy. No excessive glow, confetti, generic AI fantasy, arbitrary metaphors or viral promises.

Read [visual-identity.md](references/visual-identity.md); inspect [approved-visual-identity.png](assets/approved-visual-identity.png), [miniature emotional world keyframe](assets/miniature-emotional-world-keyframe.png) and [surreal visual poetry keyframe](assets/surreal-visual-poetry-keyframe.png). These original images are reference standards for the visual identity and frame-level detail, not finished backgrounds to animate by zooming, mandatory motifs, or scenes to repeat in each reel. Build independent moving assets/planes and an original composition.

## Operating modes

1. **Design a reel:** provide a concise creative treatment, visual arc, shot-by-shot scene plan, asset list, timing status and feasibility notes. If the user asks only for ideas or visual designs, do not render unnecessarily.
2. **Produce a reel:** plan, generate/build differentiated assets, animate with the available renderer, preview, revise and export. Do not stop at prompts or storyboard when actual production was asked and the environment can render it.
3. **Batch production:** create one approved visual pilot first; reuse technical systems and quality gates, but tailor each song's emotional metaphor, setting and staging. Never fake completed renders.
4. **Refine:** preserve all approved aspects of the existing reel; change only the requested elements and those technically necessary to maintain quality.

## Primary workflow: interpretation-first

The preferred input package is the user's chosen song audio segment, the exact lyric text they supply, and a line-by-line meaning/interpretation prepared by the user or another AI from supplied material. Treat these meanings as the creative direction and do not replace them with your own interpretation without reason. Preserve exact supplied text, label any ambiguous meaning, and flag unclear or conflicting lines. Use [lyric-meaning-brief.template.md](templates/lyric-meaning-brief.template.md) and [lyric-meaning-workflow.md](references/lyric-meaning-workflow.md).

1. Receive the audio reference + exact supplied lyric lines + meanings. Ask only for missing essentials; timing can be measured from supplied audio if supported.
2. Build a coverage map of lyric/meaning IDs to visible original story actions. Group connected lines into the same scene if appropriate. Every supplied meaning must be addressed by a visible action, composition, transformation or deliberate sustained state; do not require one new shot per line.
3. Preserve exact user-supplied lyrics in separate editable typography if the user wants lyrics displayed (default yes when they have provided exact lyrics for a lyric Reel). The meaning is an internal creative brief, not a subtitle, narration or an on-screen explanation unless separately requested.
4. Align animation and lyric reveals to verified cues from the user-provided recording or timestamps; if unavailable, explicitly mark provisional. Export video silent so the user can add audio in Instagram. The supplied song is a synchronisation reference, never generated or fetched.

## Inputs and audio boundaries

Gather only information needed to proceed: song/title or emotional theme; desired duration (default 30–45s for exploratory concepts, up to 60s when justified); user-selected version/offset; any user-supplied lyric text/timing or audio; preferred renderer/available workflow; language/text choice. Use previous preferences rather than reasking. If only a title was provided, create an original silent concept based on broad emotional themes; do not retrieve or reconstruct protected audio, lyrics, melody, hooks or other portions. Do not synthesize, download, extract from a platform, recreate or embed songs. If supplied audio is available, use it for measurement and sync; do not include it in delivery. If exact lyrics are supplied by the user, use only those lines and preserve spelling; otherwise omit exact lyrics and use symbolic visuals or original non-lyrical labels only when requested. Do not fill gaps from memory. Never claim precise synchronization without a reference and verified offset. Offer a provisional silent timing plan when reference is absent, clearly mark it.

No narration, voice generation, ElevenLabs, spoken script, generated soundtrack, sound effect bed or audio track. Do not require a voiceover or narrate the music. A visual storyboard is required, not a narration script.

See [timing-and-audio.md](references/timing-and-audio.md) before any synced work.

## Production sequence

1. **Preflight.** Determine actual available tools, permissions, rendering method, font/shaping support, asset generation and export capability. Keep an established renderer/workflow if one exists. If absent, select the lightest method that delivers layered compositing and scene motion. Consult [production.md](references/production.md). Do not promise Blender, Remotion, image generation, GPU rendering, exact audio availability or direct Instagram publishing without verifying capability.
2. **Choose an emotional premise.** Summarize in one original sentence: emotional conflict, what changes, why the viewer will feel it. If choosing a song list, apply [song-selection.md](references/song-selection.md). Prefer widely remembered verses and depth over transient beat popularity; remember familiarity is a hypothesis unless supported by evidence.
3. **Choose the dominant foundation.** Select miniature-first, surreal-first or balanced. Define one motif, palette, material system, recurring object / character, and light logic. Read [visual-metaphors.md](references/visual-metaphors.md), [worldbuilding.md](references/worldbuilding.md), [color-light-materials.md](references/color-light-materials.md).
4. **Develop the anchor frame.** Design one vertical hero frame with visible subject, negative space and depth. If possible generate/render a representative still, then use it as the continuity anchor. Do not substitute pretty moodboards for scene geometry. For production, test a short motion sample at low resolution before multiplying scenes.
5. **Build the visual arc.** Use a hook with immediate visual intrigue (no title-card delay), establish, evolve, intensify, resolve or loop. Allow lyrics and emotion room to breathe. Typically 5–12 purposeful shots for 45–60s, not mechanical cuts every line. Read [composition-camera.md](references/composition-camera.md), [motion-transitions.md](references/motion-transitions.md), and [retention.md](references/retention.md).
6. **Plan and lock timing.** Use [scene-plan.template.json](templates/scene-plan.template.json) as a machine-readable model, filling all fields. Choose exact frame rate and frame ranges; each shot gets original concept, geometry/layers, independent motions, camera, transition, light, and optional verified user-supplied lyric placement, and which supplied meaning IDs the shot covers. Keep gap-free, overlap-free scene ranges with explicit transition ownership. Use [timing-and-audio.md](references/timing-and-audio.md) and [typography.md](references/typography.md). Apply [validate_plan.py](scripts/validate_plan.py) if Python is available.
7. **Build scenes and composite.** Prefer genuine 3D/2.5D parallax, mesh or vector animation wherever supported, and intentional 2D graphic overlays where appropriate. Generate individual clean assets with coherent scale and texture; avoid flattened text in AI imagery. Keep editable source, layers, camera paths, typography and asset files. If rendering is unavailable, deliver a production-ready scene plan with the exact missing capabilities identified. See [integration-2d-3d.md](references/integration-2d-3d.md) and [production.md](references/production.md).
8. **Preview and test.** Check sample frames from every scene and every transition, watch at 1x, verify sync against user-provided reference when present, assess typography and mobile readability, and verify the silent track. Fix continuity, frame clipping, motion and lighting flaws, not merely note them. Use [quality-control.md](references/quality-control.md).
9. **Deliver.** For production requests, deliver a verified vertical silent MP4, source project if possible, scene plan and a short audio alignment handoff. Default 1080x1920, 30 fps CFR, H.264/yuv420p, MP4 fast start, no audio streams; 24 fps is acceptable if agreed and renderer supports consistent cadence. Duration 15–60s; 60s is an allowance not mandatory. If a tool cannot provide full resolution/rendering, say so honestly. Name reels by song/project and version; never imply Instagram publication.

## Guide index

| Load | Guide |
|---|---|
| Every design | [Visual identity](references/visual-identity.md), [2D/3D integration](references/integration-2d-3d.md) |
| Story and staging | [Visual metaphors](references/visual-metaphors.md), [Worldbuilding](references/worldbuilding.md), [Light and materials](references/color-light-materials.md) |
| Shot construction | [Composition & camera](references/composition-camera.md), [Motion & transitions](references/motion-transitions.md), [Typography](references/typography.md) |
| Preferred creative input | [Lyric-meaning workflow](references/lyric-meaning-workflow.md), [lyric-meaning brief template](templates/lyric-meaning-brief.template.md) |
| Timing / song choice | [Timing & audio](references/timing-and-audio.md), [Song selection](references/song-selection.md), [Retention](references/retention.md) |
| Render | [Production](references/production.md), [Quality control](references/quality-control.md) |
| Practical patterns | [Scene recipes](references/scene-recipes.md), [Original storyboard examples](references/storyboard-examples.md), [Prompt patterns](references/prompt-patterns.md) |
| Machine-readable handoff | [Scene plan template](templates/scene-plan.template.json), [Plan validator](scripts/validate_plan.py) |

## Editorial defaults

Target a Hindi-music audience while supporting Hindi/Urdu text and Roman-script transliteration when the user chooses. Never treat Urdu calligraphic shaping or Devanagari matras as individual animated letters. Use a song-specific palette rather than a fixed filter. When user supplies lyric text for a lyric Reel, default to showing it in readable, carefully integrated typography at the correct cue; reserve text-free moments for meaningful pauses. Do not show the interpretation as explanatory text unless specifically requested. Frame the strongest metaphor in the first seconds and use an evolving visual payoff rather than an attention-grabbing gimmick. Think critically: challenge choices that are impractical, repetitive or weak, explaining a better creative alternative. Maintain quality for the entire duration instead of spending all effort on an opening still.
