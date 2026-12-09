# Milan restaurant reel: ElevenLabs script (one generation, about 72 s)

Paste the block below as is. The break tags hold the pauses between scenes; I place each phrase on its moment afterwards.

```
If I opened a restaurant in Milan, I'd never have an empty table. And not with discounts. <break time="0.6s" />
Three ideas. Here's the first. <break time="0.8s" />
A regular walks past at lunch. His phone lights up: <break time="0.3s" /> "Passing by? Your table is ready, the pasta is on." <break time="0.4s" /> He never downloaded an app. The message comes from your loyalty card, sitting in his Wallet next to his bank cards. <break time="0.4s" /> Ten extra lunches a week at twenty euros: <break time="0.3s" /> eight hundred euros a month. <break time="1.0s" />
Second: a stamp club for the quiet nights. Ten stamps, one free dessert, and double stamps Monday to Thursday. Friday fills itself. <break time="0.4s" /> And if a regular hasn't been in for three weeks, Timbro reminds them. <break time="0.4s" /> A hundred regulars, one extra visit a month, twenty-five euros a head: <break time="0.3s" /> two thousand five hundred euros a month. Extra. <break time="1.0s" />
Third: birthdays. When a client gets the card, ask for one date. A week before, one message: <break time="0.3s" /> "Marco, your birthday's next Friday. Bring the gang, the cake's on us." <break time="0.4s" /> Five hundred clients is about forty birthdays a month. Ten celebrate with you, seven people each, twenty-five euros a head: <break time="0.3s" /> one thousand seven hundred and fifty euros a month. <break time="1.0s" />
A restaurant doesn't make money per meal. <break time="0.4s" /> It makes money per client. <break time="1.0s" />
Comment TIMBRO and we'll build your restaurant a loyalty card for free. <break time="0.4s" /> Know a restaurant owner? Send them this.
```

| Scene | Starts at | Max length | Line |
|---|---|---|---|
| Hook | 0.0 s | 4.5 s | If I opened a restaurant in Milan... not with discounts. |
| Bridge | 4.5 s | 2 s | Three ideas. Here's the first. |
| Walk-past | 6.5 s | 16 s | A regular walks past at lunch... eight hundred euros a month. |
| Stamp club | 23 s | 19 s | Second: a stamp club... Extra. |
| Birthdays | 42 s | 16 s | Third: birthdays... one thousand seven hundred and fifty euros a month. |
| Punchline | 58 s | 5 s | A restaurant doesn't make money per meal. It makes money per client. |
| CTA | 63 s | 9 s | Comment TIMBRO... Send them this. |

Settings: calm male voice (Roger), stability about 50, similarity about 75, style about 15. If the whole read is over 75 s, set speed to 1.05 to 1.1.

## Recorded take (voice-en.mp3, Wyman)

75.5 s as read. Sped up 4% and padded with 2 s of silence for the end card: `voice-en-final.wav`, 74.6 s (`ffmpeg -i voice-en.mp3 -af "atempo=1.04,apad=pad_dur=2" voice-en-final.wav`). The voice sets the timing; cut the clips to these scenes:

| Scene | From | To | Length |
|---|---|---|---|
| Hook | 0.0 s | 4.9 s | 4.9 s |
| Bridge | 5.4 s | 7.2 s | 1.8 s |
| Walk-past | 7.6 s | 23.5 s | 15.9 s |
| Stamp club | 24.0 s | 41.4 s | 17.5 s |
| Birthdays | 41.9 s | 62.3 s | 20.4 s |
| Punchline | 62.8 s | 66.3 s | 3.6 s |
| CTA | 66.7 s | 72.6 s | 5.8 s, then 2 s end card |

Scene borders come from the pauses and the word count of each part, not from listening.
