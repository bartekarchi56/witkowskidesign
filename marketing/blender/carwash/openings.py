# Other first seconds for the same film, to test as trial reels. Everything from "Every wash" on is identical, it only starts a little earlier (shift.json, in pictures).
#   python3 openings.py      voice of each opening -> audio/openings/NAME.wav + .json, then the whole voice line -> audio/openings/line-NAME.wav     (a take is paid once, then kept)
import json, os, base64, subprocess, numpy as np
TEXT = {'drove': 'Your best customer just drove to another car wash.', 'paper': "Paper loyalty cards don't survive a car wash."}
VOICE, D, SR, LEN, LEAD = 'CwhRBWXzGAHq8TQ4Fs17', 'audio/openings', 48000, 3.9, .12; SHIFT = {}
def pcm(*a): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', *a, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).copy()
if __name__ == '__main__':
    os.makedirs(D, exist_ok=True); full = pcm('-i', 'audio/line.wav'); loud = lambda x: np.sqrt((x[np.abs(x) > .02] ** 2).mean())
    for n, s in TEXT.items():
        if not os.path.exists(f'{D}/{n}.json'):
            r = subprocess.run(['curl', '-sS', '-m', '90', f'https://api.elevenlabs.io/v1/text-to-speech/{VOICE}/with-timestamps?output_format=mp3_44100_128', '-H', 'xi-api-key: proxy', '-H', 'content-type: application/json', '-d', json.dumps(dict(text=s, model_id='eleven_multilingual_v2', voice_settings=dict(stability=.45, similarity_boost=.8, style=.3)))], capture_output=True, text=True).stdout; j = json.loads(r)
            if 'audio_base64' not in j: raise SystemExit(r[:300])
            open(f'{D}/{n}.mp3', 'wb').write(base64.b64decode(j['audio_base64'])); json.dump(j['alignment'], open(f'{D}/{n}.json', 'w'))
        a = json.load(open(f'{D}/{n}.json')); W, cur = [], None
        for c, t0, t1 in zip(a['characters'], a['character_start_times_seconds'], a['character_end_times_seconds']):
            if c == ' ': cur = None
            elif cur is None: cur = [c, t0, t1]; W.append(cur)
            else: cur[0] += c; cur[2] = t1
        x = pcm('-i', f'{D}/{n}.mp3'); on = np.where(np.abs(x) > .012)[0]; b, e = max(0, on[0] / SR - .02), min(len(x) / SR, on[-1] / SR + .08); k = .98
        y = pcm('-ss', str(b), '-to', str(e), '-i', f'{D}/{n}.mp3', '-af', f'atempo={k}'); y *= loud(full) / loud(y); SHIFT[n] = round((LEAD + len(y) / SR + .04 - LEN) * 30); i = int(LEN * SR); j = int(LEAD * SR); z = np.concatenate([np.zeros(i + SHIFT[n] * SR // 30, np.float32), full[i:]]); z[j:j + len(y)] = y
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', f'{D}/line-{n}.wav'], input=z.tobytes(), check=True)
        json.dump([[w, round((p - b) / k + LEAD, 3), round((q - b) / k + LEAD, 3)] for w, p, q in W], open(f'{D}/words-{n}.json', 'w')); print(n, 'tempo %.2f' % k, 'ends %.2f' % (LEAD + len(y) / SR), json.load(open(f'{D}/words-{n}.json')))
    json.dump(SHIFT, open(f'{D}/shift.json', 'w')); print(SHIFT)
