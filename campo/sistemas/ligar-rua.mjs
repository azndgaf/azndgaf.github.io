// Encaixa a rua viva no jogo. Um comando; nada muda no jogo sem ?rua=nova no endereço.
//   node campo/sistemas/ligar-rua.mjs PASTA/paulista          (muda no lugar; --ver só confere)
//   com --padrao a rua viva já vem ligada, e ?rua=velha volta à de antes
// Cada troca é por texto. Se a versão nova tiver mudado um trecho, diz qual e NÃO GRAVA NADA. Rodar duas vezes não faz mal.
import fs from 'node:fs'; import path from 'node:path'; import { execFileSync } from 'node:child_process'; import { fileURLToPath } from 'node:url';
const AQUI = path.dirname(fileURLToPath(import.meta.url)), P = path.resolve(process.argv[2] || 'paulista'), VER = process.argv.includes('--ver'), PADRAO = process.argv.includes('--padrao'), F = path.join(P, 'js/life.js');
if (!fs.existsSync(F)){ console.error('Não achei ' + F); process.exit(1); } let s = fs.readFileSync(F, 'utf8'); const ja = s.includes('criaRuaDoJogo');
const T = [
  ['entrada', 'export function makeLife(scene, GU, atmos){', (m) => "// rua viva (campo/sistemas)\nconst RUA_M = new URLSearchParams(location.search).get('rua') __LIGA__ ? await import('./rua/jogo.js?v=__V__') : null;\n\n" + m + '\n  const RUA = RUA_M && RUA_M.criaRuaDoJogo();'],
  ['elenco de carros', '  const veh = [];\n  {', () => '  const veh = RUA ? RUA.veiculos() : [];\n  if (!RUA){'],
  ['carros prontos', 'const carsReady = makeCars(scene, veh).then((c) => { cars = c;', () => 'const carsReady = makeCars(scene, veh).then(async (c) => { cars = c; if (RUA) await RUA.prepara({ cars: c, JAN, MUNDO, corredor: { zMax, cLo, iA, iB, rota }, hora: () => horaCena ? horaCena() : { h: 15, dia: 3 }, pessoas: () => people });'],
  ['quem anda o carro', 'if (!c.fora) c.x += c.dir * c.v * dt; if (!c.fora){ const rel', () => 'if (!c.fora && !RUA) c.x += c.dir * c.v * dt; if (!c.fora && !RUA){ const rel'],
  ['rumo do farol', 'ux = c.fora ? c.ux : c.dir, uz = c.fora ? c.uz : 0,', () => 'ux = c.fora ? c.ux : (c.rux ?? c.dir), uz = c.fora ? c.uz : (c.ruz ?? 0),'],
  ['quantas pessoas', 'const NP = 300,', () => 'const NP = RUA ? RUA_M.GENTE : 300,'],
  ['duplas', 'for (let i = 2; i < NP; i++) if (i % 11 === 5){', () => 'for (let i = 2; i < NP; i++) if (!RUA && i % 11 === 5){'],
  ['elenco de gente', "pedMesh.userData.part = 'pedestres';\n  }", (m) => m + '\n  if (RUA) RUA.elenco(peds);'],
  ['quantos na rua', '    if (nAtivos < 0 || tVida < 6) nAtivos = alvoPessoas();', () => '    if (RUA) nAtivos = RUA.n; else if (nAtivos < 0 || tVida < 6) nAtivos = alvoPessoas();'],
  ['volta da janela', "if (p.v > 0 && !segue && !(p.caiT > 0)){ const rel", () => 'if (!RUA && p.v > 0 && !segue && !(p.caiT > 0)){ const rel'],
  ['quem anda a pessoa', 'else { p.parado = p.paraT > 0;\n        if (p.v > 0 && !p.parado){', () => 'else { p.parado = p.paraT > 0;\n        if (!RUA && p.v > 0 && !p.parado){'],
  ['rosto', 'if (p.parado || p.olha !== undefined){ const nat', () => 'if (p.parado || (p.olha !== undefined && !RUA)){ const nat'],
  ['jogador assume', 'tomar(c){ if (c.fora) return;', (m) => m + ' if (RUA) RUA.toma(c);'],
  ['carro volta', 'devolver(c, mao){', (m) => m + ' if (RUA) return RUA.devolve(c, mao);'],
  ['passo', '      const ph = phase(t);\n      camAtual = cam;', () => "      const ph = phase(t);\n      if (RUA) RUA.passo(congela ? 0 : dt, t, cam, { hora: horaCena, chuva: Math.min(1, U.rain.value), jogador: jog });\n      camAtual = cam;"],
  ['rua para os pedestres', 'temp: tempAgora ? tempAgora() : 22 }), peleLiberada)', () => 'temp: tempAgora ? tempAgora() : 22 }), peleLiberada, RUA)'],
  ['para quem mede', '    vehicles: veh,', (m) => '    rua: RUA,\n' + m] ];
const FC = path.join(P, 'js/cars.js'), CARRO = 'if (ponta >= 1) continue;'; let sc = fs.readFileSync(FC, 'utf8');      // cars.js: carro fora de vista não é desenhado. `oculto` só existe com a rua nova
const FP = path.join(P, 'js/people.js'); let sp = fs.readFileSync(FP, 'utf8');
const FD = path.join(P, 'js/dirigir.js'); let sd = fs.readFileSync(FD, 'utf8');
if (!ja){ const falta = []; const V = (s.match(/shared\.js\?v=(\d+)/) || [0, '64'])[1]; for (const [nome, de, para] of T){ const n = s.split(de).length - 1; if (n !== 1){ falta.push(`${nome}${n ? ` (aparece ${n} vezes)` : ''}`); continue; } s = s.replace(de, () => para(de).replaceAll('__V__', V).replaceAll('__LIGA__', PADRAO ? "!== 'velha'" : "=== 'nova'")); }
  if (sc.split(CARRO).length === 2) sc = sc.replace(CARRO, 'if (ponta >= 1 || c.oculto) continue;'); else falta.push('corte dos carros fora de vista (cars.js)');
  // people.js: entrega a placa de vídeo à rua, que prepara na carga o que só apareceria na primeira batida
  for (const [nome, de, para] of [
    ['preparo na carga', 'usar(renderer, camera){ usar({ renderer, camera }); }', 'usar(renderer, camera){ if (rua) rua.placa(renderer, camera, scene, THREE.WebGLRenderTarget); usar({ renderer, camera }); }'],
    ['entrada dos pedestres', 'export async function makePeople(scene, peds, contexto, liberaPele){', 'export async function makePeople(scene, peds, contexto, liberaPele, rua = null){'] ]) if (sp.split(de).length === 2) sp = sp.replace(de, () => para); else falta.push(nome + ' (people.js)');
  // dirigir.js: a fumaça do motor nascia no meio da batida; com a rua nova ela já nasce pronta, para ser compilada na carga
  { const de = 'fum = null, apagou'; if (sd.split(de).length === 2) sd = sd.replace(de, () => "fum = life.rua ? (() => { const f = new Particulas(scene, { fumaca: 300, cacos: 1, faiscas: 1 }); for (const o of [f.f.o, f.x.o, f.c]) o.layers.set(1); return f; })() : null, apagou"); else falta.push('fumaça pronta (dirigir.js)'); }
  if (falta.length){ console.error('NÃO GRAVEI NADA. O jogo mudou nestes trechos: ' + falta.join('; ') + '.\nAvise o Sistemas no mural, com a versão do jogo.'); process.exit(1); }
  const C = path.join(P, 'js/.confere-rua.mjs'); fs.writeFileSync(C, s); try { execFileSync('node', ['--check', C], { stdio: 'pipe' }); } catch (e){ console.error('NÃO GRAVEI NADA: o life.js ficaria com erro de sintaxe.\n' + String(e.stderr).slice(0, 400)); process.exitCode = 1; } finally { fs.unlinkSync(C); } if (process.exitCode) process.exit(1); }
if (ja && PADRAO && s.includes("get('rua') === 'nova'")){ s = s.replace("get('rua') === 'nova'", "get('rua') !== 'velha'"); if (!VER) fs.writeFileSync(F, s); console.log('A rua viva passou a vir ligada.'); }
if (VER){ console.log(ja ? 'A rua já está ligada.' : `Tudo no lugar: ${T.length} trocas em life.js, 1 em cars.js e 2 em people.js, 1 em dirigir.js.`); process.exit(0); }
const R = path.join(P, 'js/rua'), v = (s.match(/shared\.js\?v=(\d+)/) || [0, '64'])[1], leva = (de, para) => fs.writeFileSync(para, fs.readFileSync(de, 'utf8').replace(/from '(\.\/[a-z0-9]+\.js)'/g, `from '$1?v=${v}'`)); fs.mkdirSync(R, { recursive: true }); for (const f of ['base', 'mapa', 'transito', 'rotina', 'reacoes', 'ritmo', 'denuncia', 'policia', 'roubo', 'armas', 'avenida', 'cidade', 'ligar']) leva(path.join(AQUI, f + '.js'), path.join(R, f + '.js')); leva(path.join(AQUI, 'jogo/jogo.js'), path.join(R, 'jogo.js')); for (const f of ['carros', 'extras']) fs.writeFileSync(path.join(R, f + '.json'), JSON.stringify(JSON.parse(fs.readFileSync(path.join(AQUI, '../carros/catalogo', f + '.json'), 'utf8')))); if (!ja){ fs.writeFileSync(F, s); fs.writeFileSync(FC, sc); fs.writeFileSync(FP, sp); fs.writeFileSync(FD, sd); }
console.log(ja ? 'A rua já estava ligada: atualizei js/rua/.' : `Rua viva ligada: ${T.length} trocas em life.js, 1 em cars.js, 2 em people.js, 1 em dirigir.js e a pasta js/rua/. ${PADRAO ? 'Já vem ligada; ?rua=velha volta à de antes.' : 'Abra com ?rua=nova.'}`);
