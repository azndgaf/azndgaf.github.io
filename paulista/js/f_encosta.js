// ENCOSTA: o boneco caído contra o que está em volta. Objetos de soltos.js (os dois se empurram), balcão, parede, vidraça e outros corpos.
//   mundo.soltos = soltos    basta isto: Pessoa.passoMundo chama perto() e vizinhos() sozinha
// Cada objeto vira um sólido no formato que Ragdoll.passo já usa: dist(x,y,z,o) com normal, velocidade no ponto e recebe(impulso).
import { G } from './f_nucleo.js?v=71';
const k1 = (i, j) => (i + 32768) * 65536 + j + 32768;
// distância de um ponto, nos eixos do objeto, até a forma dele. Normal em N
const N = [0, 1, 0];
function daForma(f, x, y, z){
  if (f.b){ let m = 1e9; for (const b of f.b){ const ax = x - b.x, ay = y - b.y, az = z - b.z, qx = Math.abs(ax) - b.hx, qy = Math.abs(ay) - b.hy, qz = Math.abs(az) - b.hz; if (Math.max(qx, qy, qz) >= m) continue; const px = qx > 0 ? qx : 0, py = qy > 0 ? qy : 0, pz = qz > 0 ? qz : 0, l = Math.sqrt(px * px + py * py + pz * pz), sx = ax < 0 ? -1 : 1, sy = ay < 0 ? -1 : 1, sz = az < 0 ? -1 : 1;
      if (l > 1e-9){ if (l < m){ m = l; N[0] = px / l * sx; N[1] = py / l * sy; N[2] = pz / l * sz; } } else { const d = Math.max(qx, qy, qz); if (d < m){ m = d; N[0] = d === qx ? sx : 0; N[1] = d === qx ? 0 : d === qy ? sy : 0; N[2] = d === qx || d === qy ? 0 : sz; } } } return m; }
  const r = Math.sqrt(x * x + z * z), ux = r > 1e-6 ? x / r : 1, uz = r > 1e-6 ? z / r : 0, a = f.a; let R = f.R; if (y > f.y0 && y < f.y1) for (let i = 1; i < a.length; i++) if (y <= a[i][0]){ R = a[i - 1][1] + (a[i][1] - a[i - 1][1]) * (y - a[i - 1][0]) / (a[i][0] - a[i - 1][0] || 1); break; } else R = a[0][1]; if (y >= f.y1) R = a[a.length - 1][1]; else if (y <= f.y0) R = a[0][1];
  const qr = r - R, qy = y > (f.y0 + f.y1) / 2 ? y - f.y1 : f.y0 - y, sy = y > (f.y0 + f.y1) / 2 ? 1 : -1; if (qr > 0 && qy > 0){ const l = Math.hypot(qr, qy); N[0] = ux * qr / l; N[1] = sy * qy / l; N[2] = uz * qr / l; return l; } if (qr > qy){ N[0] = ux; N[1] = 0; N[2] = uz; return qr; } N[0] = 0; N[1] = sy; N[2] = 0; return qy;
}
class SolObjeto {
  constructor(S, s){ this.S = S; this.s = s; this.mu = .5; this.jx = this.jy = this.jz = this.tx = this.ty = this.tz = 0; this.objeto = s; this.comeca(1 / 120, 0); this.massa = 76; this.perto = 65535; }
  // dentro do passo do corpo o objeto anda e cede a cada microinstante (sx, sy, sz); quem o leva de verdade é Soltos.passo, com a velocidade que sobrou
  comeca(dt, vq){ this.dt = dt; this.vq = vq; this.ox = this.oy = this.oz = this.jx = this.jy = this.jz = this.J = 0; }
  anda(h){ const s = this.s; if (s.dorme || s.fixo) return; this.ox += s.vx * h; this.oy += s.vy * h; this.oz += s.vz * h; }
  dist(x, y, z, o){ const s = this.s, dx = x - s.x - this.ox, dy = y - s.y - this.oy, dz = z - s.z - this.oz; if (s.fora || dx * dx + dy * dy + dz * dz > (s.f.r + .15) ** 2) return 1; const d = daForma(s.f, s.r00 * dx + s.r10 * dy + s.r20 * dz, s.r01 * dx + s.r11 * dy + s.r21 * dz, s.r02 * dx + s.r12 * dy + s.r22 * dz); o.nx = s.r00 * N[0] + s.r01 * N[1] + s.r02 * N[2]; o.ny = s.r10 * N[0] + s.r11 * N[1] + s.r12 * N[2]; o.nz = s.r20 * N[0] + s.r21 * N[1] + s.r22 * N[2]; return d; }
  vx(x, y, z){ const s = this.s; return s.dorme || s.fixo ? 0 : s.vx + s.wy * (z - s.z) - s.wz * (y - s.y); } vy(x, y, z){ const s = this.s; return s.dorme || s.fixo ? 0 : s.vy + s.wz * (x - s.x) - s.wx * (z - s.z); } vz(x, y, z){ const s = this.s; return s.dorme || s.fixo ? 0 : s.vz + s.wx * (y - s.y) - s.wy * (x - s.x); }
  // quanto o objeto cede no ponto: lata sai da frente, gôndola segura
  iw(nx, ny, nz, x, y, z){ const s = this.s; return s.fixo || s.dorme ? 0 : s.invMassa(nx, ny, nz, x - s.x, y - s.y, z - s.z); }
  cx(){ return this.s.x; } cy(){ return this.s.y; } cz(){ return this.s.z; }
  troca(jx, jy, jz, x, y, z, h){ const s = this.s; this.jx += jx / h; this.jy += jy / h; this.jz += jz / h; this.px = x; this.py = y; this.pz = z; if (s.fixo || s.dorme) return; this.ox += jx * s.im; this.oy += jy * s.im; this.oz += jz * s.im; s.impulso(jx / h, jy / h, jz / h, x - s.x, y - s.y, z - s.z); if ((Math.abs(jx) + Math.abs(jy) + Math.abs(jz)) * s.im / h > (this.calmo ? .3 : .06)) s.quieto = 0; }
  fecha(){
    const { s, S } = this, J = Math.hypot(this.jx, this.jy, this.jz); if (s.fora || J < 1e-6) return;
    // vidraça: mesma conta de Soltos.vidroPerto, com a energia do corpo mole (dureza de gente .08)
    if (s.vidro){ const E = .5 * this.massa * this.vq * this.vq * .08; if (J > this.massa * this.vq * .06 && E > s.vidro.quebra) S.estoura(s, this.px, this.py, this.pz, -this.jx / J * this.vq, -this.jz / J * this.vq, E); return; } if (s.fixo) return;
    if (s.dorme){ if (!this.calmo && J > s.m * G * this.dt * .35) S.desperta(s); return; }    // encostado de leve, o atrito do pé do objeto segura
    if (s.t.quebra && .5 * J * J * s.im * .08 > s.t.quebra * s.forte * (1 - s.trinca)) S.quebra(s, this.vq); }
}
const o1 = {};
/** objetos que podem encostar em R neste passo entram em L. dormindo: só o que está se mexendo pode acordar o corpo */
export function perto(S, R, dt, L, dormindo = false){
  const B = R.B, c = B[0]; let r = .2, v = 0; for (const b of B){ r = Math.max(r, Math.hypot(b.x - c.x, b.y - c.y, b.z - c.z)); v = Math.max(v, Math.abs(b.vx) + Math.abs(b.vy) + Math.abs(b.vz)); } r += .16 + v * dt; const n0 = L.length;
  const usa = (s) => { if (s.fora || (dormindo && (s.fixo || s.dorme))) return; const d2 = (s.x - c.x) ** 2 + (s.y - c.y) ** 2 + (s.z - c.z) ** 2, q = r + s.f.r; if (d2 > q * q) return; const e = s.sol ||= new SolObjeto(S, s); if (e.dt0 === S.t && L.includes(e)) return; e.dt0 = S.t; e.comeca(dt, Math.hypot(B[2].vx - (s.fixo ? 0 : s.vx), B[2].vy, B[2].vz - (s.fixo ? 0 : s.vz))); e.massa = R.M.massa; e.calmo = R.quieto > .25; e.px = s.x; e.py = s.y; e.pz = s.z; e.mu = Math.sqrt(.5 * s.mat.mu); 
    // de verdade perto de alguma peça?
    let m = 0, acorda = false; for (let i = 0; i < B.length; i++){ const b = B[i], al = R.M.pecas[i].L * .5, d = e.dist(b.x, b.y, b.z, o1); if (d > al + .14 + v * dt) continue; m |= 1 << i; if (s.dorme && d < al + .03 && -(b.vx * o1.nx + b.vy * o1.ny + b.vz * o1.nz) > .6) acorda = true; } e.perto = m; if (m){ L.push(e); if (acorda && !dormindo) S.desperta(s); } };
  for (const f of S.fgrandes) usa(f); for (const s of S.grandes) usa(s); const x0 = Math.floor(c.x - r - .6), x1 = Math.floor(c.x + r + .6), z0 = Math.floor(c.z - r - .6), z1 = Math.floor(c.z + r + .6); for (let i = x0; i <= x1; i++) for (let j = z0; j <= z1; j++){ const a = S.gfixo.get(k1(i, j)), b = S.grade.get(k1(i, j)); if (a) for (const f of a) usa(f); if (b) for (const s of b) usa(s); } return L.length - n0;
}
// outro corpo: cada peça grande é uma cápsula que cede e recebe o troco
const GRANDES = [0, 1, 2, 3, 4, 7, 10, 11, 13, 14];
class SolPeca {
  constructor(R, i){ this.R = R; this.i = i; this.mu = .5; this.perto = 65535; this.jx = this.jy = this.jz = this.tx = this.ty = this.tz = 0; const p = R.M.pecas[i]; this.h = Math.max(0, p.L / 2 - p.r * .6); this.r = p.r; this.b = R.B[i]; }
  pega(){ this.ox = this.oy = this.oz = 0; const b = this.b, d = this.R.M.pecas[this.i].dir, { qx, qy, qz, qw } = b, tx = 2 * (qy * d[2] - qz * d[1]), ty = 2 * (qz * d[0] - qx * d[2]), tz = 2 * (qx * d[1] - qy * d[0]); this.ux = d[0] + qw * tx + qy * tz - qz * ty; this.uy = d[1] + qw * ty + qz * tx - qx * tz; this.uz = d[2] + qw * tz + qx * ty - qy * tx; }
  dist(x, y, z, o){ const b = this.b, dx = x - b.x - this.ox, dy = y - b.y - this.oy, dz = z - b.z - this.oz; let u = dx * this.ux + dy * this.uy + dz * this.uz; u = u > this.h ? this.h : u < -this.h ? -this.h : u; const ex = dx - this.ux * u, ey = dy - this.uy * u, ez = dz - this.uz * u, l = Math.sqrt(ex * ex + ey * ey + ez * ez) || 1e-6; o.nx = ex / l; o.ny = ey / l; o.nz = ez / l; return l - this.r; }
  vx(){ return this.b.vx; } vy(){ return this.b.vy; } vz(){ return this.b.vz; } iw(){ return this.b.im * .35; }     // a peça está presa no resto do corpo: pesa umas três vezes mais
  cx(){ return this.b.x; } cy(){ return this.b.y; } cz(){ return this.b.z; } troca(jx, jy, jz, x, y, z, h){ const b = this.b, m = b.im * .35 / h; b.vx += jx * m; b.vy += jy * m; b.vz += jz * m; const M = this.R, w = .65 / (M.M.massa * .5) / h; for (let k = 0; k < 3; k++) if (k !== this.i){ const q = M.B[k]; q.vx += jx * w; q.vy += jy * w; q.vz += jz * w; } this.ox += jx * b.im * .35; this.oy += jy * b.im * .35; this.oz += jz * b.im * .35; if (Math.abs(jx) + Math.abs(jy) + Math.abs(jz) > .5 * h) M.quieto = 0; }
  anda(h){ const b = this.b; this.ox += b.vx * h; this.oy += b.vy * h; this.oz += b.vz * h; } fecha(){ }
}
export function vizinhos(R, outros, L, dt = 1 / 120){ const a = R.B[0]; for (const Q of outros){ if (Q === R) continue; const c = Q.B[0]; if ((a.x - c.x) ** 2 + (a.y - c.y) ** 2 + (a.z - c.z) ** 2 > 4.4) continue; const P = Q._sol ||= GRANDES.map((i) => new SolPeca(Q, i)); for (const e of P){ e.pega(); let m = 0; const lim = e.h + e.r + .16; for (let i = 0; i < 16; i++){ const b = R.B[i], q = lim + R.M.pecas[i].L * .5; if ((b.x - e.b.x) ** 2 + (b.y - e.b.y) ** 2 + (b.z - e.b.z) ** 2 < q * q) m |= 1 << i; } e.perto = m; if (m) L.push(e); } } }
/** maior profundidade do corpo dentro dos objetos agora (metros): para teste */
export function fundura(S, R){ let m = 0; const o = {}; const L = []; perto(S, R, 1 / 120, L); for (const e of L) R.B.forEach((b, i) => { for (const s of R.M.pecas[i].esf){ const tx = 2 * (b.qy * s[2] - b.qz * s[1]), ty = 2 * (b.qz * s[0] - b.qx * s[2]), tz = 2 * (b.qx * s[1] - b.qy * s[0]); m = Math.max(m, s[3] - e.dist(b.x + s[0] + b.qw * tx + b.qy * tz - b.qz * ty, b.y + s[1] + b.qw * ty + b.qz * tx - b.qx * tz, b.z + s[2] + b.qw * tz + b.qx * ty - b.qy * tx, o)); } }); return m; }
// quem cambaleia em pé também enxerga o móvel: devagar, apoia as mãos e para; depressa, cai contra ele já fora da peça
const o2 = {}, L2 = [];
export function barra(p, S, dt){
  const v = Math.hypot(p.vx, p.vz); if (v < .05 || p.crianca) return; const k = p.altura / 1.75, r = .24 + .34 * Math.min(1, p.braco || 0), X = p.x + p.vx * dt * 2, Z = p.z + p.vz * dt * 2; let m = r, nx = 0, nz = 0, alvo = null;
  const olha = (s) => { if (s.fora || (!s.fixo && s.m < 6) || (s.x - X) ** 2 + (s.z - Z) ** 2 > (s.f.r + r + .1) ** 2) return; const e = s.sol ||= new SolObjeto(S, s); e.ox = e.oy = e.oz = 0; for (const h of [.45, .9, 1.3]){ const d = e.dist(X, p.y + h * k, Z, o2); if (d < m && Math.abs(o2.ny) < .7){ m = d; const l = Math.hypot(o2.nx, o2.nz) || 1; nx = o2.nx / l; nz = o2.nz / l; alvo = s; } } };
  for (const f of S.fgrandes) olha(f); for (const s of S.grandes) olha(s); for (let i = Math.floor(X - 1); i <= Math.floor(X + 1); i++) for (let j = Math.floor(Z - 1); j <= Math.floor(Z + 1); j++){ const a = S.gfixo.get(k1(i, j)), b = S.grade.get(k1(i, j)); if (a) for (const f of a) olha(f); if (b) for (const s of b) olha(s); }
  if (!alvo) return; const vn = -(p.vx * nx + p.vz * nz); if (vn <= .02) return;
  if (vn > 1.3) return p.cai('bateu num móvel'); p.vx += nx * vn; p.vz += nz * vn; p.apoia = 1; if (!alvo.fixo) S.empurra(alvo, -nx * vn * p.massa * .3, 0, -nz * vn * p.massa * .3, X, p.y + 1, Z);
}
// ---------- LEVANTAR DEBAIXO DE MÓVEL. Antes de ficar em pé o corpo confere se há lugar. O que é leve, empurra; o que é pesado, preso no chão ou carro, sai de baixo rastejando.
const oL = {}, ALTOS = [.38, .72, 1.05, 1.38, 1.62], LEVE = 1.6, PESADO = 62;
function candidatos(S, x, z, r, L){ L.length = 0; if (!S) return L; const usa = (s) => { if (s.fora || (!s.fixo && s.m < LEVE) || s.vidro && s.fora || (s.x - x) ** 2 + (s.z - z) ** 2 > (s.f.r + r) ** 2 || L.includes(s)) return; L.push(s); }; for (const f of S.fgrandes) usa(f); for (const s of S.grandes) usa(s); for (let i = Math.floor(x - r - .6); i <= Math.floor(x + r + .6); i++) for (let j = Math.floor(z - r - .6); j <= Math.floor(z + r + .6); j++){ const a = S.gfixo.get(k1(i, j)), b = S.grade.get(k1(i, j)); if (a) for (const f of a) usa(f); if (b) for (const s of b) usa(s); } return L; }
// alguém em pé em (x, z) encosta em quê? Devolve o objeto que mais atrapalha, ou 'carro', ou null
function atrapalha(p, x, z, L, carros, foraDaConta){
  const k = p.altura / 1.75, y0 = p.chaoY || 0; let pior = 0, quem = null; for (const s of L){ if (s.fora || s === foraDaConta) continue; const e = s.sol ||= new SolObjeto(p.mundo.soltos, s); e.ox = e.oy = e.oz = 0; for (const h of ALTOS){ const d = .21 - e.dist(x, y0 + h * k, z, oL); if (d > pior){ pior = d; quem = s; } } }
  for (const c of carros){ const dx = x - c.x, dz = z - c.z, l = Math.hypot(c.r00, c.r20) || 1, u = Math.abs((dx * c.r00 + dz * c.r20) / l + (c.cgx || 0) - (c.f.ed - c.f.et) / 2), w = Math.abs((-dx * c.r20 + dz * c.r00) / l); if (u < c.f.len / 2 + .2 && w < c.f.larg / 2 + .2) return 'carro'; } return quem;
}
// objeto apoiado em cima de tronco ou perna: também prende
function emCima(p, L){ const R = p.rag; for (const s of L){ if (s.fora || s.fixo || s.m < 5) continue; const e = s.sol ||= new SolObjeto(p.mundo.soltos, s); e.ox = e.oy = e.oz = 0; for (const i of [0, 1, 2, 10, 11, 13, 14]){ const b = R.B[i]; if (e.dist(b.x, b.y + R.M.pecas[i].r + .09, b.z, oL) < .03) return s; } } return null; }
// dá para rastejar em linha reta até lá? Olha rente ao chão
function passa(p, b, sx, sz, d, L){ const y = (p.chaoY || 0) + .24; for (let u = .3; u < d; u += .15) for (const s of L){ if (s.fora || !s.fixo && s.m < 25) continue; const e = s.sol ||= new SolObjeto(p.mundo.soltos, s); e.ox = e.oy = e.oz = 0; if (e.dist(b.x + sx * u, y, b.z + sz * u, oL) < .13 && e.dist(b.x, y, b.z, oL) > .05) return false; } return true; }
/** true quando há lugar para ficar em pé. Chame a cada passo enquanto a pessoa quer levantar */
export function temLugar(p, dt){
  const M = p.mundo, R = p.rag, b = R.B[0]; if (!M || (!M.soltos && !M.carros.length)) return true; const E = p.sai ||= { t: 0, olha: 0, dir: null, preso: null, x: b.x, z: b.z, pe: [], L: [], fuga: null }; E.t += dt; p.chaoY = p.chaoY || 0;
  if ((E.olha -= dt) <= 0){ E.olha = .1; candidatos(M.soltos, b.x, b.z, 1.1, E.L); const ca = M.carros.filter((c) => (c.x - b.x) ** 2 + (c.z - b.z) ** 2 < 36), q = atrapalha(p, b.x, b.z, E.L, ca) || emCima(p, E.L), embaixo = q && q !== 'carro' && b.y > p.chaoY + .32 && q.y < b.y; /* deitado em cima dele: não empurra, desce */ if (!q){ if (E.avisou) p.eventos.push({ tipo: 'livre', x: b.x, z: b.z, demorou: E.t }); p.sai = null; return true; }
    if (!E.avisou){ E.avisou = true; p.eventos.push({ tipo: 'preso', em: q === 'carro' ? 'carro' : q.fixo ? 'fixo' : q.tipo || 'objeto', x: b.x, z: b.z }); }
    E.quem = q; if (q !== E.preso){ E.preso = q; E.tq = 0; } E.tq += .1; const leve = q !== 'carro' && !q.fixo && q.m < PESADO && E.tq < 2.6 && !embaixo; E.empurra = leve ? q : null;
    if (leve) E.fuga = null; else if (!E.fuga || E.tf > 1.6 && Math.hypot(b.x - E.fx, b.z - E.fz) < .12 || E.tf > 6){ // escolhe por onde sair: o lugar livre mais perto, com preferência para o lado da cabeça, e nunca de novo o rumo que travou
      if (E.fuga) (E.ruins ||= []).push(E.fuga.a); let m = 1e9; E.fuga = null; const longe = candidatos(M.soltos, b.x, b.z, 3.6, E.pe), t = R.B[2], ux = t.x - b.x, uz = t.z - b.z, ul = Math.hypot(ux, uz) || 1; for (let i = 0; i < 24; i++){ const a = i / 24 * 6.283, sx = Math.sin(a), sz = Math.cos(a); if (E.ruins && E.ruins.some((r) => Math.cos(r - a) > .85)) continue; for (let d = .3; d < 3.5; d += .2){ if (atrapalha(p, b.x + sx * d, b.z + sz * d, longe, ca)) continue; if (M.soltos && !passa(p, b, sx, sz, d, longe)) break; const c = d + .5 * (1 - (sx * ux + sz * uz) / ul) * .5; if (c < m){ m = c; E.fuga = { a, x: sx, z: sz, d: d + .1 }; } break; } } if (!E.fuga && E.ruins) E.ruins = null; E.tf = 0; E.fx = b.x; E.fz = b.z; } }
  if (E.fuga) E.tf += dt; const F = p.forca * (1 - .5 * Math.max(p.lesao.braco, p.lesao.tronco * .6));
  if (E.empurra && !E.empurra.fora){ // braços e pernas: até 260 N para cima e para longe do corpo, no ponto do objeto mais perto do peito
    const s = E.empurra, t = R.B[1]; let dx = s.x - b.x, dz = s.z - b.z; const l = Math.hypot(dx, dz); if (E.lado === undefined || l > .25){ E.lado = l > .08 ? Math.atan2(dx, dz) : p.rumo + 1.57; } dx = Math.sin(E.lado); dz = Math.cos(E.lado); const q = lim(1 - (s.vx * dx + s.vz * dz) / .9, 0, 1), N1 = 260 * F * q, sob = s.y > t.y ? .75 : .25, px = s.x + lim(t.x - s.x, -.25, .25), pz = s.z + lim(t.z - s.z, -.25, .25); M.soltos.empurra(s, dx * N1 * .8 * dt, N1 * sob * dt, dz * N1 * .8 * dt, px, Math.min(s.y, t.y + .15), pz); }
  return false;
}
const lim = (x, a, b) => x < a ? a : x > b ? b : x;
// rastejar: cotovelo e joelho empurram o corpo rente ao chão, até .55 m/s. A força entra no corpo todo (ESTIMADO); o desenho dos braços e pernas é do músculo do boneco
export function rasteja(p, dt, alvo){
  const E = p.sai, R = p.rag; if (!E) return; const F = p.forca * (1 - .6 * Math.max(p.lesao.perna, p.lesao.tronco * .7)); R.tonus = .55 * F; R.rapidez = 2.4; R.quieto = Math.min(R.quieto, .3); const w = Math.sin(E.t * 4.2), P = p.M.pecas; for (const [i, s] of [[4, 1], [7, -1]]){ R.alvo[i] = alvo(P[i], 78 + 34 * w * s, -12); R.alvo[i + 1] = alvo(P[i + 1], 62 - 38 * w * s); R.forca[i] = R.forca[i + 1] = 1; } for (const [i, s] of [[10, -1], [13, 1]]){ R.alvo[i] = alvo(P[i], 34 + 30 * w * s, 16); R.alvo[i + 1] = alvo(P[i + 1], -48 - 30 * w * s); R.forca[i] = R.forca[i + 1] = .5; }
  if (!E.fuga) return; const v = .55 * F * (.7 + .3 * Math.abs(w)), a = 13 * dt; for (const b of R.B){ b.vx += lim(E.fuga.x * v - b.vx, -a, a); b.vz += lim(E.fuga.z * v - b.vz, -a, a); }
}
