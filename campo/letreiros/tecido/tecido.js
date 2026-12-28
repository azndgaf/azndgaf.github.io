// Trama de roupa por cima de qualquer MeshStandardMaterial (o da Gente incluso). Medida em centímetros, sem UV: usa a roupa em repouso.
//   await carregaTramas(THREE);                      uma vez; 3 texturas para o jogo inteiro
//   vestePessoa(raiz, base, nome); vesteTrama(THREE, raiz, ficha, { chuva });   chuva: o {value} do jogo.js da Gente
//   materialTecido(THREE, 'moletom', { color })      peça avulsa, malha em metros
export const PANO = ['jeans', 'popeline', 'malha', 'moletom', 'ribana', 'flanelado', 'couro', 'linho'];
export const DE_PECA = { jeans: 0, calca: 1, social: 1, bermuda: 1, shorts: 1, short: 1, camisa: 1, camisa_curta: 1, saia: 1, vestido: 1, camiseta: 2, regata: 2, polo: 2, legging: 2, moletom: 3, casaco: 3, calca_moletom: 3, blusa: 3, jaqueta_jeans: 0, jaqueta: 6, jaqueta_couro: 6, bolsa: 6 };
const AQUI = new URL('./tex/', import.meta.url).href; let T = null, MASC = null, CASA = null;
export async function carregaTramas(THREE, base = AQUI) {
  if (T) return T; const I = await (await fetch(base + 'tramas.json')).json();
  const im = (u) => new Promise((ok, no) => new THREE.ImageLoader().load(base + u, ok, undefined, no)), cv = document.createElement('canvas'); cv.width = cv.height = 512; const cx = cv.getContext('2d', { willReadFrequently: true });
  const pilha = async (suf) => { const d = new Uint8Array(512 * 512 * 4 * PANO.length); let i = 0; for (const f of await Promise.all(PANO.map((n) => im(n + suf)))) { cx.drawImage(f, 0, 0); d.set(cx.getImageData(0, 0, 512, 512).data, 512 * 512 * 4 * i++); }
    const t = new THREE.DataArrayTexture(d, 512, 512, PANO.length); t.format = THREE.RGBAFormat; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; t.generateMipmaps = true; t.anisotropy = 8; t.needsUpdate = true; return t; };
  const [det, cor, tom] = await Promise.all([pilha('_det.webp'), pilha('_cor.webp'), im('tom.webp').then((f) => { const t = new THREE.Texture(f); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.generateMipmaps = true; t.anisotropy = 4; t.needsUpdate = true; return t; })]);
  // x: 1/lado em cm · y: força do relevo · z: penugem · w: canal do tom de longe (0 nenhum, 1 jeans, 2 moletom, 3 malha)
  const P = PANO.map((n) => new THREE.Vector4(1 / I[n].cm, I[n].forca, I[n].sheen, { jeans: 1, moletom: 2, malha: 3 }[I[n].tom] || 0)); T = { det, cor, tom, P, I }; return T;
}
const VERT = `
#ifdef TRAMA_ATR
attribute float aPano,aBraco;
#endif
varying vec3 vTp,vTn;flat varying int vPano;uniform mat3 uBra;uniform float uPano,uEsc;
#ifdef TRAMA_MASC
varying vec2 vTrUv;
#endif`;
const VERT2 = `{ vec3 q=position*100.*uEsc,m=normal;
#ifdef TRAMA_MASC
 q=q.xzy;m=m.xzy;vTrUv=uv;   // as pessoas do jogo têm a altura em Z
#endif
#ifdef TRAMA_ATR
 vPano=int(floor(aPano+.5)); if(aBraco!=0.){q.x*=aBraco;m.x*=aBraco;q=uBra*q;m=uBra*m;}
#else
 vPano=int(uPano);
#endif
 vTp=q;vTn=m; }`;
const FRAG = `
precision highp sampler2DArray;
varying vec3 vTp,vTn;flat varying int vPano;int trP=-1;
#ifdef TRAMA_MASC
uniform sampler2D tTrMasc;uniform vec4 uCasa;varying vec2 vTrUv;
#endif
vec3 nTr=vec3(0.);uniform sampler2DArray tTrDet,tTrCor;uniform sampler2D tTrTom;uniform vec4 uTr[8];uniform vec3 uFio2;uniform float uTrMolha;uniform float uTrama;
vec2 trR=vec2(0.);float trA=-1.,trPeso=0.,trPelo=0.;vec2 trU,trUx,trUy;
void trama(inout vec3 cor){
 trP=vPano;
#ifdef TRAMA_MASC
 trP=int(texture2D(tTrMasc,uCasa.xy+fract(vTrUv)*uCasa.zw).r*255.+.5)-1;
#endif
 if(trP<0||uTrama<.5)return; vec4 P=uTr[trP]; vec3 a=abs(vTn)/max(length(vTn),1e-6); vec3 dx=dFdx(vTp),dy=dFdy(vTp); trPelo=P.z;
 // projeção pelo lado que a peça olha; perto da quina mistura as duas
 vec2 h=a.xz/(a.x+a.z+1e-4); bool cima=a.y>.80; float w=cima?1.:smoothstep(.42,.58,h.y);
 vec2 uF=cima?vTp.xz:vTp.xy,uL=vTp.zy,Fx=cima?dx.xz:dx.xy,Fy=cima?dy.xz:dy.xy,Lx=dx.zy,Ly=dy.zy; bool f=w>=.5; trU=f?uF:uL;trUx=f?Fx:Lx;trUy=f?Fy:Ly;
 // tom de longe: 27 cm, foto
 if(P.w>.5){ vec3 t=textureGrad(tTrTom,trU/27.,trUx/27.,trUy/27.).rgb; float k=P.w<1.5?t.r:P.w<2.5?t.g:t.b; cor*=mix(1.,k*2.,P.w<1.5?.9:P.w<2.5?.8:.5); }
 float tx=max(length(trUx),length(trUy))*P.x*512.; trPeso=1.-smoothstep(14.,30.,tx); if(trPeso<=0.)return;
 vec3 q=vec3(trU*P.x,float(trP)); vec4 d=textureGrad(tTrDet,q,trUx*P.x,trUy*P.x),c=textureGrad(tTrCor,q,trUx*P.x,trUy*P.x);
 float m=f?1.-w:w; if(m>.02){ vec2 u2=f?uL:uF,x2=f?Lx:Fx,y2=f?Ly:Fy; vec3 q2=vec3(u2*P.x,q.z); d=mix(d,textureGrad(tTrDet,q2,x2*P.x,y2*P.x),m); c=mix(c,textureGrad(tTrCor,q2,x2*P.x,y2*P.x),m); }
 trR=(d.rg*2.-1.)*P.y*trPeso; trA=d.b; cor*=mix(1.,c.r*2.,trPeso*(1.-.35*uTrMolha));
 if(trP==0) cor=max(cor+(c.g-.13)*(uFio2*(.35+.65*smoothstep(0.,.12,dot(cor,vec3(.33))))-cor)*trPeso*.55,0.);
}`;
function liga(THREE, m, o, atr) {
  const antes = m.onBeforeCompile, chave = m.customProgramCacheKey?.bind(m), u = { tTrDet: { value: T.det }, tTrCor: { value: T.cor }, tTrTom: { value: T.tom }, uTr: { value: T.P }, uFio2: { value: new THREE.Color('#cfc6b2') }, uTrMolha: o.chuva || { value: 0 }, uTrama: o.liga || { value: 1 }, uBra: { value: o.bra || new THREE.Matrix3() }, uPano: { value: o.pano ?? 0 }, uEsc: { value: o.escala ?? 1 } };
  m.defines = { ...(m.defines || {}), ...(atr ? { TRAMA_ATR: '' } : {}), ...(o.casa ? { TRAMA_MASC: '' } : {}) }; if (o.casa) { u.tTrMasc = { value: MASC }; u.uCasa = { value: new THREE.Vector4(...o.casa) }; }
  m.onBeforeCompile = (s, r) => { antes?.call(m, s, r); Object.assign(s.uniforms, u);
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>' + VERT).replace('#include <begin_vertex>', '#include <begin_vertex>\n' + VERT2);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>' + FRAG).replace('#include <color_fragment>', '#include <color_fragment>\ntrama(diffuseColor.rgb);')
      .replace('#include <metalnessmap_fragment>', '#include <metalnessmap_fragment>\nif(trA>=0.)roughnessFactor=mix(roughnessFactor,trA*mix(1.,.62,uTrMolha),.9*trPeso);')
      .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
if(trPeso>0.){vec3 q0=dFdx(-vViewPosition),q1=dFdy(-vViewPosition),a=cross(q1,normal),b=cross(normal,q0),X=a*trUx.x+b*trUy.x,Y=a*trUx.y+b*trUy.y;float e=inversesqrt(max(max(dot(X,X),dot(Y,Y)),1e-20));vec3 nt=normal+(X*trR.x+Y*trR.y)*e*faceDirection;if(dot(nt,nt)>1e-12){nt=normalize(nt);nTr=(vec4(nt-normal,0.)*viewMatrix).xyz;normal=nt;}}`)
      // no jogo a luz da rua usa a normal da malha (vLN): o fio também entra nela, senão a trama some à sombra e à noite
      .replace(/normalize\(\s*vLN\s*\)/g, (a, i, tudo) => tudo.lastIndexOf('void main()', i) >= 0 ? 'normalize(vLN+nTr)' : a)
      // penugem: fibra em pé na borda pega a luz que chega, mesmo em pano escuro
      .replace('#include <aomap_fragment>', `#include <aomap_fragment>
if(trPelo>0.){float z=pow(1.-saturate(dot(normalize(vViewPosition),normal)),2.5)*trPelo*(1.-.8*uTrMolha);vec3 E=(reflectedLight.directDiffuse+reflectedLight.indirectDiffuse)/max(diffuseColor.rgb,vec3(.03));reflectedLight.indirectDiffuse+=E*z*mix(vec3(.28),diffuseColor.rgb,.6)*.55;}`);
    // última linha: nada de ponto inválido ou gigante, que vira quadrado preto depois do brilho
    { const f = s.fragmentShader, i = f.lastIndexOf('}'); s.fragmentShader = f.slice(0, i) + '\n{ uvec4 bL = floatBitsToUint(gl_FragColor) & 0x7fffffffu; if (any(greaterThanEqual(bL, uvec4(0x7f800000u)))) gl_FragColor = vec4(min(diffuseColor.rgb, vec3(1.))*.25, 1.); gl_FragColor = clamp(gl_FragColor, vec4(0.), vec4(60., 60., 60., 1.)); }\n' + f.slice(i); } };
  m.customProgramCacheKey = () => 'trama' + (atr ? 'A' : 'U') + (o.casa ? 'M' : '') + (chave ? chave() : ''); m.needsUpdate = true; return m;
}
export const materialTecido = (THREE, pano, { chuva, liga: l, escala, ...o } = {}) => liga(THREE, new THREE.MeshStandardMaterial({ roughness: .85, side: THREE.DoubleSide, ...o }), { chuva, liga: l, escala, pano: PANO.indexOf(pano) }, false);
/** põe a trama num material que já existe (posição em metros) */
export const poeTrama = (THREE, m, pano, { chuva, liga: l, escala } = {}) => liga(THREE, m, { chuva, liga: l, escala, pano: PANO.indexOf(pano) }, false);
/** ficha.cores = { jeans:'#33475f', camiseta:… }. Se a malha já trouxer o atributo _PANO (0 a 6, -1 = sem trama) ele vale; senão descobre pela cor, peça por peça */
export async function vesteTrama(THREE, raiz, ficha, o = {}) {
  await carregaTramas(THREE); const M = []; raiz.updateWorldMatrix(true, true); raiz.traverse((x) => { if (x.isMesh && x.material.map && /roupa/.test(x.material.name + x.name + (x.userData.parte || '') + (x.material.map.image?.src || x.material.map.source?.data?.src || ''))) M.push(x); });
  for (const x of M) { const g = x.geometry, n = g.attributes.position.count; if (!g.attributes.aPano) { g.setAttribute('aPano', g.attributes._pano || await adivinha(THREE, g, x.material.map, ficha)); }
    const { ab, bra } = bracos(THREE, x);
    // o triângulo é de um lado só: a troca de direção cai na costura da manga
    g.setAttribute('aBraco', new THREE.BufferAttribute(ab, 1)); if (g.index) separa(THREE, g); liga(THREE, x.material, { ...o, bra }, true); }
  return M;
}
// lado e direção de cada braço, para a trama correr ao longo da manga
function bracos(THREE, x, zup) {
  const g = x.geometry, n = g.attributes.position.count, ab = new Float32Array(n), si = g.attributes.skinIndex, sw = g.attributes.skinWeight; let bra = new THREE.Matrix3();
    if (x.skeleton) { const B = x.skeleton.bones, lado = B.map((b) => (/(Hand|Finger|Forearm|UpperArm|Torce)/.test(b.name) ? (/[ _]?L[ _]/.test(b.name) ? 1 : -1) : 0)), pos = (r) => { const i = B.findIndex((b) => r.test(b.name)); return i < 0 ? null : new THREE.Vector3().setFromMatrixPosition(x.skeleton.boneInverses[i].clone().invert()); };
      for (let i = 0; i < n; i++) { let s = 0; for (let k = 0; k < 4; k++) s += lado[si.getComponent(i, k)] * sw.getComponent(i, k); ab[i] = Math.abs(s) > .5 ? Math.sign(s) : 0; }
      const a = pos(/L[ _]UpperArm/), b = pos(/L[ _]Hand/); if (a && b) { if (zup) for (const v of [a, b]) [v.y, v.z] = [v.z, v.y]; const Y = a.clone().sub(b).normalize(); if (a.x < 0) { Y.x *= -1; for (let i = 0; i < n; i++) ab[i] *= -1; } const X = new THREE.Vector3().crossVectors(Y, new THREE.Vector3(0, 0, 1)).normalize(), Z = new THREE.Vector3().crossVectors(X, Y); bra.set(X.x, X.y, X.z, Y.x, Y.y, Y.z, Z.x, Z.y, Z.z); } }
  return { ab, bra };
}
function separa(THREE, g) { const I = g.index.array, ab = g.attributes.aBraco.array, pa = g.attributes.aPano.array, n = ab.length, novo = new Map(), de = [], N = Array.from(I); const poe = (i, s, p) => { if (ab[i] === s && pa[i] === p) return i; const k = i + '|' + s + '|' + p; if (!novo.has(k)) { novo.set(k, n + de.length); de.push([i, s, p]); } return novo.get(k); };
  for (let t = 0; t < N.length; t += 3) { const a = [N[t], N[t + 1], N[t + 2]], s = a.map((i) => ab[i]), p = pa[a[0]]; const m = s[0] === s[1] || s[0] === s[2] ? s[0] : s[1]; for (let k = 0; k < 3; k++) N[t + k] = poe(a[k], m, p); } if (!de.length) return;
  for (const [nome, at] of Object.entries(g.attributes)) { const z = at.itemSize, A = new at.array.constructor((n + de.length) * z); if (at.isInterleavedBufferAttribute) for (let i = 0; i < n; i++) for (let k = 0; k < z; k++) A[i * z + k] = at.data.array[i * at.data.stride + at.offset + k]; else A.set(at.array.subarray(0, n * z)); de.forEach(([i, s, p], j) => { for (let k = 0; k < z; k++) A[(n + j) * z + k] = A[i * z + k]; if (nome === 'aBraco') A[n + j] = s; if (nome === 'aPano') A[n + j] = p; }); g.setAttribute(nome, new THREE.BufferAttribute(A, z, at.normalized)); } g.setIndex(N); }
/** pessoas do jogo (paulista): a máscara diz o que é pele, camisa e calça. Uma vez: await carregaPessoas(THREE) */
export async function carregaPessoas(THREE, base = AQUI) { await carregaTramas(THREE, base); if (MASC) return; CASA = await (await fetch(base + 'pessoas_tecido.json')).json(); const im = await new Promise((ok, no) => new THREE.ImageLoader().load(base + 'pessoas_tecido.png', ok, undefined, no)); MASC = new THREE.Texture(im); MASC.minFilter = MASC.magFilter = THREE.NearestFilter; MASC.generateMipmaps = MASC.flipY = false; MASC.needsUpdate = true; }
/** cena: o modelo da pessoa; mat: o material do corpo, já com a luz do jogo. Chame antes de clonar o esqueleto */
export function vesteJogo(THREE, cena, mat, nome, o = {}) { const k = CASA.casa[nome]; if (!k) return false; let x = null; cena.updateWorldMatrix(true, true); cena.traverse((m) => { if (m.isSkinnedMesh && !/head|opacity/i.test(m.material.name)) x = m; }); if (!x) return false; const g = x.geometry, { ab, bra } = bracos(THREE, x, true), n = ab.length;
  g.setAttribute('aPano', new THREE.BufferAttribute(new Float32Array(n), 1)); g.setAttribute('aBraco', new THREE.BufferAttribute(ab, 1)); if (g.index) separa(THREE, g); liga(THREE, mat, { ...o, bra, casa: [k[0] / CASA.col, k[1] / CASA.lin, 1 / CASA.col, 1 / CASA.lin] }, true); return true; }
async function adivinha(THREE, g, mapa, ficha) { const n = g.attributes.position.count, P = g.attributes.position, U = g.attributes.uv, r = new Float32Array(n).fill(-1), cs = Object.entries(ficha.cores || {}).map(([p, c]) => { const k = new THREE.Color(c); return { p, id: DE_PECA[p] ?? -1, v: [k.r, k.g, k.b].map((x) => Math.pow(x, 1 / 2.2) * 255) }; });
  while (!(mapa.image && (mapa.image.naturalWidth ?? mapa.image.width))) await new Promise((ok) => setTimeout(ok, 30)); const c = document.createElement('canvas'); c.width = c.height = 512; const x = c.getContext('2d', { willReadFrequently: true }); x.drawImage(mapa.image, 0, 0, 512, 512); const d = x.getImageData(0, 0, 512, 512).data;
  const pai = Int32Array.from({ length: n }, (_, i) => i), acha = (i) => { while (pai[i] !== i) i = pai[i] = pai[pai[i]]; return i; }, sol = new Map(); for (let i = 0; i < n; i++) { const k = [P.getX(i), P.getY(i), P.getZ(i)].map((v) => Math.round(v * 1e5)).join(); if (sol.has(k)) pai[acha(i)] = acha(sol.get(k)); else sol.set(k, i); } const I = g.index.array; for (let t = 0; t < I.length; t += 3) { pai[acha(I[t])] = acha(I[t + 1]); pai[acha(I[t + 2])] = acha(I[t + 1]); }
  const voto = new Map(); for (let i = 0; i < n; i++) { const k = ((Math.min(511, Math.max(0, U.getY(i) * 512 | 0))) * 512 + Math.min(511, Math.max(0, U.getX(i) * 512 | 0))) * 4, q = [d[k], d[k + 1], d[k + 2]]; let b = 0, bd = 1e9; cs.forEach((e, j) => { const z = Math.hypot(q[0] - e.v[0], q[1] - e.v[1], q[2] - e.v[2]); if (z < bd) { bd = z; b = j; } }); const a = acha(i); if (!voto.has(a)) voto.set(a, new Float32Array(cs.length)); voto.get(a)[b]++; }
  for (let i = 0; i < n; i++) { const v = voto.get(acha(i)); let b = 0; for (let j = 1; j < v.length; j++) if (v[j] > v[b]) b = j; r[i] = cs[b]?.id ?? -1; } g.userData.panos = [...voto].map(([, v]) => cs[v.indexOf(Math.max(...v))]?.p); return new THREE.BufferAttribute(r, 1); }
