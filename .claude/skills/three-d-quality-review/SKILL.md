---
name: three-d-quality-review
description: "Use when reviewing 3D work. Inspect, evidence, gate."
version: 0.1.0
author: Carbo, Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [3d, quality, review, animation, evidence, contacts]
    related_skills: []
---
# Independent 3D Quality Review

A proposed method for evaluating a real deliverable against the current brief.
The critic produces observations and reproducible requests, not covert fixes.
This skill serves on-demand delegation; no bot configuration or persistent activation.

## When to Use
- Review blocking, animation, contacts, look, compositing or final delivery.
- Verify a fix and decide what remains observable or blocking.
- Do not use it to declare overall quality from tests alone or from isolated stills.

## Prerequisites
- Receive the brief, acceptance criteria, exact version and review scope.
- Read `procedural-blender-animation/references/agent-contract.md` if the pilot provides it; do not assume this file is available.
- If it is absent, have the local contract made explicit; do not modify the pilot skill.
- Identify the author, independent critic, rig/body/hands/look owners and approver.
- Check the actual availability of media, players and listening means; do not invent observations.
- Request an external review if the critic is also the author; declare the conflict in the meantime.
- Keep sources read-only; write only the report and evidence in the assigned writer.

## Working documents
- `references/workbench.md`: coverage matrix, diagnostics and an unexecuted exercise.
- `templates/handoff.md`: report to fill in and requests to owners.
- Every finding must link version, frames/timecodes, method and accessible evidence.

## Procedure
### 1. Define what is being judged
- Break the brief down into observable criteria: intent, rhythm, weight, contacts, readability, look and delivery, per mandate.
- Note the deliverable's stage; do not fault a blocking pass for a finish that was not requested.
- List shots, ranges, cameras, visible regions and risk cases.
- Separate required criteria, optional observations and out-of-scope areas.
**Output:** coverage matrix and criteria before the verdict.

### 2. Verify the identity of the evidence
- Confirm file, version, range, frame rate and source/timeline correspondence.
- Identify proxy, final render, working view and delivery view; they do not prove the same things.
- Note any difference in resolution, framing, speed or color that limits the reading.
- A missing image, an impossible playback or an unknown version stays explicitly not observed.
**Output:** identifiable corpus, evidence gaps declared.

### 3. Watch at real speed
- Examine the full modified shot and its cuts in context at the delivery frame rate.
- Judge intent, timing, accelerations, weight, support and useful secondary actions.
- Note drift, floating, jitter, sliding and unintended direction changes.
- Never give a motion GO on a contact sheet of stills, even if the poses are good.
- If the tool does not allow real temporal playback, request a suitable playback and mark NOT_OBSERVED.
**Output:** localized temporal observations or a block on motion validation.

### 4. Slow down and examine transitions
- Review risky passages in slow motion, then dense consecutive frames around events.
- Include approach, contact, loading, hold, release and exit when relevant.
- Examine silhouettes, deformations, trajectories, orientation, occlusion and continuity between poses.
- Keep source and timeline indices; slow motion is not evidence of real-speed rhythm.
- Describe visible defects without stating the rig or production intent as fact.
**Output:** reproducible visual evidence, not just captures of the extremes.

### 5. Complement with numerical probes
- Define units, space, objects, frames, justified tolerances and evaluation method.
- Distinguish measured value, chosen threshold and perceptual conclusion; do not merge them.
- For contacts, load the intended tool only if it actually exists; see the workbench.
- Sampled positions/orientations and clearances certify neither the whole surface nor unmeasured intervals.
- A green probe does not cancel a visual defect; a red probe requires checking its reference frame.
- Do not invent any other automated audit or announce the execution of an absent tool.
**Output:** measurements attached to their coverage and limits, separate from visual observations.

### 6. Examine look and finishing per mandate
- Compare lighting, materials, readability, edges, alpha and temporal stability with the approved intent.
- Check spatial and temporal continuity, canvas, range, color and any double transform.
- Check metadata and samples of the exact encoded file, not just its source preview.
- For sound: distinguish sync, level/clipping measurements and actual listening.
- Without listening available, state NOT_OBSERVED; never infer intelligibility from measurements alone.
**Output:** documented status of the finishing criteria actually examined.

### 7. Issue actionable defects
- Give a stable identifier, justified severity, impact, version and reproducible frames.
- Describe the observed fact, the evidence and the reproduction conditions before any possible cause.
- Label the cause "hypothesis to verify" until a diagnosis establishes it.
- Assign an owner and a revalidation criterion, without imposing an out-of-mandate solution.
- Modify neither rig, nor body, nor hands, nor look; pass requests to their owners.
**Output:** prioritized list with no arbitrary scores out of five or unsupported opinions.

### 8. Review the fix and deliver the verdict
- Compare the new version with the initial defect; redo the affected observations and nearby regressions.
- Require temporal playback of a motion fix, even if the new still pose looks correct.
- Distinguish resolved, persistent, regression and not reviewed; do not recycle evidence from an old version.
- Pass the report and its limits to the pilot; the critic proposes a pass, the pilot decides final approval.
**Output:** independent handoff with criteria, coverage and reasoned status.

## Statuses and severity
- PASS: defined criteria satisfied on the version and scope actually observed.
- REVISE: confirmed defect requiring a fix; BLOCKED: a required dependency prevents the review.
- NOT_OBSERVED: criterion not examined; this is neither a success nor proof of a defect.
- Blocking: invalidates an essential requirement or prevents delivery; major: clearly alters the expected reading.
- Minor: limited deviation without essential compromise; justify every severity by the brief and impact.
- An open blocking defect or missing critical evidence forbids an overall GO.

## Pitfalls
- Occlusion and off-screen areas reduce the evidence; do not invent what happens behind a surface.
- A diagnostic camera reveals mechanisms but does not replace the delivery view.
- Passing tests, decodable media or an expensive render do not prove artistic quality.
- A declared self-review does not become independent through a verbal change of role.

## Verification
- [ ] Independent critic identified, or the conflict is explicitly blocking for the independent review.
- [ ] Version, coverage, visibility and unobserved ranges are stated.
- [ ] Motion judged at real speed, in slow motion and on dense frames, or no temporal GO.
- [ ] Visual observations and numerical probes are separated with their limits.
- [ ] Reproducible defects, severity, hypotheses and owners are explicit.
- [ ] No file outside the writer was fixed; every status is backed by its evidence.
