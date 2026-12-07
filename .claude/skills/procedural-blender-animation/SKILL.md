---
name: procedural-blender-animation
description: "Use when producing 3D animation. Brief, preview, verify."
version: 1.2.0
author: Carbo, Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [3d, blender, animation, production, quality]
    related_skills: []
---
# 3D production and animation: a working framework for agents

Produce an animation from the current brief, with justified decisions and observable validations. The framework is independent of the character, the previous film, the art style and the rig architecture. Python-driven Blender is one way to deliver, not an obligation to build everything with a single technique.

## When to Use
- Creating a film, a shot, an animated character or a 3D sequence.
- Improving motion, a rig, art direction or render quality.
- Analysing a reference before production.
- Do not use to impose the assets, recipes or artistic choices of a past project on a new one.

## Core contract: learn without copying
- Take the current project's brief and references as the source of intentions and constraints.
- Keep lessons in the form **symptom → possible cause → diagnostic method → validation criterion**. Do not keep, in the general method, a history of fixes, solved poses, or the colours, angles or timings of an earlier film.
- Do not treat an earlier in-house production as an implicit model, acting template or gag library. Distinguish that legacy from a reference the client explicitly chooses for the current brief: such a reference may define the character, proportions, art direction and visual standard, even if it has been shown before. A new shot requires a new action or staging, not necessarily a different character or style.
- Reuse a tool or asset only after auditing its relevance, availability and rights. Technical reuse does not justify copying the acting or staging.
- Do not inherit a script, palette, lighting, face type, shot count or rig chain without justification.
- Store project-specific decisions in the project folder, never as universal prescriptions of the skill.

## Tool names
Tool names in this suite (`terminal`, `read_file`, `search_files`, `skill_view`, `vision_analyze`, sub-agent delegation) are those of Hermes Agent. On another agent, use its equivalent: shell, file read, search, open the skill file, view the image, spawn sub-agents. The mapping table is in the repository's `docs/COMPATIBILITY.md`.

## Prerequisites
- Current brief: goal, audience, action/message, subject, art direction, deliverables and constraints.
- Usable references and assets, with their provenance and rights where needed.
- Environment discovered on the machine: software, versions, engines, hardware and encoding tools. Do not assume a path, a GPU or a historical install.
- If the project exists: read its documentation and actual state before changing anything. Preserve approved versions and work unrelated to the request.
- If information is missing: pick a reversible default and say so; ask only if the decision materially changes the result, the cost or the scope.

## Working documents
- `templates/sequence-brief.md`: neutral brief and delegation contract.
- `references/quality-pipeline.md`: stages, responsibilities and gate criteria.
- `references/acting-and-shots.md`: intention, poses, rhythm, camera and error diagnosis.
- `references/premium-animation.md`: in-depth analysis, rig capabilities and demanding finishing.
- `references/techniques.md`: implementation choices, checks and general technical pitfalls.
- `references/agent-contract.md`: division of crafts, control ownership, handoffs and gate decisions.
Load the references useful for the current work; their techniques are conditional, not a catalogue to apply in full.

## Procedure
### 1. Frame the result
Write the brief with confirmed choices, assumptions, exclusions and success criteria. Distinguish new work, continuation and revision. Estimate preparation, iterations and rendering separately from a local measurement, not from a past production time.
**Output:** a workable brief and a clear scope.

### 2. Turn references into criteria
Analyse motion, apparent rig, camera, art direction, materials and editing separately. Distinguish observation, hypothesis and proposal. A render proves neither the software, nor the rig, nor the production method.
**Output:** project-specific visual and timing goals, without automatic imitation of the content.

### 3. Validate design and feasibility
Define the action, key poses and necessary transitions. Choose the rig based on the capabilities these actions require. Test ranges of motion, deformations, contacts and risky framings before full animation.
**Output:** readable poses and passed capability tests, or an explicit adaptation of the design.

### 4. Build the motion
Block in a way that lets you judge intention and duration. Design the overall motion and the weight supports before the detail. Work on paths and spacing; then add useful secondary actions. Do not confuse fluidity with smoothing or constant jitter.
**Output:** a complete, low-cost animated preview of the modified shot, at delivery speed.

### 5. Critique, then fix
Examine still poses, real-time playback, slow motion and consecutive frames at risky moments. Combine measurements with visual review. Fix intention, weight, paths, contacts and framing first; embellishments must not hide these problems.
**Output:** blocking defects resolved and remaining limitations documented.

### 6. Validate the look
Test palette, lighting, materials, outlines and compositing on representative stills, then on an animated excerpt. Check readability and temporal stability at delivery size. Do not impose a universal background, contrast, shader or colour treatment.
**Output:** a look consistent with the brief and validated for rendering.

### 7. Render, assemble and deliver
Measure the cost of a sample before the long render. Use versioned, resumable outputs. Check the final encode, the sound if any, the cuts, the contacts and the first/last frames. Deliver the actual file and a short report: verified, limitations, changes.
**Output:** a readable, checked final media file, with reproducible sources and settings.

## Agent organisation
Load `references/agent-contract.md` before delegating or integrating several crafts. The in-depth skills are: three-d-staging, three-d-modeling, three-d-rigging, three-d-body-animation, three-d-hands-contacts, three-d-lookdev, three-d-finishing and three-d-quality-review. Load the relevant craft skill; do not replace its content with a mere persona in the prompt. A single agent may use several skills if the scope is simple.

- The pilot owns the brief, artistic consistency and stage-gate decisions.
- Delegate by deliverable: design/poses, rig, animation, look, critique, finishing as needed. No fixed number of agents and no mandatory specialised agent.
- Parallelise only independent work; define inputs, outputs, dependencies and the owner of each file.
- The critic receives the images and previews actually available, reports the limits of what it could observe, and never claims to have watched a playback it did not examine.
- Do not force each agent to copy a previous script. Discover the project's interfaces and decide what gets reused.
- Avoid concurrent renders on the same GPU without a measurement showing a benefit; CPU preparation and writing can proceed in parallel.
- **Sub-agent model:** if the user mandates a model for the agents, set it explicitly in the delegation configuration (sub-agents inherit the profile default, not necessarily the conversation's model). To try another model on a single mission: check its identifier in the catalogue, set it, launch a one-line test sub-agent, launch the mission, then restore the default (the configuration is read at launch; a `continue` resumes with the agent's original model). Read the `Model:` line of the final report before stating which model did the work; never infer it.
- **Redo one part without breaking what the client approved:** hand the rework to a module applied last that replaces only the relevant channels, forbid the others, archive the previous version, and compare the approved curves before/after. Accept a deviation from the brief that the agent flags and justifies rather than mechanically sending it back.
- **After each agent delivery, look at the contact sheets yourself (front, profile, delivery camera)** before showing anything: if a clear defect remains, immediately send a quantified diagnosis back to the same agent (`continue`) and tell the client, rather than delivering and discovering it together with them.
- **Before a parallel dispatch**, freeze in the brief: world frame and character orientation, exact names of the objects/bones consumed by the pilot's tools, phase or beat table, ownership of each channel and each file. Without this, each agent passes its own tests on a fixture and the assembly breaks.
- **While the agents work**, the pilot writes and dry-runs its integration scripts: scene build, probes evaluated over the whole action (sub-frames included), render, encode, contact sheets. Agent fixtures do not see the real volumes: an integrated probe once revealed a hand passing through a support while every isolated test passed.

## Short pipeline tests: visible proof before finishing
- When the client wants a quick check of the chain, produce a micro-shot at the requested duration, with a single readable action and the minimum number of shots needed. Do not turn this trial into a full production.
- Before delegating, set separate criteria: fidelity to the subject and art direction, rig capabilities, motion quality, contacts and media compliance. Technical success of the chain does not prove visual quality equivalent to the reference.
- If the test also covers the character and art direction of an explicit reference, keep their visible invariants in the preview. A grey scene or an abstract subject does not replace this test; they can only serve as an intermediate diagnostic. Reduce resolution, sampling and set dressing rather than removing what the client wants to judge.
- Check a few representative poses in the planned framing before rendering the whole preview: silhouette, proportions, face, colour masses and action readability. Fix obvious structural deviations or declare them as limitations; do not hide them behind grain, outlines or effects.
- Make the requested roles actually contribute, then integrate and check their outputs. Do not present a mere assignment of personas or unintegrated files as a proven chain.
- Deliver the actual animated preview with a short report: criteria observed, defects and checks not performed. Stop at this stage for client approval before any costly finishing; do not spend their budget silently continuing the polish.

## Efficiency without skipping validation
- Group coherent changes and check the affected moments first.
- Lower resolution, samples and complexity to judge motion; do not replace the animated preview with a few stills.
- A purely static retouch can be validated on stills if it affects neither motion nor temporal stability.
- Fit the budget to the need; no historical iteration cap turns a blocking defect into an acceptable result.
- Before a long render or an out-of-scope overhaul, get the necessary approval. If the budget cannot reach the target, propose an explicit scope reduction, not a quality that is only claimed.

## Pitfalls
- A correct pose at the extremes does not guarantee a collision-free transition.
- A correct minimum distance proves neither the contact surface nor the hand orientation.
- A more complex rig, extra frames per second or more samples do not fix an unreadable intention.
- Springs, noise and micro-motions replace neither rhythm nor weight.
- A numeric value that worked in one project is not a universal rule: units, proportions, frame rate and style matter.
- Green probes never excuse you from looking at the render; a beautiful image never validates motion on its own.

## Verification
Documentation check of the suite via `terminal`: `python3 "<pilot_skill_dir>/scripts/validate_suite.py" --skills-root "<active_profile_skills_dir>" --report "<new_report.json>"`. Resolve paths from the current installation. This check verifies files, required fields, local links and Python syntax; it does not validate the quality of a film.

- [ ] The project derives from the current brief, not from a past video.
- [ ] Rig and art-direction choices have a justification specific to the subject.
- [ ] Intention, silhouette and transitions are readable.
- [ ] Weight, supports, contacts, deformations and paths are verified.
- [ ] Every modified motion was judged on an animated preview before the final.
- [ ] Finishing is consistent and temporally stable.
- [ ] The encoded media and any sound were checked; nothing is declared listened to without actual listening.
- [ ] Approved versions are preserved; limitations and deliverables are explicit.
- [ ] New lessons are general; parameters and history stay in the project.
