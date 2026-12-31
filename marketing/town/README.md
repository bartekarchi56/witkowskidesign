# "In this town…" (blocky people)

A reel in the "In this town" format: one silly rule, three examples, "except me", the run ("huss huss huss"), the win, and a last line that turns the first one round. Drawn with three.js in a browser: 990 frames in about two and a half minutes.

    npm i
    node render.js --at 1,2.5      # single pictures in out/
    node render.js && /opt/bpy5/bin/python finish.py      # out/film.mp4
    node render.js --cover         # out/cover.png

- `kit.js` people, faces, town and café; `film.js` the shots and captions; `finish.py` the sound.
- New story: text in `voice.json` (ElevenLabs, voice "Liam", with timestamps), `tighten.py` (cuts the silences, faster and higher, real word times), `audio.py` (word list), then the shots.
- The characters, voice and music are our own: no Roblox logo, no gameplay, not the original "huss" sound.
