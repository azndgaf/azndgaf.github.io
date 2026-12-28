// node campo/letreiros/tecido/ligar-roupa.mjs PASTA/paulista [--confere]
// Trama de pano na roupa das pessoas do jogo (versão completa, de perto). Uma textura diz o que é pele, camisa e calça nas 79 pessoas. ?trama=nao desliga.
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const A = path.dirname(fileURLToPath(import.meta.url)), R = process.argv[2]; if (!R) throw new Error('diga a pasta do jogo: PASTA/paulista'); const f = path.join(R, 'js/people.js'); let s = fs.readFileSync(f, 'utf8'); const falta = [], q = (s.match(/\?v=\w+/) || [''])[0];
const poe = () => { const d = path.join(R, 'js/tecido'); fs.mkdirSync(path.join(d, 'tex'), { recursive: true }); fs.copyFileSync(path.join(A, 'tecido.js'), path.join(d, 'tecido.js')); for (const t of fs.readdirSync(path.join(A, 'tex'))) fs.copyFileSync(path.join(A, 'tex', t), path.join(d, 'tex', t)); };
if (s.includes('vesteJogo')){ if (!process.argv.includes('--confere')) poe(); console.log('roupa: já estava ligada; atualizei os arquivos'); process.exit(0); }
const troca = (a, b) => { const k = s.split(a).length - 1; if (k !== 1) falta.push(`people.js: "${a.slice(0, 80)}" achado ${k} vezes`); else s = s.replace(a, () => b); };
troca('const pontos = (s) =>', "let veste = null; if (new URLSearchParams(location.search).get('trama') !== 'nao') try { const M = await import('./tecido/tecido.js" + q + "'); await M.carregaPessoas(THREE); veste = M.vesteJogo; } catch (e) { console.warn('A trama da roupa não chegou:', e); }\n    const pontos = (s) =>");
troca('const monta = () => { const rig = SkeletonUtils.clone(models[a].scene), meshes = [];', "if (veste) veste(THREE, models[a].scene, mats.body, AVATARS[a].nome, { chuva: U.wet });\n      const monta = () => { const rig = SkeletonUtils.clone(models[a].scene), meshes = [];");
if (!/import \{[^}]*\bU\b[^}]*\} from '\.\/shared\.js/.test(s)) falta.push('people.js: não importa U de shared.js');
if (falta.length){ console.error('roupa: nada foi gravado.\n' + falta.join('\n')); process.exit(1); } if (process.argv.includes('--confere')){ console.log('roupa: tudo confere'); process.exit(0); }
fs.writeFileSync(f, s); poe(); console.log('roupa ligada nas pessoas de perto (people.js e js/tecido/).');
