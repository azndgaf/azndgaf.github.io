// O QUE A MÃO SENTE NO VOLANTE: peso, tremor, puxão, e quando fica leve. Sai da força de lado de cada pneu da frente, do chão, da água e da carga. Sem Three, sem alocar por passo.
// carro.js cria e chama sozinho: carro.V.sai. O jogador de teclado não sente força na mão: use os números para girar o volante na tela, tremer a câmera, o controle e o som
import { CHAOS } from './f_pisos.js?v=71'; import { lim, suave, ruido } from './f_nucleo.js?v=71';
const LISO = .0021;                      // rugosidade (m) até onde o chão não desvia a roda
export class Volante {
  constructor(f){ this.f = f; this.d = 0; this.sacode = 0; this.nome = ''; this.chao = null; this.mz = 0; this.b = 0; this.ay = 0; this.jun = 0; this.pul = 0; const t = f.pneuMed.raio * .115, N = f.Nest[0];
    this.trilha = t; this.ref = 2 * N * .55 * (t + .022);          // momento nas duas rodas numa curva forte no seco, para dar escala
    this.assiste = f.direcaoAssistida === false ? .92 : .34;
    // torque: N·m na mão (+ puxa para a esquerda, contra curva à direita); peso 0 a 1; leve 0 a 1 = perto de escorregar ou boiar; treme em graus de volante, hz; banco = m/s² no assento; frente = carga nas rodas da frente (1 = vazio); puxa = um lado segura mais que o outro
    this.sai = { torque: 0, peso: 0, leve: 0, treme: 0, hz: 0, banco: 0, frente: 1, puxa: 0, boia: 0, junta: 0, piso: '', som: 'asfalto' }; }
  passo(dt, c){
    const f = this.f, s = this.sai, a = c.rodas[0], b = c.rodas[1], v = Math.abs(c.v), vv = suave(.5, 4, v); this.d += v * dt; let mz = 0, rug = 0, onda = 1, folga = 0, n = 0;
    for (let i = 0; i < 2; i++){ const r = c.rodas[i], p = c.pneus[i]; if (!r.chao) continue; n++; const q = lim(1 - p.s, 0, 1), k = Math.sqrt(Math.max(.05, r.N / f.Nest[0])); mz += r.Fy * (this.trilha * k * q * q + .022) * (1 - .8 * (r.flutua || 0)); folga += lim(p.s, 0, 1.4) / 2; }
    this.mz += (mz - this.mz) * Math.min(1, dt * 22); s.torque = this.mz / 16 / .8 * this.assiste * (1 + (f.direcaoAssistida === false ? 0 : .5 * suave(8, 30, v))) * (c.S ? c.S.pesada : 1); s.peso = lim(Math.abs(this.mz) / this.ref, 0, 1.3);
    s.frente = (a.N + b.N) / (2 * f.Nest[0]); s.boia = Math.max(a.flutua || 0, b.flutua || 0); s.leve = lim(Math.max(suave(.75, 1.15, folga), s.boia * 1.3, suave(.85, .45, s.frente)), 0, 1) * vv; const M = Math.max(200, Math.abs(a.Fx) + Math.abs(b.Fx)); s.puxa = Math.abs(a.Fx) + Math.abs(b.Fx) > 400 ? lim((b.Fx - a.Fx) / M, -1, 1) : 0;
    // chão: amplitude e ritmo do tipo que está embaixo de cada roda da frente
    const nome = a.piso || b.piso || ''; if (nome !== this.nome){ this.nome = nome; const base = nome.split('+')[0]; this.chao = CHAOS[base] || null; s.piso = nome; s.som = this.chao ? this.chao.som : /terra|areia/.test(base) ? 'terra' : base === 'grama' ? 'grama' : base === 'metal' ? 'metal' : base === 'paralelepipedo' ? 'pedra' : 'asfalto'; }
    const o = c.o && c.o.piso; if (n && o){ rug = o.rugo || 0; onda = o.onda || 1; } s.hz = v > .3 ? lim(v / onda, 1, 24) : 0; const am = Math.sqrt(rug / .001) * .16 * lim(v / 6, 0, 1.25) * (s.hz > 14 ? 14 / s.hz : 1) * (.7 + .3 * s.frente); s.treme += (am - s.treme) * Math.min(1, dt * 10);
    // a roda desvia de verdade no chão ruim: frações de grau, no ritmo do chão
    this.sacode = rug > LISO && n ? (ruido(this.d / onda, 7.3) * 1.0 + .5 * ruido(this.d / onda * 2.1, 3.1)) * Math.min(.0075, (rug - LISO) * 1.25) * lim(v / 4, 0, 1) : 0;
    // junta de placa e emenda: uma pancadinha a cada tantos metros
    const J = this.chao && this.chao.junta; s.junta = Math.max(0, s.junta - dt * 9); if (J && v > 1){ const k = Math.floor(this.d / J); if (k !== this.jun){ this.jun = k; s.junta = lim(v / 12, .2, 1); } }
    const ay = c.ay || 0; this.b += (Math.abs(ay - this.ay) - this.b) * Math.min(1, dt * 5); this.ay += (ay - this.ay) * Math.min(1, dt * 3); s.banco = this.b; return s; }
}
