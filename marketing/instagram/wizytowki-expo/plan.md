# Reel: "I stopped handing out paper business cards" (trade fair, EN)

The Wallet business card reel, set at a trade fair and made like the Milan restaurant reel: a 3D clay
exhibition hall (Blender, Eevee), big white words with Timbro-blue chips, the real phone screens and the
two real cards (abit. and Timbro), the prices, a blue end card. 9:16, 1080 x 1920, 64 s.
Voice: ElevenLabs, Roger, the same take and timing as `marketing/animation/wizytowki.json`.

## Script and shots

| Time | Voice-over | Picture | On-screen text |
|---|---|---|---|
| 0.0-3.7 | I stopped handing out paper business cards at exhibitions. | 3D: down the aisle of a busy hall (BUSINESS EXPO banner, stands, visitors with badges) to the abit. / Timbro stand; a stack of paper cards on the desk | I STOPPED HANDING OUT / **PAPER** BUSINESS CARDS |
| 3.7-6.4 | This is what I hand out now. | 3D: Bartek sweeps the paper cards off the desk and holds up his phone; the phone fills the screen: his abit. card, a swipe to the Timbro card | THIS IS WHAT I / **HAND OUT NOW** |
| 6.4-9.0 | Someone scans the QR code on my card. | 3D: a visitor walks up and scans his phone | THEY **SCAN** THE QR / ON MY CARD |
| 9.0-12.5 | Five seconds later, my card is in their Wallet. | Phone: his page, "Add to Apple Wallet", the system sheet, the card slides into Wallet | **5 SECONDS** LATER / IT'S IN THEIR WALLET |
| 12.5-17.5 | Not mixed in with their credit cards. In its own group, with their tickets and passes. | Phone: Wallet, bank cards on top, the passes below with both business cards | NOT WITH THE **CREDIT CARDS** → WITH THE **PASSES** |
| 17.5-20.7 | It stays there. It doesn't end up in a drawer. | 3D: paper cards dropping into a full bin by the stand | IT **STAYS** THERE. / NOT IN A **DRAWER** |
| 20.7-23.2 | Tap the card, and it opens my page. | Phone: long press on the QR, "Open in Safari" | TAP THE CARD: / **MY PAGE** OPENS |
| 23.2-27.4 | Call me, email me, save my contact, or visit our website. | Phone: the page lights up phone, e-mail, Save contact, Visit Timbro | CALL. EMAIL. **SAVE CONTACT.** WEBSITE. |
| 27.4-32.6 | One tap. No app. No typing my number from a photo of a paper card. | Phone: the saved contact, then the Timbro website | ONE TAP. **NO APP.** → NO TYPING MY **NUMBER** |
| 32.6-39.5 | It's not just for me. Your whole team can have the same card, in the same design, each with their own name and number. | 3D: five people pop up at the stand, all holding up their phones | NOT JUST **FOR ME** → YOUR **WHOLE TEAM** / same design, own name and number |
| 39.5-44.6 | If someone changes their number or role, the card updates itself on every phone that already has it. | Three phones with the Timbro card: "Designer" becomes "Founder" on each, with a notice | CHANGE IT **ONCE** / EVERY PHONE **UPDATES** |
| 44.6-51.8 | And you pay once. No subscription, no monthly fee. You buy it, and you use it for as long as you want. | The hall blurred in navy: FROM €12 ONCE; Single €12, Team €59 (up to 10), Company €5 per person (11+); excl. VAT, within 24 h, changes free the first year then €3 each | PAY **ONCE**. NO SUBSCRIPTION. / USE IT AS LONG AS YOU **WANT** |
| 51.8-54.1 | A paper card gets lost in a drawer. | 3D: the bin again | A PAPER CARD / GETS **LOST** |
| 54.1-55.8 | A Wallet card gets kept. | Phone: the card in Wallet | A WALLET CARD / GETS **KEPT** |
| 55.8-64.0 | Your business card, in the phone. From twelve euros, once. Link in bio. | Blue end card: both cards, tilted | YOUR BUSINESS CARD, IN THE **PHONE** / FROM €12, ONCE. / LINK IN BIO |

## Making it

```
cd marketing/instagram/wizytowki-expo
xvfb-run -a blender -b --factory-startup -P blender/scene.py -- 0 1950   # 3D frames (about 630) → frames/
node screens.js                                                         # phone screens and card pictures
python3 compose.py                                                      # → reel-expo-en.mp4
```

# Version 2: "If I went to a trade fair tomorrow" (three reasons, like the Milan reel)

`compose_ideas.py` → `reel-expo-ideas-en.mp4`, 63 s. New voice (`voice-ideas-en.mp3`, timing in `ideas.json`);
the same 3D frames, phone screens and cards, retimed.

| Time | Voice-over | Picture | On-screen text |
|---|---|---|---|
| 0.0-4.4 | If I went to a trade fair tomorrow, I wouldn't print a single business card. | 3D: down the aisle to the abit. / Timbro stand | IF I WENT TO A **TRADE FAIR** TOMORROW → I WOULDN'T PRINT A SINGLE **BUSINESS CARD** |
| 4.4-6.8 | And people would still keep my number. | 3D: the paper cards swept off, phone up | AND PEOPLE WOULD STILL **KEEP MY NUMBER** |
| 6.8-9.6 | Three reasons. Here's the first. | 1 2 3 on navy | **3** REASONS |
| 9.6-19.9 | It can't get lost. Someone scans the QR code on my phone. Five seconds later, my card is in their Wallet, next to their boarding passes. | 1 · 3D: a visitor scans; phone: page, Add to Wallet, the card in Wallet, the passes | IT CAN'T GET **LOST** → THEY **SCAN** MY QR → **5 SECONDS** LATER → NEXT TO THEIR **BOARDING PASSES** |
| 19.9-25.7 | One tap to call me, email me or save my contact. No app. | Phone: the page, then the saved contact | CALL. EMAIL. **SAVE CONTACT.** → ONE TAP. **NO APP.** |
| 25.7-34.8 | Second: it never goes out of date. New number, new job title? I change it once, and the card updates on every phone that already has it. | 2 · The Timbro card; three phones, Designer → Founder | IT NEVER GOES **OUT OF DATE** → CHANGE IT **ONCE** / EVERY PHONE **UPDATES** (first year of changes included, then €3 each) |
| 34.8-40.3 | With paper, you print five hundred cards, your number changes, and three hundred go in the bin. | 3D: cards falling into the bin; panel counting to 300 | WITH **PAPER**? / 300 CARDS IN THE BIN |
| 40.3-47.6 | Third: the whole stand. Ten people on the stand, ten cards in the same design, each with their own name and number. | 3 · 3D: the team at the stand, phones up | THE WHOLE **STAND** → 10 PEOPLE, **10 CARDS** |
| 47.6-51.4 | Fifty-nine euros for the whole team. Once. | Panel: Team, up to 10 people, €59 once; Single €12, Company €5 per person (11+), excl. VAT, within 24 h | THE WHOLE TEAM / €59 ONCE |
| 51.4-55.6 | A paper card gets lost in a drawer. A Wallet card gets kept. | 3D: the bin; phone: the card in Wallet | A PAPER CARD GETS **LOST** → A WALLET CARD GETS **KEPT** |
| 55.6-63.0 | Comment TIMBRO, and we'll show you your card. From twelve euros, once. | Blue end card: COMMENT TIMBRO, both cards | COMMENT **TIMBRO** / We'll show you your card. / From €12, once. |
