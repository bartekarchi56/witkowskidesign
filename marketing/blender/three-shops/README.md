# Three shops

Three vertical films in English for Timbro, one per trade: a barber ("The Three-Week Memory"), a hair salon ("The Quiet Breakup") and a café ("The Lost Card"). Each is about 40 seconds.

Shop names, people, rewards and stamp counts are examples.

| File | What it does |
| --- | --- |
| `kit.py` | Blender building blocks: materials, people, hands, hair, phone, camera, lights |
| `shots.py` | One function per shot |
| `ui.py` | Draws the phone screens and paper cards into `tex/` |
| `type.py` | On-screen words, inside the Instagram safe zone |
| `stills.sh`, `final-stills.sh`, `sheet.py` | Test stills, approval stills, contact sheet |
| `audio/` | ElevenLabs voices, music and sounds; `words-*.json` holds the time of each word |

Needs Blender 5.3 as a Python module:

```bash
python3 -m venv /opt/bpy5 && /opt/bpy5/bin/pip install bpy==5.3.1 numpy pillow
```
