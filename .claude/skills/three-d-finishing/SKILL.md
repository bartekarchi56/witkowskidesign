---
name: three-d-finishing
description: "Use when finishing 3D films. Edit, mix, deliver."
version: 0.1.0
author: Carbo, Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [3d, finishing, editing, compositing, audio, delivery]
    related_skills: []
---
# 3D finishing: editing, compositing, sound and delivery

A proposed method, independent of software, character and style.
Turn approved shots into a controlled deliverable, without secretly changing their animation or look.
This skill is a craft to delegate on demand; it configures no bot or persistent agent.

## When to Use
- Assemble shots, prepare a composite, sync sound or produce a delivery.
- Fix a finishing defect within the explicitly assigned scope.
- Do not use to repair a rig, body animation, hands or art direction without a separate mandate.

## Prerequisites
- Read the current brief, approved versions and delivery criteria.
- Request the pilot contract `procedural-blender-animation/references/agent-contract.md` if it exists; do not assume it is present.
- If that contract is missing, write an explicit local contract before any writing; do not create or modify the pilot's.
- Discover the software, versions, audio/video playback capabilities and encoders actually available.
- Identify owner and version of each source, frame rate, frame ranges, time units and usage rights.
- Confirm writer, authorized files, exclusions, budget, destination and approver.
- Do not launch a long render or replace an approved delivery without matching authorization.

## Working documents
- Load `references/workbench.md` for diagnostics, the exercise and detailed criteria.
- Fill in `templates/handoff.md` for each delivery or correction request.
- Keep project-specific settings, evidence and assumptions in the project folder, not in this skill.

## Procedure
### 1. Lock the technical contract
- Write down dimensions, display/pixel aspect ratio, rational frame rate and any conversion policy.
- Write down first/last frame, inclusive/exclusive bounds, timecode, handles and expected duration.
- Define canvas, channels, alpha, bit depth, working space and display/output transform.
- Define container, codec, profile, pixel format, bitrate or quality justified by the destination.
- Define sound present/absent, sample rate, channels, sync and level criteria.
- Do not reuse any frame rate, resolution, aspect ratio or bitrate value from a previous film.
**Output:** explicit specification with blocking ambiguities identified.

### 2. Check the inputs
- Note missing files, duplicates, sequence gaps, mixed versions and unreadable frames.
- Check actual ranges, dimensions, frame rate and duration; do not rely on names alone.
- Compare start/end and representative samples against the approved previews.
- Identify the available passes and their semantics; a missing channel must not be invented.
**Output:** versioned inventory and accepted inputs, or a blocker sent to the owner.

### 3. Edit with continuity
- Compare action matches, screen direction, eyelines, axes, position and scale.
- Examine temporal continuity, ellipses, overlaps, pauses and readability of intent.
- Watch before and after each cut at delivery speed; distinguish intended break from defect.
- Check handles, duplicate frames, flash frames, unintended black and start/end.
- Any retime or interpolation likely to alter weight, contacts or acting goes back to the animation owner.
**Output:** annotated edit with validated cuts and out-of-scope requests kept separate.

### 4. Composite without degrading the shots
- Check frame range and temporal correspondence of all passes; align their canvas and coordinates.
- Distinguish non-color data, linear images and media already transformed.
- Document where each transform is applied; avoid a second display transform already baked in.
- Check straight/premultiplied alpha and edge handling before merging; test on several neutral backgrounds.
- Preserve required alpha and passes in intermediates; do not confuse an opaque beauty with an alpha master.
- Compare exposure, saturation, sharpness, grain and temporal stability across shots.
- Do not modify approved materials, lights or look: send a request to the look owner.
**Output:** consistent composite, traceable color pipeline, edges and temporal behavior checked.

### 5. Edit and mix the sound
- Place authorized cues, voices, ambiences and music according to intent; note their source and timing.
- Check attacks, transitions, fades, silences, sync, voice intelligibility and masking.
- Measure levels, peaks and clipping according to the destination; do not impose a universal target.
- Actually listen to the mix if an audio playback tool is available, at a reasonable level.
- Record the passage listened to, version and conditions; without listening, write NOT_OBSERVED, never "sound validated".
- Level measurements prove neither intelligibility nor the absence of perceptible artifacts.
**Output:** documented mix with separate statuses for measurements and listening.

### 6. Encode explicitly
- Write to a new versioned output; do not overwrite sources or previous approvals.
- Record the effective settings: dimensions, frame rate, range, codec, pixel format, color and audio.
- Explicitly define audio/video duration, end policy, padding or trim; avoid implicit truncation.
- Discover the installed encoder's options through its help/documentation; do not invent a command.
- Run a sample before the full export if cost or compatibility is uncertain.
**Output:** a real encoded file and a log of the settings used.

### 7. Play back the delivered file, then hand off
- Re-read the final file's metadata: dimensions, frame rate, duration, streams, channels and available color tags.
- Decode/play start, end, every cut and risky passages; compare against the approved sources.
- Check sync and drift over the duration, color rendering and alpha if required.
- To validate motion, provide real-speed playback; stills are not enough.
- Playing samples does not prove the absence of defects in unobserved passages.
- Have an independent critic review it; their check is read-only and does not replace the pilot's approval.
**Output:** handoff with evidence, coverage, limits and the decision requested.

## Ownership and statuses
- Finishing writer: edit, compositing graphs, sound session and explicitly assigned exports only.
- Rig, body, hands/contacts and look keep their owners; do not modify their sources to hide a defect.
- PASS = criteria of the observed scope satisfied; REVISE = confirmed defect to fix.
- BLOCKED = essential dependency, access or authorization missing; NOT_OBSERVED = check not performed.
- An unobserved critical limit forbids claiming a fully validated delivery.

## Pitfalls
- A video that opens is not necessarily complete, in sync or color-compliant.
- A passing numeric test is worth neither viewing nor listening; name the type of evidence.
- A clean still frame demonstrates neither temporal stability nor a correct match cut.
- A finishing fix must not conceal a wrong contact or an acting defect.

## Verification
- [ ] Sources, writers, versions and output contract are explicit.
- [ ] Cuts, canvas, ranges, alpha and color transforms have traceable evidence.
- [ ] Audio measurements and actual listening are distinguished; no listening is invented.
- [ ] The final file's metadata and samples were re-read after encoding.
- [ ] Out-of-scope defects are sent back to their owners without modifying their files.
- [ ] Independent handoff, coverage and limits prevent a false GO.
