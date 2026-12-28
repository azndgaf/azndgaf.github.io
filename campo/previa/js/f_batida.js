// BATIDA entre veículos, prédio, poste, mureta e objeto solto. A lataria é uma mola que NÃO volta: cada faixa da carroceria aguenta uma força que cresce com o amassado (modelo CRASH3: F por metro = A + B x amassado).
// O impulso de cada instante nunca passa do que a chapa aguenta, então a batida dura os 0,1 s de verdade, gasta a energia certa, não quica e não atravessa.
import { G, lim } from './f_nucleo.js?v=66';
const FACES = { f: 6, t: 6, e: 8, d: 8 };        // faixas: frente, traseira, esquerda, direita
// Rigidez da frente tirada do ajuste de 10.876 ensaios contra parede rígida: amassado (mm) = 5,202 x v^1,272 x m^0,182 (engrXiv 7697). Resolve A e B para a energia bater em 30 e em 56 km/h.
const amassa = (v, m) => 5.202e-3 * v ** 1.272 * m ** .182;
export function rigidez(m, larg){
  const L = larg * .97, v1 = 8.33, v2 = 15.56, M = lim(m, 900, 16000), d1 = amassa(v1, M), d2 = amassa(v2, M), e1 = M * v1 * v1 / 2 / L, e2 = M * v2 * v2 / 2 / L, B = (e2 / d2 - e1 / d1) / ((d2 - d1) / 2), A = e1 / d1 - B * d1 / 2;
  // traseira e lateral: proporção das categorias do CRASH3 (carro compacto), de memória
  return { f: [A, B], t: [A * 1.25, B * .95], e: [A * .55, B * 1.45], d: [A * .55, B * 1.45] };
}
export const RESTITUICAO = (v) => .08 + .38 * Math.exp(-Math.max(0, v - .4) / 2.1);              // parachoque devolve pouco: perto de 0,45 a 1 km/h, 0,2 a 10 km/h, menos de 0,1 acima de 30
export function casca(f){
  const c = { hl: f.len / 2, hw: f.larg / 2, cx: (f.ed - f.et) / 2, y0: Math.max(.22, f.solo), y1: f.alt * .74, yc: f.classe === 'onibus' ? .78 : f.classe === 'suv' || f.classe === 'picape' ? .58 : .50, k: rigidez(f.massa, f.larg), max: { f: Math.min(1.05, f.ed + .28), t: Math.min(1.0, f.et + .30), e: .42, d: .42 }, am: {}, perm: {}, total: 0, golpes: [] };
  for (const q in FACES){ c.am[q] = new Float32Array(FACES[q]); c.perm[q] = new Float32Array(FACES[q]); } return c;
}
export function consertar(c){ for (const q in FACES){ c.am[q].fill(0); c.perm[q].fill(0); } c.total = 0; c.golpes.length = 0; c.chaoT = {}; }

// objeto do cenário. tipo 'caixa' { x, z, hx, hz, yaw, y0, y1 }, 'poste' { x, z, r, y1, resiste (N; passa disso e ele cede), energia (J até cair) }; massa > 0 = objeto solto (lixeira, cone)
export function obstaculo(o){ return { tipo: 'caixa', yaw: 0, y0: 0, y1: 3, vx: 0, vz: 0, wy: 0, massa: 0, resiste: Infinity, gasto: 0, ...o }; }

// superfície de um corpo vista na direção n, na linha de coordenada lateral tau: devolve o avanço sem amassado, a face e a faixa
function borda(P, nx, nz, tau, o){
  if (P.r !== undefined){ const q = tau - P.ct; if (Math.abs(q) > P.r) return false; o.s = P.cn + Math.sqrt(P.r * P.r - q * q); o.face = null; return true; }
  const { ax, az, bx, bz, hl, hw } = P, tx = -nz, tz = nx, q = tau - P.ct, na = nx * ax + nz * az, nb = nx * bx + nz * bz, ta = tx * ax + tz * az, tb = tx * bx + tz * bz; let lo = -1e9, hi = 1e9;        // ponto = centro + q t + s n
  let fa = 0, fb = 0; if (Math.abs(na) > 1e-6){ const p = (hl * Math.sign(na) - q * ta) / na, r = (-hl * Math.sign(na) - q * ta) / na; if (p < hi){ hi = p; fa = 1; } lo = Math.max(lo, r); } else if (Math.abs(q * ta) > hl) return false;
  if (Math.abs(nb) > 1e-6){ const p = (hw * Math.sign(nb) - q * tb) / nb, r = (-hw * Math.sign(nb) - q * tb) / nb; if (p < hi){ hi = p; fb = 1; fa = 0; } lo = Math.max(lo, r); } else if (Math.abs(q * tb) > hw) return false;
  if (hi < lo) return false; o.s = P.cn + hi; if (P.c){ let u; if (fb){ o.face = nb > 0 ? 'd' : 'e'; u = (q * ta + hi * na) / hl; } else { o.face = na > 0 ? 'f' : 't'; u = (q * tb + hi * nb) / hw; o.s -= .11 * u * u * u * u; } const n = FACES[o.face]; o.i = lim(Math.floor((u + 1) / 2 * n), 0, n - 1); } else o.face = null; return true;
}
// perto da quina a lateral tem o para-lama e o balanço para amassar, não a porta
const teto = (c, face, i) => (face === 'e' || face === 'd') && i >= 6 ? c.max.f * .85 : (face === 'e' || face === 'd') && i < 2 ? c.max.t * .85 : c.max[face];
const F = (c, face, a, i) => { const k = c.k[face], m = teto(c, face, i); return a < m ? k[0] + k[1] * a : k[0] + k[1] * m + (a - m) * 1.2e7; };
// reparte o amassado D entre as duas chapas para as duas fazerem a mesma força; devolve a força por metro
function reparte(a, fa, ia, b, fb, ib, ca, cb, D, o){
  if (!a){ o.a = 0; o.b = Math.max(cb, D); return F(b, fb, o.b, ib); } if (!b){ o.b = 0; o.a = Math.max(ca, D); return F(a, fa, o.a, ia); }
  const [A1, B1] = a.k[fa], [A2, B2] = b.k[fb]; let f = (D + A1 / B1 + A2 / B2) / (1 / B1 + 1 / B2), x = (f - A1) / B1, y = (f - A2) / B2; if (x < ca){ x = ca; y = Math.max(cb, D - x); } else if (y < cb){ y = cb; x = Math.max(ca, D - y); } const ma = teto(a, fa, ia), mb = teto(b, fb, ib); if (x > ma){ const e = x - ma; x -= e * .7; y += e * .7; } if (y > mb){ const e = y - mb; y -= e * .7; x += e * .7; } o.a = x; o.b = y; return Math.min(F(a, fa, x, ia), F(b, fb, y, ib));
}

export class Batidas {
  constructor(){ this.pares = new Map(); this.eventos = []; this.t = 0; this.grade = new Map(); this.fixos = []; this.id = 1; this.a = {}; this.b = {}; this.rp = {}; this.amostras = Array.from({ length: 8 }, () => ({})); this.maiorFundo = 0; }
  poe(o){ const b = obstaculo(o); b.id = this.id++; const r = b.tipo === 'poste' ? b.r : Math.hypot(b.hx, b.hz); if (r > 60) (this.grandes ||= []).push(b); else { for (let i = Math.floor((b.x - r) / 16); i <= Math.floor((b.x + r) / 16); i++) for (let j = Math.floor((b.z - r) / 16); j <= Math.floor((b.z + r) / 16); j++){ const k = i * 100003 + j; let l = this.grade.get(k); if (!l) this.grade.set(k, l = []); l.push(b); } b.r0 = r; } this.fixos.push(b); return b; }
  // CONTATO VIVO, para lataria, som e faísca: cada par encostado agora. Estes nomes não mudam. fundoA/B: amassado até aqui (m); fase 0 apertando, 1 soltando; fechou: o golpe já entrou em c.golpes
  get contatos(){ const L = []; for (const P of this.pares.values()){ const w = P.peso || 1; L.push({ a: P.A, b: P.B, o: P.O, x: P.peso ? P.xs / w : P.x0, y: P.y, y0: P.y0, y1: P.y1, z: P.peso ? P.zs / w : P.z0, nx: P.nx, nz: P.nz, v: P.vin, vt: P.vt || 0, fundoA: P.fundoA, fundoB: P.fundoB, faceA: P.faceA, faceB: P.faceB, larg: P.larg, raspa: P.raspa, forca: P.forca || 0, fase: P.fase, fechou: !!P.dito, t: this.t - P.t0 }); } return L; }
  plano(car, q){ const c = car.casca ||= casca(car.f); q.c = c; const l = Math.hypot(car.r00, car.r20) || 1; q.ax = car.r00 / l; q.az = car.r20 / l; q.bx = -q.az; q.bz = q.ax; q.hl = c.hl * Math.max(l, c.y1 / c.hl / 2); q.hw = c.hw; const d = c.cx - car.cgx; q.px = car.x + q.ax * d; q.pz = car.z + q.az * d; q.r = undefined; q.y0 = car.y - car.f.h + c.y0; q.y1 = car.y - car.f.h + car.f.alt * .8; return q; }
  planoFixo(o, q){ q.c = null; q.px = o.x; q.pz = o.z; q.y0 = o.y0; q.y1 = o.y1; if (o.tipo === 'poste'){ q.r = o.r; q.ax = 1; q.az = 0; q.bx = 0; q.bz = 1; q.hl = q.hw = o.r; } else { q.r = undefined; q.ax = Math.cos(o.yaw); q.az = -Math.sin(o.yaw); q.bx = -q.az; q.bz = q.ax; q.hl = o.hx; q.hw = o.hz; } return q; }

  passo(dt, carros){
    this.t += dt; for (let i = 0; i < carros.length; i++){ const c = carros[i]; if (c.fantasma) continue; const R = c.raioGiro + 1; if (c.id === undefined) c.id = 'v' + this.id++;
      for (let j = i + 1; j < carros.length; j++){ const d = carros[j]; if (d.fantasma || (c.dorme && d.dorme)) continue; const s = R + d.raioGiro + .5, dx = d.x - c.x, dz = d.z - c.z; if (dx * dx + dz * dz < s * s){ if (d.id === undefined) d.id = 'v' + this.id++; this.par(dt, c, d, null); } }
      if (c.dorme) continue; const a = Math.floor(c.x / 16), b = Math.floor(c.z / 16); for (let u = -1; u <= 1; u++) for (let w = -1; w <= 1; w++){ const l = this.grade.get((a + u) * 100003 + b + w); if (l) for (const o of l){ if (o.visto === this.t && o.quem === c || o.caiu) continue; o.visto = this.t; o.quem = c; const s = R + o.r0; if ((o.x - c.x) ** 2 + (o.z - c.z) ** 2 < s * s) this.par(dt, c, null, o); } }
      if (this.grandes) for (const o of this.grandes) this.par(dt, c, null, o); }
    for (const [k, p] of this.pares) if (this.t - p.visto > .12){ this.fecha(p); this.pares.delete(k); }
    for (const o of this.fixos) if (o.massa && (o.vx || o.vz)){ o.x += o.vx * dt; o.z += o.vz * dt; const v = Math.hypot(o.vx, o.vz), n = Math.max(0, v - (o.atrito || .5) * G * dt); o.vx *= n / v; o.vz *= n / v; o.yaw += (o.wy *= .985) * dt; }
  }

  par(dt, A, B, O){
    const p = this.plano(A, this.a), q = B ? this.plano(B, this.b) : this.planoFixo(O, this.b); if (p.y0 > q.y1 || q.y0 > p.y1) return; const chave = A.id + '|' + (B ? B.id : O.id); let P = this.pares.get(chave); const dx = q.px - p.px, dz = q.pz - p.pz;
    let nx, nz, folga; const vbx = B ? B.vx : O.vx, vbz = B ? B.vz : O.vz;
    if (P){ const D = P.dono ? (B || null) : A; if (D){ const l = Math.hypot(D.r00, D.r20) || 1, ax = D.r00 / l, az = D.r20 / l; nx = P.la * ax - P.lb * az; nz = P.la * az + P.lb * ax; } else { nx = P.nx; nz = P.nz; } }
    else { // eixo separador de maior folga; poste usa também a direção centro do poste -> ponto mais próximo
      let m = -1e9, dono = 0; const testa = (ex, ez, w) => { const d = dx * ex + dz * ez, s = d < 0 ? -1 : 1, ra = p.hl * Math.abs(p.ax * ex + p.az * ez) + p.hw * Math.abs(p.bx * ex + p.bz * ez), rb = q.r !== undefined ? q.r : q.hl * Math.abs(q.ax * ex + q.az * ez) + q.hw * Math.abs(q.bx * ex + q.bz * ez), g = Math.abs(d) - ra - rb; if (g > m){ m = g; nx = ex * s; nz = ez * s; dono = w; } };
      testa(p.ax, p.az, 0); testa(p.bx, p.bz, 0); if (q.r === undefined){ testa(q.ax, q.az, 1); testa(q.bx, q.bz, 1); } else { const u = lim(dx * p.ax + dz * p.az, -p.hl, p.hl), w = lim(dx * p.bx + dz * p.bz, -p.hw, p.hw), ex = dx - u * p.ax - w * p.bx, ez = dz - u * p.az - w * p.bz, l = Math.hypot(ex, ez); if (l > 1e-4) testa(ex / l, ez / l, 0); }
      folga = m; const vf = (A.vx - vbx) * nx + (A.vz - vbz) * nz + (Math.abs(A.wy) + (B ? Math.abs(B.wy) : 0)) * 2.5; if (m > Math.max(0, vf) * dt + .02) return; P = null; this.novo = dono;
    }
    // faixa lateral em comum, dividida em amostras
    const tx = -nz, tz = nx; p.ct = 0; p.cn = 0; q.ct = dx * tx + dz * tz; q.cn = 0; const meia = (k) => k.r !== undefined ? k.r : k.hl * Math.abs(k.ax * tx + k.az * tz) + k.hw * Math.abs(k.bx * tx + k.bz * tz), ma = meia(p), mb = meia(q), t0 = Math.max(-ma, q.ct - mb), t1 = Math.min(ma, q.ct + mb), larg = t1 - t0; if (larg < .015) return;
    const poste = q.r !== undefined, K = poste ? 1 : larg < .5 ? 2 : larg < 1.2 ? 4 : 6, w = poste ? 2 * q.r + .45 : larg / K, dist = dx * nx + dz * nz, S = this.amostras, ca = A.casca, cb = B ? B.casca : null; let n = 0;
    const y = B ? (p.y0 - ca.y0 + ca.yc + q.y0 - cb.y0 + cb.yc) / 2 : lim(p.y0 - ca.y0 + ca.yc, q.y0 + .02, q.y1), vm = Math.max(1, Math.hypot(A.vx - vbx, A.vz - vbz)); let perto = false;
    for (let i = 0; i < K; i++){ const tau = t0 + larg * (i + .5) / K, s = S[n], ea = s.ea ||= {}, eb = s.eb ||= {}; if (!borda(p, nx, nz, tau, ea) || !borda(q, -nx, -nz, -tau, (q.ct = -q.ct, eb))){ q.ct = Math.abs(q.ct) * Math.sign(dx * tx + dz * tz); continue; } q.ct = dx * tx + dz * tz;
      s.D = ea.s + eb.s - dist; s.ca = ea.face ? ca.am[ea.face][ea.i] : 0; s.cb = eb.face ? cb.am[eb.face][eb.i] : 0; if (s.D < s.ca + s.cb - vm * dt * 1.5 - .02) continue; perto = true; const cn = ea.s - s.ca, X = p.px + tx * tau + nx * cn, Z = p.pz + tz * tau + nz * cn; s.rx = X - A.x; s.ry = y - A.y; s.rz = Z - A.z; if (B){ s.sx = X - B.x; s.sy = y - B.y; s.sz = Z - B.z; } else { s.sx = X - O.x; s.sy = 0; s.sz = Z - O.z; } s.X = X; s.Z = Z;
      s.kn = A.invMassa(nx, 0, nz, s.rx, s.ry, s.rz) + (B ? B.invMassa(nx, 0, nz, s.sx, s.sy, s.sz) : O.massa ? 1 / O.massa : 0); s.kt = A.invMassa(tx, 0, tz, s.rx, s.ry, s.rz) + (B ? B.invMassa(tx, 0, tz, s.sx, s.sy, s.sz) : O.massa ? 1 / O.massa : 0); n++; }
    if (!perto) return;
    if (!P){ const D = this.novo ? B : A; P = { A, B, O, dono: this.novo, nx, nz, la: 0, lb: 0, fase: 0, vin: 0, visto: this.t, t0: this.t, av: [A.vx, A.vz], bv: B ? [B.vx, B.vz] : null, jn: 0, jt: 0, E: 0, xs: 0, zs: 0, peso: 0, larg: 0, fundoA: 0, fundoB: 0, faceA: null, faceB: null, raspa: 0 }; if (D){ const l = Math.hypot(D.r00, D.r20) || 1, ax = D.r00 / l, az = D.r20 / l; P.la = nx * ax + nz * az; P.lb = -nx * az + nz * ax; } }
    { const f = (c, k) => (c ? [k.y0 - c.y0 + c.yc - .16, k.y0 - c.y0 + c.yc + .20] : [k.y0, k.y1]), u = f(ca, p), w2 = f(cb, q), a = Math.max(u[0], w2[0], p.y0, q.y0), b = Math.min(u[1], w2[1], p.y1, q.y1); if (b - a > .03){ P.y0 = a; P.y1 = b; } else { const m = lim((a + b) / 2, Math.max(p.y0, q.y0), Math.min(p.y1, q.y1)); P.y0 = m - .05; P.y1 = m + .05; } P.y = (P.y0 + P.y1) / 2; }          // faixa de altura em que as chapas se encontram: para-choque de SUV contra para-choque de hatch é mais alto
    const rel = (s) => { const c = this.vr(A, B, O, s); return c; };
    let fecha = 0; for (let i = 0; i < n; i++){ rel(S[i]); fecha = Math.max(fecha, this.ux * nx + this.uz * nz); } let toca = false; for (let i = 0; i < n; i++) if (S[i].D + Math.max(0, fecha) * dt > S[i].ca + S[i].cb) toca = true; if (!toca) return; if (!this.pares.has(chave)){ P.vin = fecha; P.x0 = S[0].X; P.z0 = S[0].Z; this.pares.set(chave, P); this.eventos.push({ tipo: 'toque', a: A, b: B, o: O, v: fecha, x: S[0].X, y, z: S[0].Z, nx, nz }); } P.visto = this.t; if (fecha > P.vin) P.vin = fecha; if (P.fase === 1 && fecha > .6 && fecha > P.vin * .5){ P.fase = 0; P.vin = fecha; }
    // microinstantes: a força de cada faixa é a que a chapa aguenta naquele amassado
    const mi = fecha > 3 ? 4 : fecha > 1 ? 2 : 1, h = dt / mi, mu = O && O.mu !== undefined ? O.mu : .45, r = this.rp;
    for (let m = 0; m < mi; m++){
      for (let i = 0; i < n; i++){ const s = S[i]; s.jn = 0; s.jt = 0; const D = Math.max(s.D, s.ca + s.cb); s.teto = reparte(ca, s.ea.face, s.ea.i, cb, s.eb.face, s.eb.i, s.ca, s.cb, D, r) * w * h; if (O && O.resiste < Infinity && s.teto / h > O.resiste){ s.teto = O.resiste * h; P.cede = true; } }
      for (let it = 0; it < 5; it++) for (let i = 0; i < n; i++){ const s = S[i]; rel(s); const vn = this.ux * nx + this.uz * nz, falta = Math.min(0, s.D - s.ca - s.cb); let j = (vn + falta / h) / s.kn, a = lim(s.jn + j, 0, s.teto); j = a - s.jn; s.jn = a; let k = (this.ux * tx + this.uz * tz) / s.kt; const L = mu * s.jn, b = lim(s.jt + k, -L, L); k = b - s.jt; s.jt = b; this.bate(A, B, O, s, nx * j + tx * k, nz * j + tz * k); }
      // poste cravado na frente: as paredes do buraco seguram de lado
      if (poste && n && S[0].ca > .3 && S[0].D > S[0].ca - .15){ const s = S[0]; rel(s); const vt = this.ux * tx + this.uz * tz, L = (ca.k.f[0] + ca.k.f[1] * s.ca * .6) * s.ca * h, k = lim(vt / s.kt, -L, L); this.bate(A, B, O, s, tx * k, tz * k); P.jt += Math.abs(k); }
      let vmed = 0, soma = 0, desliza = 0; for (let i = 0; i < n; i++){ const s = S[i]; rel(s); const vn = this.ux * nx + this.uz * nz, vt = this.ux * tx + this.uz * tz; vmed = Math.max(vmed, vn); s.D += Math.max(0, vn) * h; soma += s.jn; P.jn += s.jn; P.jt += Math.abs(s.jt); if (s.jn > 0) desliza = Math.max(desliza, Math.abs(vt)); P.xs += s.X * s.jn; P.zs += s.Z * s.jn; P.peso += s.jn; if (P.cede && O && s.jn > 0) O.gasto += s.jn / h * Math.max(0, vn) * h;
        if (s.D > s.ca + s.cb && s.jn > 0 && !P.cede){ reparte(ca, s.ea.face, s.ea.i, cb, s.eb.face, s.eb.i, s.ca, s.cb, s.D, r); const da = r.a - s.ca, db = r.b - s.cb; P.E += (s.jn / h) * (da + db); s.ca = r.a; s.cb = r.b; if (s.ea.face){ ca.am[s.ea.face][s.ea.i] = Math.max(ca.am[s.ea.face][s.ea.i], r.a); if (r.a > P.fundoA){ P.fundoA = r.a; P.faceA = s.ea.face; } } if (s.eb.face){ cb.am[s.eb.face][s.eb.i] = Math.max(cb.am[s.eb.face][s.eb.i], r.b); if (r.b > P.fundoB){ P.fundoB = r.b; P.faceB = s.eb.face; } } } }
      P.raspa += desliza * h; P.forca = soma / h; P.vt = desliza; P.larg = Math.max(P.larg, larg); if (P.cede && O.gasto > (O.energia || 0)){ O.caiu = true; this.eventos.push({ tipo: 'caiu', o: O, nx, nz, v: vmed, a: A }); break; }
      // fim da compressão: a parte elástica devolve um pouco, uma vez só
      if (P.fase === 0 && vmed < .05 && soma > 0){ P.fase = 1; const alvo = P.vin * RESTITUICAO(P.vin) * (O && O.massa ? .6 : 1); for (let it = 0; it < 4; it++) for (let i = 0; i < n; i++){ const s = S[i]; if (s.jn <= 0) continue; rel(s); const vn = this.ux * nx + this.uz * nz, j = (vn + alvo) / s.kn; if (j > 0){ this.bate(A, B, O, s, nx * j, nz * j); P.jn += j; } } this.fechaCompressao(P, y); break; }
    }
    if (!P.B && P.O && !P.cede && fecha <= 0 && P.fase === 1) P.visto = this.t - .06; A.dorme = false; if (B) B.dorme = false;
  }
  vr(A, B, O, s){ this.ux = A.vx + A.wy * s.rz - A.wz * s.ry; this.uz = A.vz + A.wx * s.ry - A.wy * s.rx; if (B){ this.ux -= B.vx + B.wy * s.sz - B.wz * s.sy; this.uz -= B.vz + B.wx * s.sy - B.wy * s.sx; } else { this.ux -= O.vx; this.uz -= O.vz; } }
  bate(A, B, O, s, jx, jz){ A.impulso(-jx, 0, -jz, s.rx, s.ry, s.rz); if (B) B.impulso(jx, 0, jz, s.sx, s.sy, s.sz); else if (O.massa){ O.vx += jx / O.massa; O.vz += jz / O.massa; O.wy = lim(O.wy + (s.sz * jx - s.sx * jz) / (O.massa * .12), -12, 12); } }
  // a chapa volta um pouco (3 cm mais 8%): batida abaixo de uns 5 km/h quase não deixa marca
  fechaCompressao(P, y){ if (P.dito) return; P.dito = true; const { A, B, O } = P, x = P.xs / P.peso, z = P.zs / P.peso, lado = (C, fundo, face, sn, v0) => { if (!C) return 0; const dv = Math.hypot(C.vx - v0[0], C.vz - v0[1]), marca = Math.max(0, fundo * .92 - .03), rx = x - C.x, rz = z - C.z, lx = rx * C.r00 + rz * C.r20 + C.cgx, lz = rx * C.r02 + rz * C.r22, l = Math.hypot(C.r00, C.r20) || 1, nx = P.nx * sn, nz = P.nz * sn;
      if (marca > .004){ const b = C.y - C.f.h; C.casca.golpes.push({ x: lx, y: P.y - b, y0: P.y0 - b, y1: P.y1 - b, z: lz, dx: (nx * C.r00 + nz * C.r20) / l, dy: 0, dz: (nx * C.r02 + nz * C.r22) / l, fundo: marca, raio: lim(P.larg * .5 + .15, .2, 1.1), s: P.raspa, tinta: lim(P.jt / (P.jn + 1) * 1.2 + marca, 0, 1), dv, face, energia: .5 * C.m * dv * dv }); } C.casca.total += marca; return dv; };
    const dvA = lado(A, P.fundoA, P.faceA, -1, P.av), dvB = lado(B, P.fundoB, P.faceB, 1, P.bv || [0, 0]); this.maiorFundo = Math.max(this.maiorFundo, P.fundoA, P.fundoB); this.eventos.push({ tipo: 'batida', a: A, b: B, o: O, x, y, z, nx: P.nx, nz: P.nz, v: P.vin, dvA, dvB, y0: P.y0, y1: P.y1, energia: P.E, fundoA: P.fundoA, fundoB: P.fundoB, faceA: P.faceA, faceB: P.faceB, dura: this.t - P.t0, raspa: P.raspa }); }
  fecha(P){ if (P.peso > 0 && !P.dito) this.fechaCompressao(P, 0); else if (P.raspa > .3) this.eventos.push({ tipo: 'raspao', a: P.A, b: P.B, o: P.O, metros: P.raspa, x: P.xs / (P.peso || 1), z: P.zs / (P.peso || 1) }); for (const C of [P.A, P.B]) if (C && C.casca) for (const q in FACES){ const a = C.casca.am[q], b = C.casca.perm[q]; for (let i = 0; i < a.length; i++){ b[i] = Math.max(b[i], a[i] * .92 - .03); a[i] = b[i]; } } }
}

// carroceria no chão (capotado, barriga na guia): pontos da caixa contra o terreno, chapa que raspa e não quica
const PTS = [[1, 0, 1], [1, 0, -1], [-1, 0, 1], [-1, 0, -1], [.95, .55, 1], [.95, .55, -1], [-.95, .55, 1], [-.95, .55, -1], [.18, 1, .74], [.18, 1, -.74], [-.55, 1, .74], [-.55, 1, -.74], [0, 0, 1], [0, 0, -1]];
export function carcaca(c, ter, dt){
  const f = c.f, o = c.oc ||= {}; if (c.r11 > .94 && !(ter.tem && ter.celula(c.x, c.z)) && !ter.altura) return 0; let n = 0; const K = casca0(c); const h = dt;
  for (let i = 0; i < PTS.length; i++){ const p = PTS[i], lx = K.cx + p[0] * K.hl - c.cgx, ly = f.solo + p[1] * (f.alt - f.solo) - f.h, lz = p[2] * K.hw, rx = c.r00 * lx + c.r01 * ly + c.r02 * lz, ry = c.r10 * lx + c.r11 * ly + c.r12 * lz, rz = c.r20 * lx + c.r21 * ly + c.r22 * lz; if (c.y + ry > 1.2 && !ter.altura) continue; ter.em(c.x + rx, c.z + rz, o); const pen = o.y - c.y - ry; if (pen <= 0) continue;
    const vx = c.vx + c.wy * rz - c.wz * ry, vy = c.vy + c.wz * rx - c.wx * rz, vz = c.vz + c.wx * ry - c.wy * rx, quer = Math.min(.7, pen * 6), k = c.invMassa(0, 1, 0, rx, ry, rz), teto = (f.massa * 26 + 160 * f.massa * pen) * h; let j = lim((quer - vy) / k, 0, teto); if (j <= 0) continue; n++; const vt = Math.hypot(vx, vz), jt = vt > .01 ? Math.min(.42 * j, vt / k * .8) : 0; c.impulso(vt > .01 ? -vx / vt * jt : 0, j, vt > .01 ? -vz / vt * jt : 0, rx, ry, rz); if (vy < -1.6) marcaChao(c, i, K, lx + c.cgx, ly + f.h, lz, -vy, k, vx, vz); if (vy < -2.2) c.eventos.push({ tipo: 'latariaNoChao', v: -vy, x: c.x + rx, z: c.z + rz }); else if (vt > 2) c.arrasta = vt; }
  if (n){ const q = 1 - .8 * h; c.wx *= q; c.wy *= q; c.wz *= q; } return n;
}
// teto, coluna ou lateral contra o asfalto: golpe no formato de sempre, agora com dy. Fundura ESTIMADA: teto de carro aguenta umas 2,5 vezes o peso dele (NHTSA 216a pede 3 nos novos) antes de ceder
function marcaChao(c, i, K, x, y, z, v, k, vx, vz){ const f = c.f, m = 1 / k, F = f.massa * 9.81 * (y > f.alt * .7 ? (f.ano < 2010 ? 2.2 : 3) : 5), fundo = Math.min(.24, .5 * m * v * v / F * .8), nx = c.r10, ny = c.r11, nz = c.r12, A = c.casca.chaoT ||= {}, t = c.casca.golpes; if (fundo < .012) return; const g = A[i]; if (g && g.fundo >= fundo) return; const face = Math.abs(ny) > .6 ? (ny < 0 ? 'teto' : 'baixo') : Math.abs(nz) > Math.abs(nx) ? (nz < 0 ? 'd' : 'e') : nx < 0 ? 'f' : 't', w = Math.hypot(vx, vz); if (face === 'baixo') return; const q = { x, y, y0: y - .1, y1: y + .1, z, dx: nx, dy: ny, dz: nz, fundo: g ? fundo - g.fundo : fundo, raio: .35, s: w * .05, tinta: Math.min(1, .3 + w * .06), dv: v, face }; if (q.fundo < .008) return; t.push(q); c.casca.total += q.fundo; A[i] = { fundo }; }
const casca0 = (c) => c.casca ||= casca(c.f);
