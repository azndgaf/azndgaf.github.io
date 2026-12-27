import initJolt from 'jolt-physics/wasm-compat'; import fs from 'node:fs';
import { Mundo, AJUSTE } from '/home/claude/paulista/js/boneco.js';
const Jolt = await initJolt(), ESQ = JSON.parse(fs.readFileSync('/home/claude/paulista/data/esqueleto.json', 'utf8'));
for (const [v, p, c] of [[20, 6, 1], [10, 2, 1], [20, 6, 2], [40, 12, 1]]){ AJUSTE.passosV = v; AJUSTE.passosP = p; AJUSTE.colisoes = c; const fora = [];
  for (const [kg, e] of [[76, ESQ.homem], [58, ESQ.mulher], [96, ESQ.homem]]){ const m = new Mundo(Jolt), b = m.boneco(e, kg, [0, .01, 0]); let pior = { graus: 0 }, n3 = 0; m.passo(12); b.empurra('torax', [0, 0, 20]); const t0 = performance.now();
    for (let k = 0; k < 960; k++){ m.passo(1); const x = b.excesso(); if (x.graus > pior.graus) pior = x; if (x.graus > 3) n3++; } fora.push(`${kg} kg: ${pior.graus.toFixed(1)}° ${pior.junta} (${(n3 / 120).toFixed(2)} s acima de 3°), ${((performance.now() - t0) / 960).toFixed(3)} ms/passo`); m.destroi(); }
  console.log(`repasses ${v}/${p}, colisões por passo ${c}:`, fora.join(' | ')); }
