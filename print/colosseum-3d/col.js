// 3D Colosseum: elliptical wall, perspective camera. Returns {paths} in screen units.
function colosseum(o = {}) {
  const A = 1, B = o.B ?? .83, H = o.H ?? .5, yaw = o.yaw ?? .5, Hc = o.Hc ?? 1.1, D = o.D ?? 4.2, F = 1;
  const cy = Math.cos(yaw), sy = Math.sin(yaw), phi = Math.atan2(Hc - .2, D), cp = Math.cos(phi), sp = Math.sin(phi);
  const P = (th, y, r = 1) => { const x = A * r * Math.cos(th), z = B * r * Math.sin(th);
    const xr = x * cy - z * sy, zr = x * sy + z * cy, vy = y - Hc, vz = zr + D;
    const yc = vy * cp + vz * sp, zc = -vy * sp + vz * cp; return [F * xr / zc, -F * yc / zc]; };
  const vis = th => { const nx = B * Math.cos(th), nz = A * Math.sin(th), x = A * Math.cos(th), z = B * Math.sin(th);
    const nxr = nx * cy - nz * sy, nzr = nx * sy + nz * cy, xr = x * cy - z * sy, zr = x * sy + z * cy;
    return nxr * (-xr) + nzr * (-D - zr) > 0; };
  // visible range: scan
  const N = 720, th = []; for (let i = 0; i < N; i++) th.push(2 * Math.PI * i / N);
  let start = 0; while (vis(th[start])) start++; while (!vis(th[start % N])) start++;
  const rng = []; for (let i = start; vis(th[i % N]); i++) rng.push(th[i % N] + (i >= N ? 2 * Math.PI : 0));
  const t0 = rng[0], t1 = rng[rng.length - 1];
  return { P, vis, t0, t1, H };
}
module.exports = colosseum;
