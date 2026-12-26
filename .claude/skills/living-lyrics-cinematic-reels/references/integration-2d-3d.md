# Integration of 2D, 2.5D and 3D

## Choose based on what needs to move

| Treatment | Best for | Required movement/verification |
|---|---|---|
| Actual 3D | Camera orbit, complex spatial geometry, moving characters, refracting/reflective objects | Test silhouette, geometry collisions, shadows, depth, material, camera |
| 2.5D compositing | Painted cities, miniature landscapes, cutout figures, layered rooms | Independent Z-depth/parallax, occlusion, true edge separation, consistent perspective |
| 2D motion | Hand-drawn elements, ink, graphic accents, words, cut paper | Intentional paths, timing, stroke/shape animation, clear hierarchy |
| Hybrid | The default creative aim when warranted | One perspective, light direction, grade and timing; no pasted-in look |

Do not use 3D for everything solely because the reference style is cinematic. For limited tools, choose 2.5D with independently layered raster/vector assets and convincing shadows. Standalone still with camera Ken Burns effect is not a full scene.

## Construction

1. Previsualize a vertical composition. Define horizon/vanishing point and coordinate system. Set foreground occluder, hero plane, secondary midground, distant background, atmospheric overlay and optional text plane.
2. Create clean source assets: transparent isolated objects/characters where possible, background with enough overscan for motion, optional shadow and depth masks, distinct animated parts. Do not bake lyrics into image generation. Generate original texture maps or draw materials procedurally; don't reuse elements from third-party reels as output assets.
3. Assign depths and projected scales. Move near layers faster than distant layers during camera translation. Do not shift parallax by a uniform amount. Leave extra image margins around pan/zoom/camera paths and preserve edge coverage.
4. Composite contact shadows, local reflections, occlusion, highlights and atmosphere across layers. Pass color temperature from 3D into 2D. Use believable depth-of-field with the focal subject sharp; raster 2D text stays readable.
5. Animate independent elements (e.g. bent grass, main figure head shift, steam, distant traffic, light passing across a wall) at distinct speeds and phases. Avoid globally wobbling every layer, uncontrolled cloth distortion and competing opacity pulses.
6. Check motion endpoints, joins, flicker, cutout edges and camera reveal. Preview a 2–5s shot. If the method cannot support the visual, alter the implementation (simplify camera, construct actual geometry, reduce number of moving objects) rather than sacrifice the world's coherence.

## Layer and shot order

Suggested renderer-neutral structure: sky / distant horizon → remote structures → environmental medium → terrain → scene props and actor → contact shadows/lighting according to depth → foreground framing → graphics/text → final grade. Use actual depth/occlusion order if supported, not blind compositing. Keep scene/world coordinates separate from screen-space typography.

For letters transformed into spatial objects, use user-provided text shaped first, then rasterize/render paths or original non-lyrical geometry; preserve a readable screen-space equivalent only if needed/requested. For a memory becoming a room, animate a masked reveal and depth separation while the paper folds; not a dissolve between unrelated finished pictures.

## Feasibility ladder

- If visual generation + camera/render tools available: generate anchor design, create coherent clean layers/meshes, animate, grade.
- If code-only: create a designed world with reusable shapes, textures and geometry (e.g. projected vector paths, procedural lighting, canvas/WebGL or supported compositing renderer), and test whether depth/animation actually delivers the aesthetic. Do not pretend flat geometric output is photoreal.
- If still-image tools only: provide original keyframes, separated assets where possible, motion directions/timing, and explain that a final animated MP4 requires another renderer.
- If planning-only: deliver executable shot specs and asset prompts, not fabricated files or false rendering claims.
