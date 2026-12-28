// Materiais do carro pelo NOME usado no ateliê. Superfície sem direção própria (plástico, tecido, metal fundido) entra por projeção triplanar em metros,
// então funciona mesmo onde o modelo está sem UV; pneu, disco, placa, mostrador e lentes usam UV.
import * as THREE from 'three';
import { criaPintura, texturasPintura, vestePintura, CORES, pinturaDaRua } from './pintura.js?v=67';
import { criaVidro, vidroDaPeca, criaRefletor, refletorDaPeca, criaHalo } from './vidro.js?v=67';

export const EPOCAS = { // conjunto de interior por época: tecido = lateral do banco, tecido2 = miolo
  '80_popular': { tecido: 'tecido/veludo', tecido2: 'tecido/veludo', painel: 'plastico/painel_couro', mostrador: 'painel_80' },
  '80_esportivo': { tecido: 'tecido/veludo', tecido2: 'tecido/xadrez', painel: 'plastico/painel_couro', mostrador: 'painel_80' },
  '2000': { tecido: 'tecido/pontilhado', tecido2: 'tecido/pontilhado', painel: 'plastico/painel_couro', mostrador: 'painel_2000' },
  '2014': { tecido: 'tecido/malha_preta', tecido2: 'tecido/pontilhado', painel: 'plastico/painel_areia', mostrador: 'painel_2014' },
  '2026': { tecido: 'tecido/couro_liso', tecido2: 'tecido/couro_perfurado', painel: 'plastico/soft_touch', mostrador: 'painel_2026' },
};
const _t = {}; let _indice = null; const esperas = [];
export const pronto = async () => { await Promise.all(esperas); };
export async function abre(base = './') { _indice ??= await (await fetch(base + 'indice.json')).json(); return _indice; }
export function textura(base, nome, suf, { longe = false, repete = true, anisotropia = 8 } = {}) {
  const u = base + (longe ? '512/' : '') + nome + (suf ? '_' + suf : '') + '.webp', ch = u + repete; if (_t[ch]) return _t[ch]; let ok; esperas.push(new Promise(r => ok = r));
  const x = new THREE.TextureLoader().load(u, ok, undefined, () => { console.error('falta ' + u); ok(); }); x.colorSpace = suf === 'cor' || suf === 'luz' ? THREE.SRGBColorSpace : THREE.NoColorSpace; x.wrapS = x.wrapT = repete ? THREE.RepeatWrapping : THREE.ClampToEdgeWrapping; x.anisotropy = anisotropia; return _t[ch] = x;
}
/** Material por UV. A textura cobre o UV 0..1 inteiro. */
export function porUV(base, nome, o = {}, prop = {}) {
  const f = (s) => textura(base, nome, s, o), a = (_indice[nome] || {}).arquivos || []; const m = new THREE.MeshPhysicalMaterial({ map: a.includes('cor') ? f('cor') : null, normalMap: a.includes('normal') ? f('normal') : null, ...prop }); if (a.includes('orm')) { m.roughnessMap = m.metalnessMap = m.aoMap = f('orm'); m.roughness = prop.roughness ?? 1; m.metalness = prop.metalness ?? 1; m.aoMapIntensity = .8; } return m;
}
/** Material triplanar em metros no espaço do carro. tinta multiplica a cor; rug multiplica a rugosidade. */
export function triplanar(base, nome, o = {}, prop = {}) {
  const f = (s) => textura(base, nome, s, o), M = _indice[nome].metros, e = o.escala || 1; const m = new THREE.MeshPhysicalMaterial({ roughness: 1, metalness: 1, ...prop });
  const u = { uPeca: { value: new THREE.Matrix4() }, uM: { value: new THREE.Vector2(1 / (M[0] * e), 1 / (M[1] * e)) }, tC: { value: f('cor') }, tN: { value: f('normal') }, tO: { value: f('orm') }, uNf: { value: o.normal ?? 1 } }; m.userData._tri = u;
  m.onBeforeCompile = (s) => { Object.assign(s.uniforms, m.userData._tri);
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vPt, vNt; uniform mat4 uPeca;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvPt=(uPeca*vec4(position,1.)).xyz; vNt=normalize(mat3(uPeca)*normal);');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>
      varying vec3 vPt, vNt; uniform vec2 uM; uniform float uNf; uniform sampler2D tC, tN, tO; uniform mat3 normalMatrix; vec3 tW; vec2 tA, tB, tD;
      vec3 trS(sampler2D t){ return texture2D(t,tA).rgb*tW.x + texture2D(t,tB).rgb*tW.y + texture2D(t,tD).rgb*tW.z; }
      vec2 trI(vec2 c){ vec3 n=texture2D(tN,c).rgb*2.-1.; return n.xy/max(n.z,.25); }`)
      .replace('#include <map_fragment>', 'tW=pow(abs(normalize(vNt)),vec3(8.)); tW/=(tW.x+tW.y+tW.z); tA=vPt.zy*uM; tB=vPt.xz*uM+vec2(.41,.17); tD=vPt.xy*uM+vec2(.23,.0); diffuseColor.rgb*=trS(tC); vec3 tOrm=trS(tO);')
      .replace('#include <roughnessmap_fragment>', 'float roughnessFactor=clamp(roughness*tOrm.g,0.,1.);').replace('#include <metalnessmap_fragment>', 'float metalnessFactor=metalness*tOrm.b;')
      .replace('#include <normal_fragment_maps>', '{ vec2 a=trI(tA), b=trI(tB), d=trI(tD); vec3 q=vec3(0.,a.y,a.x)*tW.x+vec3(b.x,0.,b.y)*tW.y+vec3(d.x,d.y,0.)*tW.z; normal=normalize(normal+normalize(normalMatrix*q+1e-6)*length(q)*uNf); }')
      .replace('#include <aomap_fragment>', '{ float ambientOcclusion=mix(1.,tOrm.r,.8); reflectedLight.indirectDiffuse*=ambientOcclusion; reflectedLight.indirectSpecular*=mix(1.,ambientOcclusion,.7); }'); };
  m.customProgramCacheKey = () => 'triplanar1'; return m;
}
const L = (r, g, b) => new THREE.Color().setRGB(r, g, b, THREE.LinearSRGBColorSpace);
/**
 * criaMateriais(base, opcoes) -> { nome: material }. Chame `await abre(base)` antes.
 * opcoes: pintura (nome em CORES ou objeto de criaPintura), epoca, pneu ('175_70_r13' | '185_60_r15' | '205_55_r16' | '265_65_r17'), banda ('comum'|'misto'|'esportivo'),
 * gasto (bool), farolAmarelo (0..1), roda ('liga'|'aco'), placa ('mercosul'|'cinza'), placaN (0..7), noite (bool), longe (bool)
 */
export function criaMateriais(base = './', o = {}) {
  const lo = { longe: !!o.longe }, E = EPOCAS[o.epoca || '2014'] || EPOCAS['80_popular'], T = (n, p, x) => triplanar(base, n, { ...lo, ...x }, p), U = (n, p, x) => porUV(base, n, { ...lo, ...x }, p), P = (p) => new THREE.MeshPhysicalMaterial(p), tem = (n) => !!_indice[n];
  const g = o.gasto ? 'gasto' : 'novo', med = o.pneu || '185_60_r15', tp = texturasPintura(base, lo); const sh = (n) => { const s = _indice[n].sheen; return s && s[0] ? { sheen: s[0], sheenRoughness: s[1], sheenColor: L(.18, .18, .185) } : {}; };
  const pint = typeof o.pintura === 'object' ? criaPintura(o.pintura, tp) : pinturaDaRua(o.pintura || 'vermelho', tp, o.desgaste || {});
  const vid = (cor, al, x = {}) => P({ color: cor, roughness: .02, metalness: 0, transparent: true, opacity: al, specularIntensity: 1, ior: 1.52, clearcoat: 0, depthWrite: false, side: THREE.DoubleSide, ...x });
  const am = o.farolAmarelo || 0; const M = {
    pintura: pint, vidro: criaVidro({ fume: o.fume ?? .22, sujo: (o.desgaste || {}).poeira || 0, poeira: tp.tMa }),
    lente: tem('lente/farol') ? U('lente/farol', { transparent: true, opacity: .16 + .42 * am, depthWrite: false, side: THREE.DoubleSide, ior: 1.58, metalness: 0, color: L(1, 1 - .10 * am, 1 - .34 * am), roughness: .25 + .75 * am, normalScale: new THREE.Vector2(.25, .25), userData: {} }) : vid(L(.9, .93, .96), .1),
    lanterna: tem('lente/prisma') ? U('lente/prisma', { transparent: true, opacity: .86, side: THREE.DoubleSide, color: L(.50, .006, .008), metalness: 0, ior: 1.58, clearcoat: 1, clearcoatRoughness: .03 }) : vid(L(.55, .004, .006), .62),
    lente_re: tem('lente/prisma') ? U('lente/prisma', { transparent: true, opacity: .62, side: THREE.DoubleSide, color: L(.86, .87, .88), metalness: 0, ior: 1.58, clearcoat: 1, clearcoatRoughness: .03 }) : vid(L(.95, .45, .1), .45),
    lente_grossa: P({ color: L(.75, .8, .88), metalness: .4, roughness: .02 }), bulbo: P({ color: L(.85, .85, .82), roughness: .05, transparent: true, opacity: .6 }), ambar: P({ color: L(.95, .28, .01), roughness: .1 }),
    cromado: P({ color: L(.78, .79, .80), metalness: 1, roughness: .055 }), refletor: criaRefletor(), farol_fundo: P({ color: L(.16, .165, .175), metalness: .7, roughness: .28, side: THREE.DoubleSide }), espelho: P({ color: L(.92, .93, .95), metalness: 1, roughness: .012 }),
    aro: o.roda === 'aco' ? T('metal/roda_aco') : T('metal/liga', { clearcoat: .8, clearcoatRoughness: .06 }), aro_escuro: P({ color: L(.055, .055, .058), metalness: .6, roughness: .42 }), calota: T('metal/liga', { color: L(.86, .86, .88), metalness: .75, clearcoat: .5, clearcoatRoughness: .12 }), miolo: P({ color: L(.5, .51, .53), metalness: .9, roughness: .25 }),
    disco: U(o.gasto ? 'metal/disco_enferrujado' : 'metal/disco_riscado'), tambor: T('metal/fundido'), pinca: T('metal/fundido'), pneu: U(`pneu/lateral_${med}_${g}`, { side: THREE.DoubleSide }), pneu_lado: U(`pneu/lateral_${med}_${g}`), banda: U(`pneu/banda_${o.banda || 'comum'}_${g}`),
    borracha: T('plastico/borracha'), plastico: T(o.gasto ? 'plastico/parachoque_desbotado' : 'plastico/parachoque_novo'), preto: P({ color: L(.004, .004, .004), roughness: .9 }), preto_liso: T('plastico/preto_brilhante', { side: THREE.FrontSide }), serigrafia: P({ color: L(.004, .004, .004), roughness: .35 }),
    painel: T(E.painel, { side: THREE.DoubleSide }), painel_claro: T('plastico/painel_areia', { color: L(5.6, 5.4, 5.1) }), tecido: T(E.tecido, sh(E.tecido)), tecido2: T(E.tecido2, sh(E.tecido2)), couro: T('tecido/couro_liso'), forro: T('tecido/forro', { side: THREE.DoubleSide }), carpete: T('tecido/carpete', { side: THREE.DoubleSide }), cinto: P({ color: L(.02, .02, .022), roughness: .7 }),
    ponteiro: P({ color: L(.9, .12, .03), roughness: .4, emissive: L(.9, .10, .02), emissiveIntensity: o.noite ? 1.2 : .15 }), marca: P({ color: L(.8, .8, .8), roughness: .5, emissive: L(.8, .8, .8), emissiveIntensity: o.noite ? .6 : .05 }),
    placa: tem('placa/placas') ? P({ color: 0xffffff }) : P({ color: L(.82, .83, .84), roughness: .35 }), mostrador: P({ color: L(.01, .01, .012), roughness: .3 }), tela: P({ color: L(.004, .005, .006), roughness: .06 }) };
  if (tem('cofre/aluminio')) { const corP = M.pintura.color; Object.assign(M, { aco: T('metal/roda_aco'), cinza: P({ color: L(.20, .20, .205), roughness: .5 }), motor_bloco: T('metal/fundido'), motor_tampa: T('cofre/aluminio'), radiador: T('cofre/radiador'), escape: T('cofre/escape'), bateria_polo: P({ color: L(.30, .30, .31), metalness: .9, roughness: .55 }),
    reservatorio: P({ color: L(.62, .58, .47), roughness: .38, transparent: true, opacity: .80, sheen: .4, sheenColor: L(.6, .56, .45), sheenRoughness: .4 }), pintura_fosca: T('cofre/chapa', { color: new THREE.Color(corP.r * 1.5, corP.g * 1.5, corP.b * 1.5) }) }); }
  M.lanterna.name = 'lanterna'; extras.forEach((f) => f(M, base, o, { U, T, P, lo, E, tem })); for (const k in M) M[k].name = k; return M;
}
export const extras = [];
/** Atributo 'borda': distância (m) de cada vértice até a beira da peça (aresta solta ou quina com mais de 50 graus). ate = limite. */
export function medeBorda(malha, ate = .25) {
  const g = malha.geometry; if (g.attributes.borda) return; const P = g.attributes.position, N = P.count, id = new Int32Array(N), mapa = new Map(), v = new THREE.Vector3(), X = []; malha.updateMatrixWorld();
  for (let i = 0; i < N; i++) { v.fromBufferAttribute(P, i).applyMatrix4(malha.matrixWorld); const k = Math.round(v.x * 4000) + ',' + Math.round(v.y * 4000) + ',' + Math.round(v.z * 4000); let j = mapa.get(k); if (j === undefined) { j = X.length; mapa.set(k, j); X.push(v.toArray()); } id[i] = j; }
  const I = g.index ? g.index.array : null, n = I ? I.length : N, A = new Map(), a = new THREE.Vector3(), b = new THREE.Vector3(), c = new THREE.Vector3();
  for (let i = 0; i < n; i += 3) { const t = [0, 1, 2].map(q => id[I ? I[i + q] : i + q]); if (t[0] === t[1] || t[1] === t[2] || t[0] === t[2]) continue; a.fromArray(X[t[0]]); b.fromArray(X[t[1]]).sub(a); c.fromArray(X[t[2]]).sub(a); const m = b.cross(c).normalize().clone(); for (let q = 0; q < 3; q++) { const e = t[q], f = t[(q + 1) % 3], k = e < f ? e * 1e7 + f : f * 1e7 + e, r = A.get(k); if (r) r.push(m); else A.set(k, [e, f, m]); } }
  const S = []; for (const r of A.values()) if (r.length === 3 || (r.length > 3 && r[2].dot(r[3]) < .64)) { const p = X[r[0]], q = X[r[1]], l = Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]), k = Math.max(1, Math.ceil(l / .012)); for (let i = 0; i <= k; i++) S.push([0, 1, 2].map(z => p[z] + (q[z] - p[z]) * i / k)); }
  const T = .04, G = new Map(), ch = (p) => Math.floor(p[0] / T) + ',' + Math.floor(p[1] / T) + ',' + Math.floor(p[2] / T); for (const s of S) { const k = ch(s); (G.get(k) || G.set(k, []).get(k)).push(s); }
  const D = X.map((p) => { let d = ate; const [x, y, z] = p.map(q => Math.floor(q / T)); for (let r = 0; r * T < ate + T; r++) { if ((r - 1) * T > d) break; for (let i = -r; i <= r; i++) for (let j = -r; j <= r; j++) for (let k = -r; k <= r; k++) { if (Math.max(Math.abs(i), Math.abs(j), Math.abs(k)) !== r) continue; const c = G.get((x + i) + ',' + (y + j) + ',' + (z + k)); if (c) for (const s of c) { const e = Math.hypot(s[0] - p[0], s[1] - p[1], s[2] - p[2]); if (e < d) d = e; } } } return d; });
  const o = new Float32Array(N); for (let i = 0; i < N; i++) o[i] = D[id[i]]; g.setAttribute('borda', new THREE.BufferAttribute(o, 1));
}
/** UV certo para roda a partir da posição: letra legível dos dois lados do carro, banda com v na largura inteira. */
export function uvDaRoda(malha, nome, inv, eixo) {
  const g = malha.geometry = malha.geometry.clone(), p = g.attributes.position, u0 = g.attributes.uv, a = new Float32Array(p.count * 2), v = new THREE.Vector3(), mt = inv.clone().multiply(malha.matrixWorld), P = [], lado = Math.sign(eixo.x) || 1; let rm = 9, rM = 0, xm = 9, xM = -9;
  for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i).applyMatrix4(mt); const y = v.y - eixo.y, z = v.z - eixo.z, r = Math.hypot(y, z); P.push([v.x, r, Math.atan2(y, z) / (2 * Math.PI)]); rm = Math.min(rm, r); rM = Math.max(rM, r); xm = Math.min(xm, v.x); xM = Math.max(xM, v.x); }
  let s = 0; const h = lado * (nome === 'pneu' ? -1 : 1); // sentido horário visto pelo lado de fora
  for (let i = 0; i < p.count; i++) { const d = (((u0.getX(i) - h * P[i][2]) % 1) + 1) % 1; s += Math.cos(4 * Math.PI * 0 + 2 * Math.PI * d) ** 2; }
  // u do modelo cresce com o ângulo ou contra ele? compara os dois ajustes
  const aj = (sg) => { let c = 0, k = 0; for (let i = 0; i < p.count; i++) { const d = 2 * Math.PI * (u0.getX(i) - sg * P[i][2]); c += Math.cos(d); k += Math.sin(d); } return Math.hypot(c, k); }; const cres = aj(1) > aj(-1) ? 1 : -1;
  for (let i = 0; i < p.count; i++) { a[2 * i] = cres * h > 0 ? u0.getX(i) : 1 - u0.getX(i); a[2 * i + 1] = nome === 'banda' ? (P[i][0] - xm) / (xM - xm) : (P[i][1] - rm) / (rM - rm); } g.setAttribute('uv', new THREE.BufferAttribute(a, 2));
}
/** Veste o GLB inteiro do ateliê. */
export function vesteCarro(raiz, M, { rodas = true, borda = true } = {}) {
  raiz.updateMatrixWorld(true); const inv = raiz.matrixWorld.clone().invert(); const cen = {}, cx = new THREE.Box3(), falta = new Set(); const pecas = []; raiz.traverse((x) => { if (x.isMesh) pecas.push(x); }); if (borda) for (const x of pecas) if (/^(pintura|vidro|lente|lente_re|lanterna)$/.test(x.material.name) || x.material._borda) medeBorda(x); const lamp = lampadas(raiz, inv, pecas); raiz.userData.luzes = { lamp, vid: [], ref: [], bul: [], hal: [] }; vestePintura(raiz, M.pintura);
  const no = (x) => { while (x && !/^roda_/.test(x.name)) x = x.parent; return x; };
  for (const x of pecas) { const n = x.material.name, r = no(x); if (rodas && r && !cen[r.name]) { cx.setFromObject(r).applyMatrix4(inv); cen[r.name] = cx.getCenter(new THREE.Vector3()); }
    if (n === 'pintura') continue; let m = M[n]; if (n === 'tela' && M.tela_grande) { x.geometry.computeBoundingBox(); const b = x.geometry.boundingBox.clone().applyMatrix4(x.matrixWorld); if (b.max.x - b.min.x > .13) m = M.tela_grande; } if (!m) { falta.add(n); continue; } if (rodas && r && /^(pneu|pneu_lado|banda|disco)$/.test(n)) uvDaRoda(x, n, inv, cen[r.name]);
    if (/^(mostrador|tela|placa)$/.test(n) && x.geometry.attributes.uv) { const g = x.geometry = x.geometry.clone(), s = g.attributes.uv, a = new Float32Array(s.count * 2); for (let i = 0; i < s.count; i++) { const u = s.getX(i), v = s.getY(i), z = Math.abs(u) < 1e-4 && Math.abs(v) < 1e-4; a[2 * i] = z ? 9 : u; a[2 * i + 1] = z ? 9 : v; } g.setAttribute('uv', new THREE.BufferAttribute(a, 2)); } // borda sem UV: cai no canto preto
    const mz = inv.clone().multiply(x.matrixWorld), lz = raiz.userData.luzes, dono = dona(x);
    if (m.userData._vidro) { const L6 = Array.from({ length: 6 }, () => new THREE.Vector4(0, -9, 0, 0)), Lz = { value: new THREE.Color(0, 0, 0) }; x.material = vidroDaPeca(m, mz, { uLamp: { value: L6 }, uLuz: Lz }, !!x.geometry.attributes.borda); x.castShadow = false; lz.vid.push({ nome: n, dono, L6, Lz }); continue; }
    if (m.userData._ref) { const f = Array.from({ length: 6 }, () => new THREE.Vector4(0, -9, 0, 0)); x.material = refletorDaPeca(m, { uPeca: { value: mz }, uFoco: { value: f } }); lz.ref.push({ dono, f }); continue; }
    if (n === 'bulbo' || n === 'ambar') { x.material = m.clone(); x.material.name = n; lz.bul.push({ nome: n, dono, m: x.material }); continue; }
    if (m.userData._tri) { const c = m.clone(); c.name = n; c.userData = { _tri: { ...m.userData._tri, uPeca: { value: inv.clone().multiply(x.matrixWorld) } } }; const f = m.onBeforeCompile; c.onBeforeCompile = (s) => { const g = m.userData._tri; m.userData._tri = c.userData._tri; f(s); m.userData._tri = g; }; c.customProgramCacheKey = m.customProgramCacheKey; x.material = c; } else x.material = m; }
  if (falta.size) console.error('sem material: ' + [...falta]); return raiz;
}

const dona = (x) => { for (; x; x = x.parent) { const k = x.name.match(/^(farol|lanterna|parachoque_f|roda_[ft])_[ed](?![a-z])/); if (k) return k[0]; } return ''; }; // o carregador cria farol_e_1, farol_e_2...
/** Acha cada lâmpada pela malha: junta os vértices de 'bulbo' e 'ambar' em grupos de até 5 cm. */
function lampadas(raiz, inv, pecas) { const o = []; for (const x of pecas) { const n = x.material.name; if (n !== 'bulbo' && n !== 'ambar') continue; const P = x.geometry.attributes.position, mz = inv.clone().multiply(x.matrixWorld), g = []; for (let i = 0; i < P.count; i++) { const v = new THREE.Vector3().fromBufferAttribute(P, i).applyMatrix4(mz); let c = g.find(k => k.b.distanceToPoint(v) < .022); if (!c) g.push(c = { b: new THREE.Box3() }); c.b.expandByPoint(v); } for (const c of g) if (!o.some(k => k.dono === dona(x) && k.p.distanceTo(c.b.getCenter(new THREE.Vector3())) < .03)) o.push({ nome: n, dono: dona(x), p: c.b.getCenter(new THREE.Vector3()) }); } return o; }
/**
 * Acende o carro. e = { farol: 0 | 1 (baixo) | 2 (alto), lanterna, freio, re, seta_e, seta_d } de 0 a 1.
 * As intensidades foram escolhidas para o núcleo ficar claro sem virar mancha branca com ACES e exposição perto de 1; suba 'ganho' se o jogo usa outra exposição.
 */
export function acende(raiz, e = {}, ganho = 1) {
  const z = raiz.userData.luzes; if (!z) return; const f = e.farol || 0, lan = e.lanterna ?? (f ? 1 : 0), fr = e.freio || 0; const seta = (d) => (/_e$/.test(d) ? e.seta_e : e.seta_d) || 0;
  const forca = (l) => { if (l.nome === 'ambar') return seta(l.dono); if (l.dono.startsWith('lanterna')) return Math.min(1.35, .30 * lan + 1.05 * fr); return f ? 1 : 0; };
  for (const r of z.ref) { const p = z.lamp.filter(l => l.dono === r.dono); r.f.forEach((v, i) => { const l = p[i]; if (l) v.set(l.p.x, l.p.y, l.p.z, forca(l) * (r.dono.startsWith('lanterna') ? .25 : l.nome === 'ambar' ? .5 : f > 1 ? 1.5 : 1) * ganho); }); }
  for (const b of z.bul) { const k = b.nome === 'ambar' ? seta(b.dono) : forca(b); b.m.emissive.copy(b.nome === 'ambar' ? L(1, .30, .015) : L(1, .84, .62)); b.m.emissiveIntensity = k * (b.dono.startsWith('lanterna') ? 1.2 : 5) * ganho; }
  for (const v of z.vid) { const p = z.lamp.filter(l => l.dono === v.dono && (v.nome === 'lanterna' || v.nome === 'lente' ? l.nome === 'bulbo' : l.nome === 'ambar')); v.L6.forEach((q, i) => { const l = p[i]; if (l) q.set(l.p.x, l.p.y, l.p.z, 1); }); if (v.nome === 'lanterna') v.Lz.value.setRGB(1.25, .012, .010, THREE.LinearSRGBColorSpace).multiplyScalar(forca({ nome: 'bulbo', dono: v.dono }) * ganho); else if (v.nome === 'lente') v.Lz.value.setRGB(.085, .072, .055, THREE.LinearSRGBColorSpace).multiplyScalar((/^farol/.test(v.dono) && f ? (f > 1 ? 1.5 : 1) : 0) * ganho); else if (v.nome === 'lente_re') { const s = seta(v.dono); v.Lz.value.setRGB(1.3 * s, .42 * s, .02 * s, THREE.LinearSRGBColorSpace).multiplyScalar(ganho); if (e.re) v.Lz.value.add(L(.8 * e.re, .8 * e.re, .78 * e.re)); } }
  if (!z.hal.length) for (const l of z.lamp) { const s = criaHalo(l.nome === 'ambar' ? L(1, .35, .03) : l.dono.startsWith('lanterna') ? L(1, .05, .03) : L(1, .86, .68), 1); s.position.copy(l.p); s.position.z += l.p.z > 0 ? .13 : -.10; s.position.x += Math.sign(l.p.x) * .02; raiz.add(s); z.hal.push([s, l]); }
  for (const [s, l] of z.hal) { const k = forca(l), d = l.dono.startsWith('lanterna'); s.visible = k > .01; s.scale.setScalar(d ? .30 : l.nome === 'ambar' ? .28 : f > 1 ? .80 : .56); s.material.opacity = k * (d ? .18 : .30) * ganho; }
}
