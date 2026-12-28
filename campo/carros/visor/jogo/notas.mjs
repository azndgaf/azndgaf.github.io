// notas.mjs: passa a regra notasDe() (mecanica.js) em cada carro; lê o Catálogo e grava ../resistencia.js, com as quatro notas de cada carro (1 = carro médio de 2010). Rodar quando entrar carro novo.
//   node campo/carros/visor/jogo/notas.mjs
import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url'; import { notasDe } from '../mecanica.js';
const AQ = path.dirname(fileURLToPath(import.meta.url)); let L = JSON.parse(fs.readFileSync(path.join(AQ, '../../catalogo/carros.json'), 'utf8')); L = Array.isArray(L) ? L : L.carros;
const T = {};
for (const c of L){ const q = notasDe(c); T[c.id] = [q.lataria, q.frente, q.mecanica, q.vidro, q.baixo, q.ano, q.motorAtras ? 1 : 0, q.cilindros, q.aAr ? 1 : 0, c.peso_kg + 75]; }
fs.writeFileSync(path.join(AQ, '../resistencia.js'), `// GERADO de campo/carros/catalogo/carros.json por jogo/notas.mjs. Não edite aqui.
// [lataria, frente, mecânica, vidro, por baixo, ano, motor atrás, cilindros (0 = elétrico), motor a ar, massa com motorista (kg)]. 1 = carro médio de 2010; maior aguenta mais
export const TABELA = {\n${Object.entries(T).map(([k, v]) => `  '${k}': ${JSON.stringify(v)}`).join(',\n')} };
export const massaDe = (id) => TABELA[id] ? TABELA[id][9] : 1000;
// carro sem ficha: vai pelo tipo do jogo (0 hatch, 1 sedã, 2 SUV, 3 ônibus, 4 moto) e pela massa. idade de 0 (novo) a 1 (surrado): carro velho aguenta até 30% menos
export function notas(id, { tipo = 0, massa = 1000, idade = 0 } = {}){ const t = TABELA[id] || [[.92, 1, 1, 1, 1], [.92, 1.07, 1.05, 1, 1], [1.0, 1.2, 1.05, 1, 1.25], [1.5, 1.6, 1.8, 1.1, 1.4], [.7, .4, .7, 1, 1]][tipo] || [1, 1, 1, 1, 1], u = 1 - .30 * Math.max(0, Math.min(1, idade));
  return { lataria: t[0] * (1 - .12 * idade), frente: t[1] * (1 - .12 * idade), mecanica: t[2] * u, vidro: t[3], baixo: t[4], ano: t[5] || 2014, motorAtras: !!t[6], cilindros: t[7] ?? 4, aAr: !!t[8], massa }; }
`); console.log(Object.keys(T).length, 'carros'); for (const k of ['chaveco', 'racha', 'fiasco-um', 'tor-quintal', '421', 'grisalho', 'renegociado', 'agroluxo', '48x', 'fofoca']) console.log(k.padEnd(12), T[k].join('  '));
