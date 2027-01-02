# "If I opened a car wash, no car would ever come just once."

29 seconds, English, 9:16. Toy cars, a wash with turning brushes, foam and hard sunlight; one scene and one wall colour for each promise, grey when the place is empty. WASHBERRY is an invented place. The form ("If I opened a ...") is common on Instagram; the story, pictures, words and sound are our own.

- Everything shown exists in Timbro: stamps in Wallet, double-stamp hours, the reminder after three weeks, a stamp for a friend, the birthday gift, 30 days free.
- Voice: ElevenLabs "Roger, Laid-Back, Casual, Resonant" (the first take, with Adam, is in `audio/adam/`). Music and sounds: ElevenLabs.

1. `voice.py`: voice line and the time of each word. `cut.py`: the shots, hung on those words.
2. `bash stills.sh "open:1 stamp:1.2" a.jpg 4`: test pictures. `bash render.sh open once ...`: the real ones, three shots at a time (finished pictures are kept).
3. `/opt/bpy5/bin/python finish.py`: words, end card, sound, `out/film.mp4`.

`wash.py` has the things (car, arch, brushes, foam, bubbles, turntable), `scene.py` the fourteen shots.
