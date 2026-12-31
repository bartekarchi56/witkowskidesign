# "In this town…" (blocky people)

A reel in the "In this town" format: one silly rule, three examples, "except me", the run ("huss huss huss"), the win, and a last line that turns the first one round. Drawn with three.js in a browser: 700 frames in under two minutes.

    npm i
    node render.js --at 1,2.5      # single pictures in out/
    node render.js && /opt/bpy5/bin/python finish.py      # out/film.mp4
    node render.js --cover         # out/cover.png

- `kit.js` people, faces, town and café; `film.js` the shots and captions; `finish.py` the sound.
- `voice.py` cuts the spoken lines (ElevenLabs "Adam", `audio/raw.mp3` + letter times `raw.json`), makes them higher and faster, adds the huss and writes `timeline.json`. The shots, captions and sounds follow that file, so a new voice re-times the whole film.
- The voice of this trend, measured: about 215 Hz, 0.1 s pauses, lines as question and answer ("Sick? They go."). The huss is three short high yelps with a soft s, 0.2 s apart, not three long words. Check it with speech to text: it must read "hush, hush, hush".
- The characters, voice and music are our own: no Roblox logo, no gameplay, not the original "huss" sound.
