# Three shops

Three vertical films in English for Timbro, one per trade: a barber ("The Three-Week Memory"), a hair salon ("The Quiet Breakup") and a café ("The Lost Card"). Each is about 40 seconds.

Shop names, people, rewards and stamp counts are examples.

| File | What it does |
| --- | --- |
| `film.py` | The cut of each film: shots, on-screen words, sounds, music level |
| `kit.py` | Building blocks: materials, people, hands, hair, phone, camera, lights |
| `sets.py`, `shots.py` | Rooms and furniture; one function per shot |
| `ui.py`, `screens.py` | Phone screens and printed paper (`tex/`), and the moving screens |
| `render.py` | Renders the frames into `frames/`; stop and start it as you like |
| `finish.py` | Adds glow, grain, words and sound, writes `out/FILM.mp4` |
| `cover.py` | Instagram covers: `cover.py render FILM` (with Blender's Python), then `cover.py type FILM` |
| `look.sh` | Quick look at chosen seconds: `./look.sh OUT.png 22 b_neck:1.5` |
| `audio/` | ElevenLabs voices, music and sounds; `words-*.json` holds the time of each word |

```bash
/opt/bpy5/bin/python render.py barber salon cafe
```

```bash
python3 finish.py barber
```

Needs Blender 5.3 as a Python module:

```bash
python3 -m venv /opt/bpy5 && /opt/bpy5/bin/pip install bpy==5.3.1 numpy pillow
```
