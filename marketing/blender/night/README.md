# The night look

Dark, wet, lit by neon, with a real-looking car: for reels that should not look like toys. First use: the car wash film. The look is waiting for the owner's OK.

- `scene.py`: the wash at night, `wash`, `leaves` (the customer drives away), `phone`. `bay` (inside the tunnel) is a draft, not rendered well yet.
- `bash stills.sh OUT PCT SAMPLES SHOT...` renders stills; `grade.py` is the camera finish (glow, dark corners, grain).
- `voices/`: the same two sentences by three library voices (Adam Stone, Declan Sage, JM Husky), to choose one.

**Credit, needed when a film is posted:** the car is "Car Concept" by Khronos Group (glTF Sample Assets), CC BY 4.0, from a public domain model by Unity Fan; logos removed, colours changed. Put "3D car: Car Concept, Khronos Group, CC BY 4.0 (modified)" at the end of the caption.

## The finished film

`voice.py` (words and voice) → `render.sh` (1030 pictures, about 2 hours with 4 cores) → `grade.py` → `OPEN=story|drove|paper python3 finish.py` → `out/film-NAME.mp4`; covers: `cover.py`. Files for Instagram: `marketing/instagram/en/reel-night-wash.mp4`, `-drove`, `-paper`. Where words would sit on a sign, a lamp or the card's heading, `DIM` in `finish.py` darkens the top of that shot.
