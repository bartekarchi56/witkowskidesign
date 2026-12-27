# Covers are single pictures: every "shot" is one frame long. (toykit/stage.py wants these names)
FPS = 24; EXPO = -.75
CUT = {n: (0, 1 / FPS) for n in ('inside-phone', 'street', 'three-oclock', 'dominoes', 'double', 'birthday', 'friend', 'review', 'three-cafes')}
def count(n): return 1
