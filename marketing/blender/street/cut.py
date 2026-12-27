# The cut, shared by picture, words and sound. Everything hangs on the voice: word times from ElevenLabs (audio/words-en.json).
import json, os
FPS = 24; LEAD = .35; EXPO = .35
WORDS = [(w, a + LEAD, b + LEAD) for w, a, b in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'audio/words-en.json')))]
def at(word, after=0.): return next(a for w, a, b in WORDS if w == word and a >= after)
f = lambda x: round(x * FPS) / FPS
_B = [('pass_by', 0), ('heads', f(at('Heads') - .1)), ('signs', f(at('So') - .12)), ('near', f(at('They') - .12)), ('lights', f(at('and') - .1)), ('turn', f(at('One') - .12)), ('busy', f(at('And') - .08)), ('end', f(at('Timbro.') - .2)), (None, 26.8)]
CUT = {n: (a, _B[i + 1][1]) for i, (n, a) in enumerate(_B[:-1])}; END = _B[-1][1]
def dur(n): a, b = CUT[n]; return b - a
def count(n): return round(dur(n) * FPS)
def rel(n, word): return at(word, CUT[n][0] - .01) - CUT[n][0]
