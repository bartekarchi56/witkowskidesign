# The Italian voice: two ElevenLabs takes ("Alina"), cut into phrases, each laid on the shot it belongs to; the pictures keep the cut of the English film.
#   python voice_it.py    out/take-it1.mp3, -it2.mp3 -> audio/voice-it.mp3, audio/words-it.json (film seconds), audio/events-it.json (when the things in the shots happen)
import subprocess, json, os; import numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__))); SR = 44100
# take, from, to (s in the take), film second, speed, words with their times in the take
P = [
 (1, 0, 2.2, .12, 1.12, 'Se 0 fossi .267 un .72 matcha .906 café, 1.37'),
 (1, 2.45, 5.85, 2.12, 1.12, 'ogni 2.508 nuovo 2.868 cliente 3.297 diventerebbe 3.959 abituale. 4.818'),
 (1, 6.1, 7.5, 5.3, 1., 'Ecco 6.2 come. 6.629'),
 (2, 7.95, 9.98, 7.4, 1.12, 'Inquadrano 8.081 un 8.905 codice, 9.079'),
 (2, 10.07, 12.95, 9.24, 1.18, 'e 10.136 la 10.275 mia 10.426 carta 10.681 è 11.157 nel 11.262 loro 11.482 telefono. 11.854'),
 (2, 13.5, 14.6, 11.52, 1.08, 'Niente 13.572 app. 14.071'),
 (2, 14.8, 16.05, 12.62, 1., 'Primo 14.884 matcha? 15.29'),
 (2, 16.2, 18.05, 13.96, 1., 'Primo 16.289 timbro, 16.707 subito. 17.171'),
 (1, 18.95, 22.3, 16.42, 1., 'Nei 19.028 pomeriggi 19.284 lenti, 19.969 ogni 20.422 matcha 20.735 vale 21.2 doppio. 21.501'),
 (2, 22.68, 24.2, 20.44, 1., 'Portano 22.756 un 23.255 amico? 23.394'),
 (2, 24.75, 26.65, 21.98, 1., 'Un 24.834 timbro 25.078 a 25.496 tutti 25.577 e 25.89 due. 25.995'),
 (2, 27.0, 28.65, 24.24, 1., 'È 27.075 il 27.225 loro 27.376 compleanno? 27.678'),
 (2, 29.12, 30.95, 25.78, 1., 'Il 29.199 matcha 29.489 lo 29.907 offro 30.035 io. 30.372'),
 (2, 30.98, 33.48, 28.42, 1., 'E 31.045 se 31.208 non 31.37 li 31.591 vedo 31.719 da 32.044 tre 32.195 settimane, 32.427'),
 (2, 33.57, 35.55, 31.12, 1., 'la 33.646 loro 33.82 carta 34.099 li 34.528 saluta. 34.656'),
 (2, 36.12, 38.2, 33.05, 1., 'Mancano 36.2 solo 36.781 due 37.141 timbri. 37.419'),
 (2, 38.66, 40.15, 35.2, 1., 'Così 38.743 tornano. 39.184'),
 (2, 40.53, 42.17, 37.24, 1., 'Otto 40.612 timbri 41.018 dopo, 41.46'),
 (2, 42.17, 43.8, 38.88, 1., 'un 42.203 matcha 42.412 gratis. 42.876'),
 (2, 43.9, 45.72, 40.98, 1.05, 'E 43.979 la 44.142 carta 44.292 ricomincia. 44.676'),
 (1, 47.34, 50.32, 43.2, 1.24, 'Così 47.415 il 47.972 nuovo 48.216 diventa 48.715 abituale. 49.284'),
 (2, 49.85, 50.8, 45.76, 1., 'Timbro. 49.923'),
 (2, 50.88, 53.76, 46.72, 1.03, 'La 50.956 carta 51.165 fedeltà 51.571 che 52.233 li 52.407 fa 52.57 tornare. 52.779')]
def load(p, af): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-af', af, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).copy()
out = np.zeros(int(50 * SR), np.float32); words = []; end = 0.; lv = {}
for k, a, b, t, v, w in P:
    x = load(f'out/take-it{k}.mp3', f'atrim={a}:{b},asetpts=PTS-STARTPTS' + (f',atempo={v}' if v != 1 else '')); f = int(.02 * SR); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f)
    loud = np.sqrt((x[np.abs(x) > .02] ** 2).mean()); lv.setdefault('r', loud); x *= min(1.25, max(.8, lv['r'] / loud)); i = int(t * SR); x = x[:len(out) - i]; out[i:i + len(x)] += x
    print('%5.2f-%5.2f gap %.2f  %s' % (t, t + len(x) / SR, t - end, w.split()[0])); end = t + len(x) / SR; w = w.split(); words += [[s, round(t + (float(q) - a) / v, 3)] for s, q in zip(w[::2], w[1::2])]
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-b:a', '192k', 'audio/voice-it.mp3'], input=out.tobytes(), check=True); json.dump(words, open('audio/words-it.json', 'w'), ensure_ascii=False)
E_ = [w for w, *_ in json.load(open('audio/words-en.json'))]; ev = {}
def at(w, n=0): return [t for s, t in words if s == w][n]
def on(e, t, n=0): ev[[i for i, s in enumerate(E_) if s == e][n]] = round(t, 3)
# English word (which one) -> the Italian moment. Only for the shots that are rendered again; the shared ones keep their timing.
on('code,', at('codice,')); on('card', at('carta')); on('No', at('Niente')); on('app.', at('app.')); on('stamp,', at('timbro,')); on('friend?', at('amico?')); on('stamp', at('timbro')); on('both', at('tutti') + .1)
on('card', at('carta', 1), 1); on('says', at('li', 1) + .02); on('hello.', at('saluta.')); on('two', at('due')); on('go.', at('timbri.') + .1)
on('later,', at('dopo,')); on('free', at('matcha', 3)); on('matcha.', at('gratis.')); on('card', at('carta', 2), 2); on('again.', at('ricomincia.') + .25)
on('Timbro.', at('Timbro.')); on('The', at('La'), 1); on('brings', at('che')); on('them', at('tornare.'), 1)
json.dump(ev, open('audio/events-it.json', 'w')); print(ev)
