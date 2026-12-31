# "I had a card somewhere..." : a 14 second café joke, no voice. Seven shots; words, sounds and picture share these times.
FPS = 30; LEAD = 0.; EXPO = -.75; TWOS = 1; BLUR = .5
_B = [('ask', 0.), ('dig', 2.0), ('pile', 5.0), ('face', 6.5), ('found', 8.8), ('wrong', 10.7), ('end', 12.7), (None, 14.6)]
CUT = {n: (a, _B[i + 1][1]) for i, (n, a) in enumerate(_B[:-1])}; END = _B[-1][1]
def dur(n): a, b = CUT[n]; return b - a
def count(n): return round(dur(n) * FPS)
# when the cards leave the wallet (seconds in "dig"), faster and faster; when they land in "pile"; when people join the queue
DIG = [.12, .52, .88, 1.2, 1.48, 1.72, 1.92, 2.1, 2.26, 2.4, 2.53, 2.65, 2.76]; PILE = [.0, .1, .2, .3, .4, .5, .6, .7, .8, .9, 1.0, 1.1]; QUEUE = [.35, .95, 1.5, 2.0]; FLY = .42
UP = .45; SHOWN = .3; PHONE = .55              # the card goes up; the wrong card stops in front of the camera; the stamp lands
