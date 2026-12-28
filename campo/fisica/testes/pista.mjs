// Pista de prova: as medidas que as revistas fazem, feitas no simulador.
import fs from 'fs'; import { Carro } from '../carro.js'; import { Terreno } from '../terreno.js'; import { ficha, EXTRAS } from '../fichas.js';
export const DT = 1 / 120, aqui = new URL('.', import.meta.url).pathname;
const le = (n) => JSON.parse(fs.readFileSync(aqui + '../../carros/catalogo/' + n));
export const catalogo = () => [...le('carros.json'), ...le('extras.json'), ...EXTRAS];
export const calibrado = () => { try { return JSON.parse(fs.readFileSync(aqui + '../calibrado.json')); } catch { return {}; } };
export const fichaDe = (id, aj) => ficha(catalogo().find((c) => c.id === id), aj ?? calibrado()[id] ?? {});
export function parado(f, ter){ const c = new Carro(f); for (let i = 0; i < 60; i++) c.passo(DT, ter); return c; }
export function zeroCem(f, ter = new Terreno(), alvo = 100, tmax = 70){ const c = parado(f, ter); c.pedais(1, 0, 0); let t = 0; while (t < tmax){ c.passo(DT, ter); t += DT; if (c.v * 3.6 >= alvo) return t; } return null; }
export function maxima(f, ter = new Terreno()){ const c = new Carro(f); c.embala((f.vmax0 || 38)); c.pedais(1, 0, 0); let a = 0; for (let t = 0; t < 150; t += DT){ c.passo(DT, ter); if (Math.round(t / DT) % 1200 === 0){ if (t > 20 && Math.abs(c.v - a) < .03) break; a = c.v; } } return c.v * 3.6; }
// piloto: 'fundo' = pé no fundo; 'dosa' = piloto de teste, que alivia quando a roda da frente passa do pico (só faz diferença sem ABS)
export function freada(f, v0 = 80, ter = new Terreno(), piloto = 'fundo', sentido = 1){
  const c = new Carro(f); c.embala(sentido * v0 / 3.6); for (let i = 0; i < 12; i++) c.passo(DT, ter); c.embala(sentido * v0 / 3.6); const x0 = c.x, z0 = c.z; let t = 0, pit = 0, trav = 0, p = 1, int = .75, abs = 0; while (Math.abs(c.v) > .05 && t < 60){
    if (piloto === 'dosa'){ const k = Math.max(...c.rodas.map((r) => r.esc / (r.kx || .11))); int = Math.max(.4, Math.min(1, int + (.92 - Math.min(k, 1.6)) * 1.6 * DT)); p = Math.max(.25, Math.min(1, int + (.92 - Math.min(k, 2)) * .5)); }
    c.pedais(0, p, 0); c.sentido = sentido; c.passo(DT, ter); t += DT; pit = Math.max(pit, Math.asin(-c.r10) * 57.3); if (Math.abs(c.v) > 2 && c.rodas[0].trav) trav += DT; if (c.absAtivo) abs += DT; }
  return { m: Math.hypot(c.x - x0, c.z - z0), t, mergulho: pit, travada: trav, abs, desvio: Math.abs(c.z - z0), giro: Math.abs(c.rumo) * 57.3 };
}
// lateral máxima: volante aumenta bem devagar a velocidade constante. Dá também a inclinação por g e a tendência de sair de frente (graus por g)
export function lateral(f, ter = new Terreno(), kmh = 65){
  const c = new Carro(f); c.ajuda = 0; const v0 = kmh / 3.6; c.embala(v0); let max = 0, rola = 0, d0 = null, sub = 0, giro = 0, capota = false; for (let t = 0; t < 30; t += DT){
    const dir = t * .022; c.pedais(Math.max(0, Math.min(1, (v0 - c.v) * .6 + .12)), 0, dir); c.passo(DT, ter); const g = Math.abs(c.az) / 9.81; const s = c.__s = (c.__s ?? 0) + (g - (c.__s ?? 0)) * DT * 3; if (s > max && Math.abs(c.deriva) < .14) max = s; const inc = Math.asin(-c.r12) * 57.3;
    if (s > .4 && d0 === null){ rola = Math.abs(inc) / s; d0 = 1; sub = (c.dir * f.vira * 57.3 - f.L * c.wy * -1 / c.v * 57.3) / s; } if (c.r11 < .5){ capota = true; break; } giro = c.deriva * 57.3; if (s < max * .8 && t > 5) break; }
  return { g: max, rolaPorG: rola, subPorG: sub, derivaFim: giro, capota };
}

// retomada numa marcha só, pé no fundo, de a até b km/h
export function retomada(f, marcha, a, b, ter = new Terreno()){ const c = new Carro(f); c.embala(a / 3.6); c.manual = true; c.marcha = marcha; c.pedais(1, 0, 0); let t = 0; while (c.v * 3.6 < b && t < 60){ c.passo(DT, ter); t += DT; } return t < 60 ? t : null; }
// quanto demora para a carroceria virar depois de um golpe de volante: atraso até 63% do giro final, e quanto balança
export function golpe(f, kmh = 60, ang = .10, ter = new Terreno()){ const c = new Carro(f); c.ajuda = 0; c.embala(kmh / 3.6); let gs = [], rola = 0; for (let t = 0; t < 2.5; t += DT){ const alvo = ang / f.vira; c.pedais(.25, 0, Math.min(alvo, t / f.lento)); c.passo(DT, ter); gs.push(Math.abs(c.wy)); rola = Math.max(rola, Math.abs(Math.asin(c.r12)) * 57.3); } const fim = gs.at(-1); return { atraso: gs.findIndex((g) => g > fim * .63) * DT, rola, giro: fim * 57.3 }; }
