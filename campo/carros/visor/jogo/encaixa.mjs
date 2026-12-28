// Põe o dano dentro do jogo. Lê os arquivos do Dev, troca só os trechos abaixo e grava no mesmo lugar. Se um trecho mudou, para e diz qual, sem gravar nada.
//   node campo/carros/visor/jogo/encaixa.mjs paulista/js        (feito sobre a v64; rodar uma vez por versão, em arquivos ainda sem o encaixe)
import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url';
const J = process.argv[2], AQ = path.dirname(fileURLToPath(import.meta.url)); if (!J) throw new Error('diga a pasta js do jogo'); const F = {}, le = (n) => F[n] ??= fs.readFileSync(path.join(J, n), 'utf8');
const V = (le('cheio.js').match(/\?v=(\w+)/) || [])[1], troca = (n, a, b) => { const s = le(n), k = s.split(a).length - 1; if (k !== 1) throw new Error(`${n}: achei ${k} vezes, esperava 1: ${a.slice(0, 120)}`); F[n] = s.replace(a, () => b); };
if (le('cheio.js').includes('d_chapa.js')) throw new Error('já está encaixado: use os arquivos originais da versão');

// ---------- cheio.js: lataria, para-brisa em teia, dente de vidro, porta que leva o vidro, peça solta com a mesma dobra
const C = 'cheio.js';
troca(C, `import { casca } from './dano.js?v=${V}';`, `import { afina, lataria, vestePint, vesteTeia } from './d_chapa.js?v=${V}';`);
troca(C, 'const D = await leCheio(`assets/carros/${info.id}.c.pac`)', 'const D = afina(await leCheio(`assets/carros/${info.id}.c.pac`), info)');
troca(C, 'const lampDe =', `const latas = new WeakMap(), nomesD = D.pecas, caixaD = nomesD.map(() => [9, 9, 9, -9, -9, -9]);      // a lataria é do carro, não da vaga: trocar de vaga não refaz a conta
  { const P = D.geo.attributes.position.array; for (let i = 0; i < D.K.length; i++){ const b = caixaD[D.K[i]]; for (let e = 0; e < 3; e++){ b[e] = Math.min(b[e], P[i * 3 + e]); b[e + 3] = Math.max(b[e + 3], P[i * 3 + e]); } } }
  // quem vai junto quando a porta ou a tampa mexe: o vidro e o retrovisor dela
  const vai = nomesD.map((n, k) => { const m = /^(portaF|portaT|tampa)(-?\\d)?$/.exec(n); if (!m) return []; const b = caixaD[k]; return nomesD.map((q, i) => i).filter((i) => { const c = caixaD[i], x = (c[0] + c[3]) / 2, z = (c[2] + c[5]) / 2; return m[1] === 'tampa' ? nomesD[i] === 'vT' : (nomesD[i].startsWith('vL') || (m[1] === 'portaF' && nomesD[i].startsWith('retro'))) && Math.sign(z) === +m[2] && x > b[0] && x < b[3]; }); });
  const doGrupo = (k, est) => new Set([k, ...vai[k].filter((i) => est(i) < 3)]);
  const lampDe =`);
const pint = `naRua(criaPintura({ tipo: 'metalica', cor: 0xb9bcbe, frente: 'x', borda: true, golpes: true, rodas: [info.rodas[0][0], info.rodas[0][1], info.rodas[2][0], info.rodas[2][1]], raioRoda: info.rodas[0][3] + .03 }, tp))`;
troca(C, 'const pint = ' + pint, 'const pint = fazPint()');
troca(C, '  function vaga(){', `  const fazPint = () => ${pint.replace('naRua(criaPintura(', 'naRua(vestePint(criaPintura(').replace(/\)\)$/, ')))')};
  const cores = (pint, c) => { const P = pint.userData.pintura; pint.color.setHex(c.col).multiplyScalar(.8); pint.metalness = c.metal ? .66 : 0; pint.roughness = c.metal ? .40 : .52; pint.specularIntensity = c.metal ? 1 : .1; P.floco.value = c.metal ? .55 : 0; P.flop.value = c.metal ? .62 : 0; P.sujeira.value = c.dirt * .55; P.poeira.value = c.dirt * .4; P.risco.value = c.age * .3; P.lascado.value = c.age * .35; };
  function vaga(){`);
troca(C, "const meus = { pintura: pint, vidro: vid('vidro'),", "const teia = naRua(vesteTeia(vidroDaPeca(M.vidro, paraEles, {}, true), 1)), dentes = naRua(vesteTeia(vidroDaPeca(M.vidro, paraEles, {}, true), 0)), meus = { pintura: pint, teia, dentes, vidro: vid('vidro'),");
troca(C, "for (const a of ['position', 'normal', 'uv', 'borda', 'dTinta'])", "for (const a of ['position', 'normal', 'uv', 'borda', 'dTinta', 'aRep', 'aDan', 'aRis'])");
{ const s = le(C), a = s.indexOf('      for (const p of D.partes){ if (p.cofre && !capo) continue;'), b = s.indexOf(' S.pv = c.pecasV || 0; }', a); if (a < 0 || b < 0) throw new Error('cheio.js: não achei o miolo de monta()');
  F[C] = s.slice(0, a) + `      const junto = new Set(); E.forEach((e, k) => { if (e === 1 || e === 2) for (const i of vai[k]) if (E[i] < 3) junto.add(i); }); const kF = nomes.indexOf('vF'), trin = E[kF] === 0 && c.pecas && c.pecas.vF && c.pecas.vF.trin && c.pecas.vF.trin.length, qual = (mat, k) => mat !== 'vidro' ? mat : k === kF && trin ? 'teia' : E[k] === 3 && k !== kF && S.k ? 'dentes' : mat;
      const reparte = (p, quer, pai, L) => { const F = {}; for (let t = 0; t < p.I.length; t += 3){ const k = D.K[p.I[t]]; if (!quer(k, p)) continue; const m = qual(p.mat, k); (F[m] || (F[m] = [])).push(p.I[t], p.I[t + 1], p.I[t + 2]); } for (const m in F) L.push(poeM(aliasa(new Uint32Array(F[m])), matDe(m), pai)); };
      for (const p of D.partes){ if (p.cofre && !capo && !S.k) continue; if (separa || (trin && p.mat === 'vidro')) reparte(p, (k) => (!E[k] && !junto.has(k)) || (E[k] === 3 && p.mat === 'vidro' && k !== kF && S.k && /^v/.test(nomes[k])), raiz, S.malhas); else S.malhas.push(poeM(aliasa(p.I), matDe(p.mat), raiz)); }
      E.forEach((e, k) => { if (e !== 1 && e !== 2) return; const g = new THREE.Group(), G = doGrupo(k, (i) => E[i]); g.matrixAutoUpdate = false; raiz.add(g); const L = []; for (const p of D.partes) reparte(p, (q) => G.has(q), g, L); S.soltas.push({ g, L, chave: nomeChave(nomes[k]) }); });
      if (trin) teia.userData.uTrin.value.forEach((v, i) => { const t = c.pecas.vF.trin[i]; if (t) v.set(...t); else v.set(0, 0, 0, 0); });` + s.slice(b); }
troca(C, 'S.feitos = 0; S.pv = -1; if (S.k){ S.k = null; S.geo.dispose(); } S.geo = D.geo;', 'S.k = latas.get(c) || null; S.lata = c.lataNova; S.pv = -1; S.geo = S.k ? S.k.g : D.geo;');
troca(C, 'S.poe = (c, Mc, luz) => {', 'S.poe = (c, Mc, luz) => { if (S.dono === c && S.lata !== c.lataNova){ latas.delete(c); S.dono = null; }      // carro devolvido da garagem: lataria do zero');
{ const s = le(C), a = s.indexOf('if (S.feitos < G.length){ if (!S.k){ S.k = casca('), fim = 't.needsUpdate = true; }', b = s.indexOf(fim, a); if (a < 0 || b < 0) throw new Error('cheio.js: não achei a parte da casca');
  F[C] = s.slice(0, a) + `if ((S.k ? S.k.feitos : 0) < G.length){ if (!S.k){ S.k = lata(c); S.geo = S.k.g; S.pv = -1; } S.k.segue(G, c.golpesJa || 0, 4); } else if (S.k) S.k.avanca(4);` + s.slice(b + fim.length); }
troca(C, '  const vagas = [vaga(), vaga()];', `  const lata = (c) => { let k = latas.get(c); if (!k){ latas.set(c, k = lataria(D, info)); for (const n in c.pecas || {}) if (c.pecas[n].em !== undefined) k.saiu(n, c.pecas[n].em); } return k; };
  // peça que voa: a mesma chapa que estava no carro, com a mesma dobra, tinta lascada e risco. Divide a memória com a lataria do carro, então só custa o índice
  let deSolta = null; const pintSolta = new Map();
  function peca(c, chave){ const k = nomesD.indexOf(chave); if (k < 0 || !vagas.some((s) => s.dono === c)) return null; const L = lata(c), P = L.g.attributes.position.array, est = (i) => (c.pecas && c.pecas[nomesD[i]] || { est: 0 }).est, G = doGrupo(k, est), a0 = [9, 9, 9], b0 = [-9, -9, -9], fora = new THREE.Group(), geos = [];
    for (const i of G) if (i !== k && c.pecas && c.pecas[nomesD[i]]) c.pecas[nomesD[i]].est = 4;      // foi junto com a porta
    deSolta ||= { vidro: naRua(vidroDaPeca(M.vidro, paraEles, {}, true)), lente: naRua(vidroDaPeca(M.lente, paraEles, {}, true)), lanterna: naRua(vidroDaPeca(M.lanterna, paraEles, {}, true)), lente_re: naRua(vidroDaPeca(M.lente_re, paraEles, {}, true)), refletor: naRua(refletorDaPeca(M.refletor, { uPeca: { value: paraEles } })) };
    const cc = c.col + (c.metal ? 'm' : 'l'); if (!pintSolta.has(cc)){ const m = fazPint(); cores(m, c); pintSolta.set(cc, m); }
    const teia = chave === 'vF' && c.pecas.vF.trin ? naRua(vesteTeia(vidroDaPeca(M.vidro, paraEles, {}, true), 1)) : null; if (teia) c.pecas.vF.trin.forEach((t, i) => teia.userData.uTrin.value[i].set(...t));
    for (const p of D.partes){ if (p.cofre) continue; const f = []; for (let t = 0; t < p.I.length; t += 3) if (G.has(D.K[p.I[t]])) f.push(p.I[t], p.I[t + 1], p.I[t + 2]); if (!f.length) continue; for (const v of f) for (let e = 0; e < 3; e++){ const x = P[v * 3 + e]; if (x < a0[e]) a0[e] = x; if (x > b0[e]) b0[e] = x; }
      const g = new THREE.BufferGeometry(); for (const a of ['position', 'normal', 'uv', 'borda', 'dTinta', 'aRep', 'aDan', 'aRis']) g.setAttribute(a, L.g.attributes[a]); g.setIndex(new THREE.BufferAttribute(new Uint32Array(f), 1)); geos.push(g); const x = new THREE.Mesh(g, p.mat === 'pintura' ? pintSolta.get(cc) : p.mat === 'vidro' && teia ? teia : deSolta[p.mat] || comum(p.mat)); x.frustumCulled = false; x.layers.set(1); x.userData.part = 'carros'; x.renderOrder = x.material.transparent ? 3 : 0; x.matrixAutoUpdate = false; fora.add(x); }
    if (!geos.length) return null; const ce = a0.map((v, e) => (v + b0[e]) / 2), meia = a0.map((v, e) => (b0[e] - v) / 2), um = new THREE.Vector3(1, 1, 1); for (const x of fora.children) x.matrix.makeTranslation(-ce[0], -ce[1], -ce[2]); fora.matrixAutoUpdate = false; scene.add(fora); const em = (c.golpes || []).length; for (const i of G){ L.saiu(nomesD[i], em); if (c.pecas && c.pecas[nomesD[i]]) c.pecas[nomesD[i]].em = em; }
    return { centro: ce, meia, im: fora, poe(p, q){ fora.matrix.compose(p, q, um); fora.matrixWorldNeedsUpdate = true; }, tira(){ scene.remove(fora); for (const g of geos) g.dispose(); if (teia) teia.dispose(); } }; }
  const vagas = [vaga(), vaga()];`);
troca(C, 'return { vagas, aquece,', 'return { vagas, peca, aquece,');

// ---------- cars.js: a peça que voa vem da lataria de perto quando o carro está nela
troca('cars.js', 'function pecaSolta(c, chave){ ', 'function pecaSolta(c, chave){ for (const X of cheios) if (X.k === c.model){ const r = X.t.peca(c, chave); if (r) return r; } ');

// ---------- solta.js: para-brisa laminado, vidro lateral e traseiro em grão no chão
const S = 'solta.js';
troca(S, `import { TIPOS } from './pecas.js?v=${V}';`, `import { TIPOS } from './pecas.js?v=${V}';\nimport { laminado, criaGraos } from './d_chapa.js?v=${V}';`);
troca(S, `import { THREE, groundH } from`, `import { THREE, groundH, lit } from`);
troca(S, 'if (q.est === 3) continue; const dx', "if (q.est >= 3) continue; if (q.t === 'vF'){ const r = laminado(q, info, g, forca); if (r === 1){ c.pecasV = (c.pecasV || 0) + 1; mudou.push([k, q]); } else if (r === 3){ q.est = 3; mudou.push([k, q]); } continue; } const dx");
troca(S, 'const livres = [], ruidos = [];', 'const graos = criaGraos(scene, groundH, { material: (m) => { lit(m); return m; } }); const livres = [], ruidos = [];');
troca(S, "if (q.est !== 3){ ruidos", "if (q.t === 'vF' && q.est === 0){ estilhaca(c, q, vel[0], vel[1]); continue; } if (q.est !== 3){ ruidos");
troca(S, "if (TIPOS[q.t].vidro) estilhaca(c, q, vel[0], vel[1], q.t === 'lanterna'); else", "if (q.t === 'vT' || q.t === 'vL'){ const n = graos.estoura(cars, c, k, vel); if (!n) estilhaca(c, q, vel[0], vel[1]); else ruidos.push({ tipo: 'vidro', x: c.x, z: c.z, f: Math.min(2, n / 400) }); } else if (TIPOS[q.t].vidro && q.t !== 'vF') estilhaca(c, q, vel[0], vel[1], q.t === 'lanterna'); else");
troca(S, "n = q.t === 'vF' ? 60 :", "n = q.t === 'vF' ? 14 :");
troca(S, 'if (!m) return; const J = mundo.J, h = m.meia, peso = TIPOS[q.t].kg,', 'if (!m){ if (TIPOS[q.t].vidro) estilhaca(c, q, vel[0], vel[1]); return; } const J = mundo.J, h = m.meia, peso = TIPOS[q.t].kg || 12,');
troca(S, '    passo(dt, mundo, cars, dins, perto){\n', '    passo(dt, mundo, cars, dins, perto){ graos.quadro(Math.min(dt, .05));\n');

// ---------- dirigir.js: carro devolvido da garagem recebe de volta a mecânica que tinha
{ const s = le('dirigir.js'), m = /const m = d\.c\.mec \|\| \(d\.c\.mec = (criaMecanica\(\{.*?\}\))\); m\.bate\(/.exec(s); if (!m) throw new Error('dirigir.js: não achei criaMecanica em sofre()'); F['dirigir.js'] = s.replace(m[0], () => 'const m = fazMec(d); m.bate(');
  troca('dirigir.js', '  function sofre(d, g, forca, larg){', `  function fazMec(d){ const info = d.info; if (!d.c.mec) d.c.mec = ${m[1]}; if (d.c.mecGuardada){ d.c.mec.abre(d.c.mecGuardada); d.c.mecGuardada = null; } return d.c.mec; }\n  function sofre(d, g, forca, larg){`);
  troca('dirigir.js', 'const m = d.c.mec; if (!m) continue; if (d.fis.dano', 'if (d.c.mecGuardada) fazMec(d); const m = d.c.mec; if (!m) continue; if (d.fis.dano'); }

for (const n in F) fs.writeFileSync(path.join(J, n), F[n]); fs.copyFileSync(path.join(AQ, 'pronto/d_chapa.js'), path.join(J, 'd_chapa.js')); console.log(`encaixado na v${V}: ${Object.keys(F).join(', ')} e d_chapa.js`);
