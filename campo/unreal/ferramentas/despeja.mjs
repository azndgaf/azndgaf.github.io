// Despeja a malha do nível de perto de um trecho da Obra em binário cru, com todos os atributos. node despeja.mjs quadra1 /tmp/saida
import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url'; import { abre, constroi } from '../../obra/js/operario.js';
const [Q, S] = process.argv.slice(2), D = JSON.parse(fs.readFileSync(path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../../obra/dados', Q + '.json')));
// regra do Victor: nada de interior falso. Loja que ainda não tem interior de verdade sai com a porta de aço abaixada
const REAIS = new Set(['o1:2', 'o1:3', 'o2:2', 'i1593:0', 'p1562:5']); for (const l of D.lotes) for (const c of ['terreo', 'terreo_lado']) l[c] = l[c]?.map((q, i) => (q.tipo === 'loja' || q.tipo === 'galeria') && !(c === 'terreo' && REAIS.has(l.id + ':' + i)) ? { ...q, tipo: 'loja', ramo: q.ramo || 'galeria', fechada: true, aberta: false } : q);
const pl = abre(D); fs.mkdirSync(S, { recursive: true }); const lista = [], luzes = [];
for (const k of pl.cel.keys()) for (const f of [0, 1]){ const r = constroi(k, f); luzes.push(...(f ? [] : r.luzes || []));
  if (f) continue;
  for (const [n, g, campo] of [['m', r.m, 'f'], ['rec', r.rec, 'r']]){ if (!g || !g.n) continue; const I = []; for (const o of r.fx){ const q = o[campo] && o[campo][0]; if (q) for (let i = q[0]; i < q[1]; i++) I.push(g.I[i]); }
    const faixas = []; if (I.length){ let s = 0; r.fx.forEach((o, i) => { const q = o[campo] && o[campo][0]; if (q && q[1] > q[0]){ faixas.push([o.t, i, s, q[1] - q[0], o.x, o.z]); s += q[1] - q[0]; } }); }
    const nome = `${k.replace(',', '_')}_${n}`, tam = {}; const J = I.length ? Uint32Array.from(I) : Uint32Array.from(g.I);
    for (const [c, a] of Object.entries({ P: g.P, N: g.N, UV: g.UV, K: g.K, M: g.M, A: g.A, I: J })){ if (!a) continue; fs.writeFileSync(`${S}/${nome}.${c}`, Buffer.from(a.buffer, a.byteOffset, a.byteLength)); tam[c] = [a.constructor.name, a.length]; }
    lista.push({ nome, n: g.n, ox: r.ox, oz: r.oz, tam, faixas }); } }
fs.writeFileSync(`${S}/lista.json`, JSON.stringify({ lista, luzes })); console.log(lista.map((l) => [l.nome, l.n, l.faixas.length].join(' ')).join('\n'), '\nluzes', luzes.length);
