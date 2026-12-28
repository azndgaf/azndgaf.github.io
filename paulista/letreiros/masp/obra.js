// Veste a malha da Obra com os materiais do trecho-vitrine sem criar chamada de desenho: entra no material único dela, depois da função `obra()`, e só
// troca o paralelepípedo e o asfalto. Concreto, vidro e calçada são da Obra, que levou para dentro a sujeira e o escorrido daqui (decisão da Direção, 28/12). A luz, a sombra e a chuva continuam as de lá.
//   import { vesteObra } from './letreiros/masp/obra.js?v=66';  await vesteObra(THREE, obra);   // uma vez, antes do obra.aquece()
import { COMUM, TIPOS, FOTO } from './glsl.js?v=66';
const RAIZ = new URL('../', import.meta.url).href, CAM = ['asfalto_h_cor', 'grao_c_cor', 'trinca_c_cor', 'asfalto_h_normal', 'asfalto_h_dados'], NCOR = 3;
async function pixels(url, n) { const b = await createImageBitmap(await (await fetch(url)).blob(), { colorSpaceConversion: 'none', premultiplyAlpha: 'none' }), c = Object.assign(document.createElement('canvas'), { width: n, height: n }), g = c.getContext('2d', { willReadFrequently: true }); g.translate(0, n); g.scale(1, -1); g.drawImage(b, 0, 0, n, n); b.close(); return g.getImageData(0, 0, n, n).data; }
export async function vesteObra(THREE, obra, { tam = 1024, gasto = 1, calcada = 'bloco' } = {}) {
  const pilha = async (l, srgb, ani) => { const d = new Uint8Array(tam * tam * 4 * l.length); await Promise.all(l.map(async (n, i) => d.set(await pixels(`${RAIZ}fonte/${n}.webp`, tam), i * tam * tam * 4))); const t = new THREE.DataArrayTexture(d, tam, tam, l.length); t.format = THREE.RGBAFormat; t.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; t.generateMipmaps = true; t.anisotropy = ani; t.needsUpdate = true; return t; };
  const [mCor, mDad, ru] = await Promise.all([pilha(CAM.slice(0, NCOR), true, 8), pilha(CAM.slice(NCOR), false, 4), new THREE.TextureLoader().loadAsync(RAIZ + 'tex/ruido.webp')]); ru.wrapS = ru.wrapT = THREE.RepeatWrapping; ru.colorSpace = THREE.NoColorSpace; ru.anisotropy = 4; ru.needsUpdate = true;
  const u = { mCor: { value: mCor }, mDad: { value: mDad }, tRu: { value: ru }, mGasto: { value: gasto } }, m = obra.mat.opaco;
  // cada tipo vira uma função; as fotos viram número de camada, e o que era uniforme vira valor escrito antes da chamada
  const corpo = (tipo, src) => { let t = src.replace(/uniform sampler2D [^;]+;/g, '').replace(/uniform (float|vec3|vec4) [^;]+;/g, '').replace('void corpo(', `void c_${tipo}(`); for (const [k, [f, s]] of Object.entries(FOTO[tipo === 'piso' ? calcada : tipo])) t = t.replace(new RegExp(`\\b${k}\\b`, 'g'), String(CAM.indexOf(f + '_' + s))); return t; };
  const comum = COMUM.replace(/varying vec3 vP, vNl; uniform mat3 normalMatrix; uniform float uChuva, uTempo; uniform sampler2D tRu;/, 'vec3 vP; float uChuva; uniform sampler2D tRu;').replace(/#ifndef FOTO_T[\s\S]*?#endif/, '');
  const GLSL = `uniform sampler2DArray mCor, mDad; uniform float mGasto;\n#define FOTO_T int\nvec4 tGr(int l, vec2 u, vec2 x, vec2 y){ return l<${NCOR}?textureGrad(mCor,vec3(u,float(l)),x,y):textureGrad(mDad,vec3(u,float(l-${NCOR})),x,y); }\n${comum}
    vec4 uPed, uFx; float uGasto, metal;
    ${corpo('paralelo', TIPOS.paralelo)}\n${calcada ? corpo('piso', TIPOS[calcada]) : ''}\n${corpo('asfalto', TIPOS.asfalto)}
    void maspVeste(vec3 V, float dist, vec3 N){ int tp=int(vOM.x+.5), l=int(vOM.y+.5); float p1=vOM.z/255., p2=vOM.w/255.; int pi=int(p1*10.+.5); bool cal=${calcada ? 'tp==4&&(pi==1||pi==2)' : 'false'}; if(tp!=3&&!cal&&!(tp==0&&l==10)) return; vP=vOP; uGasto=mGasto; uChuva=obMolha; px=max(max(length(oUx),length(oUy)),1e-5); molha=poca=0.; ao=1.; metal=0.; gd=vec2(0.); float mist=1.; vec2 q=vOU;
      if(tp==0&&l==10){ uPed=vec4(.19,.115,.007,0.); c_paralelo(q,N); ao*=vOA.z; }
      ${calcada ? 'else if(cal){ c_piso(vec2(vOA.x,vOA.y),N); }' : ''}
      else if(tp==3){ float W=p1*40., nf=floor(p2*10.+.5), d=-vOA.w; uFx=vec4(0.,W/max(nf,1.),nf,1.); c_asfalto(vec2(vOA.x,vOA.y),N); float am=smoothstep(.02,.10,oAlb.r-oAlb.b), mk=max(smoothstep(.16,.30,lum(oAlb)),am*smoothstep(.10,.2,oAlb.r)); mist=(1.-mk)*smoothstep(.38,.46,d); }
      else return;
      oAlb=mix(oAlb,max(cor,vec3(.004)),mist); oRug=mix(oRug,clamp(rug,.05,1.),mist); oMet=mix(oMet,metal,mist); oAO=mix(oAO,ao,mist); oTN=mix(oTN,vec3(gd,1.),mist);
      // a chuva de lá já escureceu o que troquei: refaço aqui com a porosidade certa
      if(obMolha>.01){ float por=smoothstep(.35,.85,rug), mo=max(molha,0.); if(mist>.5){ oAlb*=mix(1.,mix(.86,.54,por),mo*(1.-metal)); oRug=mix(oRug,mix(.36,.24,step(.7,N.y)),mo*.94); oPoca=poca; oRug=mix(oRug,.045,poca); oTN=mix(oTN,vec3(0.,0.,1.),poca*.97); } }
    }`;
  const velho = m.onBeforeCompile, chave = m.customProgramCacheKey?.() || ''; m.onBeforeCompile = (s, r) => { velho.call(m, s, r); Object.assign(s.uniforms, u); const a = 'obra(oV, oD, oNw);'; if (!s.fragmentShader.includes(a)) { console.error('vesteObra: o material da Obra mudou, não achei a chamada de obra()'); return; }
    s.fragmentShader = s.fragmentShader.replace('void main() {', GLSL + '\nvoid main() {').replace(a, `{ int tp0=int(vOM.x+.5), l0=int(vOM.y+.5); if(obMolha<=.01&&tp0==0&&l0==10){ oUx=dFdx(vOU); oUy=dFdy(vOU); oEmi=vec3(0.); oTN=vec3(0.,0.,1.); oMet=0.; oAO=1.; oPoca=0.; oRug=.8; oAlb=vec3(.2); } else obra(oV, oD, oNw); } maspVeste(oV, oD, oNw);`); };
  m.customProgramCacheKey = () => chave + '_masp'; m.needsUpdate = true; return { u, gasto: (v) => { u.mGasto.value = v; } };
}
