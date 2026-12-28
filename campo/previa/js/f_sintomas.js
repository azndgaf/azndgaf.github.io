// SINTOMAS: o que o motorista sente de cada peça quebrada. A REGRA é do Dano (mecanica.js: est e efeito); aqui só o efeito físico, por passo.
// carro.js chama sozinho: this.dano = efeito do Dano. Campos que ele já manda: torque, freio[4], aderencia[4], puxa, arrasto[4], altura[4], esterco, marchas, apagado, eletrica.
// Com efeito.est = mecanica.est entram também: roda torta (toe, cambagem, susp, roda), cilindro morto (motor), câmbio que arranha (cambio), folga da direção (folga), bateria.
// Campos que o Dano pode mandar para mandar em tudo, em vez de eu deduzir: cilindrosMortos, marchasRuins [n], discoTorto[4], direcaoPesada 0..1, travada[4]
import { lim, suave, GRAU } from './f_nucleo.js?v=66';
const U4 = [1, 1, 1, 1], Z4 = [0, 0, 0, 0];
export class Sintomas {
  constructor(f, semente = 1){ this.f = f; this.cil = f.cilindros || 4; this.semente = semente; this.fase = 0; this.pulso = 1; this.folgaD = 0; this.vac = 1; this.freava = false; this.tr = 0;
    this.ruins = new Set(); this.torto = new Float64Array(4); this.aro = new Float64Array(4); this.mola = new Float64Array(4).fill(1); this.amort = new Float64Array(4).fill(1); this.disco = new Float64Array(4); this.arrasto = new Float64Array(4); this.max = 99; this.troca = 1; this.pesada = 1; this.pedal = 1; this.dirF = 0; this.mortos = 0;
    // para volante, banco, som e rosto: tremor do volante (graus) e do carro (m/s²), com a frequência de cada um; volante torto (graus na roda) andando reto
    this.sai = { volante: 0, tremeVolante: 0, hzVolante: 0, treme: 0, hz: 0, folga: 0, pesada: 0, pedalDuro: 0, cilindros: 0, freioPuxa: 0 }; }
  // uma vez por passo do jogo (1/120 s)
  passo(dt, c){
    const d = c.dano, E = d.est, f = this.f, v = Math.abs(c.v), s = this.sai, saude = E ? E.motor : 1; let treme = 0, tv = 0, hzv = 0;
    // motor: o Dano diz quanta força sobra; aqui o cilindro morto vira soluço no ritmo do giro (cada cilindro acende a cada duas voltas)
    const el = f.motor.eletrico, m = this.mortos = el ? 0 : d.cilindrosMortos ?? (saude > .62 ? 0 : saude > .4 ? (saude < .5 ? 1 : 0) : saude > .2 ? 1 : Math.min(2, this.cil - 1)); const hz = c.rpm / 120; this.fase = (this.fase + hz * dt) % 1; const amp = lim(1.5 * m / this.cil, 0, .9), larg = 1 / this.cil;
    this.pulso = m && !d.apagado ? (hz * dt > .5 ? 1 : this.fase < larg * m ? 1 - amp : 1 + amp * larg * m / (1 - larg * m)) : 1; if (m){ treme += (.25 + .9 * m / this.cil) * (.4 + .6 * c.gas) * (hz < 14 ? 1.3 : 1); }
    // câmbio: marcha que não existe mais, marcha que arranha e troca lenta
    this.max = el ? 99 : d.marchas ?? 99; const cb = E && !el ? E.cambio : 1; this.troca = 1 + 3.2 * suave(.85, .25, cb); if (d.marchasRuins){ this.ruins.clear(); for (const q of d.marchasRuins) this.ruins.add(q); } else if (f.cvt) this.ruins.clear(); else if (cb < .7 && !this.ruins.size) this.ruins.add(2 + (this.semente * 7) % Math.max(1, Math.min(3, f.marchas.length - 1)) | 0); else if (cb >= .7) this.ruins.clear(); if (!f.cvt && cb < .4 && f.marchas.length > 3 && this.ruins.size < 2 && !d.marchasRuins) this.ruins.add(this.ruins.has(2) ? 4 : 2);
    // direção: folga (o volante anda e a roda não), peso sem ajuda, e o que puxa
    const fg = E ? E.folga : lim((1 - (d.esterco ?? 1)) / .6, 0, 1); this.folgaD = fg * .16; const semAjuda = d.direcaoPesada ?? ((d.apagado || (d.eletrica ?? 1) < .5) ? 1 : 0); this.pesada = 1 + (f.direcaoAssistida === false ? .1 : 1.6) * semAjuda * suave(16, 3, v); s.folga = this.folgaD; s.pesada = this.pesada - 1;
    const q = this.dirF; this.dirF = c.dir > q + this.folgaD ? c.dir - this.folgaD : c.dir < q - this.folgaD ? c.dir + this.folgaD : q; if (Math.abs(c.dir) < 1e-4 && fg < .02) this.dirF = 0;
    // freio: sem motor não há vácuo. O reservatório dá para umas três pisadas
    if (d.apagado){ const pisa = c.freio > .15; if (pisa && !this.freava) this.vac = Math.max(0, this.vac - .36); this.freava = pisa; } else { this.vac = Math.min(1, this.vac + dt * .6); this.freava = c.freio > .15; } const falta = Math.min(...(d.freio || U4)), vaza = falta < .1 ? .30 : 0; this.pedal = (.42 + .58 * this.vac) * (1 - vaza); s.pedalDuro = 1 - this.vac; s.freioPuxa = lim(((d.freio || U4)[1] - (d.freio || U4)[0]), -1, 1);
    // rodas: alinhamento, aro torto, mola e amortecedor quebrados
    const toe = E ? E.toe : Z4, cam = E ? E.cambagem : Z4, su = E ? E.susp : U4, ro = E ? E.roda : U4, media = (toe[0] + toe[1]) / 2, alt = d.altura || Z4, arr = d.arrasto || Z4;
    for (let i = 0; i < 4; i++){ const e = i >> 1; this.torto[i] = lim((e ? toe[i] * .34 : (toe[i] - media) * .30), -9, 9) * GRAU; const torta = ro[i] === 0 ? 0 : lim(Math.abs(cam[i]) * .00042 + Math.max(0, .85 - su[i]) * .0045 + Math.abs(toe[i]) * .00012, 0, .011); this.aro[i] = torta; this.mola[i] = lim(-alt[i] * f.k[e] / f.Nmola[e], 0, .8); this.amort[i] = .22 + .78 * suave(.15, .9, su[i]); this.disco[i] = d.discoTorto ? d.discoTorto[i] : (d.freio || U4)[i] > .1 ? (1 - (d.freio || U4)[i]) * .5 : 0; this.arrasto[i] = arr[i] * (ro[i] === 0 ? 1.1 : .55); c.rodas[i].travada = !!(d.travada && d.travada[i]);
      const h = v / (2 * Math.PI * f.R); if (torta > .0005 && h > .5){ const a = torta * 420 * suave(1, 9, h) * (h > 9 && h < 15 ? 1.6 : 1); treme += a * (e ? .5 : .3); if (!e){ tv += a * 1.3; hzv = h; } } if (this.disco[i] > .05 && c.pressao > .1 && h > .5){ treme += this.disco[i] * c.pressao * 1.4; if (!e){ tv += this.disco[i] * c.pressao * 2.2; hzv = h; } } }
    s.volante = d.puxa || 0; s.tremeVolante = lim(tv, 0, 9); s.hzVolante = hzv; s.treme = lim(treme, 0, 5); s.hz = m ? hz * Math.max(1, m) : hzv; s.cilindros = m; return s; }
}
