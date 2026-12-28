// Põe o mesmo número de versão em todo endereço dos módulos da luz das páginas de prova, para o navegador nunca misturar cópia velha com nova.
//   node campo/luz/carimba.mjs [número]     (rodar depois de copiar os módulos para jogo/js/luz)
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url'; import { MODULOS } from './novidades.mjs';
const A = path.dirname(fileURLToPath(import.meta.url)), V = process.argv[2] || new Date().toISOString().replace(/\D/g, '').slice(2, 12), J = path.join(A, 'jogo/js'), nomes = MODULOS.join('|');
for (const m of MODULOS) if (fs.existsSync(path.join(A, m + '.js'))) fs.copyFileSync(path.join(A, m + '.js'), path.join(J, 'luz', m + '.js')); for (const f of fs.readdirSync(path.join(A, 'dados'))) if (/^(fumaca|augusta|masp|vao)/.test(f)) fs.copyFileSync(path.join(A, 'dados', f), path.join(J, 'luz', f));
const troca = (f, re) => { const a = fs.readFileSync(f, 'utf8'), b = a.replace(re, (_, x) => `${x}?v=${V}'`); if (a !== b) fs.writeFileSync(f, b); };
for (const f of fs.readdirSync(path.join(J, 'luz'))) if (f.endsWith('.js')) troca(path.join(J, 'luz', f), new RegExp(`(\\./(?:${nomes})\\.js)(?:\\?v=\\w+)?'`, 'g'));
for (const f of [...fs.readdirSync(J).filter((f) => f.endsWith('.js')).map((f) => path.join(J, f)), ...['masp.html', 'ver.html', 'fogo.js'].map((f) => path.join(A, f))]) if (fs.existsSync(f)) troca(f, new RegExp(`(luz/(?:${nomes})\\.js)(?:\\?v=\\w+)?'`, 'g'));
fs.writeFileSync(path.join(A, 'fogo.html'), fs.readFileSync(path.join(A, 'fogo.html'), 'utf8').replace(/q\.set\('v', '\w+'\)/, `q.set('v', '${V}')`)); console.log('versão', V);
