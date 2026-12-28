// chapa-jogo.js: a lataria do Dano dentro do js/cheio.js do jogo. O jogo continua dono do desenho, da luz da rua, da pintura e das peças que soltam; daqui sai só a chapa amassando de verdade e a tinta lascada.
//   const D = afina(await leCheio(...), info);                 // na carga: malha com aresta curta onde amassa, mesmo formato de D
//   S.k = lataria(D, info);  S.k.aplica(golpes, novo);          // no lugar de casca(). Mesmo { g, aplica, libera }
//   S.k.avanca(ms)                                             // a cada quadro: até 'ms' de conta, para a batida não travar o quadro
//   vestePint(material)                                        // pintura do Materiais + vinco, lasca, fundo e metal
// Eixos do jogo: +X frente, +Z direita, x = 0 no meio do comprimento. Do ateliê: +Z frente, +X esquerda.
import * as THREE from 'three';
import { prepara } from '../malha.js';
import { Graos } from '../particulas.js';
import { Dano } from '../dano.js';
import { GLSL } from '../materiais.js';
import { materialFresta } from './fresta.js';
export { materialFresta };
export { ponteirosVivos, poePainel, andaPainel } from './painel.js';
import { afina, termina, desempacota, nomeDe, paraJogo3 } from './abre.js';
export { afina };
import { uTiro } from './tiro-jogo.js';
import { Fumo } from '../fumo.js';
import { Particulas } from '../particulas.js';
import { uCede, VERT_CEDE } from './vidro-jogo.js';
export { vidroVivo, cuidaVidro } from './vidro-jogo.js';
export { tiroNoCarro, queimaNo, poeTirosNo, vestePneu, desceRoda, E_PNEU } from './tiro-jogo.js';
const lim = (x, a, b) => x < a ? a : x > b ? b : x;

// ---------- abrir um modelo sem prender o jogo
let W = null, nW = 0, tW = 0; const espera = new Map();
function trabalhador(){ if (W === null) try { W = new Worker(new URL('./d_abre.js' + new URL(import.meta.url).search, import.meta.url), { type: 'module' }); W.onmessage = ({ data: d }) => { const e = espera.get(d.n); espera.delete(d.n); if (e) d.erro ? e[1](new Error(d.erro)) : e[0](d.pac); }; W.onerror = (e) => { W = false; for (const x of espera.values()) x[1](new Error('Worker: ' + (e.message || 'não abriu'))); espera.clear(); }; } catch (e){ W = false; } return W; }
/** O que afina(await leCheio(url), info, vaos) devolvia, feito fora da linha principal. O arquivo é baixado aqui, porque a prévia desvia o fetch da página. */
export async function abreCarro(info, url, urlVaos, leCheio){ const [b, vaos] = await Promise.all([fetch(url).then((r) => { if (!r.ok) throw new Error(r.status + ' ' + url); return r.arrayBuffer(); }), fetch(urlVaos).then((r) => r.ok ? r.json() : null).catch(() => null)]);
  if (trabalhador()) try { clearTimeout(tW); const n = ++nW, { rodas, pivos, len, larg, alt } = info, pac = await new Promise((ok, no) => { espera.set(n, [ok, no]); W.postMessage({ n, b, info: { rodas, pivos, len, larg, alt }, vaos }, [b]); setTimeout(() => { if (espera.delete(n)) no(new Error('Worker: demorou')); }, 60000); }); tW = setTimeout(() => { if (W && !espera.size){ W.terminate(); W = null; } }, 20000); return desempacota(pac); } catch (e){ console.warn('Modelo cheio sem Worker:', info.id, e.message); }
  return termina(afina(await leCheio(url), info, vaos)); }
let t0 = 0;
/** await vez(): se a fatia já gastou ms, espera o próximo quadro. É o que mantém cada pedaço do carregamento pequeno. */
export const vez = (ms = 3) => performance.now() - t0 < ms ? null : new Promise((ok) => { let f = 0; const v = () => { if (f) return; f = 1; t0 = performance.now(); ok(); }; requestAnimationFrame(() => setTimeout(v, 0)); setTimeout(v, 80); });

// o mesmo Dano do visor, sem as partes que no jogo são de outro dono (mecânica, peça que solta, vidro e luz)
class Chapa extends Dano { _prende(g){ this._base2(g); } _vidro(){} _luz(){} _carga(){} _depois(){} murcha(){}
  // cada pancada vê o carro com as peças que ele tinha naquela hora; assim refazer a lista dá a mesma dobra
  _anda(g, f){ const n = g.num ?? (g.num = this.num || 0); for (const [k, em] of this.saidas || []) this.pecas[k].est = n >= em ? 'fora' : 'presa'; super._anda(g, f); } }
/** clone() do THREE passa o userData por JSON (com as texturas dentro): 8 a 28 ms por carro. Aqui ele só é repassado. */
export const clona = (m) => { const u = m.userData; m.userData = {}; const c = m.clone(); m.userData = u; c.userData = { ...u }; return c; };
/** Textura para a placa sem decodificar a imagem na linha principal: o arquivo vira ImageBitmap por fora, entra só no envio, e a imagem original volta. */
export async function enviaTextura(renderer, t){ const i = t.image; let b = null; if (typeof HTMLImageElement !== 'undefined' && i instanceof HTMLImageElement && !t.premultiplyAlpha) try { b = await createImageBitmap(await (await fetch(i.currentSrc || i.src)).blob(), { imageOrientation: t.flipY ? 'flipY' : 'from-image', premultiplyAlpha: 'none', colorSpaceConversion: 'none' }); if (b.width !== i.width || b.height !== i.height) b = null; } catch (e){ b = null; }
  await vez(1); if (!b){ renderer.initTexture(t); return; } const f = t.flipY, s = t.source; s.data = b; t.flipY = false; try { renderer.initTexture(t); } finally { s.data = i; t.flipY = f; b.close(); } }

/** A lataria própria de um carro. lataria() faz de uma vez; latariaAosPoucos() faz a mesma coisa em fatias. */
export function lataria(D, info){ const it = fazLataria(D, info); let r; do r = it.next(); while (!r.done); return r.value; }
export async function latariaAosPoucos(D, info){ const it = fazLataria(D, info); for (;;){ await vez(); const r = it.next(); if (r.done) return r.value; } }
function* fazLataria(D, info){ const cz = D.cz || 0, S = prepara(D.mod), g = new THREE.BufferGeometry(), A = {}; for (const [k, t] of [['position', 3], ['normal', 3], ['aRep', 4], ['aDan', 4], ['aRis', 3], ['dTinta', 1]]){ A[k] = new THREE.BufferAttribute(new Float32Array(D.geo.attributes[k].array), t).setUsage(THREE.DynamicDrawUsage); g.setAttribute(k, A[k]); yield; } for (const k of ['uv', 'borda']) g.setAttribute(k, D.geo.attributes[k]); g.setIndex(D.geo.index);
  const k = {}, p = {}, sobe = (nome, n, t) => A[nome].addUpdateRange(n[0] * t, n[1] * t);
  for (const [nome, o] of S.pecas){ const f = [o.ini, o.n], K = k[nome] = { o, leve: true, mats: [], P: new Float32Array(o.P0), N: new Float32Array(o.N0), rep: new Float32Array(o.n * 4), dan: new Float32Array(o.n * 4), ris: new Float32Array(o.n * 3), ext: new Float32Array(o.n * 3), G: new Float32Array(o.ng * 3) }; for (let i = 0; i < o.n; i++) K.dan[i * 4 + 3] = o.borda[i]; p[nome] = { userData: {} };
    const passa = { position: () => paraJogo3(K.P, A.position.array, o.ini, o.n, cz), normal: () => paraJogo3(K.N, A.normal.array, o.ini, o.n, 0), aRep: () => { const R = A.aRep.array; for (let i = 0; i < o.n; i++) R[(o.ini + i) * 4 + 3] = K.rep[i * 4 + 3]; }, aDan: () => A.aDan.array.set(K.dan, o.ini * 4), aRis: () => paraJogo3(K.ris, A.aRis.array, o.ini, o.n, 0) }; passa.aDan(); const at = {}; for (const e in passa) at[e] = { set needsUpdate(x){ passa[e](); sobe(e, f, A[e].itemSize); A[e].needsUpdate = true; } }; K.geo = { attributes: at, dispose(){} }; yield; }
  const carro = { mod: D.mod, F: D.mod.ficha, p, junta: { k, vidros: {} }, rodas: [], lamp: [], quebradas: {} }, ch = new Chapa(carro, { semente: 1 + (info.iDano || 0), pelicula: false });
  const de = (g) => ({ p: [-g.z, g.y, g.x + cz], d: [-g.dz, g.dy, g.dx] });
  ch.saidas = [];
  return { g, chapa: ch, propria: true, feitos: 0,
    // a peça saiu do carro: termina a pancada em curso e depois não amassa mais com ele
    saiu(chave, em){ const n = nomeDe(chave); if (ch.pecas[n] && !ch.saidas.some((s) => s[0] === n)) ch.saidas.push([n, em]); },
    aplica(golpes, novo, ja = false){ const orig = novo; novo = { ...novo }; for (const e of ['x', 'y', 'z', 'dx', 'dy', 'dz', 'fundo', 'raio', 'tinta']) novo[e] = Math.round((novo[e] || 0) * 1e3) / 1e3;      /* no milímetro, como o carro guardado: a volta dá a mesma dobra */ const q = de(novo), nf = ch.fila.length; ch.num = golpes.indexOf(orig); if (novo.fundo > 0){ const larg = Math.max(.24, (novo.raio - .26 - novo.fundo * 1.1) * 2), emPe = Math.abs(novo.dy) > .7; ch.bate({ ...q, dv: 1 + novo.fundo / .032, fundo: novo.fundo, forma: emPe ? 'chao' : larg < .42 ? 'poste' : larg > 1.15 ? 'parede' : 'caixa', larg: larg < .42 ? .28 : larg, alt: 1.1, imediato: ja }); if (ch.fila.length > nf) ch.fila[ch.fila.length - 1].num = ch.num; } else { const lado = Math.abs(q.d[0]) > .6; ch.raspa({ ...q, vt: novo.vt || (lado ? [0, 0, 1] : [1, 0, 0]), larg: novo.raio * 3.2, alt: novo.raio * .9, forca: lim(novo.tinta, .2, .8) }); } return { mexeu: 1, maior: novo.fundo }; },
    // uma pancada só começa quando a anterior acabou: é o que faz o carro guardado voltar com a mesma dobra. Com fila grande, cada uma anda mais depressa. ja = quantas entram de uma vez (carro devolvido)
    segue(golpes, ja = 0, ms = 4){ while (this.feitos < golpes.length && this.avanca(ms, Math.min(8, golpes.length - this.feitos) / 60)){ const i = this.feitos++; this.aplica(golpes, golpes[i], i < ja); if (i >= ja) ms *= .6; } },
    // a batida entra em fatias: devolve true quando não há mais nada a fazer
    avanca(ms = 4, dt = 1 / 60){ if (!ch.fila.length) return true; ch._ate = performance.now() + ms; while (ch.fila.length){ const g = ch.fila[0]; g.t += dt; const f = lim(g.t / g.T, 0, 1); ch._anda(g, 1 - (1 - f) * (1 - f)); if (!g.pronto) break; ch.fila.shift(); } return !ch.fila.length; },
    libera(){ g.dispose(); } }; }

// pintura do Materiais (criaPintura) com o estrago de perto por cima. Chamar antes de naRua()
export function vestePint(m){ if (m.userData._dano) return m; const ob = m.onBeforeCompile, ck = m.customProgramCacheKey, comum = GLSL.FRAG_COMUM.replace('uniform mat3 normalMatrix; ', ''), poe = (s, a, b) => { if (!s.includes(a)) throw new Error('vestePint: não achei ' + a); return s.replace(a, b); };
  const uT = uTiro(); m.defines = { ...m.defines, DANO: 1, CHAPA: 1, DUREZA: '1.' }; m.onBeforeCompile = (s, r) => { ob.call(m, s, r); Object.assign(s.uniforms, uT); s.fragmentShader = s.fragmentShader.replace(/\{ float lb = max\(\.0018[^}]*\}/, '');      // a beira escurecida de pintura.js era o remendo do vão; com a fita ela virava mancha tremida ao lado da linha
    s.vertexShader = poe(poe(s.vertexShader, '#include <common>', '#include <common>' + GLSL.VERT_COMUM), '#include <begin_vertex>', '#include <begin_vertex>' + GLSL.VERT);
    let f = poe(s.fragmentShader, 'void main() {', comum + '\nvoid main() {'); f = poe(f, '#include <normal_fragment_maps>', '#include <normal_fragment_maps>\n' + GLSL.NORMAL + GLSL.TINTA); f = poe(f, '#include <clearcoat_normal_fragment_maps>', '#include <clearcoat_normal_fragment_maps>\n#ifdef USE_CLEARCOAT\nif (vDan.x + vDan.y + vEst > .01) clearcoatNormal = normal;\n#endif'); f = poe(f, 'material.clearcoatF0 = vec3(pinF0);\n#endif', 'material.clearcoatF0 = vec3(pinF0);\n#endif' + GLSL.APLICA); s.fragmentShader = f; };
  m.customProgramCacheKey = () => 'dano3' + ck.call(m); m.userData._dano = 1; m.userData.uTiro = uT; return m; }

// vidro do Materiais (vidro.js, vidroDaPeca) com trinca. tipo 1 = laminado: teia nos pontos de m.userData.uTrin; tipo 0 = temperado estourado: sobram só os dentes na moldura.
// Chamar depois de vidroDaPeca() e antes de naRua()
export function vesteTeia(m, laminado = 1){ const ob = m.onBeforeCompile, ck = m.customProgramCacheKey, comum = GLSL.FRAG_COMUM.replace('uniform mat3 normalMatrix; ', ''), poe = (s, a, b) => { if (!s.includes(a)) throw new Error('vesteTeia: não achei ' + a); return s.replace(a, b); }, u = { uTrin: { value: [0, 1, 2, 3].map(() => new THREE.Vector4()) }, uEst: { value: new THREE.Vector4(laminado ? 1 : 2, laminado, 0, 0) }, uMinA: { value: .1 }, ...uTiro() }, uC = uCede();
  m.defines = { ...m.defines, DANO: 1 }; m.onBeforeCompile = (s, r) => { ob.call(m, s, r); Object.assign(s.uniforms, u, laminado ? uC : {}); s.vertexShader = poe(poe(s.vertexShader, '#include <common>', '#include <common>' + GLSL.VERT_COMUM + (laminado ? '\nuniform vec4 uFolha; uniform vec2 uCede;' : '')), '#include <begin_vertex>', '#include <begin_vertex>' + GLSL.VERT + (laminado ? VERT_CEDE : ''));
    let f = poe(s.fragmentShader, 'void main() {', comum + GLSL.VIDRO_COMUM + '\nvoid main() {'); f = poe(f, '#include <normal_fragment_maps>', '#include <normal_fragment_maps>\n' + GLSL.VIDRO_N);
    f = poe(f, 'diffuseColor.a=clamp(al,0.,1.); }', `{ float qT = clamp(max(gTr*.85, gPo), 0., 1.); outgoingLight = mix(outgoingLight, vec3(.70, .76, .76)*(.045 + difusa*1.5) + spec*.35, qT); al = max(al, max(gTr*.80, gPo*.93)); } diffuseColor.a=clamp(al,0.,1.); }`); s.fragmentShader = f; };
  m.customProgramCacheKey = () => 'teia3' + laminado + ck.call(m); m.userData = { ...m.userData, uTrin: u.uTrin, uTiro: u, uCede: laminado ? uC : null }; return m; }

// ---------- vidro na regra das peças (js/solta.js)
// para-brisa é laminado: a pancada soma teias em q.trin ([x, y, z, raio], até 4, eixos do jogo) e ele fica no lugar. Só sai, inteiro, quando a coluna entra mais de 14 cm nele.
// A coluna que entra faz a folha ceder para dentro (q.alvo) e ela fica pendurada; só cai se já estava pendurada e leva outra forte, ou se a frente entrou mais de 34 cm nela
// Devolve 0 = nada, 1 = trincou ou cedeu, 3 = saiu
export function laminado(q, info, g, forca){ const p = q.p, dx = Math.max(p.a[0] - g.x, 0, g.x - p.b[0]), dy = Math.max(p.a[1] - g.y, 0, g.y - p.b[1]), dz = Math.max(p.a[2] - g.z, 0, g.z - p.b[2]), d = Math.hypot(dx, dy * .7, dz), f = forca * (1 - .75 * lim(d / ((g.raio || .3) + .9), 0, 1.33)), entrou = Math.max(0, g.fundo - d);
  q.coluna = Math.max(q.coluna || 0, entrou); const ja = q.alvo || 0; if (forca > 6 && (q.coluna > .34 || (ja > .8 && entrou > .08))) return 3; if (q.coluna > .09 && forca > 6) q.alvo = Math.max(ja, lim((q.coluna - .06) / .22, .15, 1)); if (g.fundo <= 0 || (f < 5.4 && entrou < .025)) return (q.alvo || 0) > ja ? 1 : 0; const T = q.trin || (q.trin = []), alto = p.b[1] - p.a[1], y = lim(g.y, p.a[1] + alto * (.18 + .3 * ((g.s || 0) % 1)), p.b[1] - alto * .15), z = lim(g.z + ((g.s || 0) % .3 - .15), p.a[2] * .8, p.b[2] * .8), t = [p.b[0] + (p.a[0] - p.b[0]) * (y - p.a[1]) / alto, y, z, lim(.16 + f * .045 + entrou * 2, .2, 1.15)].map((v) => Math.round(v * 1e3) / 1e3);
  const v = T.find((k) => Math.hypot(k[1] - t[1], k[2] - t[2]) < .22); if (v){ if (t[3] <= v[3] + .02) return 0; v[3] = t[3]; } else if (T.length < 4) T.push(t); else { const m = T.reduce((a, b) => b[3] < a[3] ? b : a); if (m[3] >= t[3]) return 0; T[T.indexOf(m)] = t; } return 1; }
// vidro temperado que estoura: grãos que caem da própria folha e ficam no chão. const G = criaGraos(scene, groundH);  G.estoura(cars, c, chave, vel);  G.quadro(dt)
export function criaGraos(cena, chao, { n = 5000, material } = {}){ const G = new Graos(cena, n); G.chao = chao; if (material) G.m.material = material(G.m.material); G.m.layers.set(1); G.m.userData.part = 'carros'; const ce = new THREE.Vector3(), M = new THREE.Matrix4();
  return { m: G.m, quadro: (dt) => G.quadro(dt), get vivos(){ return G.vivos.length; }, estoura(cars, c, chave, vel, dens = 1500){ const K = cars.corte(c.model, 0), g = cars.geometria(c.model, 0); let i = K ? K.pecas.findIndex((p) => p.t + (p.l || '') === chave) : -1, n0 = 0; const Mc = c.fis || c._M; if (i < 0 || !Mc) return 0; M.copy(Mc); ce.set(0, .8, 0).applyMatrix4(M); [g.op, g.vi].forEach((h, k) => { if (!h || !K.ids[k]) return; const L = []; K.ids[k].forEach((v, t) => { if (v === i + 1) L.push(t); }); if (L.length) n0 += G.espalha(h.attributes.position, h.index, L, M, ce, [vel[0], .2, vel[1]], dens); }); return n0; } }; }

// ---------- carro guardado: tudo o que a rua fez nele, em texto curto. A lataria não é gravada ponto a ponto: grava-se a lista de pancadas, e ela refaz a mesma dobra
//   const s = guarda(c);  localStorage ou o seu salvamento;  devolve(c, s, cars.corte(c.model))
const mm = (v) => Math.round((v || 0) * 1e3), un = (v) => v / 1e3;
export function guarda(c){ const G = c.golpes || [], fortes = G.filter((g) => g.fundo > 0), leves = G.filter((g) => !(g.fundo > 0)).sort((a, b) => b.tinta - a.tinta).slice(0, 90), fica = new Set([...fortes, ...leves]), p = {}, nova = [0]; for (const g of G) nova.push(nova[nova.length - 1] + (fica.has(g) ? 1 : 0));      // nova[i]: que número a pancada i passa a ter
  for (const k in c.pecas || {}){ const q = c.pecas[k]; if (!q.est && q.vida >= 1 && !(q.trin && q.trin.length)) continue; p[k] = [q.est, mm(q.vida), mm(q.a), q.lado || 0]; if (q.trin && q.trin.length) p[k].push(q.trin.map((t) => t.map(mm))); if (q.coluna) p[k][5] = mm(q.coluna); if (q.alvo) p[k][7] = mm(q.alvo); if (q.em !== undefined) p[k][6] = nova[Math.min(q.em, G.length)]; }
  return JSON.stringify({ v: 1, g: G.filter((g) => fica.has(g)).map((g) => { const o = [g.x, g.y, g.z, g.dx, g.dy, g.dz, g.fundo, g.raio, g.tinta, g.s].map(mm); if (g.vt) o.push(...g.vt.map(mm)); return o; }), p, m: c.mec ? c.mec.salva() : c.mecGuardada || null, ...(c.tiros ? { t: [c.tiros.f, c.tiros.b].map((l) => l.map((q) => q.slice(0, 3).map(mm))) } : {}), s: [mm(c.dirt), mm(c.age)] }); }
// devolve true se conseguiu. Texto estragado não derruba o jogo: o carro sai como está. Sem c.mec ainda, a mecânica fica em c.mecGuardada para quem a criar
export function devolve(c, texto, corte){ let o; try { o = JSON.parse(texto); } catch (e){ return false; } if (!o || o.v !== 1 || !Array.isArray(o.g)) return false; const G = []; for (const q of o.g){ if (!Array.isArray(q) || q.length < 10 || !q.every(Number.isFinite)) return false; const g = { x: un(q[0]), y: un(q[1]), z: un(q[2]), dx: un(q[3]), dy: un(q[4]), dz: un(q[5]), fundo: un(q[6]), raio: un(q[7]), tinta: un(q[8]), s: un(q[9]) }; if (q.length >= 13) g.vt = [un(q[10]), un(q[11]), un(q[12])]; G.push(g); }
  c.golpes = G; c.golpesJa = G.length; c.lataNova = (c.lataNova || 0) + 1; c.danoV = (c.danoV || 0) + 1; if (corte){ c.pecas = {}; for (const p of corte.pecas) if (p.vale){ const k = p.t + (p.l || ''), s = o.p && o.p[k]; c.pecas[k] = { t: p.t, l: p.l, vida: s ? un(s[1]) : 1, est: s ? s[0] : 0, a: s ? un(s[2]) : 0, w: 0, lado: s ? s[3] : 0, p, ...(s && s[4] ? { trin: s[4].map((t) => t.map(un)) } : {}), ...(s && s[5] ? { coluna: un(s[5]) } : {}), ...(s && s[7] ? { alvo: un(s[7]), cede: un(s[7]), dito: un(s[7]) } : {}), ...(s && Number.isFinite(s[6]) ? { em: s[6] } : {}) }; } }
  c.tiros = null; if (Array.isArray(o.t) && o.t.length === 2 && o.t.every((l) => Array.isArray(l) && l.length <= 12 && l.every((q) => Array.isArray(q) && q.length === 3 && q.every(Number.isFinite)))) c.tiros = { f: o.t[0].map((q) => [...q.map(un), .0045]), b: o.t[1].slice(0, 8).map((q) => [...q.map(un), .0045]), id: 'g' + (c.lataNova || 0), v: 1 };
  c.pecasV = (c.pecasV || 0) + 1; if (o.s){ c.dirt = un(o.s[0]); c.age = un(o.s[1]); } if (o.m){ if (c.mec) c.mec.abre(o.m); else c.mecGuardada = o.m; } return true; }

// ---------- vapor, fumaça, fogo, faísca do aro e sulco no asfalto, com a luz da rua. U = uniformes de js/shared.js
export function fumoDaRua(cena, { chao, U }){ const P = new Particulas(cena, { fumaca: 380, cacos: 90, faiscas: 220, graos: 1, chao, base: new URL('./fumo/', import.meta.url).href }); for (const o of [P.f.o, P.x.o, P.c, P.sulco.o, P.graos.m]) o.layers.set(1); P.f.o.userData.part = P.x.o.userData.part = P.c.userData.part = 'carros'; const p = new THREE.Vector3(), MA = new THREE.Matrix4();
  P.aro = (c, info, v, dt) => { const m = c.mec, a = Math.hypot(v[0], v[2]); let forte = 0; if (!m || !m.efeito.aro) return 0; for (let i = 0; i < 4; i++){ const k = m.efeito.aro[i], r = info.rodas[i]; if (a < 1.2 || !m.est.roda[i] || m.est.pneu[i] >= .15){ P.sulco.solta(c, i); continue; } p.set(r[0], .02, r[2]).applyMatrix4(c.fis); p.y = chao(p.x, p.z) + .02;
      if (m.est.banda[i] > .02 && m.est.banda[i] < .93 && Math.random() < dt * a * 1.1) P.cacos(p, [v[0] * .5, 1.5, v[2] * .5], 1 + (Math.random() * 3 | 0), [.012, .012, .012], .05, .08); if (k > .05){ forte = Math.max(forte, k * Math.min(1, a / 14)); const n = dt * a * 9 * k; for (let j = Math.random(); j < n; j++) P.faisca(p, [v[0] * .55, 0, v[2] * .55], 1); P.sulco.risca(c, i, p, v, k); } else P.sulco.solta(c, i); } return forte; };
  // t = o modelo cheio deste carro, se houver (cars.cheios[..].t): dá a malha para achar as frestas
  P.motor = (c, info, v, dt, t = null) => { const m = c.mec, e = m.efeito, F = e.fumaca; if (e.fogo){ const D = t && t.D, S = D && D.mod.preparado, la = S && t.lataDe && t.lataDe(c), q = c.pecas && c.pecas.capo; MA.set(0, 0, 1, -(D ? D.cz || 0 : 0), 0, 1, 0, 0, -1, 0, 0, 0, 0, 0, 0, 1).premultiply(c.fis); P.incendio.passo(c, { S: S || null, F: S ? D.mod.ficha : null, k: la ? la.chapa.k : null, capo: { ang: q ? q.a || 0 : 0, fora: !!q && q.est >= 3 }, M: MA, fora: la ? (n) => la.chapa.saidas.some((x) => x[0] === n) : null, v, q: m.fogo ? m.fogo.q : .5, dt, motorAtras: !!(m.notas && m.notas.motorAtras), padrao: { xF: info.rodas[0][0], len: info.len, larg: info.larg, alt: info.alt, raio: info.rodas[0][3], motorAtras: !!(m.notas && m.notas.motorAtras) } }); } else if (F.q > .02){ p.set(info.rodas[0][0] + .15, info.alt * .56, 0).applyMatrix4(c.fis); P.fumaca(p, v, F.tipo, F.q, dt); } };
  P.anda = (dt, alt) => { const d = U.day.value, s = U.sunCol.value, m = Math.max(s.r, s.g, s.b, .001), a = U.amb.value, k = Math.min(1.5, m) * .9; P.f.luz.sol = U.sunDir.value.toArray(); P.f.luz.cor = [s.r / m * k, s.g / m * k, s.b / m * k]; P.f.luz.amb = [a.r * 1.3 + .035 + d * .20, a.g * 1.3 + .033 + d * .21, a.b * 1.3 + .034 + d * .23]; if (U.wind) P.f.vento = [U.wind.value.x * .22, U.wind.value.y * .22]; P.sulco.luz = .25 + .75 * d; P.quadro(dt, alt); }; return P; }
