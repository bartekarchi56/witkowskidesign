# Words, end card and sound for the three night films -> out/film-NAME.mp4      OPEN=story|drove|paper python3 finish.py      (first scene.py / render.sh, then grade.py)
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H); os.environ['FRAMES_'] = 'graded'; sys.path[:0] = [H, os.path.join(H, '..', 'toykit')]
for d in ('stamp', 'chime', 'buzz'): assert os.path.exists(f'../three-shops/audio/sfx/{d}.mp3') or os.path.exists(f'audio/sfx/{d}.mp3'), d
import reel; reel.SUF = '-' + os.environ.get('OPEN', 'story'); from reel import ph, s0; from cut import *; from PIL import Image
WH, AM = (255, 255, 255), (255, 190, 92); Y = 284; o = lambda i: WORDS[i][1]
def picture(C, t, src=None):
    """the pictures are finished already (grade.py); only the little jump on the hits is added"""
    n = next(k for k, (a, b) in CUT.items() if a <= t + 1e-6 < b); im = Image.open(src or f'graded/{n}/{round((t - s0[n]) * FPS):04d}.jpg').convert('RGB')
    if n in DIM: im = Image.composite(Image.new('RGB', im.size, (3, 4, 14)), im, DIM[n])                # the top is darker where words would sit on a sign, a lamp or the card's heading
    for h, a in C['hits']:
        if h <= t < h + .5: q = a * reel.math.exp(-11 * (t - h)); k = 1 - .03 * q; im = im.transform(im.size, Image.AFFINE, (k, 0, 540 * (1 - k), 0, k, 960 * (1 - k)), Image.BICUBIC)
    return im
def dark(full, end, k):
    m = Image.new('L', (1, 1920)); m.putdata([int(255 * k * (1 if y < full else max(0, 1 - (y - full) / (end - full)))) for y in range(1920)]); return m.resize((1080, 1920))
DIM = {'stamp': dark(600, 790, .94), 'both': dark(620, 715, .95), 'wax': dark(560, 760, .8)}
reel.picture = picture
FIRST = {'story': lambda: [ph('story', Y, 130, 'If@If I@I opened@opened', 'a@a *car@car *wash,@wash,', end=o(6) - .06), ph('story', Y, 130, 'no@no car@car', 'would@would come@come', end=o(10) - .05), ph('story', Y, 170, '*just@just *once.@once.')],
 'drove': lambda: [ph('drove', Y, 130, 'Your@Your best@best', 'customer@customer', end=o(3) - .05), ph('drove', Y, 130, 'just@just *drove@drove', 'to@to another@another', end=o(7) - .05), ph('drove', Y, 168, '*car@car *wash.@wash.')],
 'paper': lambda: [ph('paper', Y, 130, 'Paper@Paper', 'loyalty@loyalty cards@cards', end=o(3) - .05), ph('paper', Y, 130, "don't@don't *survive@survive", 'a@a *car@car *wash.@wash.')]}
WD = FIRST[OPEN]() + [ph('do', Y, 140, "Here's@Here's", "what@what *I'd@I'd *do.@do."), ph('bay', Y, 150, 'Every@Every', 'wash@wash'), ph('stamp', Y, 150, 'is@is a@a', '*stamp,@stamp,'),
 ph('phone', Y, 126, 'on@on a@a card@card that@that', 'lives@lives in@in', end=w(15) - .05), ph('phone', Y, 148, '*their@their *phone.@phone.'), ph('free', Y, 150, 'Tenth@Tenth wash?@wash?', end=w(19) - .05), ph('free', Y, 210, '*Free.@Free.'),
 ph('tue', Y - 12, 118, 'Slow@Slow', 'Tuesday?@Tuesday?'), ph('double', Y + 30, 112, '*Double@Double *stamps.@stamps.'), ph('weeks', Y, 130, 'Three@Three weeks,@weeks,', 'no@no visit?@visit?'), ph('writes', Y, 136, 'The@The card@card', '*writes@writes to@to them.@them.'),
 ph('friend', Y, 136, 'They@They bring@bring', 'a@a friend?@friend?'), ph('both', Y, 150, 'A@A stamp@stamp', '*for@for *both.@both.'), ph('bday', Y - 12, 112, 'And@And on@on their@their', '*birthday,@birthday,'), ph('wax', Y, 150, 'the@the wax@wax', '*is@is *on@on *me.@me.'),
 ph('once', Y, 130, 'Anyone@Anyone can@can', 'wash@wash a@a car@car', end=w(55) - .05), ph('once', Y, 190, 'once.@once.'), ph('week', Y - 12, 112, "I'd@I'd wash@wash it@it", '*every@every *week.@week.'), ph('end', Y, 124, 'Comment@Comment', '*TIMBRO@Timbro.')]
WD[0][3][0][0] = (WD[0][3][0][0][0], -.2, WD[0][3][0][0][2])                     # there from the first frame
TB, LA = at('Timbro.') + .12, w(66)
SF = {'story': lambda: [('neon', .0, -9, 1.4, 1.), ('clunk', .12, -9, 1.2, 1.), ('clunk', .46, -11, 1.2, 1.15), ('arrive', .7, -10, 2.8, 1.), ('hit', o(11) - .03, -7, 1.6, 1.)],
 'drove': lambda: [('hit', 0, -9, 1.2, 1.), ('drive', 0, -7, 2.7, 1.), ('hit', o(7) - .02, -7, 1.4, .9)],
 'paper': lambda: [('riser', max(0, o(4) - 1.3), -12, 1.3, 1.), ('splash', o(4) - .06, -4, 1.4, 1.), ('drive', o(4) + .1, -13, 1.3, 1.2), ('hit', o(4), -6, 1.4, 1.)]}[OPEN]()
SF += [('rain', 0, -24, 19.9, 1.), ('rain', 19.4, -24, 9.4, 1.)]
SF += [('clunk', max(0, s0['do'] - .06 + .15 * i), -9 - i, .9, .9 + .08 * i) for i in range(4)] + [('wash', s0['bay'] - .1, -10, 1.0, 1.), ('riser', s0['stamp'] - .5, -16, .6, 1.3), ('stamp', w(8) + .02, -4, .8, .8), ('hit', w(8) + .02, -9, 1.2, 1.1), ('chime', w(11), -18, 1., 1.1)]
SF += [('stamp', w(18) + .1, -6, .7, .9), ('hit', w(19) - .02, -6, 1.5, 1.), ('chime', w(19), -14, 1.3, 1.), ('neon', s0['tue'], -14, 1.2, .9), ('neon', w(22) - .04, -7, .7, 1.1), ('clunk', w(23) - .02, -5, 1., 1.), ('hit', w(23) - .02, -9, 1.1, 1.1), ('neon', s0['weeks'] + .6, -16, .5, .8)]
SF += [('buzz', w(29) + .02, -9, .5, 1.), ('chime', w(29) + .05, -13, 1.3, 1.1), ('clunk', w(33), -10, .8, 1.2), ('arrive', s0['friend'] - .1, -12, 1.3, 1.1), ('clunk', w(36), -8, .8, 1.), ('stamp', w(38) + .07, -5, .6, .9), ('stamp', w(40) + .07, -4, .8, .8)]
SF += [('clunk', s0['bday'] + .12 + .09 * i, -11, .7, 1. + .08 * i) for i in range(4)] + [('riser', s0['wax'] - .1, -13, 1.6, .9), ('hit', w(49) - .02, -8, 1.4, 1.1), ('chime', w(49), -14, 1.2, 1.2), ('drive', s0['once'] - .05, -10, 2., 1.), ('clunk', w(55), -7, 1., .8)]
SF += [('splash', w(57) + .05, -13, .5, 1.2), ('clunk', w(57) + .08, -8, .5, 1.), ('clunk', w(59) - .02, -7, .5, 1.1), ('clunk', w(60), -5, .8, .9), ('hit', w(60), -8, 1.2, 1.), ('hit', TB - .1, -5, 2.4, .9), ('chime', TB, -15, 1.3, 1.)]
SF = [(n, t, v - (4 if n == 'rain' else 7), *r) for n, t, v, *r in SF]                       # the voice stays on top
C = dict(cta='', pill=((255, 190, 92, 255), (14, 16, 30)), words=WD, ink={None: (WH, AM)}, shade={}, hits=[(w(8) + .07, .9), (w(18) + .12, .5), (w(19), .9), (w(23) - .02, .8), (w(38) + .09, .5), (w(40) + .09, .6), (w(49), .6), (w(57) + .08, .5), (w(59) - .02, .5), (w(60), .7), (TB, .7)],
    tag=(("We'll design", "We'll"), ('your card.', 'your')), last='design', up=36, music=[(0, 0., 0)], sfx=SF, voice=f'audio/line-{OPEN}.wav', cover=dict(y=315, size=116, lines=[('If I opened', WH), ('a car wash', AM)]))
if __name__ == '__main__': reel.main(C)
