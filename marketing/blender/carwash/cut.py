# The cut, shared by picture, words and sound. Everything hangs on the voice (audio/words-en.json, from voice.py).
import json, os
FPS = 30; LEAD = 0.; EXPO = -.35; TWOS = 1; BLUR = .5
WORDS = [tuple(w) for w in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'audio/words-en.json')))]
OPEN, N0 = os.environ.get('OPEN', ''), 13                                      # another opening instead of the first 13 words (openings.py); everything after it only moves, by whole pictures
if OPEN:
    _W = [tuple(w) for w in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f'audio/openings/words-{OPEN}.json')))]; SH = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'audio/openings/shift.json')))[OPEN] / FPS; WORDS = _W + [(w, a + SH, b + SH) for w, a, b in WORDS[N0:]]
else: SH = 0.
OFF = len(WORDS) - 86
def at(word, after=0.): return next(a for w, a, b in WORDS if w == word and a >= after)
W_ = lambda i: round((WORDS[i + OFF][1] - .14) * FPS) / FPS
_B = ([(OPEN, 0)] if OPEN else [('open', 0), ('once', W_(6))]) + [ ('stamp', W_(13)), ('phone', W_(18)), ('free', W_(26)), ('tue', W_(29)), ('double', W_(31)), ('weeks', W_(37)), ('writes', W_(42)), ('friend', W_(51)), ('bday', W_(59)), ('onlyonce', W_(68)), ('week', W_(74)), ('end', W_(79)), (None, json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'timeline.json')))['end'] + SH)]
CUT = {n: (a, _B[i + 1][1]) for i, (n, a) in enumerate(_B[:-1])}; END = _B[-1][1]
def dur(n): a, b = CUT[n]; return b - a
def count(n): return round(dur(n) * FPS)
def rel(n, word, after=0.): return at(word, CUT[n][0] - .01 + after) - CUT[n][0]
