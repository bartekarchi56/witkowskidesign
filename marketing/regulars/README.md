# "Every day" (flat motion graphics)

26 seconds: "This might be the simplest way to bring your regulars back every day." One idea per scene, one flat colour per scene, each word when it is said, every scene opens out of something in the one before.
Drawn with HTML and SVG in a browser, no three.js and no Blender.

    node render.js --at 1,2.5                  # single pictures in out/
    /opt/bpy5/bin/python voice.py              # shorter pauses in the voice, writes timeline.json
    node render.js                             # out/silent.mp4 (about 2.5 minutes; each picture averages 9 moments: motion blur)
    /opt/bpy5/bin/python finish.py             # voice, music, noises: out/film.mp4
    node render.js --cover                     # out/cover.png

- `film.js`: all scenes, `draw(t)`. Times come from the word numbers in `timeline.json`, so a new voice re-times the film.
- Voice: ElevenLabs "Roger, Laid-Back, Casual, Resonant" (the first version, with Adam, is in `audio/adam/`). Caffè Aurora is an invented place.
- The recipe (flat colours, a word per beat, objects that turn into the next) comes from a reel the owner liked; its drawings, text, voice and music are not used.
