# Words, end card and sound -> out/film.mp4
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H); sys.path[:0] = [H, os.path.join(H, '..', 'toykit')]
import reel; reel.SUF = '-' + os.environ['OPEN'] if os.environ.get('OPEN') else ''; from reel import ph, LOGO, s0; from cut import *
NV, BL, CRM, YEL = (20, 27, 60), (43, 63, 245), (255, 248, 232), (255, 213, 74); Y = 276; w = lambda i: WORDS[i + OFF][1]
FIRST = {
 '': lambda: [ph('open', Y, 132, 'If@If I@I opened@opened', 'a@a *car@car *wash...@wash...'),
  ph('once', Y, 130, 'no@no car@car would@would', 'ever@ever come@come', end=w(11) - .05), ph('once', Y, 168, '*just@just *once.@once.')],
 'drove': lambda: [ph('drove', Y, 130, 'Your@Your best@best', 'customer@customer', end=WORDS[3][1] - .05), ph('drove', Y, 130, 'just@just *drove@drove', 'to@to another@another', end=WORDS[7][1] - .05), ph('drove', Y, 168, '*car@car *wash.@wash.')],
 'paper': lambda: [ph('paper', Y, 130, 'Paper@Paper', 'loyalty@loyalty cards@cards', end=WORDS[3][1] - .05), ph('paper', Y, 130, "don't@don't *survive@survive", 'a@a *car@car *wash.@wash.')]}
W = FIRST[OPEN]() + [
 ph('stamp', Y, 140, 'Every@Every wash@wash', 'is@is a@a *stamp,@stamp,'),
 ph('phone', Y, 128, 'on@on a@a card@card that@that', 'lives@lives in@in', end=w(24) - .05), ph('phone', Y, 148, '*their@their *phone.@phone.'),
 ph('free', Y, 150, 'Tenth@Tenth wash?@wash?', end=w(28) - .05), ph('free', Y, 260, '*Free!@Free!'),
 ph('tue', Y, 140, 'Slow@Slow', 'Tuesday?@Tuesday?'),
 ph('double', Y, 146, '*Double@Double *stamps,@stamps,', 'from@from *2@two to@to *5.@five.'),
 ph('weeks', Y, 108, 'Three@Three weeks,@weeks,', 'and@and no@no visit?@visit?'),
 ph('writes', Y, 136, 'The@The card@card', '*writes@writes to@to them.@them.', end=w(47) - .05), ph('writes', Y, 150, '*Two@Two washes@washes', 'to@to go!@go!'),
 ph('friend', Y, 136, 'They@They bring@bring', 'a@a friend?@friend?', end=w(55) - .05), ph('friend', Y, 140, 'A@A stamp@stamp', '*for@for *both.@both.'),
 ph('bday', Y, 126, 'And@And on@on their@their', '*birthday...@birthday...', end=w(63) - .05), ph('bday', Y, 140, 'the@the wax@wax', '*is@is *on@on *me.@me.'),
 ph('onlyonce', Y, 128, 'Anyone@Anyone can@can', 'wash@wash a@a car@car once.@once.'),
 ph('week', Y, 130, "I'd@I'd wash@wash it@it", '*every@every *week.@week.'),
 ph('end', Y, 124, 'Comment@Comment', '*TIMBRO@Timbro.')]
W[0][3][0][0] = (W[0][3][0][0][0], -.2, False)                                             # there from the first frame
ST, CA, PH, TEN, FR, D1, CH, NT, TW, GO, FD, F1, F2, BD, WX, ME, ON, EV = w(17) - .1, w(20) - .25, w(22) - .1, w(27) - .05, w(28) - .02, w(32) - .1, w(36), w(44) - .05, w(47) - .02, w(50) - .05, w(54) - .1, w(56) - .02, w(58) - .02, w(62), w(64) - .05, w(67) - .04, w(73), w(77) - .02
w_ = lambda i: WORDS[i][1]
SF = {'': lambda: [('whoosh', 0, -13, .9, .8), ('washer', 0, -25, 1.8, 1.), ('pour', .1, -20, 1.4, 1.1), ('pop', w(4) - .04, -14, .3, .8), ('bell', w(5), -16, 1., 1.2), ('whoosh', s0['once'] - .08, -15, .5, 1.1), ('pop', w(11), -13, .3, 1.), ('pop', w(12), -11, .3, 1.25)],
 'drove': lambda: [('pop', .02, -14, .3, .8), ('stamp', .36, -14, .4, .7), ('washer', 0, -25, 1.4, 1.), ('stamp', .86, -15, .4, .8), ('whoosh', w_(3) - .1, -9, .9, .7), ('whoosh', w_(4), -11, .7, 1.1), ('bell', w_(8), -14, 1., 1.2), ('stamp', w_(8) + .42, -10, .4, .8)],
 'paper': lambda: [('page', 0, -12, .3, 1.), ('page', .42, -14, .3, 1.1), ('washer', .3, -22, 2.1, 1.), ('pour', w_(3) - .25, -13, 1.5, 1.), ('pop', w_(3) - .1, -12, .3, .8), ('pop', w_(3) + .1, -13, .3, 1.), ('whoosh', w_(4) - .1, -11, .8, .6), ('stamp', w_(4) + .5, -10, .6, .5)]}[OPEN]()
SF += [('whoosh', ST - .36, -12, .4, 1.3), ('stamp', ST, -3, 1., .8), ('pop', ST + .08, -13, .3, 1.5), ('bell', ST + .06, -16, 1.1, 1.2), ('whoosh', s0['phone'] - .05, -14, .5, 1.1), ('whoosh', CA, -17, .4, 1.5), ('chime', PH + .1, -14, 1., 1.2), ('stamp', w(25) - .05, -13, .5, 1.4)]
SF += [('whoosh', s0['free'] - .06, -16, .4, 1.2), ('stamp', TEN, -5, .7, 1.05), ('whoosh', FR - .3, -14, .5, .9), ('stamp', FR, -5, .8, .65), ('win', FR, -12, 1., 1.), ('cheer', FR + .05, -18, .8, 1.1), ('stamp', FR + .5, -12, .4, .6), ('whoosh', s0['tue'] - .05, -17, .8, .6), ('clock', s0['tue'] + .1, -14, 1.2, .8), ('cup', w(30), -14, .6, .55)]
SF += [('whoosh', s0['double'] - .05, -12, .5, 1.2), ('stamp', D1, -4, .5, 1.), ('stamp', D1 + .2, -3, .7, 1.15), ('chime', D1 + .25, -14, 1., 1.3)] + [('beep', w(34) + k * (CH - w(34)) / 3, -23, .12, 1 + .12 * k) for k in range(3)] + [('bell', CH + .05, -14, .8, 1.3)]
SF += [('page', s0['weeks'] + .15 + .13 * k, -14, .2, 1 + .02 * k) for k in range(9)] + [('stamp', w(41), -13, .6, .5), ('buzz', NT, -9, .5, 1.), ('chime', NT + .03, -12, 1.4, 1.1), ('beep', TW + .02, -18, .15, 1.5), ('stamp', TW + .3, -11, .5, .7), ('stamp', GO + .36, -8, .6, .8), ('bell', GO, -14, 1., 1.2)]
SF += [('whoosh', s0['friend'] - .05, -14, .6, 1.), ('whoosh', FD - .3, -12, .5, 1.1), ('stamp', FD + .1, -10, .5, .7), ('stamp', F1, -5, .6, 1.05), ('stamp', F2, -4, .8, .95), ('bell', F2 + .04, -14, 1., 1.3)] + [('pop', s0['bday'] + .1 * k, -15, .25, .9 + .12 * k) for k in range(4)] + [('pop', BD - .1, -9, .4, .8), ('bell', BD, -17, 1., 1.4)]
SF += [('eraser', WX, -14, .7, 1.1), ('chime', ME, -10, 1.3, 1.4), ('stamp', ME + .36, -8, .5, .65), ('win', ME + .02, -15, 1., 1.1), ('whoosh', s0['onlyonce'] - .05, -17, .7, .6), ('eraser', s0['onlyonce'] + .2, -17, 1.1, .8), ('cup', ON + .2, -14, .5, .6), ('whoosh', s0['week'] - .05, -12, .6, 1.15), ('win', EV, -11, 1.1, 1.05), ('cheer', EV, -18, 1., 1.1)]
SF += [('whoosh', s0['end'] - .05, -14, .6, .9), ('stamp', at('Timbro.') + .12, -5, .9, .8), ('chime', at('Timbro.') + .16, -13, 1.4, 1.2), ('pop', w(82), -15, .3, 1.), ('pop', w(84), -15, .3, 1.15), ('pop', w(83) + .3, -11, .3, 1.3), ('bell', w(83) + .55, -15, 1.2, 1.3)]
LT = ('free', 'writes', 'friend', 'bday', 'end')
C = dict(cta='', pill=((255, 207, 74, 255), NV), words=W, ink={None: (NV, BL), **{k: (CRM, YEL) for k in LT}, 'phone': (NV, BL), 'week': (NV, BL)}, shade={}, hits=[(ST, .9), (TEN, .5), (FR, .7), (D1, .4), (D1 + .2, .6), (GO + .36, .4), (F1 + .34, .4), (F2 + .34, .5), (ME + .36, .5), (EV, .5), (at('Timbro.') + .12, .6)],
    tag=(("We'll design", "we'll"), ('your card', 'your')), last='design', up=36, music=[(0, 0., 3)], sfx=SF, voice=f'audio/openings/line-{OPEN}.wav' if OPEN else 'audio/line.wav',
    cover=dict(y=315, size=116, lines=[('If I opened', (20, 27, 60)), ('a car wash', (43, 63, 245))]))
if __name__ == '__main__': reel.main(C)
