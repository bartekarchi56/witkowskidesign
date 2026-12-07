# Loopable locomotion cycles (run, walk)

Load this for a cycle meant to loop. A project's numeric values stay in its brief; this file provides the method and the checks.

## 1. Read the reference before choosing the duration
- Extract consecutive, numbered frames of the reference run and identify: contacts of each foot, frames per step, flight phase, bounce, torso lean, arm phase and amplitude, head stability, overlap of soft parts, motion blur.
- Choose a number of frames per step that serves the preview; a cycle slower than the reference reads better in review but must be flagged as a deviation.

## 2. Freeze the phase table before delegating
In the brief: contact, stance, push-off and flight frame for each foot; pelvis low/high points; frames where each hand is furthest forward / back; ground speed exposed as a module constant. Body and hands can then work in parallel without waiting on each other.

## 3. Build the loop
- Keys on 1..N+1 with key N+1 = key 1, and an F-Curve `CYCLES` modifier on every animated curve.
- Periodic tangents: velocity must be continuous across the seam. A forced zero slope at the seam creates a visible hitch on every loop.
- Quaternions: keep the sign continuous, including between the last key and the first.
- Successive breaking per channel (pelvis → torso → head → soft parts; shoulder → wrist → fingers) with poses specific to each channel; not a generic sine wave offset everywhere.

## 3a. Running arms: mechanics before style
Illogical arms ruin a run even when the legs are right; the eye judges them instantly.
- Define the swing **in the frame of the evaluated torso**, not the world: with a strongly leaning torso, a "forward" angle measured against world vertical sends the hand far ahead of the pelvis and reads as "arm reaching out to grab".
- Forward = piston stroke: elbow close to the flank, elbow more bent, hand rising forward AND upward, in front of the chest or under the chin, converging slightly toward the centerline without crossing it. Back = the elbow leads backward and upward, hand clearly behind the hip.
- Swing in a plane close to the shoulder's sagittal plane; never an arm extended horizontally, never crossing the centerline, hand kept clear of the face and torso.
- Relaxed, half-closed hand, wrist aligned with the forearm, thumb tucked against the index finger: an open hand with the thumb sticking out reads as "hitchhiker".
- On a character with very long arms or a very wide torso, check in profile that the back arm stays readable; if it is hidden by the body mass, the elbow's return does not read.
- With a pole-based IK, place or animate the pole behind the shoulder to keep the elbow pointing back; a pole above and outside produces a T-arm whatever the hand targets.
- A large swing rotates the hand by 30-40° per frame; that is the real amplitude, not a pop, and motion blur exists for exactly this. Do not reduce the amplitude to satisfy a generic threshold.
- Judge on front, profile AND delivery-camera renders before delivering.

## 4. Running in place and scrolling ground
- The character stays in place; the ground and set markers scroll at the exposed speed (linear curve, linear extrapolation).
- During stance, the foot moves backward at exactly that speed; otherwise it skates relative to the ground.
- Toe pivot at push-off: place the toe first (fixed relative to the ground, on the measured front-bottom edge of the sole), then derive the ankle from the foot angle; independent ankle keys make the toe sink and slide.
- Add markers on the ground and at the sides: without them speed does not read.
- Keep IK reach margin on foot and hand targets (no silent stretching at full extension).

## 5. Pilot checks (integrated scene)
- Loop: evaluated bone positions at f and f+N identical over several loops, WITH the modifier; acceleration at the seam comparable to that of neighboring frames.
- Feet: penetration of the evaluated mesh's soles; sliding of planted vertices relative to the scrolling ground, at half-frame resolution; no foot dragging during flight.
- Hands: maximum angular step per frame, thumb side over the whole loop.
- Plausible collisions to check: hand/thigh, elbow/torso, front arm/face.
- Traces: project in camera the trajectories of the pelvis, head, hands and feet over one frame of the cycle, with one dot per whole frame; they reveal broken arcs and spacing.

## 6. Review
- Render the cycle without blur (contact sheet of the N frames) to judge poses, and a multi-loop preview with motion blur to judge smoothness; blur contributes strongly to the sense of speed but must not hide a pose defect.
- Watch several loops in a row: a seam hitch shows up on every loop, not just one.
