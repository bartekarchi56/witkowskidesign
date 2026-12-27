# Words, end card and sound -> out/film.mp4
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H); sys.path[:0] = [H, os.path.join(H, '..', 'toykit')]
import reel; from reel import ph, INK, LOGO, s0; from cut import *
BLU = (43, 47, 255); Y = 272
W = [
 ph('power', Y, 122, 'Your@Your best@best customer@customer', 'has@has a@a *superpower.@superpower.', end=at('Friends.') - .05), ph('power', Y, 160, '*Friends.@Friends.'),
 ph('share', Y, 132, 'She@She shares@shares', 'her@her *card.@card.', end=at('And') - .05), ph('share', Y, 132, 'And@And now,@now,', 'there@there are@are *two.@two.'),
 ph('stamp', Y, 132, 'His@His first@first *visit?@visit?', end=at('He') - .05), ph('stamp', Y, 122, 'He@He gets@gets an@an', '*extra@extra *stamp.@stamp.', end=at('And', at('stamp.')) - .05), ph('stamp', Y, 132, 'And@And so@so', 'does@does *she.@she.'),
 ph('win', Y, 140, 'Bring@Bring a@a friend.@friend.', end=at('Both') - .05), ph('win', Y, 160, '*Both@Both *win.@win.'),
 ph('chain', Y, 122, 'Then@Then he@he brings@brings', 'a@a *friend.@friend.', end=at('And', at('Then')) - .05), ph('chain', Y, 122, 'And@And she@she brings@brings', 'a@a *friend.@friend.', end=at('And', at('she', at('Then'))) - .05), ph('chain', Y, 132, 'And@And they@they', 'bring...@bring...', end=at('oh.') - .05), ph('chain', Y, 190, '*oh.@oh.'),
 ph('chairs', Y, 122, 'You@You will@will need@need', '*more@more *chairs.@chairs.')]
W[0][3][0][0] = ('Your', -.2, False)                                           # there from the first frame
FR, T2, H1, H2, H3, BO, WI = at('Friends.') - .05, at('two.') - .06, at('visit?') + .05, at('stamp.') + .05, at('she.') + .05, at('Both') - .04, at('win.') + .02; F1 = at('friend.', at('Then')) - .05; F2 = at('friend.', F1 + .4) - .05; BR, OH = at('bring...') - .06, at('oh.') - .12
SF = [('cape', .1, -14, .6, 1), ('dryer', .0, -26, 3., .8), ('cape', at('superpower.'), -14, .6, .9)] + [('whoosh', FR + .06 * i, -19, .35, 1.2 + .1 * i) for i in range(5)] + [('bell', FR + .1, -18, 1., 1.1), ('page', at('shares') - .05, -15, .5, 1), ('page', T2 - .1, -12, .5, .8), ('whoosh', T2 - .1, -16, .4, 1.1), ('chime', T2 + .05, -17, 1.2, 1.2)]
SF += [('stamp', h, -5, 1., p) for h, p in ((H1, .8), (H2, .85), (H3, .9))] + [('chime', H2 + .1, -19, 1., 1.2), ('chime', H3 + .1, -18, 1., 1.35), ('whoosh', BO, -20, .3, 1.5), ('whoosh', BO + .1, -20, .3, 1.7), ('eraser', WI, -40, .1, 1), ('cape', WI - .03, -9, .4, 1.3), ('bell', WI + .05, -15, 1.3, 1.)]
SF += [('whoosh', F1, -17, .35, 1.3), ('whoosh', F2, -17, .35, 1.45)] + [('whoosh', BR + .07 * i, -19, .3, 1.5 + .06 * i) for i in range(5)] + [('whoosh', OH + .05 * i, -17, .4, .9 + .05 * i) for i in range(12)] + [('hangers', s0['chairs'], -14, 1.6, .9), ('cup', at('need'), -19, .4, .7), ('cup', at('chairs.'), -18, .4, .6), ('stamp', LOGO, -9, 1.2, .8), ('bell', at('sharing.') + .3, -20, 1.6, 1)]
C = dict(words=W, ink={None: (INK, BLU)}, shade={}, hits=[(H1, .5), (H2, .5), (H3, .5), (WI, .5), (LOGO + .02, .5)], tag=(('Loyalty cards', 'Loyalty'), ('worth sharing', 'worth')), last='worth', music=[(0, 0., 4)], sfx=SF)
if __name__ == '__main__': reel.main(C)
