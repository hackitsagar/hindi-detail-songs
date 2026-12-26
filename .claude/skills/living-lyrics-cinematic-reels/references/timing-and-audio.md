# Audio reference, lyric timing and silent handoff

## Interpret first, then align

When the user supplies exact lyric lines plus meanings, attach a stable line ID to each pair and align the supplied lines against the provided audio or supplied timecodes. Map each meaning to visible changes in the scene plan, not to generic word-by-word illustration. A line can evolve one continuous shot or cross a shot boundary; related lines can share an emotional environment. Keep interpretation and text separate: show exact supplied lyric text if requested/defaulted for a lyric Reel; do not show the explanatory meaning or add narration. If some lines lack timestamps, resolve via the user-provided audio or mark local timing provisional. Do not claim precise cue sync based on a meaning sheet alone. See [lyric-meaning workflow](lyric-meaning-workflow.md).

## Three timing states

- **Verified reference:** user supplied audio and chosen segment; measure actual duration/offset and cues from provided material. Distinguish exact reviewed cue frames from approximate detections. Check onset and ending by listening/analysis as tools permit.
- **User cue sheet:** user provided timing/lyric rows or beat timestamps. Validate ascending time, segment length, version and intended offset. Synchronize to these supplied cues; do not claim audio verification.
- **Provisional concept:** only a title/theme or untimed notes. Design a silent visual with an independently paced arc. Label duration/scene boundaries as provisional; don't invent song timestamps, lyrics, beats or music from memory. Request exact source/timing if precise synchronization is required.

Use only user-provided audio as the reference. Never fetch songs or lyric text from external sources, synthesize/match recognizable melody, hook, instrumental or protected composition, recreate lyrics/timed sequences, or embed music, even if muted. Do not embed copyrighted recordings in the skill. No narration or generated soundtrack. The user independently chooses official audio in Instagram subject to track availability, licensed duration, account type and regional restrictions. Do not bypass unavailable or restricted audio.

## Process provided reference, if applicable

1. Record reference filename/source, song version (studio/live/remix if supplied), exact start offset in that version, segment duration, timing origin. If offset relative to Instagram version is not known, say unknown; don't guess.
2. Use local playback/waveform detection or user timing to identify strong audible cue locations (phrase boundaries, pauses, transitions, broad beats). Detection is a candidate, not automatically the sung syllable. Verify with the supplied material and chosen timing. If tool support is absent, request a cue sheet.
3. Map internal timeline t=0 at chosen segment start. Set exact FPS. Frame = round(local_seconds × fps). Align important visual events to confirmed cues within the intended tolerance (e.g. 1–2 frames when verified, not arbitrary precision). If grid is drifting, prefer cue landmarks instead of guessing tempo.
4. User-provided lyrics/cues only: preserve exact lines and place their reveals at verified times, including rests. If unavailable, animate without lyric text. Typography may hold across a sustained phrase rather than chase every word.
5. Build visual shift at phrase or emotional event, vary movement within shots, hold after major reveals. Do not force constant cut-per-beat.
6. Play through using user audio only as a local editing reference; no audio in exported MP4. Verify reference alignment in preview before final; no retained audio stream (including silent placeholder tracks).

## Handoff

Supply title/version as user provided, output fps/duration, intended reference start offset if known, cue timing status, first visible alignment landmark (visual-only; no copied lyric text needed), end landmark, and any uncertainty about matching Instagram audio segment. The user selects audio and adjusts offset in Instagram. If Instagram only offers shorter segment or different version, revise a visual cut when user supplies it; don't reconstruct missing audio. If reference is missing, deliver provisional silent timings and say exact sync needs the chosen reference.

## Timecode conventions

Use integer frames, zero-based, with end exclusive. For duration 60s at 30fps, frame range [0,1800). Each scene [start,end) touches next; export exactly duration_frames/fps. Transitions fit within timeline or use render handles not duplicated frames. Keep separately noted reference-start offset in seconds; use timeline local cue times. Use exact numeric frame values for verification; human-readable timestamps can be UI notes.
