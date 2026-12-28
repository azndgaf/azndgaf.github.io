// CHÃOS da cidade: quanto segura o pneu e o pé em cada tipo, seco e molhado. terreno.js (PISOS) e parkour.js (SOLO) já somam esta lista: é só usar o nome.
// pneu: [pico seco, desliza seco, pico molhado, desliza molhado, rolagem, rugosidade (m), onda (m)]; pé: [seco, molhado] com salto de borracha; som: família de passo e de pneu; junta: metros entre uma emenda e outra
// de onde: M medido, D derivado de um medido, E estimado. Detalhe em RELATORIO.md
export const CHAOS = {
  asfalto_novo:     { pneu: [1.02, .80, .68, .48, .013, .0005, 1.6], pe: [.72, .60], som: 'asfalto', de: 'D' },
  asfalto_velho:    { pneu: [.96, .78, .72, .54, .0145, .0014, 1.2], pe: [.72, .62], som: 'asfalto', de: 'D' },
  asfalto_remendo:  { pneu: [.96, .78, .68, .50, .015, .0045, 1.9], pe: [.70, .58], som: 'asfalto', de: 'E', junta: 5 },
  asfalto_recape:   { pneu: [1.00, .80, .70, .50, .013, .0010, 3.4], pe: [.70, .60], som: 'asfalto', de: 'E', junta: 9 },
  asfalto_jacare:   { pneu: [.90, .74, .66, .50, .017, .0052, .55], pe: [.70, .58], som: 'asfalto', de: 'E' },
  concreto_onibus:  { pneu: [.98, .79, .72, .55, .013, .0012, 6.0], pe: [.68, .60], som: 'concreto', de: 'D', junta: 6 },
  faixa_pintada:    { pneu: [.85, .68, .45, .30, .013, .0010, 1.6], pe: [.62, .34], som: 'asfalto', de: 'E' },
  tampa_ferro:      { pneu: [.65, .50, .28, .18, .013, .0020, .30], pe: [.58, .30], som: 'metal', de: 'E' },
  mosaico:          { pneu: [.72, .58, .40, .28, .017, .0040, .16], pe: [.60, .32], som: 'pedra', de: 'E' },
  ladrilho_paulista:{ pneu: [.80, .66, .46, .32, .015, .0022, .20], pe: [.66, .40], som: 'ladrilho', de: 'E' },
  cimento_liso:     { pneu: [.84, .68, .46, .32, .014, .0015, 1.5], pe: [.64, .36], som: 'concreto', de: 'D', junta: 3 },
  intertravado:     { pneu: [.82, .68, .58, .42, .016, .0032, .22], pe: [.68, .54], som: 'concreto', de: 'E' },
  placa_concreto:   { pneu: [.84, .70, .54, .40, .015, .0025, .60], pe: [.66, .52], som: 'concreto', de: 'D', junta: 1.2 },
  granito:          { pneu: [.76, .60, .34, .22, .013, .0006, .90], pe: [.58, .24], som: 'pedra', de: 'E' },
  caco_ceramica:    { pneu: [.72, .58, .34, .22, .014, .0015, .12], pe: [.60, .26], som: 'ladrilho', de: 'E' },
  miracema:         { pneu: [.78, .64, .52, .38, .017, .0045, .40], pe: [.68, .48], som: 'pedra', de: 'E' },
  tatil:            { pneu: [.76, .62, .46, .32, .016, .0050, .10], pe: [.66, .42], som: 'ladrilho', de: 'E' },
  cimento_cru:      { pneu: [.86, .70, .60, .46, .016, .0035, .80], pe: [.70, .58], som: 'concreto', de: 'E' },
  paralelepipedo:   { pneu: [.75, .62, .50, .34, .017, .0070, .42], pe: [.62, .40], som: 'pedra', de: 'M' },
  terra_batida:     { pneu: [.68, .62, .46, .38, .045, .0070, .90], pe: [.58, .38], som: 'terra', de: 'D' },
  grama_pisada:     { pneu: [.55, .45, .32, .24, .070, .0080, 1.0], pe: [.54, .32], som: 'grama', de: 'D' },
  piso_posto:       { pneu: [.88, .70, .50, .34, .013, .0010, 4.0], pe: [.62, .36], som: 'concreto', de: 'E', junta: 4 },
  piso_garagem:     { pneu: [.80, .60, .38, .24, .013, .0005, 3.0], pe: [.60, .26], som: 'concreto', de: 'E' },
  piso_feira:       { pneu: [.92, .74, .56, .38, .014, .0014, 1.2], pe: [.60, .34], som: 'asfalto', de: 'E' },
};
// o que fica POR CIMA: multiplica a aderência [seco, molhado]. E, menos a borracha
export const CAMADAS = { oleo: { pneu: [.45, .36], pe: [.45, .32] }, folha: { pneu: [.72, .50], pe: [.72, .50] }, terra: { pneu: [.72, .62], pe: [.80, .66] }, areia: { pneu: [.64, .86], pe: [.70, .88] }, borracha: { pneu: [1.02, .82], pe: [1.0, .85] }, lixo: { pneu: [.88, .70], pe: [.70, .48] }, sabao: { pneu: [.80, .40], pe: [.70, .25] } };
const K = [.11, .14, .09, .13];
export const pneuDe = ([a, b, c, d, rola, rugo, onda]) => { const m = rola > .04 ? 1.6 : 1; return { seco: { pico: a, desl: b, kx: K[0] * m, ky: K[1] * m }, molhado: { pico: c, desl: d, kx: K[2] * m, ky: K[3] * m, vel: rola > .04 ? 0 : .0055 }, rola, rugo, onda }; };
// nomes do chão de Materiais (letreiros/chao/chao.js) que lá são outros
const OUTRO = { mosaico_onda: 'mosaico', mosaico_losango: 'mosaico', mosaico_faixa: 'mosaico', ladrilho_geo: 'ladrilho_paulista' }; for (const n in OUTRO) Object.defineProperty(CHAOS, n, { value: CHAOS[OUTRO[n]], enumerable: false });
const NOMES = [...Object.keys(CHAOS), ...Object.keys(OUTRO)];
export const PNEU = Object.fromEntries(NOMES.map((n) => [n, pneuDe(CHAOS[n].pneu)]));
export const PE = Object.fromEntries(NOMES.map((n) => [n, CHAOS[n].pe]));
// chão com camada: sujo('asfalto_velho', 'oleo', .7) devolve o NOME de um chão novo, que serve em ter.zona() e em atrito(); q vai em 10 graus
export const TABELAS = { pneu: [PNEU], pe: [PE] }; const guarda = new Map();
export function sujo(nome, camada, q = 1){ const n = Math.round(Math.min(1, Math.max(0, q)) * 10), ch = nome + camada + n; let r = guarda.get(ch); if (r) return r; const c = CHAOS[nome] || CHAOS.asfalto_velho, L = CAMADAS[camada]; if (!L) throw new Error('camada que não existe: ' + camada); const f = (k, i) => 1 + (L[k][i] - 1) * n / 10, p = c.pneu.slice(); p[0] *= f('pneu', 0); p[1] *= f('pneu', 0); p[2] *= f('pneu', 1); p[3] *= f('pneu', 1); r = `${nome}+${camada}${n}`; const a = pneuDe(p), b = [c.pe[0] * f('pe', 0), c.pe[1] * f('pe', 1)]; for (const T of TABELAS.pneu) T[r] = a; for (const T of TABELAS.pe) T[r] = b; guarda.set(ch, r); return r; }
