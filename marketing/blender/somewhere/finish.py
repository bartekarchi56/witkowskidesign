# Words, sound and encode -> out/film.mp4. No voice: quotes on screen, a real café and small noises.
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H); sys.path[:0] = [H, os.path.join(H, '..', 'toykit')]
import reel, numpy as np, subprocess; from reel import glyph, back, s0, load, db, SR, SFX, Image; from cut import *
DK, WH, YE, BL = (26, 20, 40), (255, 250, 238), (255, 217, 74), (36, 40, 220)
def say(shot, size, t0, *lines, end=None, gap=.07):
    """words one after the other from t0 (seconds in the shot), * = accent colour"""
    out = []; t = s0[shot] + t0
    for l in lines:
        row = []
        for w in l.split(): row.append((w.lstrip('*'), t, w[0] == '*')); t += gap
        out.append(row)
    return (shot, 272, size, out, end and s0[shot] + end)
W = [say('ask', 128, -.6, '“I had a card', '*somewhere…”'), say('dig', 128, 1.0, '“One *second…”', gap=.16), say('face', 124, .35, '“It’s in here', '*somewhere…”', gap=.12), say('found', 150, UP, '*FOUND *IT!', gap=.12), say('wrong', 132, 1.12, 'Wrong *café.', gap=.2), say('end', 106, .25, 'Just keep it', 'in *your *phone.', gap=.09)]
NIG = ('found', 'wrong', 'end')
def sign(C, im, t):
    """no advert at the end: only the name"""
    u = (t - s0['end'] - .95) / .3
    if u > 0: g = glyph('Timbro', 62, WH, 'archivo-800')[0]; g = g.copy(); g.putalpha(g.getchannel('A').point(lambda v: int(v * min(1, u)))); im.paste(g, (540 - g.width // 2, 515), g)
reel.endcard = sign; reel.LOGO = s0['end']
F0, F1, F2, F3 = s0['found'] + UP, s0['wrong'], s0['wrong'] + 1.12, s0['end'] + PHONE
SF = [('rummage', .1, -13, 1.9, 1.), ('page', .7, -14, .4, 1.), ('whoosh', s0['dig'] - .12, -22, .4, 1.3)] + [('page', s0['dig'] + a, -20, .25, 1.2 + .04 * i) for i, a in enumerate(DIG)] + [('card', s0['dig'] + a + FLY, -9 - 2 * (i % 2), .5, .9 + .07 * (i % 4)) for i, a in enumerate(DIG)] + [('bell', s0['dig'] + a, -20, .8, 1.1) for a in QUEUE[1:]]
SF += [('card', s0['pile'] + a + .34, -7 - 2 * (i % 2), .5, .85 + .09 * (i % 4)) for i, a in enumerate(PILE) if a < 1.2] + [('clock', s0['face'] + .1, -8, 1.9, 1.35), ('sigh', s0['face'] + 1.15, -9, 1.1, 1.)]
SF += [('whoosh', F0 - .16, -12, .5, 1.1), ('bell', F0, -10, 1.2, 1.3), ('cheer', F0 + .06, -5, 1.35, 1.05), ('whoosh', F1, -13, .45, .9), ('card', F1 + .28, -8, .5, .8), ('stamp', F2, -13, .6, .6), ('sigh', F2 + .22, -8, .7, 1.), ('whoosh', s0['end'], -14, .45, 1.2), ('stamp', F3, -4, 1., 1.), ('chime', F3 + .03, -11, 1.4, 1.2)]
def mix(C):
    n = int(END * SR); out = np.zeros((n, 2), np.float32); r = load('audio/sfx/room.mp3')[:n]; m = load('audio/sfx/music.mp3'); r *= db(-31) / reel.rms(r); m *= db(-23) / reel.rms(m); out[:len(r)] += r
    a, b = 0, int(F0 * SR); s = m[a:b].copy(); s[-2400:] *= np.linspace(1, 0, 2400)[:, None]; out[a:a + len(s)] += s                                    # the tune stops dead when the card is found
    for name, t0, lv, sec, p in SF:
        q = f'audio/sfx/{name}.mp3'; x = load(q if os.path.exists(q) else f'{SFX}/{name}.mp3', p); o = np.argmax(np.abs(x).max(1) > np.abs(x).max() * .06); x = x[max(0, o - 200):][:int(sec * SR)]; x *= db(lv) / max(1e-6, np.abs(x).max()); f = min(len(x), int(.12 * SR if sec > .6 else .03 * SR)); x[-f:] *= np.linspace(1, 0, f)[:, None]; i = max(0, int(t0 * SR)); x = x[:n - i]; out[i:i + len(x)] += x
    out[:240] *= np.linspace(0, 1, 240)[:, None]; f = int(.15 * SR); out[-f:] *= np.linspace(1, 0, f)[:, None]; os.makedirs('out', exist_ok=True)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'loudnorm=I=-15:TP=-1.3:LRA=11', '-ar', str(SR), 'out/mix.wav'], input=out.tobytes(), check=True)
reel.mix = mix
C = dict(words=W, ink={None: (DK, BL), 'face': (DK, BL), **{k: (WH, YE) for k in NIG}}, shade={**{k: ((255, 226, 160), .75, 800) for k in ('ask', 'dig', 'face')}, **{k: ((26, 14, 60), .6, 820) for k in NIG}}, hits=[(F0, .7), (F2, .3), (F3, .6)])
if __name__ == '__main__': reel.main(C)
