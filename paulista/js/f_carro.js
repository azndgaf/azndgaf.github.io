// CARRO: corpo rígido de 6 graus de liberdade, 4 rodas com massa própria, mola, amortecedor, batente e barra, pneu com aderência combinada, motor, embreagem, câmbio, diferencial, freio com ABS.
// Passo interno de 240 Hz. Referências: Milliken (Race Car Vehicle Dynamics), Gillespie (Fundamentals of Vehicle Dynamics), Pacejka (Tyre and Vehicle Dynamics).
import { Corpo, G, GRAU, lim, suave } from './f_nucleo.js?v=70';
import { Pneu, aderencia } from './f_pneu.js?v=70';
import { torqueMotor } from './f_fichas.js?v=70'; import { Sintomas } from './f_sintomas.js?v=70'; import { Volante } from './f_volante.js?v=70';
const VENTO = .5 * 1.17;                    // meia densidade do ar (nível do mar, 25 °C)
export const SUB = 1 / 240;

export class Carro extends Corpo {
  // f: saída de ficha(); origem do modelo = chão, no meio dos eixos
  constructor(f, x = 0, y = 0, z = 0, yaw = 0){
    super(f.massa, f.Ix, f.Iy, f.Iz); this.f = f; this.cgx = f.L / 2 - f.a; this.raioGiro = Math.hypot(f.len, f.larg) / 2; this.pneus = [0, 1, 2, 3].map(() => new Pneu(f.pneu));
    this.rodas = [0, 1, 2, 3].map((i) => { const e = i >> 1, N0 = f.Nest[e], afunda = N0 / f.kPneu; return { x: i < 2 ? f.a : -f.b, z: (i & 1 ? 1 : -1) * f.bitola[e] / 2, e, R: f.R, Rr: f.R - afunda * .4, y0: f.R - afunda, comp: f.sobe, cubo: 0, w: 0, giro: 0, N: N0, Fy: 0, Fx: 0, J: 0, der: 0, esc: 0, trav: false, chao: true, est: 0, abs: 1, freio: 0, agua: 0, flutua: 0, piso: 'asfalto', pvx: 0, pvz: 0, kx: .11, ky: .14, vl: 0, vs: 0, rola: .013, furo: 0, torto: 0, tapa: 0 }; });
    this.gas = 0; this.sopro = .001; this.freio = 0; this.volante = 0; this.mao = 0; this.pressao = 0; this.marcha = 1; this.trocaT = 0; this.wm = f.motor.wMin; this.rpm = this.wm * 30 / Math.PI; this.ligado = true; this.manual = false; this.sentido = 1; this.absAtivo = false; this.tcAtivo = false; this.espAtivo = false; this.ajuda = 1;
    this.sint = null; this.S = null; this.V = null; this.dano = { torque: 1, freio: [1, 1, 1, 1], aderencia: [1, 1, 1, 1], puxa: 0 }; this.ax = this.ay = this.az = 0; this.eventos = []; this.o = {}; this.ad = {}; this.resto = 0; this.deriva = 0; this.dir = 0; this.carga = 0; this.cgz = 0; this.arria = null; this.Nc = null; this.poe(x, y, z, yaw);
  }
  poe(x, y, z, yaw){ this.yaw(yaw); this.vx = this.vy = this.vz = this.wx = this.wy = this.wz = 0; this.x = x + this.r00 * this.cgx; this.y = y + this.f.h; this.z = z + this.r20 * this.cgx; for (const r of this.rodas){ r.comp = this.f.sobe + (this.arria ? this.arria[r.e] : 0); r.cubo = 0; r.w = 0; r.J = 0; r.N = (this.Nc || this.f.Nest)[r.e]; } if (this.arria){ const [s, t] = this.arria; this.y -= (s * this.f.b + t * this.f.a) / this.f.L; } for (const p of this.pneus) p.ux = p.uy = 0; this.marcha = 1; this.sentido = 1; }
  // CARGA: itens [{ massa, x, y, z }] em kg e metros, na origem do modelo (chão, meio dos eixos; +X frente, +Z direita). Gente no banco, bolsa, som, cilindro de gás. Troca a lista inteira; [] esvazia.
  // Muda massa, centro de massa e inércia; mola, freio e pneu continuam os de fábrica. É por isso que a traseira arria, a frente levanta e o carro demora mais para andar e parar.
  poeCarga(itens = []){
    const f0 = this.f0 ||= this.f, m0 = f0.massa, x0 = f0.L / 2 - f0.a, S = itens.reduce((s, i) => s + i.massa, 0), M = m0 + S; let mx = m0 * x0, my = m0 * f0.h, mz = 0; for (const i of itens){ mx += i.massa * i.x; my += i.massa * i.y; mz += i.massa * (i.z || 0); } const cx = mx / M, h = my / M, dx = x0 - cx, dy = f0.h - h;
    let Ix = f0.Ix + m0 * dy * dy, Iy = f0.Iy + m0 * dx * dx, Iz = f0.Iz + m0 * (dx * dx + dy * dy); for (const i of itens){ const a = i.x - cx, b = i.y - h, c = i.z || 0; Ix += i.massa * (b * b + c * c); Iy += i.massa * (a * a + c * c); Iz += i.massa * (a * a + b * b); }
    const ux = cx - this.cgx, uy = h - this.f.h, rx = this.r00 * ux + this.r01 * uy, ry = this.r10 * ux + this.r11 * uy, rz = this.r20 * ux + this.r21 * uy; this.x += rx; this.y += ry; this.z += rz; this.vx += this.wy * rz - this.wz * ry; this.vy += this.wz * rx - this.wx * rz; this.vz += this.wx * ry - this.wy * rx;
    const a = f0.L / 2 - cx, b = f0.L - a; this.f = S ? { ...f0, massa: M, ms: f0.ms + S, h, a, b, Ix, Iy, Iz, freioFrente: f0.valvula ? lim(f0.freioFrente + (b - f0.b) / f0.L, .45, .86) : f0.freioFrente } : f0; this.cgx = cx; this.cgz = mz / M; this.m = M; this.im = 1 / M; this.Ix = Ix; this.Iy = Iy; this.Iz = Iz; this.carga = S; for (const r of this.rodas) r.x = r.e ? -b : a;
    this.Nc = [M * G * b / f0.L / 2, M * G * a / f0.L / 2]; this.arria = [0, 1].map((e) => lim((this.Nc[e] - f0.Nest[e]) / f0.k[e], -.03, f0.desce)); this.dorme = false; this.quieto = 0; return this;
  }
  // já andando, sem tranco: rodas girando na velocidade certa
  embala(v){ this.vx = this.r00 * v; this.vy = this.r10 * v; this.vz = this.r20 * v; for (const r of this.rodas) r.w = v / r.Rr; if (v >= 0){ this.sentido = 1; this.marcha = this.f.cvt ? 1 : this.melhorMarcha(v, .5); if (this.f.cvt) this.razao = lim(this.f.motor.wT * .8 / Math.max(1, v / this.f.R), this.f.marchas[1], this.f.marchas[0]); } else { this.sentido = -1; this.marcha = -1; } this.wm = Math.max(this.f.motor.wMin, Math.abs(v) / this.f.R * this.rel()); }
  get v(){ return this.vx * this.r00 + this.vy * this.r10 + this.vz * this.r20; }
  // posição da origem do modelo (chão, meio dos eixos)
  origem(o = {}){ const { cgx, f } = this; o.x = this.x - this.r00 * cgx - this.r01 * f.h; o.y = this.y - this.r10 * cgx - this.r11 * f.h; o.z = this.z - this.r20 * cgx - this.r21 * f.h; return o; }
  rel(){ if (this.f.cvt && this.marcha > 0) return this.razao || this.f.marchas[0]; return this.marcha < 0 ? this.f.re : this.f.marchas[Math.max(0, this.marcha - 1)] || 1; }
  melhorMarcha(v, gas){ const { marchas, motor: m, R } = this.f; let q = 1; const alto = m.wT + (m.wMax * .985 - m.wT) * suave(.25, .95, gas); for (let i = 1; i <= marchas.length; i++){ q = i; if (Math.abs(v) / R * marchas[i - 1] < alto) break; } return q; }

  cambio(h){
    const f = this.f, m = f.motor, v = this.v; if (this.trocaT > 0){ this.trocaT -= h; if (this.trocaT <= 0){ this.marcha = this.proxima; this.descansoT = .5; } return; } this.descansoT = Math.max(0, (this.descansoT || 0) - h);
    if (this.sentido < 0){ this.marcha = -1; return; } if (this.marcha < 0) this.marcha = 1; if (f.cvt){ // câmbio contínuo: a relação persegue o giro que o pedal pede
      const alvoW = m.wT * .42 + (m.wP * .98 - m.wT * .42) * suave(.1, .95, this.gas), q = lim(alvoW / Math.max(1, Math.abs(v) / f.R), f.marchas[1], f.marchas[0]); this.razao = (this.razao || f.marchas[0]) + lim(q - (this.razao || f.marchas[0]), -h * 9, h * 5); return; } if (this.manual || f.marchas.length < 2) return;
    const wr = (f.tracao === 'dianteira' ? this.rodas[0].w + this.rodas[1].w : this.rodas[2].w + this.rodas[3].w) / 2, w = Math.min(Math.abs(wr), Math.abs(v) / f.R + 4) * this.rel(), alto = m.wT * .95 + (m.wMax * .985 - m.wT * .95) * suave(.25, .95, this.gas);
    let q = this.marcha; if (w > alto && q < f.marchas.length) q++; else if (q > 1 && this.descansoT <= 0){ const nova = Math.abs(v) / f.R * f.marchas[q - 2], limite = this.gas > .9 ? m.wP * .93 : this.gas > .3 ? m.wT * 1.05 : m.wT * .62; if (nova < limite) q--; }
    if (q !== this.marcha) this.pedeMarcha(q);
  }
  pedeMarcha(q){ const S = this.S; if (this.trocaT > 0 || q === this.marcha || q < 1 || q > this.f.marchas.length) return; if (S){ if (q > Math.max(1, S.max)) return; if (S.ruins.has(q)){ // arranha, não entra, e o motorista passa para a vizinha
      this.eventos.push({ tipo: this.f.auto ? 'patinou' : 'arranhou', marcha: q }); const p = q + Math.sign(q - this.marcha); this.proxima = p >= 1 && p <= Math.min(this.f.marchas.length, S.max) && !S.ruins.has(p) ? p : this.marcha; this.trocaT = (this.f.troca || .05) * S.troca + .75; return; } }
    this.proxima = q; this.trocaT = (this.f.troca || .001) * (S ? S.troca : 1); }

  // uma fração de passo. ter: Terreno
  parte(h, ter){
    const f = this.f, m = f.motor, { r00, r10, r20, r01, r11, r21, r02, r12, r22 } = this, v = this.v, va = Math.abs(v), o = this.o, ad = this.ad, dt = this.dano; let FX = 0, FY = -f.ms * G, FZ = 0, TX = 0, TY = 0, TZ = 0; if (this.cgz){ const q = f.massa * G * this.cgz; TX += r22 * q; TZ -= r02 * q; }       // carga mais para um lado
    this.cambio(h); const fp = lim((this.freio - this.pressao) / Math.max(h, f.freioAtraso) * h, -h * 14, h * 9); this.pressao = lim(this.pressao + fp, 0, 1);
    // direção: Ackermann, menos o que a suspensão cede em curva
    const S = this.S, g = (S ? S.dirF : this.dir) * f.vira + dt.puxa * GRAU + (this.V ? this.V.sacode : 0), cede = -f.sub * (this.rodas[0].Fy + this.rodas[1].Fy) / (f.Nest[0] * 2), eixo = g + cede, tg = Math.tan(eixo), tb = f.bitola[0] * .5 / f.L;
    this.rodas[0].est = Math.atan(tg / (1 + tg * tb)) + this.rodas[0].torto + (S ? S.torto[0] : 0); this.rodas[1].est = Math.atan(tg / (1 - tg * tb)) + this.rodas[1].torto + (S ? S.torto[1] : 0); if (S){ this.rodas[2].est = this.rodas[2].torto + S.torto[2]; this.rodas[3].est = this.rodas[3].torto + S.torto[3]; }
    let carga = 0, chao = 0; const emPe = r11 > .25;
    for (let i = 0; i < 4; i++){
      const r = this.rodas[i], p = this.pneus[i], e = r.e, ly = r.y0 + r.comp - f.sobe - f.h, rx = r00 * r.x + r01 * ly + r02 * r.z, ry = r10 * r.x + r11 * ly + r12 * r.z, rz = r20 * r.x + r21 * ly + r22 * r.z, hx = this.x + rx, hy = this.y + ry, hz = this.z + rz;
      const vbx = this.vx + this.wy * rz - this.wz * ry, vby = this.vy + this.wz * rx - this.wx * rz, vbz = this.vz + this.wx * ry - this.wy * rx, vb = vbx * r01 + vby * r11 + vbz * r21; let ud = r.cubo - vb;
      const ce = Math.cos(r.est), se = Math.sin(r.est), ax = r00 * ce + r02 * se, ay = r10 * ce + r12 * se, az = r20 * ce + r22 * se; let N = 0, Nu = 0, nx = 0, ny = 1, nz = 0;
      const lh = Math.hypot(ax, az) || 1, dx = ax / lh, dz = az / lh, R = r.R - r.furo * f.pneuMed.flanco * .8 + (S && S.aro[i] ? S.aro[i] * Math.sin(r.giro) : 0); if (emPe){ ter.roda(hx, hz, dx, dz, R, o); if (this.sobre) for (const b of this.sobre){ const ex = b.x - hx, ez = b.z - hz, s = ex * dx + ez * dz, l = Math.abs(ex * -dz + ez * dx); if (Math.abs(s) < R * .98 && l < f.larguraPneu / 2 + b.r){ const q = b.y + Math.sqrt(R * R - s * s); if (q > o.precisa){ o.precisa = q; o.s = s; b.pisado = this; } } } }
      const pen = emPe ? o.precisa - hy : -1;
      if (pen > 0){
        if (o.s !== 0){ const s = o.s / R; ny = Math.sqrt(1 - s * s); nx = -s * dx; nz = -s * dz; } else { nx = o.nx; ny = o.ny; nz = o.nz; }
        const mole = o.s !== 0 ? .45 + .55 * ny : 1, pr = pen * ny, vn = vbx * nx + vby * ny + vbz * nz + ud * (r01 * nx + r11 * ny + r21 * nz), fl = f.pneuMed.flanco * .62; N = f.kPneu * mole * pr + (pr > fl ? (pr - fl) * f.kPneu * 5 : 0) - f.kPneu * .005 * vn; if (N < 0) N = 0;
        if (N > f.Nest[e] * 26) N = f.Nest[e] * 26; if (N > f.Nest[e] * 6.5 && N > r.tapa){ this.eventos.push({ tipo: 'pancadaRoda', roda: i, forca: N }); r.tapa = N; }                // bateu o aro: o dano decide se entorta ou fura
      } r.tapa *= .97; r.chao = N > 0; r.N = N; const pvx = vbx + this.wy * 0, k = R - Math.max(0, pen);
      // ponto de contato, frente e lado da roda no plano do chão
      const cx = rx - nx * k, cy = ry - ny * k, cz = rz - nz * k, wx = this.vx + this.wy * cz - this.wz * cy, wy = this.vy + this.wz * cx - this.wx * cz, wz = this.vz + this.wx * cy - this.wy * cx;
      let tx = ax - (ax * nx + ay * ny + az * nz) * nx, ty = ay - (ax * nx + ay * ny + az * nz) * ny, tz = az - (ax * nx + ay * ny + az * nz) * nz; { const l = 1 / (Math.hypot(tx, ty, tz) || 1); tx *= l; ty *= l; tz *= l; } const sx = ty * nz - tz * ny, sy = tz * nx - tx * nz, sz = tx * ny - ty * nx;
      const vl = wx * tx + wy * ty + wz * tz, vs = wx * sx + wy * sy + wz * sz; r.vl = vl; r.vs = vs; r.pvx = wx; r.pvz = wz;
      if (N > 0){ aderencia(o.piso, o.agua, Math.hypot(vl, vs), f.pneu, ad); ad.pico *= dt.aderencia[i] * (1 - r.furo * .45); r.piso = o.nome; r.agua = o.agua; r.flutua = ad.flutua; r.rola = o.piso.rola * (1 + r.furo * 7) * (1 + vl * vl / 3000) + (o.agua > 1 ? .0011 * Math.min(o.agua, 12) * vl * vl / 100 : 0); r.kx = ad.kx; r.ky = ad.ky; if (S) r.rola += S.arrasto[i]; } else { r.flutua = 0; r.rola = 0; }
      p.passo(h, vl, vs, r.w * r.Rr, N, ad); r.Fx = p.Fx; r.Fy = p.Fy; r.tx = tx; r.ty = ty; r.tz = tz; r.cx = cx; r.cy = cy; r.cz = cz;
      // roda de lado contra a guia: a lateral do pneu encosta na parede do degrau
      if (N > 0 && Math.abs(vs) > .15){ const s = Math.sign(vs), w = f.larguraPneu / 2 + .02, d = ter.degrau(hx + sx * s * w, hz + sz * s * w, hy - R); if (d > .05){ const alvo = Math.abs(vs) * this.m * .45, F = Math.min(alvo / h, 2.6 * f.Nest[e] * 2 + 9000); const j = -s * F; FX += sx * j; FY += 0; FZ += sz * j; const yy = ry - R + d * .6; TX += yy * sz * j; TY += (rz * sx - rx * sz) * j; TZ += -yy * sx * j; if (Math.abs(vs) > 1.2) this.eventos.push({ tipo: 'guiaLado', roda: i, v: Math.abs(vs) }); } }
      r.fTx = r.Fx * tx + r.Fy * sx; r.fTy = r.Fx * ty + r.Fy * sy; r.fTz = r.Fx * tz + r.Fy * sz; r.sx = sx; r.sy = sy; r.sz = sz; r.up = nx * r01 + ny * r11 + nz * r21; Nu = N * r.up;
      const lx = N * nx - Nu * r01, lyy = N * ny - Nu * r11, lz = N * nz - Nu * r21; FX += lx; FY += lyy; FZ += lz; TX += ry * lz - rz * lyy; TY += rz * lx - rx * lz; TZ += rx * lyy - ry * lx;
      // mola, amortecedor (mais firme na volta), batentes e barra
      const outra = this.rodas[i ^ 1], x = r.comp - f.sobe; let Fs = f.Nmola[e] * (S ? 1 - S.mola[i] : 1) + f.k[e] * x + f.c[e] * (S ? S.amort[i] : 1) * (ud > 0 ? .68 : 1.32) * lim(ud, -2.5, 2.5) + f.arb[e] * (r.comp - outra.comp); const sobra = r.comp - (f.sobe + f.desce) + .025; if (sobra > 0) Fs += f.k[e] * sobra * (6 + 260 * sobra) + f.c[e] * 1.5 * Math.max(0, ud); if (r.comp < .02) Fs -= f.k[e] * (.02 - r.comp) * 8; Fs = Math.max(Fs, r.comp <= .001 ? 0 : -f.Nmola[e]);
      const FU = Fs + r.J; FX += r01 * FU; FY += r11 * FU; FZ += r21 * FU; TX += ry * r21 * FU - rz * r11 * FU; TY += rz * r01 * FU - rx * r21 * FU; TZ += rx * r11 * FU - ry * r01 * FU;
      r.cubo += (Nu + r.fTx * r01 + r.fTy * r11 + r.fTz * r21 - Fs - r.J - f.mu4[e] * G * r11) / f.mu4[e] * h; ud = r.cubo - vb; r.comp += ud * h; const topo = f.sobe + f.desce + .035; if (r.comp < 0){ r.comp = 0; if (ud < 0) r.cubo = vb; } else if (r.comp > topo){ r.comp = topo; if (ud > 0) r.cubo = vb; } carga += N; if (N > 0) chao++;
    }
    this.noChao = chao;
    // centro de rolagem e antimergulho: a parte da força que passa pelos braços e não pela mola
    for (let e = 0; e < 2; e++){ const a = this.rodas[e * 2], b = this.rodas[e * 2 + 1], L = (a.fTx + b.fTx) * r02 + (a.fTy + b.fTy) * r12 + (a.fTz + b.fTz) * r22, j = -f.rc[e] * L / f.bitola[e], s = e ? 1 : -1; a.J = -j + s * a.Fx * f.anti[e]; b.J = j + s * b.Fx * f.anti[e]; }
    this.tracao(h, v, va);
    for (let i = 0; i < 4; i++){ const r = this.rodas[i], fx = r.Fx * r.tx + r.Fy * r.sx, fy = r.Fx * r.ty + r.Fy * r.sy, fz = r.Fx * r.tz + r.Fy * r.sz, u = fx * r01 + fy * r11 + fz * r21, x = fx - u * r01, y = fy - u * r11, z = fz - u * r21; if (!r.chao) continue; FX += x; FY += y; FZ += z; TX += r.cy * z - r.cz * y; TY += r.cz * x - r.cx * z; TZ += r.cx * y - r.cy * x; }
    const sp = Math.hypot(this.vx, this.vy, this.vz), ar = VENTO * f.CdA * sp; FX -= ar * this.vx; FZ -= ar * this.vz; FY -= ar * this.vy;
    const ax = FX / f.massa, ay = FY / f.ms, az = FZ / f.massa; this.ax = ax * r00 + ay * r10 + az * r20; this.az = ax * r02 + ay * r12 + az * r22; this.ay = ay; this.vx += ax * h; this.vy += ay * h; this.vz += az * h; this.torcao(TX * h, TY * h, TZ * h);
    // ar e buchas amortecem o giro em torno dos eixos deitados
    const am = 1 - .12 * h; this.wx *= am; this.wz *= am; this.wy *= 1 - .03 * h; this.anda(h);
  }

  // motor, embreagem, câmbio, diferencial, freio, ABS, controle de tração e o giro das rodas
  tracao(h, v, va){
    const f = this.f, m = f.motor, dt = this.dano, rd = this.rodas, dia = f.tracao === 'dianteira' ? 0 : 2, gr = this.rel() * (this.marcha < 0 ? -1 : 1), int = f.tracao === 'integral'; let gas = this.ligado ? this.gas : 0; if (f.respira){ this.sopro += (gas - this.sopro) * Math.min(1, h / (gas > this.sopro ? f.respira : f.respira * .5)); gas = this.sopro; } // carburador e coletor demoram a encher
    // controle de tração
    this.tcAtivo = false; if (f.esp && this.ajuda && !this.mao && gas > .1){ const k = Math.max(this.pneus[dia].kap, this.pneus[dia + 1].kap) * Math.sign(gr), teto = (rd[dia].kx || .11) * 1.5; this.corte = lim((this.corte ?? 1) + (k > teto ? -9 : 4) * h, .12, 1); if (this.corte < .95) this.tcAtivo = true; gas *= this.corte; } else this.corte = 1;
    const wd = int ? (rd[0].w + rd[1].w + rd[2].w + rd[3].w) / 4 : (rd[dia].w + rd[dia + 1].w) / 2, wl = wd * gr; let Tm = 0, J = 0; const trocando = this.trocaT > 0;
    if (trocando){ this.wm += lim((this.proxima ? Math.abs(wd) * (f.marchas[this.proxima - 1] || 1) : wl) - this.wm, -1, 1) * h * m.wP * 1.6; if (f.auto){ Tm = torqueMotor(m, Math.max(m.wMin, wl), gas) * .45; } }
    else if (m.eletrico){ this.wm = Math.abs(wl); Tm = wl >= -1 || gas > .02 ? torqueMotor(m, Math.max(0, wl), gas) * (gas > .02 ? 1 : suave(1, 12, wl)) : 0; J = m.I * gr * gr; }
    else { // arrancada: a embreagem (ou o conversor) escorrega até a roda alcançar o motor
      const larga = m.wMin + gas * (m.wT * (f.classe === 'esportivo' ? 1.15 : f.auto ? .8 : .95) - m.wMin) * .85; if (wl < larga){ const w = Math.max(larga, m.wMin); this.wm += (w - this.wm) * Math.min(1, h * 9); const t = torqueMotor(m, this.wm, gas), tr = f.auto ? 1 + .75 * lim(1 - wl / Math.max(1, this.wm), 0, 1) : 1; Tm = gas > .02 ? Math.max(0, t) * tr * Math.min(1, this.wm / Math.max(larga * .8, 1)) : (f.auto ? m.Tmax * .16 * lim(1 - wl / m.wMin, -1, 1) * (this.pressao > .02 ? 0 : 1) : wl > m.wMin * .55 ? torqueMotor(m, wl, 0) * .6 : 0); if (this.paradoN) Tm = 0; }
      else { this.wm = wl; Tm = torqueMotor(m, wl, gas); J = m.I * gr * gr; if (wl > m.wMax * 1.02) this.eventos.push({ tipo: 'giroAlto', rpm: wl * 30 / Math.PI }); } }
    this.wm = lim(this.wm, 0, m.wMax * 1.25); this.rpm = this.wm * 30 / Math.PI; Tm *= Tm > 0 ? dt.torque * f.rend * (this.S ? this.S.pulso : 1) : 1 / f.rend; this.torqueRoda = Tm * gr;
    const par = Tm * gr / (int ? 4 : 2), lsd = f.blocante ? lim((rd[dia].w - rd[dia + 1].w) * 60, -1, 1) * f.blocante * Math.abs(Tm * gr) * .5 : 0;
    // ESP: se a carroceria gira mais do que o volante pede, freia a roda da frente de fora
    let e0 = 0, e1 = 0; this.espAtivo = false; if (f.esp && this.ajuda && !this.mao && v > 7){ const est = (rd[0].est + rd[1].est) / 2, quer = -lim(v * est / (f.L * (1 + (v / 24) ** 2)), -8.5 / v, 8.5 / v), sobra = this.wy - quer; if (Math.abs(sobra) > .12 && Math.abs(this.wy) > Math.abs(quer)){ this.espAtivo = true; const q = lim((Math.abs(sobra) - .12) * 2.4, 0, 1) * f.freioTotal * .22 * f.R; if (this.wy > 0) e1 = q; else e0 = q; } }
    this.absAtivo = false; const Bt = this.pressao * f.freioTotal * f.R * (this.S ? this.S.pedal : 1);
    let d0 = 0, d1 = 0; const Ie = [0, 0, 0, 0], Tq = [0, 0, 0, 0], Tb = [0, 0, 0, 0];
    for (let i = 0; i < 4; i++){
      const r = rd[i], p = this.pneus[i], motriz = int || (i >> 1) === (dia >> 1), fr = r.e ? 1 - f.freioFrente : f.freioFrente; let b = Bt * fr / 2 * (f.abs && r.e ? 1.25 : 1) * dt.freio[i]; if (this.S && this.S.disco[i]) b *= 1 + this.S.disco[i] * .45 * Math.sin(r.giro);
      // ABS: compara a roda com o chão NO SENTIDO EM QUE O CARRO ANDA (vale igual de ré). Solta quando passa do pico, segura, e aperta de novo. Abaixo de 4 km/h desliga.
      if (f.abs){ const vv = Math.abs(r.vl), s = Math.sign(r.vl), esc = vv > .5 ? 1 - r.w * r.Rr * s / vv : 0, k = r.kx || .11; if (vv > 1.1 && b > 0 && r.chao){ if (esc > k * 1.45) r.abs -= h * (esc > k * 3 ? 16 : 8); else if (esc < k * .95) r.abs += h * 5; r.abs = lim(r.abs, .04, 1); if (r.abs < .97) this.absAtivo = true; b *= r.abs; } else r.abs = Math.min(1, r.abs + h * 8); if (i > 1 && vv > 1.1){ const q = Math.min(rd[2].abs, rd[3].abs); if (r.abs > q + .05) r.abs = q + .05; } }
      if (r.e && this.mao) b += this.mao * f.mao * f.R * .5; if (i === 0) b += e0; if (i === 1) b += e1; b += (r.rola || 0) * r.N * r.Rr; if (r.travada) b = 1e6;
      const q = r.Rr * r.Rr * p.rig; Ie[i] = f.Iroda + q * h; Tb[i] = b; Tq[i] = (motriz ? par + (i & 1 ? lsd : -lsd) : 0) - r.Fx * r.Rr;
    }
    // inércia do motor dividida entre as rodas motrizes (diferencial aberto): sistema 2 x 2 fechado
    for (let e = 0; e < 2; e++){ const i = e * 2, j = i + 1, motriz = int || e === (dia >> 1), q = motriz && !trocando ? J / (int ? 8 : 4) : 0, a = Ie[i] + q, b = Ie[j] + q, det = a * b - q * q, ti = Tq[i], tj = Tq[j]; const antes = [rd[i].w, rd[j].w]; let wi = rd[i].w + (b * ti - q * tj) / det * h, wj = rd[j].w + (a * tj - q * ti) / det * h;
      // freio e rolagem passam pelo mesmo diferencial: frear as duas rodas também freia o motor. Quem travaria fica em zero, e a outra recebe o que sobra
      { const si = Math.sign(wi), sj = Math.sign(wj), Bi = Tb[i] * h, Bj = Tb[j] * h; let ni = wi - (b * Bi * si - q * Bj * sj) / det, nj = wj - (a * Bj * sj - q * Bi * si) / det; const ti0 = ni * si <= 0, tj0 = nj * sj <= 0; if (ti0 && tj0) ni = nj = 0; else if (ti0){ ni = 0; nj = wj + (q * wi - Bj * sj) / b; if (nj * sj <= 0) nj = 0; } else if (tj0){ nj = 0; ni = wi + (q * wj - Bi * si) / a; if (ni * si <= 0) ni = 0; } wi = ni; wj = nj; } rd[i].w = wi; rd[j].w = wj;
      for (let n = 0; n < 2; n++){ const r = rd[i + n], p = this.pneus[i + n]; r.Fx += p.rig * (r.w - antes[n]) * r.Rr; const mx = p.p.mu * 1.25 * r.N; r.Fx = lim(r.Fx, -mx, mx); r.giro += r.w * h; r.esc = Math.min(1, Math.abs(p.kap)); r.der = Math.abs(r.vl) + Math.abs(r.vs) > 1.5 ? Math.atan2(Math.abs(r.vs), Math.abs(r.vl)) / GRAU : 0; r.trav = Math.abs(r.w * r.Rr) < .4 && Math.abs(r.vl) > 1.5; } }
  }
  // um passo do jogo (1/120 s): divide em partes de no máximo 1/240 s
  passo(dt, ter, n = Math.max(1, Math.ceil(dt / SUB - 1e-6))){ if (this.dano.est || this.dano.altura){ this.S = this.sint ||= new Sintomas(this.f, this.semente || 1); this.S.passo(dt, this); } else this.S = null; (this.V ||= new Volante(this.f)).passo(dt, this); const h = dt / n; for (let i = 0; i < n; i++) this.parte(h, ter); const v = this.v, l = this.vx * this.r02 + this.vz * this.r22; this.deriva = Math.hypot(v, l) > 2 ? Math.atan2(l, v) : 0; }

  // pedais e volante diretos: gas e freio de 0 a 1, volante de -1 (esquerda) a 1 (direita). sentido: 1 frente, -1 ré
  pedais(gas, freio, volante, mao = 0){ this.gas = gas; this.freio = freio; this.dir = volante; this.mao = mao; }
  // teclado, com o mesmo comportamento do jogo de hoje: W acelera, S freia e depois engata a ré, volante com velocidade de mão humana, contraesterço assistido
  comando(w, s, lado, mao, dt){
    const f = this.f, v = this.v, va = Math.abs(v); let gas = 0, freio = 0; const quer = w && !s ? 1 : s && !w ? -1 : 0;
    if (quer){ if (v * quer < -.25) freio = 1; else if (this.sentido !== quer){ freio = .5; this.engata = (this.engata || 0) + dt; if (this.engata > (f.massa > 5000 ? .55 : .24)){ this.sentido = quer; this.engata = 0; } } else gas = 1; } else if (w && s) freio = 1;
    this.pedal = freio ? Math.min(freio, Math.max(.3, (this.pedal || 0) + dt * 3.4)) : 0; this.gasT = gas ? Math.min(1, Math.max(.25, (this.gasT || 0) + dt * 4)) : 0;
    this.guia(lado, mao, dt); this.gas = this.gasT; this.freio = this.pedal; this.mao = mao ? 1 : 0;
  }
  // volante do teclado: pede a curva que o pneu aguenta (um pouco além, para dar para errar), não o batente
  guia(lado, mao, dt){
    const f = this.f, v = this.v, va = Math.abs(v), mu = this.muSentido(), topo = va < 3 ? f.vira : Math.min(f.vira, Math.atan(f.L * (mu * G * 1.05) / (va * va)) + (f.sub * mu + this.rodas[0].ky * 1.05)); let alvo = lado * (mao && va > 6 ? Math.max(topo, f.vira * .8) : topo) / f.vira;
    // contraesterço assistido: com a traseira solta, a roda da frente busca a direção em que o eixo da frente está indo de verdade, mais um pouco do que o jogador pede e um freio no rodopio
    const b = this.deriva, ab = Math.abs(b); this.maoT = mao ? .55 : Math.max(0, (this.maoT || 0) - dt); let pega = 0; if (this.ajuda && !mao && v > 3 && ab > .08 && ab < 1.9){ const lat = this.vx * this.r02 + this.vz * this.r22 - this.wy * f.a, bf = Math.atan2(lat, Math.max(v, 1)), ky = this.rodas[0].ky; pega = Math.min(1, (ab - .08) / .13) * this.ajuda * (1 - .95 * Math.min(1, this.maoT / .4)); alvo += (lim((bf + lado * ky * .8 + lim((this.wy + lado * Math.min(1.1, 8 / Math.max(va, 6))) * .22, -ky, ky)) / f.vira, -1, 1) - alvo) * pega; }
    const bat = f.lento * (this.S ? this.S.pesada : 1), taxa = (Math.abs(alvo) < Math.abs(this.dir) || alvo * this.dir < 0 ? 1.5 : 1) * (1 + pega * 1.6) / bat * (1 / (1 + (va / 45) ** 2)) * dt; this.dir += lim(alvo - this.dir, -taxa * 2, taxa * 2);
    // solta a mão e o carro alinha: buchas e pneus arrastando de lado comem o giro que sobra
    if (this.ajuda && !mao && va > 3 && Math.abs(lado) < .1 && this.gas < .3){ this.wy *= Math.exp(-dt * (ab < .3 ? 1.8 : 1.1)); }
  }
  muSentido(){ const r = this.rodas[0], S = this.o.piso; if (!S) return .8; const u = lim((r.agua || 0) / .5, 0, 1); return (S.seco.pico + (S.molhado.pico - S.seco.pico) * u) * this.f.pneu.mu * this.f.pneu.lat * .93; }
  // mesmo formato do veiculo.js do jogo
  estado(e = {}){ this.origem(e); e.q = [this.qx, this.qy, this.qz, this.qw]; e.v = this.v; e.rpm = this.rpm; e.marcha = this.trocaT > 0 ? 0 : this.marcha; e.repouso = .2; e.rodas = this.rodas.map((r) => ({ giro: r.giro, w: r.w, esterco: -r.est, sus: .2 - (r.comp - this.f.sobe), chao: r.chao, esc: r.chao ? r.esc : 0, der: r.chao ? r.der : 0, trav: r.chao && r.trav, vx: r.pvx, vz: r.pvz, carga: r.N, piso: r.piso, agua: r.agua, flutua: r.flutua })); return e; }
}
