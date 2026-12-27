# Words, end card and sound for the street film -> out/film.mp4
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H); sys.path[:0] = [H, os.path.join(H, '..', 'toykit')]
import reel; from reel import ph, INK, WHITE, LOGO, s0; from cut import *
CRE, YEL, V = (255, 246, 226), (255, 206, 84), ((24, 20, 78), .5)
W = [
 ph('pass_by', 150, 122, 'Every@Every evening,@evening,', end=at('they') - .05), ph('pass_by', 150, 122, 'they@they walk@walk', '*right@right *past@past you.@you.'),
 ph('heads', 150, 140, 'Heads@Heads *down.@down.', end=at('Eyes') - .05), ph('heads', 150, 122, 'Eyes@Eyes on@on', 'their@their *phones.@phones.'),
 ph('signs', 130, 112, 'So@So stop@stop', '*shouting@shouting', end=at('from') - .05), ph('signs', 130, 116, 'from@from', 'the@the window.@window.', end=at('Be') - .05), ph('signs', 130, 128, 'Be@Be on@on', 'the@the *phone.@phone.'),
 ph('near', 130, 116, 'They@They come@come near@near', 'your@your café...@café...'),
 ph('lights', 130, 122, 'and@and their@their card@card', '*lights@lights *up.@up.', end=at('Two') - .05), ph('lights', 130, 122, '*Two@Two *stamps@stamps to@to go@go,', 'for@for a@a free@free coffee.@coffee.'),
 ph('turn', 130, 146, 'One@One *stops.@stops.', end=at('One', at('stops.')) - .05), ph('turn', 130, 132, 'One@One *turns@turns', '*around.@around.'),
 ph('busy', 130, 116, 'And@And suddenly,@suddenly,', end=at("it's") - .05), ph('busy', 130, 116, "it's@it's the@the *busiest@busiest", '*door@door on@on the@the street.@street.')]
W[0][3][0][0] = ('Every', -.2, False)                                         # there from the first frame
TD = at('Be') - .12; L = at('lights') - .04; ST, TU, SU = at('stops.') + .05, at('turns') + .02, at('suddenly,')
SF = [('cup', TD + .07 * k + .5, lv, .4, p) for k, lv, p in ((0, -15, .8), (1, -17, 1.), (2, -14, .7), (3, -16, .9), (5, -13, .65), (6, -17, 1.1))] + [('page', TD + .1, -17, .5, 1), ('page', TD + .35, -19, .5, 1.2), ('signal', s0['near'] + .1, -20, 1.4, 1), ('buzz', L, -12, .55, 1), ('chime', L + .05, -14, 1.6, 1.1), ('chime', ST, -21, 1., 1.3), ('whoosh', TU - .05, -20, .4, 1.4), ('whoosh', SU - .2, -20, .6, 1)]
SF += [('bell', SU + .25 + d, lv, 1., p) for d, lv, p in ((0, -17, 1), (.6, -20, 1.12), (1.1, -19, 1.05), (1.7, -21, 1.2))] + [('cup', SU + .5 + .33 * i, -18, .5, 1 + .07 * (i % 4)) for i in range(7)] + [('whoosh', LOGO - .1, -19, .5, 1.3), ('stamp', LOGO + .3, -8, 1.3, .8), ('bell', at('back.') + .3, -20, 1.8, 1)]
C = dict(words=W, ink={None: (CRE, YEL)}, shade={k: V for k in ('heads', 'signs', 'near', 'lights', 'turn', 'busy', 'pass_by')} | {'near': (V[0], .86, 900), 'turn': (V[0], .8, 900)}, hits=[(L, .4), (LOGO + .3, .7)], small=[('lights', 502, 38, 'Nearby reminder, on iPhone', at('Two'))],
 tag=(('Loyalty cards', 'Loyalty'), ('that bring them back', 'that')), last='back.', music=[(0, 0., 5), (s0['near'] - .05, 9.95, 0), (s0['end'], s0['end'] + 5.4545, 0)], sfx=SF, cover=dict(y=150, size=122, shade=V, lines=(('They walk', CRE), ('right past you.', YEL))))
if __name__ == '__main__': reel.main(C)
