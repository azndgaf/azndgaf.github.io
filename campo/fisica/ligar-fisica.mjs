// Encaixa a física de hoje no jogo com um comando. Confere tudo antes; se um trecho mudou, diz qual e não grava NADA.
//   node campo/fisica/ligar-fisica.mjs PASTA/paulista              grava
//   node campo/fisica/ligar-fisica.mjs PASTA/paulista --ver        só confere
//   ... --sem-engasgo  não põe os consertos de desempenho da batida (mexem em cheio.js, cars.js, d_chapa.js, env.js e obra/js/carga.js, que são de outros)
//   ... --por-cima     copia mesmo se alguém tiver mexido num f_*.js no jogo
// O que faz: 1) js/f_*.js com os módulos de hoje (corpo.js com encosta.js, masp.js); 2) assets/carros/fisica.json com a calibração e o jeito de cada carro;
// 3) com o MASP novo ligado, e só com ele: rampas, esquinas e balizadores do MASP. Pode rodar antes ou depois de ligar.mjs (Luz) e ligar-masp.mjs (Obra), e quantas vezes quiser.
import fs from 'node:fs'; import path from 'node:path'; import { execFileSync } from 'node:child_process'; import { fileURLToPath } from 'node:url'; import { infoDoPronto } from './pronto.js'; import { ficha } from './fichas.js';
const AQUI = path.dirname(fileURLToPath(import.meta.url)), arg = process.argv.slice(2), P = path.resolve(arg.find((a) => !a.startsWith('--')) || 'paulista'), VER = arg.includes('--ver'), falta = [], sai = new Map(), avisos = [];
const le = (f) => { if (sai.has(f)) return sai.get(f); try { return fs.readFileSync(path.join(P, f), 'utf8'); } catch { return null; } };
if (le('js/dirigir.js') === null){ console.error(`${P} não parece a pasta paulista do jogo (não achei js/dirigir.js).`); process.exit(1); }
if (le('assets/carros/carros.json') === null) falta.push('assets/carros/carros.json: não existe (a pasta é uma prévia sem os assets? rode sobre a paulista inteira)');
const V = (le('js/dirigir.js').match(/shared\.js\?v=(\d+)/) || [])[1]; if (!V) falta.push('js/dirigir.js: número da versão nos imports (shared.js?v=NN)');

// ---- 1) módulos: a raiz é o que o jogo chama ou vai chamar; o resto vem pelos imports
const modulos = new Set(), junta = (n) => { if (modulos.has(n)) return; modulos.add(n); for (const m of fs.readFileSync(path.join(AQUI, n + '.js'), 'utf8').matchAll(/from '\.\/([\w-]+)\.js'/g)) junta(m[1]); }; ['ponte-jolt', 'corpo', 'moto', 'entrega', 'pronto', 'masp'].forEach(junta);
const doJogo = (s) => s.replace(/(['"])\.\/f_([\w-]+)\.js(?:\?v=\d+)?\1/g, "'./$2.js'"), paraJogo = (s) => s.replace(/from '\.\/([\w-]+)\.js'/g, (_, m) => `from './f_${m}.js?v=${V}'`);
const git = (...a) => { try { return execFileSync('git', ['-C', AQUI, ...a], { encoding: 'utf8', maxBuffer: 1 << 26, stdio: ['ignore', 'pipe', 'ignore'] }); } catch { return null; } };
for (const m of modulos){ const f = `js/f_${m}.js`, novo = paraJogo(fs.readFileSync(path.join(AQUI, m + '.js'), 'utf8')), velho = le(f); if (velho === novo) continue;
  if (velho !== null && !arg.includes('--por-cima')){ // o que está no jogo tem de ser uma versão que a Física publicou; senão alguém consertou algo lá e eu apagaria
    const limpo = doJogo(velho), hist = git('log', '--format=%h', '--', m + '.js'); if (hist === null || !hist.trim()) falta.push(`${f}: não consegui comparar com o histórico do git (rode de dentro do repositório, ou use --por-cima)`); else if (!hist.trim().split('\n').some((h) => git('show', `${h}:./${m}.js`) === limpo)) falta.push(`${f}: foi mexido no jogo; traga a mudança para campo/fisica/${m}.js ou use --por-cima`); }
  sai.set(f, novo); }

// ---- 2) fisica.json: carro que o jogo já tem usa a medida do modelo que está NO JOGO (é o que se vê encostar); os outros prontos vão junto, para quando o modelo chegar
const L = (f) => JSON.parse(fs.readFileSync(path.join(AQUI, '..', f), 'utf8')), cat = L('carros/catalogo/carros.json'), cal = L('fisica/calibrado.json'), noJogo = JSON.parse(le('assets/carros/carros.json') || '[]'), fis = {};
const USA = ['id', 'nome', 'ano', 'tipo', 'classe', 'motor', 'motorizacao', 'massa', 'massa_uso', 'cv', 'rpm_cv', 'torque', 'rpm_torque', 'rpm_max', 'reducao', 'tracao', 'marchas', 'automatico', 'abs', 'esp', 'cx', 'blocante', 'zero_a_cem', 'final_kmh', 'pneu', 'medidas_mm', 'roda', 'xm'];
for (const n of fs.readdirSync(path.join(AQUI, '../carros/prontos')).filter((n) => n.endsWith('.json')).sort()){ const j = L('carros/prontos/' + n), c = cat.find((x) => x.id === j.id); if (!c){ avisos.push(`${j.id}: pronto sem ficha no catálogo, ficou de fora`); continue; } if (!cal[j.id]){ avisos.push(`${j.id}: sem calibração, ficou de fora (node testes/calibra.mjs ${j.id})`); continue; }
  const g = noJogo.find((x) => x.id === j.id); if (g){ const r = g.rodas, k = ['roda_f_e', 'roda_f_d', 'roda_t_e', 'roda_t_d']; if (!r || r.length !== 4 || !(r[0][2] < 0 && r[1][2] > 0 && r[0][0] > r[2][0])) { falta.push(`assets/carros/carros.json: a ordem das rodas de ${j.id} mudou`); continue; }
    const dif = Math.abs(j.rodas.roda_f_e.centro[0] - -r[0][2]); if (dif > .005) avisos.push(`${j.id}: o modelo no jogo tem a roda ${Math.round(dif * 1000)} mm para dentro do modelo novo; usei a do jogo`); Object.assign(j, { len: g.len, larg: g.larg, alt: g.alt, centro_z: g.centroZ ?? j.centro_z }); k.forEach((q, i) => { j.rodas[q] = { ...j.rodas[q], centro: [-r[i][2], r[i][1], r[i][0]], raio: r[i][3] }; }); }
  const i = infoDoPronto(c, j, cal), o = Object.fromEntries(USA.filter((q) => i.catalogo[q] !== undefined).map((q) => [q, i.catalogo[q]])); if (c.motorizacao === undefined) delete o.motorizacao; const { cru, ...aj } = i.ajuste;
  const a = ficha(i.catalogo, i.ajuste), b = ficha(o, aj), num = (f) => JSON.stringify([f.massa, f.h, f.k, f.c, f.arb, f.marchas, f.motor, f.CdA, f.bitola, f.R, f.vira, f.lento, f.classe, f.tracao, f.respira]); if (num(a) !== num(b)) falta.push(`${j.id}: a ficha resumida não dá o mesmo carro (campo novo em fichas.js? ponha em USA)`); fis[j.id] = { catalogo: o, ajuste: aj }; }
for (const id in JSON.parse(le('assets/carros/fisica.json') || '{}')) if (!fis[id]) falta.push(`assets/carros/fisica.json: o jogo tem ${id} e eu não tenho`);
{ const t = JSON.stringify(fis); if (le('assets/carros/fisica.json') !== t) sai.set('assets/carros/fisica.json', t); }

// ---- 3) trechos por texto
const troca = (f, nome, marca, re, fn) => { const s = le(f); if (s === null){ falta.push(`${f}: não existe`); return; } if (s.includes(marca)) return; const n = typeof re === 'string' ? s.split(re).length - 1 : (s.match(new RegExp(re.source, re.flags.replace('g', '') + 'g')) || []).length; if (n !== 1){ falta.push(`${f}: ${nome} (${n ? n + ' trechos iguais' : 'o trecho mudou'})`); return; } sai.set(f, s.replace(re, fn)); };
troca('js/shared.js', 'altura do piso (groundH)', 'ligaAltura', 'export function groundH(x, z){\n', () => `// altura(x, z, y): quem conhece um trecho melhor corrige a altura y daqui (campo/fisica/masp.js)
let ALTURA = null; export const ligaAltura = (f) => { ALTURA = f; };
export function groundH(x, z){ const y = groundH0(x, z); return ALTURA ? ALTURA(x, z, y) : y; }
function groundH0(x, z){
`);
troca('js/main.js', 'começo da cena (makeAtmosphere)', '__maspFisica', /^const atmos = makeAtmosphere\(/m, (m) => `// física do MASP novo (campo/fisica/masp.js): só quando o MASP novo está ligado
if (window.__limpou){ const [F, S] = await Promise.all([import('./f_masp.js?v=${V}'), import('./shared.js?v=${V}')]); S.boxes.push(...F.caixasDoMasp([])); S.ligaAltura(F.alturaMasp); window.__maspFisica = F; }
` + m);
troca('js/dirigir.js', 'chão do carro (troncos, em monta())', '__maspFisica', /^    for \(const t of trees\) mundo\.cilindro\(/m, (m) => `    if (window.__maspFisica && mundo.fis) window.__maspFisica.poeMasp(mundo.fis.ter);      // rampas e esquinas redondas do MASP novo\n` + m);

// ---- 4) física de sempre (veiculo.js): a roda procurava chão também em cima de outro carro. Na batida ela "pisava" no capô e a suspensão erguia o carro, que ficava parado de bico no ar. Camada 3: só enxerga o que é parado
troca('js/veiculo.js', 'camadas de colisão', 'new Jolt.ObjectLayerPairFilterTable(4)', 'new Jolt.ObjectLayerPairFilterTable(3);', () => 'new Jolt.ObjectLayerPairFilterTable(4); f.EnableCollision(0, 3);');
troca('js/veiculo.js', 'mapa das camadas', 'new Jolt.BroadPhaseLayerInterfaceTable(4, 2)', 'new Jolt.BroadPhaseLayerInterfaceTable(3, 2);', () => 'new Jolt.BroadPhaseLayerInterfaceTable(4, 2); bp.MapObjectToBroadPhaseLayer(3, new Jolt.BroadPhaseLayer(1));');
troca('js/veiculo.js', 'tabela das camadas', 'VsBroadPhaseLayerFilterTable(bp, 2, f, 4)', 'VsBroadPhaseLayerFilterTable(bp, 2, f, 3)', () => 'VsBroadPhaseLayerFilterTable(bp, 2, f, 4)');
troca('js/veiculo.js', 'roda que procura o chão', 'VehicleCollisionTesterCastCylinder(3, .05)', 'VehicleCollisionTesterCastCylinder(1, .05)', () => 'VehicleCollisionTesterCastCylinder(3, .05)');

// ---- 5) batida e entrada em cena sem tranco. Medidas em campo/fisica/ENGASGO.md. São arquivos de outros donos: se um trecho mudou, avisa e segue sem ele (nunca barra a física). --sem-engasgo desliga
if (!arg.includes('--sem-engasgo')){
  const leve = (...a) => { const n = falta.length; if (le(a[0]) === null) return; if (a[1] === 'carro escondido' && !le(a[0]).includes('c.oculto')) return; troca(...a); while (falta.length > n) avisos.push('conserto de desempenho pulado: ' + falta.pop()); };
  // cada peça do carro detalhado refazia a conta do tamanho da malha INTEIRA (73 mil vértices, umas 60 peças por pancada). O tamanho é um só; amassar mexe no máximo 35 cm
  leve('js/cheio.js', 'peças do carro detalhado', 'g.boundingSphere = D.geo.boundingSphere', 'g.setIndex(new THREE.BufferAttribute(I, 1)); return g; };', () => 'g.setIndex(new THREE.BufferAttribute(I, 1)); if (!D.geo.boundingSphere) D.geo.computeBoundingSphere(); g.boundingSphere = D.geo.boundingSphere; return g; };');
  // vidro quebrado: a teia e os dentes eram compilados no instante da pancada. Agora entram no aquecimento do carro, junto com os vidros e a pintura da peça que voa
  leve('js/cheio.js', 'aquecimento do vidro quebrado', 'const _frio = []', "const rt = new THREE.WebGLRenderTarget(4, 4), antes = renderer.getRenderTarget(); let pr = null;", (m) => `const _frio = []; for (const m of [S.meus.teia, S.meus.dentes]) if (m && S.malhas[0]){ const x = new THREE.Mesh(S.malhas[0].geometry, m); x.frustumCulled = false; x.layers.set(1); x.renderOrder = 3; S.raiz.add(x); _frio.push(x); } ` + m);
  leve('js/cheio.js', 'fim do aquecimento', 'for (const x of _frio) x.removeFromParent()', 'rt.dispose(); S.larga(); pode = true; }', () => 'for (const x of _frio) x.removeFromParent(); rt.dispose(); S.larga(); pode = true; treina(); }');
  // primeira pancada de cada modelo: as contas que só se fazem uma vez (normal macia de cada chapa) saem do quadro da batida. Bate numa lataria de mentira, em fatias; e deixa uma lataria pronta por modelo que está perto
  leve('js/cheio.js', 'lataria pronta', 'function treina()', 'const lata = (c) => { let k = latas.get(c); if (!k){ latas.set(c, k = lataria(D, info));', () => `let reserva = null, treinou = false; const guardaUma = () => { if (treinou && !reserva) reserva = lataria(D, info); };
  async function treina(){ const espera = () => new Promise((r) => setTimeout(r, 40)); await espera(); try { const L = lataria(D, info), hl = info.len / 2, hw = info.larg / 2, G = [[hl, 0, -1, 0], [-hl, 0, 1, 0], [0, hw, 0, -1], [0, -hw, 0, 1]].map(([x, z, dx, dz], i) => ({ x, y: .6, z, dx, dy: 0, dz, fundo: .12, raio: .9, s: i, tinta: .3 })); await espera(); for (let n = 0; n < 900 && L.feitos < 4; n++){ L.segue(G.slice(0, L.feitos + 1), 0, 3); await espera(); } for (let n = 0; n < 300 && !L.avanca(3); n++) await espera(); L.libera(); } catch (e){ console.warn('treino da lataria:', e); } treinou = true; }
  const lata = (c) => { let k = latas.get(c); if (!k){ latas.set(c, k = reserva || lataria(D, info)); reserva = null;`);
  leve('js/cheio.js', 'carro novo na vaga', 'setTimeout(guardaUma', 'if (S.dono !== c){ S.dono = c;', (m) => m + ' setTimeout(guardaUma, 300);');
  // separar as peças percorria os 100 mil triângulos uma vez por peça solta. A lista por peça é feita uma vez por modelo
  leve('js/cheio.js', 'separar as peças', 'const porPeca = ', 'const reparte = (p, quer, pai, L) => { const F = {}; for (let t = 0; t < p.I.length; t += 3){ const k = D.K[p.I[t]]; if (!quer(k, p)) continue; const m = qual(p.mat, k); (F[m] || (F[m] = [])).push(p.I[t], p.I[t + 1], p.I[t + 2]); } for (const m in F) L.push(poeM(aliasa(new Uint32Array(F[m])), matDe(m), pai)); };',
    () => `const porPeca = (p) => { if (p._k) return p._k; const M = new Map(); for (let t = 0; t < p.I.length; t += 3){ const k = D.K[p.I[t]]; let l = M.get(k); if (!l) M.set(k, l = []); l.push(p.I[t], p.I[t + 1], p.I[t + 2]); } return p._k = [...M].map(([k, l]) => [k, new Uint32Array(l)]); };
      const reparte = (p, quer, pai, L) => { const F = {}; for (const [k, I] of porPeca(p)){ if (!quer(k, p)) continue; const m = qual(p.mat, k); (F[m] || (F[m] = [])).push(I); } for (const m in F){ let n = 0; for (const I of F[m]) n += I.length; const T = new Uint32Array(n); n = 0; for (const I of F[m]){ T.set(I, n); n += I.length; } L.push(poeM(aliasa(T), matDe(m), pai)); } };`);
  // o miolo (forro, banco) empurrado pela chapa só parava entre uma peça e outra: até 60 ms aqui numa peça grande
  leve('js/d_chapa.js', 'miolo em fatias, chapa', 'varre(P,a,b,c2,p1);if((i-r.start)%768===765)yield', 'varre(o.P0,a,b,c2,p0),varre(P,a,b,c2,p1)}yield}', () => 'varre(o.P0,a,b,c2,p0),varre(P,a,b,c2,p1);if((i-r.start)%768===765)yield}yield}');
  leve('js/d_chapa.js', 'miolo em fatias, forro', 'if((i-r.start)%384===381)yield;let a=o.idx[i],b=o.idx[i+1],c2=o.idx[i+2],bom=0', 'let a=o.idx[i],b=o.idx[i+1],c2=o.idx[i+2],bom=0', (m) => 'if((i-r.start)%384===381)yield;' + m);
  // lataria vista de longe: todas as pancadas pendentes entravam no mesmo quadro. Agora param em 3 ms e continuam no seguinte
  leve('js/cars.js', 'pancadas pendentes de longe', '_t0 > 3) break', 'for (; L.feitos < c.golpes.length; L.feitos++) for (const im of [L.op, L.vi]) if (im) im.k.aplica(c.golpes, c.golpes[L.feitos]);', () => 'for (const _t0 = performance.now(); L.feitos < c.golpes.length; L.feitos++){ if (performance.now() - _t0 > 3) break; for (const im of [L.op, L.vi]) if (im) im.k.aplica(c.golpes, c.golpes[L.feitos]); }');
  // a rua viva esconde carro atrás da câmera (c.oculto) e a marca podia ficar presa num carro que virou corpo de verdade: o carro do jogador sumia, só o motorista aparecia
  leve('js/cars.js', 'carro escondido', '(c.oculto && !c.din)', 'if (ponta >= 1 || c.oculto) continue;', () => 'if (ponta >= 1 || (c.oculto && !c.din)) continue;');
  // reflexo do céu, refeito a cada 20 s: compilava o mesmo material de novo toda vez. Um gêmeo que nunca some o mantém pronto
  leve('js/env.js', 'reflexo do céu', "name: 'PMREM.Background'", 'const pm = new THREE.PMREMGenerator(renderer);', (m) => `{ const g = new THREE.Mesh(new THREE.BoxGeometry(), new THREE.MeshBasicMaterial({ name: 'PMREM.Background', side: THREE.BackSide, depthWrite: false, depthTest: false })); g.scale.setScalar(0); g.frustumCulled = false; g.renderOrder = -9; es.add(g); }\n  ` + m);
  // MASP novo: o aquecimento compilava para a tela, e o jogo desenha numa imagem interna; o material nascia de novo no primeiro quadro em que o museu aparecia. Rode por último: ligar-masp.mjs copia a pasta obra/ de novo
  if (!/setRenderTarget\(\w+\); ?\w* ?=? ?(await )?renderer\.compileAsync/.test(le('obra/js/carga.js') || '')) leve('obra/js/carga.js', 'aquecimento do MASP', 'renderer.setRenderTarget(rt); pr = renderer.compileAsync(scene, camera)', 'try { await renderer.compileAsync(scene, camera); } finally {', () => 'const rt = new THREE.WebGLRenderTarget(4, 4), antes = renderer.getRenderTarget(); let pr; try { renderer.setRenderTarget(rt); pr = renderer.compileAsync(scene, camera); } finally { renderer.setRenderTarget(antes); } try { await pr; } finally { rt.dispose();');
}

for (const a of avisos) console.log('aviso: ' + a);
if (falta.length){ console.error('NÃO GRAVEI NADA. Não bate:\n  ' + falta.join('\n  ')); process.exit(1); }
if (VER){ console.log(sai.size ? `confere, ${sai.size} arquivos mudariam: ${[...sai.keys()].join(', ')}` : 'confere, já está tudo ligado'); process.exit(0); }
// tudo ou nada: escreve ao lado e só troca quando todos couberam no disco
const feitos = []; try { for (const [f, s] of sai){ const d = path.join(P, f) + '.novo'; feitos.push(d); fs.writeFileSync(d, s); } } catch (e){ for (const d of feitos) fs.rmSync(d, { force: true }); console.error('NÃO GRAVEI NADA: ' + e.message); process.exit(1); }
for (const d of feitos) fs.renameSync(d, d.slice(0, -5));
console.log(sai.size ? `física ligada (v${V}): ${[...sai.keys()].join(', ')}\ncarros com ficha nova: ${Object.keys(fis).join(', ')}. Teste: ?teste=carro&fisica=nova` : 'já estava tudo ligado, nada mudou');
