---
name: three-d-lookdev
description: "Use when developing 3D materials, light and render look."
version: 0.1.0
author: Carbo, Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [3d, lookdev, materials, lighting, rendering]
    related_skills: []
---
# 3D Lookdev: Material, Light and Image

Develop a reproducible look from the project's target.
The pilot remains `procedural-blender-animation`; lookdev owns materials, lighting and the rendered look.
Do not move the character or change the acting to solve a lighting problem.

## When to Use
- Build a look bible, a palette, a value hierarchy and materials.
- Compare PBR, NPR or hybrid solutions according to the brief.
- Diagnose rendering, aliasing, noise, temporal instability or compositing mismatches.
- Do not use to impose an inherited style or render pipeline.

## Prerequisites
- Read the brief, artistic targets, outputs, aspect ratio, frame rate and delivery conditions.
- Inventory authorized assets, units, approved cameras and representative animated ranges.
- Discover the software, version, engine and resources actually available.
- Read the pilot and its [shared contract](../procedural-blender-animation/references/agent-contract.md).
- Report a missing contract to the pilot before any shared write.
- Define a single writer per file; have the camera, mesh, rig and animation owners named.
- For a specific Blender feature or setting, consult the official documentation for that version.
- Load `references/workbench.md` and prepare `templates/handoff.md`.

## Inputs and Outputs
- Inputs: target, authorized references, versioned assets and production limits.
- Outputs: bible, documented presets, comparable tests, materials/lights and handoff.
- Define the visual and temporal criteria before choosing the winning variant.
- No engine, shader, palette or view transform is universally prescribed.

## Procedure
### 1. Write the target bible
Describe the palette, value ranges, material families and scale of detail.
Tie each choice to the intended read, the subjects and the delivery media.
Distinguish sequence-wide constants from intentional per-shot variations.
**Output:** bible with authorized reference images, observations and visible criteria.
**Gate:** a comparison can be judged against these criteria, not just "looks nicer".

### 2. Build a stable test bench
Use representative assets and framings without modifying their approved poses.
Lock the engine, version, units, exposure, color management and view transform.
Isolate diagnostic lighting, test materials and output processing.
Save the control; a comparison changes one variable or one declared group.
**Output:** reproducible control scene or configuration with recorded conditions.
**Gate:** differences between variants can be attributed to the modified parameters.

### 3. Develop the materials
Choose PBR, NPR or a mix based on the target and its constraints.
Observe light response, values, reflections, transparency and the scale of relevant patterns.
Check UVs and scale with modeling without silently fixing their source mesh.
Do not use texture to hide a silhouette flaw or poor exposure.
**Output:** named material families, parameters and comparable views.
**Gate:** the intended properties remain readable under representative lighting.

### 4. Design the lighting
Compose the value hierarchy and separation according to the bible and the approved framing.
Test direction, size, intensity and environment through controlled variations.
If the geometry or camera causes the problem, ask its owner for a decision.
For light linking or any specific feature, confirm availability and behavior in the actual version.
**Output:** documented lighting setup and per-shot exceptions.
**Gate:** the subject and the dominant information read without moving the character.

### 5. Test the render over time
Choose a clip covering reflections, thin edges, shadows and risky motion.
Compare sampling, aliasing and denoising against non-denoised controls when available.
Evaluate DOF and motion blur only if requested or explicitly proposed.
Confirm options and limits against the official sources for the version in use.
Play clips back at real speed and examine consecutive suspicious frames.
**Output:** still/animated comparisons, measured cost and localized defects.
**Gate:** no distracting defect per the agreed criteria, not just a clean still frame.

### 6. Stabilize compositing and output
Define invariants: color management, exposure, passes, alpha and order of applicable operations.
Separate render fixes from approved creative treatments.
Compare input, composite and encode under the intended delivery conditions.
Do not assume the viewport and the final file share exactly the same display.
**Output:** reproducible output chain with parameters and control images.
**Gate:** no unintended shift in values, color, edges or transparency is observed.

### 7. Qualify and hand off
Measure a sample before a long render and have the pilot arbitrate quality vs. cost.
Check consistency across representative shots without flattening intended variations.
Deliver the look sources, authorized dependencies, settings and review evidence.
If no temporal playback or final output was examined, state it explicitly.
**Output:** updated bible and a handoff distinguishing what is settled, limits and external requests.
**Gate:** every criterion has evidence or a missing-check status.

## Tools and Evidence
- Use `read_file` and `search_files` to discover the project's settings and assets.
- Use the available tools to render and open the actual results.
- Examine images with `vision_analyze` when available.
- Record the actual version before citing a feature; do not invent a universal setting.
- Keep parameters, clips, timing measurements and variable changes.
- A series of stills does not prove the absence of flicker on playback.

## Pitfalls
- More samples do not necessarily fix detail aliasing or a poor hierarchy.
- Denoising can change perceived detail; also judge its actual temporal stability.
- An exposure tweak can mask a material problem without solving it.
- DOF and motion blur can hide a defect but can also remove the main information.
- Do not move the subject, modify the camera or rewrite the animation without an interface agreement.

## Verification
- [ ] Bible ties palette, values, material and detail to criteria from the brief.
- [ ] Tests isolate variables and declare exposure, lighting and view transform.
- [ ] PBR/NPR chosen according to the target, not an imposed preference.
- [ ] Specific features confirmed for the actual version and engine before use.
- [ ] Sampling, aliasing, denoise, DOF and motion blur addressed according to applicability.
- [ ] Animated clips played back, or temporal status explicitly `NOT_OBSERVED`.
- [ ] Compositing and encoding invariants checked against controls.
- [ ] Handoff includes `PASS`, `REVISE`, `BLOCKED`, `NOT_OBSERVED` and evidence.
