// node campo/carros/texturas/interior/ligar-interior.mjs PASTA/paulista [--confere]
// Interior de cada carro conforme a época e o catálogo, no carro inteiro (js/cheio.js). Rode depois do encaixa do Dano, do ligar-frota e do ligar-lataria.
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const A = path.dirname(fileURLToPath(import.meta.url)), T = path.dirname(A), P = process.argv[2]; if (!P) throw new Error('diga a pasta do jogo: PASTA/paulista'); const J = path.join(P, 'js'), F = path.join(J, 'cheio.js'), X = path.join(P, 'assets/carros/tex'); let s = fs.readFileSync(F, 'utf8'); const erros = [], ja = s.includes('interiorDe(');
const V = (s.match(/materiais\.js(\?v=\w+)/) || [, ''])[1], troca = (a, b) => { const k = s.split(a).length - 1; if (k !== 1) erros.push(`"${a.slice(0, 90)}" achado ${k} vezes`); else s = s.replace(a, () => b); };
if (!ja){
  troca("const TEX = 'assets/carros/tex/'", `import { interiorDe, epocaDe, LIGA as LIGA_INT } from './interior.js${V}';\nif (new URLSearchParams(location.search).get('interior') === 'nao') LIGA_INT.value = 0;\nconst TEX = 'assets/carros/tex/'`);
  troca('const M = JOGOS.m || (JOGOS.m = criaMateriais(TEX, {', "const epI = LIGA_INT.value ? epocaDe(info.id) : '2014', M = JOGOS['m' + epI] || (JOGOS['m' + epI] = criaMateriais(TEX, {");
  troca("epoca: '2014', pneu", 'epoca: epI, pneu'); troca('ponteirosVivos(M.mostrador);', 'const MI = LIGA_INT.value ? interiorDe(TEX, info, D.geo, D.partes, paraEles) : {}; ponteirosVivos(M.mostrador);');
  troca('(comuns[n] = naRua(M[n]))', '(comuns[n] = naRua(MI[n] || M[n]))'); troca('poeM(r.g, comum(r.mat), vg)', "poeM(r.g, r.mat === 'couro' && MI.volante ? naRua(MI.volante) : comum(r.mat), vg)"); }
if (erros.length){ console.error('interior: NÃO GRAVEI\n' + erros.join('\n')); process.exit(1); } if (process.argv.includes('--confere')){ console.log('interior: confere'); process.exit(0); }
fs.writeFileSync(F, s); fs.writeFileSync(path.join(J, 'interior.js'), fs.readFileSync(path.join(A, 'interior.js'), 'utf8').replace("'./materiais.js'", `'./materiais.js${V}'`));
let b = 0; const cp = (f) => { const d = path.join(X, f); fs.mkdirSync(path.dirname(d), { recursive: true }); if (!fs.existsSync(d)){ fs.copyFileSync(path.join(T, f), d); b += fs.statSync(d).size; } };
for (const n of ['tecido/veludo', 'tecido/pontilhado', 'tecido/malha_preta', 'tecido/couro_liso', 'tecido/couro_perfurado', 'tecido/carpete', 'tecido/forro', 'plastico/painel_couro', 'plastico/painel_areia', 'plastico/soft_touch']) for (const q of ['cor', 'normal', 'orm']) cp(`${n}_${q}.webp`);
for (const n of ['80', '2000', '2014', '2026']) for (const q of ['cor', 'luz']) cp(`painel/painel_${n}_${q}.webp`); for (const f of fs.readdirSync(path.join(T, 'tela'))) cp('tela/' + f); cp('lente/ranhura_normal.webp');      // farol de vidro ranhurado, de antes de 1990
const ij = path.join(X, 'indice.json'), a = JSON.parse(fs.readFileSync(ij, 'utf8')), t = JSON.parse(fs.readFileSync(path.join(T, 'indice.json'), 'utf8')); for (const k in t) if (/^(tecido|plastico|painel|tela|lente)\//.test(k)) a[k] ??= t[k]; fs.writeFileSync(ij, JSON.stringify(a));
console.log(`interior por época ligado em cheio.js (+${(b / 1e6).toFixed(1)} MB). ?interior=nao desliga`);
