// Acha, para cada carro, o rendimento da transmissão que faz o 0 a 100 bater com a ficha publicada (0,60 a 1,04: junta perda de transmissão, motor que rende menos ou mais que a ficha e jeito do teste) e, quando há medida de freada, a aderência do pneu.
import fs from 'fs'; import { ficha } from '../fichas.js'; import { catalogo, zeroCem, maxima, freada, aqui } from './pista.mjs';
export const FREADA = { '420': 28.4, 'tor-quintal': null, fofoca: 29.1, turmalina: 27.35, vicinal: 24.1, 'eletrico-prova': 25.5 };
const sai = {}; for (const c of catalogo()){
  const aj = {}; const cru = zeroCem(ficha(c)); if (FREADA[c.id]){ let a = .7, b = 1.35; for (let i = 0; i < 11; i++){ const m = (a + b) / 2; Math.min(freada(ficha(c, { mu: m })).m, c.abs ? 99 : freada(ficha(c, { mu: m }), 80, undefined, 'dosa').m) > FREADA[c.id] ? a = m : b = m; } aj.mu = +((a + b) / 2).toFixed(3); }
  for (let volta = 0; volta < 2; volta++){ if (c.zero_a_cem){ let a = .60, b = 1.04; for (let i = 0; i < 9; i++){ const m = (a + b) / 2, t = zeroCem(ficha(c, { ...aj, rend: m })); (t === null || t > c.zero_a_cem) ? a = m : b = m; } aj.rend = +((a + b) / 2).toFixed(3); }
  if (c.final_kmh){ let a = .7, b = 1.5; for (let i = 0; i < 7; i++){ const m = (a + b) / 2; maxima(ficha(c, { ...aj, ar: m })) > c.final_kmh ? a = m : b = m; } aj.ar = +((a + b) / 2).toFixed(2); } }
  aj.cru = cru && +cru.toFixed(2); sai[c.id] = aj; console.log(c.id.padEnd(16), JSON.stringify(aj), 'ficha', c.zero_a_cem, 'fica', zeroCem(ficha(c, aj))?.toFixed(2)); }
fs.writeFileSync(aqui + '../calibrado.json', JSON.stringify(sai, null, 1));
