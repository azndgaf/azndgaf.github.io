// Fogo e fumaça de carro em volume, no lugar dos cartões do Dano. Quem decide o que pega fogo e quando continua sendo o Dano.
//   node campo/luz/ligar-fogo.mjs PASTA/paulista      (depois do ligar-obra.mjs e do carros/visor/jogo/encaixa.mjs)
// Carro sem capô nosso (ônibus, moto, SUV de fora) segue com os cartões de antes. Rodar de novo não estraga.
import fs from 'node:fs'; import path from 'node:path'; import { execFileSync } from 'node:child_process';
const P = path.resolve(process.argv[2] || 'paulista'), F = path.join(P, 'js/dirigir.js'); let s = fs.readFileSync(F, 'utf8'); if (!fs.existsSync(path.join(P, 'js/luz/fumaca.js'))){ console.error('rode antes o ligar-obra.mjs: falta js/luz/fumaca.js'); process.exit(1); }
if (s.includes('fumaca?.doCarro')){ console.log('fogo: já estava ligado'); process.exit(0); }
const de = /(?<!doCarro\(.*)fum\.motor\(d\.c, d\.info, vv, dt[^;]*\);/g, n = (s.match(de) || []).length; if (n !== 1){ console.error(`NADA GRAVADO: o trecho do fogo do Dano apareceu ${n} vezes em dirigir.js, esperava 1`); process.exit(1); }
s = s.replace(de, (m) => `if (!window.__luz?.fumaca?.doCarro(d.c, d.info, vv)) ${m}`); const t = path.join(P, 'js/.confere.mjs'); fs.writeFileSync(t, s); try { execFileSync('node', ['--check', t], { stdio: 'pipe' }); } catch (e){ console.error('NADA GRAVADO: ' + e.stderr); process.exit(1); } finally { fs.unlinkSync(t); } fs.writeFileSync(F, s); console.log('fogo ligado: carro da casa queima em volume');
