# The voice (JM Husky, ElevenLabs): one story, three openings. A take is paid once, then kept.   python3 voice.py
# -> audio/line-NAME.wav + audio/words-NAME.json for each opening; the story after the opening is the same take, only moved
import json, os, base64, subprocess, numpy as np
VOICE, SR = 'EkK5I93UQWFDigLMpZcX', 48000
TEXT = {'story': 'If I opened a car wash, no car would come just once.', 'drove': 'Your best customer just drove to another car wash.', 'paper': "Paper loyalty cards don't survive a car wash.",
 'body': "Here's what I'd do. Every wash is a stamp, on a card that lives in their phone. Tenth wash? Free. Slow Tuesday? Double stamps. Three weeks, no visit? The card writes to them. They bring a friend? A stamp for both. And on their birthday, the wax is on me. Anyone can wash a car once. I'd wash it every week. Comment Timbro. We'll design your card."}
def pcm(*a): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', *a, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).copy()
def take(n):
    if os.path.exists(f'audio/{n}.json'): return
    r = subprocess.run(['curl', '-sS', '-m', '100', f'https://api.elevenlabs.io/v1/text-to-speech/{VOICE}/with-timestamps?output_format=mp3_44100_128', '-H', 'xi-api-key: proxy', '-H', 'content-type: application/json', '-d', json.dumps(dict(text=TEXT[n], model_id='eleven_multilingual_v2', voice_settings=dict(stability=.42, similarity_boost=.8, style=.25)))], capture_output=True, text=True).stdout; j = json.loads(r)
    if 'audio_base64' not in j: raise SystemExit(r[:300])
    open(f'audio/{n}.mp3', 'wb').write(base64.b64decode(j['audio_base64'])); json.dump(j['alignment'], open(f'audio/{n}.json', 'w'))
def cutout(n, gap=.34, k=1.):
    """the take without its long silences; words with their new times"""
    a = json.load(open(f'audio/{n}.json')); W, cur = [], None
    for c, t0, t1 in zip(a['characters'], a['character_start_times_seconds'], a['character_end_times_seconds']):
        if c == ' ': cur = None
        elif cur is None: cur = [c, t0, t1]; W.append(cur)
        else: cur[0] += c; cur[2] = t1
    x = pcm('-i', f'audio/{n}.mp3', '-af', f'atempo={k}'); q = SR // 100; e = np.abs(x[:len(x) // q * q].reshape(-1, q)).max(1) > .012; on = np.where(e)[0]; keep = np.ones(len(e), bool); keep[:max(0, on[0] - 2)] = False; keep[on[-1] + 9:] = False
    for i, j in zip(on, on[1:]):
        if (j - i) / 100 > gap: m = int((gap / 2) * 100); keep[i + m:j - m] = False
    y = np.concatenate([x[i * q:(i + 1) * q] * (1 if 1 else 0) for i in range(len(e)) if keep[i]]); s = np.cumsum(keep) / 100; f = lambda t: float(s[min(len(s) - 1, max(0, int(t / k * 100)))]); return y, [[w, round(f(p), 3), round(f(r), 3)] for w, p, r in W]
if __name__ == '__main__':
    os.chdir(os.path.dirname(os.path.abspath(__file__))); [take(n) for n in TEXT]; loud = lambda x: np.sqrt((x[np.abs(x) > .02] ** 2).mean()); B, WB = cutout('body', .36, 1.06)
    for n in list(TEXT)[:3]:
        y, W = cutout(n, .2); y *= loud(B) / loud(y); a = .12; b = round((a + len(y) / SR + .2) * 30) / 30; z = np.zeros(int(SR * b) + len(B), np.float32); z[int(a * SR):int(a * SR) + len(y)] += y; z[int(b * SR):int(b * SR) + len(B)] += B
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', f'audio/line-{n}.wav'], input=z.tobytes(), check=True); json.dump(dict(body=b, words=[[w, round(p + a, 3), round(r + a, 3)] for w, p, r in W] + [[w, round(p + b, 3), round(r + b, 3)] for w, p, r in WB], n0=len(W), end=round(len(z) / SR, 2)), open(f'audio/words-{n}.json', 'w')); print(n, 'story from', b, 'ends', len(z) / SR)
