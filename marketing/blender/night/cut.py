# One still per look for now; the film's own cut comes when the look is chosen.
FPS = 30; LEAD = 0.; EXPO = 0.; TWOS = 1; BLUR = 0; CUT = {'wash': (0, 4), 'leaves': (4, 8), 'phone': (8, 12), 'bay': (12, 16)}; END = 16
def dur(n): a, b = CUT[n]; return b - a
def count(n): return round(dur(n) * FPS)
