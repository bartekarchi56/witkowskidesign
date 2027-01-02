// Which opening won? The versions of one test go out on the same day; 72 hours after the last one this reads the
// numbers of all of them once and names the winner. Run by .github/workflows/instagram.yml.
//   node marketing/instagram/trials.js
// trials.json keeps only comparisons (the best = 100), never the real numbers: this repository is public.
// The key needs the "instagram_business_manage_insights" permission. Without it this says so and changes nothing else.
const fs = require('fs'), path = require('path');
const DIR = __dirname, AGE = 72 * 36e5;
const API = (process.env.IG_API_BASE || 'https://graph.instagram.com/v21.0').replace(/\/$/, ''), TOKEN = process.env.IG_ACCESS_TOKEN || '';
const file = (env, name) => process.env[env] || path.join(DIR, name), read = f => fs.existsSync(f) ? JSON.parse(fs.readFileSync(f, 'utf8')) : {};
const schedule = read(file('IG_SCHEDULE', 'schedule.json')), posted = read(file('IG_POSTED', 'posted.json')), OUT = file('IG_TRIALS', 'trials.json'), results = read(OUT);
const now = process.env.IG_NOW ? Date.parse(process.env.IG_NOW) : Date.now();
// a version is clearly ahead with 1.5 times the views of the next one, and enough people to believe it
const CLEAR = 1.5, ENOUGH = 300;

async function insights(id) {
  const r = await fetch(`${API}/${id}/insights?` + new URLSearchParams({ metric: 'views,shares,ig_reels_avg_watch_time', access_token: TOKEN }));
  const j = await r.json().catch(() => ({}));
  if (!r.ok || j.error) throw new Error((j.error && j.error.message) || r.status);
  return Object.fromEntries(j.data.map(m => [m.name, Number((m.values && m.values[0] && m.values[0].value) ?? (m.total_value && m.total_value.value) ?? 0)]));
}
(async () => {
  const tests = {};
  for (const p of (schedule.posts || []).filter(p => p.trial)) (tests[p.trial] ||= []).push({ ...p, ...posted[`${p.at}|${p.post}|${p.type}`] });
  for (const [name, posts] of Object.entries(tests)) {
    if (results[name]) continue;
    const went = posts.filter(p => p.id);
    if (posts.some(p => !p.id && !p.skipped) || went.length < 2) continue;
    if (went.some(p => now - Date.parse(p.postedAt) < AGE)) continue;
    if (!TOKEN) { console.log('Instagram is not connected yet (IG_ACCESS_TOKEN secret).'); return; }
    try {
      const got = [];
      for (const p of went) { const v = await insights(p.id); got.push({ post: p.post, v }); }
      got.sort((a, b) => b.v.views - a.v.views);
      const top = k => Math.max(1, ...got.map(g => g.v[k] || 0)), clear = got[0].v.views >= ENOUGH && got[0].v.views >= CLEAR * got[1].v.views;
      results[name] = { readAt: new Date(now).toISOString(), winner: clear ? got[0].post : null, versions: got.map(g => ({ post: g.post, views: Math.round(100 * g.v.views / top('views')), watchTime: Math.round(100 * (g.v.ig_reels_avg_watch_time || 0) / top('ig_reels_avg_watch_time')), shares: Math.round(100 * (g.v.shares || 0) / top('shares')) })) };
      fs.writeFileSync(OUT, JSON.stringify(results, null, 2) + '\n');
      console.log(clear ? `Test "${name}": ${got[0].post} won. In the Instagram app: open it, View insights, Share to everyone.` : `Test "${name}": no clear winner.`);
    } catch (e) { console.log(`Test "${name}" can't be read yet: ${e.message}`); }
  }
})();
