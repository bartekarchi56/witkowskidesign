# Workbench — Controlled Lookdev

## 1. Target bible
Organize four axes: palette, values, material behavior and scale of detail.
For each axis, write the intended effect, an observable cue, a local tolerance and a counter-example.
Distinguish global choices, contextual variations and approved artistic exceptions.
References serve to describe a target; they do not prove how an image was made.
Record rights and provenance of redistributed textures, environments and references.
Output: a bible usable to compare two variants, with no inherited stylistic recipe.

## 2. Controls and variable isolation
Choose an asset, a framing and a frame range that expose the project's risks.
Freeze their version; do not improve the pose or change the camera during a material test.
Declare units, engine/version, output settings, color management, exposure and view transform.
Save control A; variant B changes one factor, or one announced group of factors.
If several parameters must change together, qualify the result as a system comparison,
not as proof that an individual parameter is responsible.
Compare at identical framing, size and display conditions as far as possible.
Output: A/B table with modified factor, observation, cost and decision.

## 3. Materials per the brief
PBR: judge the light-response relationships that matter for the target, without defaulting to photorealism.
NPR: define graphic rules for values, outlines and transitions, then test their stability.
Hybrid: specify which components follow which rules to avoid an accidental mix.
Isolate base color, roughness, relief, transparency or emission according to the symptoms encountered.
Check pattern scale against a known dimension and against the delivery framing.
If a defect follows a seam or a UV density, send a comparison to modeling.
If a defect follows a particular light, compare the same material under a neutral control.
Output: a minimal library of the needed families with stable conventions.

## 4. Lighting and hierarchy
Define the dominant information before multiplying light sources.
Vary direction, size, intensity and environment separately when practical.
Judge separation, volume, values and consistency with the bible, not just maximum visibility.
Examine the moments where the subject turns, moves or becomes occluded with the supplied animation.
Do not move the character to get flattering light; propose a change to the owner if essential.
Do not change the approved camera to hide a lighting defect.
For light linking or other control features, check engine, version and official documentation before use.
If unavailable, propose a simpler setup or an explicit limitation; do not invent an API.
Output: lighting diagram and justified per-shot variants.

## 5. Blender technical branch, only if Blender is used
Record the actual version and engine from the project or by actually querying the software.
Look up the precise options in the official documentation matching that version.
Keep the page title, section, version and link in the project folder.
If the page does not describe the local version, flag the mismatch and run a minimal behavior test.
Do not carry a property name, value or limit from one engine/version to another without testing.
This method depends on no undiscovered command or add-on.
Output: a sheet of actually observed capabilities, or a named blocker.

## 6. Noise, aliasing and temporal stability
Choose a clip with oblique edges, fine details, shadows or relevant reflections.
Render a reference at known cost; compare sampling and processing without changing the look at the same time.
If a denoiser is tested, keep a non-denoised control when possible.
Look for loss of small details, texture swimming, flicker and smearing across intervals.
Play back at real speed, then examine consecutive frames around the defect.
Distinguish random noise, frequency aliasing, specular motion and processing behavior.
If raising samples does not change the defect, go back to diagnosis instead of doubling indefinitely.
Output: comparison media, timecodes, cost and probable defect family.

## 7. Conditional DOF and motion blur
Ask which information must remain sharp or trackable; no effect is required by default.
Test a clip where focus, speed or depth presents the greatest risk.
Compare with and without the effect in the actual version and engine.
Observe information loss, continuity, edges, transparency and detail stability as relevant.
If the effect hides the cause of a defect, fix the cause first or get the trade-off explicitly accepted.
Output: reasoned decision, usage range and test evidence.

## 8. Compositing invariants
Document applicable color spaces/transforms, exposure, alpha, passes and order of operations.
Name the processes that must stay identical across tests and those that vary intentionally.
Compare source, composite and encoded file: values, saturation, edges, transparency, cropping.
Test the actual output, not only its preview in the working application.
If a delivery format or target display is not accessible, limit the conclusion to what was observed.
Output: a manifest of settings and controls that makes any discrepancy traceable.

## Set extents and light placement
- Low and grazing angles reveal the ends of the backdrop, the floor and the world. Check the set's extent through every camera, not only the wide shot.
- Enlarging the set can bring lights close to a wall and create hot spots. Re-check light placement after any change of set scale.

## Diagnostic tree
- Does the subject read poorly?
  - Test values and hierarchy at constant framing/pose.
  - If geometric occlusion: ask staging/animation; do not move the subject yourself.
- Does the material look inconsistent?
  - Also under a neutral control: isolate shader, texture scale, UVs and normals with the relevant owner.
  - Only under one light: isolate direction, size, intensity and exposure.
- Is the still clean but the motion unstable?
  - Compare neighboring frames and real-speed playback, then without denoise if possible.
  - Varying noise: compare sampling; flickering detail: examine frequency, filtering and resolution.
  - Smearing or detail loss: isolate processing, blur and transparency according to the features present.
- Does the export differ from the preview?
  - Compare color management, alpha, composite order and encoding with identical controls.
- Is the cost incompatible with the budget?
  - Measure what dominates; propose a visible trade-off to the pilot instead of silently lowering the target.

## Neutral evaluable exercise — NOT EXECUTED
Create a test bench with three abstract surfaces whose behaviors must be distinguishable.
Choose palette, PBR/NPR/hybrid style and lighting from a written intent, with no imposed style.
Declare scale of detail, readability criteria, invariant parameters and local budget.
Produce a control, two variants with isolated factors and a short animated clip revealing a temporal risk.
The animation may come from an authorized test rig; no character acting is required.
Evaluate material distinction, value hierarchy, consistent scale, detail stability
and match between the composite and the available encoded output.
Record sampling/denoise; DOF, blur and light linking may be excluded with a reason.
Evidence: bible, manifest, comparisons, playback with timecodes and cost measurement.
`PASS` requires criteria actually examined; defect `REVISE`, missing dependency `BLOCKED`.
Without playing back the media, temporal stability is `NOT_OBSERVED` even if the stills are sharp.
Initial status: exercise proposed, not executed; no render or Blender result is claimed.
