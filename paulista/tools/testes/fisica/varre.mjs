// Varredura da suspensão contra o critério da guia (DN, DT a): hatch e SUV, de frente a 20 km/h, a 45 graus a 30 km/h, e canteiro em diagonal a 16 km/h
import initJolt from 'jolt-physics/wasm-compat';
import { MundoV, Carro, AJUSTE } from '/home/claude/paulista/js/veiculo.js';
import fs from 'fs';
const Jolt = await initJolt(), INFO = JSON.parse(fs.readFileSync('/home/claude/paulista/assets/carros/carros.json'));
export function prova(id, kmh, graus, laje){
  const m = new MundoV(Jolt); m.estatico(-300, 300, -1, 0, -300, 300); laje(m); const info = INFO.find((i) => i.id.includes(id)), yaw = -graus * Math.PI / 180, c = new Carro(m, info, info.rodas, 0, .02, 0, yaw), alvo = kmh / 3.6; let arf = 0, ar = [0, 0, 0, 0], pa = 0, y = 0, dois = 0, pd = 0, t0 = null, assenta = null; const D = 1 / 120;
  for (let k = 0; k < 120 * 16; k++){ const v = c.v; c.entrada(v < alvo ? .7 : v > alvo + .3 ? 0 : .2, 0, 0, false, D); m.passo(D); const e = c.estado(), q = c.corpo.GetRotation(), f = q.RotateAxisX(), dist = Math.hypot(e.x, e.z); if (dist < 6) continue; if (t0 === null && e.rodas.some((r) => r.sus < e.repouso - .03)) t0 = k * D; if (t0 === null) continue;
    const a = Math.abs(Math.asin(f.GetY())) * 57.3; arf = Math.max(arf, a); y = Math.max(y, e.y); e.rodas.forEach((r, i) => { ar[i] = r.chao ? 0 : ar[i] + D; pa = Math.max(pa, ar[i]); }); dois = e.rodas.filter((r) => r.chao).length <= 2 ? dois + D : 0; pd = Math.max(pd, dois); if (k * D - t0 > 5) break; }
  const e = c.estado(); m.destroi(); return { arf, ar: pa, sobe: (y - Math.max(e.y, 0)) * 100, dois: pd, final: e.y };
}
const guia = (m) => m.laje(12, 200, -200, 200, .15, ['x-']), cant = (m) => m.laje(12, 16, -200, 200, .18, ['x-', 'x+']);
const linha = (id) => { const a = prova(id, 20, 0, guia), b = prova(id, 30, 45, guia), c = prova(id, 16, 45, cant); return { a, b, c, txt: `${id}: frente arf ${a.arf.toFixed(1)} ar ${a.ar.toFixed(2)} sobe ${a.sobe.toFixed(1)} | 45° arf ${b.arf.toFixed(1)} ar ${b.ar.toFixed(2)} sobe ${b.sobe.toFixed(1)} | canteiro arf ${c.arf.toFixed(1)} ar ${c.ar.toFixed(2)} duas ${c.dois.toFixed(2)}` }; };
if (process.argv[2] === 'varre'){ const R = []; for (const hz of [1.15, 1.35]) for (const amort of [.5, .7, .9]) for (const sobe of [.08, .1]) for (const vySobe of [.6, .8, 1]) for (const chapa of (AJUSTE.giraMax !== undefined ? [.45, .7, 9] : [9])){ Object.assign(AJUSTE, { hz, amort, sobe, vySobe, giraMax: chapa }); const h = linha('hb20'), n = [h.a, h.b].reduce((s, r) => s + Math.max(0, r.arf / 6 - 1) + Math.max(0, r.ar / .3 - 1) + Math.max(0, r.sobe / 8 - 1), 0) + Math.max(0, h.c.dois / .3 - 1) + Math.max(0, h.c.ar / .3 - 1) * .3; R.push([n, JSON.stringify({ hz, amort, sobe, vySobe, giraMax: chapa }), h.txt]); } R.sort((a, b) => a[0] - b[0]); for (const r of R.slice(0, 7)) console.log(r[0].toFixed(3), r[1], r[2]); }
else for (const id of ['hb20', 'creta', 'uno', 'voyage', 'civic']) console.log(linha(id).txt);
