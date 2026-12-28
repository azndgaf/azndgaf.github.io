// Folha de árvore com frente, verso e luz atravessando, dentro do material de recorte da Obra. Nenhuma chamada nem triângulo a mais; uma textura a mais.
//   import { vesteFolha } from './letreiros/folha/folha.js?v=70';  await vesteFolha(THREE, obra);   // uma vez, antes do obra.aquece()
// Troca o quadro de folhas do atlas (cor e recorte), a conta de cor do tipo 8 e a luz direta. Quem usa folhas em `placas` ou `cartazes` não muda.
const RAIZ = new URL('./', import.meta.url).href;
async function pixels(url, n) { const b = await createImageBitmap(await (await fetch(url)).blob(), { colorSpaceConversion: 'none', premultiplyAlpha: 'none' }), c = Object.assign(document.createElement('canvas'), { width: n, height: n }), g = c.getContext('2d', { willReadFrequently: true }); g.translate(0, n); g.scale(1, -1); g.drawImage(b, 0, 0, n, n); b.close(); return g.getImageData(0, 0, n, n).data; }
export const FOLHA_GLSL = `
uniform sampler2D tFolha; uniform vec4 uFolha; // passa, tinta da árvore, inclinação, brilho
float foPassa=0.; vec3 foNf=vec3(0.,1.,0.), foT=vec3(0.);
void folhaVeste(vec3 V,float dist){ if(int(vOM.x+.5)!=8) return; bool cheio=vOA.x>1.5; vec2 q=cheio?vOU:vec2(vOU.x*.25,.75+vOU.y*.25); if(q.x>.5||q.y<.5) return; vec2 e=vec2(cheio?1.:.25), ux=dFdx(vOU)*e, uy=dFdy(vOU)*e;
 vec3 c=textureGrad(obAtlas,vec3(q,2.),ux*.7,uy*.7).rgb; vec2 q2=(q-vec2(0.,.5))*2.; vec3 d=textureGrad(tFolha,q2,ux*1.4,uy*1.4).rgb; float p2=vOM.w/255., p1=vOM.z/255.;
 // a tinta da árvore muda a folha pela metade: serve para separar uma espécie da outra, não para pintar
 vec3 tn=clamp(vOK.rgb/vec3(.150,.206,.047),.55,1.7); tn=mix(vec3(1.),tn,uFolha.y); float v=.66+.36*p2;
 // face do cartão que olha para a câmera
 vec3 a=dFdx(vOP), b=dFdy(vOP), n=cross(a,b); float ln=dot(n,n); n=ln>1e-24?n*inversesqrt(ln):-V; if(dot(n,V)>0.) n=-n; bool atras=!gl_FrontFacing; float l=dot(c,vec3(.21,.72,.07)); vec3 ver=vec3(.068,.105,.042)*clamp(l/.075,.5,1.5); if(atras) c=mix(c,ver,.45);
 vec3 s1=cross(b,n), s0=cross(n,a); vec3 T=s1*ux.x+s0*uy.x, B=s1*ux.y+s0*uy.y; float iv=1./sqrt(max(max(dot(T,T),dot(B,B)),1e-20)); vec2 r=(d.rg*2.-1.)*uFolha.z*(1.-smoothstep(12.,60.,dist)*.6); foNf=normalize(n+(T*r.x+B*-r.y)*iv);
 float ao=vOA.z; oAlb=c*vec3(.70,.64,.52)*tn*v*mix(.42,.86,ao); foPassa=d.b*uFolha.x*mix(.25,1.,ao); foT=vec3(.052,.092,.014)*mix(vec3(1.),tn,.7)*mix(.75,1.25,clamp(l/.12,0.,1.));
 oRug=atras?.82:.58; oEmi=vec3(0.); oAO=ao*mix(.6,1.,ao); if(obMolha>.01){ oAlb*=mix(1.,.78,obMolha); oRug=mix(oRug,.46,obMolha*.8); } }`;
const LUZ = `
void RE_Direct_Folha(const in IncidentLight directLight,const in vec3 geometryPosition,const in vec3 geometryNormal,const in vec3 geometryViewDir,const in vec3 geometryClearcoatNormal,const in PhysicalMaterial material,inout ReflectedLight reflectedLight){
 if(foPassa<=0.){ RE_Direct_Physical(directLight,geometryPosition,geometryNormal,geometryViewDir,geometryClearcoatNormal,material,reflectedLight); return; }
 // metade volume da copa, metade a folha de verdade: a copa continua redonda e cada folha acende ou apaga sozinha
 vec3 nf=normalize((viewMatrix*vec4(foNf,0.)).xyz); float s=dot(nf,directLight.direction), k=dot(geometryNormal,directLight.direction), fr=saturate(mix(k,s,.55)), tr=saturate(-s*.85+.15)*saturate(.55+.45*k+.35);
 reflectedLight.directDiffuse+=directLight.color*fr*BRDF_Lambert(material.diffuseColor)+directLight.color*tr*foPassa*BRDF_Lambert(foT)*1.45;
 reflectedLight.directSpecular+=directLight.color*saturate(s)*.45*BRDF_GGX(directLight.direction,geometryViewDir,nf,material); }
#undef RE_Direct
#define RE_Direct RE_Direct_Folha
`;
export async function vesteFolha(THREE, obra, { passa = 1, tinta = .5, inclina = .8, brilho = .022, guarda = false } = {}) {
  const [c, a, d] = await Promise.all(['cor', 'alfa', 'det'].map((n) => pixels(`${RAIZ}folhas_${n}.webp`, 1024))), at = obra.mat.u.obAtlas.value, L = at.image.width, W = at.image.data, cam = 2 * L * L * 4;
  for (let k = 0; k < a.length; k += 4) c[k + 3] = a[k];
  const linha = (y) => cam + (y + L - 1024) * L * 4, velhas = guarda ? new Uint8Array(1024 * 4096) : null; if (guarda) for (let y = 0; y < 1024; y++) velhas.set(W.subarray(linha(y), linha(y) + 4096), y * 4096);
  const poe = (f) => { for (let y = 0; y < 1024; y++) W.set(f.subarray(y * 4096, y * 4096 + 4096), linha(y)); at.needsUpdate = true; }; poe(c);
  const t = new THREE.DataTexture(new Uint8Array(d.buffer), 1024, 1024, THREE.RGBAFormat); t.wrapS = t.wrapT = THREE.ClampToEdgeWrapping; t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; t.generateMipmaps = true; t.anisotropy = 4; t.needsUpdate = true;
  const u = { tFolha: { value: t }, uFolha: { value: new THREE.Vector4(passa, tinta, inclina, brilho) } }, m = obra.mat.recorte, velho = m.onBeforeCompile, chave = m.customProgramCacheKey?.() || '';
  const novo = (s, r) => { velho.call(m, s, r); Object.assign(s.uniforms, u); const g = 'obra(oV, oD, oNw);', p = '#include <lights_physical_pars_fragment>'; if (!s.fragmentShader.includes(g) || !s.fragmentShader.includes(p)) { console.error('vesteFolha: o material da Obra mudou, não achei onde entrar'); return; }
    s.fragmentShader = s.fragmentShader.replace(p, p + LUZ).replace(g, g + ' folhaVeste(oV, oD);')
      .replace('material.specularColor = vec3(.02); material.specularF90 = .12;', 'material.specularColor = vec3(foPassa > 0. ? uFolha.w : .02); material.specularF90 = foPassa > 0. ? .10 : .12;')
      .replace('#include <aomap_fragment>', '#include <aomap_fragment>\nif(foPassa>0.) reflectedLight.indirectDiffuse += reflectedLight.indirectDiffuse/max(diffuseColor.rgb,vec3(.02))*foT*foPassa*.22;');
    // as funções precisam vir antes da luz, que lê foPassa
    s.fragmentShader = s.fragmentShader.replace('#include <lights_physical_pars_fragment>', FOLHA_GLSL + '\n#include <lights_physical_pars_fragment>'); };
  const liga = (v) => { m.onBeforeCompile = v ? novo : velho; m.customProgramCacheKey = () => chave + (v ? '_folha' : ''); m.needsUpdate = true; if (guarda) poe(v ? c : velhas); }; m.onBeforeCompile = novo; m.customProgramCacheKey = () => chave + '_folha'; m.needsUpdate = true;
  return { u, liga, // liga(false) volta ao de antes; precisa de guarda: true
    ajusta: (v) => u.uFolha.value.set(v.passa ?? u.uFolha.value.x, v.tinta ?? u.uFolha.value.y, v.inclina ?? u.uFolha.value.z, v.brilho ?? u.uFolha.value.w) };
}
