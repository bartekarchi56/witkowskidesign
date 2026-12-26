# Shared by the picture, the words and the sound: everything sits on eighth notes of 90 bpm.
FPS = 24; STEP = 1 / 3
HIT = [2 + STEP * i for i in range(8)]   # each domino is struck
LAND = HIT[7] + 1.5 * STEP               # the last one lies flat
REWARD = 5.35; CUP2 = 5.7; END3D = 8.4; PHONE_Y = 5.35
