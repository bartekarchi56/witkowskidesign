# Timbro on Instagram

Ready-to-post images and reels for the Timbro Instagram page, in Italian (`it/`) and English (`en/`), plus the profile picture and story highlight covers (`brand/`).

All of it is drawn by [`studio.html`](studio.html) with the same card the cafés' customers see, so it always matches the product. Rebuild after any change (copy, prices in `assets/js/config.js`):

```
FFMPEG=/path/to/ffmpeg node marketing/instagram/make.js          # everything
FFMPEG=/path/to/ffmpeg node marketing/instagram/make.js reel-how # one asset
```

The account posts in English: the `en/` images with the English caption (`schedule.json`: `"lang": "en"`, `"captions": ["en"]`). The Italian versions stay here if that ever changes.

## The files

| File | Format | What it is |
|---|---|---|
| `ad-hero.png` | Feed 4:5 | The ad: the card on an iPhone, four features, price and "30 days free" |
| `ad-hero-story.png` | Story 9:16 | The same ad for stories |
| `reel-ad-hero.mp4` | Reel 9:16, 7.5 s | The ad, animated: the phone turns in, stamps land, price and offer appear |
| `reel-showcase.mp4` | Reel 9:16, 17.4 s | 3D product video on a dark stage: the phone flies in, stamps land in close-up, the message lifts out of the screen, stamps burst at ten, three styles, results tiles |
| `stamps-sheet.png`, `stamps-inks.png` | 1:1, 4:5 | The eight standard stamps; in four inks (white on a dark strip) and on a light and a dark card |
| `post-intro.png` | Feed 4:5 | The card on the phone: what Timbro is |
| `post-paper-vs-phone.png` | Feed 4:5 | Paper card vs phone card |
| `carousel-mistakes-1…7.png` | Carousel 4:5 | 5 loyalty card mistakes |
| `carousel-tricks-1…5.png` | Carousel 4:5 | 3 tricks that bring customers back |
| `post-prices.png` | Feed 4:5 | Start, Plus, Pro and the 30 free days |
| `post-not-just-coffee.png` | Feed 4:5 | Gelato shop, cocktail bar, bakery, salon |
| `reel-stamps.mp4` | Reel 9:16, 12 s | Ten mornings, ten stamps, a free coffee |
| `reel-paper-to-phone.mp4` | Reel 9:16, 11.8 s | The paper card left at home, then the phone card |
| `reel-styles.mp4` | Reel 9:16, 11.5 s | Five card styles, each with its stamp, then the sixth stamp |
| `reel-results.mp4` | Reel 9:16, 11.5 s | What the café sees (example data) |
| `reel-how.mp4` | Reel 9:16, 13 s | How it works in 3 steps |
| `reel-not-just-coffee.mp4` | Reel 9:16, 11.8 s | Four other kinds of shops |
| `reel-3-kinds.mp4` | Reel 9:16, 37 s, voice | "Your café has 3 kinds of customers": isometric café, regulars, almost there, slipped away (EN only) |
| `post-wallet-live.png` | Feed 4:5 | The card updates itself: iPhone, lock-screen notification, 9/10 |
| `post-reminder.png` | Feed 4:5 | The automatic "we miss you" reminder on a lock screen, with the café's name |
| `post-apple-google.png` | Feed 4:5 | The same card in Apple Wallet and Google Wallet |
| `carousel-doubts-1…6.png` | Carousel 4:5 | 4 doubts before switching: app, reader, no Wallet, time to start |
| `post-chains.png` | Feed 4:5 | Chains: visits per location (example numbers) and the per-location price |
| `carousel-how-many-1…5.png` | Carousel 4:5 | How many stamps before the reward: 10 for a café, 8 for a bakery, 6 for a salon |
| `carousel-messages-1…6.png` | Carousel 4:5 | The 4 messages the card sends by itself, with the product's default texts |
| `carousel-launch-1…6.png` | Carousel 4:5 | The first week, day by day: the 7-day launch plan from the dashboard |
| `carousel-numbers-1…5.png` | Carousel 4:5 | 3 dashboard numbers to check every Monday (example numbers) |
| `carousel-styles-1…7.png` | Carousel 4:5 | The 5 card styles, each on the real card |
| `carousel-plans-1…5.png` | Carousel 4:5 | Start, Pro and Chains, one slide each, with what's included |
| `post-friend.png` | Feed 4:5 | New: Bring a friend (the invite message, the inviter's +1 and the friend's double first stamp) |
| `post-double.png` | Feed 4:5 | New: double-stamp hours to fill a quiet afternoon (visits by hour, example shape) |
| `post-birthday.png` | Feed 4:5 | New: the birthday gift and the Google review request, as lock-screen notices |
| `carousel-places-1…6`, `carousel-till-1…6`, `carousel-rewards-1…6`, `carousel-setup-1…6`, `carousel-customer-faq-1…6` | Carousel 4:5 | 7 kinds of place; 4 things to say at the till; rewards better than 10% off; set up in 10 minutes; what customers ask |
| `post-white-ink`, `post-poster-colors`, `post-pizzeria`, `post-beauty`, `post-stamper` | Feed 4:5 | White ink; the poster in the card's colours; the pizzeria and beauty salon cards; stamping in two seconds |
| `reel-friend`, `reel-double`, `reel-birthday`, `reel-review`, `reel-white-ink` | Reel 9:16, 10.6-11.6 s | The extras and white ink, each with the end card and music |
| `reel-three-cafes.mp4` | Reel 9:16, 15.4 s | One café, two, three: the price stays €29; one card for all three; a fourth is €9 more. Sounds on the picture (`hits`) |
| `reel-dominoes.mp4` | Reel 9:16, 12 s | 3D: a coffee nudges the first of eight dominoes; each fall adds a stamp on the phone, then the free coffee. Made in `marketing/blender/dominoes/` |
| `reel-three-oclock.mp4` | Reel 9:16, 33.6 s, English voice | 3D: a bar packed at 8 and empty at 3 turns grey, then double stamps and the reminder fill it again. Made in `marketing/blender/three-oclock/` |
| `reel-inside-phone.mp4` | Reel 9:16, 28.2 s, English voice | 3D: tiny workers inside the phone build the card, stamp it and send the reminder. Made in `marketing/blender/inside-phone/` |
| `reel-street.mp4` | Reel 9:16, 26.8 s, English voice | 3D: a street at dusk, everybody on their phone; one lock screen lights up by the café and the door gets busy. Made in `marketing/blender/street/` |
| `reel-crew-birthday.mp4` | Reel 9:16, 28 s, English voice | 3D: the blue and white crew bakes for Giulia and sends her one little note. Made in `marketing/blender/birthday/` |
| `reel-crew-friend.mp4` | Reel 9:16, 26.6 s, English voice | 3D: the best customer has a superpower, friends; both cards get a stamp and the café needs more chairs. Made in `marketing/blender/friend/` |
| `reel-crew-coins.mp4` | Reel 9:16, 31.4 s, English voice | 3D: what is one more coffee worth? An example: 100 regulars, one more €4 coffee a month, €4,800 of sales a year, next to a card at €15 a month. Made in `marketing/blender/coins/` |
| `reel-crew-matcha.mp4` | Reel 9:16, 50 s, English voice | 3D: "If I were a matcha café, every new customer would become my regular": the card, first stamp, double-stamp hours, bring a friend, birthday, the three-week reminder, the free matcha. Made in `marketing/blender/matcha/` |
| `it/reel-crew-matcha.mp4` | Reel 9:16, 50 s, Italian voice | The matcha reel in Italian: voice, words, card, QR stand, calendar and phone note. Same cut; `FILM_LANG=it` in `marketing/blender/matcha/` renders again only the eight scenes with text |
| `en/reel-car-wash.mp4` | Reel 9:16, 29 s, English, voice and words | "If I opened a car wash, no car would ever come just once": stamps, the card in the phone, the tenth wash free, double stamps, the message after three weeks, bring a friend, the birthday gift. Made in `marketing/blender/carwash/`, cover in `covers/` (mint) |
| `en/reel-night-wash.mp4`, `-drove.mp4`, `-paper.mp4` | The night car wash, 28 s, three openings | A real-looking car, rain and neon, no toys. "If I opened a car wash...", "Your best customer just drove to another car wash.", "Paper loyalty cards don't survive a car wash." For trial reels, see `STYLE.md` |
| `en/reel-every-day.mp4` | Reel 9:16, 26 s, English, voice and words | "This might be the simplest way to bring your regulars back every day": flat colour scenes, one idea each (coffee, stamp, paper in a drawer, card in the phone, nearby message on iPhone, free coffee, start again). Made in `marketing/regulars/` |
| `en/reel-in-this-town.mp4` | Reel 9:16, 23 s, English, voice and captions | The "In this town…" / "huss huss huss" trend (blocky people): nobody gets the free coffee because they lose the card, except the runner with the card in the phone; then everybody does, except the barista. Own characters, own voice and music, no Roblox material. Made in `marketing/town/` |
| `en/reel-crew-somewhere.mp4` | Reel 9:16, 14.6 s, English, no voice | 3D joke, the first of the short test reels: "I had a card somewhere…": a customer empties a whole wallet while the queue grows and night falls, finds the card, and it is the wrong café's. Café sounds, no request. Made in `marketing/blender/somewhere/` |
| `reel-*-cover.png` | 9:16 | Cover image for each reel |
| `covers/reel-*-cover.png` | 9:16 | The new covers, one style for all (see `STYLE.md`); `covers/grid.jpg` is the profile grid with them |
| `brand/profile.png` | 1:1 | Profile picture (the Timbro stamp) |
| `brand/highlight-*.png` | 9:16 | Highlight covers: how, prices, examples, faq, contact |

Every reel has music in the file (a synthesised lo-fi loop, nothing to license; `music.js`, run by `make.js`), because the bot can't add music from Instagram's library. When you post one by hand you can still swap it for a trending sound. Upload the matching `-cover.png` as the reel cover. Story text can go on the reels too: they're 9:16.

## Profile

- **Name:** Timbro · Carta fedeltà digitale
- **Username:** for example `timbro.card` or `timbro.milano` (check what's free)
- **Bio (IT):** La carta fedeltà del tuo bar, sul telefono. Niente app. 30 giorni gratis ⬇️ by @witkowskidesign
- **Bio (EN):** Your café's loyalty card, on the phone. No app. 30 days free ⬇️ by @witkowskidesign
- **Link:** https://timbro.witkowskidesign.com
- **Highlights:** Come funziona (`highlight-how`), Prezzi (`highlight-prices`), Esempi (`highlight-examples`), FAQ (`highlight-faq`), Contatti (`highlight-contact`). Fill them with stories made from the reels and posts.

## Posting plan (5 weeks, 3 posts a week)

| Week | Monday | Wednesday | Friday |
|---|---|---|---|
| 1 | `ad-hero` (pin it) | `reel-stamps` | `carousel-mistakes` |
| 2 | `reel-showcase` | `post-paper-vs-phone` | `reel-how` |
| 3 | `carousel-tricks` | `reel-styles` | `post-prices` |
| 4 | `reel-results` | `post-not-just-coffee` | `reel-not-just-coffee` |
| 5 | `reel-paper-to-phone` | `post-prices` again as a story | `reel-ad-hero` |

Post the first three on the same day before you start sharing the page, so it doesn't look empty. Reply to every comment in the first hour.

## Automatic posting

A GitHub Action (`.github/workflows/instagram.yml`) runs every 30 minutes during the day and posts whatever [`schedule.json`](schedule.json) says is due, through Instagram's official API. Captions come from the **Captions** section below: the Italian text, the English text under it, then the Italian hashtags. What it posted is written to `posted.json`, so nothing goes out twice. A post more than 2 days late is skipped, never dumped.

- **Add or move a post:** add a line to `schedule.json` (`at` in Rome time, `post` = the file name without extension, `type` = `image`, `carousel`, `reel` or `story`), or ask Claude.
- **New images:** after `make.js`, run `node marketing/instagram/make-jpg.js` (Instagram's API takes JPEG only) and push at least 15 minutes before the post, so the website already serves the file.
- **Put the files on the website:** the site leaves `marketing/instagram` out (`_config.yml`, since 11 December 2026: too big for GitHub Pages), so copy the post's files to `marketing/now/` with the same paths (`now/en/<post>.mp4`, `now/jpg/en/<post>-cover.jpg`) and open their links before the day. Take them away once posted.
- **Check before it goes out:** `node marketing/instagram/post.js --dry --now "2026-11-02 12:45"` shows what would be posted at that time. `node marketing/instagram/test-post.js` tests the whole flow against a fake Instagram.
- **Post now by hand:** GitHub > Actions > Instagram > Run workflow.
- **Answers to TIMBRO comments:** after posting, the same job (`replies.js`) looks at the comments of the last month's posts. Everyone who writes **TIMBRO** gets one private message (Instagram's official *private reply* to a comment, allowed once per comment within 7 days) asking for their café's name and Instagram, plus a public reply under the comment ("Ti ho scritto in DM! / Sent you a DM! 📩"). Texts and keyword: `commentReply` in `schedule.json`. Who was answered: `replied.json`. So replies arrive within about 30 minutes during the day. When they write back with their café, make their sample card (or ask Claude) and answer by hand. It needs two permissions on the key, `instagram_business_manage_comments` and `instagram_business_manage_messages` (both offered under *API setup with Instagram login*; generate the key again if it was made without them), and in the Instagram app: Settings > Messages and story replies > Connected tools > **Allow access to messages**. Test: `node marketing/instagram/test-replies.js`.
- **Call to action:** every caption ends with `callToAction` from `schedule.json`, just before the hashtags (now: "Comment TIMBRO and we will send you the design of your card ☕"). Stories have no caption, so none there.

### Connecting the account (once, about 20 minutes)

This uses Instagram's own login, so no Facebook Page is needed. The account must be professional (Business or Creator).

1. **Developer account.** Go to developers.facebook.com and log in (register as a developer if it asks).
2. **App.** My Apps > Create app. Name: `Timbro poster`. Use case: **Manage messaging and content on Instagram**. Skip linking a business portfolio if it asks, then Create.
3. **Connect Instagram.** In the app: Instagram > **API setup with Instagram login** > Generate access tokens > **Add account**, and log in with Timbro's Instagram. If it asks for a tester first: App roles > Roles > Add Instagram tester, then accept it in the Instagram app (Settings > Apps and websites > Tester invites).
4. **Copy two things.** Next to the account: its **Instagram user ID** (a long number), and **Generate token** gives the key. The key is a password: never in chat, email or the repo.
5. **GitHub secrets.** In the repository: Settings > Secrets and variables > Actions > New repository secret: `IG_ACCESS_TOKEN` (the key) and `IG_USER_ID` (the ID).
6. **Key renewal.** The key lasts 60 days; `.github/workflows/instagram-token.yml` renews it every Monday. So that it can save a renewed key: github.com/settings/personal-access-tokens > Generate new token (fine-grained), only this repository, permission **Secrets: Read and write**, expiry 1 year. Save it as a third secret, `GH_SECRETS_TOKEN`.
7. **Test.** Actions > **Instagram key** > Run workflow (should say the key is valid for about 60 days), then Actions > **Instagram** > Run workflow (says "Nothing due" until the first date in `schedule.json`).

With a key made through a Facebook Page and a Meta system user instead (never expires), add the repository variable `IG_API_BASE` = `https://graph.facebook.com/v21.0`; the renewal job is then not needed.

GitHub often starts scheduled runs late (sometimes by an hour), and it pauses scheduled runs in a repository with no commits for 60 days. For exact times, let cron-job.org start the job: make a fine-grained GitHub token for this repository with **Actions: Read and write**, then a cron-job.org job (every 30 minutes) with URL `https://api.github.com/repos/bartekarchi56/witkowskidesign/actions/workflows/instagram.yml/dispatches`, method **POST**, headers `Authorization: Bearer <token>`, `Accept: application/vnd.github+json`, and body `{"ref":"claude/loopy-loyalty-pricing-redesign-yg54mp"}`. GitHub answers 204 when it starts.

## Captions

Instagram allows at most 5 hashtags per post.

### ad-hero, ad-hero-story, reel-ad-hero
Use it as the pinned post, for paid promotion, and as a story with a link sticker.

**IT**
> La carta fedeltà del tuo bar, sul telefono ☕
> Niente app: il cliente inquadra un QR alla cassa. Il barista timbra con il telefono che ha già. Tu vedi chi torna. La carta la disegniamo con il logo e i colori del tuo locale.
> 30 giorni gratis, poi da 15 € al mese. Link in bio.
>
> #cartafedeltà #barmilano #caffè #piccoleimprese #milano

**EN**
> Your café's loyalty card, on the phone ☕
> No app: customers scan a QR at the till. Staff stamp with the phone they already have. You see who comes back. We design the card with your logo and colours.
> 30 days free, then from €15 a month. Link in bio.
>
> #loyaltycard #coffeeshopowner #smallbusiness #cafe #milan

### reel-showcase, reel-showcase-voice
Add a punchy track with a clear beat: the shots change at about 2.6, 5.1, 7.7, 9.9, 12.4 and 14.8 seconds.

**Voiceover (ElevenLabs).** Model Multilingual v2 (it reads the `<break>` tags), a warm, relaxed voice, Stability 50, Similarity 75, Style 20, speed 1.0. Paste one block, then nudge the clip in the editor so each line starts on its shot. Keep the music about 15 dB under the voice. If the voice says "Tim-bro", write "Teembro".
`en/reel-showcase-voice.mp4` is the EN reel with the ElevenLabs take, each line moved onto its shot and the end card held 0.9 s longer (18.3 s, -16 LUFS). Make it again if the reel changes.

| Time | Shot | EN | IT |
|---|---|---|---|
| 0.3 | The phone flies in | Your café. On the phone. | Il tuo bar. Sul telefono. |
| 2.6 | Stamps land | Every coffee, a stamp. | Ogni caffè, un timbro. |
| 5.1 | The message lifts out | One stamp away? We remind them. | Manca un timbro? Glielo ricordiamo noi. |
| 7.7 | Stamps burst | The tenth is on the house. | Il decimo è offerto. |
| 9.9 | Three styles | Your style. Your stamp. | Il tuo stile. Il tuo timbro. |
| 12.4 | Results | And you see who comes back. | E vedi chi torna. |
| 15.2 | End card | Timbro. No app. Thirty days free. | Timbro. Niente app. Trenta giorni gratis. |

```
<break time="0.3s" /> Your café. On the phone. <break time="0.7s" /> Every coffee, a stamp. <break time="1.1s" /> One stamp away? We remind them. <break time="0.6s" /> The tenth is on the house. <break time="0.6s" /> Your style. Your stamp. <break time="0.9s" /> And you see who comes back. <break time="1.2s" /> Timbro. No app. Thirty days free.
```

```
<break time="0.3s" /> Il tuo bar. Sul telefono. <break time="0.6s" /> Ogni caffè, un timbro. <break time="1.0s" /> Manca un timbro? Glielo ricordiamo noi. <break time="0.4s" /> Il decimo è offerto. <break time="0.7s" /> Il tuo stile. Il tuo timbro. <break time="0.8s" /> E vedi chi torna. <break time="1.1s" /> Timbro. Niente app. Trenta giorni gratis.
```

**IT**
> Il tuo bar, sul telefono ☕
> Ogni caffè un timbro, al decimo offre il bar. Lo stile lo scegli tu, e vedi chi torna. Niente app, niente cartoncini.
> 30 giorni gratis: link in bio.
>
> #cartafedeltà #barmilano #caffè #design #milano

**EN**
> Your café, on the phone ☕
> Every coffee a stamp, the tenth is on the house. You pick the style, and you see who comes back. No app, no paper cards.
> 30 days free: link in bio.
>
> #loyaltycard #coffeeshop #productdesign #smallbusiness #milan

### post-intro
**IT**
> La carta fedeltà del tuo bar, sul telefono ☕
> I clienti inquadrano un QR alla cassa e la carta è loro. Il barista aggiunge il timbro in due secondi. Niente app, niente cartoncini da perdere.
> 30 giorni gratis: link in bio.
>
> #cartafedeltà #barmilano #caffè #piccoleimprese #milano

**EN**
> Your café's loyalty card, on the phone ☕
> Customers scan a QR code at the till and the card is theirs. Staff add a stamp in two seconds. No app, no paper cards to lose.
> 30 days free: link in bio.
>
> #loyaltycard #coffeeshopowner #smallbusiness #cafe #milan

### post-paper-vs-phone
**IT**
> Quanti cartoncini con 9 timbri su 10 hai nel portafoglio? 🙋
> Il cartoncino si perde, resta a casa o si "timbra" con una penna. Sul telefono c'è sempre, timbra solo il bar e finalmente vedi chi torna.
> Manda questo post al bar dove vai ogni mattina 👀
>
> #cartafedeltà #primaedopo #caffè #barmilano #piccoleimprese

**EN**
> How many coffee cards with 9 out of 10 stamps are in your wallet? 🙋
> Paper cards get lost, stay at home or get "stamped" with a pen. On the phone it's always there, only staff can stamp, and the café finally sees who comes back.
> Send this to the café you go to every morning 👀
>
> #loyaltycard #beforeandafter #coffeelovers #smallbusiness #cafe

### carousel-mistakes
**IT**
> Salvalo prima di stampare i prossimi cartoncini 📌
> Quasi tutte le carte fedeltà falliscono per gli stessi 5 motivi, e nessuno riguarda il caffè.
> Quale errore fa il tuo bar? Dimmelo nei commenti 👇
>
> #cartafedeltà #marketingbar #consiglimarketing #piccoleimprese #baristi

**EN**
> Save this before you print your next box of cards 📌
> Most loyalty cards fail for the same 5 reasons, and none of them is the coffee.
> Which one is your café guilty of? Tell me in the comments 👇
>
> #loyaltycard #cafemarketing #marketingtips #coffeeshopowner #smallbusiness

### carousel-tricks
**IT**
> Tre piccoli trucchi che fanno finire la carta ai clienti ☕
> Salvalo per la prossima riunione con lo staff. Quale provi per primo? 👇
>
> #cartafedeltà #marketingbar #fidelizzazione #piccoleimprese #milano

**EN**
> Three small tricks that make customers actually finish their card ☕
> Save it for your next team meeting. Which one will you try first? 👇
>
> #loyaltycard #cafemarketing #customerloyalty #smallbusinesstips #coffeeshopowner

### post-prices
**IT**
> Prezzi chiari: Start 15 €, Pro 29 € al mese fino a 3 sedi, IVA esclusa.
> Con Plus la carta la disegniamo noi e il kit stampato arriva a casa tua. I primi 30 giorni sono gratis e disdici quando vuoi. Con l'annuale paghi 10 mesi e ne hai 12.
> Link in bio.
>
> #cartafedeltà #barmilano #piccoleimprese #ristorazione #milano

**EN**
> Simple prices: Start €15, Pro €29 a month for up to 3 locations, excluding VAT.
> On Plus we design the card for you and send the printed kit. The first 30 days are free and you can cancel anytime. Yearly: pay for 10 months, get 12.
> Link in bio.
>
> #loyaltycard #smallbusiness #cafeowner #hospitality #milan

### post-not-just-coffee
**IT**
> Il caffè era solo l'inizio. Gelato, brioche, spritz, una piega: se i tuoi clienti tornano, una carta timbri li fa tornare più spesso.
> Tagga un locale che ne ha bisogno 👇
>
> #gelateria #pasticceria #aperitivo #parrucchiere #piccoleimprese

**EN**
> Coffee was just the start. Gelato, pastries, spritz, a blow-dry: if your customers come back, a stamp card brings them back more often.
> Tag a place that needs this 👇
>
> #gelato #bakery #cocktailbar #hairsalon #smallbusiness

### reel-stamps
**IT**
> Ogni caffè, un timbro. Al decimo, offre il bar ☕
> La carta fedeltà sul telefono dei tuoi clienti, con il nome e lo stile del tuo locale. 30 giorni gratis: link in bio.
>
> #cartafedeltà #caffè #barmilano #baristi #milano

**EN**
> Every coffee, a stamp. At ten, it's on the house ☕
> The loyalty card on your customers' phones, with your café's name and style. 30 days free: link in bio.
>
> #loyaltycard #coffee #coffeeshop #barista #milan

### reel-paper-to-phone
**IT**
> Il cartoncino resta a casa. Il telefono no 📱
> Con Timbro la carta fedeltà è sempre in tasca, timbra solo il barista e tu vedi chi torna. Manda questo reel al tuo bar preferito 👀
>
> #cartafedeltà #primaedopo #caffè #barmilano #piccoleimprese

**EN**
> The paper card stays at home. The phone doesn't 📱
> With Timbro the loyalty card is always in their pocket, only staff can stamp, and you see who comes back. Send this to your favourite café 👀
>
> #loyaltycard #beforeandafter #coffeelovers #cafe #smallbusiness

### reel-styles
**IT**
> Timbro, minimal, giapponese, Milano sera, bottega: sei timbri da scegliere, o il tuo logo.
> Quale stile sceglieresti per il tuo bar? 👇 Con il piano Plus la carta la disegniamo noi.
>
> #cartafedeltà #graphicdesign #branding #barmilano #design

**EN**
> Timbro, minimal, Japanese, Milan night, bottega: six stamps to choose from, or your own logo.
> Which style fits your café? 👇 On the Plus plan, we design the card for you.
>
> #loyaltycard #graphicdesign #branding #cafedesign #design

### reel-results
**IT**
> Con i cartoncini non sai mai quanti clienti tornano. Con Timbro lo vedi nella tua area: clienti con la carta, visite, chi torna, premi dati.
> (Nel video: dati di esempio.) Commenta DEMO e ti mando il link per provarla.
>
> #cartafedeltà #datiedecisioni #piccoleimprese #barmilano #fidelizzazione

**EN**
> With paper cards you never know how many customers come back. With Timbro you see it in your dashboard: members, visits, who returns, rewards given.
> (The video uses example data.) Comment DEMO and I'll send you a link to try it.
>
> #loyaltycard #customerloyalty #smallbusiness #cafeowner #analytics

### reel-how
**IT**
> Come funziona, in 3 passi:
> 1. Il cliente inquadra il QR alla cassa.
> 2. Il barista timbra la carta con il telefono del bar.
> 3. Al decimo timbro, il premio.
> Niente app da scaricare, niente cassa nuova. 30 giorni gratis: link in bio.
>
> #cartafedeltà #comefunziona #barmilano #piccoleimprese #caffè

**EN**
> How it works, in 3 steps:
> 1. Customers scan the QR code at the till.
> 2. Staff stamp the card with the café's phone.
> 3. At the tenth stamp, the reward.
> No app to download, no new till. 30 days free: link in bio.
>
> #loyaltycard #howitworks #coffeeshopowner #smallbusiness #cafe

### reel-not-just-coffee
**IT**
> Non hai un bar? Funziona lo stesso 🍦🍹🥐✂️
> Gelaterie, cocktail bar, pasticcerie, parrucchieri: ovunque i clienti tornano. Tagga un locale che ne ha bisogno 👇
>
> #gelateria #aperitivo #pasticceria #parrucchiere #piccoleimprese

**EN**
> Not a café? It works just the same 🍦🍹🥐✂️
> Gelato shops, cocktail bars, bakeries, salons: anywhere customers come back. Tag a place that needs this 👇
>
> #gelato #cocktailbar #bakery #hairsalon #smallbusiness

### post-wallet-live
**IT**
> La carta si aggiorna da sola ✨
> Il barista timbra e la carta nel Wallet del cliente cambia in un secondo: niente da riaprire, niente app. Quando manca un timbro, arriva anche l'avviso sul telefono.
> 30 giorni gratis: link in bio.
>
> #cartafedeltà #applewallet #barmilano #caffè #piccoleimprese

**EN**
> The card updates itself ✨
> Staff add a stamp and the card in your customer's Wallet changes in a second: nothing to reopen, no app. One stamp away? Their phone tells them.
> 30 days free: link in bio.
>
> #loyaltycard #applewallet #coffeeshop #smallbusiness #cafe

### carousel-doubts
**IT**
> Le 4 domande che ci fanno tutti i baristi, con le risposte brevi 👇
> App? Tablet? E chi non usa il Wallet? Scorri, e se hai un altro dubbio scrivici in DM.
>
> #cartafedeltà #barmilano #baristi #piccoleimprese #milano

**EN**
> The 4 questions every café owner asks us, with short answers 👇
> An app? A tablet? What if they don't use Wallet? Swipe, and if you have another question, send us a DM.
>
> #loyaltycard #coffeeshopowner #smallbusiness #cafe #milan

### carousel-pocket
**IT**
> Il posto dove i tuoi clienti tengono sempre il telefono? In tasca. Ed è lì che vive la tua carta fedeltà 📲
> Bar, pasticceria, salone, gelateria: ogni locale con la sua carta, il suo timbro e il suo premio. Scorri fino all'ultima.
>
> #cartafedeltà #piccoleimprese #barmilano #marketinglocale #milano

**EN**
> Where do your customers always keep their phone? In their pocket. That's where your loyalty card lives now 📲
> Café, bakery, salon, gelato shop: every place gets its own card, its own stamp and its own reward. Swipe to the last one.
>
> #loyaltycard #smallbusiness #coffeeshop #localbusiness #cafeowner

### carousel-new-way
**IT**
> Il cartoncino fedeltà finisce sempre nella giacca sbagliata. Il telefono no ✨
> Il cliente inquadra il QR alla cassa, salva la carta nel Wallet e raccoglie i timbri. Niente app, niente carta.
>
> #cartafedeltà #baristi #piccoleimprese #applewallet #milano

**EN**
> The paper loyalty card always ends up in the wrong jacket. The phone never does ✨
> Customers scan the QR at the till, save the card to their Wallet and collect stamps. No app, no paper.
>
> #loyaltycard #coffeeshopowner #smallbusiness #applewallet #googlewallet

### post-reminder
**IT**
> Il cliente non passa da tre settimane? Glielo ricorda la carta, da sola 📲
> Un promemoria sul telefono con il nome del tuo bar e quanti timbri mancano. Il testo e i giorni li scegli tu, e arriva al massimo una volta per visita.
> Link in bio.
>
> #cartafedeltà #fidelizzazione #barmilano #marketingbar #piccoleimprese

**EN**
> A regular hasn't been in for three weeks? The card reminds them, by itself 📲
> A note on their phone with your café's name and how many stamps are left. You choose the words and the days, and it comes at most once per visit.
> Link in bio.
>
> #loyaltycard #customerloyalty #cafemarketing #coffeeshopowner #smallbusiness

### post-apple-google
**IT**
> iPhone o Android? Tutti e due ✅
> La stessa carta finisce nel Wallet che il cliente ha già, Apple o Google, e si aggiorna a ogni timbro. Niente app da scaricare.
> 30 giorni gratis: link in bio.
>
> #cartafedeltà #applewallet #googlewallet #barmilano #caffè

**EN**
> iPhone or Android? Both ✅
> The same card goes into the Wallet your customer already has, Apple or Google, and updates with every stamp. No app to download.
> 30 days free: link in bio.
>
> #loyaltycard #applewallet #googlewallet #coffeeshop #smallbusiness

### post-chains
**IT**
> Più sedi, una sola carta, e i numeri di ognuna 📊
> I clienti timbrano in qualsiasi sede; tu vedi visite, clienti e premi sede per sede. Per le catene da 11 sedi: da 8 € a sede al mese, con una prova in alcune sedi prima di partire.
> Scrivici in DM o dal link in bio.
>
> #cartafedeltà #franchising #catene #ristorazione #retail

**EN**
> Many locations, one card, and numbers for each 📊
> Customers collect stamps at any location; you see visits, customers and rewards shop by shop. For chains of 11 locations or more: from €8 per location a month, with a pilot in a few locations first.
> DM us or use the link in bio.
>
> #loyaltycard #franchise #retail #hospitality #multiunit

### carousel-how-many
**IT**
> Quanti timbri prima del premio? 🤔 La risposta dipende da quanto spesso tornano i tuoi clienti.
> Bar: 10. Pasticceria e gelateria: 8. Salone: 6. Il premio deve sembrare vicino, mai a un anno di distanza.
> Quanti timbri ha la carta del tuo locale? 👇
>
> #cartafedeltà #barmilano #piccoleimprese #marketingperbar #baristi

**EN**
> How many stamps before the reward? 🤔 It depends on how often your customers come back.
> Café: 10. Bakery and gelato shop: 8. Salon: 6. The reward should feel close, never a year away.
> How many stamps does your card have? 👇
>
> #loyaltycard #coffeeshopowner #smallbusiness #cafemarketing #loyaltyprogram

### carousel-messages
**IT**
> La tua carta fedeltà lavora anche quando sei dietro al bancone 📲
> Quando manca un timbro, quando il premio è pronto, quando un cliente non passa da 3 settimane, e quando hai una novità per tutti. Le parole le scegli tu.
> Quale messaggio manderesti per primo? 👇
>
> #cartafedeltà #barmilano #piccoleimprese #marketinglocale #milano

**EN**
> Your loyalty card keeps working while you're behind the counter 📲
> When they're one stamp away, when the reward is ready, when someone hasn't been in for 3 weeks, and when you have news for everyone. You choose the words.
> Which message would you send first? 👇
>
> #loyaltycard #coffeeshopowner #smallbusiness #cafemarketing #applewallet

### carousel-launch
**IT**
> Hai una carta fedeltà nuova? Ecco la prima settimana, giorno per giorno 📌
> Poster alla cassa, due minuti con il personale, il post, il primo timbro in regalo, il messaggio ai clienti abituali, l'adesivo in vetrina. Obiettivo: 30 clienti in 7 giorni.
> Salvalo per il giorno del lancio.
>
> #cartafedeltà #baristi #piccoleimprese #marketingperbar #aperturabar

**EN**
> New loyalty card? Here's the first week, day by day 📌
> Poster by the till, two minutes with your staff, the post, a free first stamp, a message to your regulars, the sticker on the window. Goal: 30 customers in 7 days.
> Save it for launch day.
>
> #loyaltycard #coffeeshopowner #smallbusiness #cafemarketing #newcafe

### carousel-numbers
**IT**
> 3 numeri da guardare ogni lunedì, con il primo caffè ☕📊
> Quanti clienti tornano. Chi è quasi al premio. Chi non passa da 30 giorni. Bastano per capire se la carta fedeltà funziona.
> (I numeri nelle immagini sono un esempio.)
>
> #cartafedeltà #barmilano #piccoleimprese #marketingperbar #clientifedeli

**EN**
> 3 numbers to check every Monday, with your first coffee ☕📊
> How many customers come back. Who's almost at the reward. Who hasn't been in for 30 days. That's enough to know if your loyalty card works.
> (The numbers in the pictures are an example.)
>
> #loyaltycard #coffeeshopowner #smallbusiness #customerloyalty #cafemarketing

### carousel-styles
**IT**
> 5 stili per la carta fedeltà del tuo locale. Qual è il tuo? 🎨
> Timbro, Minimal, Giapponese, Milano sera, Bottega. Ogni parte si cambia: logo, colori, timbro.
> Scrivi il numero nei commenti 👇
>
> #cartafedeltà #design #barmilano #piccoleimprese #milano

**EN**
> 5 styles for your café's loyalty card. Which one is yours? 🎨
> Timbro, Minimal, Japanese, Milan night, Bottega. Change any part: logo, colours, stamp.
> Comment the number 👇
>
> #loyaltycard #design #coffeeshop #smallbusiness #cafeowner

### carousel-plans
**IT**
> Quale piano fa per il tuo locale? 💶
> Start, 15 € al mese: la carta la personalizzi tu. Pro, 29 €: la disegniamo noi, fino a 3 sedi, con le statistiche per sede. Catene, da 8 € a sede.
> 30 giorni gratis, disdici quando vuoi. Prezzi IVA esclusa.
>
> #cartafedeltà #barmilano #piccoleimprese #baristi #milano

**EN**
> Which plan fits your café? 💶
> Start, €15 a month: you customise the card. Pro, €29: we design it, for up to 3 locations, with stats for each. Chains, from €8 per location.
> 30 days free, cancel anytime. Prices exclude VAT.
>
> #loyaltycard #coffeeshopowner #smallbusiness #cafe #pricing

### reel-inside-phone
**IT**
> Cosa succede davvero quando inquadri il QR? 👷
> Dentro il telefono parte il turno di notte: montano la tua carta, con i tuoi colori e il tuo logo. A ogni caffè, un timbro enorme. E se un cliente manca da tre settimane, gli mandano un promemoria.
> Tu vedi solo questo: una carta fedeltà in Apple Wallet o Google Wallet. Niente app da scaricare.
> Quale di loro assumeresti nel tuo bar?
> 30 giorni gratis, disdici quando vuoi.
>
> #cartafedeltà #barista #baritaliani #piccoleimprese #animazione3d

**EN**
> What really happens when you scan the QR? 👷
> Inside the phone, the night shift wakes up. They build your card, in your colours, with your logo. Every coffee gets one very big stamp. And if a customer has been away for three weeks, they send a little note.
> All you see is this: a loyalty card in Apple Wallet or Google Wallet. No app to download.
> Which one would you hire for your café?
> 30 days free, cancel anytime.
>
> #loyaltycard #coffeeshopowner #cafeowner #smallbusiness #3danimation

### reel-crew-birthday
**IT**
> Sai a memoria il loro caffè. Ma sai quando compiono gli anni? 🎂
> La carta fedeltà Timbro sì. Quando arriva il compleanno, il cliente riceve gli auguri sulla sua carta e un regalo da usare entro 7 giorni. Il premio lo decidi tu, e lo consegni tu alla cassa.
> Lo attivi quando vuoi. Serve solo che il cliente abbia lasciato la data di nascita. La carta sta in Apple Wallet e Google Wallet, senza app.
> Tu cosa offriresti: un caffè o una fetta di torta?
> 30 giorni gratis. Scrivi TIMBRO nei commenti.
>
> #cartafedeltà #barista #baritaliani #piccoleimprese #ristorazione

**EN**
> You know their coffee by heart. But do you know their birthday? 🎂
> Their Timbro loyalty card does. When the day comes, the customer gets a happy birthday on their card and a gift to use within 7 days. You choose the gift, and you hand it over at the till.
> You switch it on when you like. It only needs the customer's date of birth. The card lives in Apple Wallet and Google Wallet, no app.
> What would you give: a coffee or a slice of cake?
> 30 days free. Comment TIMBRO.
>
> #loyaltycard #coffeeshopowner #cafeowner #smallbusiness #coffeebusiness

### reel-car-wash
Voice: Roger, Laid-Back, Casual, Resonant (ElevenLabs). Washberry and Nina are invented. Everything shown exists in Timbro; the owner switches the extras on. "No car would ever come just once" is the wish the story starts from, not a result. Not scheduled. In `schedule.json`: `"cta": false`, the call to action is already inside.

**EN**
> If I opened a car wash, no car would come just once. 🚗
>
> 1. Every wash is a stamp, on a card in their phone.
> 2. Slow Tuesday? Double stamps.
> 3. Three weeks without a visit? The card writes to them.
> 4. They bring a friend? A stamp for both.
> 5. Birthday? The wax is on me.
>
> Which business should I open next?
>
> Apple Wallet and Google Wallet, no app to download. 30 days free. Comment TIMBRO.
>
> #carwash #carwashowner #loyaltycard

### reel-night-wash
The night look (`marketing/blender/night`): a real-looking car, rain, neon, no toys. One film, three openings, posted on different days to compare the openings (trial reels need 200 followers, which the account does not have yet). Voice: JM, Husky & Engaging (ElevenLabs). Washberry, Nina and Leo are invented. Everything shown exists in Timbro; the owner switches the extras on. The opening lines are a wish and a story, not results. The line about the 3D car is its licence: keep it. In `schedule.json`: `"cta": false`. Posted: `-drove` 2 January 2027, the first one 3 January at 18:00.

**EN**
> If I opened a car wash, no car would come just once. 🚗
>
> 1. Every wash is a stamp, on a card in their phone.
> 2. Slow Tuesday? Double stamps.
> 3. Three weeks without a visit? The card writes to them.
> 4. They bring a friend? A stamp for both.
> 5. Birthday? The wax is on me.
>
> Which business should I open next?
>
> Apple Wallet and Google Wallet, no app to download. 30 days free. Comment TIMBRO.
>
> 3D car: Car Concept, Khronos Group, CC BY 4.0 (modified)
>
> #carwash #carwashowner #loyaltycard

### reel-night-wash-drove
**EN**
> Your best customer just drove to another car wash. 🚗 Here's how I'd keep them:
>
> 1. Every wash is a stamp, on a card in their phone.
> 2. Slow Tuesday? Double stamps.
> 3. Three weeks without a visit? The card writes to them.
> 4. They bring a friend? A stamp for both.
> 5. Birthday? The wax is on me.
>
> Which business should I open next?
>
> Apple Wallet and Google Wallet, no app to download. 30 days free. Comment TIMBRO.
>
> 3D car: Car Concept, Khronos Group, CC BY 4.0 (modified)
>
> #carwash #carwashowner #loyaltycard

### reel-night-wash-paper
**EN**
> Paper loyalty cards don't survive a car wash. 🧽 So I'd do this:
>
> 1. Every wash is a stamp, on a card in their phone.
> 2. Slow Tuesday? Double stamps.
> 3. Three weeks without a visit? The card writes to them.
> 4. They bring a friend? A stamp for both.
> 5. Birthday? The wax is on me.
>
> Which business should I open next?
>
> Apple Wallet and Google Wallet, no app to download. 30 days free. Comment TIMBRO.
>
> 3D car: Car Concept, Khronos Group, CC BY 4.0 (modified)
>
> #carwash #carwashowner #loyaltycard

### reel-every-day
Voice: Roger, Laid-Back, Casual, Resonant (ElevenLabs). Caffè Aurora is invented. Not scheduled.

> This might be the simplest way to bring your regulars back. ☕
>
> One coffee, one stamp, and the card stays in their phone. Not in a drawer.
>
> Your loyalty card in Apple Wallet and Google Wallet. No app to download, ready in about 10 minutes.
>
> 30 days free. Comment TIMBRO.
>
> #coffeeshopowner #cafeowner #loyaltycard

### reel-in-this-town

Nobody in this town ever got the free coffee. ☕
Huss. Huss. Huss.

Tag the friend who has lost every coffee card they ever had.

#inthistown #husshusshuss #coffee #barista #coffeeshop

### reel-crew-somewhere
A joke, not an advert: no "Comment TIMBRO", no price. Every card in the wallet is invented. Pin the question as the first comment if nobody answers it.

**EN**
> Nine stamps. Wrong café. ☕
> What's the longest you've ever waited for someone to find their card?
>
> #barista #baristalife #coffeeshop #cafeowner

### reel-crew-matcha
Verdina and Giulia are made up. Everything in the film exists in Timbro: the card in Apple and Google Wallet, double-stamp hours, bring a friend (a stamp for both), the birthday gift, the reminder after 21 days without a visit. The café switches the extras on. "Every new customer would become my regular" is the wish the story starts from, not a result: don't present it as one. Voice: Anvila (ElevenLabs); Italian film: Alina, two takes joined in `voice_it.py`.

**IT**
> Se avessi un matcha café, vorrei che ogni nuovo cliente diventasse abituale. 🍵
> Ecco cosa farei:
> 1. Un QR sul bancone: la mia carta è nel loro telefono. Niente app.
> 2. Il primo timbro subito, con il primo matcha.
> 3. Nei pomeriggi lenti, ogni matcha vale doppio.
> 4. Portano un amico? Un timbro a tutti e due.
> 5. È il loro compleanno? Il matcha lo offro io.
> 6. Non li vedo da tre settimane? La carta li saluta: "Ti mancano solo 2 timbri".
> Otto timbri dopo, un matcha gratis. E la carta ricomincia.
> Con Timbro si fa tutto con una carta fedeltà in Apple Wallet e Google Wallet.
> Tu quale useresti per primo? Scrivi il numero.
> 30 giorni gratis, senza carta di credito. Scrivi TIMBRO nei commenti.
>
> #matcha #matchacafe #cartafedeltà #baritaliani #ristorazione

**EN**
> If I were a matcha café, I'd want every new customer to become a regular. 🍵
> Here's what I'd do:
> 1. One QR code on the counter: my card is in their phone. No app.
> 2. First matcha, first stamp, right away.
> 3. On slow afternoons, every matcha counts twice.
> 4. They bring a friend? A stamp for both.
> 5. It's their birthday? The matcha is on me.
> 6. Not seen for three weeks? Their card says hello: "Just 2 stamps to go".
> Eight stamps later, one free matcha. And the card starts again.
> Timbro does all of it with one loyalty card in Apple Wallet and Google Wallet.
> Which one would you try first? Tell me the number.
> 30 days free, no credit card. Comment TIMBRO.
>
> #matcha #matchacafe #matchalover #cafeowner #loyaltycard

### reel-crew-coins
The sum is an example (100 regulars x 1 more visit a month x €4), sales before costs: never present it as a result of Timbro. The study is Kivetz, Urminsky and Zheng, "The Goal-Gradient Hypothesis Resurrected", Journal of Marketing Research, 2006.

**IT**
> Un caffè in più. Quanto vale? ☕
> Facciamo i conti. Un cliente abituale torna una volta in più al mese: 4 €. Poca cosa. Con 100 clienti sono 400 € al mese, 4.800 € l'anno.
> È un esempio: vendite, prima dei costi. Metti i tuoi numeri: clienti abituali × scontrino medio × 12.
> E perché dovrebbero tornare? Uno studio fatto in una vera caffetteria ha visto che più il caffè gratis si avvicina, prima le persone tornano (Kivetz e colleghi, 2006).
> Con Timbro i timbri stanno in Apple Wallet e Google Wallet, senza app. Da 15 € al mese.
> Quanto fa nel tuo locale? Scrivilo nei commenti.
> 30 giorni gratis. Scrivi TIMBRO nei commenti.
>
> #cartafedeltà #barista #baritaliani #piccoleimprese #ristorazione

**EN**
> One more coffee. How much is it worth? ☕
> Let's count. One regular comes back one more time a month: €4. Not much. With 100 regulars that is €400 a month, €4,800 a year.
> It's an example: sales, before costs. Put in your own numbers: regulars × average bill × 12.
> And why would they come back? A study in a real café found that the closer people got to the free coffee, the sooner they returned (Kivetz and colleagues, 2006).
> With Timbro the stamps live in Apple Wallet and Google Wallet, no app. From €15 a month.
> What does it come to in your place? Tell me in the comments.
> 30 days free. Comment TIMBRO.
>
> #loyaltycard #coffeeshopowner #cafeowner #smallbusiness #coffeebusiness

### reel-crew-friend
**IT**
> Il tuo miglior cliente ha un superpotere: gli amici 🦸
> Con Timbro condivide la sua carta fedeltà. Al primo timbro dell'amico, arriva un timbro in più a tutti e due. Poi lui porta un'amica, lei porta un amico... e ti servono altre sedie.
> "Porta un amico" lo attivi tu, quando vuoi. La carta sta in Apple Wallet e Google Wallet, senza app.
> Tagga l'amico che porteresti a prendere un caffè.
> 30 giorni gratis. Scrivi TIMBRO nei commenti.
>
> #cartafedeltà #barista #baritaliani #piccoleimprese #ristorazione

**EN**
> Your best customer has a superpower: friends 🦸
> With Timbro they share their loyalty card. On the friend's first stamp, both of them get an extra one. Then he brings a friend, she brings a friend... and you need more chairs.
> You switch "Bring a friend" on when you like. The card lives in Apple Wallet and Google Wallet, no app.
> Tag the friend you would bring for a coffee.
> 30 days free. Comment TIMBRO.
>
> #loyaltycard #coffeeshopowner #cafeowner #smallbusiness #coffeebusiness

### reel-street
**IT**
> Ogni sera ti passano davanti. Testa bassa, occhi sul telefono 📱
> Allora smetti di gridare dalla vetrina: fatti trovare sul telefono. Con Timbro la carta fedeltà sta nel Wallet, e quando un cliente passa vicino al tuo bar può comparire sulla schermata di blocco: "2 timbri al caffè gratis".
> Il promemoria di vicinanza funziona su iPhone e lo attivi tu. La carta va su Apple Wallet e Google Wallet, senza app.
> Quante persone passano davanti alla tua porta ogni sera?
> 30 giorni gratis, disdici quando vuoi.
>
> #cartafedeltà #barista #baritaliani #piccoleimprese #ristorazione

**EN**
> Every evening they walk right past you. Heads down, eyes on their phones 📱
> So stop shouting from the window. Be on the phone. With Timbro your loyalty card lives in the Wallet, and when a customer comes near your café it can show up on the lock screen: "2 stamps to go for a free coffee".
> The nearby reminder works on iPhone, and you switch it on. The card itself works in Apple Wallet and Google Wallet, no app.
> How many people walk past your door every evening?
> 30 days free, cancel anytime.
>
> #loyaltycard #coffeeshopowner #cafeowner #smallbusiness #coffeebusiness

### reel-three-oclock
**IT**
> Alle 8 non c’è uno sgabello libero. Alle 3 senti il frigorifero ☕
> Stesso caffè, stesso barista. Manca solo un motivo per venire alle 3.
> Con Timbro la carta fedeltà sta in Apple Wallet o Google Wallet: una scansione, niente app. Nelle ore tranquille i timbri valgono doppio, li scegli tu. E a chi manca da tre settimane la carta manda un promemoria da sola.
> A che ora si svuota il tuo bar?
> 30 giorni gratis, disdici quando vuoi.
>
> #cartafedeltà #barista #baritaliani #piccoleimprese #ristorazione

**EN**
> 8 a.m.: not one free stool. 3 p.m.: you can hear the fridge ☕
> Same coffee, same barista. People just need a reason to come at three.
> With Timbro the stamp card lives in Apple Wallet or Google Wallet: one scan, no app. In the quiet hours you choose, stamps count double. And if someone hasn't been in for three weeks, the card reminds them by itself.
> What time does your café go quiet?
> 30 days free, cancel anytime.
>
> #loyaltycard #coffeeshopowner #cafeowner #smallbusiness #coffeebusiness

### reel-dominoes
**IT**
> Un caffè tira l’altro ☕
> Otto visite, otto timbri, un caffè gratis. La carta fedeltà sta in Apple Wallet o Google Wallet: niente carta da stampare e niente app da scaricare per i tuoi clienti.
> Quanti dei clienti di oggi torneranno domani?
> 30 giorni gratis, disdici quando vuoi.
>
> #cartafedeltà #barmilano #piccoleimprese #baristi #ristorazione

**EN**
> One coffee leads to the next ☕
> Eight visits, eight stamps, one free coffee. The loyalty card lives in Apple Wallet or Google Wallet: nothing to print, and no app for your customers to download.
> How many of today's customers will be back tomorrow?
> 30 days free, cancel anytime.
>
> #loyaltycard #coffeeshopowner #smallbusiness #cafe #coffeebusiness

### reel-three-cafes
**IT**
> Tre bar, un prezzo solo ☕☕☕
> Con il piano Pro la carta fedeltà dei tuoi locali costa 29 € al mese, fino a 3 sedi. I clienti usano la stessa carta ovunque e tu vedi quante visite fa ogni sede.
> Dalla quarta sono 9 € in più per ogni sede. Hai un solo bar? Start costa 15 €.
> 30 giorni gratis, disdici quando vuoi. Prezzi IVA esclusa.
>
> #cartafedeltà #barmilano #piccoleimprese #baristi #ristorazione

**EN**
> Three cafés, one price ☕☕☕
> On the Pro plan, a loyalty card for your cafés costs €29 a month for up to 3 locations. Customers use the same card in all of them, and you see the visits in each one.
> From the fourth, it's €9 more per location. Just the one café? Start is €15.
> 30 days free, cancel anytime. Prices exclude VAT.
>
> #loyaltycard #coffeeshopowner #smallbusiness #cafe #coffeebusiness

### post-friend
Post only after the extras are live (supabase/updates/14a-c run, site deployed).

**IT**
> I tuoi clienti abituali ti portano clienti nuovi 🤝☕
> Con "Porta un amico" ogni cliente ha un link da mandare agli amici. Quando l'amico prende il primo timbro, un timbro in più a lui e a chi l'ha invitato.
> Lo accendi tu, dalla tua area Timbro.
>
> #cartafedeltà #passaparola #barmilano #piccoleimprese #marketingperbar

**EN**
> Your regulars bring you new customers 🤝☕
> With "Bring a friend" every customer gets a link to send to friends. When the friend gets their first stamp, one more for them and one for whoever invited them.
> You switch it on in your Timbro dashboard.
>
> #loyaltycard #wordofmouth #coffeeshopowner #smallbusiness #cafemarketing

### post-double
**IT**
> Martedì pomeriggio, bar vuoto? 🕒
> Con il doppio timbro scegli giorni e ore: in quelle ore ogni visita vale due timbri. I clienti lo vedono sulla carta e passano quando c'è più posto.
> Qual è l'ora più tranquilla del tuo locale? 👇
>
> #cartafedeltà #barmilano #piccoleimprese #marketingperbar #baristi

**EN**
> Quiet Tuesday afternoon? 🕒
> With double stamps you pick the days and hours: then every visit counts as two stamps. Customers see it on their card and come in when you have room.
> What's your café's quietest hour? 👇
>
> #loyaltycard #coffeeshopowner #smallbusiness #cafemarketing #coffeeshop

### post-birthday
**IT**
> Due novità nella carta fedeltà 🎂⭐
> Il regalo di compleanno: nella settimana del compleanno la carta fa gli auguri e alla cassa il regalo si dà con un tocco, una volta l'anno.
> La recensione: dopo ogni premio la carta chiede una recensione su Google, con il link alla tua scheda.
> Entrambe le accendi tu.
>
> #cartafedeltà #recensionigoogle #barmilano #piccoleimprese #clientifedeli

**EN**
> Two new things on your loyalty card 🎂⭐
> The birthday gift: in their birthday week the card wishes them happy birthday, and at the till the gift is one tap, once a year.
> The review: after each reward the card asks for a Google review, with the link to your profile.
> You switch both on yourself.
>
> #loyaltycard #googlereviews #coffeeshopowner #smallbusiness #customerloyalty

### stamps-sheet
**IT**
> Otto timbri, disegnati a mano per le carte fedeltà 🖋️
> Punto, sole, ramo d'ulivo, fiore, stella, onda, albero e luna, chicco di caffè: ogni locale sceglie il suo, oppure usa il proprio logo.
> Quale metteresti sulla carta del tuo bar? 👇
>
> #cartafedeltà #design #illustrazione #barmilano #piccoleimprese

**EN**
> Eight stamps, drawn by hand for loyalty cards 🖋️
> Dot, sun, olive branch, flower, star, wave, tree and moon, coffee bean: every café picks its own, or uses its logo.
> Which one would you put on your café's card? 👇
>
> #loyaltycard #design #illustration #coffeeshop #smallbusiness

### stamps-inks
**IT**
> Un inchiostro per ogni locale: blu, terracotta, nero, e bianco per le carte scure 🎨
> Lo stesso timbro cambia carattere con il colore. Scegli quello che somiglia al tuo bar, e la carta diventa vostra.
>
> #cartafedeltà #design #barmilano #piccoleimprese #milano

**EN**
> One ink for every place: blue, terracotta, black, and white for dark cards 🎨
> The same stamp changes character with its colour. Pick the one that looks like your café, and the card becomes yours.
>
> #loyaltycard #design #coffeeshop #smallbusiness #branding

### carousel-places
**IT**
> Bar, pasticceria, cocktail bar, gelateria, pizzeria, salone, centro estetico 👇
> Se i tuoi clienti tornano, una carta timbri li fa tornare più spesso. Per ognuno il numero di timbri e il premio giusti.
> Il tuo locale è nella lista?
>
> #cartafedeltà #piccoleimprese #barmilano #negozidiquartiere #milano

**EN**
> Café, bakery, cocktail bar, gelato shop, pizzeria, hair salon, beauty salon 👇
> If your customers come back, a stamp card brings them back more often. Each one with the right number of stamps and the right reward.
> Is your place on the list?
>
> #loyaltycard #smallbusiness #localbusiness #coffeeshop #cafeowner

### carousel-till
**IT**
> 4 frasi da dire alla cassa, una per ogni momento 💬
> Quando paga, quando manca un timbro, nelle ore del doppio timbro e nella settimana del compleanno.
> Salvalo e mostralo a chi sta al bancone.
>
> #cartafedeltà #baristi #barmilano #piccoleimprese #marketingperbar

**EN**
> 4 things to say at the till, one for each moment 💬
> When they pay, when they're one stamp away, in the double-stamp hours and in their birthday week.
> Save it and show it to whoever is behind the counter.
>
> #loyaltycard #barista #coffeeshopowner #smallbusiness #cafemarketing

### carousel-rewards
**IT**
> Il premio fa tornare i clienti più del numero di timbri 🎁
> Una cosa vera, la specialità della casa, un upgrade, un premio da condividere. Il 10% di sconto non se lo ricorda nessuno.
> Qual è il premio del tuo locale? 👇
>
> #cartafedeltà #barmilano #piccoleimprese #marketingperbar #clientifedeli

**EN**
> The reward brings people back more than the number of stamps 🎁
> A real thing, your house special, an upgrade, one to share. Nobody remembers 10% off.
> What's your café's reward? 👇
>
> #loyaltycard #coffeeshopowner #smallbusiness #cafemarketing #customerloyalty

### carousel-setup
**IT**
> Dalla prima idea al primo timbro: 10 minuti ⏱️
> Crei la carta, colleghi il telefono della cassa con un codice, stampi il poster, e il primo cliente inquadra il QR.
> Niente app, niente lettore. 30 giorni gratis.
>
> #cartafedeltà #baristi #piccoleimprese #barmilano #milano

**EN**
> From zero to the first stamp: 10 minutes ⏱️
> Create the card, link the till's phone with a code, print the poster, and the first customer scans the QR.
> No app, no reader. 30 days free.
>
> #loyaltycard #coffeeshopowner #smallbusiness #cafeowner #newcafe

### carousel-customer-faq
**IT**
> Le 4 domande che ti faranno i clienti, con le risposte pronte 🙋
> App? Cosa devo scrivere? Chi vede i miei dati? Quanti timbri ho?
> Salvalo per il primo giorno della carta.
>
> #cartafedeltà #barmilano #piccoleimprese #baristi #milano

**EN**
> The 4 questions your customers will ask, with the answers ready 🙋
> An app? What do I fill in? Who sees my details? How many stamps do I have?
> Save it for your card's first day.
>
> #loyaltycard #coffeeshopowner #smallbusiness #cafe #customerexperience

### post-white-ink
**IT**
> Novità: l'inchiostro bianco ⚪
> Per le carte nere, blu notte, verde bosco: i timbri bianchi si vedono, e il poster prende i colori della carta.
>
> #cartafedeltà #design #barmilano #piccoleimprese #branding

**EN**
> New: white ink ⚪
> For black, midnight blue and forest green cards: white stamps stand out, and the poster takes the card's colours.
>
> #loyaltycard #design #coffeeshop #smallbusiness #branding

### post-poster-colors
**IT**
> Il poster per la cassa ha i colori della tua carta 🖨️
> Colore, timbro, logo e inchiostro arrivano dalla carta, e anche il post per Instagram. Il QR resta sempre su bianco, così si inquadra al volo.
>
> #cartafedeltà #design #barmilano #piccoleimprese #branding

**EN**
> Your till poster wears your card's colours 🖨️
> Colour, stamp, logo and ink come from the card, and so does the Instagram post. The QR code always stays on white, so it scans in a second.
>
> #loyaltycard #design #coffeeshop #smallbusiness #branding

### post-pizzeria
**IT**
> La decima margherita la offre la casa 🍕
> La carta della pizzeria: 10 timbri, una margherita gratis. Sul telefono, anche per chi ordina da asporto.
> Manda questo post alla tua pizzeria preferita 👀
>
> #cartafedeltà #pizzeria #pizza #piccoleimprese #milano

**EN**
> The tenth margherita is on the house 🍕
> The pizzeria card: 10 stamps, a free margherita. On the phone, takeaway customers too.
> Send this to your favourite pizzeria 👀
>
> #loyaltycard #pizzeria #pizza #smallbusiness #localbusiness

### post-beauty
**IT**
> Sei trattamenti, il settimo è un regalo 🌿
> La carta del centro estetico: 6 timbri, un trattamento viso gratis. E nella settimana del compleanno, un pensiero per la cliente.
>
> #cartafedeltà #centroestetico #beauty #piccoleimprese #milano

**EN**
> Six treatments, the seventh is a gift 🌿
> The beauty salon card: 6 stamps, a free facial. And in their birthday week, a little something for your client.
>
> #loyaltycard #beautysalon #skincare #smallbusiness #localbusiness

### post-stamper
**IT**
> Timbrare costa due secondi ⚡
> Il barista inquadra la carta con il telefono che ha già e tocca «Aggiungi un timbro». Niente lettore, niente app, niente coda.
>
> #cartafedeltà #baristi #barmilano #piccoleimprese #milano

**EN**
> Stamping takes two seconds ⚡
> Staff scan the card with the phone they already have and tap "Add a stamp". No reader, no app, no queue.
>
> #loyaltycard #barista #coffeeshopowner #smallbusiness #cafe

### reel-friend
**IT**
> Giulia manda il suo invito. Marco prende il primo timbro, e ne ricevono uno in più tutti e due 🤝
> Porta un amico: i tuoi clienti ti portano clienti nuovi. Lo accendi dalla tua area.
>
> #cartafedeltà #passaparola #barmilano #piccoleimprese #marketingperbar

**EN**
> Giulia sends her invite. Marco gets his first stamp, and both get one more 🤝
> Bring a friend: your regulars bring you new customers. Switch it on in your dashboard.
>
> #loyaltycard #wordofmouth #coffeeshopowner #smallbusiness #cafemarketing

### reel-double
**IT**
> Martedì alle 15 il bar è vuoto. Da adesso ogni visita vale due timbri 🕒
> Scegli tu giorni e ore: i clienti lo vedono sulla carta.
>
> #cartafedeltà #barmilano #piccoleimprese #marketingperbar #baristi

**EN**
> Tuesday, 3pm, the café is empty. From now, every visit counts as two stamps 🕒
> You pick the days and hours: customers see it on their card.
>
> #loyaltycard #coffeeshopowner #smallbusiness #cafemarketing #coffeeshop

### reel-birthday
**IT**
> È il compleanno di Giulia: la carta le fa gli auguri, e alla cassa il regalo è un tocco 🎂
> Una volta l'anno, solo se lo accendi tu.
>
> #cartafedeltà #compleanno #barmilano #piccoleimprese #clientifedeli

**EN**
> It's Giulia's birthday: her card wishes her happy birthday, and at the till the gift is one tap 🎂
> Once a year, only if you switch it on.
>
> #loyaltycard #birthday #coffeeshopowner #smallbusiness #customerloyalty

### reel-review
**IT**
> Il premio è appena stato dato, e la carta chiede una recensione ⭐
> Per 3 giorni dopo ogni premio, con il link dritto alla tua scheda Google.
>
> #cartafedeltà #recensionigoogle #barmilano #piccoleimprese #marketinglocale

**EN**
> The reward was just given, and the card asks for a review ⭐
> For 3 days after each reward, with a link straight to your Google profile.
>
> #loyaltycard #googlereviews #coffeeshopowner #smallbusiness #localbusiness

### reel-white-ink
**IT**
> Il tuo locale, il tuo inchiostro. E per le carte scure, il bianco ⚪
>
> #cartafedeltà #design #barmilano #piccoleimprese #branding

**EN**
> Your place, your ink. And for dark cards, white ⚪
>
> #loyaltycard #design #coffeeshop #smallbusiness #branding

### reel-3-facts
3D reel `tre-fatti`: `marketing/animation/timbro-tre-fatti-it.mp4`, `-en.mp4`, 37 s, with sound; `en/reel-3-facts.mp4` is the EN voice version.
Three facts from published studies, each named on screen. The cover is `marketing/animation/timbro-tre-fatti-<lang>-cover.jpg`.

Voice-over: `timbro-tre-fatti-en-voice.mp4` is the same video with a voice (ElevenLabs, Multilingual v2). To make another, generate the script below as one take with a pause between sentences, then `FFMPEG=/path/to/ffmpeg node marketing/animation/voice.js tre-fatti <it|en> voice.mp3`: it finds the 14 sentences, puts each at its moment and lowers the music under the voice.

| Video | EN | IT |
|---|---|---|
| 0:00 | Three facts about regulars that most cafés don't know. | Tre fatti sui clienti abituali che quasi nessun bar conosce. |
| 0:03.7 | Fact one. Two cards, both need eight stamps. But card B starts with two already in. | Primo fatto. Due carte, servono otto timbri. Ma la B parte con due già fatti. |
| 0:09 | Nineteen percent finish card A. Thirty-four percent finish card B. Almost double, same reward. | La A la finisce il diciannove per cento. La B il trentaquattro. Quasi il doppio, stesso premio. |
| 0:14.8 | Fact two. The closer they get to the free coffee, the more often they come back. | Secondo fatto. Più si avvicinano al caffè gratis, più spesso tornano. |
| 0:19.5 | That's why Timbro reminds them when they're one stamp away. | Per questo Timbro li avvisa quando manca un timbro. |
| 0:23 | Fact three. Winning a new customer costs five to twenty-five times more than keeping one. | Terzo fatto. Trovare un cliente nuovo costa da cinque a venticinque volte di più che tenerne uno. |
| 0:29 | The easiest customer is the one you already have. | Il cliente più facile? Quello che hai già. |
| 0:32.7 | Comment TIMBRO, and we'll send you the design of your card. | Commenta TIMBRO, e ti mandiamo il design della tua carta. |

**IT**
> 3 fatti sui clienti abituali che quasi nessun bar conosce 🧠☕
> 1. Due carte, 8 timbri per tutte e due. Quella che parte con 2 timbri già fatti la completa il 34% dei clienti, l'altra il 19% (Nunes & Drèze, 2006).
> 2. Più si avvicinano al premio, più spesso tornano (Kivetz, Urminsky & Zheng, 2006, bar della Columbia University).
> 3. Trovare un cliente nuovo costa da 5 a 25 volte di più che tenerne uno (Harvard Business Review, 2014).
> Quale ti ha sorpreso di più? 👇
>
> #cartafedeltà #clientifedeli #barmilano #marketingperbar #piccoleimprese

**EN**
> 3 facts about regulars that most cafés don't know 🧠☕
> 1. Two cards, both need 8 stamps. The one that starts with 2 stamps already in is finished by 34% of customers, the other by 19% (Nunes & Drèze, 2006).
> 2. The closer they get to the reward, the more often they come (Kivetz, Urminsky & Zheng, 2006, a Columbia University café).
> 3. Winning a new customer costs 5 to 25 times more than keeping one (Harvard Business Review, 2014).
> Which one surprised you most? 👇
>
> #loyaltycard #customerloyalty #coffeeshopowner #cafemarketing #smallbusiness

### reel-3-kinds
The isometric 3D reel with a voice-over, English only, 37 s: `en/reel-3-kinds.mp4` (a copy of `marketing/animation/timbro-tre-clienti-en-voice.mp4`, made by `tre-clienti.html`).
"Your café has 3 kinds of customers. You only see one." The regulars, the ones almost at their reward and the ghosts of the ones who slipped away; the dashboard, the 1-stamp message and the reminder bring them back. Cover: `jpg/en/reel-3-kinds-cover.jpg`. The groups, labels and messages are the product's own (dashboard "Customers who come back", "Almost at the reward", "Not back for 30 days"; reminder after 21 days); the dashboard on the phone says "Example".

Voice (ElevenLabs, one take): Your café has three kinds of customers. / You only see one. / The regulars. They come back again and again, and you know their order. / Then there are the almost-there ones: one or two stamps from a free coffee, and nobody tells them. / And the ones who slipped away. Thirty days without a visit, and nobody noticed. / Timbro shows you all three. / It tells the almost-there ones they're one stamp away. / And after three weeks, it reminds the ones who drifted off to come back. / Comment TIMBRO, and we'll send you the design of your card.
The video is timed to that take (`tre-clienti.json`); a new take means setting the times there again, rendering, then `node marketing/animation/voice.js tre-clienti en voice.mp3`.

**EN**
> Your café has 3 kinds of customers. You only see one 👀
> 🔵 The regulars: they come back, you know their order.
> 🟡 The almost-there ones: 1 or 2 stamps from a free coffee, and nobody tells them.
> ⚪ The ones who slipped away: 30 days without a visit, and nobody noticed.
> Timbro shows you all three, tells the almost-there ones when they're 1 stamp away, and after 3 weeks reminds the ones who drifted off.
> Which kind is your best customer? 👇
>
> #loyaltycard #customerloyalty #coffeeshopowner #cafemarketing #smallbusiness #cafe #coffeeshop

### reel-barista
"From behind the counter": how stamping works for the barista, English only, 33 s with the ElevenLabs voice (Roger; the time stamps the take also read aloud are left out): `marketing/animation/timbro-barista-en-voice.mp4` (made by `barista.html`, timed to the take in `barista.json`; the phones show the real Stamper screens and texts). Cover: `marketing/animation/timbro-barista-en-cover.jpg`.

**EN**
> What a loyalty card looks like from behind the counter ☕
> The customer holds up the card on their phone, the barista scans it with the café's phone and taps "Add a stamp". When the card is full, the phone says so. One more tap and the coffee is on the house.
> No app to install, no paper cards to lose. A few seconds per customer.
> Would your barista use it? 👇
>
> #loyaltycard #barista #coffeeshopowner #cafemarketing

### reel-5-customers
"Every café has these 5 customers. Which one are you?": a quiz reel in the isometric café, English only, 38 s with the ElevenLabs voice (Roger): `marketing/animation/timbro-cinque-en-voice.mp4`. Made by `marketing/animation/cinque.html` (beats in `cinque.json`). Cover: `marketing/animation/timbro-cinque-en-cover.jpg`. Built for the signals Instagram weighs most for Reels (watch time and rewatches, sends, likes) and for comments: a one-character answer (a number), a friend to tag, and TIMBRO for café owners. Posted by hand, not through `schedule.json`: do not schedule it again.

Voice (ElevenLabs, one take, only these lines): Every café has these five customers. Which one are you? / Number one forgets the loyalty card. Every single time. / Number two has nine stamps, and never claims the free coffee. / Number three carries twelve paper cards from twelve different cafés. / Number four just says "the usual", and the barista already knows. / Number five is one stamp away, and suddenly comes in every day. / So, which one are you? Comment the number. / Café owners: comment TIMBRO, and we'll send you the design of your card.

Posting it for comments: post when the account's followers are most active; in the first hour reply to every comment with a question back; pin a first comment from the account ("I'm number 3, nine paper cards in my wallet 😅 Which one are you?"); share it to the story with a quiz sticker (1 to 5) linking to the reel; send it to a few cafés and friends right away (sends are what reach non-followers).

**EN**
> Every café has these 5 customers 😅 Which one are you? Comment the number 👇
> 1️⃣ forgets the loyalty card, every single time
> 2️⃣ nine stamps, never claims the free coffee
> 3️⃣ twelve paper cards from twelve cafés
> 4️⃣ "the usual", and the barista already knows
> 5️⃣ one stamp away, and suddenly here every day
> Tag the friend who's definitely number 3 📇
>
> #coffee #cafe #coffeelover #loyaltycard #barista #coffeeshop #cafeowner #smallbusiness

### reel-1-extra-coffee
"How much is 1 extra coffee a month worth?": the math in the 3D café of tre-fatti, English (an Italian version renders from the same page with `it`), 36 s, with music: `marketing/animation/timbro-quanto-vale-en.mp4`; with the ElevenLabs voice (Roger): `timbro-quanto-vale-en-voice.mp4` (`node marketing/animation/voice.js quanto-vale en voice.mp3`). Made by `marketing/animation/quanto-vale.html` (`node marketing/animation/make.js quanto-vale en`), timed to the take in `quanto-vale.json`. Cover: `marketing/animation/timbro-quanto-vale-en-cover.jpg`. 200 regulars come back once more a month, at €4 a visit: €800 more in sales a month, €9,600 a year, against €19 a month for Timbro. On screen the numbers are marked as an example.

Voice (ElevenLabs, one take, only these lines, no times or headings): How much is one extra coffee a month worth to your café? Let's do the math. / Take a café with two hundred regulars. / If a loyalty card brings each of them back just once more a month… / …at four euros a visit, that's eight hundred euros more a month. / In a year: nine thousand six hundred euros. / And Timbro costs nineteen euros a month. / You don't need new customers. Just your regulars, once more a month. / Café owners: comment TIMBRO, and we'll send you the design of your card.

**EN**
> How much is 1 extra coffee a month worth to a café? ☕
> The math, with example numbers: 200 regulars × 1 more visit a month × €4 = €800 more in sales a month. That's €9,600 a year, and Timbro costs €19 a month.
> People come back more often as the free coffee gets closer (Kivetz, Urminsky & Zheng, 2006). A loyalty card on the phone that reminds them when they're one stamp away does exactly that.
> How many regulars does your café have? 👇
>
> #cafeowner #coffeeshopowner #smallbusiness #loyaltyprogram #cafemarketing #coffeeshop #barista

### reel-near-the-cafe
"Your phone knows when you walk past the café": the Wallet card's location notice, as a tech explainer, English (Italian renders from the same page with `it`), 35 s, with music: `marketing/animation/timbro-vicino-en.mp4` and `-it.mp4`; with the ElevenLabs voice (Roger): `timbro-vicino-en-voice.mp4`. Made by `marketing/animation/vicino.html` (`node marketing/animation/make.js vicino en`), beats in `vicino.json`. A map with the 100 m circle and the lock-screen notice, "not a text, not an email, no app", a green radar, the twist (the café doesn't watch you, the phone does the matching), Monday / Wednesday in the rain / Friday night, a stack of cafés, the Timbro mark and "Comment TIMBRO to get your own card designed". After recording the voice, set `beats` and `voice` in `vicino.json` to the take, render again, then `node marketing/animation/voice.js vicino en voice.mp3 1`.

Voice (ElevenLabs, one take, only these lines, no times or headings): You walk past a café… / …and your phone does this. / It's not a text. Not an email. And you never downloaded an app. / There's an invisible circle around the café: a hundred metres all around. / Step inside it, and the loyalty card in your phone wakes up. / But here's the twist: the café isn't watching you. / Your phone does the matching. Your location never leaves it. / Monday morning. Wednesday in the rain. Friday night. / Every time you walk past, it's a reason to come in. / Café owners: comment TIMBRO, and we'll design your own card.

**EN**
> Ever walked past a café and your phone reminded you of your free coffee? 📍☕
> That's a loyalty card in Apple Wallet. The café sets its address once, and when a customer walks within about 100 m, the card shows up on their lock screen: "2 stamps to go for a free coffee".
> No app, no texts, no emails. And the café never sees where anyone is: the phone does the matching.
> Comment TIMBRO and we'll design your café's card 👇
>
> #cafeowner #coffeeshopowner #smallbusiness #loyaltyprogram #cafemarketing #applewallet #coffeeshop

### reel-chains
"You run 11 cafés. Which one is really working?": the Chains plan and per-location numbers, a night map in 3D in the style of `vicino`, English (Italian from the same page with `it`), 37 s, with music: `marketing/animation/timbro-catene-en.mp4`; with the ElevenLabs voice (Adam Stone): `timbro-catene-en-voice.mp4`. Made by `marketing/animation/catene.html` (`node marketing/animation/make.js catene en`), beats in `catene.json`. Eleven cafés under glowing domes, one total that splits into the eleven shops, a column of visits over each, the best and the weakest, the phone with "Locations compared" and one shop's own numbers, then from €8 per location a month, 11 locations or more, a pilot first, and "Comment TIMBRO". After recording the voice, set `beats` and `voice` in `catene.json` to the take, render again, then `node marketing/animation/voice.js catene en voice.mp3 1`.

Voice (ElevenLabs, one take, only these lines, no times or headings): You run eleven cafés. / Which one is really working? / Most chains only see one number. / Timbro splits it, shop by shop. / Every till knows which café it's in. / So every visit lands in the right place. / Your best café. And the one that needs your help. / All on your phone, side by side. / Tap one, and see only its numbers: visits, customers, rewards. / From eight euros per location, a month. / For chains of eleven locations or more. / And we start with a pilot in a few of them. / Chain owners: comment TIMBRO, and we'll design your card.

**EN**
> You run 11 cafés. Which one is really working? 🏙️☕
> With Timbro every till knows which shop it's in, so every stamp lands in the right place. You see all your locations side by side: visits, customers, rewards and new members, and tap one to see only its numbers.
> Chains: from €8 per location a month, for 11 locations or more. We start with a pilot in a few of them, with setup, training and a kit for every location.
> Comment TIMBRO and we'll design your card 👇
>
> #coffeechain #franchise #multiunit #cafeowner #loyaltyprogram #retailanalytics #cafemarketing

### reel-giulia
"Giulia came in every morning": a regular stops coming, and the card's own reminder brings her back. Italian (English renders from the same page with `en`), 36 s, with music: `marketing/animation/timbro-ritorno-it.mp4`. Made by `marketing/animation/ritorno.html` (`node marketing/animation/make.js ritorno it`), beats in `ritorno.json`. Cover: `marketing/animation/timbro-ritorno-it-cover.jpg` (the reminder on the lock screen). A month on a calendar with eight morning coffees, three empty weeks counting up to 21, the reminder on the lock screen, her return (9/10 and 10/10 on the real card), the "one to go" and "reward ready" messages, "How many Giulias did you lose this year?", and "Comment TIMBRO". The messages on the phone are the product's default texts. After recording the voice, set `beats` and `voice` in `ritorno.json` to the take, render again, then `node marketing/animation/voice.js ritorno it voice.mp3 1`.

Voice (ElevenLabs, Multilingual v2, one take, only these lines): Giulia veniva ogni mattina. / Poi, per tre settimane, niente. / Al bar nessuno se n'è accorto. / La sua carta sì. / Dopo ventuno giorni, le scrive da sola. / Il giorno dopo, Giulia è di nuovo al bancone. / Le manca un timbro. / Al decimo, il caffè è offerto. / Quante Giulia hai perso quest'anno? / Timbro le avvisa per te. / Commenta TIMBRO, e ti disegniamo la tua carta.

**IT**
> Giulia veniva ogni mattina. Poi, per 3 settimane, niente ☕
> Nessuno se n'è accorto. La sua carta sì: dopo 21 giorni senza visite le ha mandato un promemoria, da sola. Il giorno dopo era di nuovo al bancone.
> Quante Giulia hai perso quest'anno? 👇
>
> #cartafedeltà #barmilano #clientifedeli #piccoleimprese #baristi

**EN**
> Giulia came in every morning. Then for 3 weeks, nothing ☕
> Nobody noticed. Her card did: after 21 days without a visit it sent her a reminder, by itself. The next day she was back at the counter.
> How many Giulias did you lose this year? 👇
>
> #loyaltycard #customerloyalty #coffeeshopowner #cafemarketing #smallbusiness

## Keep it honest

- The posts say "on the phone", not "in Apple Wallet": Wallet saving isn't switched on yet (`wallet/README.md`). Change the copy once it is.
- `reel-results` shows example data, and says so on screen.
- `tre-fatti`: fact 1 comes from a car wash's loyalty cards and the video says so; the two cards are generic, not coffee cards. The "×5–25" range is HBR's; the coins are a picture of it, not a measurement.
- `quanto-vale` (reel-1-extra-coffee): the numbers are an example and the video says so. €800 is sales, not profit. "Once more a month" is an assumption, not a study's result: Kivetz et al. is cited only for "they come more often as the free coffee gets closer".
- `vicino` (reel-near-the-cafe): the location notice works on iPhone (Apple Wallet) only; Google Wallet has no location notices for loyalty cards. iOS decides when to show it (a lock-screen suggestion near the place, about 100 m: `maxDistance` in `wallet/apple.js`), so the video says "wakes up", not "pushes". The café must switch on "Near the café" in the dashboard and save its location there. The other cafés in the stack are made up.
- `catene` (reel-chains): the eleven cafés and their numbers are made up (the neighbourhoods are Milan's). The price is "from €8" because Chains is quoted per chain with volume discounts.
- `ritorno` (reel-giulia): Giulia is made up. The reminder goes out after 21 days without a visit (`messages.remind.days` in `assets/js/config.js`), at most one per visit; the café can change the days and the words or switch it off. Her coming back the next day is the story, not a promise.
- `carousel-numbers`: the numbers are an example and the slides say so. `carousel-plans` reads its prices and extras from `assets/js/config.js`; render it again after any price change.
- `post-friend`, `post-double`, `post-birthday`: post them only once the extras are live (`supabase/updates/14a-c` run, site deployed). The visits by hour on `post-double` are an example shape and the chart says so. The extras are off until the café switches them on, and the captions say "you switch it on".
- No real café's name or logo appears. When a café agrees, make a post about them with their own numbers, as an Instagram Collab post.

### reel-praktyka-pl
Polish reel for Polish cafés: what a customer sees on their phone, from scanning the QR to the free coffee, with a neutral example card ("Twoja Kawiarnia"), 25 s, with sound: `marketing/animation/timbro-w-praktyce-pl.mp4` (copied to `en/reel-praktyka-pl.mp4` for posting). Made by `marketing/animation/timbro-pl.html` (`node marketing/animation/make.js timbro-pl pl`). Posted without the English call to action (`"cta": false`).

**EN**
> Tak wygląda karta lojalnościowa w telefonie Twojego klienta ☕📱
> Skanuje kod QR przy kasie, karta trafia do Portfela, a przy każdej kawie dostaje pieczątkę. Telefon sam przypomina, gdy brakuje jednej do nagrody.
> Bez aplikacji, bez kartoników. Pierwsze 30 dni za darmo.
> Napisz TIMBRO w komentarzu, a zaprojektujemy kartę dla Twojej kawiarni 👇
>
> #kartalojalnosciowa #kawiarnia #kawa #bydgoszcz #małybiznes

### post-blackfriday, reel-blackfriday
Black Friday 2026 (`blackfriday/`, made by `blackfriday/make.js`): 50% off for life for cafés that subscribe by 30 November. Stripe coupon applied automatically at checkout. The story (`story-blackfriday`) has no caption.

**EN**
> BLACK FRIDAY: 50% off for life ✦
> A loyalty card in Apple and Google Wallet for your café. Subscribe by 30 November and pay half price every month, for as long as you stay: Start €9.50 · Plus €19.50 · Pro €39.50 a month. 30 days free first.
>
> 🇵🇱 −50% na zawsze dla kawiarni, które dołączą do 30 listopada: Start 9,50 € · Plus 19,50 € · Pro 39,50 € miesięcznie.
> 🇮🇹 −50% per sempre per i bar che si abbonano entro il 30 novembre: Start 9,50 € · Plus 19,50 € · Pro 39,50 € al mese.
>
> Prices exclude VAT. Lowest price in the 30 days before the discount: €19 / €39 / €79 a month.
>
> #blackfriday #loyaltycard #coffeeshop #kawiarnia #bar #applewallet #googlewallet

### reel-3-facts-bf
Black Friday version of reel-3-facts (`marketing/animation/tre-fatti-bf.html`, `node marketing/animation/make.js tre-fatti-bf en`): a moving BLACK FRIDAY 50% strip on top, and the offer at the end.

**EN**
> 3 facts about regulars that most cafés don't know ☕
>
> 1️⃣ A card that starts with 2 free stamps gets finished almost twice as often.
> 2️⃣ The closer customers get to the free coffee, the more often they come.
> 3️⃣ Winning a new customer costs 5 to 25 times more than keeping one.
>
> Timbro puts your loyalty card in Apple and Google Wallet and reminds customers when one stamp is left.
>
> ✦ BLACK FRIDAY: 50% off for life for cafés that subscribe by 30 November. 30 days free first.
>
> Prices exclude VAT. Lowest price in the 30 days before the discount: €19 / €39 / €79 a month.
>
> #blackfriday #loyaltycard #coffeeshop #cafeowner #smallbusiness #applewallet #googlewallet

### reel-iso-no-app
Isometric café series 1/6 (made in Higgsfield, 4:5, 9.5 s): no app, the customer shows a QR and staff scan it.

**EN**
> No app. Just a code. 📱
> Your customer saves the loyalty card to Apple or Google Wallet in one scan. At the till they show the QR, and you scan it with a phone or tablet. No paper cards, nothing to download.
>
> ✦ Black Friday: 50% off for life for cafés that join by 30 November. 30 days free first.
>
> #loyaltycard #coffeeshop #cafeowner #applewallet #googlewallet #smallbusiness

### reel-iso-every-coffee
Isometric café series 2/6: every coffee is a stamp, the tenth is free.

**EN**
> Every coffee, a stamp. ☕
> The tenth is on the house. That's why they come back. With Timbro the stamps live in your customers' phone wallet, so the card is always with them.
>
> ✦ Black Friday: 50% off for life for cafés that join by 30 November. 30 days free first.
>
> #loyaltycard #coffeeshop #regulars #cafeowner #applewallet #smallbusiness

### reel-iso-reminder
Isometric café series 3/6: an automatic reminder to customers who haven't come back.

**EN**
> Gone 3 weeks? We remind them. 🔔
> Timbro sends an automatic message to customers who haven't visited in a while, with your café's name. No mailing list, no work for you.
>
> ✦ Black Friday: 50% off for life for cafés that join by 30 November. 30 days free first.
>
> #loyaltycard #coffeeshop #customerretention #cafeowner #applewallet #smallbusiness

### reel-iso-double-stamps
Isometric café series 4/6: double stamps in quiet hours.

**EN**
> Quiet afternoon? Double stamps. ⚡
> Pick the hours, and Timbro tells your customers that stamps count double. Fill the empty tables when you need it most.
>
> ✦ Black Friday: 50% off for life for cafés that join by 30 November. 30 days free first.
>
> #loyaltycard #coffeeshop #cafemarketing #cafeowner #applewallet #smallbusiness

### reel-iso-bring-a-friend
Isometric café series 5/6: bring a friend, both get a stamp.

**EN**
> Bring a friend. Both get stamps. 👯
> Every customer has an invite link. When their friend gets a first stamp, both get an extra one. Your regulars bring you new regulars.
>
> ✦ Black Friday: 50% off for life for cafés that join by 30 November. 30 days free first.
>
> #loyaltycard #coffeeshop #referral #cafeowner #applewallet #smallbusiness

### reel-iso-black-friday
Isometric café series 6/6: the Black Friday offer.

**EN**
> BLACK FRIDAY: 50% off for life ✦
> Subscribe by 30 November and pay half, for as long as you stay: Start €9.50 · Plus €19.50 · Pro €39.50 a month. 30 days free first.
>
> 🇵🇱 −50% na zawsze dla kawiarni, które dołączą do 30 listopada.
> 🇮🇹 −50% per sempre per i bar che si abbonano entro il 30 novembre.
>
> Prices exclude VAT. Lowest price in the 30 days before the discount: €19 / €39 / €79 a month.
>
> #blackfriday #loyaltycard #coffeeshop #kawiarnia #bar #applewallet #googlewallet

### reel-comeback
Nail salon comeback reel (3D, Blender), English voice-over. Ends with "Comment CARD" (CARD is also a reply keyword), so no TIMBRO call to action ("cta": false).

**EN**
> She said "see you in three weeks". Six weeks later, she's at the new salon down the road 💅
>
> With Timbro, your stamp card lives in her phone's Wallet, and if she's late coming back, Timbro messages her for you.
>
> Comment CARD and we'll build your card for you. 30 days free.
>
> #nailsalon #nailtech #loyaltycard #applewallet #googlewallet #salonowner

### reel-comeback-it
The same reel in Italian. The caption is in Italian, under the EN marker because the schedule's caption language is EN.

**EN**
> Ti ha detto "ci vediamo tra tre settimane". Sei settimane dopo, è nel salone nuovo in fondo alla strada 💅
>
> Con Timbro la tua tessera fedeltà vive nel Wallet del suo telefono, e se tarda a tornare, Timbro le scrive al posto tuo.
>
> Commenta CARD e creiamo noi la tua tessera. 30 giorni gratis.
>
> #nailsalon #unghie #ricostruzioneunghie #tesserafedelta #applewallet #googlewallet

### reel-barber
Pixel-art barber reel (Blender), English narrator and Marco. Ends with "Comment TIMBRO"; the caption carries its own call to action ("cta": false).

**EN**
> He said "see you in three weeks". Six weeks later, his fade's grown out and he's at the new barber across the street ✂️
>
> With Timbro, your stamp card lives in his phone's Wallet, every cut adds a stamp, and if he's late coming back, Timbro messages him for you.
>
> Comment TIMBRO and we'll build your card for you. 30 days free.
>
> #barber #barbershop #barberlife #loyaltycard #applewallet #googlewallet

### reel-barber-it
The same reel in Italian. The caption is in Italian, under the EN marker because the schedule's caption language is EN.

**EN**
> Ti ha detto "ci vediamo tra tre settimane". Sei settimane dopo, la sfumatura è cresciuta e lui è dal barbiere nuovo di fronte ✂️
>
> Con Timbro la tua tessera fedeltà vive nel Wallet del suo telefono, ogni taglio aggiunge un timbro, e se tarda a tornare, Timbro gli scrive al posto tuo.
>
> Commenta TIMBRO e creiamo noi la tua tessera. 30 giorni gratis.
>
> #barbiere #barbershop #barber #tesserafedelta #applewallet #googlewallet

### reel-inna
Inna, the perfectionist client (Blender, flat 3D), for nail salon owners. English narrator and Inna. Ends with "Comment TIMBRO"; the caption carries its own call to action ("cta": false).

**EN**
> Inna is your perfect client. 9 manicures with you, the 10th is free. Then she loses your paper stamp card... and tries the salon across the street 💅
>
> With Timbro, her card lives in her phone's Wallet and reminds her when it's time to come back. Keep your regulars yours.
>
> Comment TIMBRO and we'll build your card for you. 30 days free.
>
> #nailsalon #nails #manicure #nailtech #loyaltycard #applewallet

### reel-inna-it
The same reel in Italian. The caption is in Italian, under the EN marker because the schedule's caption language is EN.

**EN**
> Inna è la tua cliente perfetta. 9 manicure da te, la 10ª è gratis. Poi perde la tua tessera di carta... e prova il salone di fronte 💅
>
> Con Timbro la sua tessera vive nel Wallet del telefono e le ricorda quando tornare. Tieni le tue clienti fisse.
>
> Commenta TIMBRO e creiamo noi la tua tessera. 30 giorni gratis.
>
> #nailsalon #unghie #manicure #onicotecnica #tesserafedelta #applewallet

### reel-expo-ideas
"If I went to a trade fair tomorrow, I wouldn't print a single business card." 3D trade fair, three reasons, with voice-over (wizytowki-expo/reel-expo-ideas-en.mp4). The cards show a sample number.

**EN**
> If I went to a trade fair tomorrow, I wouldn't print a single business card. 📇
>
> 1. It can't get lost: one scan and my card is in their Wallet in 5 seconds.
> 2. It never goes out of date: change your number once, it updates on every phone.
> 3. The whole stand: 10 people, 10 cards, one design.
>
> From €12, once. Teams up to 10 people €59.
> Comment TIMBRO and we'll show you your card.
>
> #businesscard #tradefair #applewallet #googlewallet #networking #smallbusiness

### reel-wallet-business-card
Business cards in Apple Wallet and Google Wallet (abit.), with voice-over. No Timbro call to action ("cta": false).

**EN**
> Still handing out paper business cards? 📇
> Put your card straight into their Wallet: one scan of your QR code and your contact is saved on their phone in 5 seconds. Your logo, your colours, Apple Wallet and Google Wallet.
>
> €12 one-time, no subscription. Teams up to 10 people €59.
> Order yours: timbro.witkowskidesign.com/wizytowki
>
> #businesscard #digitalbusinesscard #applewallet #googlewallet #networking #smallbusiness

### reel-empty-table
"If I opened a café, I'd never have an empty table." Animated, with voice-over (empty-table/).

**EN**
> If I opened a café, I'd never have an empty table. ☕
> And no, not with discounts. A loyalty card in your regulars' phone: when they walk past, a message pops up. "Walking past? Your coffee is waiting." And they come back.
>
> Apple Wallet and Google Wallet, no app, no paper cards.
>
> #loyaltycard #coffeeshop #cafeowner #applewallet #smallbusiness #cafemarketing

### reel-milan-restaurant
"If I opened a restaurant in Milan" (Blender, 3D trattoria), three ideas for restaurant owners, English narrator. Ends with "Comment TIMBRO"; the caption carries its own call to action ("cta": false).

**EN**
> If I opened a restaurant in Milan, I'd never have an empty table. And I wouldn't use a single discount 🍝
>
> 1. Catch your regulars when they walk past. A message from your card in their Wallet, no app needed.
> 2. Fill the quiet nights. A stamp club, double stamps Monday to Thursday, and a reminder for anyone who hasn't been in for 3 weeks.
> 3. Never miss a birthday. One date, one message a week before, one long table.
>
> A restaurant doesn't make money per meal. It makes money per client.
>
> Comment TIMBRO and we'll build your restaurant a loyalty card for free. Know a restaurant owner? Send them this.
>
> From €15 a month, 30 days free. timbro.witkowskidesign.com
>
> #milano #ristorantimilano #restaurantowner #restaurantmarketing #loyaltycard #applewallet

### reel-milan-restaurant-it
The same reel in Italian (voice: Vittorio, ElevenLabs). The caption is in Italian, under the EN marker because the schedule's caption language is EN.

**EN**
> Se aprissi un ristorante a Milano, non avrei mai un tavolo vuoto. E senza fare un solo sconto 🍝
>
> 1. Intercetta i clienti abituali quando passano davanti. Un messaggio dalla tessera nel loro Wallet, nessuna app da scaricare.
> 2. Riempi le serate vuote. Un club dei timbri, timbri doppi dal lunedì al giovedì, e un promemoria per chi non passa da 3 settimane.
> 3. Non perdere mai un compleanno. Una data, un messaggio una settimana prima, una tavolata.
>
> Un ristorante non guadagna sul piatto. Guadagna sul cliente.
>
> Commenta TIMBRO e creiamo gratis la tessera fedeltà del tuo ristorante. Conosci un ristoratore? Mandagli questo video.
>
> Da €15 al mese, 30 giorni gratis. timbro.witkowskidesign.com
>
> #milano #ristorantimilano #ristoratori #marketingristorante #tesserafedelta #applewallet

### reel-giovedi-it
"Empty Thursday" (Blender, same style as the Milan reel; Italian, voice Vittorio from ElevenLabs, 49.6 s). Caffè Aurora is empty at 3:30 on a Thursday; the owner turns on double stamps in the Timbro app (Thursday, 15 to 18), sends one message to every customer, it lands on their Wallet card, a regular two coffees from the reward comes in with a colleague, the café fills up. Example numbers: 30 coffees × €3.50 × 4 Thursdays = €420 a month. Sources: `empty-thursday/` (`blender/cafe.py`, `compose.py`, `voiceover-it.md`). No price in the caption.

**EN**
> Il giovedì pomeriggio il tuo bar è vuoto? Non fare sconti ☕
>
> 1. Nell'app Timbro accendi i timbri doppi: solo il giovedì, dalle 15 alle 18.
> 2. Manda un messaggio a tutti i clienti. Arriva sulla loro tessera nel Wallet, nessuna app da scaricare.
> 3. Chi è a due caffè dal premio passa. E spesso si porta un collega.
>
> 30 caffè in più ogni giovedì sono €420 al mese, dal giorno più vuoto della settimana.
>
> Il giovedì non era vuoto. Mancava un motivo.
>
> Commenta TIMBRO e creiamo gratis la tessera fedeltà del tuo bar. Conosci un barista? Mandagli questo video.
>
> timbro.witkowskidesign.com
>
> #bar #caffetteria #baristi #marketingbar #tesserafedelta #applewallet

### reel-invisible-regular
"The Invisible Regular" (Blender, isometric 3D in Timbro blue, 30.5 s, English narrator Roger from ElevenLabs): Giulia came 47 times and nobody knew her name; 27% come back after a first visit, 54% after the third; full on Saturday, empty on Tuesday; 9 stamps and a double-stamp message bring her in. Sources: `marketing/blender/invisible-regular/`. Ends with "Comment TIMBRO"; the caption carries its own call to action ("cta": false).

**EN**
> Giulia came to your café 47 times this year. You never knew her name ☕
>
> 27% of new customers come back after their first visit. After the third, it's 54%. The hard part is getting them to visit two and three.
>
> Timbro puts your stamp card in their Apple or Google Wallet, no app to download. Nine stamps in, a quiet Tuesday, and her phone lights up: double stamps today. She comes in.
>
> A café doesn't lose customers. It forgets them.
>
> Comment TIMBRO and we'll design your café's loyalty card for free. Know a café owner? Send them this.
>
> timbro.witkowskidesign.com
>
> #cafeowner #coffeeshop #loyaltycard #applewallet #cafemarketing #smallbusiness
