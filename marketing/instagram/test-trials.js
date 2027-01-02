// Tests the trial reels against a small fake Instagram: posted as trials, never as normal reels, comments answered, a winner after 72 hours.
//   node marketing/instagram/test-trials.js
const http = require('http'), fs = require('fs'), os = require('os'), path = require('path'), assert = require('assert'), { execFile } = require('child_process');
const made = [], dms = []; let n = 0, refuse = false, views = {}, noPermission = false;
const api = http.createServer((q, r) => { let b = ''; q.on('data', c => b += c); q.on('end', () => {
  const u = new URL(q.url, 'http://x'), p = Object.fromEntries(new URLSearchParams(q.method === 'GET' ? u.search : b)), send = (j, c = 200) => { r.writeHead(c); r.end(JSON.stringify(j)); }, at = u.pathname;
  if (at === '/me') return send({ user_id: '123', username: 'timbro.test' });
  if (q.method === 'POST' && at === '/123/media') { if (refuse && p.trial_params) return send({ error: { message: 'not eligible for trial reels' } }, 400); made.push(p); return send({ id: 'c' + ++n }); }
  if (at === '/123/media_publish') return send({ id: 'm' + n });
  if (at === '/123/media') return send({ data: [] });                          // the list leaves the trials out
  if (at === '/123/messages') { dms.push(p); return send({ id: 'x' }); }
  if (at.endsWith('/comments')) return send({ data: at === '/m2/comments' ? [{ id: 'k1', text: 'TIMBRO', username: 'anna', timestamp: new Date().toISOString() }] : [] });
  if (at.endsWith('/insights')) return noPermission ? send({ error: { message: 'missing permission' } }, 400) : send({ data: [['views', views[at.slice(1, 3)]], ['shares', 4], ['ig_reels_avg_watch_time', 5000]].map(([name, value]) => ({ name, values: [{ value }] })) });
  send({ status_code: 'FINISHED' });
}); }).listen(0, async () => {
  const d = fs.mkdtempSync(path.join(os.tmpdir(), 'tr-')), f = x => path.join(d, x), R = ['reel-inside-phone', 'reel-barber', 'reel-milan-restaurant'], day = new Date(Date.now() - 864e5 / 2);
  const local = ms => new Intl.DateTimeFormat('sv-SE', { timeZone: 'Europe/Rome', dateStyle: 'short', timeStyle: 'short' }).format(ms);
  const plan = (at, list = R) => fs.writeFileSync(f('s'), JSON.stringify({ timezone: 'Europe/Rome', lang: 'en', captions: ['en'], commentReply: { keyword: 'TIMBRO', message: 'hi' }, posts: list.map((post, i) => ({ at: at(i), post, type: 'reel', trial: 't1' })) }));
  const noon = `${local(Date.now()).slice(0, 10)} 12:0`; plan(i => noon + i);
  const env = { ...process.env, IG_ACCESS_TOKEN: 'tok', IG_API_BASE: `http://localhost:${api.address().port}`, IG_POLL_MS: '1', IG_SCHEDULE: f('s'), IG_POSTED: f('p'), IG_REPLIED: f('r'), IG_TRIALS: f('t') };
  const run = (s, a = [], e = {}) => new Promise(ok => execFile('node', [path.join(__dirname, s), ...a], { env: { ...env, ...e } }, (err, o, er) => ok({ code: err ? 1 : 0, out: o + er })));
  const js = x => JSON.parse(fs.readFileSync(f(x), 'utf8'));
  try {
    refuse = true; let x = await run('post.js', ['--now', noon + '5']); assert.ok(x.code === 1 && !made.length && /not eligible/.test(x.out), x.out); console.log('  ✓ 1. if Instagram refuses the trial, it does not go out as a normal reel'); refuse = false;
    for (let i = 0; i < 4; i++) x = await run('post.js', ['--now', noon + '5']);
    assert.equal(made.length, 3, x.out); assert.ok(made.every(m => JSON.parse(m.trial_params).graduation_strategy === 'MANUAL' && !m.share_to_feed)); console.log('  ✓ 2. three trials, one per run, none twice');
    await run('replies.js'); assert.equal(dms.length, 1); console.log('  ✓ 3. a TIMBRO comment under a trial gets its message');
    views = { m1: 400, m2: 1200, m3: 90 }; await run('trials.js'); assert.ok(!fs.existsSync(f('t'))); console.log('  ✓ 4. no verdict before 72 hours');
    const later = { IG_NOW: new Date(Date.now() + 80 * 36e5).toISOString() };
    noPermission = true; x = await run('trials.js', [], later); assert.ok(x.code === 0 && /missing permission/.test(x.out) && !fs.existsSync(f('t'))); noPermission = false; console.log('  ✓ 5. without the permission it says so and stays calm');
    await run('trials.js', [], later); let t = js('t').t1; assert.equal(t.winner, R[1]); assert.deepEqual(t.versions.map(v => v.views), [100, 33, 8]); assert.ok(!/1200|400/.test(fs.readFileSync(f('t'), 'utf8'))); console.log('  ✓ 6. the winner, without real numbers in the file');
    fs.unlinkSync(f('t')); views = { m1: 1000, m2: 1200, m3: 90 }; await run('trials.js', [], later); assert.equal(js('t').t1.winner, null); console.log('  ✓ 7. a small lead is not a winner');
    console.log('\nAll 7 checks passed.');
  } catch (e) { console.error(e); process.exitCode = 1; } api.close();
});
