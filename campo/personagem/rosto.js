// Criação de personagem: malha e formas do MakeHuman (CC0); pele, olhos, cabelo, barba e roupa calculados aqui.
import * as THREE from 'three';
const $=s=>document.querySelector(s), H=window.ROSTO, B=Uint8Array.from(atob(window.ROSTO_BIN),c=>c.charCodeAt(0)).buffer; window.ROSTO_BIN=null;
const v=(T,a)=>new T(B,a[0],a[1]), clamp=(x,a,b)=>Math.min(b,Math.max(a,x)), mix=(a,b,t)=>a+(b-a)*t, sm=(a,b,x)=>{x=clamp((x-a)/(b-a),0,1);return x*x*(3-2*x);};
const base=v(Float32Array,H.base),tri=v(Uint16Array,H.tri),ptr=v(Uint32Array,H.ptr),ci=v(Uint16Array,H.ci),cw=v(Float32Array,H.cw),ao=v(Uint8Array,H.ao),lab=v(Uint8Array,H.lab),rm=v(Uint8Array,H.rm);
const nV=H.nV,nS=H.nS,NR=H.reg.length, esp=e=>e&&{s:e[0],i:v(Uint16Array,e[1]),d:v(Int16Array,e[2])};
const ALVO={},MAC={}; for(const [k,a,b] of H.alvos) ALVO[k]=[esp(a),esp(b)]; for(const [k,e] of H.macro) MAC[k]=esp(e);

/* ---------- estado ---------- */
const TONS=['#f3dacb','#e6c1a8','#cf9f80','#ac7859','#82533a','#573627','#38231a'];
const DEF={sexo:0,idade:28,peso:0,musc:.1,af:.35,as:.2,eu:.45,f:{},tom:.42,sub:.5,verm:.4,sardas:0,poros:.5,oleo:.45,olheira:.25,pintas:.05,labio:.35,ruga:.5,iris:1,
  corte:1,comp:.45,vol:.5,onda:.25,linha:.5,cab:1,sobr:.6,barba:.35,bcomp:.05,btipo:0,roupa:0,rcor:3};
let S=JSON.parse(JSON.stringify(DEF)); try{const g=JSON.parse(localStorage.getItem('ch-rosto')||'null'); if(g&&g.f) S=Object.assign(S,g);}catch(e){}
const CAB=['#0b0908','#1d120c','#3a2213','#6b4323','#a8743b','#d2b07a','#8a8784','#dcdad6','#7a1f16'], IRIS=['#2a170d','#4a2a14','#7a5426','#6b6a34','#3f6244','#4a6f8f','#8296a3'], PANO=['#f1efe9','#15181c','#5b6168','#7d1f1c','#1f3a5f','#2f4a35','#c99a1a'];

/* ---------- forma: soma os alvos e subdivide ---------- */
const cur=new Float32Array(nV*3),P=new Float32Array(nS*3),N=new Float32Array(nS*3),REST=new Float32Array(nS*3);
function soma(e,w){ if(!e||!w)return; const s=e.s*w,I=e.i,D=e.d; for(let k=0,j=0;k<I.length;k++,j+=3){const q=I[k]*3;cur[q]+=D[j]*s;cur[q+1]+=D[j+1]*s;cur[q+2]+=D[j+2]*s;} }
function forma(st){ cur.set(base); const fe=st.sexo,ve=clamp((st.idade-25)/60,0,1),t=st.af+st.as+st.eu||1;
  for(const [sx,ws] of [['male',1-fe],['female',fe]]) for(const [a,wa] of [['young',1-ve],['old',ve]]){const w=ws*wa; if(w<1e-4)continue;
    soma(MAC[`african-${sx}-${a}`],w*st.af/t);soma(MAC[`asian-${sx}-${a}`],w*st.as/t);soma(MAC[`caucasian-${sx}-${a}`],w*st.eu/t);
    const u=`u-${sx}-${a}-`; soma(MAC[u+'average-average'],w*(1-Math.abs(st.peso)-Math.abs(st.musc))); soma(MAC[u+(st.peso<0?'average-min':'average-max')],w*Math.abs(st.peso)); soma(MAC[u+(st.musc<0?'min-average':'max-average')],w*Math.abs(st.musc));}
  for(const k in st.f){const x=st.f[k]; if(x) soma(ALVO[k]&&ALVO[k][x<0?0:1],Math.abs(x));} }
function subdivide(o){ for(let r=0,q=0;r<nS;r++,q+=3){let x=0,y=0,z=0;for(let k=ptr[r];k<ptr[r+1];k++){const i=ci[k]*3,w=cw[k];x+=cur[i]*w;y+=cur[i+1]*w;z+=cur[i+2]*w;}o[q]=x;o[q+1]=y;o[q+2]=z;} }
function normais(p,n){ n.fill(0); for(let k=0;k<tri.length;k+=3){const a=tri[k]*3,b=tri[k+1]*3,c=tri[k+2]*3,ux=p[b]-p[a],uy=p[b+1]-p[a+1],uz=p[b+2]-p[a+2],wx=p[c]-p[a],wy=p[c+1]-p[a+1],wz=p[c+2]-p[a+2],x=uy*wz-uz*wy,y=uz*wx-ux*wz,z=ux*wy-uy*wx;
    n[a]+=x;n[a+1]+=y;n[a+2]+=z;n[b]+=x;n[b+1]+=y;n[b+2]+=z;n[c]+=x;n[c+1]+=y;n[c+2]+=z;} for(let i=0;i<n.length;i+=3){const l=1/(Math.hypot(n[i],n[i+1],n[i+2])||1);n[i]*=l;n[i+1]*=l;n[i+2]*=l;} }
forma({...DEF,f:{}}); subdivide(REST); const NR0=new Float32Array(nS*3); normais(REST,NR0);
const olhoC=(lado,o)=>{const [i0,n]=H.partes[`helper-${lado}-eye`];let x=0,y=0,z=0;for(let i=i0;i<i0+n;i++){x+=cur[i*3];y+=cur[i*3+1];z+=cur[i*3+2];}o.set(x/n,y/n,z/n);let r=0;for(let i=i0;i<i0+n;i++)r+=Math.hypot(cur[i*3]-o.x,cur[i*3+1]-o.y,cur[i*3+2]-o.z);return r/n;};
const E0=new THREE.Vector3(); const rO=olhoC('l',E0);
// pontos de referência do rosto em repouso
let topo=-9,queixo=9,nz=-9,nzY=0; for(let i=0;i<nS;i++){const x=REST[i*3],y=REST[i*3+1],z=REST[i*3+2]; topo=Math.max(topo,y); if(z>nz&&y>7){nz=z;nzY=y;} }
let boY=0,bw=0; for(let i=0;i<nS;i++){const w=lab[i]; if(w>150){boY+=REST[i*3+1]*w;bw+=w;}} boY/=bw; { let m=-9; for(let i=0;i<nS;i++){const x=Math.abs(REST[i*3]),y=REST[i*3+1],z=REST[i*3+2]; if(x<.05&&y<boY-.25&&y>boY-.75){const q=z-(boY-y)*.9; if(q>m){m=q;queixo=y;}}} }
const REF={olhoY:E0.y,olhoX:E0.x,topo,nzY,boY,queixo,rO}; window.REF=REF;

/* ---------- máscaras por vértice ---------- */
const ORE=new Float32Array(nS);{const f=new Float32Array(nV);for(const e of ALVO.orelha_tam){let m=0;for(let k=0;k<e.i.length;k++)m=Math.max(m,Math.hypot(e.d[k*3],e.d[k*3+1],e.d[k*3+2]));for(let k=0;k<e.i.length;k++)if(Math.hypot(e.d[k*3],e.d[k*3+1],e.d[k*3+2])>m*.42)f[e.i[k]]=1;}for(let i=0;i<nS;i++){let s=0;for(let k=ptr[i];k<ptr[i+1];k++)s+=cw[k]*(f[ci[k]]||0);ORE[i]=s;} let a=9,b=-9,c=9,d=-9; for(let i=0;i<nS;i++) if(ORE[i]>.6&&REST[i*3]>0){const y=REST[i*3+1],z=REST[i*3+2];a=Math.min(a,y);b=Math.max(b,y);c=Math.min(c,z);d=Math.max(d,z);} for(let i=0;i<nS;i++) if(Math.abs(REST[i*3])>.5){const u=(REST[i*3+1]-(a+b)/2)/((b-a)*.52),w=(REST[i*3+2]-(c+d)/2)/((d-c)*.54);ORE[i]=Math.max(ORE[i],sm(1.12,.88,Math.hypot(u,w)));}}
const RI=Object.fromEntries(H.reg.map((r,i)=>[r,i])), aM=new Float32Array(nS*4),aZ=new Float32Array(nS*4),aHi=new Float32Array(nS);
function linhaCab(x,z,rec){ x=Math.abs(x); const f=REF.olhoY+.72-rec*.16; // testa
  const temp=mix(f,REF.olhoY+.16,sm(.34,.66,x)); const cost=REF.olhoY-.08; const nuca=REF.boY+.02;
  let y=mix(temp,cost+.10,sm(1.10,.92,z)); y=mix(y,cost-.22,sm(.94,.80,z)*sm(.46,.58,z)); return mix(y,nuca,sm(.40,.02,z)); }
function mascaras(){ const rec=1-S.linha; for(let i=0;i<nS;i++){const x=REST[i*3],y=REST[i*3+1],z=REST[i*3+2],ax=Math.abs(x),ore=rm[i*NR+RI.orelha]/255;
  const L=lab[i]/255, cx=ax-REF.olhoX;
  const cab=sm(-.03,.07,y-linhaCab(x,z,rec)+(Math.sin(x*61+z*47)*.012))*(1-sm(.05,.35,ORE[i]));
  // barba: mandíbula, queixo, bigode
  const bx=ax; const cima=mix(REF.boY+.19,REF.olhoY-.30,sm(.30,.62,bx)); let bar=sm(.09,-.10,y-cima+Math.sin(x*83+y*57)*.014)*sm(REF.queixo-.42,REF.queixo-.22,y)*sm(.30,.50,z)*(1-sm(.10,.3,ore)); bar*=1-sm(.10,.32,L)*.98; bar*=1-sm(.03,.0,Math.abs(y-(REF.boY+.19)))*sm(.07,.0,bx)*.5;
  const big=sm(.05,.0,y-(REF.boY+.2))*sm(-.02,.05,y-REF.boY+.02)*sm(.34,.26,bx), cav=sm(.26,.19,bx)*sm(.03,-.03,y-(REF.boY+.2));
  if(S.btipo===1) bar*=Math.max(cav,big*sm(.3,.2,bx)); if(S.btipo===2) bar*=big; if(S.btipo===3) bar*=1-cav*0; 
  aM[i*4]=L;aM[i*4+1]=ao[i]/255;aM[i*4+2]=bar;aM[i*4+3]=cab;
  const nar=Math.max(rm[i*NR+RI.ponta],rm[i*NR+RI.narina])/255, boc=Math.exp(-(((ax-.40)/.17)**2+((y-(REF.olhoY-.36))/.16)**2))*sm(.7,.95,z);
  aZ[i*4]=clamp(nar*.8+boc*.9+ore*.75+Math.exp(-((ax/.13)**2+((y-REF.queixo-.05)/.1)**2))*.4*sm(.8,1,z),0,1);
  aZ[i*4+1]=Math.exp(-(((cx+.02)/.17)**2+((y-(REF.olhoY-.13))/.055)**2))*sm(.9,1.05,z);            // olheira
  aZ[i*4+2]=clamp(Math.exp(-((ax/.42)**2+((y-(REF.olhoY-.22))/.2)**2)),0,1)*sm(.8,1,z);              // sardas
  aZ[i*4+3]=clamp(Math.exp(-((ax/.30)**2+((y-(REF.olhoY+.45))/.22)**2))+nar+Math.exp(-((ax/.1)**2+((y-REF.queixo)/.12)**2)),0,1);} } // zona oleosa
mascaras();

/* ---------- cena ---------- */
const cv=$('#c'),R=new THREE.WebGLRenderer({canvas:cv,antialias:true,alpha:true,powerPreference:'high-performance'}); R.outputColorSpace=THREE.SRGBColorSpace; R.toneMapping=THREE.ACESFilmicToneMapping; R.toneMappingExposure=1.02; R.shadowMap.enabled=true; R.shadowMap.type=THREE.VSMShadowMap;
const cena=new THREE.Scene(),cam=new THREE.PerspectiveCamera(21,1,.5,60),G=new THREE.Group(); cena.add(G); G.position.set(0,-REF.olhoY+.18,-.45);
{ // estúdio: caixas de luz viram o reflexo do ambiente
  const e=new THREE.Scene(); e.background=new THREE.Color(.035,.042,.052); const cx=(c,i,w,h,x,y,z)=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshBasicMaterial({color:new THREE.Color(c).multiplyScalar(i),side:THREE.DoubleSide}));m.position.set(x,y,z);m.lookAt(0,0,0);e.add(m);};
  cx('#fff1de',7,2.6,3.4,-4,2.6,4);cx('#bcd4ff',2.4,2,4,5,1,2.4);cx('#ffb35a',3.2,1.6,3,4.4,1.5,-4);cx('#7fb0ff',3,1.6,3.4,-4.6,1.4,-3.6);cx('#ffffff',.9,6,2,0,6,0);cx('#3a2c22',.8,8,8,0,-5,0);
  const pm=new THREE.PMREMGenerator(R); cena.environment=pm.fromScene(e,.03).texture; }
const chave=new THREE.DirectionalLight('#fff4e6',2.55); chave.position.set(-2.9,2.7,4.2); chave.castShadow=true; chave.shadow.mapSize.set(1024,1024); Object.assign(chave.shadow.camera,{left:-1.7,right:1.7,top:1.7,bottom:-1.9,near:1,far:12}); chave.shadow.radius=7; chave.shadow.blurSamples=18; chave.shadow.bias=-.0004; chave.shadow.normalBias=.03; cena.add(chave,chave.target);
const contra=new THREE.DirectionalLight('#ffb669',2.0); contra.position.set(3.6,1.6,-3.2); const frio=new THREE.DirectionalLight('#8db8ff',1.3); frio.intensity=.8;frio.position.set(-3.8,1.4,-3); const ench=new THREE.DirectionalLight('#c6d8f2',.45); ench.position.set(3.4,.2,3.6); cena.add(contra,frio,ench);

const RUIDO=`
float h13(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
vec3 h33(vec3 p){p=fract(p*vec3(.1031,.1030,.0973));p+=dot(p,p.yxz+33.33);return fract((p.xxy+p.yxx)*p.zyx);}
float vn(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h13(i),h13(i+vec3(1,0,0)),f.x),mix(h13(i+vec3(0,1,0)),h13(i+vec3(1,1,0)),f.x),f.y),mix(mix(h13(i+vec3(0,0,1)),h13(i+vec3(1,0,1)),f.x),mix(h13(i+vec3(0,1,1)),h13(i+vec3(1,1,1)),f.x),f.y),f.z);}
float fb(vec3 p){return vn(p)*.5+vn(p*2.03+7.1)*.25+vn(p*4.1+3.3)*.125+.06;}
vec2 cel(vec3 p){vec3 b=floor(p-.5);float d=9.,id=0.;for(int x=0;x<2;x++)for(int y=0;y<2;y++)for(int z=0;z<2;z++){vec3 g=b+vec3(x,y,z);vec3 q=g+h33(g)*.9-p;float l=dot(q,q);if(l<d){d=l;id=h13(g+5.);}}return vec2(sqrt(d),id);}`;
const uP={uPele:{value:new THREE.Color()},uLabio:{value:new THREE.Color()},uPelo:{value:new THREE.Color()},uA:{value:new THREE.Vector4()},uB:{value:new THREE.Vector4()},uC:{value:new THREE.Vector4()},uHi:{value:0}};
const pele=new THREE.MeshPhysicalMaterial({roughness:.5,envMapIntensity:.85,specularIntensity:.55,sheen:.18,sheenRoughness:.45,sheenColor:new THREE.Color('#ffd9c4')});
pele.onBeforeCompile=s=>{Object.assign(s.uniforms,uP);
  s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nattribute vec3 rest;attribute vec4 aM,aZ;attribute float aHi;varying vec3 vR;varying vec4 vM,vZ;varying float vHi;').replace('#include <begin_vertex>','#include <begin_vertex>\nvR=rest;vM=aM;vZ=aZ;vHi=aHi;');
  s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nuniform vec3 uPele,uLabio,uPelo;uniform vec4 uA,uB,uC;uniform float uHi;uniform mat3 normalMatrix;varying vec3 vR;varying vec4 vM,vZ;varying float vHi;float gLab,gFol;'+RUIDO+`
  float alt(vec3 p0,float lb,float po,float ru){ vec3 p=mat3(.36,.48,-.8,-.8,.6,.0,.48,.64,.6)*p0; vec2 c=cel(p*46.); float h=-smoothstep(.42,.05,c.x)*.55*po; h+=(vn(p*95.)-.5)*.32; h+=(fb(p*24.)-.5)*.26*(1.-lb);
    h-=lb*pow(1.-abs(2.*vn(vec3(p0.x*52.,p0.y*7.,p0.z*9.))-1.),3.)*1.3; h-=(1.-lb)*ru*pow(1.-abs(2.*vn(vec3(p0.x*5.,p0.y*34.,p0.z*7.))-1.),7.)*1.1; return h; }`)
  .replace('#include <map_fragment>',`
   float lb=smoothstep(.24,.5,vM.x+(vn(vR*30.)-.5)*.10); gLab=lb; vec3 p=vR;
   float man=fb(p*3.2),man2=vn(p*13.);
   vec3 c=uPele; c*=mix(vec3(1.),vec3(1.10,.80,.74),clamp((vZ.x*.85+(man-.45)*.7)*uA.x,0.,1.)); c*=1.+(man2-.5)*.10; c*=mix(vec3(1.),vec3(.97,1.0,.90),smoothstep(.55,.9,vZ.w)*.35);
   c*=mix(vec3(1.),vec3(.74,.66,.72),clamp(vZ.y*uA.y*1.15,0.,1.));
   { vec2 s1=cel(p*17.); float f=smoothstep(.34,.12,s1.x+(vn(p*60.)-.5)*.12)*step(1.-uA.z*.75,s1.y)*smoothstep(.12,.6,vZ.z+uA.z*.2); vec2 s2=cel(p*31.+9.); f=max(f,.7*smoothstep(.32,.12,s2.x)*step(1.-uA.z*.6,s2.y)*smoothstep(.2,.7,vZ.z)); c=mix(c,c*vec3(.66,.47,.36),f*.62); }
   { vec2 m=cel(p*3.1+2.); float f=smoothstep(.052,.034,m.x)*step(1.-uA.w*.55,m.y); c=mix(c,vec3(.10,.05,.035),f*.8); }
   vec3 cl=uLabio*(1.+(vn(vec3(p.x*46.,p.y*9.,p.z*9.))-.5)*.28); c=mix(c,cl,lb*.86);
   { vec2 q=cel(p*62.+4.); float fol=smoothstep(.36,.10,q.x); float bz=vM.z*uB.x; float sombra=smoothstep(.05,.9,bz+(vn(p*9.)-.5)*.35*bz); c=mix(c,mix(c*vec3(.70,.72,.76),uPelo*.5+.012,.35),sombra*.62); c=mix(c,uPelo*.55,fol*sombra*.78);
     float cz=smoothstep(.15,.85,vM.w+(vn(p*16.)-.5)*.5)*uB.y; c=mix(c,mix(c*.5,uPelo*.6,.7),cz*.88); c=mix(c,uPelo*.5,fol*cz*.6); gFol=max(sombra,cz); }
   c*=1.-smoothstep(.35,.05,cel(p*46.).x)*.10*uB.z;
   c=mix(c,c*1.5+vec3(.10,.07,.0),vHi*uHi*.42);
   diffuseColor.rgb=c;`)
  .replace('#include <roughnessmap_fragment>','float roughnessFactor=mix(mix(.62,.36,uB.w*(.45+.55*vZ.w)),.34,gLab)+(vn(vR*40.)-.5)*.10+gFol*.12;')
  .replace('#include <normal_fragment_maps>',`{ float d=length(fwidth(vR)); float k=smoothstep(.020,.0035,d); if(k>.0){ float e=.0016; vec3 q=vR; float h0=alt(q,gLab,uB.z,uC.x); vec3 g=vec3(alt(q+vec3(e,0,0),gLab,uB.z,uC.x),alt(q+vec3(0,e,0),gLab,uB.z,uC.x),alt(q+vec3(0,0,e),gLab,uB.z,uC.x))-h0; g=normalMatrix*(g/e)*.0030; g-=normal*dot(g,normal); normal=normalize(normal-g*k*(.38+.5*uB.z)); } }`)
  .replace('#include <lights_physical_pars_fragment>',THREE.ShaderChunk.lights_physical_pars_fragment.replace('reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );',`{ float nl=dot(geometryNormal,directLight.direction); vec3 w=vec3(.34,.12,.06); vec3 wr=clamp((nl+w)/(1.+w),0.,1.); wr=wr*wr*(3.-2.*wr)*.35+wr*.65; reflectedLight.directDiffuse+=directLight.color*wr*BRDF_Lambert(material.diffuseColor); }`))
  .replace('#include <aomap_fragment>',`{ float a=clamp(vM.y*1.08,0.,1.); vec3 ac=vec3(pow(a,.75),pow(a,1.15),pow(a,1.3)); reflectedLight.indirectDiffuse*=ac; reflectedLight.indirectSpecular*=a*a; reflectedLight.directDiffuse*=mix(vec3(1.),ac,.45)*smoothstep(.02,.22,a); reflectedLight.directSpecular*=mix(1.,a,.7); }`);};
const geo=new THREE.BufferGeometry(); const at=(n,a,k)=>{const b=new THREE.BufferAttribute(a,k);geo.setAttribute(n,b);return b;}; const gP=at('position',P,3),gN=at('normal',N,3),gM=at('aM',aM,4),gZ=at('aZ',aZ,4),gH=at('aHi',aHi,1); at('rest',REST,3); geo.setIndex(new THREE.BufferAttribute(tri,1));
const corpo=new THREE.Mesh(geo,pele); corpo.castShadow=corpo.receiveShadow=true; corpo.frustumCulled=false; G.add(corpo);

/* ---------- olhos ---------- */
const uO={uIris:{value:new THREE.Color()},uPup:{value:.36}};
const matO=new THREE.MeshPhysicalMaterial({roughness:.16,clearcoat:1,clearcoatRoughness:.02,envMapIntensity:1.1,specularIntensity:.5});
matO.onBeforeCompile=s=>{Object.assign(s.uniforms,uO); s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vL;varying vec3 vWl;').replace('#include <begin_vertex>','#include <begin_vertex>\nvL=normalize(position);vWl=normalize(mat3(modelMatrix)*position);');
  s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nuniform vec3 uIris;uniform float uPup;varying vec3 vL,vWl;'+RUIDO).replace('#include <map_fragment>',`
   float r=acos(clamp(vL.z,-1.,1.))/.485; float an=atan(vL.y,vL.x); vec3 esc=vec3(.60,.565,.54); esc=mix(esc,vec3(.52,.27,.23),smoothstep(1.2,3.2,r)*.6);
   float ve=pow(1.-abs(2.*vn(vec3(an*7.+vn(vL*9.)*2.5,r*2.2,3.))-1.),14.); esc=mix(esc,vec3(.62,.16,.12),ve*smoothstep(1.25,2.6,r)*.55);
   float fi=vn(vec3(cos(an)*13.,sin(an)*13.,r*1.7)),fi2=vn(vec3(cos(an)*34.,sin(an)*34.,r*2.4+4.)); vec3 ir=uIris*(.35+fi*.62+fi2*.5); ir=mix(ir,uIris*vec3(1.5,1.3,.95)+.01,smoothstep(.62,.40,r)*.45*fi2); ir*=mix(1.,.16,smoothstep(.76,1.02,r)); ir*=.75+.75*smoothstep(.55,-.7,vL.y/.45);
   ir=mix(vec3(.004),ir,smoothstep(uPup-.03,uPup+.05,r)); vec3 co=mix(ir,esc,smoothstep(.95,1.09,r)); co*=mix(1.,.34,smoothstep(.16,.46,vWl.y)); co*=mix(1.,.62,smoothstep(.30,.62,-vWl.y)); co*=mix(1.,.55,smoothstep(.45,.85,abs(vWl.x)));
   diffuseColor.rgb=co;`);};
const esf=new THREE.SphereGeometry(1,64,48),OE=new THREE.Mesh(esf,matO),OD=new THREE.Mesh(esf,matO); G.add(OE,OD);
// linha d'água e cílios: tiras auxiliares da malha, com os fios desenhados na transparência
const cil=[]; const matC=new THREE.ShaderMaterial({transparent:true,side:THREE.DoubleSide,depthWrite:false,uniforms:{uPelo:uP.uPelo},vertexShader:'attribute vec2 st;varying vec2 q;void main(){q=st;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader:'varying vec2 q;uniform vec3 uPelo;float h(float n){return fract(sin(n*91.7)*4375.5);}void main(){float a=0.;for(int k=0;k<2;k++){float f=k==0?46.:31.;float s=q.x*f+(q.x-.5)*q.y*9.+float(k)*.37;float i=floor(s);float w=fract(s)-.5+(h(i)-.5)*.5;float c=.62+.38*h(i+7.);float fw=fwidth(q.x)*f; float le=.17*(1.-q.y/c)+.02; float fi=smoothstep(le+fw*.6,max(.0,le*.3-fw*.2),abs(w))*step(q.y,c); a=max(a,mix(fi,.42*(1.-q.y),smoothstep(.35,1.1,fw)));}a=max(a,smoothstep(.14,.0,q.y)*.75);if(a<.02)discard;gl_FragColor=vec4(uPelo*.12,a*.92);}'});
for(const k in H.cil){const [li,co,ix]=H.cil[k],q=v(Uint16Array,ix),n=li*co,g=new THREE.BufferGeometry(),p=new Float32Array(n*3),st=new Float32Array(n*2),t=[]; for(let a=0;a<li;a++)for(let b=0;b<co;b++){st[(a*co+b)*2]=b/(co-1);st[(a*co+b)*2+1]=a/(li-1);if(a<li-1&&b<co-1){const u=a*co+b;t.push(u,u+1,u+co,u+1,u+co+1,u+co);}}
  g.setAttribute('position',new THREE.BufferAttribute(p,3));g.setAttribute('st',new THREE.BufferAttribute(st,2));g.setIndex(t);const m=new THREE.Mesh(g,matC);m.frustumCulled=false;m.renderOrder=3;G.add(m);cil.push([q,n,p,g.attributes.position]);}

/* ---------- pelos: fios em fita, presos à pele ---------- */
const uCen={value:new THREE.Vector3(.78,8.37,.42)},uTopo={value:.9};
const LUZ={uCentro:uCen,uTopo,uK:{value:chave.position.clone().normalize()},uF:{value:contra.position.clone().normalize()},uG:{value:frio.position.clone().normalize()}};
const VS=`attribute vec3 raiz,nor;attribute vec4 rnd;attribute vec3 rr;uniform float uLongo,uLen,uVol,uOnda,uLarg,uGrav,uCres;uniform int uModo;varying float vT,vS;varying vec3 vTg,vNr,vV;varying vec4 vRd;
vec3 curva(float t,vec3 n,vec3 dir,vec3 b,float L){ vec3 p=raiz; float fase=rnd.x*6.283; p+=n*L*uVol*(t-.45*t*t); p+=dir*L*(pow(t,1.35)); p.y-=uGrav*L*t*t; float am=uOnda*(.25+.75*t); p+=(b*sin(t*uCres+fase)+n*cos(t*uCres+fase)*.8)*am*L*.24; return p; }
void main(){ vec3 n=normalize(nor); vec3 alvo; float x=rr.x,y=rr.y,z=rr.z;
 if(uModo==0) alvo=mix(vec3(sign(x+.18)*.75*smoothstep(0.,.35,abs(x+.18))+.12,.05-.55*smoothstep(.45,.8,abs(x)),mix(-.75,.35,smoothstep(.55,1.15,z))),vec3(sign(x+.10)*(.30+.75*smoothstep(.55,1.1,z)),-.75,-.20-.55*smoothstep(.6,1.2,z)),uLongo);      // penteado
 else if(uModo==1) alvo=normalize(raiz-vec3(0.,uCentro.y,uCentro.z))+vec3(rnd.y-.5,rnd.z-.5,rnd.w-.5)*1.2;                                                                                       // crespo
 else if(uModo==2) alvo=vec3(sign(x)*.35,-1.,.10);                                                                                                      // barba
 else alvo=vec3(sign(x)*1.,mix(.95,-.32,smoothstep(.02,.36,abs(x)-.10)),-.1);                                                                              // sobrancelha
 vec3 dir=alvo-n*dot(alvo,n)*(uModo==1?.2:1.); dir=normalize(dir+(vec3(rnd.y,rnd.z,rnd.w)-.5)*(uModo==3?.30:(uModo==2?.6:mix(.34,.20,uLongo)))); vec3 b=normalize(cross(n,dir)); float L=uLen*(.62+.55*rnd.w);
 float t=position.y; vec3 p=curva(t,n,dir,b,L),p2=curva(min(t+.06,1.06),n,dir,b,L),tg=normalize(p2-p+1e-6);
 if(uModo<2&&L>.25){ vec3 c=vec3(0.,uCentro.y,uCentro.z),r=vec3(uCentro.x,uTopo+.02,uCentro.x*1.30); vec3 q=(p-c)/r; float l=length(q); if(l<1.02&&p.y>c.y-.85) p=c+q/max(l,.2)*1.02*r;  if(uLongo>.5){ float fr=smoothstep(c.z+.05,c.z+.45,p.z)*smoothstep(c.y+.62,c.y+.30,p.y); float li=uCentro.x*(.90+.16*rnd.z); p.x=mix(p.x,(rr.x+.10>0.?1.:-1.)*max(abs(p.x),li),fr); p.z=mix(p.z,min(p.z,c.z+.52+.2*rnd.y),fr); float ab=smoothstep(c.y-.75,c.y-1.35,p.y); p.xz=mix(p.xz,c.xz+(p.xz-c.xz)*1.02,ab); } }
 vec4 mv=modelViewMatrix*vec4(p,1.); vec3 vt=normalize(mat3(modelViewMatrix)*tg); vec3 lado=normalize(cross(vt,vec3(0,0,1))+vec3(1e-5,0,0)); mv.xyz+=lado*position.x*uLarg*(1.-.75*t*t)*(.7+.6*rnd.y);
 vT=t;vS=position.x;vTg=normalize(mat3(modelMatrix)*tg);vNr=normalize(mat3(modelMatrix)*n);vV=normalize(cameraPosition-(modelMatrix*vec4(p,1.)).xyz);vRd=rnd; gl_Position=projectionMatrix*mv; }`.replace('uniform int uModo;','uniform int uModo;uniform vec3 uCentro;uniform float uTopo;');
const FS=`uniform vec3 uPelo,uK,uF,uG;uniform float uBrilho,uAlfa;varying float vT,vS;varying vec3 vTg,vNr,vV;varying vec4 vRd;
float kk(vec3 t,vec3 h,float e){float d=dot(t,h);return pow(sqrt(max(0.,1.-d*d)),e);}
void main(){ vec3 t=normalize(vTg+vNr*(vRd.z-.5)*.25); vec3 c=uPelo*(.7+.65*vRd.x); float som=mix(.30,1.,smoothstep(0.,.55,vT)); vec3 o=vec3(0.);
 float w1=smoothstep(-.35,.75,dot(vNr,uK)); float dk=sqrt(max(0.,1.-pow(dot(t,uK),2.))); o+=c*dk*w1*1.7*vec3(1.,.94,.86); vec3 h=normalize(uK+vV); o+=(kk(t,h,120.)*.16*vec3(1.,.95,.88)+kk(normalize(t+vNr*.12),h,22.)*.55*c*2.4)*w1*uBrilho;
 float w2=smoothstep(-.2,.7,dot(vNr,uF)); h=normalize(uF+vV); o+=(c*.9+kk(t,h,60.)*.10*uBrilho)*w2*vec3(1.,.70,.40)*.62; float w3=smoothstep(-.2,.7,dot(vNr,uG)); h=normalize(uG+vV); o+=(c*.6+kk(t,h,60.)*.09*uBrilho)*w3*vec3(.55,.74,1.)*.38; o+=c*.24;
 o*=som; float a=uAlfa*smoothstep(1.,.55,abs(vS)*1.0)*(1.-smoothstep(.8,1.,vT)*.7); if(a<.03)discard; gl_FragColor=vec4(o,a);
 #include <tonemapping_fragment>
 #include <colorspace_fragment>
}`;
const fita=(()=>{const g=new THREE.BufferGeometry(),p=[],ix=[],M=7;for(let i=0;i<=M;i++){p.push(-1,i/M,0,1,i/M,0);if(i<M){const a=i*2;ix.push(a,a+1,a+2,a+1,a+3,a+2);}}g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setIndex(ix);return g;})();
let semente=7; const rnd=()=>{semente=(semente*16807)%2147483647;return semente/2147483647;};
function tufo(max,modo,ordem){ const g=new THREE.InstancedBufferGeometry(); g.index=fita.index; g.setAttribute('position',fita.attributes.position); const A={}; for(const [k,n] of [['raiz',3],['nor',3],['rnd',4],['rr',3]]){A[k]=new THREE.InstancedBufferAttribute(new Float32Array(max*n),n);g.setAttribute(k,A[k]);}
  const m=new THREE.ShaderMaterial({vertexShader:VS,fragmentShader:FS,side:THREE.DoubleSide,transparent:false,alphaToCoverage:true,uniforms:{uPelo:{value:new THREE.Color()},...LUZ,uLongo:{value:0},uLen:{value:.1},uVol:{value:.4},uOnda:{value:.1},uLarg:{value:.004},uGrav:{value:.1},uCres:{value:9},uModo:{value:modo},uBrilho:{value:1},uAlfa:{value:1}}});
  const me=new THREE.Mesh(g,m); me.frustumCulled=false; me.renderOrder=ordem; G.add(me); return {me,g,m,A,max,n:0,t:new Uint32Array(max),b:new Float32Array(max*2)}; }
const cabelo=tufo(40000,0,4),barba=tufo(20000,2,2),sobr=tufo(900,3,2);
const area=new Float32Array(tri.length/3+1); for(let k=0;k<tri.length/3;k++){const a=tri[k*3]*3,b=tri[k*3+1]*3,c=tri[k*3+2]*3,ux=REST[b]-REST[a],uy=REST[b+1]-REST[a+1],uz=REST[b+2]-REST[a+2],wx=REST[c]-REST[a],wy=REST[c+1]-REST[a+1],wz=REST[c+2]-REST[a+2]; area[k]=Math.hypot(uy*wz-uz*wy,uz*wx-ux*wz,ux*wy-uy*wx)/2;}
function planta(T,peso){ semente=11+T.max; const acc=new Float64Array(area.length); let s=0; for(let k=0;k<tri.length/3;k++){const w=(peso(tri[k*3])+peso(tri[k*3+1])+peso(tri[k*3+2]))/3; s+=area[k]*w*w;acc[k]=s;} T.n=s<1e-4?0:T.max;
  for(let i=0;i<T.n;i++){const r=rnd()*s;let lo=0,hi=tri.length/3-1;while(lo<hi){const m=(lo+hi)>>1;if(acc[m]<r)lo=m+1;else hi=m;} let a=rnd(),b=rnd();if(a+b>1){a=1-a;b=1-b;} T.t[i]=lo;T.b[i*2]=a;T.b[i*2+1]=b;for(let q=0;q<4;q++)T.A.rnd.array[i*4+q]=rnd(); const A=tri[lo*3]*3,Bb=tri[lo*3+1]*3,C=tri[lo*3+2]*3;for(let j=0;j<3;j++)T.A.rr.array[i*3+j]=REST[A+j]*(1-a-b)+REST[Bb+j]*a+REST[C+j]*b;}
  T.A.rnd.needsUpdate=T.A.rr.needsUpdate=true; T.g.instanceCount=T.n; }
function prende(T){ const r=T.A.raiz.array,n=T.A.nor.array; for(let i=0;i<T.n;i++){const k=T.t[i]*3,a=tri[k]*3,b=tri[k+1]*3,c=tri[k+2]*3,u=T.b[i*2],w=T.b[i*2+1],q=1-u-w,o=i*3;for(let j=0;j<3;j++){r[o+j]=P[a+j]*q+P[b+j]*u+P[c+j]*w;n[o+j]=N[a+j]*q+N[b+j]*u+N[c+j]*w;}} T.A.raiz.needsUpdate=T.A.nor.needsUpdate=true; }
const pesoSob=i=>{const x=Math.abs(REST[i*3]),y=REST[i*3+1],z=REST[i*3+2]; if(z<.8||NR0[i*3+2]<.15)return 0; const u=(x-(REF.olhoX-.185))/.42; if(u<0||u>1)return 0; const c=REF.olhoY+.185+.075*Math.sin(Math.min(1,u*1.18)*Math.PI*.62)-.09*Math.max(0,u-.62), e=mix(.027,.011,sm(.35,1,u))*(.6+.4*sm(0,.12,u)); return Math.exp(-(((y-c)/e)**2))*sm(0,.06,u)*sm(1,.9,u);};

/* ---------- roupa ---------- */
const uR={uCor:{value:new THREE.Color()},uTipo:{value:0},uBase:{value:REF.queixo}};
const rP=new Float32Array(nS*3),geoR=new THREE.BufferGeometry(),rA=new THREE.BufferAttribute(rP,3); geoR.setAttribute('position',rA);geoR.setAttribute('normal',gN);geoR.setAttribute('rest',geo.attributes.rest);
{const ix=[];for(let k=0;k<tri.length;k+=3)if(REST[tri[k]*3+1]<REF.queixo-.15&&REST[tri[k+1]*3+1]<REF.queixo-.15)ix.push(tri[k],tri[k+1],tri[k+2]);geoR.setIndex(ix);}
const pano=new THREE.MeshPhysicalMaterial({roughness:.92,envMapIntensity:.5,sheen:.5,sheenRoughness:.6,side:THREE.DoubleSide});
pano.onBeforeCompile=s=>{Object.assign(s.uniforms,uR);s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nattribute vec3 rest;varying vec3 vR;').replace('#include <begin_vertex>','#include <begin_vertex>\nvR=rest;');
  s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nuniform vec3 uCor;uniform float uTipo,uBase;uniform mat3 normalMatrix;varying vec3 vR;'+RUIDO+`
  float gola(vec3 p){ float ax=abs(p.x),b; if(uTipo<.5) b=uBase-.80+.30*smoothstep(.75,-.25,p.z)-.0*ax; else if(uTipo<1.5) b=uBase-1.0+.34*smoothstep(.7,-.25,p.z)+.05*ax; else if(uTipo<2.5) b=uBase-.40+.12*smoothstep(.6,-.2,p.z); else b=uBase-.80+.30*smoothstep(.75,-.25,p.z)-.62*smoothstep(.30,.0,ax)*smoothstep(.3,.8,p.z); return b-p.y; }
  float pn(vec3 p){return (vn(p*vec3(7.,2.6,7.))-.5)*7.+(vn(p*vec3(15.,5.,15.))-.5)*2.;}`)
  .replace('#include <map_fragment>',`float g=gola(vR); if(g<0.) discard; if(uTipo>.5&&uTipo<1.5&&abs(vR.x)>1.28+.2*(vR.y-uBase+1.4)) discard; float faixa=smoothstep(.075,.068,g); vec3 c=uCor*(.93+.14*vn(vR*40.)); c*=mix(1.,.86,faixa*step(uTipo,2.5)); c*=1.-.5*smoothstep(.010,.0,abs(g-.074)); if(uTipo>2.5){float bt=length(vec2(vR.x,fract((vR.y)*3.2)-.5)/vec2(.034,.11)); c=mix(c,vec3(.75),smoothstep(1.,.8,bt)*step(.4,vR.z)); c*=1.-.35*smoothstep(.01,.0,abs(abs(vR.x)-.085))*step(.4,vR.z);} diffuseColor.rgb=c;`)
  .replace('#include <normal_fragment_maps>',`{float e=.002;float kk=smoothstep(.0075,.002,length(fwidth(vR)));float h0=pn(vR);vec3 q=vec3(pn(vR+vec3(e,0,0)),pn(vR+vec3(0,e,0)),pn(vR+vec3(0,0,e)))-h0;q=normalMatrix*(q/e)*.0085;q-=normal*dot(q,normal);normal=normalize(normal-q*mix(.12,.5,kk));}`);};
const roupa=new THREE.Mesh(geoR,pano); roupa.castShadow=roupa.receiveShadow=true; roupa.frustumCulled=false; G.add(roupa);

/* ---------- aplica o estado ---------- */
const cE=new THREE.Vector3(),cD=new THREE.Vector3(),hx=(l,t)=>{const x=clamp(t,0,1)*(l.length-1),i=Math.min(l.length-2,x|0);return new THREE.Color(l[i]).lerp(new THREE.Color(l[i+1]),x-i);};
function atualizaForma(st=S){ forma(st); subdivide(P); normais(P,N); const off=st.roupa===2?.075:.036; for(let i=0;i<nS*3;i++) rP[i]=P[i]+N[i]*off; gP.needsUpdate=gN.needsUpdate=rA.needsUpdate=true;
  let r=olhoC('l',cE); OE.position.copy(cE);OE.scale.setScalar(r*1.0); r=olhoC('r',cD);OD.position.copy(cD);OD.scale.setScalar(r*1.0);
  const ey=(cE.y+cD.y)/2,ez=(cE.z+cD.z)/2; G.position.set(0,.18-ey,-ez+.83); let tp=0; for(let i=1;i<nS*3;i+=3) if(P[i]>tp)tp=P[i]; let lx=0; for(let i=0;i<nS;i++) if(P[i*3+1]>ey+.3)lx=Math.max(lx,P[i*3]); uCen.value.set(lx+.02,ey+.17,ez-.86); uTopo.value=tp-(ey+.17);
  for(const [q,n,p,a] of cil){for(let i=0;i<n;i++)for(let c=0;c<3;c++)p[i*3+c]=cur[q[i]*3+c];a.needsUpdate=true;} prende(cabelo);prende(barba);prende(sobr); }
function atualizaPele(){ const c=hx(TONS,S.tom); const h={};c.getHSL(h);c.setHSL((h.h+(S.sub-.5)*.045+1)%1,clamp(h.s*(1+(S.sub-.5)*.25),0,1),h.l); uP.uPele.value.copy(c);
  {const l=uP.uLabio.value.copy(c),q=mix(.35,1,S.labio),e=S.tom; l.r*=mix(1,.98,q);l.g*=mix(1,mix(.52,.66,e),q);l.b*=mix(1,mix(.60,.78,e),q);l.multiplyScalar(mix(.98,.90,S.labio));} const esc=1-S.tom; uP.uA.value.set(S.verm*mix(.5,1.15,esc),S.olheira,S.sardas,S.pintas); const gris=sm(48,78,S.idade); const pc=new THREE.Color(CAB[S.cab]).lerp(new THREE.Color('#a9a7a4'),gris*.85); uP.uPelo.value.copy(pc);
  uP.uB.value.set(S.barba,S.corte===0?.8:S.corte===3?.42:1,S.poros,S.oleo); uP.uC.value.set(S.ruga*.35+sm(35,80,S.idade)*1.3,0,0,0); uO.uIris.value.set(IRIS[S.iris]); uR.uCor.value.set(PANO[S.rcor]);uR.uTipo.value=S.roupa;
  for(const T of [cabelo,barba,sobr]) T.m.uniforms.uPelo.value.copy(pc); sobr.m.uniforms.uPelo.value.multiplyScalar(1.15); }
function atualizaPelo(raiz){ if(raiz){mascaras();gM.needsUpdate=true;planta(cabelo,i=>aM[i*4+3]>.35?1:0);planta(barba,i=>aM[i*4+2]>.08?aM[i*4+2]:0);planta(sobr,pesoSob);prende(cabelo);prende(barba);prende(sobr);}
  const u=cabelo.m.uniforms,k=S.corte; const L=[.03,mix(.08,.34,S.comp),mix(.12,.50,S.comp),mix(.55,1.35,S.comp)][k]; u.uLen.value=L; u.uLongo.value=k===3?1:0; u.uModo.value=k===2?1:0; u.uVol.value=[.9,mix(.10,.62,S.vol),mix(.7,1.3,S.vol),mix(.05,.24,S.vol)][k]; u.uOnda.value=k===2?mix(.7,1.5,S.onda):k===0?0:S.onda*(k===3?.45:.9); u.uCres.value=k===2?26:mix(6,15,S.onda)*(k===3?1.5:1); u.uGrav.value=[0,.12,.02,.95][k]; u.uLarg.value=[.0026,.0036,.0034,.0052][k]; u.uBrilho.value=k===2?.45:1; cabelo.me.visible=true; cabelo.g.instanceCount=cabelo.n;
  const b=barba.m.uniforms; const d=S.barba; b.uLen.value=mix(.022,.38,S.bcomp*S.bcomp*.8+S.bcomp*.2); b.uVol.value=.42;b.uOnda.value=.35;b.uCres.value=8;b.uGrav.value=.35;b.uLarg.value=.0021;b.uBrilho.value=.6; barba.g.instanceCount=(d<.22||S.bcomp<.06)?0:Math.floor(barba.n*sm(.2,.95,d)); 
  const s=sobr.m.uniforms; s.uLen.value=.066;s.uVol.value=.16;s.uOnda.value=.05;s.uGrav.value=0;s.uLarg.value=.0021;s.uBrilho.value=.5;s.uAlfa.value=.92;sobr.g.instanceCount=Math.floor(sobr.n*mix(.15,1,S.sobr)); }
let sujo=true; const guarda=()=>{try{localStorage.setItem('ch-rosto',JSON.stringify(S));}catch(e){}};

/* ---------- painel ---------- */
const F=(k,n)=>({k,n,f:1}); const GR={
 Formato:[F('cab_larg','Largura da cabeça'),F('cab_alt','Altura'),F('cab_prof','Profundidade'),F('cab_gord','Rosto cheio'),F('f_oval','Oval'),F('f_round','Redondo'),F('f_square','Quadrado'),F('f_rectangular','Retangular'),F('f_triangular','Base larga'),F('f_invertedtriangular','Base fina'),F('f_diamond','Diamante'),F('cab_nuca','Nuca')],
 Testa:[F('testa_alt','Altura'),F('testa_temp','Têmporas'),F('testa_incl','Inclinação'),F('testa_arco','Curva')],
 Sobrancelha:[F('sobr_alt','Altura'),F('sobr_ang','Ângulo'),F('sobr_frente','Osso para a frente'),{k:'sobr',n:'Densidade',p:1}],
 Olhos:[F('olho_tam','Tamanho'),F('olho_dist','Distância'),F('olho_alt','Altura'),F('olho_abre','Abertura'),F('olho_canto_fora','Canto de fora'),F('olho_canto_dentro','Canto de dentro'),F('olho_dobra','Dobra da pálpebra'),F('olho_prega','Prega interna'),F('olho_bolsa','Bolsa'),F('olho_fundo','Fundo')],
 Nariz:[F('nariz_tam','Tamanho'),F('nariz_larg','Largura'),F('nariz_prof','Projeção'),F('nariz_vol','Volume'),F('nariz_alt','Altura'),F('nariz_osso','Osso'),F('nariz_curva','Curva'),F('nariz_grego','Raiz reta'),F('ponte_larg','Ponte'),F('meio_larg','Meio'),F('nariz_ponta_larg','Ponta, largura'),F('nariz_ponta_alt','Ponta, altura'),F('base_larg','Base'),F('narina_larg','Narinas'),F('narina_aba','Abas'),F('nariz_base','Septo'),F('nariz_desvio','Desvio')],
 Boca:[F('boca_larg','Largura'),F('boca_alt','Altura'),F('labio_cima_vol','Lábio de cima'),F('labio_baixo_vol','Lábio de baixo'),F('labio_cima','Altura do de cima'),F('labio_baixo','Altura do de baixo'),F('arco','Arco'),F('boca_cantos','Cantos'),F('boca_prof','Projeção'),F('filtro','Sulco'),F('covinha','Covinhas'),F('marca_riso','Marca do riso')],
 Bochecha:[F('boch_vol','Volume'),F('boch_osso','Maçã do rosto'),F('boch_dentro','Cavidade'),F('boch_alt','Altura')],
 Queixo:[F('queixo_larg','Largura'),F('queixo_alt','Altura'),F('queixo_frente','Projeção'),F('queixo_furo','Furinho'),F('mand_ossos','Mandíbula'),F('mand_queda','Ângulo'),F('mand_progn','Mordida')],
 Orelha:[F('orelha_tam','Tamanho'),F('orelha_abre','Abertura'),F('orelha_lobo','Lóbulo'),F('orelha_alt','Altura'),F('orelha_vert','Comprimento')],
 Pescoço:[F('pesc_larg','Largura'),F('pesc_prof','Profundidade'),F('pesc_alt','Comprimento'),F('papada','Papada')]};
const NOME={ponta:'Ponta do nariz',ponte:'Osso do nariz',narina:'Narinas',olho:'Olhos',sobr:'Sobrancelhas',boca:'Boca',queixo:'Queixo',mand:'Mandíbula',boch:'Bochechas',testa:'Testa',orelha:'Orelhas',pesc:'Pescoço'};
const MAO={ponta:['nariz_ponta_larg','nariz_ponta_alt','nariz_vol','Nariz'],ponte:['meio_larg','nariz_osso','nariz_prof','Nariz'],narina:['narina_larg','nariz_alt','nariz_tam','Nariz'],olho:['olho_dist','olho_alt','olho_tam','Olhos'],sobr:['sobr_ang','sobr_alt','sobr_frente','Sobrancelha'],boca:['boca_larg','boca_alt',['labio_cima_vol','labio_baixo_vol'],'Boca'],queixo:['queixo_larg',['queixo_alt',-1],'queixo_frente','Queixo'],mand:['mand_ossos',['mand_queda',-1],'cab_gord','Queixo'],boch:['boch_vol','boch_alt','boch_osso','Bochecha'],testa:['testa_temp','testa_alt','testa_arco','Testa'],orelha:['orelha_abre','orelha_alt','orelha_tam','Orelha'],pesc:['pesc_larg',['papada',-1],'pesc_prof','Pescoço']};
const ABAS={Rosto:null,Pele:[{t:'Tom'},{k:'tom',n:'Tom de pele',p:1,g:TONS},{k:'sub',n:'Fundo: rosado a dourado',p:1},{k:'verm',n:'Corado',p:1},{k:'labio',n:'Cor dos lábios',p:1},{k:'poros',n:'Poros',p:1},{k:'oleo',n:'Brilho',p:1},{k:'ruga',n:'Linhas finas',p:1},{k:'olheira',n:'Olheira',p:1},{k:'sardas',n:'Sardas',p:1},{k:'pintas',n:'Pintas',p:1},{k:'iris',n:'Cor dos olhos',c:IRIS}],
 Cabelo:[{k:'corte',n:'Corte',o:['Raspado','Curto','Crespo','Longo'],r:1},{k:'cab',n:'Cor',c:CAB},{k:'comp',n:'Comprimento',p:1},{k:'vol',n:'Volume',p:1},{k:'onda',n:'Onda',p:1},{k:'linha',n:'Linha da testa',p:1,r:1},{k:'btipo',n:'Barba',o:['Cheia','Cavanhaque','Bigode'],r:1},{k:'barba',n:'Densidade da barba',p:1},{k:'bcomp',n:'Comprimento da barba',p:1}],
 Corpo:[{k:'sexo',n:'Traços: masculino a feminino',p:1,q:1},{k:'idade',n:'Idade',a:18,b:80,q:1},{k:'peso',n:'Peso',a:-1,b:1,q:1},{k:'musc',n:'Músculo',a:-1,b:1,q:1},{k:'af',n:'Origem africana',p:1,q:1},{k:'as',n:'Origem asiática',p:1,q:1},{k:'eu',n:'Origem europeia',p:1,q:1}],
 Roupa:[{k:'roupa',n:'Peça',o:['Camiseta','Regata','Gola alta','Camisa aberta'],q:1},{k:'rcor',n:'Cor',c:PANO}]};
let aba='Rosto',grupo='Nariz',hist=[],fut=[]; const foto=()=>JSON.stringify(S); let ant=foto();
function marca(){const f=foto(); if(f!==ant){hist.push(ant);if(hist.length>80)hist.shift();fut=[];ant=f;guarda();} botoes();} function botoes(){$('#b-des').disabled=!hist.length;$('#b-ref').disabled=!fut.length;}
const ler=c=>c.f?(S.f[c.k]||0):S[c.k];
function pinta(e,c){const a=+e.min,b=+e.max,x=(e.value-a)/(b-a)*100,z=a<0?50:0; if(c.g) e.style.setProperty('--tr','linear-gradient(90deg,'+c.g.join(',')+')'); else e.style.setProperty('--tr',`linear-gradient(90deg,rgba(255,255,255,.17) ${Math.min(x,z)}%,#f5b800 ${Math.min(x,z)}% ${Math.max(x,z)}%,rgba(255,255,255,.17) ${Math.max(x,z)}%)`); const o=e.parentNode.querySelector('output'); if(o) o.textContent=c.k==='idade'?e.value:Math.round(e.value*100);}
function muda(c,x){ if(c.f){if(Math.abs(x)<.005)delete S.f[c.k];else S.f[c.k]=x;sujo=true;} else {S[c.k]=x; if(c.q)sujo=true; atualizaPele(); atualizaPelo(!!c.r);} }
function painel(){ const d=$('#dir'); d.innerHTML=''; $('#abas').innerHTML=Object.keys(ABAS).map(a=>`<button role="tab" aria-selected="${a===aba}" data-a="${a}">${a}</button>`).join('');
  if(aba==='Rosto'){const c=document.createElement('div');c.className='chips';c.innerHTML=Object.keys(GR).map(g=>`<button aria-pressed="${g===grupo}" data-g="${g}">${g}</button>`).join('');d.append(c);}
  for(const c of aba==='Rosto'?GR[grupo]:ABAS[aba]){ if(c.t)continue; const w=document.createElement('div');
    if(c.c||c.o){w.innerHTML=`<div class="rot">${c.n}</div><div class="${c.c?'cores':'chips'}">`+(c.c||c.o).map((x,i)=>c.c?`<button aria-label="${c.n} ${i+1}" aria-pressed="${S[c.k]===i}" data-i="${i}" style="background:${x}"></button>`:`<button aria-pressed="${S[c.k]===i}" data-i="${i}">${x}</button>`).join('')+'</div>'; w.onclick=e=>{const b=e.target.closest('[data-i]');if(!b)return;muda(c,+b.dataset.i);marca();wom();painel();};}
    else {const a=c.a??(c.f&&!c.k.startsWith('f_')?-1:0),b=c.b??1,st=c.k==='idade'?1:.01; w.className='ct'; w.innerHTML=`<label for="i-${c.k}">${c.n}</label><output></output><input id="i-${c.k}" type="range" min="${a}" max="${b}" step="${st}" value="${ler(c)}">`; const i=w.querySelector('input'); pinta(i,c); i.oninput=()=>{muda(c,+i.value);pinta(i,c);}; i.onchange=marca; i.ondblclick=()=>{i.value=c.f?0:DEF[c.k];muda(c,+i.value);pinta(i,c);marca();};}
    d.append(w);} botoes(); }
$('#abas').onclick=e=>{const a=e.target.dataset.a;if(a){aba=a;wom();painel();vista(a);}};
$('#dir').addEventListener('click',e=>{const g=e.target.dataset&&e.target.dataset.g;if(g){grupo=g;wom();painel();vista(g);}});
function volta(de,pa){if(!de.length)return;pa.push(foto());S=JSON.parse(de.pop());ant=foto();tudo();wom();}
function tudo(){sujo=true;atualizaPele();atualizaPelo(true);painel();guarda();}
$('#b-des').onclick=()=>volta(hist,fut);$('#b-ref').onclick=()=>volta(fut,hist);$('#b-zer').onclick=()=>{S=JSON.parse(JSON.stringify(DEF));marca();tudo();};
$('#b-sor').onclick=()=>{const r=Math.random,g=()=>(r()+r()+r()+r()-2)*.42; S.f={};for(const l of Object.values(GR))for(const c of l)if(c.f&&!/desvio|furo|covinha/.test(c.k)){const x=c.k.startsWith('f_')?Math.max(0,g()*1.6-.25):g();if(Math.abs(x)>.04)S.f[c.k]=+x.toFixed(2);}
  const m=[Math.pow(r(),1.2),r()*.6,r()*1.1],sf=m[0]+m[1]+m[2];S.af=+(m[0]/sf).toFixed(2);S.as=+(m[1]/sf).toFixed(2);S.eu=+(m[2]/sf).toFixed(2);S.tom=clamp(.16+S.af*.78+(r()-.5)*.22,0,1);S.sexo=r()<.5?r()*.12:.88+r()*.12;S.idade=Math.round(19+Math.pow(r(),1.7)*58);S.peso=+g().toFixed(2)*.7;S.musc=+g().toFixed(2)*.6;S.cab=r()<.5?0:r()<.6?1:2+Math.floor(r()*3);S.corte=S.sexo>.5?(r()<.55?3:2):(S.af>.45?(r()<.5?2:0):Math.floor(r()*2));S.iris=r()<.75?Math.floor(r()*2):2+Math.floor(r()*5);S.barba=S.sexo>.5?0:r()*.9;S.bcomp=r()*r()*.7;S.btipo=r()<.6?0:1+Math.floor(r()*2);S.sardas=S.tom<.35?r()*.8:0;S.comp=.2+r()*.5;S.onda=r()*.8;S.linha=.5+r()*.4;S.roupa=Math.floor(r()*4);S.rcor=Math.floor(r()*PANO.length);S.verm=.2+r()*.5;S.olheira=r()*.5;marca();tudo();};
{const b=$('#b-ant'),de=()=>{antes=true;sujo=true;},so=()=>{if(antes){antes=false;sujo=true;}};b.onpointerdown=de;addEventListener('pointerup',so);b.onkeydown=e=>{if(e.key===' '||e.key==='Enter')de();};b.onkeyup=so;} let antes=false;
let ac; function wom(){try{ac=ac||new AudioContext();const t=ac.currentTime,o=ac.createOscillator(),g=ac.createGain();o.frequency.setValueAtTime(166,t);o.frequency.exponentialRampToValueAtTime(122,t+.1);g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(.05,t+.02);g.gain.exponentialRampToValueAtTime(.0001,t+.22);o.connect(g);g.connect(ac.destination);o.start(t);o.stop(t+.25);}catch(e){}}

/* ---------- câmera e mão ---------- */
const V={a:-.38,e:.02,d:9.3,y:.06,x:0},A={...V}; const VIS={Rosto:[9.3,.06],Pele:[6.6,0],Cabelo:[9.4,.12],Corpo:[10.5,-.45],Roupa:[10.8,-.75],Olhos:[4.6,.12],Sobrancelha:[4.8,.2],Nariz:[4.8,0],Boca:[4.6,-.24],Queixo:[5.8,-.35],Orelha:[5.4,.05,-1.25],Testa:[6.2,.35],Bochecha:[5.6,-.05],Formato:[9.3,.06],Pescoço:[7,-.6]};
function vista(k){const q=VIS[k];if(!q)return;A.d=q[0];A.y=q[1];if(q[2]!==undefined)A.a=q[2];else if(Math.abs(A.a)>.9)A.a=-.32;}
const ray=new THREE.Raycaster(),mp=new THREE.Vector2(9,9); let reg=-1,puxa=null,olhar=new THREE.Vector2();
function toca(ev){const r=cv.getBoundingClientRect();mp.set((ev.clientX-r.left)/r.width*2-1,-(ev.clientY-r.top)/r.height*2+1);cam.setViewOffset&&0;ray.setFromCamera(mp,cam);const h=ray.intersectObject(corpo,false)[0];if(!h)return -1;const w=new Float32Array(NR);for(const i of [h.face.a,h.face.b,h.face.c])for(let k=0;k<NR;k++)w[k]+=rm[i*NR+k];let b=-1,m=90;for(let k=0;k<NR;k++)if(w[k]>m){m=w[k];b=k;}toca.lado=Math.sign(G.worldToLocal(h.point.clone()).x)||1;return b;}
function acende(k){if(k===reg)return;reg=k;cv.classList.toggle('reg',k>=0);if(k>=0){for(let i=0;i<nS;i++)aHi[i]=sm(60,220,rm[i*NR+k]);gH.needsUpdate=true;} alvoHi=k>=0?1:0; const n=k>=0?NOME[H.reg[k]]:''; $('#dica').innerHTML=n?`<b>${n}</b> · arraste para mudar, role para o tamanho`:'Arraste uma parte do rosto. Arraste o fundo para girar.';} let alvoHi=0;
const soma1=(t,d)=>{const l=Array.isArray(t)?(typeof t[1]==='number'?[[t[0],t[1]]]:t.map(x=>[x,1])):[[t,1]];for(const [k,s] of l){const x=clamp((S.f[k]||0)+d*s,-1,1);if(Math.abs(x)<.004)delete S.f[k];else S.f[k]=x;}sujo=true;};
let mov=null; cv.addEventListener('pointermove',e=>{olhar.set(e.clientX/innerWidth*2-1,-(e.clientY/innerHeight*2-1)); if(puxa){const dx=e.clientX-puxa.x,dy=e.clientY-puxa.y;puxa.x=e.clientX;puxa.y=e.clientY; if(puxa.r<0){A.a-=dx*.0065;A.e=clamp(A.e+dy*.004,-.5,.6);V.a=A.a;V.e=A.e;} else {const m=MAO[H.reg[puxa.r]],z=170*8/V.d;soma1(m[0],dx*puxa.l*Math.sign(Math.cos(V.a))/z);soma1(m[1],-dy/z);sincroniza();}} else mov=e;});
cv.addEventListener('pointerdown',e=>{const r=toca(e);puxa={x:e.clientX,y:e.clientY,r,l:toca.lado};cv.setPointerCapture(e.pointerId);cv.classList.add('pega');if(r>=0){const g=MAO[H.reg[r]][3];if(aba!=='Rosto'||g!==grupo){aba='Rosto';grupo=g;painel();}wom();}});
const solta=()=>{if(puxa){puxa=null;cv.classList.remove('pega');marca();}}; cv.addEventListener('pointerup',solta);cv.addEventListener('pointercancel',solta);cv.addEventListener('pointerleave',()=>{mov=null;if(!puxa)acende(-1);});
let tw=0; cv.addEventListener('wheel',e=>{e.preventDefault();if(reg>=0&&!e.ctrlKey){soma1(MAO[H.reg[reg]][2],-Math.sign(e.deltaY)*.05);sincroniza();clearTimeout(tw);tw=setTimeout(marca,350);}else A.d=clamp(A.d*(1+Math.sign(e.deltaY)*.07),3.2,13);},{passive:false});
function sincroniza(){if(aba!=='Rosto')return;for(const c of GR[grupo]){const i=document.getElementById('i-'+c.k);if(i){i.value=ler(c);pinta(i,c);}}}
function tam(){const w=innerWidth,h=innerHeight;R.setPixelRatio(Math.min(devicePixelRatio,1.75));R.setSize(w,h,false);cam.aspect=w/h;const cel=w<=760;cam.setViewOffset(w,h,cel?0:w*.045,cel?h*.18:0,w,h);cam.updateProjectionMatrix();} addEventListener('resize',tam);

let ult=0,pisca=3; const calmo=matchMedia('(prefers-reduced-motion:reduce)').matches;
function quadro(t){ const dt=Math.min(.05,(t-ult)/1000||0);ult=t;const k=1-Math.exp(-dt*7);for(const q in V)V[q]+=(A[q]-V[q])*k; if(sujo){sujo=false;atualizaForma(antes?{...DEF,sexo:S.sexo,idade:S.idade}:S);} if(mov&&!puxa){acende(toca(mov));mov=null;} uP.uHi.value+=((puxa&&puxa.r>=0?.35:alvoHi)-uP.uHi.value)*k;
  const ry=calmo?0:Math.sin(t*.00055)*.012;G.rotation.set(calmo?0:Math.sin(t*.0009)*.006,ry,0); const gx=clamp(olhar.x*.8+V.a*.55,-.42,.42),gy=clamp(olhar.y*.35,-.22,.22);for(const o of [OE,OD]){o.rotation.y+=((gx)-o.rotation.y)*k*.9;o.rotation.x+=((-gy)-o.rotation.x)*k*.9;}
  cam.position.set(Math.sin(V.a)*Math.cos(V.e)*V.d,Math.sin(V.e)*V.d+V.y,Math.cos(V.a)*Math.cos(V.e)*V.d);cam.lookAt(0,V.y,0);R.render(cena,cam); if(!window.PARADO)requestAnimationFrame(quadro);}
tam();mascaras();atualizaPele();atualizaPelo(true);atualizaForma();painel();acende(0);acende(-1);
window.PJ={get S(){return S;},set(o){const f=o.f;S={...S,...o,f:f||S.f};tudo();},vista,A,V,quadro,cabelo,barba,R,toca,mede(){const a=performance.now();for(let i=0;i<20;i++)atualizaForma();return (performance.now()-a)/20;}};
requestAnimationFrame(t=>{quadro(t);$('#carga').classList.add('fim');});
