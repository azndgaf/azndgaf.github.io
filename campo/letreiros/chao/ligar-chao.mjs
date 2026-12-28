// node campo/letreiros/chao/ligar-chao.mjs PASTA/paulista [--confere]
// Chão que varia na Augusta nova. Rode depois de campo/luz/ligar-obra.mjs (que chama ligar-masp e ligar-augusta). Quantas vezes quiser.
// ?chao=nao volta ao chão da Obra · ?chao=leve usa texturas de 512, um quarto da memória
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const A = path.dirname(fileURLToPath(import.meta.url)), L = path.dirname(A), P = process.argv[2]; if (!P) throw new Error('diga a pasta do jogo: PASTA/paulista'); const F = path.join(P, 'obra/js/augusta.js');
if (!fs.existsSync(F)){ console.error('chão: NÃO GRAVEI. Falta obra/js/augusta.js: rode antes campo/luz/ligar-obra.mjs'); process.exit(1); }
let s = fs.readFileSync(F, 'utf8'); const a = ' ren = renderer; o.mat.u.obEspP', pronto = s.includes('chao/chao, do Materiais'); if (!pronto && s.split(a).length !== 2){ console.error('chão: NÃO GRAVEI. Não achei em augusta.js: "' + a + '"'); process.exit(1); }
if (process.argv.includes('--confere')){ console.log('chão: confere'); process.exit(0); }
if (!pronto){ s = s.replace(a, () => ` /* letreiros/chao/chao, do Materiais */ { const qc = new URLSearchParams(location.search).get('chao'); if (qc !== 'nao') try { const { vesteObra } = await import('../../letreiros/masp/obra.js'); R.piso = await vesteObra(THREE, o, { chao: true, tam: qc === 'leve' ? 512 : 1024, raizes: (ch.arvores || []).map((q) => [q.x, q.z, 1.1, .75]) }); } catch (e){ console.warn('chão variado:', e); } }${a}`); fs.writeFileSync(F, s); }
const D = path.join(P, 'letreiros'), cp = (f) => { fs.mkdirSync(path.dirname(path.join(D, f)), { recursive: true }); fs.copyFileSync(path.join(L, f), path.join(D, f)); }; let b = 0; const fontes = fs.readFileSync(path.join(L, 'masp/obra.js'), 'utf8').match(/CAM = \[([^\]]*)\]/)[1].match(/[\w]+/g);
for (const f of ['masp/obra.js', 'masp/glsl.js', 'chao/chao.js', 'tex/ruido.webp', ...fontes.map((n) => `fonte/${n}.webp`), ...fs.readdirSync(path.join(A, 'tex')).filter((n) => n.endsWith('.webp')).map((n) => 'chao/tex/' + n)]){ cp(f); b += fs.statSync(path.join(L, f)).size; }
console.log(`chão variado ligado na Augusta nova (${(b / 1e6).toFixed(1)} MB)`);
