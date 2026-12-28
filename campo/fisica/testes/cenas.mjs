import { Carro } from '../carro.js'; import { Terreno } from '../terreno.js'; import { Batidas, carcaca } from '../batida.js'; import { DT } from './pista.mjs';
// põe carros com { f, x, z, yaw (graus), kmh } e obstáculos; devolve o que aconteceu
export function cena(lista, fixos = [], seg = 3, { ter = new Terreno(), freio = 0, cada } = {}){
  const B = new Batidas(), obs = fixos.map((o) => B.poe(o)), cs = lista.map((q) => { const c = new Carro(q.f); c.poe(q.x || 0, q.y || 0, q.z || 0, (q.yaw || 0) * Math.PI / 180); if (q.kmh) c.embala(q.kmh / 3.6); return c; });
  const p0 = [0, 0], K0 = cs.reduce((s, c) => s + c.energia(), 0); for (const c of cs){ p0[0] += c.m * c.vx; p0[1] += c.m * c.vz; } const v0 = cs.map((c) => [c.vx, c.vz]); let g = 0, passou = 0, Kd = null, pd = null; const dv = cs.map(() => 0); let quando = null;
  for (let t = 0; t < seg; t += DT){ const v = cs.map((c) => [c.vx, c.vz]); cs.forEach((c) => c.pedais(0, B.eventos.length ? freio : 0, c.dir)); B.passo(DT, cs); const e = B.eventos.find((e) => e.tipo === 'batida'); if (e && Kd === null){ Kd = cs.reduce((s, c) => s + c.energia(), 0); pd = [0, 0]; for (const c of cs){ pd[0] += c.m * c.vx; pd[1] += c.m * c.vz; } quando = t; }
    for (const c of cs){ carcaca(c, ter, DT); c.passo(DT, ter); } cs.forEach((c, i) => { g = Math.max(g, Math.hypot(c.vx - v[i][0], c.vz - v[i][1]) / DT / 9.81); dv[i] = Math.max(dv[i], Math.hypot(c.vx - v0[i][0], c.vz - v0[i][1])); }); cada?.(t, cs, B, obs); }
  return { cs, B, obs, e: B.eventos.find((e) => e.tipo === 'batida'), g, dv, perda: Kd === null ? 0 : K0 - Kd, K0, p0, pd, quando, valido: cs.every((c) => c.valido()) };
}
