// O chão que a roda e o pé sentem: altura, tipo de piso, água, guia com quina. Sem malha: lajes, zonas e poças em grade.
import { ruido, lim } from './f_nucleo.js?v=63';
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
const CEL = 8, chave = (i, j) => (i + 32768) * 65536 + (j + 32768);
export class Terreno {
  // altura(x, z): relevo de fundo em metros (opcional); molhado de 0 a 1; agua: lâmina em mm fora das poças
  constructor({ altura = null, piso = 'asfalto', molhado = 0, agua = null } = {}){ this.altura = altura; this.piso = piso; this.molhado = molhado; this.lamina = agua; this.cel = new Map(); this.tem = false; }
  _poe(o, x0, x1, z0, z1){ this.tem = true; const f = .6; for (let i = Math.floor((x0 - f) / CEL); i <= Math.floor((x1 + f) / CEL); i++) for (let j = Math.floor((z0 - f) / CEL); j <= Math.floor((z1 + f) / CEL); j++){ const k = chave(i, j); let c = this.cel.get(k); if (!c) this.cel.set(k, c = { lajes: [], zonas: [], pocas: [] }); c[o.lista].push(o); } return o; }
  // calçada ou canteiro: guia de altura h com a quina de cima chanfrada (5 cm a 45 graus). rampa > 0 faz lombada ou rebaixo: chanfro desse comprimento
  laje(x0, x1, z0, z1, h = .15, { piso = 'calcada', rampa = 0 } = {}){ const c = rampa || Math.min(.05, h * .4); return this._poe({ lista: 'lajes', x0, x1, z0, z1, h, c, dq: rampa ? h : c, piso }, x0, x1, z0, z1); }
  zona(x0, x1, z0, z1, piso){ return this._poe({ lista: 'zonas', x0, x1, z0, z1, piso }, x0, x1, z0, z1); }
  poca(x, z, r, mm){ return this._poe({ lista: 'pocas', x, z, r, mm }, x - r, x + r, z - r, z + r); }
  celula(x, z){ return this.tem ? this.cel.get(chave(Math.floor(x / CEL), Math.floor(z / CEL))) : undefined; }
  _h(l, x, z){ const d = Math.min(x - l.x0, l.x1 - x, z - l.z0, l.z1 - z); return d < 0 ? null : d >= l.c ? l.h : l.h - l.dq + l.dq * d / l.c; }
  // altura, normal, piso e água num ponto
  em(x, z, o = {}){
    const b = this.altura ? this.altura(x, z) : 0; let y = b, nome = this.piso, agua = this.lamina ?? this.molhado * .6; o.nx = 0; o.ny = 1; o.nz = 0;
    if (this.altura){ const e = .25, gx = (this.altura(x + e, z) - this.altura(x - e, z)) / (2 * e), gz = (this.altura(x, z + e) - this.altura(x, z - e)) / (2 * e), l = 1 / Math.sqrt(1 + gx * gx + gz * gz); o.nx = -gx * l; o.ny = l; o.nz = -gz * l; }
    const c = this.celula(x, z);
    if (c){ for (const q of c.zonas) if (x >= q.x0 && x <= q.x1 && z >= q.z0 && z <= q.z1) nome = q.piso; for (const l of c.lajes){ const h = this._h(l, x, z); if (h !== null && b + h > y){ y = b + h; nome = l.piso; } }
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
      for (let k = 0; k < 4; k++){ const s = k === 0 ? a : k === 1 ? Math.min(a + l.c, e) : k === 2 ? Math.max(e - l.c, a) : e; if (Math.abs(s) >= R * .999) continue; const h = this._h(l, x + dx * s * .99999, z + dz * s * .99999); if (h === null) continue; const n = b + h + Math.sqrt(R * R - s * s); if (n > o.precisa){ o.precisa = n; o.s = s; } }
    }
    return o;
  }
  // parede de guia ao lado da roda: devolve a altura do degrau no ponto
  degrau(x, z, y){ const c = this.celula(x, z); if (!c || !c.lajes.length) return 0; let m = 0; const b = this.altura ? this.altura(x, z) : 0; for (const l of c.lajes) if (x >= l.x0 && x <= l.x1 && z >= l.z0 && z <= l.z1 && l.c < .1) m = Math.max(m, b + l.h - y); return m; }
}
