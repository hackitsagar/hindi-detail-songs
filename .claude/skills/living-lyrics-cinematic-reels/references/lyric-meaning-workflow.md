# Lyric-to-meaning creative handoff

The user chooses the song, supplies the reference audio and exact lyric lines, and brings a line-by-line interpretation prepared by them or an AI using the user-supplied text. Claude's main job is visual translation and production. Do not require a narration script. Do not generate, fetch or reconstruct missing song lyrics, audio, recognizable music, timings or melody. Do not promise exact matches before verification.

## Input contract

- Song identifier and version if known, chosen segment, intended duration (15–60 seconds), reference file and reference offset when known.
- User-provided exact lyric lines, grouped into stable IDs (L01, L02…). For each, record the plain meaning, emotional subtext, optional contextual clue and the user's visual preference if any. User can provide the meaning in English, Hindi or another preferred language. Use clear original paraphrases and emotional nuance; no request to reproduce absent text.
- Optional start/end time relative to selected segment, or ask renderer to locate cues from the supplied audio. Timing remains provisional unless verified or provided.
- Display lyrics? Default yes when exact supplied lines are intended for a lyric Reel. If not provided, use visual-only or ask for text. Never show meaning notes unless explicitly requested.

Use [the blank brief](../templates/lyric-meaning-brief.template.md). A simple table is sufficient; do not force extra formatting on the user if they already sent a clear meaning sheet.

## Translate, do not merely illustrate

1. Review all meaning rows in order; ask a brief clarification if interpretation conflicts with desired visual direction. Respect distinctions like quiet longing vs visible grief, gratitude vs devotion, acceptance vs resignation. Keep story-specific nuance.
2. Write one original emotional premise spanning all rows. Choose miniature-first, surreal-first or balanced. Create a stable motif, world and visual grammar; select a mood palette and hero object.
3. Build coverage map: for each line ID specify intended visible action/state, spatial metaphor, optional text treatment, start/end frames if known, and scene IDs. A line is covered when visuals express its supplied meaning: it need not create a separate scene. A held gaze or slow light shift can be a purposeful state.
4. Group connected rows into a single evolving world. Mark emotional turning points where a camera shift, transformation or meaningful scene transition is warranted. A repeated refrain may reuse motifs in an evolved state rather than duplicate identical frames.
5. Resolve timing relative to supplied reference. Use frame-accurate real cues if supported; otherwise mark provisional. Don't force a musical rhythm invented from the title. Keep original supplied lyrics in editable text layers; verify spelling and shape at render time.
6. Review the plan against every row to avoid overlooked mean­ings, generic imagery and mismatched emotion. Validate structure if possible with scripts/validate_plan.py. Perform visual QA independently of validation: metadata coverage cannot prove actual communication.
7. Produce the silent Reel and alignment handoff. Do not bake user-provided audio in delivery. Final official song audio is added independently by the user in Instagram.

## Coverage example (no existing lyric or audio)

| Line ID (placeholder) | User's meaning description | Original visual interpretation | Scene grouping |
|---|---|---|---|
| L01 | The person anticipates the arrival of someone important. | Tiny platform, traveler facing one illuminated window. | s01 |
| L02 | The wait feels longer than expected, but hope remains. | Platform shadow extends; distant train light approaches slowly; same actor and environment. | s01 |
| L03 | Accepting that another future may be possible. | A reflection becomes a new pathway, opening a second destination. | s02 |

Interpretation notes are not lines of a song and not onscreen captions. Real project IDs should use exact user-supplied text and timings, and story premise should change for each song. If timing is unknown, leave it unknown.

## Art direction quality rule

For every important emotional turn, choose an intentionally designed metaphor at the level of concept, silhouette, detail, layer motion and visual evolution. Do not translate each word into separate icons. Keep worlds coherent, retain intimate miniature scale and surreal visual poetry as core, vary motifs, and keep the meaning readable with audio muted.
