# The cut, shared by picture, words and sound. Everything hangs on the voice: word times from ElevenLabs (audio/words-en.json).
import json, os
FPS = 24; LEAD = .35; EXPO = .28
WORDS = [(w, a + LEAD, b + LEAD) for w, a, b in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'audio/words-en.json')))]
def at(word, after=0.): return next(a for w, a, b in WORDS if w == word and a >= after)
f = lambda x: round(x * FPS) / FPS
_B = [('full', 0), ('drain', f(at('Three') - .1)), ('alone', f(at('Same') - .1)), ('reason', f(at('So') - .12)), ('scan', f(at('Put') - .1)), ('double', f(at('Then') - .1)), ('remind', f(at('Gone') - .08)), ('refill', f(at('And') - .08)), ('end', f(at('Timbro.') - .25)), (None, 33.6)]
CUT = {n: (a, _B[i + 1][1]) for i, (n, a) in enumerate(_B[:-1])}; END = _B[-1][1]
def dur(n): a, b = CUT[n]; return b - a
def count(n): return round(dur(n) * FPS)
def rel(n, word): return at(word, CUT[n][0] - .01) - CUT[n][0]
def refill_hops(): return [rel('refill', w) + d for w, d in (('suddenly,', .1), ('looks', .05), ('three', .1), ('eight.', 0))]
