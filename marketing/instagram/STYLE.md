# The one style: "The crew"

Every reel from now on is an episode with the same little crew in blue and white. One look, one cover, one rhythm.
Research read on 27 December 2026; sources at the end. Nothing here guarantees a viral reel: it removes the things that hold one back.

## What the research says

| Finding | How sure | What we do |
|---|---|---|
| Watch time, likes and sends count most; sends matter a little more for people who don't follow you | Instagram's head, January 2025. No official weights exist: "sends are worth 5 likes" is not confirmed | One reason to send it to another café owner in every film |
| Under 3 minutes, length hardly changes views | Two studies that compare each account with itself (7,200 and 991 reels). A 9.8 million reel brand study sees the best results at 45 to 60 s, but doesn't compare like with like | 25 to 45 s by default; one in four at 45 to 60 s, as a test |
| Over 3 minutes a reel is not recommended to new people | Instagram's Help Center | Never |
| Handmade, toy and clay looks were the ad style of 2026 (Apple, Levi's, e.l.f., Geico) | Trade press, opinions and examples, no reach numbers | Toy world, real materials, small imperfections. Never claim it is handmade or real stop motion |
| Micro stories with a twist, loops, and "real but impossible" spread in 3D | A 3D studio's opinion | One joke, one giant thing, an end that meets the start |
| Making-of clips can beat the ad itself | Creative directors' experience | One making-of per film |
| Original posts are favoured over reposts | Instagram's head | Only our own pictures, no other app's watermark |

We found no study that compares animation styles with each other. The choice of the toy crew is our judgement.

## Short jokes (a test, from 31 December 2026)

Aubrium looked at more than 800 café reels that travelled (November 2026): barista and customer sketches went furthest for their account's size, two thirds asked for nothing, and a little text on screen did better than a lot. Highviz (346 reels) saw 66% watched under 15 seconds and 22% between 30 and 60. Neither compares 3D with real video, so we test it: six reels, three with the crew and three filmed on a phone in a real café.

- 10 to 15 seconds, one moment every barista knows, one twist. No voice: quotes on screen and real café sounds.
- Nothing is sold. No "Comment TIMBRO", no price. The name Timbro is small, in the last second only.
- The caption is one line and one question people like to answer.
- After 7 days keep the kind that wins. The rules below stay for the longer films. First one: `marketing/blender/somewhere/`.

## The film

1. **The cast.** The crew: blue cap with the Timbro logo, white shirt with a blue collar, plain blue apron, navy trousers. The logo is on the cap only, never on the tummy. Neat and professional, faces always visible under the cap. Same five people every time (`from crew import worker`, `marketing/blender/toykit/crew.py`). Customers wear plain warm colours, never blue, no cap.
2. **The idea.** One café owner's problem, one joke, one giant thing (a stamp, a clock, a cake).
3. **The first second.** Something is already moving and the question is on screen. No logo, no intro.
4. **A change every 2 to 3 seconds:** new shot, new action or a new surprise.
5. **The pay-off at two thirds,** with a sound that lands on the same frame.
6. **The end:** logo, "30 days free", "Comment TIMBRO", 4 seconds at most.
7. **Movement:** quick start, soft stop, a small squash on landing. From the birthday film on: 30 pictures a second with motion blur (`TWOS = 1`, `BLUR = .5` in `cut.py`), figures with elbows, knees, blinking eyes and talking mouths (`marketing/blender/toykit/actor.py`).
8. **Sets:** a real place full of things, never an empty one-colour studio (that is for the covers). The tiny crew works on the counter among full-size objects (`marketing/blender/toykit/counter.py`).
9. **Light tells the story:** lamps, the neon cup, string lights, phone screens, candles and alarms are the light, and something in it changes in every shot, on the spoken word (`rig()`, `flick()` in `counter.py`). Never a flat, even light.
10. **Words:** Archivo wide, two lines at most, 3 to 6 words, one word in the accent colour, each word when it is said. It must work with the sound off.
11. **Safe area:** no words in the top 269 px, the bottom 672 px, or 65 px from the sides (Meta's rule for ads; `reel.py` keeps the top by itself).
12. **Sound:** one warm voice, one tune, real little noises. Around -14.5 LUFS.

## The cover

- One flat colour, the crew, **one giant thing**. Nothing else.
- Two short lines, always the same size and place (Archivo wide 116 px, from 315 px down). Too long? Fewer words, never smaller letters: `title.py` refuses it.
- Colours in turn: **yellow, mint, lilac** (never blue: the crew wears it). The profile shows three posts a row, so each column keeps one colour while only reels in this order are posted. A photo or carousel in between shifts the columns; post three together to keep them.
- The grid cuts 240 px at the top and bottom: title, faces and the giant thing stay inside.

Make one: add a line to `marketing/blender/covers/grounds.py` and a scene to `scene.py`, then

    cd marketing/blender/covers
    /opt/bpy5/bin/python scene.py NAME --at 0 out/final --pct 100 --samples 48
    python3 title.py

`out/grid.jpg` shows the profile grid. Finished covers live in `marketing/instagram/covers/` (twelve so far, English). The phone film of 28 December 2026 keeps its own cover, a picture from the film (`en/reel-inside-phone-cover.png`), and its first crew in yellow hats.
`node make.js` redraws the old flat covers in `en/` and `it/`: the crew covers are the ones in `covers/`.

## The night look

Since 2 January 2027 the owner wants reels "darker, with lights, more realistic, not like for kids". New films start from `marketing/blender/night`: night, rain, wet ground that mirrors, neon in our blue against warm amber, real-looking things, no toy people. Covers are a dark picture from the film with a white line and an amber line. The toy crew and the yellow, mint and lilac covers below stay for the films already made.

## Three openings: every new reel is a test

Until the account has about 200 followers Instagram offers no trial reels: post the three openings as normal reels, one a day, and compare their Insights after a week.

One film, three first sentences, posted as Instagram **trial reels** (only people who don't follow us see them, and they stay off the profile). The winner is then shared with everyone.

1. **Make three openings of 2.5 to 4 seconds**; everything after them is identical, so only the first sentence is tested. One of each kind: a *story* ("If I opened a car wash..."), a *loss* ("Your best customer just drove to another car wash."), a *surprise* ("Paper loyalty cards don't survive a car wash."). The opening has its own picture, moving from the first frame. Never a claim we can't prove. How: `OPEN=story|drove|paper` in `marketing/blender/night` (`voice.py`, `cut.py`, `finish.py`).
2. **Post all three the same day**, a few minutes apart, each with `"trial": "test-name"` in `schedule.json`. If Instagram refuses a trial, the bot doesn't post it as a normal reel. Change the order from test to test: near copies may get less reach, and then the last one would always lose.
3. **Wait 72 hours after the last one.** `trials.js` compares them in `trials.json` (best = 100; the real numbers stay out of this public repository). A winner has at least 1.5 times the views of the second, and 300 views or more. Otherwise there is none: pick by watch time and shares, or call it a draw.
4. **Share the winner in the app**: open it, View insights, Share to everyone. Instagram has no way to do this from our bot. The other two stay trials.
5. **Write down what won** in the table below, and start the next film from it.

| Test | Openings | Winner | What we learned |
|---|---|---|---|
| night-wash | story, loss, surprise | not posted yet | |

Three reels are a hint, not proof: believe a kind of opening when it has won in several tests.

## Is it working?

After 7 days write down for each reel: average watch time, sends, saves, reach among people who don't follow. Compare each with our own last ten reels, not with other accounts. Keep what beats the middle one twice.

## Sources

- Ranking: https://buffer.com/resources/instagram-algorithms/
- Length: https://www.sociable.how/blog/best-length-for-instagram-reels-engagement , https://instapect.com/blog/instagram-reel-length , https://www.socialinsider.io/blog/instagram-reels-length/
- Handmade look: https://www.marketingbrew.com/stories/why-2026-was-the-year-of-the-handmade-ad
- 3D formats: https://www.anka3danimation.com/en/3d-animation-social-media-trends/
- Safe area and crop: https://zeroshotstudio.com/journal/instagram-reels-safe-zones-and-export-settings/
