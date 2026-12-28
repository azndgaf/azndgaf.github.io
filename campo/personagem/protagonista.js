// Ela e ele: veste os GLB de protagonistas/ com pele e cabelo do Materiais (letreiros/pele/pele.js) e a luz do jogo (lit). Olho, camiseta e sombra de perto são daqui.
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { vestePeleJogo, vesteCabelo } from '../letreiros/pele/pele.js';
const BASE = new URL('./protagonistas/', import.meta.url).href;
const tex = (u, srgb, an = 8) => new Promise((ok, no) => new THREE.TextureLoader().load(BASE + u, (t) => { t.flipY = false; t.anisotropy = an; t.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace; ok(t); }, undefined, no));
export const FICHAS = { ela: { nome: 'Ela', fio: [.030, .0165, .0095], iris: [.055, .026, .011], iris2: [.150, .072, .026], pano: [.55, .50, .42] }, ele: { nome: 'Ele', fio: [.042, .0265, .0165], iris: [.050, .025, .012], iris2: [.125, .062, .026], pano: [.050, .075, .085] } };

/* ---------- sombra de perto: um mapa de 1024 só desta pessoa, uns 0,6 mm por ponto ---------- */
export class SombraPerto {
  constructor(raio = .34, lado = 1024){ this.raio = raio; this.lado = lado; this.rt = new THREE.WebGLRenderTarget(lado, lado, { type: THREE.FloatType, format: THREE.RedFormat, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter }); this.cam = new THREE.OrthographicCamera(-raio, raio, raio, -raio, .01, 4); this.cena = new THREE.Scene(); this.pares = [];
    const mt = (fio) => new THREE.ShaderMaterial({ side: THREE.DoubleSide, uniforms: { tF: { value: fio } }, vertexShader: 'varying float d;varying vec2 u;void main(){u=uv;vec4 p=modelViewMatrix*vec4(position,1.);d=-p.z;gl_Position=projectionMatrix*p;}', fragmentShader: `varying float d;varying vec2 u;uniform sampler2D tF;void main(){${fio ? 'if(texture2D(tF,u).a<.45)discard;' : ''}gl_FragColor=vec4(d);}` }); this.mt = mt;
    this.u = { tPerto: { value: this.rt.texture }, uPM: { value: new THREE.Matrix4() }, uPR: { value: new THREE.Vector4(raio, lado, 0, 0) } }; }
  poe(o, fio){ const m = new THREE.Mesh(o.geometry, this.mt(fio)); m.matrixAutoUpdate = false; m.frustumCulled = false; this.cena.add(m); this.pares.push([o, m]); }
  /** dir: para o sol; centro: meio da cabeça, no mundo */
  passo(R, dir, centro){ this.u.uPR.value.z = dir.y > 0 ? 1 : 0; if (dir.y <= 0) return; const c = this.cam; c.position.copy(centro).addScaledVector(dir, 2); c.up.set(0, 1, 0); c.lookAt(centro); c.updateMatrixWorld(); for (const [o, m] of this.pares){ o.updateWorldMatrix(true, false); m.matrix.copy(o.matrixWorld); m.matrixWorld.copy(o.matrixWorld); }
    this.u.uPM.value.copy(c.matrixWorldInverse); const a = R.getRenderTarget(), cc = R.getClearColor(new THREE.Color()), ca = R.getClearAlpha(); R.setRenderTarget(this.rt); R.setClearColor(0xffffff, 1); R.clear(); const at = R.autoClear; R.autoClear = false; this.cena.background = null; R.render(this.cena, c); R.autoClear = at; R.setRenderTarget(a); R.setClearColor(cc, ca); }
}
const PERTO = /* glsl */`
uniform highp sampler2D tPerto; uniform mat4 uPM; uniform vec4 uPR;
float sombraPerto(vec3 w, vec3 n){ if(uPR.z < .5) return 1.; vec3 p = (uPM*vec4(w + n*.0016, 1.)).xyz; vec2 q = (p.xy/uPR.x*.5 + .5)*uPR.y; float z = -p.z - .0022; if(q.x < 4. || q.y < 4. || q.x > uPR.y - 4. || q.y > uPR.y - 4.) return 1.;
  float bl = 0., nb = 0.; for(int i = 0; i < 9; i++){ vec2 o = vec2(float(i%3) - 1., float(i/3) - 1.)*4.; float d = texelFetch(tPerto, ivec2(q + o), 0).r; if(d < z && d > 0.){ bl += z - d; nb += 1.; } }
  float r = clamp(1.1 + (nb > 0. ? bl/nb : 0.)*26., 1.1, 6.), s = 0., g = 0.; for(int y = -2; y <= 2; y++) for(int x = -2; x <= 2; x++){ vec2 o = vec2(float(x), float(y))*.5*r, t = q + o - .5, b = floor(t), f = t - b; ivec2 k = ivec2(b); vec4 a = vec4(texelFetch(tPerto, k, 0).r, texelFetch(tPerto, k + ivec2(1, 0), 0).r, texelFetch(tPerto, k + ivec2(0, 1), 0).r, texelFetch(tPerto, k + ivec2(1, 1), 0).r); a = step(vec4(z), a); float pe = exp(-dot(o, o)/(r*r)); s += pe*mix(mix(a.x, a.y, f.x), mix(a.z, a.w, f.x), f.y); g += pe; } return s/g; }
`;
const comSombra = (m, som) => { const ob = m.onBeforeCompile, ck = m.customProgramCacheKey; m.customProgramCacheKey = () => ck.call(m) + '|perto'; m.onBeforeCompile = (s, r) => { ob.call(m, s, r); Object.assign(s.uniforms, som.u); s.fragmentShader = s.fragmentShader.replace(/sunShadow\(vLW, (Nm|normalize\(vLN\))\)/g, (a, n) => `(${a}*sombraPerto(vLW, ${n}))`); const i = s.fragmentShader.lastIndexOf('void main() {'), j = s.fragmentShader.indexOf('varying vec3 vLW;'); s.fragmentShader = s.fragmentShader.slice(0, j) + PERTO + s.fragmentShader.slice(j); }; };

const RUIDO = `float h13(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
float vn(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h13(i),h13(i+vec3(1,0,0)),f.x),mix(h13(i+vec3(0,1,0)),h13(i+vec3(1,1,0)),f.x),f.y),mix(mix(h13(i+vec3(0,0,1)),h13(i+vec3(1,0,1)),f.x),mix(h13(i+vec3(0,1,1)),h13(i+vec3(1,1,1)),f.x),f.y),f.z);}`;
const troca = (s, a, b) => { if (!s.includes(a)) console.warn('protagonista: faltou', a.slice(0, 40)); return s.replace(a, () => b); };

function pele(cor, det, chuva){ const m = new THREE.MeshStandardMaterial({ map: cor, roughness: 1, envMapIntensity: .72 });
  return [m, (s) => { s.uniforms.tDet = { value: det }; s.uniforms.uChuva = chuva; s.vertexShader = troca(troca(s.vertexShader, '#include <common>', '#include <common>\nattribute vec3 color;varying float vCeu,vFino;'), '#include <begin_vertex>', '#include <begin_vertex>\nvCeu=color.r;vFino=color.g;'); let f = s.fragmentShader;
    f = troca(f, '#include <common>', '#include <common>\nuniform sampler2D tDet;uniform float uChuva;vec4 gDet;varying float vCeu,vFino;');
        f = troca(f, '#include <map_fragment>', 'vec4 tc=texture2D(map,vMapUv);gDet=texture2D(tDet,vMapUv);diffuseColor.rgb*=tc.rgb;');
    f = troca(f, '#include <roughnessmap_fragment>', 'float roughnessFactor=gDet.b*mix(1.,.55,uChuva);');
    f = troca(f, '#include <normal_fragment_maps>', '{vec3 q0=dFdx(-vViewPosition),q1=dFdy(-vViewPosition);vec2 s0=dFdx(vMapUv),s1=dFdy(vMapUv);vec3 a=cross(q1,normal),b=cross(normal,q0),T=normalize(a*s0.x+b*s1.x+1e-9),B=normalize(a*s0.y+b*s1.y+1e-9);vec2 r=gDet.rg*2.-1.;normal=normalize(normal-(T*r.x-B*r.y)*faceDirection);}\n#include <normal_fragment_maps>');
    s.fragmentShader = f; }]; }

function olho(F){ const m = new THREE.MeshStandardMaterial({ roughness: .06, envMapIntensity: .55 });
  return [m, (s) => { s.uniforms.uI1 = { value: new THREE.Vector3(...F.iris) }; s.uniforms.uI2 = { value: new THREE.Vector3(...F.iris2) };
    s.vertexShader = troca(troca(s.vertexShader, '#include <common>', '#include <common>\nattribute vec3 _ol;varying vec3 vL,vCam;'), '#include <begin_vertex>', '#include <begin_vertex>\nvL=_ol;vCam=normalize((inverse(modelMatrix)*vec4(cameraPosition,1.)).xyz-position);');
    let f = troca(s.fragmentShader, '#include <common>', `#include <common>\nvarying vec3 vL,vCam;uniform vec3 uI1,uI2;\n${RUIDO}`);
    f = troca(f, '#include <map_fragment>', `{ vec3 V=normalize(vCam),n=normalize(vL); float rr=length(vL.xy); const float RI=.462,ZI=.845; vec3 nc=normalize(vec3(vL.xy*1.45,max(vL.z,.05)));
      // o raio dobra na córnea e bate no plano da íris, no fundo
      vec3 T=refract(-V,nc,1./1.336); float k=(vL.z-ZI)/max(.12,-T.z); vec2 q=vL.xy+T.xy*k*step(.3,vL.z); float ri=length(q)/RI,an=atan(q.y,q.x),lim=smoothstep(1.07,.93,rr/RI+(vn(vL*9.)-.5)*.05)*step(0.,vL.z);
      vec3 p=vL*3.2; float v1=pow(1.-abs(2.*vn(p*vec3(1.1,3.6,2.)+vn(p*3.)*1.5)-1.),14.),v2=pow(1.-abs(2.*vn(p*vec3(2.4,7.,4.)+9.)-1.),16.),lado=smoothstep(.50,1.0,abs(vL.x));
      vec3 e=vec3(.360,.325,.292)*(.92+.16*vn(vL*5.)); e=mix(e,vec3(.50,.27,.21),lado*.50+.03); e=mix(e,vec3(.46,.10,.07),clamp((v1*.7+v2*.45)*(.18+.9*lado),0.,.55));
      const float PU=.33; float r1=clamp((ri-PU)/(1.-PU),0.,1.); vec2 c1=vec2(cos(an),sin(an)); float f1=vn(vec3(c1*15.,ri*1.6)),f2=vn(vec3(c1*34.,ri*3.+4.)),f3=vn(vec3(c1*6.,ri*4.+9.)),fib=f1*.55+f2*.45,col=exp(-pow((r1-.24-(f3-.5)*.2)/.16,2.));
      vec3 i=mix(uI1,uI2,clamp(col*.8+(fib-.5)*1.5+.25,0.,1.)); i*=.55+.95*fib; i*=1.-.45*smoothstep(.5,.3,f3)*smoothstep(.2,.5,r1); i*=mix(1.,.16,smoothstep(.70,1.0,ri)); vec3 l=normalize(vec3(.2,.7,.7)); i*=.65+.9*smoothstep(-.5,.9,dot(-q/RI,l.xy)); i*=.80;
      i=mix(i,vec3(.0018),smoothstep(PU+.03,PU-.03,ri)); vec3 c=mix(e,i,lim);
      // sombra da pálpebra e dos cílios em cima, um pouco embaixo e nos cantos
      c*=mix(.18,1.,smoothstep(.40,.0,vL.y))*mix(.62,1.,smoothstep(-.52,-.22,vL.y))*mix(.50,1.,smoothstep(1.03,.70,abs(vL.x))); diffuseColor.rgb=c; }`);
    f = troca(f, '#include <roughnessmap_fragment>', 'float roughnessFactor=mix(.16,.035,smoothstep(.62,.48,length(vL.xy)));');
    f = troca(f, '#include <normal_fragment_maps>', '{ vec3 p=vL*8.; float f=smoothstep(.48,.66,length(vL.xy)); normal=normalize(normal+vec3(vn(p)-.5,vn(p+7.)-.5,vn(p+13.)-.5)*.09*f); }');
    // brilho do sol e do céu some onde a pálpebra tapa
    f = troca(f, '#include <lights_fragment_end>', '#include <lights_fragment_end>\n{ float t=mix(.12,1.,smoothstep(.40,.16,vL.y)); reflectedLight.directSpecular*=t; reflectedLight.indirectSpecular*=t; }');
    s.fragmentShader = f; }]; }

function pano(F, chuva, listra){ const m = new THREE.MeshStandardMaterial({ color: new THREE.Color(...F.pano), roughness: .92, envMapIntensity: .3, side: THREE.DoubleSide });
  return [m, (s) => { s.uniforms.uChuva = chuva; s.vertexShader = troca(troca(s.vertexShader, '#include <common>', '#include <common>\nattribute vec3 color;varying float vCeu;varying vec2 vP;varying vec3 vQ;'), '#include <begin_vertex>', '#include <begin_vertex>\nvCeu=color.r;vP=uv;vQ=position*100.;');
    let f = troca(s.fragmentShader, '#include <common>', `#include <common>\nuniform float uChuva;varying float vCeu;varying vec2 vP;varying vec3 vQ;\n${RUIDO}`);
    // malha de algodão; na gola, ribana com sulco de 2 mm e pesponto duplo embaixo
    f = troca(f, '#include <map_fragment>', '{ float g=step(-1.85,vP.y),px=fwidth(vP.x)+fwidth(vP.y); diffuseColor.rgb*=.90+.20*vn(vQ*1.6)*vn(vQ*7.)*2.; float a=1.-smoothstep(.02,.09,px); diffuseColor.rgb*=1.-a*.20*(.5+.5*cos(vP.x*31.4))*g; float sp=exp(-pow((vP.y+2.05)/.028,2.))+exp(-pow((vP.y+2.32)/.028,2.)); diffuseColor.rgb*=1.-.30*sp*smoothstep(.1,.4,sin(vP.x*24.)+.4)*(1.-smoothstep(.03,.10,px)); diffuseColor.rgb*=mix(.35,1.,clamp(vCeu,0.,1.))*mix(1.,.45,uChuva); diffuseColor.rgb*=1.-.45*exp(-pow((vP.y+1.88)/.07,2.)); }');
    f = troca(f, '#include <roughnessmap_fragment>', 'float roughnessFactor=mix(.92,.5,uChuva);');
    f = troca(f, '#include <normal_fragment_maps>', '{ float px=fwidth(vP.x)+fwidth(vP.y),a=1.-smoothstep(.02,.09,px),g=step(-1.85,vP.y); vec3 tx=normalize(dFdx(-vViewPosition)*dFdx(vP.x)+dFdy(-vViewPosition)*dFdy(vP.x)+1e-9); normal=normalize(normal+tx*sin(vP.x*31.4)*.45*g*a+(vec3(vn(vQ*9.),vn(vQ*9.+5.),vn(vQ*9.+9.))-.5)*.28*(1.-g)); }');
    s.fragmentShader = f; }]; }
function umido(chuva){ const m = new THREE.MeshStandardMaterial({ color: new THREE.Color(.40, .165, .125), roughness: .12, envMapIntensity: 1.2 }); return [m, () => {}]; }

function fio(F, folha, chuva, pelo){ const m = new THREE.MeshStandardMaterial({ map: folha, vertexColors: true, color: new THREE.Color(...F.fio).multiplyScalar(pelo ? .80 : 1.45), roughness: .55, side: THREE.DoubleSide, envMapIntensity: .22, alphaToCoverage: true, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.ZeroFactor, blendSrcAlpha: THREE.ZeroFactor, blendDstAlpha: THREE.OneFactor });
  return [m, (s) => { s.uniforms.uChuva = chuva; let f = troca(s.fragmentShader, '#include <common>', '#include <common>\nuniform float uChuva;vec3 gTf;');
    // a normal já vem para fora da cabeça: não vira no verso do cartão
    f = troca(f, '#include <normal_fragment_begin>', '#include <normal_fragment_begin>\n{normal=normalize(vNormal);vec3 q0=dFdx(-vViewPosition),q1=dFdy(-vViewPosition);vec2 s0=dFdx(vMapUv),s1=dFdy(vMapUv);gTf=normalize(cross(q1,normal)*s0.y+cross(normal,q0)*s1.y+1e-9);}');
    f = troca(f, '#include <opaque_fragment>', 'gl_FragColor=vec4(outgoingLight,diffuseColor.a);'); s.fragmentShader = f; }]; }

/** monta uma pessoa. lit: a função do shared.js do jogo */
export async function criaProtagonista(nome, { lit, chuva = { value: 0 }, suor = { value: 0 }, tempo = { value: 0 } }){
  const F = FICHAS[nome], [g, cor, det, mapa, folha] = await Promise.all([new GLTFLoader().loadAsync(BASE + nome + '.glb'), tex(nome + '_cabeca_cor.webp', true), tex(nome + '_cabeca_det.webp', false), tex(nome + '_pele.webp', false, 4), tex('fios.webp', false)]), raiz = g.scene, som = new SombraPerto(), partes = {};
  raiz.traverse((o) => { if (o.isMesh) partes[o.name] = o; });
  for (const [n, o] of Object.entries(partes)){ const [m, faz] = n === 'cabeca' ? pele(cor, det, chuva) : n === 'olho' ? olho(F) : n === 'camisa' ? pano(F, chuva) : n === 'umido' ? umido(chuva) : fio(F, folha, chuva, n === 'pelo');
    m.customProgramCacheKey = () => 'prota-' + n; lit(m, faz); o.material = m; o.frustumCulled = false; o.userData.part = 'semsombra'; o.geometry.computeBoundingSphere();
    if (n === 'cabeca'){ vestePeleJogo(THREE, o, { mapa, chuva, suor, tempo, fundo: .85 }); const ob = m.onBeforeCompile; m.onBeforeCompile = (s, r) => { ob.call(m, s, r); s.fragmentShader = troca(s.fragmentShader, 'pOcl = pm.b;', 'pOcl = pm.b*clamp(vCeu, 0., 1.); pEsp = mix(40., pEsp, clamp(vFino, 0., 1.));'); s.fragmentShader = troca(s.fragmentShader, 'vec3(.55, .95, 1.10)); }', 'vec3(.82, .98, 1.05)); }');
        // gota: relevo menor e o brilho do poste e do céu, senão de noite parece bolha
        s.fragmentShader = troca(s.fragmentShader, '(pNM*ag.xyz)*.55', '(pNM*ag.xyz)*.34'); s.fragmentShader = s.fragmentShader.replace('float fz = pOk(1. -', '{ vec3 rr = reflect(-Vp, Nd); float fg = pOk(1. - clamp(dot(Nd, Vp), 0., 1.), 4.); totalEmissiveRadiance += (l0*.30 + am*.12)*max(pGota, pUmi*.22)*(.35*fg + 1.6*pOk(clamp(rr.y*.85 + .15, 0., 1.), 14.)); } float fz = pOk(1. -'); }; }
    if (n === 'cabelo' || n === 'pelo'){ vesteCabelo(THREE, o, { chuva }); const ob = m.onBeforeCompile;       // de longe o cartão vale a cobertura média dos fios, não vira lasca cheia; um sorteio fino espalha os 5 degraus do MSAA
      m.onBeforeCompile = (s, r) => { ob.call(m, s, r); s.fragmentShader = troca(s.fragmentShader, 'diffuseColor.a = clamp((al - .42)/max(fwidth(al), .06) + .5, 0., 1.);', `float a0=diffuseColor.a,ag=clamp((al-.42)/max(fwidth(al),.06)+.5,0.,1.),ds=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))+vUv2D(vMapUv)));diffuseColor.a=clamp(mix(ag,clamp(a0*${n === 'pelo' ? '1.35' : '1.5'},0.,1.),smoothstep(.2,1.8,mip)),0.,1.);`); s.fragmentShader = s.fragmentShader.replaceAll('(.030 + .25*sqrt(', '(.010 + .15*sqrt(').replace('vec3 gTf;', 'vec3 gTf;float vUv2D(vec2 u){return fract(sin(floor(u.x*64.)*12.9)*437.5);}'); }; }
    comSombra(m, som); if (n !== 'umido' && n !== 'olho') som.poe(o, n === 'cabelo' || n === 'pelo' ? folha : null); }
  raiz.userData.part = 'semsombra'; raiz.userData.partes = partes; raiz.userData.sombra = som; return raiz; }
