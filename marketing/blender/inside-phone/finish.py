# Words, end card and sound for the film inside the phone -> out/film.mp4
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H); sys.path[:0] = [H, os.path.join(H, '..', 'toykit')]
import reel; from reel import ph, INK, WHITE, LOGO, s0; from cut import *
BLUE, YEL, V = (36, 71, 224), (255, 214, 92), ((44, 22, 92), .62)
W = [
 ph('dive', 170, 122, 'What@What really@really', 'happens@happens,', 'when_you@when *scan?@scan?', end=73 / 24),
 ph('wake', 150, 116, 'Deep@Deep inside@inside', 'the@the phone...@phone...', end=at('the', at('phone...')) - .06), ph('wake', 150, 116, 'the@the *night@night *shift@shift', 'wakes@wakes up.@up.'),
 ph('build', 150, 122, 'They@They build@build', 'your@your *card.@card.', end=at('Your') - .05), ph('build', 170, 134, 'Your@Your *colours.@colours.', end=at('Your', at('colours.')) - .05), ph('build', 170, 140, 'Your@Your *logo.@logo.'),
 ph('stamp', 170, 134, 'Every@Every *coffee?@coffee?', end=at('One') - .05), ph('stamp', 150, 128, 'One@One very@very', '*big@big *stamp.@stamp.'),
 ph('count', 150, 118, 'And@And they@they count@count', 'every@every *single@single *one.@one.'),
 ph('note', 130, 118, 'Been@Been away@away', 'too@too long?@long?', end=at('They', s0['note']) - .05), ph('note', 130, 118, 'They@They send@send', 'a@a *little@little *note.@note.'),
 ph('free', 130, 118, 'And@And at@at', 'number@number eight...@eight...', end=at('free') - .05), ph('free', 130, 150, '*Free@free', '*coffee!@coffee!'),
 ph('outside', 230, 128, 'All@All you@you see@see,', 'is@is *this.@this.')]
W[0][3][0][0] = ('What', -.2, False)                                          # there from the first frame
BIG = at('stamp.') + .06; T = [at('they', s0['count']) - .06, at('count') + .05, at('every', s0['count']) + .05, at('single') + .02, at('one.') + .02, at('one.') + .36]; E = at('eight...') + .02; CUPT = at('free') + .3; J = at('little') - .05; R0 = at('They')
SF = [('whoosh', .02, -20, .5, 1.3), ('beep', at('scan?') + .02, -12, .5, 1), ('whoosh', at('scan?') + .28, -13, .8, .85), ('stamp', at('night'), -15, .5, 1.5), ('stamp', at('shift'), -14, .5, 1.6), ('stamp', at('wakes'), -13, .5, 1.7), ('ring', at('wakes') + .06, -17, .7, 1.2)] + [('cup', at('wakes') + .45 + .09 * i, -18, .3, 1 + .1 * i) for i in range(4)]
SF += [('page', R0 + .3 + .28 * i, -18, .4, .9 + .06 * i) for i in range(5)] + [('stamp', at('logo.') + .12, -9, .9, 1.1), ('chime', at('logo.') + .15, -19, 1.2, 1.2), ('whoosh', BIG - .5, -16, .5, 1.1), ('stamp', BIG, -4, 1.4, .7), ('cup', BIG + .4, -17, .4, .9)] + [('stamp', t, -9, .5, .95 + .08 * i) for i, t in enumerate(T)]
SF += [('whoosh', J - .5, -19, .4, 1.5), ('stamp', J, -9, .7, .85), ('whoosh', J + .05, -13, .7, 1.4), ('chime', J + .5, -19, .9, 1.4), ('stamp', E, -6, .9, .8), ('bell', E + .05, -13, 1.6, 1), ('whoosh', CUPT - .3, -17, .3, 1), ('cup', CUPT, -9, .9, .7), ('stamp', CUPT, -9, .8, .75), ('chime', CUPT + .1, -14, 1.4, 1.1), ('buzz', at('this.') + .2, -20, .4, 1.3), ('stamp', LOGO, -6, 1.4, .8), ('bell', at('inside.', s0['end']) + .3, -20, 1.8, 1)]
C = dict(words=W, ink={None: (WHITE, YEL), 'dive': (INK, BLUE), 'outside': (INK, BLUE), 'end': (INK, BLUE)}, shade={k: V for k in ('wake', 'build', 'stamp', 'count', 'note', 'free')}, hits=[(BIG, 1.2), (at('logo.') + .12, .5), (E, .8), (CUPT, 1.), (LOGO, 1.)],
 tag=(('Loyalty cards, with a', 'Loyalty'), ('whole team inside', 'whole')), last='inside.', music=[(0, 2., 0), (s0['end'], s0['end'] + 4., 0)], sfx=SF, cover=dict(y=150, size=118, shade=V, lines=(('What happens', WHITE), ('when you scan?', YEL))))
if __name__ == '__main__': reel.main(C)
