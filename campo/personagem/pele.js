// Pele e olho. Cor por melanina e sangue (absorção da luz), luz que espalha por canal, dois brilhos, orelha contra a luz.
import * as THREE from 'three';
import {clamp,mix,sm,IDD,raioOlho} from './nucleo.js';
/** tudo que ainda está carregando: quem assa textura espera por isto */
export const PENDE=[];
const lerT=(url,srgb=false,rep=false)=>{let ok;PENDE.push(new Promise(r=>ok=r));const t=new THREE.TextureLoader().load(url,()=>ok(),undefined,()=>ok());t.colorSpace=srgb?THREE.SRGBColorSpace:THREE.NoColorSpace;t.anisotropy=8;t.flipY=true;if(rep)t.wrapS=t.wrapT=THREE.RepeatWrapping;return t;};
export function mapasPele(base){ const m={}; for(const k of['poro','ruga','mancha','zona1','zona2','zona3','zona4'])m[k]=lerT(base+'pele/'+k+'.webp'); return m; }
/** cor da pele a partir da melanina (0 a 1) e do sangue; a mesma conta está no sombreador */
export const TOM=t=>mix(.02,2.15,Math.pow(clamp(t,0,1),1.12));
export const RUIDO=`
float h13(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
float vn(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h13(i),h13(i+vec3(1,0,0)),f.x),mix(h13(i+vec3(0,1,0)),h13(i+vec3(1,1,0)),f.x),f.y),mix(mix(h13(i+vec3(0,0,1)),h13(i+vec3(1,0,1)),f.x),mix(h13(i+vec3(0,1,1)),h13(i+vec3(1,1,1)),f.x),f.y),f.z);}
float fb(vec3 p){return vn(p)*.5+vn(p*2.03+7.1)*.27+vn(p*4.1+3.3)*.15+.04;}`;
const PELE_COR=`
vec3 corPele(float m,float s){ return vec3(.700,.545,.435)*exp(-m*vec3(1.02,1.33,1.62)-s*vec3(.055,.72,.60)); }`;
// chunk de luz do three com a sombra tingida: a borda da sombra na pele puxa para o vermelho
const LUZ=THREE.ShaderChunk.lights_fragment_begin.replace(/directLight\.color \*= \( directLight\.visible && receiveShadow \) \? (getShadow\([^;]*?\)|getPointShadow\([^;]*?\)) : 1\.0;/g,(m,g)=>`gLuz=directLight.color; { float sq=( directLight.visible && receiveShadow ) ? ${g} : 1.0; directLight.color *= pow(vec3(clamp(sq,0.,1.)),SOMBRA_TINTA); }`);
export const LUZ_PELE=LUZ;
const RE_PELE=`
vec3 gLuz=vec3(0.); vec3 gNd=vec3(0.,0.,1.); float gCurv=.2,gFino=0.,gRug2=.3,gPeso2=.3,gAO=1.;
vec3 espalha(float nlR,float nlG,float nlB,float c){ vec3 w=clamp(vec3(.42,.17,.10)*(.45+c*1.7),0.,.62),x=vec3(nlR,nlG,nlB); vec3 q=clamp((x+w)/(1.+w),0.,1.); return pow(q,1.+w*1.25)*(1.-w*.18); }
void RE_Direct_Pele( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ){
  vec3 L=directLight.direction; float nl=saturate(dot(geometryNormal,L)); vec3 cor=directLight.color;
  float ng=dot(gNd,L),nm=dot(geometryNormal,L); vec3 d=espalha(mix(nm,ng,.86),mix(nm,ng,.52),mix(nm,ng,.36),gCurv);
  reflectedLight.directDiffuse+=d*cor*RECIPROCAL_PI*material.diffuseColor*(1.-.04);
  vec3 F0=material.specularColor; vec3 s1=BRDF_GGX(L,geometryViewDir,geometryNormal,material); PhysicalMaterial m2=material; m2.roughness=gRug2; vec3 s2=BRDF_GGX(L,geometryViewDir,normalize(mix(geometryNormal,gNd,.35)),m2);
  reflectedLight.directSpecular+=nl*cor*mix(s1,s2,gPeso2);
  // luz que atravessa: orelha, asa do nariz
  float at=saturate(dot(-gNd,L)*.85+.15)*gFino; float vt=pow(saturate(dot(geometryViewDir,-normalize(L+gNd*.35))),3.); reflectedLight.directDiffuse+=gLuz*at*(.16+.75*vt)*vec3(1.,.17,.07)*sqrt(material.diffuseColor)*RECIPROCAL_PI*1.6;
}
void RE_IndirectDiffuse_Pele( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ){
  vec3 a=pow(vec3(gAO),vec3(.62,.92,1.05)); reflectedLight.indirectDiffuse+=irradiance*a*RECIPROCAL_PI*material.diffuseColor; }
#undef RE_Direct
#define RE_Direct RE_Direct_Pele
#undef RE_IndirectDiffuse
#define RE_IndirectDiffuse RE_IndirectDiffuse_Pele
`;
export function materialPele(mapas,corpo=false){
  const u={tPoro:{value:mapas.poro},tRuga:{value:mapas.ruga},tMancha:{value:mapas.mancha},tZ1:{value:mapas.zona1},tZ2:{value:mapas.zona2},tZ3:{value:mapas.zona3},tZ4:{value:mapas.zona4},
    uMel:{value:.5},uSan:{value:.5},uSub:{value:0},uVar:{value:1},uSar:{value:0},uPin:{value:.2},uSol:{value:0},uOlh:{value:.3},uLab:{value:.4},uVerm:{value:.5},uOleo:{value:.4},uPoro:{value:.8},uIdade:{value:new THREE.Vector4(0,0,0,0)},uIdade2:{value:new THREE.Vector4(0,0,0,0)},uMol:{value:0},uTempo:{value:0},
    uPelo:{value:new THREE.Color('#1a100b')},uSombra:{value:new THREE.Vector4(0,0,0,0)},uLinha:{value:new THREE.Vector4(0,0,0,0)},uBat:{value:new THREE.Vector4(0,0,0,0)},uSombOlho:{value:new THREE.Vector4(0,0,0,0)},uCic:{value:0}};
  const m=new THREE.MeshPhysicalMaterial({roughness:.5,metalness:0,specularIntensity:.72,ior:1.42,shadowSide:THREE.DoubleSide});
  m.userData.u=u; m.defines={...(m.defines||{}),...(corpo?{CORPO:1}:{})}; m.customProgramCacheKey=()=>'pele8'+(corpo?'c':'');
  m.onBeforeCompile=s=>{ Object.assign(s.uniforms,u);
    s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nattribute vec3 ref;attribute float curva;attribute vec2 uvp;varying vec3 vRef;varying float vCurva;varying vec2 vUvp;').replace('#include <begin_vertex>','#include <begin_vertex>\nvRef=ref;vCurva=curva;vUvp=uvp;');
    s.fragmentShader=s.fragmentShader.replace('#include <common>',`#include <common>
#ifdef RELEVO
#define ASSA_R gRelA=r;
#else
#define ASSA_R
#endif
uniform sampler2D tPoro,tRuga,tMancha,tZ1,tZ2,tZ3,tZ4;uniform float uMel,uSan,uSub,uVar,uSar,uPin,uSol,uOlh,uLab,uVerm,uOleo,uPoro,uMol,uCic,uTempo;uniform vec4 uIdade,uIdade2,uSombra,uLinha,uBat,uSombOlho;uniform vec3 uPelo;varying vec3 vRef;varying float vCurva;varying vec2 vUvp;
float gLab,gCav,gOl,gRugaK,gBarb,gCab;vec2 gRel;
${RUIDO}${PELE_COR}
#define SOMBRA_TINTA vec3(.62,1.,1.12)`)
     .replace('#include <lights_physical_pars_fragment>','#include <lights_physical_pars_fragment>\n'+RE_PELE)
     .replace('#include <lights_fragment_begin>',LUZ)
     .replace('#include <map_fragment>',`
#ifdef CORPO
  vec3 z1=vec3(0.),z2=vec3(.22,0.,0.),z3=vec3(0.,0.,1.),z4=vec3(0.),mc=vec3(.5+(fb(vRef*3.)-.5)*.5+(fb(vRef*13.)-.5)*.4,.5+(fb(vRef*4.+9.)-.5)*.7+(fb(vRef*17.)-.5)*.35,0.); vec4 po=texture2D(tPoro,fract(vUvp*5.)*vec2(.20,.15)+vec2(.10,.70)),ru=vec4(.5,.5,1.,0.);
#else
  vec3 z1=texture2D(tZ1,vUvp).rgb,z2=texture2D(tZ2,vUvp).rgb,z3=texture2D(tZ3,vUvp).rgb,z4=texture2D(tZ4,vUvp).rgb,mc=texture2D(tMancha,vUvp).rgb; vec4 po=texture2D(tPoro,vUvp),ru=texture2D(tRuga,vUvp);
#endif
  gLab=z1.b; gFino=z2.b; gCurv=vCurva; float y=vRef.y,x=abs(vRef.x);
  // cada grupo de ruga tem a sua força: testa, olhos, boca, pescoço (vRef em cm do rosto médio)
  float gT=smoothstep(4.6,5.6,y),gP=smoothstep(-7.6,-8.6,y),gB=smoothstep(.6,-1.2,y)*(1.-gP),gO=1.-min(1.,gT+gP+gB); gRugaK=dot(uIdade,vec4(gT,gO,gB,gP));
  float barb=0.,cab=0.,sob=0.;
#ifndef CORPO
  { // sombra de pelo na pele: folículo por folículo, cinza-azulado de barba feita ou base escura do cabelo
    float gr=vn(vRef*21.)*.6+vn(vRef*43.)*.5; vec3 pb=vRef*19.; float po1=smoothstep(.50,.86,vn(pb+vn(vRef*3.)*2.)),po2=smoothstep(.55,.88,vn(pb*1.45+9.)); barb=z2.g*uSombra.x*(.26+1.15*max(po1,po2))*(.75+.5*vn(vRef*1.6)); float h=(z3.r-.5)*6.; float lin=h-uLinha.x*(.25+1.0*exp(-pow((x-4.)/1.5,2.)))*smoothstep(4.,6.,y); float topo=exp(-(pow(vRef.x/4.6,2.)+pow((vRef.z+.8)/5.2,2.)))*smoothstep(9.,12.,y);
    cab=smoothstep(-.12,.55,lin+(gr-.55)*.5)*(1.-topo*uLinha.y)*uSombra.y*(.72+.5*smoothstep(.3,.8,gr)); sob=z3.g*uSombra.z*(.55+.6*smoothstep(.3,.8,vn(vRef*vec3(9.,34.,9.)))); }
#endif
  gBarb=barb;gCab=cab;
  float mel=uMel*(1.+(mc.r-.5)*.85*uVar),san=(.10+.52*uSan)*(.55+.9*mc.g*uVar+.45*(1.-uVar));
  san+=z1.r*uVerm*(.62+.5*mc.g); san+=uIdade2.x*(mc.g-.42)*.55; mel*=1.+.10*z1.r; mel+=uIdade2.x*.05;
  // sarda, pinta e mancha de sol são melanina a mais, então funcionam em qualquer tom
  mel+=mc.b*uSar*(.42+.30*uMel)+z4.g*uSol*(.26+.28*uMel)+smoothstep(.25,.7,z4.r)*uPin*(1.0+.4*uMel);
  mel+=z1.g*uOlh*(.20+.26*uMel); san+=z1.g*uOlh*.55;
  float lb=smoothstep(.15,.75,gLab); mel=mix(mel,mel*.80+.03,lb); san=mix(san,mix(.62,1.25,uLab)*(.82+.36*mc.g),lb);
  vec3 c=corPele(mel,san); c*=mix(vec3(1.),vec3(1.+uSub*.03,1.,1.-uSub*.16),1.-lb*.6); c=mix(c,c*vec3(1.05,1.02,.90),uIdade2.x*.45);
  c*=mix(1.,.86,z4.b*lb); // contorno do lábio
  c=mix(c,uBat.rgb*(.75+.5*mc.g),lb*uBat.w); c=mix(c,uSombOlho.rgb,uSombOlho.w*smoothstep(3.9,4.4,y)*smoothstep(5.3,4.6,y)*smoothstep(1.2,2.2,x)*smoothstep(5.6,4.6,x)*step(6.,vRef.z));
  gCav=mix(1.,po.b,.75*uPoro)*mix(1.,ru.b,gRugaK*.75); c*=mix(vec3(1.),vec3(gCav)*vec3(1.05,.98,.96),.55);
  vec3 pl=uPelo*.55+c*.10; c=mix(c,mix(c*vec3(.60,.64,.70),pl,.55),clamp(barb*.60,0.,.80)); c=mix(c,pl,clamp(cab*uSombra.w,0.,.93)); c=mix(c,pl,clamp(sob*.42,0.,.6));
  c*=mix(1.,.80,uMol); diffuseColor.rgb=c; gOl=z2.r; gAO=mix(1.,z3.b,.92);`)
     .replace('#include <roughnessmap_fragment>',`float roughnessFactor=mix(.60,.36,clamp(gOl*(.45+uOleo*1.15),0.,1.)); roughnessFactor=mix(roughnessFactor,.40,gLab*.8); roughnessFactor+=(1.-gCav)*.16+(mc.g-.5)*.07+gBarb*.10; roughnessFactor=mix(roughnessFactor,.16,uMol*.75); roughnessFactor=clamp(roughnessFactor,.12,.85); gRug2=clamp(roughnessFactor*.52,.10,.5); gPeso2=mix(.05,.28,clamp(gOl*(.4+uOleo),0.,1.)); gPeso2=mix(gPeso2,.75,uMol);`)
     .replace('#include <normal_fragment_maps>',`gNd=normalize(vNormal); {
  vec3 q0=dFdx(-vViewPosition),q1=dFdy(-vViewPosition); vec2 s0=dFdx(vUvp),s1=dFdy(vUvp); vec3 a=cross(q1,normal),b=cross(normal,q0); vec3 tT=a*s0.x+b*s1.x,tB=a*s0.y+b*s1.y; vec3 tu=normalize(tT+1e-9),tv=normalize(tB+1e-9);
#ifdef CORPO
  vec2 r=(po.rg*2.-1.)*uPoro*.6/1.25;
#else
  vec2 r=(po.rg*2.-1.)*mix(uPoro*1.55,.85+.35*uIdade2.x,step(.3,gLab))/1.25,rg=(ru.rg*2.-1.)*gRugaK; gNd=normalize(gNd-(tu*rg.x+tv*rg.y)*.75*faceDirection); r+=rg;
#endif
  r+=vec2(vn(vRef*30.)-.5,vn(vRef*30.+5.)-.5)*gBarb*.35; r*=1.-uMol*.35; normal=normalize(normal-(tu*r.x+tv*r.y)); ASSA_R }`)
     .replace('#include <aomap_fragment>',`{ float dv=saturate(dot(normal,normalize(vViewPosition))); float so=clamp(pow(dv+gAO*gCav,exp2(-16.*material.roughness-1.))-1.+gAO*gCav,0.,1.); reflectedLight.indirectSpecular*=so*mix(1.,.55,gLab*(1.-gAO)); reflectedLight.directSpecular*=mix(1.,gCav*gAO,.65); }`);
  }; return m; }
/** passa a ficha para a pele */
export function vestePele(m,S,I=IDD(S)){ const u=m.userData.u,p=S.pele,t=clamp(p.tom,0,1); u.uMel.value=TOM(t); u.uSan.value=p.sangue??.5; u.uSub.value=((p.sub??.5)-.5)*2; u.uVar.value=mix(.7,1.35,p.mancha??.5)+I.velho*.35; u.uSar.value=(p.sardas||0)*1.5; u.uPin.value=clamp((p.pintas??.3)+I.meia*.2,0,1); u.uSol.value=clamp((p.sol??.15)*sm(18,40,S.idade)+I.velho*.7,0,1.2); u.uOlh.value=clamp((p.olheira??.35)*mix(.7,1.1,I.meia)+I.velho*.35,0,1.4); u.uLab.value=p.labio??.4; u.uVerm.value=(p.verm??.5)*1.1; u.uOleo.value=clamp((p.oleo??.45)+I.jovem*.1-I.velho*.22,0,1); u.uPoro.value=clamp((p.poros??.6)*mix(.75,1.15,I.meia)+.25,0,1.4);
  const r=(p.ruga??.5)*1.5,l=I.linhas,e=p.linhas||{}; u.uIdade.value.set((e.testa??.5)*2*l*r+.10,(e.olhos??.5)*2*l*r*1.05+.10,(e.boca??.5)*2*l*r*1.05+.10,(e.pescoco??.5)*2*l*r+.10); u.uIdade2.value.set(I.velho,I.meia,0,0); u.uMol.value=S.molhado||0; }
/* ---------- olho ---------- */
export function geoOlho(){ const g=new THREE.BufferGeometry(),p=[],n=[],ix=[],A=32,B=22; for(let i=0;i<=B;i++){const v=i/B,th=v<.55?v/.55*.62:.62+(v-.55)/.45*(Math.PI*.62-.62);for(let j=0;j<=A;j++){const f=j/A*Math.PI*2,c=Math.cos(th),s=Math.sin(th),r=raioOlho(c);p.push(s*Math.cos(f)*r,s*Math.sin(f)*r,c*r);}} for(let i=0;i<B;i++)for(let j=0;j<A;j++){const a=i*(A+1)+j,b=a+A+1;ix.push(a,b,a+1,a+1,b,b+1);} g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setIndex(ix);g.computeVertexNormals(); const N=g.attributes.normal; for(let i=0;i<=B;i++){const a=i*(A+1),b=a+A;for(let k=0;k<3;k++){const q=(N.array[a*3+k]+N.array[b*3+k])/2;N.array[a*3+k]=N.array[b*3+k]=q;}} for(let j=0;j<=A;j++){N.array[j*3]=0;N.array[j*3+1]=0;N.array[j*3+2]=1;} return g; }
export function materialOlho(){ const u={uIris:{value:new THREE.Color('#3b2413')},uIris2:{value:new THREE.Color('#6b4423')},uPup:{value:.36},uVeia:{value:.3},uArco:{value:0},uAmar:{value:0},uPalp:{value:[new THREE.Vector4(.36,.36,0,0)]},uSemente:{value:1}};
  const m=new THREE.MeshPhysicalMaterial({roughness:.08,metalness:0,ior:1.376,specularIntensity:1,envMapIntensity:1.0}); m.userData.u=u; m.customProgramCacheKey=()=>'olho8';
  m.onBeforeCompile=s=>{Object.assign(s.uniforms,u);
   s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vL,vCam;').replace('#include <begin_vertex>','#include <begin_vertex>\nvL=position;vCam=(inverse(modelMatrix)*vec4(cameraPosition,1.)).xyz;');
   s.fragmentShader=s.fragmentShader.replace('#include <common>',`#include <common>
varying vec3 vL,vCam;uniform vec3 uIris,uIris2;uniform float uPup,uVeia,uArco,uAmar,uSemente;uniform vec4 uPalp[1];float gIr,gAOo;vec3 gNi;
#define RI .490
#define ZI .800
${RUIDO}`)
   .replace('#include <map_fragment>',`{
    vec3 V=normalize(vCam-vL),n=normalize(vL*vec3(1.,1.,.80)); float rr=length(vL.xy); 
    // refração na córnea: o raio entra e bate no plano da íris, que fica no fundo
    vec3 T=refract(-V,n,1./1.336); float k=(vL.z-ZI)/max(.08,-T.z); vec2 q=vL.xy+T.xy*k*step(.2,vL.z); float ri=length(q)/RI,an=atan(q.y,q.x);
    float wob=(vn(vec3(cos(an)*3.,sin(an)*3.,uSemente))-.5)*.06; float lim=smoothstep(1.06,.90,rr/RI+wob*.5); lim*=step(0.,vL.z); gIr=lim;
    // esclera: branco sujo, rosada nos cantos, veias finas
    vec3 p=vL*3.+uSemente; float v1=pow(1.-abs(2.*vn(p*vec3(1.3,3.4,2.)+vn(p*3.)*1.4)-1.),13.),v2=pow(1.-abs(2.*vn(p*vec3(2.6,6.4,4.)+9.)-1.),16.); float lado=smoothstep(.45,1.0,abs(vL.x)); vec3 e=vec3(.56,.515,.475)*(.93+.14*vn(vL*5.)); e=mix(e,vec3(.56,.30,.24),lado*.42+.05); e=mix(e,vec3(.50,.10,.07),clamp((v1*.8+v2*.5)*(uVeia*.55+.10)*(.25+1.3*lado),0.,.7)); e=mix(e,e*vec3(1.,.90,.66),uAmar*.6);
    // íris: fibras radiais, colarete, criptas e anel escuro
    float r1=clamp((ri-uPup)/(1.-uPup),0.,1.); vec3 c1=vec3(cos(an),sin(an),0.); float f1=vn(vec3(c1.xy*22.,ri*2.2+uSemente)),f2=vn(vec3(c1.xy*48.,ri*4.+uSemente)),f3=vn(vec3(c1.xy*9.,ri*5.+uSemente)); float fib=f1*.55+f2*.45; float col=exp(-pow((r1-.28-(f3-.5)*.16)/.13,2.));
    vec3 i=mix(uIris,uIris2,clamp(col*.75+fib*.75-.22,0.,1.)); i*=.55+.95*fib; i*=1.-.50*smoothstep(.55,.35,f3)*smoothstep(.2,.5,r1)*smoothstep(1.,.7,r1); i*=mix(1.,.22,smoothstep(.74,1.0,ri)); 
    // cáustica: a luz entra de um lado e acende o outro
    i*=.72; float pu=smoothstep(uPup*1.0+.035,uPup-.02,ri+wob*.25); i=mix(i,vec3(.0025),pu); i=mix(i,vec3(.50,.50,.48),uArco*.55*exp(-pow((ri-.95)/.09,2.)));
    diffuseColor.rgb=mix(e,i,lim);
    gNi=normalize(vec3(-q*.55,1.)); // a íris é côncava
    gAOo=1.; }`)
   .replace('#include <roughnessmap_fragment>','float roughnessFactor=mix(.20,.045,smoothstep(.62,.50,length(vL.xy)));')
   .replace('#include <normal_fragment_maps>',`{ vec3 p=vL*9.; float f=1.-smoothstep(.45,.62,length(vL.xy)); vec3 b=vec3(vn(p)-.5,vn(p+7.)-.5,vn(p+13.)-.5)*.10*(1.-f); normal=normalize(normal+b); }`)
   .replace('#include <lights_fragment_begin>',LUZ.replace(/gLuz=directLight\.color;/g,'').replace(/SOMBRA_TINTA/g,'vec3(.7,1.,1.05)'));
  }; return m; }
