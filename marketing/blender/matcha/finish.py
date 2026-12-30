# Words, end card and sound -> out/film.mp4
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H); sys.path[:0] = [H, os.path.join(H, '..', 'toykit')]
import reel; from reel import ph, LOGO, s0; from cut import *
DK, GR, CRM, LIM = (32, 44, 26), (76, 122, 44), (252, 247, 230), (206, 232, 128); Y = 272; S1 = at('First', at('matcha?'))
if IT: ph = lambda shot, *a, **k: (shot, 0, 0, [[('', 0, False)]], 0)                # the English words below are not for this film
W = [
 ph('swirl', Y, 118, 'If@If I@I were@were a@a', '*matcha@matcha *café,@café,'),
 ph('new', Y, 122, 'every@every *new@new', '*customer@customer', end=at('would') - .05), ph('new', Y, 116, 'would@would become@become', 'my@my *regular.@regular.'),
 ph('sift', Y, 140, "Here's@Here's *how.@how."),
 ph('scan', Y, 136, 'They@They scan@scan', '*one@one *code,@code,'),
 ph('phone', Y, 120, 'and@and my@my card@card', 'is@is *in@in *their@their *phone.@phone.', end=at('No') - .05), ph('phone', Y, 150, '*No@No *app.@app.'),
 ph('pour', Y, 128, 'First@First *matcha?@matcha?'),
 ph('stamp', Y, 132, 'First@First *stamp,@stamp,', 'right@right away.@away.'),
 ph('slow', Y, 124, 'On@On *slow@slow', '*afternoons,@afternoons,', end=at('every', at('afternoons,')) - .05), ph('slow', Y, 124, 'every@every matcha@matcha', '*counts@counts *twice.@twice.'),
 ph('friend', Y, 128, 'They@They bring@bring', 'a@a *friend?@friend?', end=at('A', at('friend?')) - .05), ph('friend', Y, 124, 'A@A stamp@stamp', '*for@for *both.@both'),
 ph('bday', Y, 124, "It's@It's their@their", '*birthday?@birthday?', end=at('The', at('birthday?')) - .05), ph('bday', Y, 128, 'The@The matcha@matcha', '*is@is *on@on *me.@me.'),
 ph('quiet', Y, 118, "Don't@don't see@see them@them", '*for@for *three@three *weeks?@weeks,'),
 ph('hello', Y, 122, 'Their@their card@card', '*says@says *hello.@hello.', end=at('Just') - .05), ph('hello', Y, 122, 'Just@Just *two@two', '*stamps@stamps to@to go.@go.'),
 ph('back', Y, 128, 'So@So they@they', '*come@come *back.@back.'),
 ph('full', Y, 128, 'Eight@Eight stamps@stamps', 'later,@later,', end=at('one', s0['full']) - .05), ph('full', Y, 128, 'one@one', '*free@free *matcha.@matcha.'),
 ph('again', Y, 122, 'And@And the@the card@card', '*starts@starts *again.@again.'),
 ph('regular', Y, 118, "That's@That's how@how *new@new", 'becomes@becomes *regular.@regular.')]
W[0][3][0][0] = ('If', -.2, False)                                             # there from the first frame
R_ = lambda n, w, d=0.: rel(n, w) + s0[n] + d
RG, BP, CI, NA, ST, EV, C1, C2 = R_('new', 'regular.', -.04), at('code,') + .22, at('card', s0['phone']) + .12, at('No') - .02, S1 and at('stamp,') + .1, at('every', s0['slow']) + .05, at('counts') + .05, at('twice.') + .02
FR, F1, F2, IG, ME, NT, HI, BK = at('friend?') - .22, at('stamp', s0['friend']) - .1, at('both') - .02, at('birthday?') + .02, at('me.') - .04, at('says') - .06, at('hello.') - .02, at('back.', s0['back']) - .06; H1, H2, DR, SP, AG, RR = at('Eight') + .05, at('later,') + .02, at('matcha.', s0['full']) - .02, at('card', s0['again']) - .05, at('again.') - .02, at('regular.', s0['regular']) - .04
SF = [('whisk', 0, -19, 2.05, 1.), ('whoosh', 0, -22, .6, .9)] + [('whoosh', at(w) - .12, -20, .35, p) for w, p in (('every', 1.1), ('new', 1.25), ('customer', 1.4), ('become', 1.55))] + [('chime', RG, -16, 1.4, 1.2), ('cup', RG, -15, .5, 1.6), ('whisk', s0['sift'], -13, 2.4, 1.25)]
SF += [('whoosh', s0['scan'], -17, .5, 1.1), ('signal', BP, -14, .4, 1.3), ('whoosh', CI - .3, -18, .4, 1.4), ('bell', CI + .42, -17, 1.1, 1.3), ('whoosh', NA - .05, -12, .5, 1.), ('stamp', NA, -14, .5, 1.5), ('pour', s0['pour'], -9, 1.45, 1.), ('whoosh', ST - .34, -16, .4, 1.3), ('stamp', ST, -5, 1., .85), ('bell', ST + .05, -15, 1.2, 1.2)]
SF += [('clock', s0['slow'], -17, 1.5, .9), ('cup', EV, -9, .7, .75), ('stamp', C1, -9, .7, 1.05), ('stamp', C2, -7, .8, 1.2), ('chime', C2 + .1, -16, 1.4, 1.2), ('whoosh', FR - .1, -15, .5, 1.1), ('stamp', F1, -12, .6, 1.2), ('stamp', F2, -8, .8, 1.), ('bell', F2 + .03, -15, 1.2, 1.25), ('cup', F2, -14, .6, 1.7)]
SF += [('whoosh', IG - .08, -21, .35, 1.7), ('bell', IG + .1, -20, 1.2, 1.4), ('whoosh', at('matcha', s0['bday']) - .1, -18, .7, .8), ('cup', ME, -11, .6, .9), ('chime', ME, -15, 1.5, 1.1)] + [('page', s0['quiet'] + .2 + .24 * k, -16 - .4 * k, .3, 1 + .04 * k) for k in range(8)] + [('buzz', NT, -12, .5, 1.), ('chime', NT + .03, -14, 1.5, 1.1), ('whoosh', HI, -20, .35, 1.7)]
SF += [('whoosh', s0['back'] + .1, -17, .5, 1.), ('bell', BK, -13, 1.4, 1.1), ('chime', BK + .05, -17, 1.4, 1.3), ('stamp', H1, -9, .7, 1.05), ('stamp', H2, -8, .7, 1.15), ('bell', H2 + .3, -17, 1.1, 1.3), ('whoosh', DR - .4, -15, .5, .8), ('stamp', DR, -7, 1., .6), ('cup', DR + .02, -8, .8, .7), ('chime', DR + .1, -14, 1.6, 1.2), ('whoosh', SP, -13, .8, 1.), ('stamp', AG, -8, .7, 1.1), ('bell', AG + .04, -17, 1., 1.3)]
SF += [('cup', RR + .06 * k, -14, .5, 1.5 + .16 * k) for k in range(4)] + [('chime', RR + .05, -15, 1.4, 1.25), ('stamp', LOGO, -10, 1.2, .8), ('whisk', s0['end'] + .4, -24, 3.2, 1.), ('bell', at('them', s0['end']) + .5, -20, 1.4, 1)]
PAP, NIG = (250, 246, 228), (14, 32, 26); NN = ('bday', 'quiet', 'hello', 'end')
C = dict(words=W, ink={None: (DK, GR), **{k: (CRM, LIM) for k in NN}}, shade={**{k: (PAP, .8, 860) for k in CUT if k not in NN}, **{k: (NIG, .62, 860) for k in NN}, 'bday': ((52, 18, 40), .6, 860), 'end': (NIG, .62, 1180)}, hits=[(RG, .5), (NA, .3), (ST, .9), (EV, .4), (C1, .4), (C2, .6), (F2, .6), (ME, .5), (BK, .6), (H1, .3), (H2, .4), (DR, .9), (AG, .5), (LOGO + .02, .5)], tag=(('The loyalty card that', 'The'), ('brings them back', 'brings')), last='them', up=36, music=[(0, 0., 4), (s0['end'], 55.4, 3)], sfx=SF)
if IT:                                                                         # Italian words: the words follow audio/words-it.json one by one, * = green
    import json; Q = iter(json.load(open('audio/words-it.json')))
    def pi(shot, size, *lines, end=None):
        out = []
        for l in lines:
            row = []
            for w in l.split(): k, t = next(Q); assert k == w.lstrip('*'), (k, w); row.append((k, max(t, s0[shot] - .02), w[0] == '*'))
            out.append(row)
        return (shot, Y, size, out, end)
    iw = lambda w, n=0: [t for k, t in json.load(open('audio/words-it.json')) if k == w][n]
    C['words'] = [pi('swirl', 118, 'Se fossi un', '*matcha *café,'),
        pi('new', 122, 'ogni *nuovo', '*cliente', end=iw('diventerebbe') - .05), pi('new', 112, 'diventerebbe', '*abituale.'),
        pi('sift', 140, 'Ecco *come.'), pi('scan', 128, 'Inquadrano', '*un *codice,'),
        pi('phone', 120, 'e la mia carta', 'è *nel *loro *telefono.', end=iw('Niente') - .05), pi('phone', 150, '*Niente *app.'),
        pi('pour', 128, 'Primo *matcha?'), pi('stamp', 132, 'Primo *timbro,', 'subito.'),
        pi('slow', 124, 'Nei *pomeriggi', '*lenti,', end=iw('ogni', 1) - .05), pi('slow', 124, 'ogni matcha', '*vale *doppio.'),
        pi('friend', 128, 'Portano', 'un *amico?', end=iw('Un') - .05), pi('friend', 124, 'Un timbro', '*a *tutti *e *due.'),
        pi('bday', 118, 'È il loro', '*compleanno?', end=iw('Il') - .05), pi('bday', 128, 'Il matcha', '*lo *offro *io.'),
        pi('quiet', 112, 'E se non li vedo', '*da *tre *settimane,'),
        pi('hello', 122, 'la loro carta', '*li *saluta.', end=iw('Mancano') - .05), pi('hello', 122, 'Mancano solo', '*due *timbri.'),
        pi('back', 132, 'Così', '*tornano.'), pi('full', 128, 'Otto timbri', 'dopo,', end=iw('un', 3) - .05), pi('full', 128, 'un matcha', '*gratis.'),
        pi('again', 122, 'E la carta', '*ricomincia.'), pi('regular', 118, 'Così il *nuovo', 'diventa *abituale.')]
    C['words'][0][3][0][0] = ('Se', -.2, False)
    C.update(voice='audio/voice-it.mp3', free='30 giorni gratis', cta='Commenta TIMBRO', tag=(('La carta fedeltà', 'The'), ('che li fa tornare', 'brings')))
if __name__ == '__main__': reel.main(C)
