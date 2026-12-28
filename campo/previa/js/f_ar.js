// AR DA RUA: vento com rajada + empurrão e esteira de cada carro + ar quente do fogo + teto. Para fumaça, chama, papel e folha. Sem Three; traz a mesma conta em GLSL para a Luz.
// const ar = new Ar({ media: 2, dir: 0 }); por quadro: ar.carro(id, x, z, yaw, v, info) para cada carro perto; ar.passo(dt); ar.em(x, y, z, out) -> out = [vx, vy, vz, rasgo]
import { lim, suave, G } from './f_nucleo.js?v=66';
const N = 48, CASA = 1.2;                                     // rastro: um ponto a cada 1,2 m, 58 m para trás
// esteira longe: déficit cai com x^(-2/3) (Howell 2011) e a largura cresce com x^(1/3), o que conserva o empuxo do arrasto. x = metros atrás da traseira
export function esteira(x, o, f){ const g = Math.cbrt(1 + x / (1.35 * f.len)); o.sy = .36 * f.larg * g; o.sz = .42 * f.alt * g; o.u = Math.min(.75, f.CdA / (2 * Math.PI * o.sy * o.sz)); return o; }
class Rastro { constructor(f){ this.f = { len: 4, larg: 1.65, alt: 1.45, CdA: .72, ...f }; this.p = new Float64Array(N * 5); this.n = 0; this.i = 0; this.visto = 0; this.v = 0; this.x = this.z = this.c = this.s = 0; } }
export class Ar {
  constructor({ media = 2, dir = 0, turb = .28, semente = 1, tetoEm = null } = {}){ this.media = media; this.dir = dir; this.turb = turb; this.t = semente * 37.7; this.carros = new Map(); this.b = [0, 0, 0]; this.fogos = []; this.tetoEm = tetoEm; this.o = { sy: 1, sz: 1, u: 0 }; this.passo(0); }
  carro(id, x, z, yaw, v, info){ let r = this.carros.get(id); if (!r) this.carros.set(id, r = new Rastro(info)); r.visto = this.t; const c = Math.cos(yaw), s = -Math.sin(yaw), sg = v < 0 ? -1 : 1; r.x = x; r.z = z; r.c = c * sg; r.s = s * sg; r.v = Math.abs(v); const tx = x - r.c * r.f.len / 2, tz = z - r.s * r.f.len / 2, k = r.i * 5, p = r.p; if (!r.n || Math.hypot(tx - p[k], tz - p[k + 1]) > CASA){ r.i = (r.i + 1) % N; r.n = Math.min(N, r.n + 1); const q = r.i * 5; p[q] = tx; p[q + 1] = tz; p[q + 2] = r.v; p[q + 3] = this.t; p[q + 4] = Math.atan2(r.s, r.c); } }
  passo(dt){ this.t += dt; const t = this.t, m = this.media, g = 1 + this.turb * .68 * (Math.sin(t * .43) + .8 * Math.sin(t * 1.07 + 1.3) + .6 * Math.sin(t * 2.31 + .4) + .35 * Math.sin(t * 5.3 + 2)), a = this.dir + this.turb * .9 * (Math.sin(t * .31 + 2) + .5 * Math.sin(t * 1.63)), q = m * Math.max(.1, g); this.b[0] = Math.sin(a) * q; this.b[2] = Math.cos(a) * q; for (const [id, r] of this.carros) if (t - r.visto > 6) this.carros.delete(id); }
  // fogo ou fonte de calor: kW, base em y. Devolve o objeto para mudar kW ao vivo ou tirar com ar.apaga(f)
  fogo(x, y, z, kW, D = 1){ const f = { x, y, z, kW, D }; this.fogos.push(f); return f; } apaga(f){ const i = this.fogos.indexOf(f); if (i >= 0) this.fogos.splice(i, 1); }
  em(x, y, z, out = [0, 0, 0, 0]){
    const alto = .45 + .55 * suave(0, 6, y); let vx = this.b[0] * alto, vy = 0, vz = this.b[2] * alto, ras = 0;
    for (const r of this.carros.values()){ if (r.v < .5 && this.t - r.p[r.i * 5 + 3] > 5) continue; const f = r.f, dx = x - r.x, dz = z - r.z, d2 = dx * dx + dz * dz; if (d2 > 4200) continue; const lx = dx * r.c + dz * r.s, lz = -dx * r.s + dz * r.c, hx = f.len / 2, hz = f.larg / 2;
      // de perto: o ar abre na frente e fecha atrás (escoamento em volta de um corpo, cai com o cubo da distância)
      if (d2 < 100 && y < f.alt + 4){ const R = Math.cbrt(f.larg * f.alt * f.len * .24), Y = y - f.alt * .4, X = lx * f.larg / f.len * 1.35, q2 = Math.max(X * X + lz * lz + Y * Y, R * R), q = Math.sqrt(q2), k = r.v * R * R * R / (2 * q2 * q) * (lx < -hx ? .2 : 1), e = 3 * X / q2, a = k * (e * X - 1), b = k * e * lz; vx += a * r.c - b * r.s; vz += a * r.s + b * r.c; vy += k * e * Y;
        if (Math.abs(lx) < hx && Math.abs(lz) < hz + .5 && y < f.alt + .4){ const n = 1 - suave(0, .5, Math.max(Math.abs(lz) - hz, y - f.alt)); vx += (r.v * r.c - vx) * n * .8; vz += (r.v * r.s - vz) * n * .8; ras = Math.max(ras, n * r.v); } }
      // atrás: ponto mais perto do rastro, para a esteira fazer a curva junto com o carro
      let m = 1e9, mi = -1; for (let j = 0; j < r.n; j++){ const q = j * 5, ex = x - r.p[q], ez = z - r.p[q + 1], e = ex * ex + ez * ez; if (e < m){ m = e; mi = q; } } if (mi < 0 || m > 64) continue; const p = r.p, idade = this.t - p[mi + 3], ca = Math.cos(p[mi + 4]), sa = Math.sin(p[mi + 4]), w = p[mi + 2], long = (x - p[mi]) * ca + (z - p[mi + 1]) * sa, lat = -(x - p[mi]) * sa + (z - p[mi + 1]) * ca, X = Math.max(0, w * idade - long); if (lx > -hx && lx < hx && Math.abs(lz) < hz) continue; if (long > CASA && mi === r.i * 5) continue;
      const E = esteira(X, this.o, f), forma = Math.exp(-lat * lat / (2 * E.sy * E.sy) - y * y / (2 * E.sz * E.sz)), bolha = Math.exp(-X / (.75 * f.alt)) * (Math.abs(lat) < hz * 1.1 && y < f.alt * 1.05 ? 1 : forma), u = w * Math.max(E.u * forma, .62 * bolha), giro = w * .10 * E.u / .3 * forma;
      vx += u * ca; vz += u * sa; vy += -giro * (y / E.sz) + bolha * w * .06; const s = lat / E.sy * giro; vx += -sa * s; vz += ca * s; ras = Math.max(ras, w * .42 * E.u * forma + w * .3 * bolha); }
    for (const f of this.fogos){ const h = y - f.y; if (h < -.2) continue; const dx = x - f.x, dz = z - f.z, P = pluma(f.kW, f.D, Math.max(.1, h), PL), incl = Math.min(2.5, Math.hypot(this.b[0], this.b[2]) / Math.max(1, P.w)) * h, bw = Math.hypot(this.b[0], this.b[2]) || 1, ex = dx - this.b[0] / bw * incl, ez = dz - this.b[2] / bw * incl, d = Math.hypot(ex, ez), n = Math.exp(-d * d / (P.b * P.b)); vy += P.w * n;
      if (d > P.b && d < P.b * 8){ const q = .11 * P.w * P.b / d; vx -= ex / d * q; vz -= ez / d * q; } ras = Math.max(ras, P.w * .25 * n);
      if (this.tetoEm){ const T = this.tetoEm(x, z); if (T !== null && T !== undefined && y < T){ const H = T - f.y, perto = suave(H * .22, 0, T - y); if (perto > 0){ const D = Math.hypot(dx, dz), q = jatoTeto(f.kW, H, D) * perto; vy *= 1 - perto; if (D > .05){ vx += dx / D * q; vz += dz / D * q; } } } } }
    out[0] = vx; out[1] = vy; out[2] = vz; out[3] = ras; return out; }
  // carros mais perto de um ponto, prontos para uniformes: cada um 8 números [x, z, cos, sen, v, len, larg, alt]
  paraShader(x, z, arr, max = 4){ let n = 0; const L = [...this.carros.values()].filter((r) => r.v > .5).sort((a, b) => (a.x - x) ** 2 + (a.z - z) ** 2 - (b.x - x) ** 2 - (b.z - z) ** 2); arr.fill(0); for (const r of L){ if (n >= max) break; arr.set([r.x, r.z, r.c, r.s, r.v, r.f.len, r.f.larg, r.f.alt], n++ * 8); } return n; }
}
const PL = { w: 0, dT: 0, b: 1, chama: 0 };
export const alturaChama = (kW, D) => Math.max(0, .235 * Math.pow(kW, .4) - 1.02 * D);                  // Heskestad
// pluma: velocidade (m/s), graus acima do ar e raio (m) no eixo, a h metros da base. McCaffrey 1979: chama, intermitente e pluma
export function pluma(kW, D, h, o = {}){ const q = Math.pow(Math.max(kW, .01), .4), z = h / q; let eta, k; if (z < .08){ eta = .5; k = 6.8; } else if (z < .2){ eta = 0; k = 1.9; } else { eta = -1 / 3; k = 1.1; } o.w = k * Math.pow(z, eta) * Math.pow(kW, .2); o.dT = Math.min(900, (k / (.9 * Math.sqrt(2 * G))) ** 2 * Math.pow(z, 2 * eta - 1) * 293); o.b = Math.max(D * .4, .12 * h + D * .3); o.chama = alturaChama(kW, D); return o; }
// fumaça que bate no teto e escorre: Alpert 1972. H = altura do teto sobre o fogo, r = distância do eixo
export const jatoTeto = (kW, H, r) => r / H < .15 ? .96 * Math.cbrt(kW / H) * Math.min(1, r / (.15 * H)) : .195 * Math.cbrt(kW) * Math.sqrt(H) / Math.pow(r, 5 / 6);
// subida de um punhado de fumaça: aceleração pelo calor. dT = graus acima do ar; esfria misturando com o ar de fora
export const empuxo = (dT, T0 = 293) => G * dT / (T0 + dT), esfria = (dT, dt, tau = 1.6) => dT * Math.exp(-dt / tau);
// a mesma esteira (em linha reta) para o shader: uCarros[] = paraShader em pares de vec4; soma na velocidade do ar. w = rasgo (m/s), para mexer o ruído
export const GLSL = `
vec4 arDoCarro(vec3 p, vec4 a, vec4 b){ // a = x, z, cos, sen   b = v, comprimento, largura, altura
  vec2 d = p.xz - a.xy; float lx = dot(d, a.zw), lz = dot(d, vec2(-a.w, a.z)), X = -lx - b.y * .5; if (X < 0. || b.x < .5) return vec4(0.);
  float g = pow(1. + X / (1.35 * b.y), .33333), sy = .36 * b.z * g, sz = .42 * b.w * g, u0 = min(.75, .30 * b.z * b.w / (6.28318 * sy * sz));
  float f = exp(-lz * lz / (2. * sy * sy) - p.y * p.y / (2. * sz * sz)), bo = exp(-X / (.75 * b.w)) * smoothstep(b.z * .6, b.z * .5, abs(lz)) * smoothstep(b.w * 1.1, b.w, p.y);
  float u = b.x * max(u0 * f, .62 * bo), gi = b.x * .10 * u0 / .3 * f, s = lz / sy * gi;
  return vec4(u * a.z - a.w * s, -gi * p.y / sz + bo * b.x * .06, u * a.w + a.z * s, b.x * (.42 * u0 * f + .3 * bo)); }`;
