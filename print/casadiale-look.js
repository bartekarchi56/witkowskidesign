// Casa di Ale, "итальянская кофейня": a Russian card (lang 'ru'), 8 stamps for a free coffee.
// Their own logo from the owner's message: the name and the tagline at the top, the chef in a circle
// as the stamp and, very faint, behind the stamps. Their brown and cream, two colour versions.
// Artwork in print/kit-casadiale/art/. Used by print/example-cards.html.
//   CASADIALE_LOOK.cream, CASADIALE_LOOK.brown: the two cards, for UI.renderPass
(function () {
  const A = 'kit-casadiale/art/';
  const BASE = { id: 'casadiale', business: 'Casa di Ale', title: 'Карта Casa di Ale', reward: 'бесплатный кофе',
    titleEn: 'Casa di Ale card', rewardEn: 'a free coffee', stampsNeeded: 8, lang: 'ru', type: 'caffe', style: 'minimal' };
  window.CASADIALE_LOOK = {
    cream: { ...BASE, color: '#F0E5D4', ink: '#42291B', strip: '#F0E5D4', stripImage: A + 'strip-cream.png', logo: A + 'word-brown.png', iconLogo: A + 'stamp-badge.png', stampImage: A + 'stamp-badge.png' },
    brown: { ...BASE, color: '#36211A', ink: '#F3E9DA', strip: '#362116', stripImage: A + 'strip-brown.png', logo: A + 'word-cream.png', iconLogo: A + 'stamp-badge.png', stampImage: A + 'stamp-badge.png' }
  };
})();
