# The cut, shared by picture, words and sound. Everything hangs on the voice: word times from ElevenLabs (audio/words-en.json).
import json, os
FPS = 30; LEAD = .35; EXPO = -.75; TWOS = 1; BLUR = .5
WORDS = [(w, a + LEAD, b + LEAD) for w, a, b in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'audio/words-en.json')))]
def at(word, after=0.): return next(a for w, a, b in WORDS if w == word and a >= after)
f = lambda x: round(x * FPS / TWOS) * TWOS / FPS
_B = [('swirl', 0), ('new', f(at('every') - .12)), ('sift', f(at("Here's") - .14)), ('scan', f(at('scan') - .3)), ('phone', f(at('and') - .1)), ('pour', f(at('First') - .14)), ('stamp', f(at('First', at('matcha?')) - .16)), ('slow', f(at('On') - .14)), ('friend', f(at('They', at('twice.')) - .16)), ('bday', f(at("It's") - .16)), ('quiet', f(at('And') - .16)), ('hello', f(at('their', at('weeks,')) - .3)), ('back', f(at('So') - .16)), ('full', f(at('Eight') - .16)), ('again', f(at('And', at('Eight')) - .14)), ('regular', f(at("That's") - .14)), ('end', f(at('Timbro.') - .2)), (None, 50.)]
CUT = {n: (a, _B[i + 1][1]) for i, (n, a) in enumerate(_B[:-1])}; END = _B[-1][1]
def dur(n): a, b = CUT[n]; return b - a
def count(n): return round(dur(n) * FPS)
def rel(n, word, after=0.): return at(word, CUT[n][0] - .01 + after) - CUT[n][0]
IT = os.environ.get('FILM_LANG') == 'it'                                      # the Italian film: same cut, own voice; what happens in a shot follows the Italian words (voice_it.py)
if IT:
    FRAMES, SUF = 'frames-it', '-it'; LEAD = 0.; _E = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'audio/events-it.json'))); WORDS = [(w, _E.get(str(i), a), b) for i, (w, a, b) in enumerate(WORDS)]
if __name__ == '__main__':
    for n in CUT: print(n, CUT[n][0], round(dur(n), 2))
