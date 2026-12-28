// O ritmo da rua no trecho do MASP: quantos carros, motos, ônibus, bicicletas e pessoas passam por minuto, em cada hora e no domingo.
// Sem Three e sem DOM. Serve a transito.js (`fluxo`), a rotina.js (curva de gente e rua aberta) e a quem quiser só os números.
//
// CONTADO  CET, Mobilidade no Sistema Viário Principal 2014, ponto 13G 2: Av. Paulista entre Min. Rocha Azevedo e Padre João Manoel, a uns 700 m do MASP.
//          Três horas de manhã (7h às 10h) e três de tarde (17h às 20h), por sentido:
//                              auto   ônibus  fretado  caminhão  moto   bicicleta
//          Paraíso, manhã     7.871    317      18        25    1.130     43
//          Paraíso, tarde     6.553    299       8        11    1.341     94
//          Consolação, manhã  6.719    353      11        15    1.086     42
//          Consolação, tarde  4.465    276       3         6      957     75
//          https://www.cetsp.com.br/media/409155/msvp-2014-volume-e-velocidade.pdf  (o relatório de 2019 não traz a Paulista)
//          Gente: 3.200 por hora ao lado do MASP, das 12h às 13h (CET, 2020), em campo/cidade/dados/gente-por-hora.json.
//          Domingo e feriado: avenida fechada para carro das 9h às 16h (Prefeitura, programa Ruas Abertas, calendário de 2026).
//          Bicicleta: 2.112 num dia de setembro de 2015, depois da ciclovia (Ciclocidade).
// ESTIMADO todas as outras horas, o sábado, o domingo antes das 9h e depois das 16h, as transversais e a divisão entre táxi, app e entrega.
//          As curvas foram desenhadas para que a média das 7h às 10h e das 17h às 20h dê exatamente o que foi contado.
import { criaSorte, lim } from './base.js?v=69';
import { sinal, XS } from './mapa.js?v=69';

export const TRECHO = { x0: -285, x1: 330 };          // 615 m: do metrô Trianon-MASP até depois da travessa do parque
// veículos por minuto na avenida, somando os dois sentidos
export const VEICULOS = {
  util:    { auto: [17, 11, 7, 6, 8, 18, 48, 78, 84, 81, 70, 67, 66, 66, 67, 66, 64, 63, 61, 59.6, 53, 45, 35, 25], moto: [2, 1.2, .8, .7, 1, 3, 8, 12, 13, 11.9, 10, 11, 12.5, 12, 10.5, 10.3, 11, 12.7, 13.2, 12.4, 10.5, 8, 5.5, 3.5], onibus: [.5, .3, .3, .3, .9, 2.4, 3.5, 3.9, 4, 3.75, 3.3, 3.1, 3, 3, 3, 3.1, 3.2, 3.3, 3.3, 3.17, 2.7, 2.1, 1.6, 1], carga: [.05, .05, .05, .1, .2, .3, .3, .22, .22, .22, .4, .45, .4, .4, .45, .4, .25, .1, .1, .08, .08, .08, .05, .05] },
  sabado:  { auto: [28, 23, 18, 14, 11, 12, 18, 28, 40, 48, 53, 57, 59, 57, 54, 52, 52, 53, 55, 56, 53, 49, 45, 38], moto: [4, 3, 2.2, 1.6, 1.2, 1.5, 3, 5, 7, 8, 8.5, 9.5, 11, 10.5, 9, 8.5, 8.5, 9, 10.5, 11, 10.5, 9, 7, 5.5], onibus: [.6, .4, .3, .3, .8, 1.8, 2.3, 2.5, 2.6, 2.6, 2.5, 2.4, 2.4, 2.4, 2.4, 2.4, 2.4, 2.4, 2.3, 2.2, 2, 1.6, 1.3, .9], carga: [.05, .05, .05, .05, .1, .15, .2, .2, .2, .2, .2, .2, .15, .1, .1, .05, .05, .05, .05, .05, .05, .05, .05, .05] },
  // com a avenida aberta (9h às 16h) os números daqui não valem: nenhum carro entra
  domingo: { auto: [32, 27, 21, 16, 12, 10, 11, 14, 18, 24, 30, 34, 37, 38, 38, 40, 46, 47, 46, 43, 37, 30, 23, 16], moto: [5, 4, 3, 2.2, 1.6, 1.4, 1.8, 2.5, 3.2, 4, 5, 6, 7, 7, 6.5, 6.5, 7, 7.5, 9, 9.5, 8.5, 6.5, 4.5, 3], onibus: [.6, .4, .3, .3, .6, 1.2, 1.5, 1.6, 1.7, 1.7, 1.7, 1.7, 1.7, 1.7, 1.7, 1.7, 1.7, 1.7, 1.7, 1.6, 1.5, 1.2, 1, .7], carga: Array(24).fill(.05) } };
export const PARAISO = { manha: 9404 / 17630, tarde: 8306 / 14088 };                  // parte que vai no sentido Paraíso (-x no jogo)
export const TRANSVERSAL = 7;                                                       // por minuto em cada travessa, no pico. ESTIMADO
// gente cruzando um ponto da calçada do MASP por hora (Cidade). A fração do pico manda na lotação
export const GENTE = { util: [290, 210, 140, 60, 160, 260, 1010, 1760, 2720, 2240, 1760, 2480, 3200, 3040, 2480, 1920, 2350, 2770, 3200, 2480, 1760, 1360, 960, 620], sabado: [510, 410, 300, 200, 100, 220, 350, 480, 750, 1010, 1280, 1550, 1810, 2080, 2160, 2240, 2320, 2400, 2200, 2000, 1800, 1600, 1240, 870], domingo: [400, 320, 240, 160, 90, 210, 330, 450, 570, 1140, 1710, 2280, 2420, 2560, 2710, 2850, 2560, 2280, 1990, 1620, 1240, 860, 700, 550] };
export const PICO_VICTOR = 450;                                                     // pessoas nos 600 m, decisão do Victor (campo/vida-na-rua.md). A conta real daria quase o dobro
export const BICI = { util: [.1, .05, .05, .05, .1, .4, 1.4, 2.9, 3.6, 2.6, 1.8, 1.7, 2, 2, 1.8, 1.9, 2.4, 3.6, 3.9, 2.9, 1.8, 1.1, .6, .3], sabado: [.2, .1, .1, .1, .1, .4, 1, 1.9, 2.7, 3, 3, 2.8, 2.5, 2.4, 2.4, 2.6, 2.7, 2.6, 2.2, 1.6, 1.1, .8, .5, .3], domingo: [.2, .1, .1, .1, .1, .5, 1.8, 4, 6.5, 10, 13, 14, 13, 12, 12, 12, 7, 4.5, 3, 2, 1.2, .8, .5, .3] };

export const tipoDeDia = (dia, feriado = false) => dia === 0 || feriado ? 'domingo' : dia === 6 ? 'sabado' : 'util';
export const naCurva = (T, h) => { const a = Math.floor(h) % 24, f = h - Math.floor(h); return T[a] + (T[(a + 1) % 24] - T[a]) * f; };
// a hora h vale o meio da hora contada: às 12h30 passa a média das 12h às 13h
const noMeio = (T, h) => naCurva(T, (h + 23.5) % 24);
export const ruaAberta = (dia, h, feriado = false) => (dia === 0 || feriado) && h >= 9 && h < 16;
export const lotacao = (dia, h, feriado) => noMeio(GENTE[tipoDeDia(dia, feriado)], h) / 3200;
// tudo de um instante, para tela, som ou conferência: por minuto, nos dois sentidos
export function ritmo(dia, h, feriado = false){ const k = tipoDeDia(dia, feriado), V = VEICULOS[k], ab = ruaAberta(dia, h, feriado), v = (T) => ab ? 0 : noMeio(T, h); return { auto: v(V.auto), moto: v(V.moto), onibus: v(V.onibus), carga: v(V.carga), bici: noMeio(BICI[k], h), pessoas: noMeio(GENTE[k], h) / 60, noTrecho: Math.round(PICO_VICTOR * lotacao(dia, h, feriado)), aberta: ab }; }
export const sentidoParaiso = (h) => h < 11 ? PARAISO.manha : h > 15 ? PARAISO.tarde : PARAISO.manha + (PARAISO.tarde - PARAISO.manha) * (h - 11) / 4;

// quem dirige o que chegou. Só pela hora
const divide = (r, classe, h) => { if (classe === 'onibus') return 'onibus'; if (classe === 'carga') return 'entregador'; if (classe === 'moto') return r() < (h >= 11 && h < 14.5 || h >= 18 && h < 22.5 ? .68 : .5) ? 'motoboy' : 'motociclista'; const q = r(), noite = h >= 21 || h < 5; if (q < .07) return 'taxi'; if (q < .07 + (noite ? .34 : .2)) return 'app'; if (q < .31 && h >= 8 && h < 18) return 'entregador'; const w = r(); return w < .55 ? 'comum' : w < .75 ? 'apressado' : w < .91 ? 'tiozinho' : 'novato'; };
// chegadas ao acaso, na média certa. parte: fração do real (1 = rua cheia de verdade); entradas: as vias que nascem na borda do mapa
export function criaFluxo({ semente = 3, parte = 1, feriado = false } = {}){ const r = criaSorte(semente * 29 + 1), fila = new Map(); let perdidos = 0;
  const taxa = (v, classe, h, dia) => { const R = ritmo(dia, h, feriado); if (v.id.startsWith('av')){ if (R.aberta || ((dia === 0 || feriado) && h >= 8.93 && h < 9)) return 0; const p = sentidoParaiso(h); return R[classe] * (v.id.startsWith('av-') ? p : 1 - p); } if (!v.id.startsWith('x') || classe === 'onibus') return 0; const k = VEICULOS[tipoDeDia(dia, feriado)], u = noMeio(k.auto, h) / 84; return (/^x\d+t/.test(v.id) ? .45 : /^x\d+([+]|-g)/.test(v.id) ? .55 : 1) * TRANSVERSAL * u * { auto: .82, moto: .16, carga: .02 }[classe]; };
  return { parte: (x) => { if (x !== undefined) parte = x; return parte; }, taxa, get perdidos(){ return perdidos; }, espera: (v) => fila.get(v.id) || [],
    // junta quem chegou em dt segundos. Quem não coube espera na porta, até 10 por entrada
    chega(dt, h, dia, entradas){ for (const v of entradas) for (const c of ['auto', 'moto', 'onibus', 'carga']){ const l = taxa(v, c, h, dia) * parte * dt / 60; if (l > 0 && r() < 1 - Math.exp(-l)){ const q = fila.get(v.id) || []; if (q.length < 10) q.push(divide(r, c, h)); else perdidos++; fila.set(v.id, q); } } return fila; },
    // para encher a rua de uma vez: quantos cabem em cada via, andando a `vel` m/s
    enche(vias, h, dia, vel = 6.2){ const l = []; for (const v of vias){ let e = v; if (v.id.startsWith('av')) e = { id: v.id }; else if (!v.id.startsWith('x')) continue; for (const c of ['auto', 'moto', 'onibus', 'carga']){ const n = taxa(e, c, h, dia) * parte * v.len / vel / 60; for (let k = Math.floor(n) + (r() < n % 1 ? 1 : 0); k > 0; k--) l.push([v, divide(r, c, h)]); } } return l; } }; }

// ---------- a ciclovia do canteiro: mão dupla, para no vermelho, ninguém atropela ninguém
export function criaCiclovia({ semente = 5, x0 = TRECHO.x0, x1 = TRECHO.x1, xs = XS, parte = 1 } = {}){ const r = criaSorte(semente * 41 + 7), L = [[], []]; let prox = 1, t = 0; const cruz = xs.filter((x) => x > x0 && x < x1); const nova = (d, x) => ({ id: 'b' + prox++, x, z: d ? .85 : -.85, ux: d ? 1 : -1, uz: 0, v: 4, alvo: r.entre(3.6, 6.6), lat: r.entre(-.2, .2), entrega: r() < .22, len: 1.75 }); let l = [];
  return { get bicis(){ return l; }, passo(dt, { h, dia, t: T, chuva = 0, feriado = false }){ t = T ?? t + dt; const q = ritmo(dia, h, feriado).bici * parte * (1 - .7 * lim(chuva, 0, 1)) / 2; for (const d of [0, 1]){ const F = L[d], s = d ? 1 : -1; if (r() < q * dt / 60 && (!F.length || Math.abs(F[F.length - 1].x - (d ? x0 : x1)) > 4)) F.push(nova(d, d ? x0 : x1)); for (let i = 0; i < F.length; i++){ const b = F[i]; let g = 1e9; if (i) g = (F[i - 1].x - b.x) * s - 2.2; const S = sinal(t, 0); if (S === 'verde') b.passa = undefined; else for (const x of cruz){ const e = (x - b.x) * s - 8.5; if (e <= -.5 || e > 60) continue; if (b.passa === undefined) b.passa = S === 'amarelo' && e < b.v * 1.6; if (S === 'vermelho' || !b.passa) g = Math.min(g, Math.max(e, 0)); } /* no amarelo decide uma vez: passa ou para */ const alvo = Math.min(b.alvo * (1 - .15 * chuva), g > 40 ? 9 : Math.sqrt(Math.max(0, 2 * 1.4 * (g - .3)))); b.v += lim(alvo - b.v, -3.2 * dt, .9 * dt); b.x += b.v * s * dt; b.z = (d ? .85 : -.85) + b.lat; } while (F.length && (F[0].x - (d ? x1 : x0)) * s > 0) F.shift(); } l = L[0].concat(L[1]); } }; }
