// Google Maps search for the questionnaire (start/): visitors type their business name and pick
// the real place. Public (deploy with "Verify JWT" OFF): anyone filling in the questionnaire has
// no account yet. The key stays here. Secret: GOOGLE_MAPS_KEY (Places API (New), same as leads).
// Only browsers on the site may call it, queries are short and capped per visitor.
//   POST { action: 'search', q: 'kawiarnia lipa', lang: 'pl', session: uuid } → { places: [{ id, name, address }] }
//   POST { action: 'place', id, lang, session }  → { id, address, city, lat, lng }
// Autocomplete followed by one details call with the same session token is billed as one session.
const GKEY = Deno.env.get('GOOGLE_MAPS_KEY') ?? '';
const ORIGINS = ['https://timbro.witkowskidesign.com', 'http://localhost:8765', 'capacitor://localhost'];   // the last one: the iPhone app
const LANGS = ['it', 'en', 'pl'];

const hits = new Map<string, number[]>();   // ip → request times (per instance: a soft cap, not security)
function tooMany(ip: string) {
  const now = Date.now(), list = (hits.get(ip) ?? []).filter(t => now - t < 10 * 60_000);
  list.push(now); hits.set(ip, list);
  if (hits.size > 5000) hits.clear();
  return list.length > 120;
}

Deno.serve(async req => {
  const origin = req.headers.get('origin') ?? '';
  const cors = {
    'access-control-allow-origin': ORIGINS.includes(origin) ? origin : ORIGINS[0],
    'access-control-allow-headers': 'authorization, x-client-info, apikey, content-type', vary: 'origin'
  };
  const reply = (body: unknown, status = 200) => new Response(JSON.stringify(body), { status, headers: { ...cors, 'content-type': 'application/json' } });
  if (req.method === 'OPTIONS') return new Response('ok', { headers: cors });
  if (req.method !== 'POST' || !ORIGINS.includes(origin)) return reply({ error: 'Not allowed' }, 403);
  if (!GKEY) return reply({ error: 'Search is not set up' }, 503);
  const ip = (req.headers.get('x-forwarded-for') ?? '').split(',')[0].trim() || 'unknown';
  if (tooMany(ip)) return reply({ error: 'Too many searches, try again in a few minutes' }, 429);

  let b: any = {};
  try { b = await req.json(); } catch { return reply({ error: 'Bad request' }, 400); }
  const lang = LANGS.includes(b.lang) ? b.lang : 'en';
  const session = /^[0-9a-f-]{36}$/i.test(b.session ?? '') ? b.session : undefined;
  const headers = { 'content-type': 'application/json', 'X-Goog-Api-Key': GKEY };

  if (b.action === 'search') {
    const q = String(b.q ?? '').replace(/\s+/g, ' ').trim().slice(0, 80);
    if (q.length < 2) return reply({ places: [] });
    const r = await fetch('https://places.googleapis.com/v1/places:autocomplete', {
      method: 'POST', headers, signal: AbortSignal.timeout(6000),
      body: JSON.stringify({ input: q, languageCode: lang, sessionToken: session, includeQueryPredictions: false })
    });
    if (!r.ok) return reply({ error: 'Search failed' }, 502);
    const places = ((await r.json()).suggestions ?? [])
      .map((s: any) => s.placePrediction).filter(Boolean)
      .filter((p: any) => (p.types ?? []).includes('establishment') || (p.types ?? []).includes('point_of_interest'))
      .slice(0, 6)
      .map((p: any) => ({ id: p.placeId, name: p.structuredFormat?.mainText?.text ?? p.text?.text ?? '', address: p.structuredFormat?.secondaryText?.text ?? '' }));
    return reply({ places });
  }

  if (b.action === 'place') {
    const id = String(b.id ?? '');
    if (!/^[A-Za-z0-9_-]{10,300}$/.test(id)) return reply({ error: 'Bad place' }, 400);
    const u = new URL(`https://places.googleapis.com/v1/places/${id}`);
    u.searchParams.set('languageCode', lang);
    if (session) u.searchParams.set('sessionToken', session);
    const r = await fetch(u, { headers: { ...headers, 'X-Goog-FieldMask': 'id,formattedAddress,addressComponents,location' }, signal: AbortSignal.timeout(6000) });
    if (!r.ok) return reply({ error: 'Place not found' }, 502);
    const p = await r.json();
    const comp = (type: string) => (p.addressComponents ?? []).find((c: any) => (c.types ?? []).includes(type))?.longText ?? '';
    return reply({ id: p.id, address: p.formattedAddress ?? '', city: comp('locality') || comp('postal_town') || comp('administrative_area_level_3') || comp('administrative_area_level_2'),
      lat: p.location?.latitude ?? null, lng: p.location?.longitude ?? null });
  }
  return reply({ error: 'Unknown action' }, 400);
});
