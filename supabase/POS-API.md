# Timbro POS API

An API for till systems (POS): the till scans the customer's Timbro card and adds stamps itself, without the Stamper page.
Code: [functions/pos/index.ts](functions/pos/index.ts).

**PL, w skrócie:** kasa skanuje kartę klienta (kod QR w Apple lub Google Wallet to 6 znaków, np. `UKAFM6`), wysyła go do Timbro i dodaje pieczątkę, np. po zamknięciu paragonu. Klucz dla kasy tworzy się raz kodem z zakładki „Kasa” w panelu właściciela. Klucz to zwykłe „urządzenie” kawiarni: widać go na liście telefonów i tam się go usuwa.

## Setup (once, Witkowski Design)

Supabase → **Edge Functions → Deploy a new function → Via Editor**: name `pos`, paste [functions/pos/index.ts](functions/pos/index.ts), **Deploy**. Then in the function's settings turn **Enforce JWT verification off** (a till has no Supabase login; the key is checked by the database).
No secrets are needed: it uses the public anon key and the same database functions as the Stamper. Optional secret: `WALLET_API` (default `https://timbro-wallet.onrender.com`).

## Basics

- One URL, every call is `POST` with a JSON body:
  `https://xchpnvadjxonhnknywis.supabase.co/functions/v1/pos`
- Header `Content-Type: application/json`.
- Every action except `link` needs the till's key in the header `X-Timbro-Key: <key>` (or `Authorization: Bearer <key>`).
- The customer code is what the card's QR code contains: 6 letters and digits, e.g. `UKAFM6` (lower case is accepted). It is also printed under the QR code.
- Keep the key on the till's server side if you can. Anyone with the key can stamp cards of that café.

## 1. Get a key (once per till)

The café owner opens their dashboard, section **Till** (“Kasa”), and creates a link code (8 characters). The till sends it once:

```json
POST /functions/v1/pos
{ "action": "link", "linkCode": "AB7K2M9Q", "name": "Till 1 Main St" }
```
```json
200 { "key": "…", "business": "Cukiernia Sowa" }
```

Save `key`. The till now appears in the owner's list of phones with that name; deleting it there stops the key.
A link code works once and expires; ask the owner for a new one if it fails.

## 2. Look up a card

```json
{ "action": "lookup", "code": "UKAFM6" }
```
```json
200 {
  "code": "UKAFM6", "name": "Anna Kowalska",
  "stamps": 6, "stampsNeeded": 8, "full": false,
  "rewardsReceived": 1, "reward": "kawa gratis",
  "birthdayGiftDue": false,
  "lastVisit": "2026-12-20T09:14:03.000Z",
  "card": { "id": "sowa", "title": "Słodka karta", "business": "Cukiernia Sowa" }
}
```

## 3. Add stamps

```json
{ "action": "stamp", "code": "UKAFM6", "stamps": 1 }
```
`stamps` is optional (default 1, at most 10), e.g. one per coffee on the receipt.
The answer is the card after the stamps, plus:
```json
"extra": { "stampsGiven": 2, "unused": 0, "double": false, "friendRewarded": false }
```
- A full card takes no more stamps: what didn't fit is in `unused`. When `full` is `true`, show the cashier “Give the reward”.
- `double`: the café's double-stamp hours were on, the customer got one more.
- `friendRewarded`: the customer's first stamp after a friend's invite; both got one more.
- The customer's Wallet card updates by itself a few seconds later.

**Send each stamp once.** If the connection drops before the answer, call `lookup` and compare `stamps` before trying again.

## 4. Other actions

| Action | Body | What it does |
|---|---|---|
| `redeem` | `{ "action": "redeem", "code": "UKAFM6" }` | The reward is given; the card starts again from 0. Only when `full` is `true`. |
| `undo` | `{ "action": "undo", "code": "UKAFM6" }` | Takes one stamp off (a mistake at the till). |
| `gift` | `{ "action": "gift", "code": "UKAFM6" }` | Gives the birthday gift. Only when `birthdayGiftDue` is `true`. |

## Errors

The answer has an HTTP status, a stable `error` code for programs and a `message` for people:

| Status | `error` | Meaning |
|---|---|---|
| 400 | `bad_json`, `bad_action`, `bad_code`, `bad_stamps`, `bad_request` | The request is wrong. |
| 401 | `no_key`, `bad_key` | No key, or the key was removed by the owner. Link the till again. |
| 401 | `bad_link_code` | The link code expired or was already used. |
| 402 | `plan_required` | The café hasn't chosen a plan yet. |
| 404 | `not_found` | No card with that code at this café (a card of another café, or a typo). |
| 409 | `not_allowed` | E.g. `redeem` on a card that isn't full, or `gift` when no gift is due. |
| 500 | `error` | Try again. |

## Example (curl)

```bash
curl -s https://xchpnvadjxonhnknywis.supabase.co/functions/v1/pos \
  -H 'content-type: application/json' -H "X-Timbro-Key: $KEY" \
  -d '{"action":"stamp","code":"UKAFM6","stamps":1}'
```

## Notes

- Gift cards (codes starting with `G`, 10 characters) are not in this API yet.
- Each key belongs to one café (business): codes from another café's cards answer `not_found`.
- Stats per location work as for phones: the key is a device of the café.
