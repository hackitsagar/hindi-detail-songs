# Renderer-agnostic production workflow

Work within the user's existing project and available environment. Confirm available rendering and image-generation capabilities, shaping/font tools, storage, performance, dependencies and file export before choosing a method. Do not assume external generators or access to services. Use real image generation if supported for original anchor stills and assets; if unavailable, design original geometry manually or procedurally with honest fidelity. Do not substitute external providers unasked. If user has a Remotion project, use its established components and conventions rather than migrate. Use Blender, a supported compositor, HTML/CSS/canvas/WebGL-based frame rendering or any available tool only where it can produce genuine controllable motion and quality. A static image sequence with artificial camera zoom fails.

## Architecture

Keep project deliverables separate from skill files. Suggested project:
```
project/
  source/                 # renderer files and editable scene components
  assets/                 # licensed or original assets; no embedded song
  design-lock.md          # visual identity for this project
  lyric-meaning-brief.md  # user's supplied exact lines/interpretations if present
  scene-plan.json         # deterministic timing, meaning coverage, shot specification
  previews/               # low-res motion/still tests
  exports/                # silent final and cover if useful/requested
  alignment-handoff.md    # version/offset/status, no copied audio
```
If the user supplied audio, keep it as a local temporary editing reference (not part of deliverables unless separately requested and user-provided). Avoid retaining other unnecessary copies. Name assets by shot ID/layer/state; use manifest if many. Capture dependencies/license and asset origins. Keep sources editable whenever possible.

## Implement and validate

1. Define composition resolution, FPS and duration once. Use frame-based timeline; arbitrary wall-clock animation time can cause drift. Make output deterministic: seeded random ambient detail, no time-dependent external data, defined keyframe order and easing. Use transform hierarchies for independent layer motion and coordinate changes.
2. Build representative shot at target style. Render anchor still and 2–5s preview at reduced resolution; inspect pixel detail and motion. Fix lighting, edges, shaping, render performance, correct frame pacing, camera and match before scaling up. Make an honest call about feasibility; if tool cannot support high-end look, produce better achievable layered design and explain compromises.
3. Build common components: world depth/camera, ambient effects constrained to setting, grade, shadow, environment lights, type layout, transition mask. Reuse systems, not all scene content. Each shot should have a distinct visual contribution.
4. Build shots in layers with overscan and correct occlusions; animate from scene plan. Use render handles for transitions if necessary. Export scene samples, including first, mid, last and transition boundaries; inspect at phone size and individual frames.
5. Assemble timeline exactly to frame ranges. Check duration and gap/overlap; verify sync only with appropriate reference. Review real-time motion and actual playback for stutter and continuity. Avoid overloading render machine; render incremental sequences or proxies and resume if interrupted. If reproducible render is impossible, provide detailed production artifacts and explain what was not rendered.
6. Render final silent MP4 with native portrait framing, no overlays from Instagram, no borders, no audio streams. A 30fps CFR default; 24fps allowed by request. Use H.264 (yuv420p), appropriate CRF or bitrate, fast-start; avoid claiming Instagram will preserve all quality. Verify using ffprobe/actual supported inspector. See quality-control guide.

## Example final encoding (adapt paths/available tools, run only when FFmpeg is available)
From a correctly timed native-size silent video or video with a local reference track, explicitly map video only:
```sh
ffmpeg -i input.mp4 -map 0:v:0 -an -c:v libx264 -preset medium -crf 17 \
  -pix_fmt yuv420p -movflags +faststart output-silent.mp4
ffprobe -v error -show_entries stream=index,codec_type,codec_name,width,height,pix_fmt,avg_frame_rate,r_frame_rate,nb_frames:format=duration -of json output-silent.mp4
```
Use final encoding from native-size input. If renderer produces variable frame timing or wrong size, correct upstream or explicitly adapt frame rate / scaling with careful QA. Avoid unnecessary regeneration; don't stretch images. If output is non-CFR verify frame-level timestamps; container reports alone don't always prove CFR. No music muxing, no soundtrack downloads, no generated background audio.

## Deliverable expectations

If plan requested: visual treatment, plan with start/end frames, layers, motion, typography status, design lock and capability notes.
If production requested: verified silent video, source if possible, plan and timing handoff, concise quality notes. Include actual rendered resolution, FPS and duration. If partially rendered, distinguish produced assets from planned items. Do not claim completed video based on a storyboard or code that wasn't executed.

The artist may adjust visual scene pacing after seeing the pilot; version deliverables rather than silently overwrite approved outputs.
