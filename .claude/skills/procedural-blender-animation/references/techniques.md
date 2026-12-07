# Implementation: choose, measure, verify

These techniques are options. Discover the project's actual tools and versions before use. Do not assume the existence of utility scripts, local paths or historical assets.

## Organisation and reproducibility
- Separate design data, asset creation, rig, animation, scene, render and assembly as much as needed. Avoid a monolithic script if it prevents testing or reusing the components.
- Define units, frame rate, reference frames, naming and rotation conventions in the project.
- Keep separate outputs for variants and agents; record the source and parameters that produce each approved version.
- If an existing function is reused, check its contract and dependencies before calling it. Do not invent a helper command.
- Generic Blender invocation via `terminal`: `"<blender_executable>" --background --factory-startup --python "<build_script.py>"`. Resolve and verify paths before running; do not accidentally reset a production scene.

## Geometry
- Choose primitives, editable mesh, implicit surfaces or existing assets according to silhouette, deformations, precision and budget.
- An implicit surface shrunk radially needs a shape suited to the projection centre; do not promise clean deformation topology just because the surface is smooth.
- Test details in the delivery framing before making them more complex.
- Check normals, thicknesses, edges, intersections and volumes at extreme poses.

## Reference frames, rotations and paths
- Document local and world axes; compute conversions from the effective parents, not from an assumed Euler order.
- Quaternions can avoid some interpolation problems; ensure their sign continuity and check the limb's actual path. They do not guarantee the absence of collision.
- For aiming an extremity, define the main direction and the secondary orientation; handle nearly collinear axes and roll.
- A short interpolation between two orientations is not necessarily the desired path: plan intermediate passages if needed.
- Choose curves, tangents and constraints per segment. Neither monotonic splines, nor sine waves, nor springs are a universal solution.
- Keep the source parameters when transforms are baked for rendering.

## Contacts and measurements
- Define the relevant contact surfaces and zones, their tolerance and the time interval concerned.
- Measure signed distance, orientation, contact extent and sliding; look at the images too.
- Recompute after changes to the body, parents, scale, rig or target.
- Use evaluated geometry and the relevant visibility states; avoid probing inactive duplicates.
- Target the affected frames while iterating, then run a regression covering the risks before delivery. Blocking checks come before the final render; non-blocking checks can run in parallel.
- Calibrate thresholds and units to the project. Do not import a historical millimetre or angular tolerance.

## Mechanical and physics-driven motion
- For machines, vehicles or objects on paths, a deterministic integration (rolling along a curve, ballistic flight, motion on a surface of revolution) can be more art-directable and repeatable than a rigid-body solver. Choose according to the need for exactness and repetition.
- When motion drives the layout, simulate first and place the receiving geometry (ramps, landing zones, obstacles) where the object actually arrives. Building the set first then forcing the trajectory produces visible cheats.
- Identical moving objects can be exact time-shifted copies of one trajectory. If their release period equals the period of every periodic mechanism along the path, they cannot collide on shared paths by construction. Still check the exceptions: queues, end points and 2D surfaces, where shifted copies can cross; test every pair of shifts, not only neighbours.
- In a periodic flow, any dwell (a stop, a wait for a mechanism) must be shorter than the period minus the time to clear the object's size; otherwise the next object runs into it.
- Symptom: a speed spike at a junction between two segments. Cause: a position jump between the end of one segment and the start of the next. Diagnostic: print the finite-difference speed at every segment boundary. Validation: speed continuous across junctions.
- The support orientation of a track (banking) can follow the apparent gravity (gravity plus centripetal acceleration), smoothed. A rotation-minimising frame drifts in twist along a helix. In very tight curves the apparent-gravity frame twists the geometry visibly: blend it toward the vertical there and check the render.
- Every integration loop needs a time guard and an explicit error: an orbit that never decays or an object that stalls otherwise hangs the script silently.
- Probes must evaluate the same geometry the build produces (including trimmed or removed parts); otherwise they report false collisions or miss real ones.

## Deformations and shape changes
- For a slow visible transition, prefer a suitable continuous solution: joint, corrective, shape key or another controlled deformation.
- Geometry substitution can be useful if the art direction accepts it; check silhouette, orientation and temporal continuity at the switch point.
- Test changes without blur and with the planned blur. Do not treat hiding something behind a cut as proof of a fix.
- Preserve volumes where the design requires it, without imposing perfect preservation on every stylised exaggeration.

## Lighting, materials and colour
- Test material response with lighting, exposure and display transform combined.
- Check that emission and reflections destroy neither colour nor readability; isolate their contribution to diagnose.
- If a local effect contaminates unwanted surfaces, consider contribution control, light linking or compositing depending on the engine and available versions.
- An outline shell, stylised shadow or halftone are art-direction options, not default settings.
- Check stray reflections, transparencies and detail stability in motion; choose settings by looking at the image, not from a fixed numeric recipe.

## Blur and temporal phenomena
- A teleported object or a particle reset to its start can produce giant motion blur: check continuity over the shutter interval, not just whole frames.
- Cuts, visibility changes and simulations need a render test at the boundaries.
- For a released object, take its transform and velocity from the evaluated state at release if physical continuity is wanted.
- Fit simulations and secondary motion to the frame rate and the material; do not add dynamics that destroy contacts.

- Representing the edit as a map from film time to simulation time keeps cuts, ellipses and speed ramps consistent across objects, cameras and sound.
- Bake keys at sub-frames around each frame (for example at the shutter open and close times) computed with that frame's own shot mapping: interpolation then never blends two shots, and motion blur never straddles a cut.
- A time overlap across a cut (repeated action for a match cut) also repeats the sound events of that interval; decide whether to keep or remove them.

## Rendering and encoding
- Measure a representative sample; choose engine, device and settings according to the required quality and the discovered machine.
- Explicitly define resolution, frame rate, range, colour management and destination.
- Do not run two heavy GPU jobs concurrently without a measured benefit. Use the available process tracking for long jobs, without needless polling.
- An image sequence makes resuming easier; check completeness, order and the absence of stale frames after a change.
- For a partial re-render, include temporal dependencies: simulation, blur, denoising, compositing and the audio effects concerned.
- Encode with settings suited to the recipient. Check duration, frame rate, size, playback and sync on the encoded file.
- If encoding fails, read the error and diagnose streams, durations and actual disk space; do not apply a historical workaround without checking its cause.

## Audio, if requested
- Use the actual source and preserve its integrity; note the events and register changes useful to the acting.
- Automatic phoneme or accent detection is an aid to be corrected according to language and signal, not the truth.
- Explicitly define placement, mix, duration and the end of the programme. Test the muxed result, not just the separate files.
- Sound synthesised from simulation events is in sync by construction, but prove it: at each event time, measure that the object is actually at the contact.
- Measure loudness per short window to find which element dominates. Many simultaneous identical events add up; attenuate sources that are off screen.
- Check peaks, clipping, silences and sync. Measurements do not prove listening quality; say so if no listening was done.

## Blender API drift
- APIs change between major versions: check the actual version before reusing a script (for example layered actions with slots and channel bags, renamed sequencer collections, deprecated node toggles).
- An empty Blender collection is falsy in Python: `a or b` fallbacks between an old and a new attribute name silently pick the wrong one. Test the attribute's existence, not its truth value.
- Blender can encode video and audio through its sequencer when no external encoder is installed; verify the result as for any other encoder.

## Non-regression
Compare the components that were not supposed to change: transforms, parameters, assets, reference render or timing, depending on the risk. A zero difference on a few matrices does not prove a whole film is identical; choose checks proportionate to the change.
