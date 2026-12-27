# The cut, shared by picture, words and sound. Everything hangs on the voice: word times from ElevenLabs (audio/words-en.json).
import json, os
FPS = 24; LEAD = .35; EXPO = .25
WORDS = [(w, a + LEAD, b + LEAD) for w, a, b in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'audio/words-en.json')))]
def at(word, after=0.): return next(a for w, a, b in WORDS if w == word and a >= after)
f = lambda x: round(x * FPS) / FPS
_B = [('dive', 0), ('wake', f(at('Deep') - .12)), ('build', f(at('They') - .1)), ('stamp', f(at('Every') - .1)), ('count', f(at('And') - .08)), ('note', f(at('Been') - .1)), ('free', f(at('And', 17) - .08)), ('outside', f(at('All') - .12)), ('end', f(at('Timbro.') - .22)), (None, 28.2)]
CUT = {n: (a, _B[i + 1][1]) for i, (n, a) in enumerate(_B[:-1])}; END = _B[-1][1]
def dur(n): a, b = CUT[n]; return b - a
def count(n): return round(dur(n) * FPS)
def rel(n, word): return at(word, CUT[n][0] - .01) - CUT[n][0]
