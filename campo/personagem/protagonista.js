// Ela e ele: veste os GLB de protagonistas/ com pele e cabelo do Materiais (letreiros/pele/pele.js) e a luz do jogo (lit). Olho, camiseta e sombra de perto são daqui.
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { vestePeleJogo } from '../letreiros/pele/pele.js';
import { materialFio } from './fio.js?v=2612281916';
const BASE = new URL('./protagonistas/', import.meta.url).href, VER = new URL(import.meta.url).search;       // a mesma versão do endereço vale para malha e textura
const tex = (u, srgb, an = 8) => new Promise((ok, no) => new THREE.TextureLoader().load(BASE + u + VER, (t) => { t.flipY = false; t.anisotropy = an; t.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace; ok(t); }, undefined, no));
export const FICHAS = { ela: { nome: 'Ela', palp: .28, fio: [.030, .0165, .0095], iris: [.018, .0088, .0048], iris2: [.050, .022, .0095], pano: [.55, .50, .42] }, ele: { nome: 'Ele', palp: .16, fio: [.030, .0185, .0115], iris: [.020, .0105, .0060], iris2: [.060, .029, .013], pano: [.050, .075, .085] } };

/* ---------- vida: a cabeça gira no pescoço, o globo gira no lugar, a pálpebra fecha ---------- */
const novaVida = (olhos, raio) => ({ uRE: { value: raio * 1.084 }, uCab: { value: new THREE.Matrix3() }, uOlhar: { value: new THREE.Matrix3() }, uPiv: { value: new THREE.Vector3(0, -.115, -.070) }, uOlhos: { value: olhos.map((c) => new THREE.Vector3(...c)) }, uPis: { value: 0 }, uResp: { value: 0 }, uExpr: { value: new Float32Array(12) }, tExpr: { value: null } });
const temEx = (n) => n === 'cabeca' || n === 'pelo';
const V_PARS = (n) => `uniform float uResp;${n === 'umido' ? 'uniform float uExpr[12];attribute float _boca;varying float vDen;' : ''}${temEx(n) ? `uniform float uExpr[12];uniform int ${n === 'pelo' ? 'uNP' : 'uNC'};uniform highp sampler2D ${n === 'pelo' ? 'tExprP' : 'tExprC'};
vec3 pEx(int d){vec3 s=vec3(0.);for(int k=0;k<12;k++){float w=uExpr[k];if(w<.002)continue;int i=gl_VertexID+(k+d*12)*NV_EX;s+=w*texelFetch(${n === 'pelo' ? 'tExprP' : 'tExprC'},ivec2(i%2048,i/2048),0).xyz;}return s;}`.replace('NV_EX', n === 'pelo' ? 'uNP' : 'uNC') : ''}uniform mat3 uCab,uOlhar;uniform vec3 uPiv,uOlhos[2];uniform float uRE;uniform float uPis;${n === 'cabeca' || n === 'pelo' ? 'attribute vec3 _pisca;' : ''}
float pCab(vec3 p){return ${n === 'camisa' ? '0.' : n === 'cabeca' ? 'smoothstep(-.170,-.100,p.y+clamp(-p.z-.03,0.,.1)*.32)*(1.-smoothstep(.058,.088,abs(p.x))*smoothstep(-.085,-.115,p.y))' : '1.'};}
vec3 pPos(vec3 p){vec3 q=p;${temEx(n) ? 'q+=pEx(0);' : ''}${n === 'cabeca' || n === 'pelo' ? '{float lp=smoothstep(.0002,.0015,length(_pisca));q+=_pisca*uPis;vec3 ce=p.x>0.?uOlhos[0]:uOlhos[1],de=q-ce;float re=length(de);q=ce+de*mix(1.,max(1.,uRE/re),lp*clamp(uPis*5.,0.,1.));}' : ''}${n === 'olho' ? 'vec3 ce=p.x>0.?uOlhos[0]:uOlhos[1];q=ce+uOlhar*(q-ce);' : ''}${n === 'umido' ? '{vDen=step(1.5,_boca);float a=.12217*uExpr[9]*(_boca-2.*vDen),c=cos(a),s=sin(a),y=q.y+.016,z=q.z+.076;q.y=y*c-z*s-.016;q.z=y*s+z*c-.076;}' : ''}q=mix(q,uPiv+uCab*(q-uPiv),pCab(p));float pr=smoothstep(-.105,-.215,p.y);return q+uResp*pr*vec3(p.x*.018,.0052,.0040*smoothstep(-.16,-.02,p.z));}
vec3 pNor(vec3 n,vec3 p){${n === 'olho' ? 'n=uOlhar*n;' : ''}${n === 'cabeca' ? 'n=normalize(n+pEx(1));' : ''}return normalize(mix(n,uCab*n,pCab(p)));}
`;
/* ---------- sombra de perto: um mapa de 1024 só desta pessoa, uns 0,6 mm por ponto ---------- */
export class SombraPerto {
  constructor(raio = .34, lado = 1024){ this.raio = raio; this.lado = lado; this.rt = new THREE.WebGLRenderTarget(lado, lado, { type: THREE.FloatType, format: THREE.RedFormat, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter }); this.cam = new THREE.OrthographicCamera(-raio, raio, raio, -raio, .01, 4); this.cena = new THREE.Scene(); this.pares = [];
    const mt = (fio, n, vida) => new THREE.ShaderMaterial({ side: THREE.DoubleSide, uniforms: { tF: { value: fio }, ...vida }, vertexShader: this.pars(n) + 'varying float d;varying vec2 u;void main(){u=uv;vec4 p=modelViewMatrix*vec4(pPos(position),1.);d=-p.z;gl_Position=projectionMatrix*p;}', fragmentShader: `varying float d;varying vec2 u;uniform sampler2D tF;void main(){${fio ? 'if(texture2D(tF,u).a<.50+.48*fract(52.9829*fract(dot(gl_FragCoord.xy,vec2(.0671,.00583)))))discard;' : ''}gl_FragColor=vec4(d);}` }); this.mt = mt;
    this.u = { tPerto: { value: this.rt.texture }, uPM: { value: new THREE.Matrix4() }, uPS: { value: new THREE.Vector3(0, 1, 0) }, uPR: { value: new THREE.Vector4(raio, lado, 0, 0) } }; }
  poe(o, fio, vida){ const m = new THREE.Mesh(o.geometry, this.mt(fio, o.name, vida)); m.matrixAutoUpdate = false; m.frustumCulled = false; this.cena.add(m); this.pares.push([o, m]); }
  /** dir: para o sol; centro: meio da cabeça, no mundo */
  passo(R, dir, centro){ this.u.uPS.value.copy(dir); this.u.uPR.value.z = dir.y > 0 ? 1 : 0; if (dir.y <= 0) return; const c = this.cam; c.position.copy(centro).addScaledVector(dir, 2); c.up.set(0, 1, 0); c.lookAt(centro); c.updateMatrixWorld(); for (const [o, m] of this.pares){ o.updateWorldMatrix(true, false); m.matrix.copy(o.matrixWorld); m.matrixWorld.copy(o.matrixWorld); }
    this.u.uPM.value.copy(c.matrixWorldInverse); const a = R.getRenderTarget(), cc = R.getClearColor(new THREE.Color()), ca = R.getClearAlpha(); R.setRenderTarget(this.rt); R.setClearColor(0xffffff, 1); R.clear(); const at = R.autoClear; R.autoClear = false; this.cena.background = null; R.render(this.cena, c); R.autoClear = at; R.setRenderTarget(a); R.setClearColor(cc, ca); }
}
const PERTO = /* glsl */`
uniform highp sampler2D tPerto; uniform mat4 uPM; uniform vec4 uPR; uniform vec3 uPS;
// 1: calcula uma vez por ponto (o material pede duas); 2: de costas para o sol, ou sem nada na frente, sai antes da conta cara
float gSP = -1.;
float sombraPerto_(vec3 w, vec3 n){ vec3 p = (uPM*vec4(w + n*.0026, 1.)).xyz; vec2 q = (p.xy/uPR.x*.5 + .5)*uPR.y; float z = -p.z - .0022; if(q.x < 4. || q.y < 4. || q.x > uPR.y - 4. || q.y > uPR.y - 4.) return 1.;
  float bl = 0., nb = 0.; for(int i = 0; i < 9; i++){ vec2 o = vec2(float(i%3) - 1., float(i/3) - 1.)*4.; float d = texelFetch(tPerto, ivec2(q + o), 0).r; if(d < z && d > 0.){ bl += z - d; nb += 1.; } } float dl = dot(n, uPS); if(nb < .5) return smoothstep(-.24, .14, dl); if(dl < -.30) return 0.;
  float r = clamp(1.1 + (nb > 0. ? bl/nb : 0.)*26., 1.1, 6.), s = 0., g = 0.; for(int y = -2; y <= 2; y++) for(int x = -2; x <= 2; x++){ if(((x + y) & 1) != 0) continue; vec2 o = vec2(float(x), float(y))*.5*r, t = q + o - .5, b = floor(t), f = t - b; ivec2 k = ivec2(b); vec4 a = vec4(texelFetch(tPerto, k, 0).r, texelFetch(tPerto, k + ivec2(1, 0), 0).r, texelFetch(tPerto, k + ivec2(0, 1), 0).r, texelFetch(tPerto, k + ivec2(1, 1), 0).r); a = step(vec4(z), a); float pe = exp(-dot(o, o)/(r*r)); s += pe*mix(mix(a.x, a.y, f.x), mix(a.z, a.w, f.x), f.y); g += pe; } float real = nb > 0. ? smoothstep(.0035, .011, bl/nb) : 0., f = s/g, lisa = smoothstep(-.24, .14, dl)*mix(1., f, smoothstep(.03, .24, dl)); return mix(lisa, f, real); }
float sombraPerto(vec3 w, vec3 n){ if(uPR.z < .5) return 1.; if(gSP < 0.) gSP = sombraPerto_(w, n); return gSP; }
`;
const comSombra = (m, som, n, vida, pars) => { const ob = m.onBeforeCompile, ck = m.customProgramCacheKey; m.customProgramCacheKey = () => ck.call(m) + '|perto'; m.onBeforeCompile = (s, r) => { ob.call(m, s, r); Object.assign(s.uniforms, som.u, vida); s.vertexShader = troca(troca(troca(s.vertexShader, '#include <common>', '#include <common>\n' + pars(n)), '#include <beginnormal_vertex>', '#include <beginnormal_vertex>\nobjectNormal=pNor(objectNormal,position);'), '#include <begin_vertex>', '#include <begin_vertex>\ntransformed=pPos(position);'); s.fragmentShader = s.fragmentShader.replace(/sunShadow\(vLW, (Nm|normalize\(vLN\))\)/g, (a, n) => `(${a}*sombraPerto(vLW, ${n}))`); const i = s.fragmentShader.lastIndexOf('void main() {'), j = s.fragmentShader.indexOf('varying vec3 vLW;'); s.fragmentShader = s.fragmentShader.slice(0, j) + PERTO + s.fragmentShader.slice(j); }; };

const RUIDO = `float h13(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
float vn(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h13(i),h13(i+vec3(1,0,0)),f.x),mix(h13(i+vec3(0,1,0)),h13(i+vec3(1,1,0)),f.x),f.y),mix(mix(h13(i+vec3(0,0,1)),h13(i+vec3(1,0,1)),f.x),mix(h13(i+vec3(0,1,1)),h13(i+vec3(1,1,1)),f.x),f.y),f.z);}`;
const troca = (s, a, b) => { if (!s.includes(a)) console.warn('protagonista: faltou', a.slice(0, 40)); return s.replace(a, () => b); };

function pele(cor, det, chuva){ const m = new THREE.MeshStandardMaterial({ map: cor, roughness: 1, envMapIntensity: .72 });
  return [m, (s) => { s.uniforms.tDet = { value: det }; s.uniforms.uChuva = chuva; s.vertexShader = troca(troca(s.vertexShader, '#include <common>', '#include <common>\nattribute vec3 color;varying float vCeu,vFino;'), '#include <begin_vertex>', '#include <begin_vertex>\nvCeu=color.r;vFino=color.g;'); let f = s.fragmentShader;
    f = troca(f, '#include <common>', '#include <common>\nuniform sampler2D tDet;uniform float uChuva;vec4 gDet;varying float vCeu,vFino;');
        f = troca(f, '#include <map_fragment>', 'vec4 tc=texture2D(map,vMapUv);gDet=texture2D(tDet,vMapUv);{float l=dot(tc.rgb,vec3(.2126,.7152,.0722));tc.rgb=max(mix(vec3(l),tc.rgb,1.16),0.)*vec3(1.13,1.075,1.06);}diffuseColor.rgb*=tc.rgb;');
    f = troca(f, '#include <roughnessmap_fragment>', 'float roughnessFactor=gDet.b*mix(1.,.55,uChuva);');
    f = troca(f, '#include <normal_fragment_maps>', '{vec3 q0=dFdx(-vViewPosition),q1=dFdy(-vViewPosition);vec2 s0=dFdx(vMapUv),s1=dFdy(vMapUv);vec3 a=cross(q1,normal),b=cross(normal,q0),T=normalize(a*s0.x+b*s1.x+1e-9),B=normalize(a*s0.y+b*s1.y+1e-9);vec2 r=(gDet.rg*2.-1.)*1.35;normal=normalize(normal-(T*r.x-B*r.y)*faceDirection);}\n#include <normal_fragment_maps>');
    s.fragmentShader = f; }]; }

function olho(F){ const m = new THREE.MeshStandardMaterial({ roughness: .06, envMapIntensity: .15 });
  return [m, (s) => { s.uniforms.uI1 = { value: new THREE.Vector3(...F.iris) }; s.uniforms.uPalp = { value: F.palp }; s.uniforms.uI2 = { value: new THREE.Vector3(...F.iris2) };
    s.vertexShader = troca(troca(s.vertexShader, '#include <common>', '#include <common>\nattribute vec3 _ol;varying vec3 vL,vCam,vF;'), '#include <begin_vertex>', '#include <begin_vertex>\nvL=_ol;vF=uOlhar*_ol;vCam=normalize(transpose(uOlhar)*transpose(uCab)*((inverse(modelMatrix)*vec4(cameraPosition,1.)).xyz-transformed));');
    let f = troca(s.fragmentShader, '#include <common>', `#include <common>\nvarying vec3 vL,vCam,vF;uniform vec3 uI1,uI2;uniform float uPalp;\n${RUIDO}`);
    f = troca(f, '#include <map_fragment>', `{ vec3 V=normalize(vCam),n=normalize(vL); float rr=length(vL.xy); const float RI=.462,ZI=.845; vec3 nc=normalize(vec3(vL.xy*1.45,max(vL.z,.05)));
      // o raio dobra na córnea e bate no plano da íris, no fundo
      vec3 T=refract(-V,nc,1./1.336); float k=(vL.z-ZI)/max(.12,-T.z); vec2 q=vL.xy+T.xy*k*step(.3,vL.z); float ri=length(q)/RI,an=atan(q.y,q.x),lim=smoothstep(1.07,.93,rr/RI+(vn(vL*9.)-.5)*.05)*step(0.,vL.z);
      vec3 p=vL*3.2; float v1=pow(1.-abs(2.*vn(p*vec3(1.1,3.6,2.)+vn(p*3.)*1.5)-1.),14.),v2=pow(1.-abs(2.*vn(p*vec3(2.4,7.,4.)+9.)-1.),16.),lado=smoothstep(.50,1.0,abs(vL.x));
      vec3 e=vec3(.285,.232,.205)*(.92+.16*vn(vL*5.)); e=mix(e,vec3(.34,.150,.115),lado*.62+.05); e=mix(e,vec3(.46,.10,.07),clamp((v1*.7+v2*.45)*(.18+.9*lado),0.,.55));
      const float PU=.36; float r1=clamp((ri-PU)/(1.-PU),0.,1.); vec2 c1=vec2(cos(an),sin(an)); float f1=vn(vec3(c1*15.,ri*1.6)),f2=vn(vec3(c1*34.,ri*3.+4.)),f3=vn(vec3(c1*6.,ri*4.+9.)),fib=f1*.55+f2*.45,col=exp(-pow((r1-.24-(f3-.5)*.2)/.16,2.));
      vec3 i=mix(uI1,uI2,clamp(col*.8+(fib-.5)*1.5+.25,0.,1.)); i*=.55+.95*fib; i*=1.-.45*smoothstep(.5,.3,f3)*smoothstep(.2,.5,r1); i*=mix(1.,.16,smoothstep(.70,1.0,ri)); vec3 l=normalize(vec3(.2,.7,.7)); i*=.65+.9*smoothstep(-.5,.9,dot(-q/RI,l.xy)); i*=.80;
      i=mix(i,vec3(.0018),smoothstep(PU+.03,PU-.03,ri)); vec3 c=mix(e,i,lim);
      // sombra da pálpebra e dos cílios em cima, um pouco embaixo e nos cantos
      { float a=vF.y-uPalp*(1.-.45*vF.x*vF.x); c*=mix(vec3(.13,.10,.09),vec3(1.),smoothstep(.03,-.40,a))*mix(.60,1.,smoothstep(-.50,-.24,vF.y))*mix(.58,1.,smoothstep(1.0,.62,abs(vF.x))); } diffuseColor.rgb=c; }`);
    f = troca(f, '#include <roughnessmap_fragment>', 'float roughnessFactor=mix(.16,.035,smoothstep(.62,.48,length(vL.xy)));');
    f = troca(f, '#include <normal_fragment_maps>', '{ vec3 p=vL*8.; float f=smoothstep(.48,.66,length(vL.xy)); normal=normalize(normal+vec3(vn(p)-.5,vn(p+7.)-.5,vn(p+13.)-.5)*.09*f); }');
    // brilho do sol e do céu some onde a pálpebra tapa
    f = troca(f, '#include <lights_fragment_end>', `#include <lights_fragment_end>\n{ float t=mix(.12,1.,smoothstep(uPalp+.02,uPalp-.14,vF.y)); reflectedLight.directSpecular*=t; reflectedLight.indirectSpecular*=t;
      // a janela de céu que todo olho ao ar livre carrega: um recorte claro em cima, de lado, dobrado pela córnea
      vec3 Vc=normalize(vCam),nl=normalize(vec3(vL.xy*1.45,max(vL.z,.05))),rr=reflect(-Vc,nl); float jn=smoothstep(.20,.30,rr.y)*smoothstep(.80,.60,rr.y)*smoothstep(-.42,-.30,rr.x)*smoothstep(.36,.24,rr.x)*smoothstep(.60,.52,length(vL.xy)); reflectedLight.directSpecular+=uAmb*jn*.34*mix(.25,1.,t); }`);
    s.fragmentShader = f; }]; }

function pano(F, chuva, listra){ const m = new THREE.MeshStandardMaterial({ color: new THREE.Color(...F.pano), roughness: .92, envMapIntensity: .3, side: THREE.DoubleSide });
  return [m, (s) => { s.uniforms.uChuva = chuva; s.vertexShader = troca(troca(s.vertexShader, '#include <common>', '#include <common>\nattribute vec3 color;varying float vCeu;varying vec2 vP;varying vec3 vQ;'), '#include <begin_vertex>', '#include <begin_vertex>\nvCeu=color.r;vP=uv;vQ=position*100.;');
    let f = troca(s.fragmentShader, '#include <common>', `#include <common>\nuniform float uChuva;varying float vCeu;varying vec2 vP;varying vec3 vQ;\n${RUIDO}`);
    // malha de algodão; na gola, ribana com sulco de 2 mm e pesponto duplo embaixo
    f = troca(f, '#include <map_fragment>', '{ float g=step(-1.85,vP.y),px=fwidth(vP.x)+fwidth(vP.y); diffuseColor.rgb*=.90+.20*vn(vQ*1.6)*vn(vQ*7.)*2.; float a=1.-smoothstep(.02,.09,px); diffuseColor.rgb*=1.-a*.20*(.5+.5*cos(vP.x*31.4))*g; float sp=exp(-pow((vP.y+2.05)/.028,2.))+exp(-pow((vP.y+2.32)/.028,2.)); diffuseColor.rgb*=1.-.30*sp*smoothstep(.1,.4,sin(vP.x*24.)+.4)*(1.-smoothstep(.03,.10,px)); diffuseColor.rgb*=mix(.35,1.,clamp(vCeu,0.,1.))*mix(1.,.45,uChuva); diffuseColor.rgb*=1.-.45*exp(-pow((vP.y+1.88)/.07,2.)); }');
    f = troca(f, '#include <roughnessmap_fragment>', 'float roughnessFactor=mix(.92,.5,uChuva);');
    f = troca(f, '#include <normal_fragment_maps>', '{ float px=fwidth(vP.x)+fwidth(vP.y),a=1.-smoothstep(.02,.09,px),g=step(-1.85,vP.y); vec3 tx=normalize(dFdx(-vViewPosition)*dFdx(vP.x)+dFdy(-vViewPosition)*dFdy(vP.x)+1e-9); normal=normalize(normal+tx*sin(vP.x*31.4)*.45*g*a+(vec3(vn(vQ*9.),vn(vQ*9.+5.),vn(vQ*9.+9.))-.5)*.28*(1.-g)); }');
    s.fragmentShader = f; }]; }
function umido(chuva){ const m = new THREE.MeshStandardMaterial({ color: new THREE.Color(.34, .20, .17), vertexColors: true, roughness: .16, envMapIntensity: 1.2 }); return [m, (s) => { let f = troca(s.fragmentShader, '#include <common>', '#include <common>\nvarying float vDen;');
    // dentro da boca não há céu para refletir: a luz chega fraca e já avermelhada
    s.fragmentShader = troca(f, '#include <lights_fragment_end>', '#include <lights_fragment_end>\n{ vec3 k=mix(vec3(1.),vec3(.62,.40,.34),vDen); reflectedLight.indirectDiffuse*=k; reflectedLight.indirectSpecular*=mix(1.,.07,vDen); reflectedLight.directSpecular*=mix(1.,.5,vDen); }'); }]; }

async function carregaExpr(nome){ const b = await (await fetch(BASE + nome + '_expr.bin' + VER)).arrayBuffer(), [K, nc, np] = new Int32Array(b, 0, 3); let o = 12; const faz = (n) => { const d = new Int16Array(b.slice(o, o += K * n * 6)), m = new Int8Array(b, o, K * n * 3); o += K * n * 3; const h = Math.ceil(K * 2 * n / 2048), a = new Uint16Array(2048 * h * 4), H = THREE.DataUtils.toHalfFloat; for (let i = 0; i < K * n; i++) for (let c = 0; c < 3; c++){ const v = d[i * 3 + c], w = m[i * 3 + c]; if (v) a[i * 4 + c] = H(v * 2e-6); if (w) a[(i + K * n) * 4 + c] = H(w / 127); } const t = new THREE.DataTexture(a, 2048, h, THREE.RGBAFormat, THREE.HalfFloatType); t.needsUpdate = true; return t; }; const c = faz(nc), p = faz(np); return { c, p, nc, np }; }
/** monta uma pessoa. jogo: { lit, U, ENVU, LAMP, LEDG } do shared.js */
export async function criaProtagonista(nome, { jogo, chuva = { value: 0 }, suor = { value: 0 }, tempo = { value: 0 } }){
  const F = FICHAS[nome], [g, cor, det, mapa, folha, ex] = await Promise.all([new GLTFLoader().loadAsync(BASE + nome + '.glb' + VER), tex(nome + '_cabeca_cor.webp', true), tex(nome + '_cabeca_det.webp', false), tex(nome + '_pele.webp', false, 4), tex('fios.webp', false), carregaExpr(nome)]), raiz = g.scene, som = new SombraPerto(), partes = {};
  raiz.traverse((o) => { if (o.isMesh) partes[o.name] = o; if (o.userData.olhos) { raiz.userData.olhos = o.userData.olhos; raiz.userData.raio = o.userData.raio; } }); const vida = novaVida(raiz.userData.olhos, raiz.userData.raio); delete vida.tExpr; vida.tExprC = { value: ex.c }; vida.tExprP = { value: ex.p }; vida.uNC = { value: ex.nc }; vida.uNP = { value: ex.np }; const pars = V_PARS; som.pars = pars;
  for (const [n, o] of Object.entries(partes)){ o.frustumCulled = false; o.userData.part = 'semsombra'; o.renderOrder = { cabeca: -4, camisa: -3, olho: -4, umido: -4, cabelo: -2, pelo: -2 }[n];      // rosto antes: o cabelo de trás nem é calculado
    if (n === 'cabelo' || n === 'pelo'){ o.material = materialFio({ ...jogo, folha, cor: F.fio.map((v) => v * (n === 'pelo' ? 1.2 : 1.7)), chuva, vida, som, V_PARS: pars, PERTO, nome: n }); som.poe(o, folha, vida); continue; }
    const [m, faz] = n === 'cabeca' ? pele(cor, det, chuva) : n === 'olho' ? olho(F) : n === 'camisa' ? pano(F, chuva) : umido(chuva);
    m.customProgramCacheKey = () => 'prota-' + n; jogo.lit(m, faz); o.material = m; o.geometry.computeBoundingSphere();
    if (n === 'cabeca'){ vestePeleJogo(THREE, o, { mapa, chuva, suor, tempo, fundo: .36 }); const ob = m.onBeforeCompile; m.onBeforeCompile = (s, r) => { ob.call(m, s, r); s.fragmentShader = troca(s.fragmentShader, 'pOcl = pm.b;', 'pOcl = pow(max(pm.b*clamp(vCeu, 0., 1.), 0.), 1.55); pEsp = mix(40., pEsp, clamp(vFino, 0., 1.));'); { const a = 'peEspalha(vec3(mix(sa, sb, .85), mix(sa, sb, .55), mix(sa, sb, .35)))'; s.fragmentShader = troca(s.fragmentShader, a, `peCalma(${a})`); s.fragmentShader = s.fragmentShader.replace('void main() {', '// a virada da luz fica quente, não laranja\nvec3 peCalma(vec3 v){ return mix(vec3(dot(v, vec3(.36, .44, .20))), v, .44); }\nvoid main() {'); }
        s.fragmentShader = s.fragmentShader.replace('vec3(pOcl), vec3(.55, .85, 1.)', 'vec3(pOcl), vec3(.84, .96, 1.)');
        // gota: relevo menor e o brilho do poste e do céu, senão de noite parece bolha
        s.fragmentShader = troca(s.fragmentShader, '(pNM*ag.xyz)*.55', '(pNM*ag.xyz)*.34'); s.fragmentShader = s.fragmentShader.replace('float fz = pOk(1. -', '{ vec3 rr = reflect(-Vp, Nd); float fg = pOk(1. - clamp(dot(Nd, Vp), 0., 1.), 4.); totalEmissiveRadiance += (l0*.09 + am*.05)*max(pGota, pUmi*.22)*(.35*fg + 1.6*pOk(clamp(rr.y*.85 + .15, 0., 1.), 14.)); } float fz = pOk(1. -'); }; }
    comSombra(m, som, n, vida, pars); if (n !== 'umido' && n !== 'olho') som.poe(o, null, vida); }

  raiz.userData.part = 'semsombra'; raiz.userData.partes = partes; raiz.userData.vida = vida; raiz.userData.nome = nome; raiz.userData.sombra = som; return raiz; }
