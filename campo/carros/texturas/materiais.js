// Materiais do carro pelo NOME usado no ateliê. Superfície sem direção própria (plástico, tecido, metal fundido) entra por projeção triplanar em metros,
// então funciona mesmo onde o modelo está sem UV; pneu, disco, placa, mostrador e lentes usam UV.
import * as THREE from 'three';
import { criaPintura, texturasPintura, vestePintura, CORES, pinturaDaRua } from './pintura.js';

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
    pintura: pint, vidro: vid(L(.012, .020, .018), .42),
    lente: tem('lente/farol') ? U('lente/farol', { transparent: true, opacity: .16 + .42 * am, depthWrite: false, side: THREE.DoubleSide, ior: 1.58, metalness: 0, color: L(1, 1 - .10 * am, 1 - .34 * am), roughness: .25 + .75 * am, normalScale: new THREE.Vector2(.25, .25), userData: {} }) : vid(L(.9, .93, .96), .1),
    lanterna: tem('lente/prisma') ? U('lente/prisma', { transparent: true, opacity: .86, side: THREE.DoubleSide, color: L(.50, .006, .008), metalness: 0, ior: 1.58, clearcoat: 1, clearcoatRoughness: .03 }) : vid(L(.55, .004, .006), .62),
    lente_re: tem('lente/prisma') ? U('lente/prisma', { transparent: true, opacity: .62, side: THREE.DoubleSide, color: L(.86, .87, .88), metalness: 0, ior: 1.58, clearcoat: 1, clearcoatRoughness: .03 }) : vid(L(.95, .45, .1), .45),
    lente_grossa: P({ color: L(.75, .8, .88), metalness: .4, roughness: .02 }), bulbo: P({ color: L(.85, .85, .82), roughness: .05, transparent: true, opacity: .6 }), ambar: P({ color: L(.95, .28, .01), roughness: .1 }),
    cromado: P({ color: L(.78, .79, .80), metalness: 1, roughness: .055 }), refletor: P({ color: L(.90, .91, .93), metalness: 1, roughness: .10, side: THREE.DoubleSide }), farol_fundo: P({ color: L(.16, .165, .175), metalness: .7, roughness: .28, side: THREE.DoubleSide }), espelho: P({ color: L(.92, .93, .95), metalness: 1, roughness: .012 }),
    aro: o.roda === 'aco' ? T('metal/roda_aco') : T('metal/liga', { clearcoat: .8, clearcoatRoughness: .06 }), aro_escuro: P({ color: L(.055, .055, .058), metalness: .6, roughness: .42 }), calota: T('metal/liga', { color: L(.86, .86, .88), metalness: .75, clearcoat: .5, clearcoatRoughness: .12 }), miolo: P({ color: L(.5, .51, .53), metalness: .9, roughness: .25 }),
    disco: U(o.gasto ? 'metal/disco_enferrujado' : 'metal/disco_riscado'), tambor: T('metal/fundido'), pinca: T('metal/fundido'), pneu: U(`pneu/lateral_${med}_${g}`, { side: THREE.DoubleSide }), pneu_lado: U(`pneu/lateral_${med}_${g}`), banda: U(`pneu/banda_${o.banda || 'comum'}_${g}`),
    borracha: T('plastico/borracha'), plastico: T(o.gasto ? 'plastico/parachoque_desbotado' : 'plastico/parachoque_novo'), preto: P({ color: L(.004, .004, .004), roughness: .9 }), preto_liso: T('plastico/preto_brilhante', { side: THREE.FrontSide }), serigrafia: P({ color: L(.004, .004, .004), roughness: .35 }),
    painel: T(E.painel, { side: THREE.DoubleSide }), painel_claro: T('plastico/painel_areia', { color: L(5.6, 5.4, 5.1) }), tecido: T(E.tecido, sh(E.tecido)), tecido2: T(E.tecido2, sh(E.tecido2)), couro: T('tecido/couro_liso'), forro: T('tecido/forro', { side: THREE.DoubleSide }), carpete: T('tecido/carpete', { side: THREE.DoubleSide }), cinto: P({ color: L(.02, .02, .022), roughness: .7 }),
    ponteiro: P({ color: L(.9, .12, .03), roughness: .4, emissive: L(.9, .10, .02), emissiveIntensity: o.noite ? 1.2 : .15 }), marca: P({ color: L(.8, .8, .8), roughness: .5, emissive: L(.8, .8, .8), emissiveIntensity: o.noite ? .6 : .05 }),
    placa: tem('placa/placas') ? P({ color: 0xffffff }) : P({ color: L(.82, .83, .84), roughness: .35 }), mostrador: P({ color: L(.01, .01, .012), roughness: .3 }), tela: P({ color: L(.004, .005, .006), roughness: .06 }) };
  M.lanterna.name = 'lanterna'; extras.forEach((f) => f(M, base, o, { U, T, P, lo, E, tem })); for (const k in M) M[k].name = k; return M;
}
export const extras = [];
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
export function vesteCarro(raiz, M, { rodas = true } = {}) {
  raiz.updateMatrixWorld(true); const inv = raiz.matrixWorld.clone().invert(); vestePintura(raiz, M.pintura); const cen = {}, cx = new THREE.Box3(), falta = new Set(); const pecas = []; raiz.traverse((x) => { if (x.isMesh) pecas.push(x); });
  const no = (x) => { while (x && !/^roda_/.test(x.name)) x = x.parent; return x; };
  for (const x of pecas) { const n = x.material.name, r = no(x); if (rodas && r && !cen[r.name]) { cx.setFromObject(r).applyMatrix4(inv); cen[r.name] = cx.getCenter(new THREE.Vector3()); }
    if (n === 'pintura') continue; let m = M[n]; if (n === 'tela' && M.tela_grande) { x.geometry.computeBoundingBox(); const b = x.geometry.boundingBox.clone().applyMatrix4(x.matrixWorld); if (b.max.x - b.min.x > .13) m = M.tela_grande; } if (!m) { falta.add(n); continue; } if (rodas && r && /^(pneu|pneu_lado|banda|disco)$/.test(n)) uvDaRoda(x, n, inv, cen[r.name]);
    if (/^(mostrador|tela|placa)$/.test(n) && x.geometry.attributes.uv) { const g = x.geometry = x.geometry.clone(), s = g.attributes.uv, a = new Float32Array(s.count * 2); for (let i = 0; i < s.count; i++) { const u = s.getX(i), v = s.getY(i), z = Math.abs(u) < 1e-4 && Math.abs(v) < 1e-4; a[2 * i] = z ? 9 : u; a[2 * i + 1] = z ? 9 : v; } g.setAttribute('uv', new THREE.BufferAttribute(a, 2)); } // borda sem UV: cai no canto preto
    if (m.userData._tri) { const c = m.clone(); c.name = n; c.userData = { _tri: { ...m.userData._tri, uPeca: { value: inv.clone().multiply(x.matrixWorld) } } }; const f = m.onBeforeCompile; c.onBeforeCompile = (s) => { const g = m.userData._tri; m.userData._tri = c.userData._tri; f(s); m.userData._tri = g; }; c.customProgramCacheKey = m.customProgramCacheKey; x.material = c; } else x.material = m; }
  if (falta.size) console.error('sem material: ' + [...falta]); return raiz;
}
