// Timbro POS API: lets a till system (POS) find a customer's card and add stamps, without the Stamper page.
// Documentation for the people who connect a till: supabase/POS-API.md.
//
//   POST https://<project>.supabase.co/functions/v1/pos      body: JSON, response: JSON
//   { "action": "link",   "linkCode": "AB7K2M9Q", "name": "Till 1" }  → { key }   (once, the owner's link code from "Till")
//   { "action": "lookup", "code": "UKAFM6" }                          → the customer and their card
//   { "action": "stamp",  "code": "UKAFM6", "stamps": 1 }            → after the stamp(s)
//   { "action": "undo",   "code": "UKAFM6" }                          → one stamp taken off
//   { "action": "redeem", "code": "UKAFM6" }                          → reward given, the card starts again
//   { "action": "gift",   "code": "UKAFM6" }                          → birthday gift given
// Every action but "link" needs the key, in the header  X-Timbro-Key: <key>  (or Authorization: Bearer <key>).
//
// A key is a linked till device, the same as a cashier's phone: it shows in the owner's list of phones and is
// removed there. So this function holds no secrets and calls the same database functions as the Stamper page
// (stamper_lookup, stamper_stamp, ...), with the public anon key; the database checks the key and the café.
// After a change it wakes the customer's Wallet card through the wallet server (POST /notify), like the Stamper.
// Deploy with "Verify JWT" OFF (a till has no Supabase login; the key is checked by the database).
import { createClient } from 'npm:@supabase/supabase-js@2';

const db = createClient(Deno.env.get('SUPABASE_URL')!, Deno.env.get('SUPABASE_ANON_KEY')!, { db: { schema: 'timbro' } });
const WALLET = (Deno.env.get('WALLET_API') || 'https://timbro-wallet.onrender.com').replace(/\/$/, '');
const SITE = (Deno.env.get('SITE_ORIGIN') || 'https://timbro.witkowskidesign.com').replace(/\/$/, '');

const CORS = {
  'access-control-allow-origin': '*',
  'access-control-allow-headers': 'content-type, x-timbro-key, authorization, apikey, x-client-info',
  'access-control-allow-methods': 'POST, OPTIONS'
};
const reply = (status: number, body: unknown) => new Response(JSON.stringify(body), { status, headers: { ...CORS, 'content-type': 'application/json' } });
// Errors carry a stable "error" code for programs and a "message" for people.
const fail = (status: number, error: string, message: string) => reply(status, { error, message });

const CODE = /^[A-Z0-9]{6}$/;
const MAX_STAMPS = 10;

// The answer for one customer: what a till needs, in plain names.
function shape(r: any, extra?: any) {
  const c = r.customer, k = r.card;
  return {
    code: c.id,
    name: c.name,
    stamps: c.stamps,
    stampsNeeded: k.stampsNeeded,
    full: c.stamps >= k.stampsNeeded,
    rewardsReceived: c.redeemed,
    reward: k.reward,
    birthdayGiftDue: Boolean(c.birthday && k.messages && k.messages.birthday && k.messages.birthday.on),
    lastVisit: c.lastVisit ? new Date(c.lastVisit).toISOString() : null,
    card: { id: k.id, title: k.title, business: k.business },
    ...(extra ? { extra } : {})
  };
}

// Database errors → an HTTP status and a code.
function dbError(e: any) {
  const msg = String((e && e.message) || e || 'Error');
  if (e && e.code === '28000') return fail(401, 'bad_key', msg);
  if (e && e.code === 'P0002') return fail(404, 'not_found', 'No customer with that code at this café.');
  if (/PLAN_REQUIRED/.test(msg)) return fail(402, 'plan_required', 'The café needs to choose a plan first.');
  if (e && e.code === 'P0001') return fail(409, 'not_allowed', msg);
  console.log('pos:', msg);
  return fail(500, 'error', 'Something went wrong. Try again.');
}

async function rpc(fn: string, args: Record<string, unknown>) {
  const { data, error } = await db.rpc(fn, args);
  if (error) throw error;
  return data;
}

// The stamp is already saved; the Wallet card catches up. The wallet server only answers our own site's
// Origin (ALLOWED_ORIGINS), and waitUntil keeps the function alive until it has answered.
function wake(key: string, code: string) {
  const job = fetch(WALLET + '/notify', { method: 'POST', headers: { 'content-type': 'text/plain', origin: SITE }, body: JSON.stringify({ token: key, code }) })
    .then(async r => { if (!r.ok) console.log('pos wallet:', r.status, (await r.text()).slice(0, 200)); })
    .catch(e => console.log('pos wallet:', String(e && e.message || e)));
  const rt = (globalThis as any).EdgeRuntime;
  if (rt && rt.waitUntil) rt.waitUntil(job);
}

export async function handle(req: Request): Promise<Response> {
  if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: CORS });
  if (req.method !== 'POST') return fail(405, 'method', 'Use POST with a JSON body.');
  let body: any;
  try { body = await req.json(); } catch { return fail(400, 'bad_json', 'The body must be JSON.'); }
  const action = String(body.action || '');

  if (action === 'link') {
    const linkCode = String(body.linkCode || '').trim().toUpperCase();
    if (!linkCode) return fail(400, 'bad_request', 'Send linkCode: the code from the owner\'s "Till" section.');
    try {
      const r = await rpc('device_link', { p_code: linkCode, p_name: String(body.name || 'POS').slice(0, 40) });
      return reply(200, { key: r.token, business: r.business });
    } catch (e: any) {
      if (e && e.code === '28000') return fail(401, 'bad_link_code', String(e.message));
      return dbError(e);
    }
  }

  const auth = req.headers.get('x-timbro-key') || (req.headers.get('authorization') || '').replace(/^Bearer\s+/i, '');
  const key = auth.trim();
  if (!key) return fail(401, 'no_key', 'Send the key in the X-Timbro-Key header.');
  const code = String(body.code || '').trim().toUpperCase();
  if (!CODE.test(code)) return fail(400, 'bad_code', 'code must be the 6 letters and digits on the card (its QR code).');

  try {
    switch (action) {
      case 'lookup': {
        const r = await rpc('stamper_lookup', { p_token: key, p_code: code });
        return r ? reply(200, shape(r)) : fail(404, 'not_found', 'No customer with that code at this café.');
      }
      case 'stamp': {
        const n = body.stamps === undefined ? 1 : Number(body.stamps);
        if (!Number.isInteger(n) || n < 1 || n > MAX_STAMPS) return fail(400, 'bad_stamps', `stamps must be a whole number from 1 to ${MAX_STAMPS}.`);
        // One call per stamp, so double-stamp hours and friend bonuses work as on the Stamper.
        // A full card takes no more stamps: the rest is reported as "unused".
        let r: any = null, given = 0, double = false, friends: string[] = [];
        for (let i = 0; i < n; i++) {
          if (r && r.customer.stamps >= r.card.stampsNeeded) break;
          r = await rpc('stamper_stamp', { p_token: key, p_code: code, p_delta: 1 });
          given++;
          if (r.extra && r.extra.double) double = true;
          if (r.extra && r.extra.friend) friends.push(r.extra.friend);
        }
        wake(key, code); friends.forEach(f => wake(key, f));
        return reply(200, shape(r, { stampsGiven: given, unused: n - given, double, friendRewarded: friends.length > 0 }));
      }
      case 'undo': {
        const r = await rpc('stamper_stamp', { p_token: key, p_code: code, p_delta: -1 });
        wake(key, code);
        return reply(200, shape(r));
      }
      case 'redeem': {
        const r = await rpc('stamper_redeem', { p_token: key, p_code: code });
        wake(key, code);
        return reply(200, shape(r));
      }
      case 'gift': {
        const r = await rpc('stamper_gift', { p_token: key, p_code: code });
        wake(key, code);
        return reply(200, shape(r));
      }
      default:
        return fail(400, 'bad_action', 'action must be one of: link, lookup, stamp, undo, redeem, gift.');
    }
  } catch (e) { return dbError(e); }
}

if (typeof Deno !== 'undefined' && (Deno as any).serve) Deno.serve(handle);
