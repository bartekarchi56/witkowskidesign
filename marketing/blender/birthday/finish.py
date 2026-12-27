# Words, end card and sound -> out/film.mp4
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H); sys.path[:0] = [H, os.path.join(H, '..', 'toykit')]
import reel; from reel import ph, INK, LOGO, s0; from cut import *
BLU = (43, 47, 255); Y = 272
W = [
 ph('know', Y, 128, 'You@You know@know', 'their@their *coffee.@coffee.', end=at('But') - .05), ph('know', Y, 116, 'But@But do@do you@you know@know', 'their@their *birthday?@birthday?'),
 ph('does', Y, 122, 'Their@Their *card@card *does.@does.'),
 ph('alarm', Y, 122, 'One@One morning,@morning,', end=at('the', at('morning,')) - .05), ph('alarm', Y, 128, 'the@the *alarm@alarm', '*goes@goes *off...@off...', end=at('and') - .03), ph('alarm', Y, 116, 'and@and the@the whole@whole crew@crew', 'gets@gets *to@to *work.@work.'),
 ph('cakes', Y, 140, 'A@A cake.@cake.', end=at('A', at('cake.')) - .05), ph('cakes', Y, 150, 'A@A *very@very', '*big@big cake.@cake.'),
 ph('light', Y, 136, 'One@One candle.@candle.', end=at('Careful...') - .05), ph('light', Y, 150, '*Careful...@Careful...'),
 ph('note', Y, 132, 'And@And one@one', '*little@little *note.@note.'),
 ph('phone', Y, 128, 'Happy@Happy birthday,@birthday,', '*Giulia!@Giulia!', end=at('Your') - .04), ph('phone', Y, 128, 'Your@Your coffee@coffee', '*is@is *on@on *us.@us.'),
 ph('party', Y, 122, 'And@And nobody@nobody', '*celebrates@celebrates *alone.@alone.')]
W[0][3][0][0] = ('You', -.2, False)                                            # there from the first frame
OFF, GO, B1, B2 = at('off...') - .04, at('gets') - .1, at('big') + .04, at('cake.', at('big')) + .04; IG, UP = at('candle.') + .42, at('Careful...') + .16; TH, GI, AL = at('note.', 15) - .02, at('Giulia!'), at('alone.') - .04
SF = [('cup', at('know') + .5, -13, .5, 1), ('whoosh', at('birthday?') - .1, -19, .4, 1.5), ('whoosh', s0['does'] + .15, -21, .4, 1.6), ('clock', s0['alarm'], -17, 1.5, 1)] + [('bell', OFF + .11 * i, -13 - .35 * i, .3, 1.35 + .1 * (i % 2)) for i in range(12)] + [('whoosh', GO + .12 * i, -19, .4, 1.2 + .15 * i) for i in range(3)]
SF += [('cup', at('cake.') - .3, -20, .4, 1.7), ('stamp', B1, -6, 1.2, .55), ('stamp', B2, -7, 1.2, .68), ('cup', B2 + .1, -17, .5, .8), ('steam', IG - .05, -19, .35, 1.7), ('whoosh', UP, -12, .7, .7), ('whoosh', TH, -13, .5, 1.1), ('page', TH, -15, .5, 1), ('whoosh', s0['phone'], -17, .5, .8), ('buzz', s0['phone'] + .28, -13, .5, 1), ('chime', s0['phone'] + .3, -14, 1.5, 1.1), ('bell', GI, -17, 1.2, 1.1)]
SF += [('whoosh', at(w) + d, -20, .35, p) for w, d, p in (('nobody', 0, 1.3), ('nobody', .2, 1.5), ('celebrates', 0, 1.4), ('celebrates', .2, 1.6))] + [('bell', AL, -14, 1.5, 1.), ('chime', AL + .05, -16, 1.5, 1.3), ('stamp', LOGO, -9, 1.2, .8), ('bell', at('birthday.', 26) + .3, -20, 1.6, 1)]
C = dict(words=W, ink={None: (INK, BLU)}, shade={}, hits=[(B1, .9), (B2, 1.), (LOGO + .02, .5)], tag=(('The loyalty card that', 'The'), ('never forgets a birthday', 'never')), last='forgets', music=[(0, 0., 4), (s0['end'], s0['end'] + 4., 0)], sfx=SF)
if __name__ == '__main__': reel.main(C)
