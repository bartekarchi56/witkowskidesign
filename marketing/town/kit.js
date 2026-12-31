// Blocky people, a blocky town and their faces: our own characters, nothing taken from Roblox.
import * as T from './node_modules/three/build/three.module.js';
import { RoundedBoxGeometry } from './node_modules/three/examples/jsm/geometries/RoundedBoxGeometry.js';
export { T };
export const PI = Math.PI, sin = Math.sin, cos = Math.cos;
export const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), mix = (a, b, u) => a + (b - a) * u;
export const io = x => (x = cl(x), x * x * (3 - 2 * x)), eo = x => 1 - (1 - cl(x)) ** 4, back = x => { x = cl(x) - 1; return 1 + 2.7 * x ** 3 + 1.7 * x ** 2; };
export const rnd = s => { let a = s * 9301 + 49297; return () => ((a = (a * 16807 + 11) % 2147483647) / 2147483647); };
const M = {}, GEO = {};
export const mat = (c, o = {}) => M[c + JSON.stringify(o)] ||= new T.MeshStandardMaterial({ color: c, roughness: .72, ...o });
export const glow = c => M['g' + c] ||= new T.MeshBasicMaterial({ color: c });
export function box(w, h, d, m, x = 0, y = 0, z = 0, r = .09) {
  const k = [w, h, d, r].join(); const g = GEO[k] ||= r ? new RoundedBoxGeometry(w, h, d, 3, Math.min(r, w / 2.1, h / 2.1, d / 2.1)) : new T.BoxGeometry(w, h, d);
  const o = new T.Mesh(g, typeof m === 'string' ? mat(m) : m); o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; return o;
}
export function cyl(a, b, h, m, x = 0, y = 0, z = 0, n = 24) { const o = new T.Mesh(new T.CylinderGeometry(a, b, h, n), typeof m === 'string' ? mat(m) : m); o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; return o; }
export const grp = (...o) => { const g = new T.Group(); g.add(...o); return g; };
export function tex(w, h, f) { const c = document.createElement('canvas'); c.width = w; c.height = h; f(c.getContext('2d'), w, h); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 8; return t; }
export function plane(w, h, t, lit = false) { const o = new T.Mesh(new T.PlaneGeometry(w, h), new (lit ? T.MeshStandardMaterial : T.MeshBasicMaterial)({ map: t, transparent: true, alphaTest: .02 })); return o; }
export const F = (c, s) => { c.font = `800 ${s}px A`; c.textAlign = 'center'; c.textBaseline = 'middle'; };
export function sign(w, h, lines, bg = '#2B2FFF', fg = '#fff', px = 100, size) {
  return plane(w, h, tex(w * px, h * px, (c, W, H) => { c.fillStyle = bg; c.fillRect(0, 0, W, H); c.fillStyle = fg; let s = size ? size * px : H / lines.length * .72; F(c, s); while (Math.max(...lines.map(l => c.measureText(l).width)) > W * .9) F(c, s *= .95); lines.forEach((l, i) => c.fillText(l, W / 2, H / 2 + (i - (lines.length - 1) / 2) * s * 1.12)); }));
}
// ---- faces
const FT = {};
function face(n) {
  return FT[n] ||= tex(512, 512, c => {
    const eye = (x, y, r = 34, h = 1, look = 0) => { c.fillStyle = '#17131f'; c.beginPath(); c.ellipse(x, y, r, r * 1.35 * h, 0, 0, 7); c.fill(); if (h > .4) { c.fillStyle = '#fff'; c.beginPath(); c.arc(x + 11 + look, y - 17, 12, 0, 7); c.arc(x - 9 + look, y + 14, 6, 0, 7); c.fill(); } };
    const L = (w, ...p) => { c.lineWidth = w; c.lineCap = c.lineJoin = 'round'; c.strokeStyle = '#17131f'; c.beginPath(); c.moveTo(...p[0]); for (const q of p.slice(1)) q.length === 2 ? c.lineTo(...q) : c.quadraticCurveTo(...q); c.stroke(); };
    const brow = (a, b, w = 17) => { L(w, [110, a], [206, b]); L(w, [402, a], [306, b]); };
    const mouth = (y, w, h, teeth = 1, tongue = 1) => { c.save(); c.beginPath(); c.moveTo(256 - w, y); c.quadraticCurveTo(256, y - 14, 256 + w, y); c.quadraticCurveTo(256 + w * .8, y + h, 256, y + h); c.quadraticCurveTo(256 - w * .8, y + h, 256 - w, y); c.closePath(); c.fillStyle = '#5a1226'; c.fill(); c.clip(); if (teeth) { c.fillStyle = '#fff'; c.fillRect(256 - w, y - 16, 2 * w, 38); } if (tongue) { c.fillStyle = '#ff6d7e'; c.beginPath(); c.ellipse(256, y + h, w * .6, h * .4, 0, 0, 7); c.fill(); } c.restore(); };
    const cheeks = (col = 'rgba(255,90,100,.42)', r = 40) => { c.fillStyle = col; for (const x of [92, 420]) { c.beginPath(); c.ellipse(x, 300, r, r * .7, 0, 0, 7); c.fill(); } };
    const drop = (x, y, s) => { c.fillStyle = '#6fd2ff'; c.strokeStyle = '#fff'; c.lineWidth = 5; c.beginPath(); c.moveTo(x, y - s * 1.7); c.quadraticCurveTo(x + s * 1.3, y, x, y + s); c.quadraticCurveTo(x - s * 1.3, y, x, y - s * 1.7); c.fill(); c.stroke(); };
    ({
      happy() { cheeks(); eye(166, 210); eye(346, 210); mouth(318, 78, 84); },
      smile() { cheeks(); eye(166, 214); eye(346, 214); L(17, [186, 336], [256, 392, 326, 336]); },
      sad() { eye(166, 236); eye(346, 236); brow(178, 138); L(18, [186, 392], [256, 326, 326, 392]); drop(96, 330, 25); },
      shock() { for (const x of [160, 352]) { c.fillStyle = '#fff'; c.strokeStyle = '#17131f'; c.lineWidth = 11; c.beginPath(); c.arc(x, 214, 62, 0, 7); c.fill(); c.stroke(); c.fillStyle = '#17131f'; c.beginPath(); c.arc(x, 214, 19, 0, 7); c.fill(); } brow(112, 96); c.fillStyle = '#5a1226'; c.beginPath(); c.ellipse(256, 382, 46, 66, 0, 0, 7); c.fill(); },
      smug() { cheeks(); for (const x of [166, 346]) { eye(x, 222, 34, .8); } c.clearRect(110, 160, 292, 42); L(16, [118, 200], [214, 206]); L(16, [394, 200], [298, 206]); L(17, [108, 150], [206, 170]); L(17, [404, 122], [306, 158]); L(18, [196, 344], [282, 384, 336, 316]); },
      laugh() { cheeks(); L(19, [122, 236], [166, 176, 210, 236]); L(19, [302, 236], [346, 176, 390, 236]); mouth(296, 108, 142); drop(80, 260, 20); drop(434, 260, 20); },
      huss() { cheeks('rgba(255,60,80,.6)', 62); for (const x of [156, 356]) { c.fillStyle = '#fff'; c.strokeStyle = '#17131f'; c.lineWidth = 11; c.beginPath(); c.ellipse(x, 204, 56, 64, 0, 0, 7); c.fill(); c.stroke(); c.fillStyle = '#17131f'; c.beginPath(); c.arc(x + (x < 256 ? 13 : -13), 210, 25, 0, 7); c.fill(); c.fillStyle = '#fff'; c.beginPath(); c.arc(x + 8, 200, 8, 0, 7); c.fill(); } brow(96, 146, 22); c.fillStyle = '#5a1226'; c.beginPath(); c.ellipse(256, 372, 82, 78, 0, 0, 7); c.fill(); c.fillStyle = '#fff'; c.beginPath(); c.roundRect(200, 300, 112, 27, 9); c.fill(); c.fillStyle = '#ff6d7e'; c.beginPath(); c.ellipse(256, 424, 48, 25, 0, 0, 7); c.fill(); drop(56, 150, 24); drop(462, 188, 28); },
      huss2() { cheeks('rgba(255,60,80,.7)', 86); L(20, [112, 180], [206, 214], [112, 246]); L(20, [400, 180], [306, 214], [400, 246]); c.fillStyle = '#5a1226'; c.beginPath(); c.ellipse(256, 356, 27, 25, 0, 0, 7); c.fill(); L(10, [214, 330], [226, 356, 214, 384]); L(10, [298, 330], [286, 356, 298, 384]); drop(70, 130, 26); drop(446, 130, 22); },
      closed() { cheeks(); L(18, [122, 214], [166, 258, 210, 214]); L(18, [302, 214], [346, 258, 390, 214]); L(17, [200, 344], [256, 388, 312, 344]); },
    })[n]();
  });
}
// ---- people. Facing +z, feet on y = 0
export class Person {
  constructor({ skin = '#E9B58B', top = '#E5484D', legs = '#2B3350', hair = '#3A2416', style = 'short', sleeve = null, extra = null, s = 1 } = {}) {
    const g = this.g = new T.Group(), b = this.b = new T.Group(); g.add(b); g.scale.setScalar(s);
    const limb = (x, y, w, h, m, m2, k) => { const p = new T.Group(); p.position.set(x, y, 0); p.add(box(w, h * k, w, m, 0, -h * k / 2, 0, .12)); p.add(box(w * .98, h * (1 - k), w * .98, m2, 0, -h * k - h * (1 - k) / 2 + .03, 0, .12)); return p; };
    this.ll = limb(-.52, 2.05, .98, 2.05, legs, '#1b1a22', .8); this.lr = limb(.52, 2.05, .98, 2.05, legs, '#1b1a22', .8); b.add(this.ll, this.lr);
    const u = this.u = new T.Group(); u.position.y = 2; b.add(u);
    u.add(box(2.08, 2.1, 1.08, top, 0, 1.05, 0, .13));
    this.al = limb(-1.53, 2, .94, 2.05, sleeve || top, skin, .55); this.ar = limb(1.53, 2, .94, 2.05, sleeve || top, skin, .55); u.add(this.al, this.ar);
    const h = this.h = new T.Group(); h.position.y = 2.1; u.add(h);
    h.add(box(1.72, 1.6, 1.55, skin, 0, .82, 0, .3));
    this.f = plane(1.5, 1.5, face('smile')); this.f.position.set(0, .8, .782); this.f.renderOrder = 2; h.add(this.f);
    const H = (...a) => h.add(box(a[0], a[1], a[2], hair, a[3], a[4], a[5], .14));
    if (style !== 'bald') H(1.86, .5, 1.72, 0, 1.55, -.04);
    if (style === 'short') { H(1.86, .85, .5, 0, 1.15, -.68); H(1.2, .34, .5, .22, 1.72, .5); }
    if (style === 'spiky') { H(1.86, .85, .5, 0, 1.15, -.68); [[-.6, .3], [0, .42], [.6, .3]].forEach(([x, r]) => { const o = box(.55, .8, 1.1, hair, x, 1.92, -.02, .1); o.rotation.z = -x * .7; h.add(o); }); }
    if (style === 'long') { H(2, 2, .55, 0, .7, -.68); H(.3, 1.7, 1.2, -.92, .75, -.2); H(.3, 1.7, 1.2, .92, .75, -.2); }
    if (style === 'bun') { H(1.86, .95, .5, 0, 1.12, -.68); H(.95, .85, .95, 0, 2.05, -.35); }
    if (extra) extra(this);
  }
  face(n) { this.f.material.map = face(n); return this; }
  at(x, z, r = 0, y = 0) { this.g.position.set(x, y, z); this.g.rotation.y = r; return this; }
  pose({ al = [0, 0], ar = [0, 0], ll = 0, lr = 0, h = [0, 0, 0], lean = 0, side = 0, y = 0, sq = 0 } = {}) {
    this.al.rotation.set(-al[0], 0, -al[1]); this.ar.rotation.set(-ar[0], 0, ar[1]); this.ll.rotation.x = -ll; this.lr.rotation.x = -lr; this.h.rotation.set(...h); this.u.rotation.x = lean; this.b.rotation.z = side; this.b.position.y = y; this.b.scale.set(1 + sq * .5, 1 - sq, 1 + sq * .5); return this;
  }
  run(t, f = 3.6, a = 1.25) { const p = t * f * PI, s = sin(p); return this.pose({ al: [-s * a * 1.15, .16], ar: [s * a * 1.15, .16], ll: s * a, lr: -s * a, lean: .24, y: Math.abs(cos(p)) * .55, side: s * .07, h: [-.18, 0, -s * .12] }); }
  cheer(t, ph = 0) { const j = Math.abs(sin(t * 6.5 + ph)); return this.pose({ al: [2.9 + .3 * sin(t * 13 + ph), .28], ar: [2.9 - .3 * sin(t * 13 + ph), .28], y: j * 1.1, ll: -.25 * j, lr: .25 * j, h: [-.2, 0, .12 * sin(t * 6.5 + ph)] }); }
  idle(t, ph = 0) { return this.pose({ al: [.08 * sin(t * 3 + ph), .08], ar: [-.08 * sin(t * 3 + ph), .08], y: .04 * sin(t * 5 + ph), h: [0, .15 * sin(t * 1.7 + ph), 0] }); }
}
export const logo = (r, face = '#fff', ring = '#2B2FFF') => grp(...(() => { const a = cyl(r, r, .1, face), b = new T.Mesh(new T.TorusGeometry(r * .56, r * .14, 10, 32), mat(ring)); a.rotation.x = PI / 2; b.position.z = .06; return [a, b]; })());
export const HERO = () => new Person({ skin: '#F0BE96', top: '#FF5A36', legs: '#243B8F', hair: '#5B2E16', style: 'spiky', extra: p => { p.u.add(box(.9, .1, .1, '#fff', 0, 1.5, .55, .04)); p.h.add(box(1.9, .3, 1.66, '#ffffff', 0, 1.24, 0, .1)); } });
export const BARISTA = () => new Person({ skin: '#C98B5E', top: '#FFFFFF', legs: '#1D2466', hair: '#2a1a10', style: 'short', extra: p => { p.u.add(box(1.7, 2.1, .14, '#2B2FFF', 0, .55, .56, .06), box(.24, .9, .1, '#2B2FFF', -.6, 1.7, .56, .04), box(.24, .9, .1, '#2B2FFF', .6, 1.7, .56, .04)); p.h.add(box(1.98, 1, 1.84, '#2B2FFF', 0, 1.78, 0, .3), box(1.7, .14, .9, '#2B2FFF', 0, 1.36, 1.15, .06)); const l = logo(.33); l.position.set(0, 1.86, .94); p.h.add(l); const m = box(.6, .13, .1, '#2a1a10', 0, .77, .8, .05); p.h.add(m); p.tache = m; } });
export const DAVE = () => new Person({ skin: '#8D5A3B', top: '#27A86B', legs: '#5a4632', hair: '#17110d', style: 'short' });
export const GRANDMA = () => new Person({ skin: '#F3CBAE', top: '#B98AE8', legs: '#6b4d8f', hair: '#E9E6EE', style: 'bun', s: .9, extra: p => { for (const x of [-.34, .34]) { const o = new T.Mesh(new T.TorusGeometry(.27, .05, 8, 24), mat('#FFC22E')); o.position.set(x * 1.03, .95, .84); p.h.add(o); } } });
export const MAYOR = () => new Person({ skin: '#F0BE96', top: '#23232f', legs: '#23232f', hair: '#8a8a94', style: 'short', extra: p => { p.h.add(cyl(1.25, 1.25, .14, '#17171f', 0, 1.84, 0), cyl(.86, .8, 1.25, '#17171f', 0, 2.48, 0), cyl(.87, .84, .28, '#E5484D', 0, 2.04, 0)); const s = box(.42, 3, .06, '#FFC22E', 0, 1, .57, .02); s.rotation.z = .62; p.u.add(s); p.h.add(box(.9, .2, .1, '#8a8a94', 0, .58, .8, .05)); } });
const LOOK = [['#E9B58B', '#2EA3F2', '#2B3350', '#B5562B', 'long'], ['#8D5A3B', '#FFC22E', '#3a2c5e', '#15100e', 'short'], ['#F3CBAE', '#FF7AB6', '#2B3350', '#F2C14E', 'long'], ['#C98B5E', '#7A5CFF', '#22303c', '#15100e', 'bun'], ['#F0BE96', '#34C38F', '#5a4632', '#8b3d1d', 'short'], ['#6d432b', '#FF7A4D', '#243B8F', '#15100e', 'long'], ['#F3CBAE', '#ffffff', '#c23b3b', '#3a2416', 'spiky']];
export const local = i => { const [skin, top, legs, hair, style] = LOOK[i % 7]; return new Person({ skin, top, legs, hair, style }); };
// ---- things
export function paper(w = 1.6) { return grp(box(w, w * .62, .05, '#FFF3DC', 0, 0, 0, .02), (() => { const p = plane(w * .96, w * .6, tex(320, 200, c => { c.fillStyle = '#FFF3DC'; c.fillRect(0, 0, 320, 200); c.fillStyle = '#B5562B'; F(c, 34); c.fillText('COFFEE CARD', 160, 34); for (let i = 0; i < 10; i++) { c.beginPath(); c.arc(40 + (i % 5) * 60, 96 + (i / 5 | 0) * 60, 21, 0, 7); c.lineWidth = 5; c.strokeStyle = '#B5562B'; c.stroke(); if (i < 4) { c.fill(); } } })); p.position.z = .03; return p; })()); }
export function cup(c = '#E5484D', s = 1) { const g = grp(cyl(.52, .38, .95, c, 0, .48, 0), cyl(.45, .45, .04, '#4a2413', 0, .94, 0)); const h = new T.Mesh(new T.TorusGeometry(.24, .08, 10, 24), typeof c === 'string' ? mat(c) : c); h.position.set(.56, .5, 0); h.castShadow = true; g.add(h); g.scale.setScalar(s); return g; }
export const gold = () => M.gold ||= new T.MeshStandardMaterial({ color: '#FFC21F', roughness: .28, metalness: .25, emissive: '#C97A00', emissiveIntensity: .35 });
const WT = {};
export const wallet = (n, pop = 1) => { const k = n + '|' + pop.toFixed(2); return WT[k] ||= tex(700, 1300, (c, W, H) => {
  c.fillStyle = '#050508'; c.beginPath(); c.roundRect(0, 0, W, H, 90); c.fill(); c.fillStyle = '#fff'; c.font = '800 58px A'; c.textAlign = 'left'; c.textBaseline = 'middle'; c.fillText('Wallet', 60, 130);
  const g = c.createLinearGradient(0, 200, W, 1150); g.addColorStop(0, '#4A4DFF'); g.addColorStop(1, '#1D1FD0'); c.fillStyle = g; c.beginPath(); c.roundRect(34, 200, W - 68, 960, 50); c.fill(); c.fillStyle = '#fff'; c.font = '800 46px A'; c.fillText('THE CAFÉ', 84, 280); c.textAlign = 'right'; c.fillText(n + '/10', W - 84, 280);
  for (let i = 0; i < 10; i++) { const x = 180 + (i % 3) * 170, y = 440 + (i / 3 | 0) * 170, X = i === 9 ? 350 : x, r = 68; c.lineWidth = 7; c.strokeStyle = 'rgba(255,255,255,.55)'; c.beginPath(); c.arc(X, y, r, 0, 7); c.stroke(); if (i < n) { const q = i === n - 1 ? pop : 1; c.save(); c.translate(X, y); c.scale(q, q); c.fillStyle = i === 9 ? '#FFD23E' : '#fff'; c.beginPath(); c.arc(0, 0, r, 0, 7); c.fill(); c.fillStyle = '#2B2FFF'; c.beginPath(); c.roundRect(-30, -24, 46, 48, [4, 4, 18, 18]); c.fill(); c.lineWidth = 9; c.strokeStyle = '#2B2FFF'; c.beginPath(); c.arc(18, -4, 13, -1.6, 1.6); c.stroke(); c.restore(); } else if (i === 9) { c.fillStyle = '#fff'; F(c, 40); c.fillText('FREE', X, y + 3); } }
  c.fillStyle = 'rgba(255,255,255,.8)'; F(c, 34); c.fillText('Timbro', W / 2, 1115 - 0);
}); };
export function phone(n = 1, h = 3) { const w = h * .54, g = grp(box(w * 1.06, h * 1.03, h * .06, '#0b0b10', 0, 0, 0, h * .03)); const s = plane(w, h, wallet(n)); s.position.z = h * .032; g.add(s); g.screen = s; return g; }
// ---- places
export function light(S, { sky = '#7CCBFF', sun = '#FFF1D0', p = 2.6, amb = 2.1, dir = [-18, 30, 22], fog = [60, 150], ground = '#E6DCC8' } = {}) {
  S.background = new T.Color(sky); if (fog) S.fog = new T.Fog(sky, ...fog); S.add(new T.HemisphereLight('#ffffff', ground, amb)); const l = new T.DirectionalLight(sun, p); l.position.set(...dir); l.castShadow = true; l.shadow.mapSize.set(2048, 2048); Object.assign(l.shadow.camera, { left: -30, right: 30, top: 30, bottom: -30, far: 110 }); l.shadow.bias = -.0006; l.shadow.normalBias = .04; l.shadow.radius = 3; S.add(l, l.target); S.sun = l; S.sx = dir[0]; return l;
}
export function tree(x, z, s = 1, c = '#3FAE4A') { const g = grp(box(.9, 3, .9, '#7A4B2A', 0, 1.5, 0), box(4, 2.4, 4, c, 0, 4, 0, .3), box(2.8, 1.8, 2.8, c, 0, 6, 0, .3)); g.position.set(x, 0, z); g.scale.setScalar(s); return g; }
export function house(x, z, c, roof, w = 10, h = 8, rot = 0) {
  const g = grp(box(w, h, 8, c, 0, h / 2, 0), box(w + 1.2, 1, 9.2, roof, 0, h + .4, 0), box(w - 1.6, 1, 6.6, roof, 0, h + 1.3, 0), box(2, 3.8, .3, '#6b4226', 0, 1.9, 4.05), box(.3, .3, .3, '#FFC22E', .65, 1.9, 4.25));
  for (const X of [-w * .3, w * .3]) g.add(box(2.1, 2.1, .3, '#ffffff', X, h * .62, 4.02), box(1.7, 1.7, .3, '#8FD8FF', X, h * .62, 4.1)); g.position.set(x, 0, z); g.rotation.y = rot; return g;
}
export function cafe() {
  const g = grp(box(16, 9, 9, '#FFE7C2', 0, 4.5, 0), box(17, 1.1, 10, '#2B2FFF', 0, 9.4, 0), box(4, 5, .3, '#5b3a22', -4.6, 2.5, 4.55), box(3.2, 4.2, .3, '#BDEBFF', -4.6, 2.7, 4.65), box(7.4, 4, .3, '#ffffff', 2.8, 3.4, 4.5), box(6.8, 3.4, .3, '#BDEBFF', 2.8, 3.4, 4.6));
  for (let i = 0; i < 10; i++) { const a = box(1.62, .3, 2.6, i % 2 ? '#ffffff' : '#2B2FFF', -7.3 + i * 1.62, 6.3, 5.5, .05); a.rotation.x = .38; g.add(a); }
  const s = sign(8, 2, ['CAFÉ'], '#2B2FFF', '#fff'); s.position.set(0, 8, 4.62); g.add(s); return g;
}
export function board(n, w = 13) { const b = sign(w, w * .52, ['FREE COFFEES', 'GIVEN', n], '#15131f', '#FFD23E', 70); b.position.y = 5; const g = grp(b, box(w + .8, w * .52 + .8, .5, '#ffffff', 0, 5, -.32), box(.8, 5, .8, '#8a8a94', -w * .35, 1, -.4), box(.8, 5, .8, '#8a8a94', w * .35, 1, -.4)); return g; }
export function town(S, o = {}) {
  light(S, o); const G = new T.Group(); S.add(G); const gr = o.snow ? '#F2F8FF' : '#79C957';
  G.add(box(260, 1, 260, gr, 0, -.55, 0, 0), box(260, .1, 11, '#5d6170', 0, -.03, 9, 0), box(260, .3, 5, '#D9D4C8', 0, 0, .9, 0), box(260, .3, 3, '#D9D4C8', 0, 0, 16, 0)); for (let i = -14; i < 15; i++) G.add(box(3.4, .04, .5, '#ffffff', i * 8, .05, 9, 0));
  const c = cafe(); c.position.set(0, 0, -6); G.add(c); const C = ['#FF9F7A', '#FFD466', '#8FD0FF', '#C8A8FF', '#FF9CC0', '#9BE3B4'], R = ['#C2452F', '#E08A1E', '#2B5FC0', '#6B44C9', '#C93A73', '#27905A'], r = rnd(5);
  for (let i = 1; i < 6; i++) for (const s of [-1, 1]) { const k = (i * 2 + (s > 0)) % 6; G.add(house(s * (5 + i * 14), -6.5, C[k], R[k], 10, 7 + r() * 5)); G.add(tree(s * (12 + i * 14) - s * 7 + s * 6.6, -4, .8, o.snow ? '#DDEBF5' : '#3FAE4A')); }
  for (let i = -5; i < 6; i++) { const k = (i + 9) % 6; if (o.back) G.add(house(i * 14 + 5, 25, C[k], R[k], 10, 7 + r() * 5, PI)); if (o.back) G.add(tree(i * 14 - 2.4, 21, .85, o.snow ? '#DDEBF5' : '#46B552')); }
  for (let i = 0; i < 9; i++) G.add(house(-62 + i * 15.5, -26, C[(i * 5) % 6], R[(i * 5) % 6], 11, 12 + r() * 9));
  for (let i = 0; i < 9; i++) { const x = -70 + i * 17, y = 26 + r() * 12, m = mat('#ffffff', { emissive: '#ffffff', emissiveIntensity: .35, fog: false }); const q = grp(box(9, 2.6, 4, m, 0, 0, 0, .8), box(5, 2.4, 3.4, m, 1, 1.8, 0, .8)); q.position.set(x, y, -52); G.add(q); }
  return G;
}
export function inside(S, o = {}) {
  light(S, { sky: '#F4B66A', fog: null, dir: [-10, 20, 18], amb: 2.3, p: 2, ground: '#F0D9B8', ...o }); const G = new T.Group(); S.add(G);
  G.add(box(60, 1, 60, '#B9794A', 0, -.5, 0, 0), box(60, 26, 1, '#FFD9A0', 0, 12, -8, 0), box(60, 4, .4, '#F4F0E8', 0, 2, -7.4, 0), box(26, 4.1, 3, '#2B2FFF', 0, 2, 0, .1), box(27, .5, 3.6, '#7A4B2A', 0, 4.25, 0, .1));
  for (const y of [8.6, 11.6]) { G.add(box(20, .35, 1.6, '#7A4B2A', 0, y, -6.8)); ['#E5484D', '#FFC22E', '#34C38F', '#2EA3F2', '#ffffff', '#FF7AB6', '#7A5CFF'].forEach((c, i) => { const q = cup(c, 1.2); q.position.set(-8 + i * 2.7, y + .15, -6.7); G.add(q); }); }
  const m = grp(box(5, 3.4, 2.4, '#D8DCE6', 0, 1.7, 0, .2), box(5.2, .6, 2.6, '#E5484D', 0, 3.5, 0, .1), box(.7, .8, 1, '#3a3a46', -1.2, 1.9, 1.4), box(.7, .8, 1, '#3a3a46', 1.2, 1.9, 1.4), box(4.6, .3, 1.6, '#3a3a46', 0, .2, 1.2)); m.position.set(-8, 4.5, -.3); G.add(m); return G;
}
export function confetti(n, seed = 1) { const r = rnd(seed), c = ['#FF5A36', '#FFC22E', '#2B2FFF', '#34C38F', '#FF7AB6', '#fff']; const L = []; const g = new T.Group(); for (let i = 0; i < n; i++) { const o = box(.34, .34, .05, glow(c[i % 6]), 0, 0, 0, 0); o.castShadow = false; g.add(o); L.push([o, (r() - .5) * 22, 10 + r() * 14, (r() - .5) * 14, 4 + r() * 5, r() * 6, r() * 6]); } g.tick = t => L.forEach(([o, x, y, z, v, a, b]) => { o.position.set(x + sin(t * 3 + a), ((y - v * t) % 22 + 22) % 22, z); o.rotation.set(t * 5 + a, t * 4 + b, 0); }); return g; }
