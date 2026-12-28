# The cut, shared by picture, words and sound. Everything hangs on the voice: word times from ElevenLabs (audio/words-en.json).
import json, os
FPS = 30; LEAD = .35; EXPO = -.75; TWOS = 1; BLUR = .5
WORDS = [(w, a + LEAD, b + LEAD) for w, a, b in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'audio/words-en.json')))]
def at(word, after=0.): return next(a for w, a, b in WORDS if w == word and a >= after)
f = lambda x: round(x * FPS / TWOS) * TWOS / FPS
_B = [('coffee', 0), ('till', f(at("Let's") - .12)), ('one', f(at('One', 3) - .14)), ('little', f(at('Not') - .1)), ('many', f(at('Now') - .1)), ('rain', f(at('Four', 11) - .12)), ('year', f(at('And') - .1)), ('why', f(at('But') - .12)), ('near', f(at('Because') - .12)), ('price', f(at('And', 20) - .06)), ('end', f(at('Timbro.') - .2)), (None, f(31.4))]
CUT = {n: (a, _B[i + 1][1]) for i, (n, a) in enumerate(_B[:-1])}; END = _B[-1][1]
def dur(n): a, b = CUT[n]; return b - a
def count(n): return round(dur(n) * FPS)
def rel(n, word, after=0.): return at(word, CUT[n][0] - .01 + after) - CUT[n][0]
