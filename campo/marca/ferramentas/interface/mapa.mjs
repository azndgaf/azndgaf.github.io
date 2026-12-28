// Mapa de exemplo da página: malha do Sistemas + plantas do OpenStreetMap que o jogo já usa (ODbL). node mapa.mjs <pasta com osm.mjs e osm_leste.mjs>
import { writeFileSync } from 'node:fs'; import { mapaPaulista } from '../../../sistemas/mapa.js';
import { pathToFileURL } from 'node:url';
const D = process.argv[2], predios = [];
for (const f of ['osm', 'osm_leste']) for (const v of Object.values(await import(pathToFileURL(`${D}/${f}.mjs`)))) if (typeof v === 'string') for (const l of v.split(';')){ const q = l.trim().split('|'); if (q.length < 4) continue; const P = q[3].trim().split(/\s+/).map((a) => a.split(',').map(Number)); if (P.some((a) => a.some(isNaN))) continue; const xs = P.map((a) => a[0]); if (P.length > 2 && !(Math.max(...xs) - Math.min(...xs) > 200)) predios.push(P.flatMap(([x, z]) => [-x, z])); }
const M = mapaPaulista({}), vias = [], ja = new Set();
for (const v of M.vias){ const a = v.de, b = v.para, k = [a.id, b.id].sort().join(); if (ja.has(k)) continue; ja.add(k); vias.push({ nome: v.nome, larg: /Paulista/.test(v.nome) ? 34 : 11, pts: [a.x, a.z, b.x, b.z] }); }
writeFileSync(new URL('../../interface/exemplo/mapa.json', import.meta.url), JSON.stringify({ fonte: '© colaboradores do OpenStreetMap, ODbL. Paralelas e transversais aproximadas (campo/sistemas/mapa.js).', vias, parque: [[-68, -24, 62, -24, 62, -140, -68, -140]], predios })); console.log(vias.length, 'vias', predios.length, 'prédios');
