const b = require('./build.js')({ H: .72, Hc: .6, D: 2.0, yaw: .9 }); const [x0, y0, x1, y1] = b.bbox;
const W = 130, s = W / (x1 - x0), left = 100 - W / 2, bottom = 146, top = bottom - (y1 - y0) * s;
const T = ([x, y]) => `${((x - x0) * s + left).toFixed(1)} ${((y - y0) * s + top).toFixed(1)}`.replace(/\.0\b/g, '');
const path = l => l.map(p => 'M' + p.map(T).join(' ') + 'Z').join('');
const line = l => l.filter(p => p.length > 1).map(p => 'M' + p.map(T).join(' ')).join('');
const out = { back: path([b.back]), backHoles: path(b.backHoles), body: path([b.body]), holes: path(b.holes), rims: line(b.rims), bands: line(b.cornices) };
console.error('top', top.toFixed(1), 'bytes', JSON.stringify(out).length);
process.stdout.write(JSON.stringify(out));
