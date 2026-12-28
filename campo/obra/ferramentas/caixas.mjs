// Colisão da obra pronta em arquivo, para o jogo saber onde há parede antes de a malha carregar. node ferramentas/caixas.mjs masp
// Saída: [[x0, x1, z0, z1, topo, piso], ...], o mesmo formato de `boxes` do shared.js
import fs from 'fs'; import { abre, constroi } from '../js/operario.js'; import { recorta } from '../js/encaixe.js';
const Q = process.argv[2] || 'masp', A = new URL('../dados/', import.meta.url), D = recorta(JSON.parse(fs.readFileSync(new URL(Q + '.json', A)))), p = abre(D), S = [];
for (const k of p.cel.keys()){ const r = constroi(k, 1); for (const c of r.colisao || []){ const s = Math.abs(Math.sin(c.ang || 0)), q = Math.abs(Math.cos(c.ang || 0)), hx = c.r ?? c.hx * q + c.hz * s, hz = c.r ?? c.hx * s + c.hz * q; if (c.y1 - c.y0 < .25) continue; S.push([c.x - hx, c.x + hx, c.z - hz, c.z + hz, c.y1, Math.max(0, c.y0)].map((v) => +v.toFixed(2))); } }
fs.writeFileSync(new URL(Q + '-caixas.json', A), JSON.stringify(S)); console.log(S.length, 'caixas');
