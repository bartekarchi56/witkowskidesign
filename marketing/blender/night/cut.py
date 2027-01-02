# The cut, shared by picture, words and sound; everything hangs on the voice (voice.py). OPEN = story | drove | paper picks the first seconds; the rest is the same film.
import json, os
FPS = 30; LEAD = 0.; EXPO = 0.; TWOS = 1; BLUR = .5; _H = os.path.dirname(os.path.abspath(__file__)); OPEN = os.environ.get('OPEN') or 'story'; FRAMES = os.environ.get('FRAMES_', 'frames')
_D = json.load(open(f'{_H}/audio/words-{OPEN}.json')); WORDS = [tuple(w) for w in _D['words']]; N0 = _D['n0']; BODY = _D['body']
def w(i): return WORDS[N0 + i][1]                                               # when word i of the story (after the opening) starts
def W_(i): return round((w(i) - BODY - .14) * FPS) / FPS + round(BODY * FPS) / FPS  # same number of pictures in all three films
_B = [(OPEN, 0), ('do', W_(0)), ('bay', W_(4)), ('stamp', W_(6)), ('phone', W_(9)), ('free', W_(17)), ('tue', W_(20)), ('double', W_(22)), ('weeks', W_(24)), ('writes', W_(28)), ('friend', W_(33)), ('both', W_(37)), ('bday', W_(41)), ('wax', W_(45)), ('once', W_(50)), ('week', W_(56)), ('end', W_(61)), (None, W_(61) + 3.9)]
CUT = {n: (a, _B[i + 1][1]) for i, (n, a) in enumerate(_B[:-1])}; END = _B[-1][1]
def dur(n): a, b = CUT[n]; return b - a
def count(n): return round(dur(n) * FPS)
def at(word, after=0.): return next(a for q, a, b in WORDS if q == word and a >= after)
def t_(n, i): return w(i) - CUT[n][0]                                            # word i, in seconds from the start of shot n
if __name__ == '__main__': print({n: count(n) for n in CUT}, END)
