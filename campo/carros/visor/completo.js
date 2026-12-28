// completo.js: o carro do jogador em TRÊS desenhos: lataria e interior, vidros e lentes, sombra. Mesma cara dos materiais separados.
// Cada vértice traz a ficha do material dele; cada peça tem a sua matriz num vetor de uniformes, então abre, pende, gira e cai sem virar desenho novo.
import * as THREE from 'three';
import { TABELA, TRANSPARENTES, GLSL } from './materiais.js';
export const MAX_P = 56, N_LUZ = 20;
// acende: que lâmpada cada vértice é. Os códigos _e e _d são separados, para seta e farol quebrado de um lado só
export function codigoLuz(peca, mat){ const d = peca.endsWith('_d') ? 1 : 0;
  if (/^farol/.test(peca)) return mat === 'bulbo' ? 1 + d : mat === 'refletor' || mat === 'cromado' ? 3 + d : mat === 'lente' ? 5 + d : mat === 'ambar' ? 7 + d : 0;
  if (/^paralama/.test(peca) && mat === 'ambar') return 7 + d;
  if (/^lanterna/.test(peca)) return mat === 'lanterna' ? 9 : mat === 'bulbo' ? 10 : mat === 'refletor' ? 11 : mat === 'lente_re' ? 12 + d : mat === 'ambar' ? 7 + d : 0;
  if (peca === 'parachoque_f') return mat === 'lente' ? 14 : mat === 'refletor' ? 15 : 0; if (/^(marca|ponteiro)$/.test(mat)) return 16; if (mat === 'tela') return 18; if (/^corpo/.test(peca) && mat === 'bulbo') return 17; return 0; }
// valores por código, a partir do estado das luzes: { farol, freio, re, seta, milha, painel, malas }
export function luzes(U, l, pisca, forca = 1){ const V = U.uLuz.value, p = (i, r, g, b, k) => V[i].setRGB(r * k * forca, g * k * forca, b * k * forca, THREE.LinearSRGBColorSpace), f = l.farol || 0, al = f > 1, s = (q) => pisca && (l.seta === 2 || l.seta === q) ? 1 : 0, sE = s(1), sD = s(-1);
  for (const i of [1, 2]) p(i, .85, .85, .82, f ? (al ? 26 : 14) : 0); for (const i of [3, 4]) p(i, 1, .93, .82, f ? (al ? 1.5 : .8) : 0); for (const i of [5, 6]) p(i, 1, .95, .88, f ? .1 : 0); p(7, .95, .28, .01, sE * 5); p(8, .95, .28, .01, sD * 5); p(9, 1, 0, 0, (f ? .22 : 0) + (l.freio ? .75 : 0)); p(10, 1, .05, .03, l.freio ? 3 : f ? .7 : 0); p(11, 1, .008, .004, l.freio ? .5 : f ? .12 : 0);
  p(12, 1, l.re ? .95 : .32, l.re ? .88 : .02, l.re ? 2.2 : sE * 1.8); p(13, 1, l.re ? .95 : .32, l.re ? .88 : .02, l.re ? 2.2 : sD * 1.8); p(14, 1, .93, .8, l.milha ? .25 : 0); p(15, 1, .93, .8, l.milha ? 2 : 0); p(16, 1, .62, .3, f ? .55 : 0); p(18, .10, .30, .42, f ? .10 : 0); p(17, 1, .86, .66, l.malas ? 6 : 0); }
// ficha do vértice. aMat = (rugosidade, metal, reflexo do ambiente | opacidade do vidro, classe); aFic = (camada de textura, voltas por metro, código de luz, marcas + 8 x roda)
// classe: 0 comum, 1 pintura, 2 vidro ou lente, 7 com verniz fino, 8 tinta fosca. marcas: 1 metal por baixo, 2 borracha, 4 plástico (não faz vinco seco) ou, no vidro, 1 laminado
export function fichaCompleta(mat, peca, bib){
  const t = TABELA[mat] || TABELA.preto, x = bib && bib.camada[mat], vidro = !!t.vidro, plast = t.base === 'plastico' || /parachoque|retrovisor|calota|grade/.test(peca), roda = ['f_e', 'f_d', 't_e', 't_d'].indexOf(peca.replace(/^roda_/, '')) + 1, pneu = /^(pneu|banda|pneu_lado)$/.test(mat);
  const marcas = vidro ? (peca === 'parabrisa' ? 1 : 0) : (!plast && (t.tinta || t.m > .3) ? 1 : 0) + (pneu || mat === 'borracha' ? 2 : 0) + (plast ? 4 : 0);
  return { vidro, cor: x ? x.cor : t.cor, mat: [x ? 1 : t.r, x ? x.metal : t.m, vidro ? t.vidro : (t.env ?? (t.dentro ? .55 : 1)), vidro ? 2 : t.tinta ? (t.fosca ? 8 : 1) : t.v ? 7 : 0], fic: [x ? x.c : -1, x ? x.escala : 1, codigoLuz(peca, mat), marcas + 8 * (pneu ? roda : 0)] }; }

const VC = `
  attribute vec4 aMat; attribute vec4 aFic; attribute float aPeca; uniform mat4 uPecas[${MAX_P}]; uniform float uEstP[${MAX_P}]; uniform vec3 uLuz[${N_LUZ}]; uniform vec4 uRodaC[4]; uniform vec2 uRodaG[4]; uniform vec4 uTrin[4];
  flat varying vec4 vMat; flat varying vec4 vFic; flat varying float vEstP; flat varying vec3 vLuz; varying vec2 vUvP; varying vec3 vCor; varying vec4 vPn;`;
const VPECA = `
  int iP = int(aPeca + .5);`;
const VPOS = `
  vPn = vec4(0.);
  { int mr = int(aFic.w + .5), ro = mr/8 - 1; if (ro >= 0 && uRodaG[ro].y > .001){ vec4 R = uRodaC[ro]; vec2 q = transformed.yz - R.yz; float cg = cos(uRodaG[ro].x), sg = sin(uRodaG[ro].x), mu = min(uRodaG[ro].y, 1.), pe = max(uRodaG[ro].y - 1., 0.); vPn = vec4(q/R.w, transformed.x - R.x, pe); q = vec2(cg*q.x - sg*q.y, sg*q.x + cg*q.y); float ch = -R.w*(1. - .17*mu - .10*pe), alt = smoothstep(0., -R.w, q.x)*mu, d = max(0., ch - q.x); q.x = max(q.x, ch); transformed.x += sign(transformed.x - R.x)*(alt*.018 + d*.5)*smoothstep(R.w*.55, R.w*.75, length(q)); q.y *= 1. + d*.6; transformed.yz = R.yz + vec2(cg*q.x + sg*q.y, -sg*q.x + cg*q.y); } }
  if (uEstP[iP] > .5 && aMat.w > 1.5 && aMat.w < 2.5 && aFic.w > .5 && aFic.w < 1.5){ float a = 0.; for (int i = 0; i < 4; i++) if (uTrin[i].w > 0.){ float r = length(aRep.xyz - uTrin[i].xyz)/(uTrin[i].w*.55); a = max(a, .055*uTrin[i].w*exp(-r*r)); } transformed += vec3(0., -.75, -.66)*a*smoothstep(0., .14, aDan.w); }      // o laminado cede para dentro onde bateu e não solta
  transformed = (uPecas[iP]*vec4(transformed, 1.)).xyz; vEstP = uEstP[iP]; vMat = aMat; vFic = aFic; vUvP = uv; vCor = color; int cL = int(aFic.z + .5); vLuz = uLuz[cL]*(vEstP > 1.5 && cL < 14 ? 0. : 1.);`;
const FC = `
  flat varying vec4 vMat; flat varying vec4 vFic; flat varying float vEstP; flat varying vec3 vLuz; varying vec2 vUvP; varying vec3 vCor; varying vec4 vPn; uniform vec3 uCor; uniform float uFloco;
  uniform sampler2DArray tPA, tPB, tVA, tVB; float fEnv = 1.; vec4 xA = vec4(1.), xB = vec4(.5, .5, 1., 1.); vec3 xN = vec3(0.); bool fPin = false, fBor = false, fChapa = false; float fDur = 1.;`;
// uma leitura por superfície, no eixo que ela mais encara, com sorteio na divisa (em vez de três leituras em tudo)
const FTEX = `
  if (vPn.w > .01 && length(vPn.xy) > .735){ float an = atan(vPn.y, vPn.x)*2.86, h = hC(vec3(floor(an), floor(vPn.z*22. + .5), 4.)); if (h*.9 + .1*nC(vec3(an*3., vPn.z*60., 1.)) < vPn.w*1.05) discard; }      // borracha que já se soltou em tiras
  { int cam = int(vFic.x + (vFic.x < 0. ? -.5 : .5)), mk = int(vFic.w + .5); fBor = (mk & 2) != 0; fChapa = (mk & 1) != 0; fDur = (mk & 4) != 0 ? .15 : 1.; float cl = floor(vMat.w + .5); fPin = cl == 1. || cl == 8.; fEnv = vMat.z;
    if (cam >= 100){ vec3 c = vec3(vUvP, float(cam - 100)); xA = texture(tVA, c); xB = texture(tVB, c); vec3 e1 = dFdx(-vViewPosition), e2 = dFdy(-vViewPosition); vec2 u1 = dFdx(vUvP), u2 = dFdy(vUvP); float dt = u1.x*u2.y - u2.x*u1.y; if (abs(dt) > 1e-12){ vec3 T = normalize((e1*u2.y - e2*u1.y)*sign(dt)), B = normalize((e2*u1.x - e1*u2.x)*sign(dt)); vec2 n = xB.xy*2. - 1.; xN = T*n.x + B*n.y; } }
    else if (cam >= 0){ vec3 a = abs(normalize(vNl)), gx = dFdx(vRep)*vFic.y, gy = dFdy(vRep)*vFic.y, p = vRep*vFic.y; float s = (fract(52.9829189*fract(dot(gl_FragCoord.xy, vec2(.06711056, .00583715)))) - .5)*.16; vec2 n; vec3 o;
      if (a.x + s > max(a.y, a.z)){ xA = textureGrad(tPA, vec3(p.zy, cam), gx.zy, gy.zy); xB = textureGrad(tPB, vec3(p.zy, cam), gx.zy, gy.zy); n = xB.xy*2. - 1.; o = vec3(0., n.y, n.x); }
      else if (a.y + s > a.z){ xA = textureGrad(tPA, vec3(p.xz + vec2(.41, .17), cam), gx.xz, gy.xz); xB = textureGrad(tPB, vec3(p.xz + vec2(.41, .17), cam), gx.xz, gy.xz); n = xB.xy*2. - 1.; o = vec3(n.x, 0., n.y); }
      else { xA = textureGrad(tPA, vec3(p.xy + vec2(.23, 0.), cam), gx.xy, gy.xy); xB = textureGrad(tPB, vec3(p.xy + vec2(.23, 0.), cam), gx.xy, gy.xy); n = xB.xy*2. - 1.; o = vec3(n.x, n.y, 0.); }
      xN = normalMatrix*o; } }`;
const G = GLSL, troca = (s, L) => { for (const [a, b] of L){ if (!s.includes(a)) throw new Error('completo.js: trecho do shader não achado: ' + a.slice(0, 60)); s = s.replaceAll(a, b); } return s; };
// os mesmos trechos de materiais.js, com o que era define virando decisão por vértice
const T_NORMAL = troca(G.NORMAL, [['DUREZA', 'fDur']]);
const T_TINTA = troca(G.TINTA, [['DUREZA', 'fDur'], ['  #ifndef BORRACHA\n', '  if (!fBor)\n'], ['  #else\n    dFundo =', '  else dFundo ='], ['fosca\n  #endif\n', 'fosca\n']]);
const T_APLICA = troca(G.APLICA, [['#ifdef CHAPA', 'if (fChapa){'], ['#else', '} else {'], ['.8, dNu);\n    #endif', '.8, dNu); }']]);
const T_VIDRO = troca(G.VIDRO, [['uEst.x', 'vEstP'], ['uMinA', 'vMat.z']]), T_VIDRO_N = troca(G.VIDRO_N, [['uEst.x', 'vEstP'], ['uEst.y', 'vFic.w']]), T_VIDRO_COMUM = troca(G.VIDRO_COMUM, [['uniform vec4 uEst; uniform float uMinA;', '']]);

export function materiaisCompletos({ U0, bib }){
  const vazia = (() => { const t = new THREE.DataArrayTexture(new Uint8Array([255, 255, 255, 255]), 1, 1, 1); t.needsUpdate = true; return t; })();
  const U = { uCor: U0.uCor, uFloco: U0.uFloco, uPecas: { value: Array.from({ length: MAX_P }, () => new THREE.Matrix4()) }, uEstP: { value: new Float32Array(MAX_P) }, uLuz: { value: Array.from({ length: N_LUZ }, () => new THREE.Color(0, 0, 0)) }, uRodaC: { value: [0, 1, 2, 3].map(() => new THREE.Vector4()) }, uRodaG: { value: [0, 1, 2, 3].map(() => new THREE.Vector2()) }, uTrin: { value: [0, 1, 2, 3].map(() => new THREE.Vector4()) }, uQueima: U0.uQueima, uFuro: U0.uFuro, uNF: U0.uNF, uBala: U0.uBala, uNB: U0.uNB, tPA: { value: bib?.pA || vazia }, tPB: { value: bib?.pB || vazia }, tVA: { value: bib?.vA || vazia }, tVB: { value: bib?.vB || vazia } };
  const vert = (s) => s.replace('#include <common>', '#include <common>' + G.VERT_COMUM + VC).replace('#include <beginnormal_vertex>', VPECA + '\n#include <beginnormal_vertex>\n objectNormal = mat3(uPecas[iP])*objectNormal;').replace('#include <begin_vertex>', '#include <begin_vertex>' + G.VERT + VPOS);
  const opaco = new THREE.MeshPhysicalMaterial({ clearcoat: 1, clearcoatRoughness: .025, side: THREE.DoubleSide, roughness: 1, metalness: 1, vertexColors: true }), vidro = new THREE.MeshPhysicalMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, roughness: 1, metalness: 1, ior: 1.52, vertexColors: true });
  opaco.name = 'carro_completo'; vidro.name = 'carro_vidros'; for (const m of [opaco, vidro]) m.defines = { ...m.defines, DANO: 1 };
  opaco.onBeforeCompile = (s) => { Object.assign(s.uniforms, U); s.vertexShader = vert(s.vertexShader); s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>' + G.FRAG_COMUM + FC)
    .replace('#include <color_fragment>', FTEX + `
      float cl = floor(vMat.w + .5); diffuseColor.rgb = vCor*xA.rgb; if (fPin){ diffuseColor.rgb = uCor*(cl == 8. ? .62 : 1.); if (cl == 1.){ float vis = abs(dot(normalize(vViewPosition), normalize(vNormal))); diffuseColor.rgb *= mix(1., mix(.55, 1.18, vis), uFloco*.8); } }`)
    .replace('#include <roughnessmap_fragment>', 'float roughnessFactor = cl == 1. ? mix(.5, .34, uFloco) : clamp(vMat.x*xB.z, 0., 1.);').replace('#include <metalnessmap_fragment>', 'float metalnessFactor = cl == 1. ? .62*uFloco : cl == 8. ? 0. : vMat.y*xB.w;')
    .replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\n normal = normalize(normal + xN);\n' + T_NORMAL + T_TINTA + `
      if (cl == 1. && uFloco > .01){ float perto = smoothstep(.0016, .0003, length(fwidth(vRep))); if (perto > 0.){ vec3 f1 = hC3(floor(vRep*1500.)) - .5, f2 = hC3(floor(vRep*3400.)) - .5; normal = normalize(normal + (f1 + f2*.6)*.24*uFloco*perto); } }`)
    .replace('#include <clearcoat_normal_fragment_maps>', `#include <clearcoat_normal_fragment_maps>
      if (vDan.x + vDan.y + vEst > .01) clearcoatNormal = normal; if (cl == 1.){ float pt = smoothstep(.003, .0006, length(fwidth(vRep))); if (pt > 0.){ vec3 q = vRep*420.; float a0 = nC(q); clearcoatNormal = normalize(clearcoatNormal + normalMatrix*(vec3(nC(q + vec3(.5,0,0)), nC(q + vec3(0,.5,0)), nC(q + vec3(0,0,.5))) - a0)*.010*pt); } }`)
    .replace('#include <emissivemap_fragment>', 'totalEmissiveRadiance += vLuz;')
    .replace('#include <lights_physical_fragment>', `
      #include <lights_physical_fragment>
      material.clearcoat = cl == 1. ? 1. : cl == 7. ? .5 : 0.; if (cl == 7.) material.clearcoatRoughness = .1; if (fPin && !gl_FrontFacing){ material.clearcoat = 0.; material.diffuseColor *= .38; material.roughness = .7; material.specularColor *= .6; }` + T_APLICA)
    .replace('#include <aomap_fragment>', '{ float ao = mix(1., xA.a, .8); reflectedLight.indirectDiffuse *= ao*fEnv; reflectedLight.indirectSpecular *= mix(1., ao, .7)*fEnv; }'); };
  vidro.onBeforeCompile = (s) => { Object.assign(s.uniforms, U); s.vertexShader = vert(s.vertexShader); s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>' + G.FRAG_COMUM + FC + T_VIDRO_COMUM)
    .replace('#include <color_fragment>', 'diffuseColor.rgb = vCor;').replace('#include <roughnessmap_fragment>', 'float roughnessFactor = vMat.x;').replace('#include <metalnessmap_fragment>', 'float metalnessFactor = 0.;').replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\n' + T_VIDRO_N).replace('#include <emissivemap_fragment>', 'totalEmissiveRadiance += vLuz;')
    .replace('#include <opaque_fragment>', '#include <opaque_fragment>\n float luzV = dot(reflectedLight.indirectDiffuse + reflectedLight.directDiffuse, vec3(.33))*6.;' + T_VIDRO); };
  opaco.customProgramCacheKey = () => 'completo2'; vidro.customProgramCacheKey = () => 'completoV2';
  const sombra = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, side: THREE.DoubleSide }); sombra.onBeforeCompile = (s) => { s.uniforms.uPecas = U.uPecas; s.vertexShader = s.vertexShader.replace('#include <common>', `#include <common>\n attribute float aPeca; uniform mat4 uPecas[${MAX_P}];`).replace('#include <begin_vertex>', '#include <begin_vertex>\n transformed = (uPecas[int(aPeca + .5)]*vec4(transformed, 1.)).xyz;'); }; sombra.customProgramCacheKey = () => 'completoS1';
  return { U, opaco, vidro, sombra, env(k){ opaco.envMapIntensity = k; vidro.envMapIntensity = k * 1.33; } }; }

// a malha única. Dano escreve direto nos pedaços dela, e só o pedaço mexido sobe para a placa
// só isto desenha sombra: emblema, letra, fio, lente e miolo do motor não mudam a sombra e dobravam a conta. Vêm primeiro no índice, e a sombra para neles
const FAZ_SOMBRA = /^(pintura|plastico|pneu|pneu_lado|banda|aro|aco|calota|tecido2?|forro|painel)$/;
export class Junta {
  constructor(c, S, { materiais, bib = null }){
    this.c = c; const mc = this.mc = materiaisCompletos({ U0: materiais.U, bib }), F = S.F; this.k = {}; this.ordem = []; this.vidros = {}; const P = []; let n = 0; for (const [nome, o] of S.pecas) P.push([nome, o]);
    for (const [, o] of P) n += o.n; const B = { position: [3], normal: [3], uv: [2], color: [3], aMat: [4], aFic: [4], aRep: [4], aDan: [4], aRis: [3], aPeca: [1] }, geoO = new THREE.BufferGeometry(), geoV = new THREE.BufferGeometry(), A = {}, iO = [], iS = [], iV = []; for (const e in B){ const d = new Float32Array(n * B[e][0]); A[e] = new THREE.BufferAttribute(d, B[e][0]); if (/position|normal|aRep|aDan|aRis/.test(e)) A[e].setUsage(THREE.DynamicDrawUsage); geoO.setAttribute(e, A[e]); geoV.setAttribute(e, A[e]); }
    let v = 0; for (const [nome, o] of P){ const g = c.p[nome], K = this.k[nome] = { o, leve: true, mats: [] }, s = this.ordem.length, v0 = v, at = {}; for (const e in B){ const t = B[e][0]; at[e] = { array: A[e].array.subarray(v * t, (v + o.n) * t), set needsUpdate(x){ A[e].addUpdateRange(v0 * t, o.n * t); A[e].needsUpdate = true; } }; } K.geo = { attributes: at, dispose(){} };
      K.P = at.position.array; K.P.set(o.P0); K.N = at.normal.array; K.N.set(o.N0); at.uv.array.set(o.uv); K.rep = at.aRep.array; K.dan = at.aDan.array; K.ris = at.aRis.array; at.aPeca.array.fill(s); K.ext = o.rigida ? null : new Float32Array(o.n * 3); K.G = new Float32Array(o.ng * 3); for (let i = 0; i < o.n; i++){ for (let t = 0; t < 3; t++) K.rep[i * 4 + t] = o.P0[i * 3 + t]; K.dan[i * 4 + 3] = o.borda[i]; }
      for (const q of o.grupos){ const f = fichaCompleta(q.mat, nome, bib), slot = q.mat === 'pinca' ? -1 : s; for (let i = q.v0; i < q.v1; i++){ at.color.array.set(f.cor, i * 3); at.aMat.array.set(f.mat, i * 4); at.aFic.array.set(f.fic, i * 4); if (slot < 0) at.aPeca.array[i] = MAX_P - 4 + ['f_e', 'f_d', 't_e', 't_d'].indexOf(nome.slice(5)); } const L = f.vidro ? iV : FAZ_SOMBRA.test(q.mat) ? iS : iO; for (let i = q.start; i < q.start + q.count; i++) L.push(o.idx[i] + v); }
      const me = new THREE.Object3D(); me.name = nome; me.position.copy(g.userData.piv).negate(); g.add(me); K.me = me; g.userData.malhas = []; this.ordem.push(K); if (o.grupos.some((x) => x.mat === 'vidro')) this.vidros[nome] = { nome, est: 0, U: { uTrin: nome === 'parabrisa' ? mc.U.uTrin : { value: [0, 1, 2, 3].map(() => new THREE.Vector4()) }, uEst: { value: new THREE.Vector4() } }, lam: nome === 'parabrisa', n: 0, forca: 0, K }; v += o.n; }
    if (this.ordem.length > MAX_P - 4) console.warn('peças demais para MAX_P:', this.ordem.length); const nS = iS.length; for (const i of iO) iS.push(i); geoO.setIndex(new THREE.BufferAttribute(new Uint32Array(iS), 1)); geoV.setIndex(new THREE.BufferAttribute(new Uint32Array(iV), 1)); const esf = new THREE.Sphere(new THREE.Vector3(0, .7, 0), 3.4); geoO.boundingSphere = esf; geoV.boundingSphere = esf;
    const o = this.lata = new THREE.Mesh(geoO, mc.opaco), w = this.vid = new THREE.Mesh(geoV, mc.vidro); o.customDepthMaterial = mc.sombra; o.castShadow = o.receiveShadow = true; o.onBeforeShadow = () => geoO.setDrawRange(0, nS); o.onAfterShadow = () => geoO.setDrawRange(0, Infinity); w.renderOrder = 3; o.frustumCulled = w.frustumCulled = false; c.raiz.add(o, w); ['f_e', 'f_d', 't_e', 't_d'].forEach((k, i) => { const r = F.rodas[k]; if (r) mc.U.uRodaC.value[i].set(r.x, r.y, r.z, r.raio); }); this.inv = new THREE.Matrix4(); this.T = new THREE.Matrix4(); this.atualiza(); }
  // uma vez por quadro, depois de mexer em porta, roda ou peça
  atualiza(){ const c = this.c, U = this.mc.U, q = c.quebradas || {}; c.raiz.updateMatrixWorld(true); this.inv.copy(this.lata.matrixWorld).invert(); this.ordem.forEach((K, i) => { const n = K.o.nome; if (c.p[n].userData.solta) K.me.updateWorldMatrix(true, false); U.uPecas.value[i].multiplyMatrices(this.inv, K.me.matrixWorld); U.uEstP.value[i] = this.vidros[n] ? this.vidros[n].U.uEst.value.x : q[n] ? 2 : 0; });
    c.rodas.forEach((r, i) => { if (!r) return; const b = c.F.rodas[r.k]; U.uPecas.value[MAX_P - 4 + i].multiplyMatrices(this.inv, r.cubo.matrixWorld).multiply(this.T.makeTranslation(-b.x, -b.y, -b.z)); U.uRodaG.value[i].x = c.giro[i]; }); }
  libera(){ for (const m of [this.lata, this.vid]){ m.removeFromParent(); m.geometry.dispose(); } for (const m of [this.mc.opaco, this.mc.vidro, this.mc.sombra]) m.dispose(); }
}
