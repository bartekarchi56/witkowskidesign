---
name: three-d-body-animation
description: "Use when animating body action and performance."
version: 0.1.0
author: Carbo, Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [3d, animation, body, acting, timing, blocking]
    related_skills: []
---
# Body animation: intent, support and trajectories

Turn an intent into body action that reads clearly and can be verified in the current shot.
The work covers poses and how they evolve; it replaces neither rig construction nor independent critique.

## When to Use
- Design or fix a body performance, a locomotion move or an interaction.
- Go from a beat to poses, breakdowns, curves and previews that can be evaluated.
- Diagnose floatiness, missing weight, uniform rhythm or unreadable trajectories.
- Do not use to build the rig or to implicitly take control of the fingers.

## Inputs & ownership
- Read the brief, intent, beats, duration, camera framing, constraints and references of the current project.
- At run time, read `references/agent-contract.md` from the pilot skill `procedural-blender-animation`.
- If it is missing, report BLOCKED for shared work; limit action to non-destructive auditing.
- Read the project's conventional `handoff.md` and the interface/version of the rig actually delivered.
- Discover frame rate, units, frame range, constraints, caches and available controls.
- Own root/torso/limbs: trajectories, curves and performance intent.
- The rigger owns construction and interfaces; request a missing capability rather than modifying their mechanisms.
- The hands specialist owns fingers and contacts only after an explicit wrist/IK contract.
- Write down who animates each wrist channel, in which space and over which range.
- Without a contract, keep the wrist on the body side and do not delegate writing it.
- The independent critic reviews the media; they do not change the scene without a mandate.
- Camera, duration or action changes outside the mandate: propose to the pilot, do not impose.

## Procedure
### 1. Break down intent and action
- For each beat, write: goal, readable change, physical action and expected result.
- Choose an observable starting pose, body decision and resolution.
- Define priorities and tolerances: readability, support, contacts, rhythm, rig limits.
- Distinguish observed reference from interpretation; do not import the acting of an older shot.
**Gate:** every beat has an action and a reading criterion, not just an abstract emotion.

### 2. Check capabilities and set up the space
- Try the required ranges of motion with the authorized controls, on a reversible version.
- Record the world/local/parent spaces, pivots and IK/FK modes used.
- Note support targets, planned anchors and their associated spaces.
- Build the wrist/IK contract before any handoff to hands; no channel has two authorities.
- Report rig defects with pose/frame/evidence rather than compensating in every key.
**Gate:** no essential action relies on an unqualified capability or an unowned channel.

### 3. Build the blocking
- Set the start, any useful anticipation, the action, any impacts and the resolution according to the beat.
- Place supports, pelvis, chest and limbs in an order driven by mechanics and style.
- Add the breakdowns that define the path, weight transfer and support changes.
- Check silhouette and lines of action in the delivery camera, then off-camera for diagnosis.
- Watch a full preview at target speed; isolated poses do not prove rhythm.
**Gate:** intent and support changes read clearly before polishing curves.

### 4. Build timing, spacing and trajectories
- Choose when the action starts, accelerates, changes and ends; justify deliberate holds.
- Space poses according to force and intent, not with the same easing everywhere.
- Inspect root/torso/limb arcs in world space AND in camera projection.
- Compare trajectories with a fixed diagnostic camera if the moving camera hides a defect.
- Keep useful breakdowns; do not add keys to hide a path problem.
**Gate:** accelerations, stops and trajectories serve the beat without unintended drift.

### 5. Resolve force, support and impacts
- Locate the estimated mass/center of mass (COM), support and direction of force according to the chosen style.
- Distinguish static balance from dynamic phases; do not force the COM inside the support while airborne.
- Sequence loading, transfer, push-off, impact and recovery in causal order.
- Check for sliding, penetration, artificial locking and support changes.
- For a hand contact, coordinate the agreed wrist; do not promise finger QA.
**Gate:** support and body response make the force understandable in the timed preview.

### 6. Move to curves and choose the overlap
- Check interpolation, tangents, overshoot, continuity and rotations of the modified channels.
- Compare evaluated positions with curves: a smooth curve can still produce a wrong trajectory.
- Choose lags and damping per segment, material, intent and phase of the gesture.
- Do not add uniform springs; preserve intentional silences, stops and holds.
- Inspect neighboring frames and sub-frames at impacts, IK/FK switches and contacts.
**Gate:** the spline keeps the approved blocking and introduces no new mechanical defect.

### 7. Diagnose, then hand off
- Load `references/workbench.md`; isolate pose, timing, spacing, camera, rig or contact defects.
- For a loopable locomotion cycle, load `references/locomotion-cycles.md` (frozen phases, continuous loop seam, scrolling ground, loop and sliding checks).
- Fix the top-priority cause, then re-watch the whole affected range at target speed.
- Give the independent critic the media actually produced; distinguish stills from animated playback.
- Read the actual tools of `three-d-hands-contacts` if available; do not invent their guarantees.
- Record the editable source/version and fill in `templates/handoff.md` in the project.
**Gate:** documented criteria, inspected evidence and a next role with no ambiguity of authority.

## Pitfalls
- A successful silhouette validates neither weight transfer nor gesture duration.
- Smoothing every tangent often destroys an intended impact, accent or hold.
- A moving root does not prove locomotion; a still foot does not prove believable support.
- Continuous overlap can erase a decision or add aimless jitter.
- A moving camera can hide a broken arc or create apparent drift.
- "T-pose" arms despite sagittal hand targets: measure the elbow position relative to the shoulder; with a pole-based IK, only the pole sets the elbow plane, and no hand position will fix it.
- With a leaning torso, an arm swing defined in world space turns pumping into an "arm reaching out to grab": define limb arcs in the frame of the evaluated parent segment (see `references/locomotion-cycles.md`, running arms).
- A large 3D hand/face distance does not prove the face stays visible: check overlap in projection in the delivery camera, not just from front and side.
- Do not fix a structural rig defect with opaque curve compensations.
- Do not turn a critic's preference into a change without a mandate.

## Verification
- [ ] Every beat has an action, poses and a verified timed reading.
- [ ] Blocking and spline compared; timing, spacing, tangents and breakdowns justified.
- [ ] Force, support, estimated COM and impacts consistent with the dynamics and style.
- [ ] Trajectories checked in the delivery camera and in diagnostic space.
- [ ] Overlap chosen and deliberate holds preserved.
- [ ] Root/torso/limbs boundary and wrist/IK contract respected.
- [ ] Editable source, range, version and media actually reviewed are recorded.
- [ ] PASS = observed and compliant; REVISE = defect observed; BLOCKED = prerequisite missing.
- [ ] NOT_OBSERVED = observation not performed; no missing preview described as watched.
- [ ] An exercise not run is marked "protocol not executed", never presented as tested animation.
