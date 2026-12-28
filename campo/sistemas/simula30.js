// Trinta dias de vida de três perfis, com os mesmos preços e as mesmas regras do jogo. Serve para achar caminho que torna os outros inúteis.
import { criaSorte, lim } from './base.js';
import { criaConta, criaBar, trabalha, bolso, cent } from './dinheiro.js';
import { pessoa } from './rotina.js';
import { CONSEQUENCIA } from './policia.js';
import { DESMANCHES, valor, comFipe } from './roubo.js';

// chance de ser preso por ação. O painel mediu 1 prisão a cada 4 crimes de um jogador que comete de tudo e foge mal; aqui, por tipo. ESTIMADO
export const RISCO = { bolso: .03, loja: .06, carro: .14 };
export const ADVOGADO = 1800;                      // ESTIMADO, sem fonte
const vida = (P, bairro, semana) => { const L = { id: 'dia', bairro }; let v = P.preco('chapa_e_cafe', L) + P.preco('prato_feito', L) + P.preco('combo_lanche', L) * .5 + P.preco('pao_de_queijo', L) * .5; if (semana === 0) v += P.preco('desodorante', L) + P.preco('creme_dental', L) + P.preco('papel_higienico', L); return v; };
export function mes(perfil, { precos: P, catalogo, semente = 1, dias = 30 }){
  const r = criaSorte(semente * 31 + perfil.length), c = criaConta({ vivo: 60, conta: 400, limite: 800 }), linha = [], est = { horas: 0, prisoes: 0, servicos: 0, ganho: 0 }; let detido = 0, quente = 0; c.deve('aluguel', P.preco('kitnet_mes', { bairro: 'centro' }), { em: 10, repete: 30 });
  const bar = perfil === 'bar' ? criaBar({ precos: P, sorte: r }) : null; let sem = semente * 1000;
  for (let d = 1; d <= dias; d++){ const s = d % 7, chuva = r() < .3 ? .7 : 0; if (detido >= 24){ detido -= 24; c.passaDia(); linha.push(c.total); continue; } const livre = 1 - detido / 24; detido = 0; const g0 = c.total;
    const paga = (v, o) => { if (!c.paga(v, null, { o }).ok) c.deve(o, v, { em: 3, juro: false }); }; paga(vida(P, perfil === 'bar' ? 'Augusta' : 'centro', s), 'comida');
    if (perfil === 'entregador' && s !== 1){ const h = 8 * livre; for (let k = 0; k < Math.round(h); k++){ trabalha(c, 'entrega', P, { feito: r.entre(.6, 1), r, chuva }); est.servicos++; } est.horas += h; if (r() < .02){ const q = c.hospital({ gravidade: .3 }); detido = q.horas; paga(420, 'conserto da moto'); } }
    if (perfil === 'bar'){ const m = bar.dia({ semana: s, chuva, presente: s !== 1, assaltado: r() < .012 }); if (m.sobra >= 0) c.recebe(m.sobra, 'conta', 'bar'); else paga(-m.sobra, 'bar'); est.horas += s !== 1 ? 5 : 0; }
    if (perfil === 'ladrao'){ quente = Math.max(0, quente - .22); let preso = 0; const tenta = (tipo, f) => { if (preso) return; est.horas += tipo === 'carro' ? 3 : 1; est.servicos++; if (r() < RISCO[tipo] * (1 + quente)){ preso = tipo === 'carro' ? 3 : 1; return; } f(); quente = lim(quente + (tipo === 'carro' ? .3 : .07), 0, 2); };
      const vezes = Math.round(4 * livre); for (let k = 0; k < vezes; k++) tenta('bolso', () => { const b = bolso(pessoa(sem++), { hora: r.entre(9, 22), r }); c.recebe(b.vivo + b.celular, 'vivo', 'furto'); });
      if (r() < .5 * livre) tenta('loja', () => { const l = ['camiseta', 'calca_jeans', 'desodorante', 'carne_primeira_kg', 'antitermico_ref']; let v = 0; for (let k = 0; k < 3; k++) v += P.preco(r.um(l), { bairro: 'centro' }) * .35; c.recebe(v, 'vivo', 'revenda'); });
      if (r() < .3 * livre) tenta('carro', () => { const q = r.peso(catalogo.map((x) => [x, x.peso_no_transito])); c.recebe(valor(q, .8) * DESMANCHES.galpao.paga * (1 - .45 * Math.min(1, .6 + quente * .3)), 'vivo', 'desmanche'); });
      if (preso){ est.prisoes++; const k = CONSEQUENCIA[preso]; c.preso({ multa: k.multa * (1 + .2 * (est.prisoes - 1)), perdeDinheiro: k.perde }); if (preso >= 3) c.deve('advogado', ADVOGADO, { em: 5 });      // furto simples fica com a defensoria, que não cobra
        detido = k.horas * (1 + .25 * (est.prisoes - 1)); } else if (c.vivo > 300) c.deposita(c.vivo - 200); }
    est.ganho += Math.max(0, c.total - g0); c.passaDia(); linha.push(c.total); }
  return { perfil, fim: c.total, linha, ...est, porHora: c.total / Math.max(1, est.horas) }; }
export function compara({ precos, catalogo, vezes = 300 }){ catalogo = comFipe(catalogo, precos); const o = {}; for (const p of ['entregador', 'bar', 'ladrao']){ const l = Array.from({ length: vezes }, (_, i) => mes(p, { precos, catalogo, semente: i + 1 })), f = l.map((x) => x.fim).sort((a, b) => a - b), q = (k) => Math.round(f[Math.floor(k * (vezes - 1))]); o[p] = { mediana: q(.5), ruim: q(.1), bom: q(.9), noVermelho: f.filter((v) => v < 0).length / vezes, horas: Math.round(l.reduce((a, x) => a + x.horas, 0) / vezes), prisoes: +(l.reduce((a, x) => a + x.prisoes, 0) / vezes).toFixed(1) }; o[p].porHora = Math.round(o[p].mediana / o[p].horas); } return o; }
