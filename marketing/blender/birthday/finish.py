# Words, end card and sound -> out/film.mp4
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H); sys.path[:0] = [H, os.path.join(H, '..', 'toykit')]
import reel; from reel import ph, INK, LOGO, s0; from cut import *
BLU = (43, 47, 255); Y = 272
W = [
 ph('know', Y, 114, 'You@You know@know', 'their@their *coffee.@coffee.', end=at('But') - .05), ph('know', Y, 116, 'But@But do@do you@you know@know', 'their@their *birthday?@birthday?'),
 ph('does', Y, 122, 'Their@Their *card@card *does.@does.'),
 ph('sleep', Y, 122, 'One@One morning,@morning,', end=at('the', at('morning,')) - .05), ph('sleep', Y, 128, 'the@the *alarm@alarm', '*goes@goes *off...@off...'), ph('work', Y, 116, 'and@and the@the whole@whole crew@crew', 'gets@gets *to@to *work.@work.'),
 ph('cakes', Y, 140, 'A@A cake.@cake.', end=at('A', at('cake.')) - .05), ph('cakes', Y, 126, 'A@A *very@very', '*big@big cake.@cake.'),
 ph('light', Y, 136, 'One@One candle.@candle.', end=at('Careful...') - .05), ph('light', Y, 150, '*Careful...@Careful...'),
 ph('note', Y, 132, 'And@And one@one', '*little@little *note.@note.'),
 ph('phone', Y, 128, 'Happy@Happy birthday,@birthday,', '*Giulia!@Giulia!', end=at('Your') - .04), ph('phone', Y, 128, 'Your@Your coffee@coffee', '*is@is *on@on *us.@us.'),
 ph('party', Y, 122, 'And@And nobody@nobody', '*celebrates@celebrates *alone.@alone.')]
W[0][3][0][0] = ('You', -.2, False)                                            # there from the first frame
RI, WK, B1, B2, B3 = at('off...') - .12, s0['work'], at('very') - .02, at('big') + .02, at('cake.', at('big')); IG, UP = at('candle.') + .1, at('Careful...') + .16; TH, PH, GI, AL = at('note.', 15) + .02, s0['phone'] + .3, at('Giulia!') - .04, at('alone.') - .04; PA = at('nobody') - .05
SF = [('page', .22, -21, .6, .7), ('cup', 1.0, -11, .6, .8), ('whoosh', s0['does'] + .1, -22, .4, 1.6), ('stamp', at('card') - .06, -13, .8, 1.2), ('whoosh', at('does.') - .1, -21, .4, 1.6), ('clock', s0['sleep'], -17, 1.6, 1)] + [('bell', RI + .1 * i, -13 - .3 * i, .3, 1.35 + .1 * (i % 2)) for i in range(9)] + [('whoosh', RI + .08 + .05 * i, -19, .4, 1.1 + .15 * i) for i in range(3)]
SF += [('washer', WK, -25, 2.2, 1.6), ('steam', WK + 1.0, -24, .5, 1.5), ('steam', WK + 1.6, -24, .5, 1.6), ('cup', s0['cakes'] + .05, -17, .4, 1.7), ('whoosh', B1 - .3, -16, .5, .8), ('stamp', B1, -6, 1.2, .5), ('stamp', B2, -7, 1.2, .62), ('stamp', B3, -8, 1.2, .75), ('chime', B3 + .1, -18, 1.4, 1.2), ('steam', IG - .05, -19, .35, 1.7), ('whoosh', UP, -11, .8, .7)]
SF += [('page', s0['note'], -17, .6, 1), ('whoosh', TH, -11, .7, 1.0), ('whoosh', s0['phone'], -13, .4, 1.4), ('buzz', PH, -12, .5, 1), ('chime', PH + .03, -13, 1.5, 1.1), ('bell', GI, -17, 1.2, 1.1)] + [('whoosh', at(w) + d, -20, .35, p) for w, d, p in (('nobody', 0, 1.3), ('nobody', .16, 1.5), ('celebrates', 0, 1.4), ('celebrates', .14, 1.6))] + [('steam', AL - .32, -20, .3, 1.4), ('bell', AL, -14, 1.5, 1.), ('chime', AL + .05, -16, 1.5, 1.3), ('stamp', LOGO, -9, 1.2, .8), ('bell', at('birthday.', 26) + .3, -20, 1.6, 1)]
CRM, YEL = (255, 246, 228), (255, 208, 92); DAY, NIG = (255, 226, 160), (38, 22, 92); NN = ('does', 'sleep', 'work', 'cakes', 'light', 'note', 'party', 'end')
C = dict(words=W, ink={None: (INK, BLU), **{k: (CRM, YEL) for k in NN + ('phone',)}}, shade={**{k: (NIG, .5, 820) for k in NN}, 'end': (NIG, .55, 1120), 'know': (DAY, .72, 760), 'phone': ((70, 16, 60), .62, 760)}, hits=[(B1, .8), (B2, .8), (B3, .9), (LOGO + .02, .5)], tag=(('The loyalty card that', 'The'), ('never forgets a birthday', 'never')), last='forgets', up=36, music=[(0, 0., 4), (s0['end'], s0['end'] + 4., 0)], sfx=SF)
if __name__ == '__main__': reel.main(C)
