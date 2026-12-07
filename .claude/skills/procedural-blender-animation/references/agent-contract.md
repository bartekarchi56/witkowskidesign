# Shared contract between 3D crafts

This contract governs collaboration, not the style of the result. The current brief and the scene conventions are authoritative. Each specialist loads its craft skill; the pilot remains responsible for consistency and integration.

## Available skills
| Need | Craft skill | Default ownership |
|---|---|---|
| Design, storyboard, framing and animatic | three-d-staging | Shot breakdown and working cameras |
| Silhouette, surfaces, topology, asset preparation | three-d-modeling | Source geometry and mesh conventions |
| Joints, controls and deformations | three-d-rigging | Rig, constraints, drivers, interfaces |
| Body acting, weight, paths and rhythm | three-d-body-animation | Root, body and limb animation |
| Gestures, grips, fingers and contacts | three-d-hands-contacts | Fingers and interaction contract; wrist/IK only when explicitly assigned |
| Palette, materials, lighting, render look | three-d-lookdev | Shaders, lights and agreed look parameters |
| Editing, compositing, sound and export | three-d-finishing | Assembly and derived media |
| Independent critique and non-regression | three-d-quality-review | Read-only report, no fixing by default |

A role is not necessarily a separate process. For simple work, the same agent can load several skills in turn. An independent critic role remains useful for risky milestones; do not multiply agents without clear dependencies.

## Project folder and task contract
Choose a lightweight, project-specific convention to keep:
- the versioned brief;
- conventions and interfaces;
- sources for assets, rig and actions;
- validation reports and the corresponding media;
- the handoff for each work package.

Do not impose paths from a past project. The pilot gives agents the actual paths and their owner. A scene interface must be discoverable and documented, not reconstructed from an assumed name.

## Minimum inputs for each task
- Identifier of the project, shot, variant and brief version.
- Concrete goal, scope and exclusions.
- Exact sources: version/hash/commit when available, and approved files to preserve.
- Available elements: media, rig, geometry, cameras, audio and reports.
- Conventions: units, frame rate, frame range and inclusivity, sub-frames, world/local, axes, handedness, names actually present.
- Controls and files the agent owns; forbidden controls and files.
- Tolerances and success criteria set for the project, not from trial values.
- Deliverable, format, destination, budget and rule for returning to correction.

## Statuses and decisions
- **PASS**: the explicitly listed criteria are met on the evidence actually observed.
- **REVISE**: defects identified, corrections needed; attach frames/timecodes and the resolution criterion.
- **BLOCKED**: missing dependency, capability limit, conflict or decision required.
- **NOT_OBSERVED**: evidence not available or not examined. This is not an implicit PASS.

An agent can produce a measurement PASS and a visual NOT_OBSERVED. The pilot does not turn these statuses into final approval without the necessary evidence. The word "validated" always states its scope and medium: fixture, pose, track, preview or final media.

## Control contract and space switches
- List the owner of each control family over each range where it is shared.
- The hands specialist proposes the contact and the shape; the body animator adapts mass and limbs; the rigger provides the capabilities. The wrist or IK target cannot be written by several agents at the same time.
- Define who drives a prop before, during and after a grip; plan the transfer and pose matching if the driver changes.
- Fixes proposed outside one's ownership are requests with evidence and criteria, not silent changes.
- Before parallel writes, freeze the minimal interface: functions and return values, dictionary keys or control names, types, units, reference frames, neutral poses, rotation modes, ranges and the owner of each channel. Body and hands can prepare their modules against this contract; neither should guess the rig's private implementation.
- For a shared hand control, state separately the ownership of the target position, its orientation and the fingers. Document the offset between control, wrist and surface point; a hand reference frame must not carry a hidden orientation offset.
- Distinguish markers from real surfaces: associate each contact marker with an evaluated geometry and a verification method. Exclude purely visual outline shells from physical probes; otherwise a line thickness can produce a false penetration.
- A modified interface invalidates the evidence that depends on it; the pilot lists the checks to rerun. Before rendering the full animation, run a short integration test that calls the real modules, sets a representative state and checks their joint evaluation.
- Define the source of truth and derived outputs: source keys must not be lost during a bake or a merge.

## Minimal contact contract
For each contact:
- identifier, function and interacting parts;
- range/states: approach, establishment, hold, release, exit as the action requires;
- target surface/frame, local anchor and method of carrying it into world space;
- expected orientation and directions used;
- support/grip area and justified tolerances;
- intended or forbidden sliding, and the expected relative path where relevant;
- evaluation method: geometry, points, visibility, exporter and sampling;
- control ownership and required visual evidence.

The audit provided by three-d-hands-contacts checks supplied point tracks, normals and clearances. It proves neither the extent of contact nor the absence of collision across the whole mesh.

## Dependencies and milestones
1. Design: intention, artistic targets and risks; animatic if useful.
2. Capabilities: model and rig test the required actions; hands and look can specify their needs early.
3. Poses: body, contacts and framing are confronted before detailed animation.
4. Motion: blocking, then transitions; contacts verified after mass or parenting changes.
5. Critique: animated preview and measurements, fixes before costly rendering.
6. Look: still and temporal tests; exploration can start before the previous stage, without replacing mechanical validation.
7. Finishing: integration, render, edit, sound and export.
8. Delivery: check of the encoded media and report of limitations.

A failed milestone goes back to the owner of the problem, not necessarily to the last agent in the chain. QA can step in at any stage; do not wait until the end to surface a structural defect.

## Mandatory handoff report
- Sources and versions actually read.
- Changes and outputs written, with exact paths.
- Status, criteria, observations and evidence.
- Measurements and checks run, results and coverage.
- Observation limits and untested risks.
- Modified dependencies and regressions to rerun.
- Next role, expected action and decision needed.

Each craft has a local handoff template; keep these common fields even if the details differ.

## Integration by the pilot
- Read the handoffs and check the announced outputs before saying a task is done.
- Keep approved versions; integrate in a controlled variant.
- Compare the elements that are supposed to stay identical.
- Rerun interaction tests and the visual review on the merged scene.
- Each agent's unit success does not prove the assembly succeeds.
- Do not confuse creating skills, software tests, 3D exercises and demonstrated artistic level.
