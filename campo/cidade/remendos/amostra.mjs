// node amostra.mjs dados.json → pontos (x, z, altura, peso) medidos nas ruas, para gerador/relevo.py
import fs from 'fs'; import { criaChao } from '../../obra/js/rua.js';
const D = JSON.parse(fs.readFileSync(process.argv[2])); delete D.relevo; const ch = criaChao(D), out = [], ss = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
const calc = Object.fromEntries(D.ruas.map((r) => [r.id, Math.max(...r.calcada.flat())]));
ch.ruas.forEach((r, i) => { for (let s = 0; s <= r.comp; s += .5){ const e = ch.em(r, s); for (let k = -e.me - calc[r.id]; k <= e.md + calc[r.id]; k += .9){ const x = e.x - e.tz * k * -1, z = e.z - e.tx * k, p = ch.proj(r, x, z);
  if (Math.abs(p.s - s) > 1.2) continue;                                             // dentro da dobra: o ponto pertence a outro trecho
  let w = i ? 1 : 6; ch.ruas.forEach((o, j) => { if (j === i) return; const d = ch.proj(o, x, z).d; w *= j < i ? .002 + ss(1, 9, d) : .15 + .85 * ss(0, 5, d); });
  if (s < 3 || s > r.comp - 3) w *= 4; out.push([x, z, p.y, w]); } } });
console.log(JSON.stringify(out));
