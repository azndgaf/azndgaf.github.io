// MUNDO: passo fixo de 1/120 s, três níveis de detalhe por veículo, troca de nível sem salto, sono, interpolação para o desenho. Junta carro, moto, batida e gente.
import { G, lim } from './f_nucleo.js?v=69'; import { Terreno } from './f_terreno.js?v=69'; import { torqueMotor } from './f_fichas.js?v=69'; import { Batidas, carcaca } from './f_batida.js?v=69';
export const DT = 1 / 120;
// Nível 0: 240 Hz completo (jogador, quem está batendo, até 35 m). Nível 1: o mesmo modelo a 120 Hz (até 90 m). Nível 2: modelo de uma linha, a 40 Hz.
export const NIVEL = { perto: 35, meio: 90, folga: 8 };

// inclinação que a carroceria teria parada naquela aceleração (graus de liberdade da mola já assentados)
function assento(c, ax, al, o){ const f = c.f, kr = .5 * f.k[0] * f.bitola[0] ** 2 + .5 * f.k[1] * f.bitola[1] ** 2 + f.arb[0] * f.bitola[0] ** 2 + f.arb[1] * f.bitola[1] ** 2, rc = f.rc[0] * f.b / f.L + f.rc[1] * f.a / f.L, br = f.h - rc; o.rx = lim(-al * f.ms * br / Math.max(1, kr - f.ms * G * br), -.2, .2); const kp = 2 * (f.k[0] * f.a * f.a + f.k[1] * f.b * f.b); o.rz = lim(ax * f.ms * f.h * .85 / kp, -.09, .09); return o; }
const tmp = {}, gr = [{}, {}, {}, {}];
// põe a carroceria e as rodas de acordo com rumo, chão e inclinação
function veste(c, yaw, ter, rx, rz, dt){
  const f = c.f, cy = Math.cos(yaw), sy = Math.sin(yaw); let ya = 0, yb = 0, ye = 0, yd = 0; for (let i = 0; i < 4; i++){ const r = c.rodas[i], X = r.x + 0, wx = c.x + cy * X + sy * r.z, wz = c.z - sy * X + cy * r.z; const q = ter.em(wx, wz, gr[i]); if (i < 2) ya += q.y / 2; else yb += q.y / 2; if (i & 1) yd += q.y / 2; else ye += q.y / 2; r.piso = q.nome; r.agua = q.agua; }
  const pz = Math.atan2(ya - yb, f.L) + rz + (c.arria ? (c.arria[1] - c.arria[0]) / f.L : 0), px = -Math.atan2(yd - ye, (f.bitola[0] + f.bitola[1]) / 2) + rx, s0 = c.arria ? c.arria[0] : 0, s1 = c.arria ? c.arria[1] : 0, y = (ya * f.b + yb * f.a) / f.L + f.h - (s0 * f.b + s1 * f.a) / f.L, k = c.longeY === undefined ? 1 : Math.min(1, dt * 9); c.longeY = (c.longeY ?? y) + (y - (c.longeY ?? y)) * k; c.lpz = (c.lpz ?? pz) + (pz - (c.lpz ?? pz)) * k; c.lpx = (c.lpx ?? px) + (px - (c.lpx ?? px)) * k; c.y = c.longeY;
  const a = Math.sin(yaw / 2), b = Math.cos(yaw / 2), e = Math.sin(c.lpz / 2), g = Math.cos(c.lpz / 2), h = Math.sin(c.lpx / 2), i = Math.cos(c.lpx / 2); const zx = a * e, zy = a * g, zz = b * e, zw = b * g; c.qx = zw * h + zx * i; c.qy = zy * i + zz * h; c.qz = zz * i - zy * h; c.qw = zw * i - zx * h; c.matriz();       // yaw * arfagem * rolagem
  for (const r of c.rodas){ const alvo = lim(f.sobe + (r.e ? s1 : s0) - rz * r.x + rx * r.z, 0, f.sobe + f.desce); r.comp = alvo; }
}
// Carro de longe: linha com massa, motor, freio, aderência e inclinação. Escreve nos MESMOS campos do carro completo.
export function passoLonge(c, dt, ter){
  const f = c.f, v = c.v0 ?? (c.v0 = Math.hypot(c.vx, c.vz) * Math.sign(c.v || 1)), va = Math.abs(v), yaw = c.yaw0 ?? (c.yaw0 = c.rumo), mu = c.muSentido();
  let F = 0; if (c.gas > .02){ const R = f.R; if (c.sentido > 0) { if (f.cvt){ c.marcha = 1; c.razao = lim((f.motor.wT * .5 + (f.motor.wP - f.motor.wT * .5) * c.gas) / Math.max(1, va / R), f.marchas[1], f.marchas[0]); } else c.marcha = c.melhorMarcha(v, c.gas); } else c.marcha = -1; const g = c.rel(), w = Math.max(va / R * g, f.motor.eletrico ? 0 : f.motor.wT * .75), T = torqueMotor(f.motor, w, c.gas) * f.rend * c.dano.torque; F = Math.min(T * g / R, mu * f.massa * G * .5) * c.sentido; c.wm = w; } else { F = -Math.sign(v) * Math.min(va * 60, f.massa * .35); c.wm = Math.max(f.motor.wMin, va / f.R * c.rel()); } c.rpm = c.wm * 30 / Math.PI;
  c.pressao += lim(c.freio - c.pressao, -12 * dt, dt / f.freioAtraso); const Ff = Math.min((c.pressao + c.mao * .35) * f.freioTotal, mu * f.massa * G * (f.abs ? .97 : .85)); let ax = (F - Math.sign(v) * (.585 * f.CdA * v * v + .013 * f.massa * G)) / f.massa; let nv = v + ax * dt; const df = Ff / f.massa * dt; nv = Math.abs(nv) <= df ? 0 : nv - Math.sign(nv) * df; if (v * nv < 0 && c.gas < .02) nv = 0; ax = (nv - v) / dt;
  const est = Math.tan(c.dir * f.vira), giro = lim(-nv * est / (f.L * (1 + nv * nv * f.sub / (G * f.L))), -mu * G * .92 / Math.max(va, .5), mu * G * .92 / Math.max(va, .5)); c.wy += (giro - c.wy) * Math.min(1, dt * 9); const al = -c.wy * nv;                 // aceleração para a direita
  const ny = yaw + c.wy * dt, bt = -c.wy * f.b / Math.max(4, va) * Math.sign(nv || 1) * -1 - lim(al / (mu * G), -1, 1) * c.rodas[2].ky * .42, m = ny - bt * 0; c.beta = (c.beta ?? 0) + (bt - (c.beta ?? 0)) * Math.min(1, dt * 8);
  const cy = Math.cos(m), sy = Math.sin(m), vl = nv * Math.tan(c.beta) * (va > 2 ? 1 : 0); c.vx = cy * nv + sy * vl; c.vz = -sy * nv + cy * vl; c.vy = 0; c.x += c.vx * dt; c.z += c.vz * dt; c.v0 = nv; c.yaw0 = ny; c.ax = ax; c.az = al; assento(c, ax, al, tmp); const k = Math.min(1, dt * 8); c.irx = (c.irx ?? tmp.rx) + (tmp.rx - (c.irx ?? tmp.rx)) * k; c.irz = (c.irz ?? tmp.rz) + (tmp.rz - (c.irz ?? tmp.rz)) * k; c.wx = c.wz = 0; veste(c, ny, ter, c.irx, c.irz, dt);
  const eix = Math.atan(est); c.rodas[0].est = c.rodas[1].est = eix; for (const r of c.rodas){ r.w = nv / r.Rr; r.giro += r.w * dt; r.chao = true; r.trav = false; r.esc = 0; r.der = 0; r.N = (c.Nc || f.Nest)[r.e]; } c.deriva = va > 2 ? c.beta : 0; c.noChao = 4;
}
export function paraLonge(c){ c.v0 = c.v; c.yaw0 = c.rumo; c.beta = c.deriva; c.longeY = undefined; c.lpx = c.lpz = undefined; const f = c.f; c.irz = Math.asin(lim(c.r10, -1, 1)); c.irx = -Math.asin(lim(c.r12, -1, 1)); c.longeY = c.y; c.lpz = c.irz; c.lpx = c.irx; c.fase = 0; }
// de volta ao completo: molas já comprimidas, pneus já torcidos na curva, rodas na velocidade certa
export function paraPerto(c, ter){
  const f = c.f, al = c.az || 0, ax = c.ax || 0; for (let i = 0; i < 4; i++){ const r = c.rodas[i], p = c.pneus[i], fr = r.e ? f.a / f.L : f.b / f.L, NE = (c.Nc || f.Nest)[r.e], N = Math.max(200, NE + (r.e ? 1 : -1) * ax * f.massa * f.h / f.L / 2 - (i & 1 ? 1 : -1) * al * f.massa * f.h / f.bitola[r.e] * .5); r.N = N;
    const lx = r.x, ly = r.y0 + r.comp - f.sobe - f.h, lz = r.z, rx = c.r00 * lx + c.r01 * ly + c.r02 * lz, rz = c.r20 * lx + c.r21 * ly + c.r22 * lz; r.cubo = c.vy; r.w = c.v / r.Rr; const mu = c.muSentido(), quer = al * f.massa * fr / 2 * N / NE, d = f.pneu.Ly * r.ky; p.uy = lim(quer / Math.max(1, mu * N * 2.2), -.9, .9) * d; p.ux = lim(ax * f.massa / 4 / Math.max(1, mu * N * 2.6), -.5, .5) * f.pneu.Lx * r.kx; r.Fy = quer; r.J = 0; }
  c.v0 = c.yaw0 = c.beta = c.longeY = c.lpx = c.lpz = c.irx = c.irz = undefined;
}
// carro que vem do trânsito do jogo (posição, rumo, velocidade, aceleração e giro): nasce já assentado, sem pulo
export function adota(c, ter, { x, z, yaw, v = 0, ax = 0, giro = 0 }){ c.poe(x, ter.em(x, z, tmp).y, z, yaw); c.embala(v); c.wy = giro; c.ax = ax; c.az = -giro * v; c.dir = lim(Math.atan(-giro * c.f.L * (1 + v * v * c.f.sub / (G * c.f.L)) / Math.max(Math.abs(v), 1)) / c.f.vira, -1, 1); const o = assento(c, ax, c.az, {}); veste(c, yaw, ter, o.rx, o.rz, 1); paraPerto(c, ter); return c; }

export class Mundo {
  constructor({ terreno = new Terreno() } = {}){ this.ter = terreno; this.carros = []; this.motos = []; this.gente = []; this.batidas = new Batidas(); this.sobra = 0; this.t = 0; this.n = 0; this.foco = { x: 0, z: 0 }; this.conta = [0, 0, 0, 0]; this.maxPassos = 6; }
  poeCarro(c){ c.nivel = 0; c.prev = [c.x, c.y, c.z, c.qx, c.qy, c.qz, c.qw]; this.carros.push(c); return c; }
  tira(c){ for (const l of [this.carros, this.motos, this.gente]){ const i = l.indexOf(c); if (i >= 0) l.splice(i, 1); } }
  poeMoto(m){ m.nivel = 0; m.prev = [m.x, m.y, m.z, 0, 0, 0, 1]; this.motos.push(m); return m; }
  poePessoa(p){ this.gente.push(p); return p; }
  niveis(){ const { x, z } = this.foco; for (const c of this.carros){ const d = Math.hypot(c.x - x, c.z - z), at = c.nivel, tem = this.t - (c.bateuT ?? -9) < 4 || c.r11 < .9; let q = c.jogador || tem || d < NIVEL.perto + (at === 0 ? NIVEL.folga : 0) ? 0 : d < NIVEL.meio + (at <= 1 ? NIVEL.folga : 0) ? 1 : 2; if (q === at) continue; if (q === 2){ if (Math.abs(c.deriva) > .12 || c.noChao < 4) continue; paraLonge(c); } else if (at === 2) paraPerto(c, this.ter); c.nivel = q; } }
  // boneco completo só para os 8 mais perto (até 25 m); os outros usam menos microinstantes
  nivelGente(){ const { x, z } = this.foco, L = this._rg ||= []; L.length = 0; for (const p of this.gente) if (p.rag){ p._d = Math.hypot(p.x - x, p.z - z); L.push(p); } L.sort((a, b) => a._d - b._d); L.forEach((p, i) => { p.nivel = i < 8 && p._d < 25 ? 0 : 1; }); }
  // chame uma vez por quadro com o tempo real. Devolve a fração para interpolar o desenho
  quadro(seg){ this.sobra = Math.min(this.sobra + seg, DT * this.maxPassos); this.niveis(); this.nivelGente(); while (this.sobra >= DT - 1e-9){ this.passo(); this.sobra -= DT; } return this.sobra / DT; }
  passo(){
    this.t += DT; this.n++; this.conta[0] = this.conta[1] = this.conta[2] = this.conta[3] = 0; const { ter } = this;
    for (const c of this.carros){ if (c.dorme && (c.gas > .02 || Math.abs(c.vx) + Math.abs(c.vz) + Math.abs(c.vy) > .06)){ c.dorme = false; c.quieto = 0; } const p = c.prev; p[0] = c.x; p[1] = c.y; p[2] = c.z; p[3] = c.qx; p[4] = c.qy; p[5] = c.qz; p[6] = c.qw; }
    const antes = this.batidas.eventos.length; this.batidas.passo(DT, this.carros); for (let i = antes; i < this.batidas.eventos.length; i++){ const e = this.batidas.eventos[i]; for (const c of [e.a, e.b]) if (c){ if (c.nivel === 2){ paraPerto(c, ter); c.nivel = 0; } c.bateuT = this.t; } }
    this.corposNoChao();
    for (let i = 0; i < this.carros.length; i++){ const c = this.carros[i]; if (c.dorme){ this.conta[3]++; continue; } this.conta[c.nivel]++;
      if (c.nivel === 2){ c.fase = (c.fase || 0) + 1; if ((this.n + i) % 3 === 0) passoLonge(c, DT * 3, ter); continue; } if (c.freiaCrianca){ c.freiaCrianca--; c.gas = 0; c.freio = 1; } if (c.nivel === 0 || c.r11 < .94) carcaca(c, ter, DT); c.passo(DT, ter, c.nivel === 0 ? 2 : 1);
      if (Math.abs(c.vx) + Math.abs(c.vz) + Math.abs(c.vy) < .03 && Math.abs(c.wx) + Math.abs(c.wy) + Math.abs(c.wz) < .03 && c.gas < .02 && !c.jogador && (c.freio > .1 || c.mao || c.r11 < .3)){ c.quieto = (c.quieto || 0) + DT; if (c.quieto > .8){ c.dorme = true; c.vx = c.vy = c.vz = c.wx = c.wy = c.wz = 0; } } else c.quieto = 0; }
    this.passoGente(DT);
    if (this.aposPasso) this.aposPasso(this);
  }
  corposNoChao(){
    // corpo no chão: a roda sobe nele de verdade
    for (const c of this.carros) c.sobre = null; for (const p of this.gente) if (p.rag && !p.crianca && p.modo !== 'levanta') for (const c of this.carros) if ((c.x - p.x) ** 2 + (c.z - p.z) ** 2 < 20 + c.raioGiro ** 2){ for (const k of [0, 1, 2, 10, 13]){ const b = p.rag.B[k]; if (b.y > .5) continue; (c.sobre ||= []).push({ x: b.x, z: b.z, y: b.y + .07, r: k > 2 ? .10 : .17, p }); } }
  }
  // motos e pessoas (a ponte do Jolt também usa esta parte)
  passoGente(dt){
    for (const c of this.carros) if (c.sobre) for (const b of c.sobre) if (b.pisado){ b.p.fere(b.r > .12 ? 'torax' : 'pernaE', 160); }
    for (const m of this.motos) m.passoMundo(dt, this); for (const p of this.gente){ p.desvia[0] *= .9; p.desvia[1] *= .9; } for (let i = 0; i < this.gente.length; i++) this.gente[i].passoMundo(dt, this, i);
  }
  // pose para desenhar, entre o passo anterior e o atual (origem do modelo no chão, meio dos eixos)
  pose(c, a, o = {}){ const p = c.prev, q = [c.x, c.y, c.z, c.qx, c.qy, c.qz, c.qw], s = p[3] * q[3] + p[4] * q[4] + p[5] * q[5] + p[6] * q[6] < 0 ? -1 : 1, r = o.v ||= new Array(7); for (let i = 0; i < 7; i++) r[i] = p[i] + (q[i] * (i > 2 ? s : 1) - p[i]) * a; const l = Math.hypot(r[3], r[4], r[5], r[6]), x = r[3] / l, y = r[4] / l, z = r[5] / l, w = r[6] / l; o.q = [x, y, z, w]; const gx = c.cgx || 0, h = c.f.h; o.x = r[0] - (1 - 2 * (y * y + z * z)) * gx - 2 * (x * y - w * z) * h; o.y = r[1] - 2 * (x * y + w * z) * gx - (1 - 2 * (x * x + z * z)) * h; o.z = r[2] - 2 * (x * z - w * y) * gx - 2 * (y * z + w * x) * h; return o; }
}
