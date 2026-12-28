# Words, end card and sound -> out/film.mp4
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H); sys.path[:0] = [H, os.path.join(H, '..', 'toykit')]
import reel; from reel import ph, INK, LOGO, s0; from cut import *
BLU = (43, 47, 255); Y = 272
W = [
 ph('coffee', Y, 128, 'One@One *more@more', '*coffee.@coffee.', end=at('How') - .05), ph('coffee', Y, 126, 'How@How much@much', 'is@is it@it *worth?@worth?'),
 ph('till', Y, 140, "Let's@Let's", '*count.@count.'),
 ph('one', Y, 118, '*One@One regular@regular', 'comes@comes back,@back,', end=at('one', at('back,')) - .05), ph('one', Y, 118, 'one@one *more@more *time@time', 'this@this month.@month.', end=at('Four') - .05), ph('one', Y, 176, '*€4@Four'),
 ph('little', Y, 146, 'Not@Not *much.@much.'),
 ph('many', Y, 118, 'Now@Now make@make it@it', '*100@hundred *regulars.@regulars.'),
 ph('rain', Y, 176, '*€400@Four', end=at('Every') - .04), ph('rain', Y, 140, '*Every@Every', '*month@month!'),
 ph('year', Y, 134, 'And@And in@in a@a *year?@year?', end=at('Four', at('year?')) - .05), ph('year', Y, 176, '*€4,800@Four'),
 ph('why', Y, 112, 'But@But why@why would@would', 'they@they *come@come *back?@back?'),
 ph('near', Y, 112, 'The@the closer@closer', 'the@the *free@free *coffee,@coffee', end=at('the', at('gets...')) - .05), ph('near', Y, 112, 'the@the *faster@faster', 'people@people *return.@return.'),
 ph('price', Y, 128, 'And@And the@the card?@card?', end=at('Fifteen') - .05), ph('price', Y, 150, '*€15@Fifteen', 'a@a month@month.')]
W[0][3][0][0] = ('One', -.2, False)                                            # there from the first frame
EX = 'Example: €4 a coffee. Sales, before costs.'; SM = [('one', 271, 40, EX, at('Four')), ('rain', 610, 40, EX, 0), ('year', 500, 40, EX, at('Four', s0['year'])), ('near', 540, 40, 'Study in a real café: Kivetz et al., 2006', at('closer')), ('price', 610, 40, 'Start plan, 1 location', at('month.', s0['price']))]
C1 = [at('Four') + .04 + .16 * i for i in range(4)]; TK, RN, MO = at('count.') - .02, s0['rain'], at('month!') - .04; M0 = [at(w, s0['many']) - .06 for w in ('make', 'hundred', 'regulars.')]; YR = s0['year'] + .16; FL = s0['year'] + 1.705; NR = s0['near']; HT = [NR + .62, NR + 1.72, NR + 2.52, at('return.') - .02]; PL, PM = at('Fifteen') + .1, at('month.', s0['price']) - .08
SF = [('eraser', .02, -20, 1.0, .6), ('cup', 1.08, -11, .8, .75), ('whoosh', at('worth?') - .1, -16, .4, 1.3), ('bell', at('worth?'), -20, 1, 1.2), ('whoosh', TK - .5, -20, .4, 1.4), ('stamp', TK, -10, .6, 1.1), ('bell', TK + .03, -7, 1.6, 1.25), ('hangers', TK + .02, -16, .5, 1.5)]
SF += [('page', s0['one'] + .1, -22, .5, .8), ('whoosh', at('time') - .1, -18, .4, 1.4)] + [('cup', c, -9, .5, 2.0 + .12 * i) for i, c in enumerate(C1)] + [('signal', s0['little'] + .05, -20, .3, 1.), ('stamp', M0[0], -14, .5, .9), ('whoosh', M0[0], -17, .4, 1.1), ('whoosh', M0[1], -14, .5, .9), ('whoosh', M0[1] + .15, -16, .5, 1.1), ('bell', M0[2], -15, 1.2, 1.)]
SF += [('cup', RN + .14 + .062 * i, -15 + 2 * ((i * 7) % 3 - 1), .4, 1.8 + .13 * ((i * 5) % 7)) for i in range(32)] + [('whoosh', RN, -15, .8, .7), ('bell', RN + 1.36, -13, 1.2, 1.3), ('whoosh', MO - .1, -14, .4, 1.3), ('chime', MO, -15, 1.4, 1.2)]
SF += [('cup', YR + .135 * k, -13, .4, 1.45 + .085 * k) for k in range(12)] + [('stamp', FL, -8, .8, .9), ('chime', FL + .05, -13, 1.6, 1.2), ('clock', s0['why'] + .15, -18, 1.4, 1), ('buzz', at('why') - .02, -24, .3, 1.4)]
SF += [('stamp', h, -9, .8, 1. + .12 * i) for i, h in enumerate(HT)] + [('whoosh', h - .12, -18, .4, 1.1 + .15 * i) for i, h in enumerate(HT)] + [('chime', HT[3] + .06, -13, 1.6, 1.25), ('cup', HT[3] + .12, -13, .6, 1.)]
SF += [('cup', s0['price'] + max(.01, -.15 + .085 * i), -14, .3, 1.55 + .05 * i) for i in range(1, 14)] + [('cup', PL, -8, .6, 1.8), ('bell', PL + .12, -18, .8, 1.3), ('whoosh', PM - .1, -11, .8, .7), ('stamp', PM + .1, -9, 1., .7), ('stamp', LOGO, -9, 1.2, .8)] + [('cup', s0['end'] + .5 + .33 * k, -17, .4, 1.9 + .1 * (k % 3)) for k in range(7)] + [('bell', at('back.') + .3, -20, 1.6, 1)]
CRM, YEL = (255, 246, 228), (255, 208, 92); DAY, NIG = (255, 226, 160), (38, 22, 92); NN = ('till', 'little', 'many', 'rain', 'year', 'why', 'near', 'price', 'end')
C = dict(words=W, small=SM, ink={None: (INK, BLU), **{k: (CRM, YEL) for k in NN}}, shade={**{k: (NIG, .6, 860) for k in NN}, 'many': (NIG, .85, 900), 'rain': (NIG, .85, 1000), 'price': (NIG, .85, 1000), 'end': (NIG, .55, 1120), 'coffee': (DAY, .72, 760), 'one': (DAY, .78, 860)}, hits=[(TK, .5)] + [(c, .22) for c in C1] + [(MO, .6), (FL, .7), (HT[3], .6), (PM + .1, .8), (LOGO + .02, .5)], tag=(('The loyalty card that', 'The'), ('brings them back', 'brings')), last='them', up=36, music=[(0, 0., 4)], sfx=SF)
if __name__ == '__main__': reel.main(C)
