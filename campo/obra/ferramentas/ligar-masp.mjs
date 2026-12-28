// Põe o trecho novo do MASP no jogo, atrás de ?masp=novo. Sem o parâmetro, nada muda.
//   node campo/luz/ligar.mjs PASTA/paulista        (a luz primeiro)
//   node campo/obra/ferramentas/ligar-masp.mjs PASTA/paulista [--ver]
// Copia obra/ (código, dados do MASP, texturas), o vesteObra do Materiais e a luz assada do MASP novo; em main.js faz três trocas por texto. Se um trecho não existir, avisa e não grava nada.
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const C = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..'), P = path.resolve(process.argv[2] || 'paulista'), VER = process.argv.includes('--ver'), F = P + '/js/main.js'; let s = fs.readFileSync(F, 'utf8'); const falta = [], ASSADO = (fs.readFileSync(C + '/luz/masp.html', 'utf8').match(/dados\/(masp[\w-]*)'/) || [])[1] || 'masp-15';      // o nome que a página da Luz usa hoje
if (s.includes('MASP novo (campo/obra)')){ console.log('já ligado: só atualizo os arquivos'); } else {
  const troca = (nome, re, fn) => { if (!re.test(s)) falta.push(nome); else s = s.replace(re, fn); }, v = (s.match(/shared\.js\?v=(\d+)/) || [])[1] || '';
  if (!/window\.__luz = luz/.test(s)) falta.push('a luz (rode campo/luz/ligar.mjs antes)');
  troca('limpeza da cena', /^const \{ ground, GU \} = makeGround\(scene\);\n/m, (m) => m + `// ---------- MASP novo (campo/obra), atrás de ?masp=novo: tira da cena o trecho antigo antes de o resto ler colisão e luzes ----------
const maspNovo = Q.get('masp') === 'novo' ? await import('../obra/js/encaixe.js') : null; let obra = null, obraTrocas = -1, obraFirme = false;
if (maspNovo){ const S = await import('./shared.js?v=${v}'); window.__limpou = maspNovo.limpa({ THREE, scene, boxes: S.boxes, trees: S.trees, halos: S.halos, caixas: await (await fetch('obra/dados/masp-caixas.json')).json() }); }
`);
  troca('luz assada', /luz\.assado\(new URL\('(\.\/luz\/vao[^']*)', import\.meta\.url\)\.href\)/, (_, v) => `luz.assado(new URL(maspNovo ? './luz/${ASSADO}' : '${v}', import.meta.url).href)`);
  troca('montagem', /^ligaLuz\(luz\);.*\n/m, (m) => m + `if (maspNovo) window.__obraPronta = (async () => { const [{ criaObra }, { lit }, dados] = await Promise.all([import('../obra/js/carga.js'), import('./shared.js?v=${v}'), fetch('obra/dados/masp.json').then((r) => r.json())]);
  const o = await criaObra({ THREE, scene, base: 'obra/', dados: maspNovo.recorta(dados), lit, tam: 1024, camada: 2, espelho: { tex: GU.tDiffuse, matriz: GU.textureMatrix, inversa: ground.matrixWorld.clone().invert(), forca: GU.uEspelho, carros: GU.uCars, nCarros: GU.uCarCount, camera } }); o.mat.recorte.userData.sombra = 1; const corte = o.mat.sombraRecorte.clone(); corte.uniforms = o.mat.sombraRecorte.uniforms; corte.colorWrite = false; o.sombraFolha = corte;
  try { const { vesteObra } = await import('../letreiros/masp/obra.js'); await vesteObra(THREE, o); } catch (e){ console.warn('vesteObra', e); } try { await o.aquece(renderer, camera); } catch {} obra = window.__obra = o; return o; })();
`);
  troca('passo', /luzesDoTransito\(\); luz\.update\(dt, t\);/, () => `luzesDoTransito(); if (obra){ obra.tela(camera, renderer.domElement.height); obra.atualiza(camera.position, dt); obra.ambiente({ noite: 1 - U.day.value, molha: U.wet.value, chuva: U.rain.value, acesas: .4, rebate: 0 }); if (obra.medidas.trocas !== obraTrocas){ obraTrocas = obra.medidas.trocas; obra.grupo.traverse((o) => { if (o.material === obra.mat.recorte) o.userData.matSombra = obra.sombraFolha; }); for (const c of luz.sombra.casc) c.pronto = false; } if (!obraFirme && obra.pronta(camera.position)){ obraFirme = true; scene.updateMatrixWorld(true); luz.assa(); window.__obraFirme = true; } } luz.update(dt, t);`);
}
if (falta.length){ console.error('NÃO GRAVEI. Não achei em main.js: ' + falta.join('; ')); process.exit(1); } if (VER){ console.log('confere'); process.exit(0); }
fs.writeFileSync(F, s); const cp = (a, b, f) => fs.cpSync(C + '/' + a, P + '/' + b, { recursive: true, filter: f });
cp('obra/js', 'obra/js'); cp('obra/tex', 'obra/tex'); for (const f of ['masp.json', 'masp-caixas.json', 'masp-janelas.png', 'LICENCA.md']) cp('obra/dados/' + f, 'obra/dados/' + f); cp('obra/CREDITOS.md', 'obra/CREDITOS.md');
cp('letreiros/masp/obra.js', 'letreiros/masp/obra.js'); for (const m of fs.readFileSync(C + '/letreiros/masp/obra.js', 'utf8').matchAll(/from '\.\/([\w-]+\.js)'/g)) cp('letreiros/masp/' + m[1], 'letreiros/masp/' + m[1]); cp('letreiros/tex/ruido.webp', 'letreiros/tex/ruido.webp'); for (const f of new Set([...(fs.readFileSync(C + '/letreiros/masp/obra.js', 'utf8').match(/CAM = \[([^\]]*)\]/)?.[1] || '').matchAll(/'([^']+)'/g)].map((m) => m[1]))) cp(`letreiros/fonte/${f}.webp`, `letreiros/fonte/${f}.webp`);
for (const e of ['bin', 'json']) cp(`luz/dados/${ASSADO}.${e}`, `js/luz/${ASSADO}.${e}`);
const tam = (d) => fs.readdirSync(d, { withFileTypes: true }).reduce((t, f) => t + (f.isDirectory() ? tam(d + '/' + f.name) : fs.statSync(d + '/' + f.name).size), 0); console.log(`MASP novo ligado em ?masp=novo. obra/ ${(tam(P + '/obra') / 1e6).toFixed(1)} MB, letreiros/ ${(tam(P + '/letreiros') / 1e6).toFixed(1)} MB`);
