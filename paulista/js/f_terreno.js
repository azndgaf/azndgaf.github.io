// O chão que a roda e o pé sentem: altura, tipo de piso, água, guia com quina. Sem malha: lajes, zonas e poças em grade.
import { ruido, lim } from './f_nucleo.js?v=72'; import { PNEU, TABELAS } from './f_pisos.js?v=72';
// PISOS. pico e desliza = coeficientes de atrito de referência com pneu de classe 1,0; kx e ky = escorregamento e deriva (tangente) no pico;
// rola = resistência de rolagem; rugo = altura da irregularidade (m) e onda (m); vel = quanto a aderência cai por m/s. Fontes e o que é estimativa: RELATORIO.md
export const PISOS = {
  asfalto:        { seco: { pico: 1.00, desl: .80, kx: .11, ky: .14 }, molhado: { pico: .70, desl: .50, kx: .09, ky: .13, vel: .006 }, rola: .013, rugo: .0008, onda: 1.6 },
  concreto:       { seco: { pico: .98, desl: .79, kx: .11, ky: .14 }, molhado: { pico: .72, desl: .55, kx: .09, ky: .13, vel: .005 }, rola: .013, rugo: .001, onda: 1.2 },
  faixa:          { seco: { pico: .85, desl: .68, kx: .10, ky: .13 }, molhado: { pico: .45, desl: .30, kx: .07, ky: .10, vel: .006 }, rola: .013, rugo: .001, onda: 1.6 },
  paralelepipedo: { seco: { pico: .75, desl: .62, kx: .14, ky: .17 }, molhado: { pico: .50, desl: .34, kx: .10, ky: .14, vel: .005 }, rola: .017, rugo: .007, onda: .42 },
  calcada:        { seco: { pico: .82, desl: .68, kx: .11, ky: .14 }, molhado: { pico: .48, desl: .34, kx: .08, ky: .12, vel: .005 }, rola: .015, rugo: .003, onda: .8 },
  terra:          { seco: { pico: .68, desl: .64, kx: .20, ky: .22 }, molhado: { pico: .50, desl: .42, kx: .18, ky: .22 }, rola: .05, rugo: .009, onda: .9 },
  areia:          { seco: { pico: .48, desl: .46, kx: .35, ky: .35 }, molhado: { pico: .52, desl: .50, kx: .30, ky: .30 }, rola: .22, rugo: .008, onda: .7, atola: 1 },
  grama:          { seco: { pico: .55, desl: .45, kx: .15, ky: .18 }, molhado: { pico: .32, desl: .24, kx: .12, ky: .15 }, rola: .07, rugo: .008, onda: 1 },
  metal:          { seco: { pico: .65, desl: .50, kx: .09, ky: .12 }, molhado: { pico: .28, desl: .18, kx: .06, ky: .09 }, rola: .013, rugo: .002, onda: 1 },
};
for (const n in PNEU) PISOS[n] ??= PNEU[n]; TABELAS.pneu.push(PISOS);                   // os chãos da cidade (pisos.js)
// quanto o rebaixo desce neste ponto, de 0 a 1. Mesma forma do chão da Obra (campo/obra/js/rua.js)
const ss = (a, b, x) => { const t = x < a ? 0 : x > b ? 1 : (x - a) / (b - a); return t * t * (3 - 2 * t); };
function desce(r, x, z){ const dx = x - r.x, dz = z - r.z, u = Math.abs(dx * r.tx + dz * r.tz), w = dx * r.nx + dz * r.nz; if (u > r.l / 2 + 1.25 || w > r.f || w < -1) return 0; return (1 - ss(r.l / 2, r.l / 2 + 1.25, u)) * (1 - ss(.15, r.f, w)); }
const CEL = 8, chave = (i, j) => (i + 32768) * 65536 + (j + 32768);
export class Terreno {
  // altura(x, z): relevo de fundo em metros (opcional); molhado de 0 a 1; agua: lâmina em mm fora das poças
  constructor({ altura = null, piso = 'asfalto', molhado = 0, agua = null } = {}){ this.altura = altura; this.piso = piso; this.molhado = molhado; this.lamina = agua; this.pisoDe = null; this.cel = new Map(); this.tem = false; }
  _poe(o, x0, x1, z0, z1){ this.tem = true; const f = .6; for (let i = Math.floor((x0 - f) / CEL); i <= Math.floor((x1 + f) / CEL); i++) for (let j = Math.floor((z0 - f) / CEL); j <= Math.floor((z1 + f) / CEL); j++){ const k = chave(i, j); let c = this.cel.get(k); if (!c) this.cel.set(k, c = { lajes: [], zonas: [], pocas: [], rebaixos: [], cantos: [] }); c[o.lista].push(o); } return o; }
  // calçada ou canteiro: guia de altura h com a quina de cima chanfrada (5 cm a 45 graus). rampa > 0 faz lombada ou rebaixo: chanfro desse comprimento
  laje(x0, x1, z0, z1, h = .15, { piso = 'calcada', rampa = 0 } = {}){ const c = rampa || Math.min(.05, h * .4); return this._poe({ lista: 'lajes', x0, x1, z0, z1, h, c, dq: rampa ? h : c, piso }, x0, x1, z0, z1); }
  // rebaixo de guia (rampa de pedestre, entrada de garagem): centro na linha da guia, (tx, tz) ao longo dela, (nx, nz) para dentro da calçada, l de largura e f de fundo
  rebaixo(x, z, tx, tz, nx, nz, l = 1.8, f = 1.5, h = .012){ const r = l / 2 + 1.3 + f; return this._poe({ lista: 'rebaixos', x, z, tx, tz, nx, nz, l, f, h }, x - r, x + r, z - r, z + r); }
  // esquina arredondada de uma laje: (x, z) é o bico, (sx, sz) aponta para dentro da calçada, r é o raio
  canto(x, z, sx, sz, r = 4.2){ return this._poe({ lista: 'cantos', x, z, sx, sz, r }, Math.min(x, x + sx * r), Math.max(x, x + sx * r), Math.min(z, z + sz * r), Math.max(z, z + sz * r)); }
  zona(x0, x1, z0, z1, piso){ return this._poe({ lista: 'zonas', x0, x1, z0, z1, piso }, x0, x1, z0, z1); }
  poca(x, z, r, mm){ return this._poe({ lista: 'pocas', x, z, r, mm }, x - r, x + r, z - r, z + r); }
  celula(x, z){ return this.tem ? this.cel.get(chave(Math.floor(x / CEL), Math.floor(z / CEL))) : undefined; }
_h(l, x, z){
    let d = Math.min(x - l.x0, l.x1 - x, z - l.z0, l.z1 - z); if (d < 0) return null; const c = this.celula(x, z); if (c && c.cantos.length) for (const k of c.cantos){ const u = (x - k.x) * k.sx, w = (z - k.z) * k.sz; if (u >= 0 && w >= 0 && u < k.r && w < k.r){ d = Math.min(d, k.r - Math.hypot(k.r - u, k.r - w)); if (d < 0) return null; } }
    let h = d >= l.c ? l.h : l.h - l.dq + l.dq * d / l.c; if (c && c.rebaixos.length) for (const r of c.rebaixos){ const q = desce(r, x, z); if (q > 0) h = Math.min(h, h + (r.h - h) * q); } return h; }
  // altura, normal, piso e água num ponto
  em(x, z, o = {}){
    const b = this.altura ? this.altura(x, z) : 0; let y = b, nome = this.piso, agua = this.lamina ?? this.molhado * .6; o.nx = 0; o.ny = 1; o.nz = 0;
    if (this.altura){ const e = .25, gx = (this.altura(x + e, z) - this.altura(x - e, z)) / (2 * e), gz = (this.altura(x, z + e) - this.altura(x, z - e)) / (2 * e), l = 1 / Math.sqrt(1 + gx * gx + gz * gz); o.nx = -gx * l; o.ny = l; o.nz = -gz * l; }
    const c = this.celula(x, z);
    if (this.pisoDe) nome = this.pisoDe(x, z, nome) || nome;      // quem sabe o chão de cada ponto (Materiais, Obra) responde aqui, com um nome de PISOS
    if (c){ for (const q of c.zonas) if (x >= q.x0 && x <= q.x1 && z >= q.z0 && z <= q.z1) nome = q.piso; for (const l of c.lajes){ const h = this._h(l, x, z); if (h !== null && b + h > y){ y = b + h; nome = this.pisoDe && l.piso === 'calcada' && this.pisoDe(x, z, 'calcada') || l.piso; if (c.rebaixos.length){ const e = .06, a0 = this._h(l, x - e, z), a1 = this._h(l, x + e, z), b0 = this._h(l, x, z - e), b1 = this._h(l, x, z + e); if (a0 !== null && a1 !== null && b0 !== null && b1 !== null){ const gx = (a1 - a0) / (2 * e), gz = (b1 - b0) / (2 * e); if (gx * gx + gz * gz < .25){ const q = 1 / Math.sqrt(1 + gx * gx + gz * gz); o.nx = -gx * q; o.ny = q; o.nz = -gz * q; } } } } }
      for (const p of c.pocas){ const d = Math.hypot(x - p.x, z - p.z); if (d < p.r) agua = Math.max(agua, p.mm * (1 - (d / p.r) ** 4)); } }
    o.y = y; o.piso = PISOS[nome]; o.nome = nome; o.agua = agua; return o;
  }
  irregular(p, x, z){ return p.rugo ? p.rugo * (.7 * ruido(x / p.onda, z / p.onda) + .3 * ruido(x / (p.onda * 2.7) + 31, z / (p.onda * 2.7))) : 0; }
  // roda (disco de raio R, andando na direção d) sobre o perfil: altura que o cubo precisa ter e a direção da força. Testa as quinas exatas da guia, então a roda sobe rolando, sem degrau.
  roda(x, z, dx, dz, R, o){
    this.em(x, z, o); o.precisa = o.y + this.irregular(o.piso, x, z) + R; o.s = 0; const c = this.celula(x, z); if (!c || !c.lajes.length) return o; const b = this.altura ? this.altura(x, z) : 0;
    for (const l of c.lajes){
      let a = -R, e = R; if (Math.abs(dx) > 1e-6){ const p = (l.x0 - x) / dx, q = (l.x1 - x) / dx; a = Math.max(a, Math.min(p, q)); e = Math.min(e, Math.max(p, q)); } else if (x < l.x0 || x > l.x1) continue;
      if (Math.abs(dz) > 1e-6){ const p = (l.z0 - z) / dz, q = (l.z1 - z) / dz; a = Math.max(a, Math.min(p, q)); e = Math.min(e, Math.max(p, q)); } else if (z < l.z0 || z > l.z1) continue; if (a >= e) continue;
      if (c.cantos.length) for (const q of c.cantos){ // a roda também sobe rolando na guia curva: quina exata onde o rumo dela cruza o arco
        const ox = x - q.x - q.sx * q.r, oz = z - q.z - q.sz * q.r, B = ox * dx + oz * dz, D = B * B - (ox * ox + oz * oz - q.r * q.r); if (D <= 0) continue; const w = Math.sqrt(D); for (const s0 of [-B - w, -B + w]) for (const f of [0, .7, 1.5]){ const s = s0 + (s0 < -B ? f : -f) * l.c; if (Math.abs(s) >= R * .999 || s < a || s > e) continue; const h = this._h(l, x + dx * s * .99999, z + dz * s * .99999); if (h === null) continue; const n = b + h + Math.sqrt(R * R - s * s); if (n > o.precisa){ o.precisa = n; o.s = s; } } }
      for (let k = 0; k < 4; k++){ const s = k === 0 ? a : k === 1 ? Math.min(a + l.c, e) : k === 2 ? Math.max(e - l.c, a) : e; if (Math.abs(s) >= R * .999) continue; const h = this._h(l, x + dx * s * .99999, z + dz * s * .99999); if (h === null) continue; const n = b + h + Math.sqrt(R * R - s * s); if (n > o.precisa){ o.precisa = n; o.s = s; } }
    }
    return o;
  }
  // parede de guia ao lado da roda: devolve a altura do degrau no ponto
  degrau(x, z, y){ const c = this.celula(x, z); if (!c || !c.lajes.length) return 0; let m = 0; const b = this.altura ? this.altura(x, z) : 0; for (const l of c.lajes) if (x >= l.x0 && x <= l.x1 && z >= l.z0 && z <= l.z1 && l.c < .1){ const h = this._h(l, x, z); if (h !== null) m = Math.max(m, b + (h < l.h - l.c ? h : l.h) - y); } return m; }
}
