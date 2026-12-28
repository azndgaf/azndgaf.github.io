// incendio.js: como o fogo anda pelo carro. Puro: calor, ar e combustível, sem Three e sem sorteio por quadro.
// Ordem, como no ensaio do NIST citado em PEDIDOS-28-12.md: motor, cabine, vidro estoura e entra ar, pneu, porta-malas, carcaça. O tempo é encurtado: uns 90 s até a carcaça, com tudo seco.
// O estado é uma lista de números dentro de `est.inc`, para ir junto no jogo salvo.
export const I = { motG: 0, cabC: 1, cabQ: 2, cabG: 3, cabK: 4, malC: 5, malQ: 6, malG: 7, malK: 8, pC: 9, pQ: 13, pG: 17, tanC: 21, cinza: 22, vidros: 23, tanque: 24, t: 25, N: 26 };      // C calor, Q chama, G quanto já queimou, K quanto a chapa em volta escureceu
export const FASES = ['nada', 'motor', 'capo', 'cabine', 'vidros', 'pneus', 'carcaca'];
const lim = (x, a, b) => x < a ? a : x > b ? b : x, QUEIMA = { motor: 46, cabine: 38, mala: 30, pneu: 26 };      // segundos de chama cheia que cada parte sustenta
// quando cada vidro cai, em calor da cabine. O da frente é laminado: trinca antes e cai por último
const VIDROS = [['trinca', .70], ['vL', .92], ['vL2', 1.04], ['vF', 1.22], ['vT', 1.34]];
export const incendioNovo = () => Array(I.N).fill(0);
/** um passo. E = est.inc; o.motor = chama do motor (0 a 1); o.aberto = quanto de rua entra na cabine (0 a 1); o.tanque = saúde do tanque; devolve a chama do motor corrigida e enche `fatos` */
export function passaFogo(E, dt, o, fatos){ const ch = o.chuva ? .45 : 1, topo = o.chuva ? .75 : 1; let m = o.motor; E[I.t] += dt; E[I.motG] += m * dt; if (E[I.motG] > QUEIMA.motor) m = Math.max(0, m - dt * .055);
  const ab = lim(o.aberto + (E[I.vidros] >= 2 ? .35 : 0) + (E[I.vidros] >= 4 ? .3 : 0), 0, 1);
  // cabine: o calor passa pela parede corta-fogo; vidro aberto dobra a velocidade
  E[I.cabC] = lim(E[I.cabC] + dt * ch * (.095 * Math.max(0, m - .32) * (1 + ab) + .075 * E[I.cabQ] + .05 * Math.max(0, E[I.malQ] - .2) + (o.motorAtras ? .02 * m : 0)) - dt * (E[I.cabQ] > .02 || m > .2 ? 0 : .02), 0, 1.6);
  const falta = E[I.cabG] > QUEIMA.cabine; if (falta) E[I.cabQ] = Math.max(0, E[I.cabQ] - dt * .05); else if (E[I.cabC] > .52) { const ar = (.26 + .74 * ab) * topo; E[I.cabQ] += (ar - E[I.cabQ]) * Math.min(1, dt * ch * (ar > E[I.cabQ] ? .10 + .22 * ab : .5)); } E[I.cabG] += E[I.cabQ] * dt;
  while (E[I.vidros] < VIDROS.length && E[I.cabC] > VIDROS[E[I.vidros]][1]){ fatos.push({ tipo: 'vidro', qual: VIDROS[E[I.vidros]][0] }); E[I.vidros]++; }
  E[I.malC] = lim(E[I.malC] + dt * ch * (.050 * Math.max(0, E[I.cabQ] - .25) + (o.motorAtras ? .09 * Math.max(0, m - .3) : 0)), 0, 1.2); if (E[I.malG] > QUEIMA.mala) E[I.malQ] = Math.max(0, E[I.malQ] - dt * .05); else if (E[I.malC] > .6) E[I.malQ] = Math.min(topo, E[I.malQ] + dt * ch * .07); E[I.malG] += E[I.malQ] * dt;
  // pneu: esquenta pela caixa de roda, estoura, e só então queima
  for (let i = 0; i < 4; i++){ if (!o.roda[i]) { E[I.pQ + i] = 0; continue; } const perto = (i < 2) !== !!o.motorAtras ? m : 0, lado = i % 2 ? .92 : 1; E[I.pC + i] = lim(E[I.pC + i] + dt * ch * lado * (.040 * Math.max(0, perto - .25) + .024 * E[I.cabQ] + (i > 1 ? .040 * E[I.malQ] : 0)), 0, 1.5); if (E[I.pC + i] > 1 && !E[I.pQ + i] && !E[I.pG + i]){ E[I.pQ + i] = .03; fatos.push({ tipo: 'pneu', i }); } if (E[I.pQ + i] > 0){ if (E[I.pG + i] > QUEIMA.pneu) E[I.pQ + i] = Math.max(0, E[I.pQ + i] - dt * .06); else E[I.pQ + i] = Math.min(topo, E[I.pQ + i] + dt * ch * .09); E[I.pG + i] += E[I.pQ + i] * dt; } }
  // tanque: só furado e com gasolina. Avisa quatro segundos antes; uma vez em cada três vira bola de fogo, nas outras é labareda por baixo
  if (o.tanque < .8 && o.combustivel > .03 && E[I.tanque] < 3){ E[I.tanC] += dt * ch * (.03 * E[I.cabQ] + .06 * E[I.malQ]) * (1.6 - o.tanque); if (E[I.tanC] > .8 && E[I.tanque] === 0){ E[I.tanque] = 1; fatos.push({ tipo: 'aviso', falta: 4 }); } if (E[I.tanque] === 1 && (E[I.tanC] += dt * .05) > 1){ E[I.tanque] = 2 + (((o.semente * .377) % 1) < .34 ? 1 : 0); fatos.push({ tipo: E[I.tanque] === 3 ? 'bola' : 'labareda' }); if (E[I.tanque] === 2) E[I.tanque] = 3.5; } }
  E[I.cabK] = lim(E[I.cabK] + dt * .040 * E[I.cabQ], 0, 1); E[I.malK] = lim(E[I.malK] + dt * .045 * E[I.malQ], 0, 1);
  // cinza: a fuligem da chapa queima também, e sobra aço cinza e ferrugem
  if (E[I.cabK] > .7) E[I.cinza] = lim(E[I.cinza] + dt * .022 * Math.max(E[I.cabQ], E[I.malQ], .3), 0, 1); return m; }
/** quando nada mais arde */
export const apagou = (E, m) => m < .03 && E[I.cabQ] < .03 && E[I.malQ] < .03 && E[I.pQ] + E[I.pQ + 1] + E[I.pQ + 2] + E[I.pQ + 3] < .05;
export function fase(E, m){ if (E[I.cabK] > .85 && E[I.cabG] > QUEIMA.cabine) return 6; if (E[I.pG] + E[I.pG + 1] + E[I.pG + 2] + E[I.pG + 3] > 0) return 5; if (E[I.vidros] >= 2) return 4; if (E[I.cabQ] > .04) return 3; return m > .45 ? 2 : m > 0 ? 1 : 0; }
/** extintor: tira chama de tudo. O que ainda está quente demais volta a pegar */
export function extintor(E, m, dt, forca = 1){ const k = Math.exp(-dt * .9 * forca); E[I.cabQ] *= k; E[I.malQ] *= k; for (let i = 0; i < 4; i++) E[I.pQ + i] *= k; E[I.cabC] = Math.max(0, E[I.cabC] - dt * .12 * forca); E[I.malC] = Math.max(0, E[I.malC] - dt * .12 * forca); return m * Math.exp(-dt * .7 * forca); }
