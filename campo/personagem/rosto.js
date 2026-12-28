// Criação de personagem: malha e formas do MakeHuman (CC0); pele, olhos, cabelo, barba e roupa calculados aqui.
import * as THREE from 'three';
const $=s=>document.querySelector(s), H=window.ROSTO, B=Uint8Array.from(atob(window.ROSTO_BIN),c=>c.charCodeAt(0)).buffer; window.ROSTO_BIN=null;
const v=(T,a)=>new T(B,a[0],a[1]), clamp=(x,a,b)=>Math.min(b,Math.max(a,x)), mix=(a,b,t)=>a+(b-a)*t, sm=(a,b,x)=>{x=clamp((x-a)/(b-a),0,1);return x*x*(3-2*x);};
const base=v(Float32Array,H.base),tri=v(Uint16Array,H.tri),ptr=v(Uint32Array,H.ptr),ci=v(Uint16Array,H.ci),cw=v(Float32Array,H.cw),ao=v(Uint8Array,H.ao),lab=v(Uint8Array,H.lab),rm=v(Uint8Array,H.rm);
const nV=H.nV,nS=H.nS,NR=H.reg.length, esp=e=>e&&{s:e[0],i:v(Uint16Array,e[1]),d:v(Int16Array,e[2])};
const ALVO={},MAC={}; for(const [k,a,b] of H.alvos) ALVO[k]=[esp(a),esp(b)]; for(const [k,e] of H.macro) MAC[k]=esp(e);

/* ---------- estado ---------- */
const TONS=['#f3dacb','#e6c1a8','#cf9f80','#ac7859','#82533a','#573627','#38231a'];
const DEF={ruga:.4,sexo:0,idade:34,peso:-.12,musc:.25,af:.36,as:.10,eu:.54,f:{cab_gord:-.35,boch_osso:.35,boch_vol:-.30,mand_ossos:.40,queixo_frente:.15,queixo_alt:.12,sobr_frente:.35,sobr_alt:-.18,olho_fundo:-.35,olho_abre:-.10,labio_cima_vol:-.25,labio_baixo_vol:-.20,boca_larg:.12,nariz_osso:.22,nariz_ponta_larg:-.18,testa_incl:.12,pesc_larg:.18},tom:.44,sub:.5,verm:.5,man:.45,sardas:0,sarea:.35,stam:.35,poros:.6,oleo:.42,olheira:.3,pintas:.12,labio:.3,vit:0,acne:0,sol:.1,
  lt:.18,lg:.12,lo:.18,lb:.2,ln:.25,lm:.1,lp:.15,lab:.15,cic:0,cicf:.7,asm:.45,
  iris:1,isat:.5,pup:.45,escl:.25,cilio:.5,corte:3,comp:.85,lados:.35,vol:.6,onda:.35,frizz:.25,mecha:.35,franja:.3,risca:.35,linha:.62,entr:.1,calv:.45,cab:1,ponta:0,pcor:4,gris:.0,sobr:.55,sesp:.5,sarc:.5,scor:.5,barba:.62,bcomp:.10,btipo:0,bgris:0,
  bat:0,batc:0,blush:0,sombra:0,somc:0,delin:0,oculos:0,brinco:0,corrente:0,roupa:0,rcor:1,rest:0,expr:0};
let S=JSON.parse(JSON.stringify(DEF));
// tudo que a idade mexe sai daqui: 0 a 1 em cada frente
let EF=0,CV=0; const IDD=st=>{const a=st.idade,h=1-st.sexo; return {jovem:1-sm(18,29,a),meia:sm(30,52,a),velho:sm(48,80,a),id:sm(34,80,a),entr:clamp(st.entr+h*(st.calv??.45)*1.15*sm(26,66,a),0,1.15),calv:clamp(h*((st.calv??.45)*1.6-.35)*sm(34,72,a)+(1-h)*.12*sm(60,80,a),0,1),ralo:sm(42,82,a)*mix(.42,.30,st.sexo),gris:clamp(Math.pow(sm(33,76,a),1.25)*.98,0,1)};}; try{const g=JSON.parse(localStorage.getItem('ch-rosto3')||'null'); if(g&&g.f) S=Object.assign(S,g);}catch(e){}
const BATOM=['#7d1420','#b3203a','#c4566a','#8a3b32','#5a1220','#d06a4a','#2a1016'],SOMB=['#5a3a2a','#2a2326','#7a4a6a','#345a7a','#8a6a2a','#3a6a4a'],
 CAB=['#0a0807','#17100b','#2a1a10','#442a18','#6b4426','#94652f','#c29a5b','#dcc08a','#7a2f14','#5a1410','#b8b5b0','#2a4a8c','#2f7a5c','#a83a7a'], IRIS=['#2a170d','#4a2a14','#7a5426','#6b6a34','#3f6244','#4a6f8f','#8296a3'], PANO=['#f1efe9','#15181c','#5b6168','#7d1f1c','#1f3a5f','#2f4a35','#c99a1a'];

/* ---------- forma: soma os alvos e subdivide ---------- */
const ASM=[['as_brown-1',.7],['as_cheek-1',-.6],['as_ear-1',.7],['as_eye-1',.6],['as_eye-5',-.6],['as_jaw-1',.8],['as_jaw-3',-.5],['as_mouth-1',.7],['as_mouth-2',-.5],['as_nose-1',.8],['as_nose-3',-.4],['as_temple-1',.6],['as_top-1',.5]],EX={p:0,s:0,b:0,a:0};
const aS=new Float32Array(nS);const cur=new Float32Array(nV*3),P=new Float32Array(nS*3),N=new Float32Array(nS*3),REST=new Float32Array(nS*3);
function soma(e,w){ if(!e||!w)return; const s=e.s*w,I=e.i,D=e.d; for(let k=0,j=0;k<I.length;k++,j+=3){const q=I[k]*3;cur[q]+=D[j]*s;cur[q+1]+=D[j+1]*s;cur[q+2]+=D[j+2]*s;} }
function forma(st){ cur.set(base); const fe=st.sexo,ve=clamp((st.idade-25)/60,0,1),t=st.af+st.as+st.eu||1;
  for(const [sx,ws] of [['male',1-fe],['female',fe]]) for(const [a,wa] of [['young',1-ve],['old',ve]]){const w=ws*wa; if(w<1e-4)continue;
    soma(MAC[`african-${sx}-${a}`],w*st.af/t);soma(MAC[`asian-${sx}-${a}`],w*st.as/t);soma(MAC[`caucasian-${sx}-${a}`],w*st.eu/t);
    const u=`u-${sx}-${a}-`; soma(MAC[u+'average-average'],w*(1-Math.abs(st.peso)-Math.abs(st.musc))); soma(MAC[u+(st.peso<0?'average-min':'average-max')],w*Math.abs(st.peso)); soma(MAC[u+(st.musc<0?'min-average':'max-average')],w*Math.abs(st.musc));}
  const am=st.asm||0; if(am) for(const [k,q] of ASM) soma(ALVO[k]&&ALVO[k][q<0?0:1],Math.abs(q)*am);
  {const I=IDD(st),q=(k,x)=>{if(Math.abs(x)>.004)soma(ALVO[k]&&ALVO[k][x<0?0:1],Math.abs(x));}; q('cab_velho',I.velho*.35-I.jovem*.18);q('nariz_tam',I.velho*.16);q('nariz_ponta_alt',-I.velho*.22);q('orelha_tam',I.velho*.32-I.jovem*.06);q('orelha_lobo',I.velho*.5);q('labio_cima_vol',-I.velho*.42+I.jovem*.12);q('labio_baixo_vol',-I.velho*.30+I.jovem*.10);q('boca_cantos',-I.velho*.22);q('olho_fundo',-I.velho*.20);q('olho_abre',-I.velho*.16);q('papada',I.meia*.12+I.velho*.30);q('boch_vol',I.jovem*.14-I.velho*.22);q('testa_temp',-I.velho*.22);q('cab_gord',I.jovem*.10);} soma(ALVO.marca_riso[1],clamp((st.ln||0)*.55*sm(17,36,st.idade)+sm(38,72,st.idade)*.55,0,1)); soma(ALVO.olho_bolsa[1],(st.lb||0)*.7*sm(17,36,st.idade)+sm(44,78,st.idade)*.55); if(EX.p) soma(ALVO.x_pisca[1],EX.p); if(EX.s) soma(ALVO.x_sorri[EX.s<0?0:1],Math.abs(EX.s)); if(EX.b) soma(ALVO.x_sobr[EX.b<0?0:1],Math.abs(EX.b)); if(EX.a) soma(ALVO.x_aperta[1],EX.a);
  soma(ALVO.x_pisca[0],.38*(1-EX.p));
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
const REF={olhoY:E0.y,olhoX:E0.x,topo,nzY,boY,queixo,rO}; {let bx=0,ax=0;for(let i=0;i<nS;i++){const x=REST[i*3];if(lab[i]>140)bx=Math.max(bx,x);if(rm[i*NR+H.reg.indexOf('narina')]>190&&x<.3)ax=Math.max(ax,x);}REF.bocaX=bx;REF.asaX=ax;} window.REF=REF;

/* ---------- máscaras por vértice ---------- */
const ORE=new Float32Array(nS);for(let i=0;i<nS;i++){const x=Math.abs(REST[i*3]),dy=REST[i*3+1]-(E0.y-.27),z=REST[i*3+2]-.44+dy*.10;ORE[i]=x>.54?Math.max(sm(.735,.765,x)*(Math.abs(dy)<.5&&Math.abs(z)<.34?1:0),sm(1.12,.88,Math.hypot(dy/.40,z/.22))):0;}
const RI=Object.fromEntries(H.reg.map((r,i)=>[r,i])), aM=new Float32Array(nS*4),aZ=new Float32Array(nS*4),aHi=new Float32Array(nS);
function linhaCab(x,z,rec){ x=Math.abs(x); const f=REF.olhoY+.74-rec*.05+(1-S.linha)*-.02; const entrada=EF*(.06+.34*Math.exp(-(((x-.36)/.14)**2))+.10*EF);
  const temp=mix(f+entrada,REF.olhoY+.16,sm(.40,.67,x)); const cost=REF.olhoY-.08,nuca=REF.boY+.02; let y=mix(temp,cost+.10,sm(1.10,.92,z)); y=mix(y,cost-.22,sm(.94,.80,z)*sm(.46,.58,z)); return mix(y,nuca,sm(.40,.02,z))+(.62-S.linha)*.28*sm(.5,.9,z); }
function mascaras(){ for(let i=0;i<nS;i++){const x=REST[i*3],y=REST[i*3+1],z=REST[i*3+2],ax=Math.abs(x),L=lab[i]/255,ore=sm(.05,.35,ORE[i]);
  const dh=y-linhaCab(x,z,0)+Math.sin(x*61+z*47)*.010+Math.sin(x*23-z*31+1)*.012, cor=Math.exp(-((x/.40)**2+((z-.12)/.42)**2+((y-REF.topo)/.40)**2)), cab=sm(-.03,.07,dh)*(1-ore)*(1-.88*clamp(CV*cor*1.25,0,1));
  const cima=mix(REF.boY+.19,REF.olhoY-.30,sm(.30,.62,ax)); let bar=sm(.09,-.10,y-cima+Math.sin(x*83+y*57)*.014)*sm(REF.queixo-.42,REF.queixo-.22,y)*sm(.30,.50,z)*(1-ore); bar*=(1-sm(.10,.32,L)*.98)*(1-sm(.03,0,Math.abs(y-(REF.boY+.19)))*sm(.07,0,ax)*.5);
  const big=sm(.05,0,y-(REF.boY+.2))*sm(-.03,.04,y-REF.boY+.01)*sm(REF.bocaX+.09,REF.bocaX+.02,ax), cav=sm(.27,.20,ax)*sm(.03,-.03,y-(REF.boY+.2)), cos=sm(.50,.60,ax)*sm(REF.boY-.10,REF.boY+.04,y), mos=sm(.07,.03,ax)*sm(REF.boY-.06,REF.boY-.09,y), que=sm(.20,.13,ax)*sm(REF.boY-.13,REF.boY-.20,y);
  const t=S.btipo; bar*= t===0?1: t===1?Math.max(cav,big): t===2?big: t===3?cos: t===4?Math.max(cos,sm(REF.boY-.05,REF.boY-.12,y)): t===5?Math.max(que,mos,big*.0): Math.max(que,mos,big);
  const somb=S.corte===0?0:Math.exp(-((Math.min(0,dh)/.075)**2))*(dh<0?1:0)*.42*(1-ore);
  aM[i*4]=L;aM[i*4+1]=ao[i]/255*(1-somb);aM[i*4+2]=bar;aM[i*4+3]=cab;
  const nar=Math.max(rm[i*NR+RI.ponta],rm[i*NR+RI.narina])/255, boc=Math.exp(-(((ax-.40)/.17)**2+((y-(REF.olhoY-.36))/.16)**2))*sm(.7,.95,z), cx=ax-REF.olhoX;
  aZ[i*4]=clamp(nar*.85+boc*.9+ORE[i]*.8+Math.exp(-((ax/.13)**2+((y-REF.queixo-.05)/.1)**2))*.45*sm(.8,1,z),0,1);
  aZ[i*4+1]=Math.exp(-(((cx+.02)/.17)**2+((y-(REF.olhoY-.13))/.055)**2))*sm(.9,1.05,z);
  aZ[i*4+2]=clamp(Math.exp(-((ax/.42)**2+((y-(REF.olhoY-.22))/.2)**2)),0,1)*sm(.8,1,z);
  aZ[i*4+3]=clamp(Math.exp(-((ax/.30)**2+((y-(REF.olhoY+.45))/.22)**2))+nar+Math.exp(-((ax/.1)**2+((y-REF.queixo)/.12)**2)),0,1);} }
mascaras();

/* ---------- cena ---------- */
const cv=$('#c'),R=new THREE.WebGLRenderer({canvas:cv,antialias:true,alpha:true,powerPreference:'high-performance'}); R.outputColorSpace=THREE.SRGBColorSpace; R.toneMapping=THREE.AgXToneMapping; R.toneMappingExposure=1.16; cv.style.filter='contrast(1.10) saturate(1.09)'; R.shadowMap.enabled=true; R.shadowMap.type=THREE.VSMShadowMap;
const cena=new THREE.Scene(),cam=new THREE.PerspectiveCamera(21,1,.5,60),G=new THREE.Group(); cena.add(G); G.position.set(0,-REF.olhoY+.18,-.45);
{ // estúdio: caixas de luz viram o reflexo do ambiente
  const e=new THREE.Scene(); e.background=new THREE.Color(.035,.042,.052); const cx=(c,i,w,h,x,y,z)=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshBasicMaterial({color:new THREE.Color(c).multiplyScalar(i),side:THREE.DoubleSide}));m.position.set(x,y,z);m.lookAt(0,0,0);e.add(m);};
  cx('#fff4e6',8,3.0,3.6,-4.4,2.8,3.2);cx('#c4d6f2',1.3,2,4,5,1,2.4);cx('#ffd2a0',2.6,1.6,3,4.4,1.5,-4);cx('#7fb0ff',3,1.6,3.4,-4.6,1.4,-3.6);cx('#ffffff',.9,6,2,0,6,0);cx('#3a2c22',.8,8,8,0,-5,0);
  const pm=new THREE.PMREMGenerator(R); cena.environment=pm.fromScene(e,.03).texture; }
const chave=new THREE.DirectionalLight('#fff3e4',3.5); chave.position.set(-3.6,3.0,3.3); chave.castShadow=true; chave.shadow.mapSize.set(1024,1024); Object.assign(chave.shadow.camera,{left:-1.7,right:1.7,top:1.7,bottom:-1.9,near:1,far:12}); chave.shadow.radius=7; chave.shadow.blurSamples=18; chave.shadow.bias=-.0004; chave.shadow.normalBias=.03; cena.add(chave,chave.target);
const contra=new THREE.DirectionalLight('#ffd9b0',2.1); contra.position.set(3.8,2.2,-3.0); const frio=new THREE.DirectionalLight('#8db8ff',1.3); frio.intensity=1.0;frio.position.set(-3.8,1.4,-3); const ench=new THREE.DirectionalLight('#cfdcf0',.22); ench.position.set(3.4,.2,3.6); cena.add(contra,frio,ench);

const RUIDO=`
float h13(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
vec3 h33(vec3 p){p=fract(p*vec3(.1031,.1030,.0973));p+=dot(p,p.yxz+33.33);return fract((p.xxy+p.yxx)*p.zyx);}
float vn(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h13(i),h13(i+vec3(1,0,0)),f.x),mix(h13(i+vec3(0,1,0)),h13(i+vec3(1,1,0)),f.x),f.y),mix(mix(h13(i+vec3(0,0,1)),h13(i+vec3(1,0,1)),f.x),mix(h13(i+vec3(0,1,1)),h13(i+vec3(1,1,1)),f.x),f.y),f.z);}
float fb(vec3 p){return vn(p)*.5+vn(p*2.03+7.1)*.25+vn(p*4.1+3.3)*.125+.06;}
vec2 cel(vec3 p){vec3 b=floor(p-.5);float d=9.,id=0.;for(int x=0;x<2;x++)for(int y=0;y<2;y++)for(int z=0;z<2;z++){vec3 g=b+vec3(x,y,z);vec3 q=g+h33(g)*.9-p;float l=dot(q,q);if(l<d){d=l;id=h13(g+5.);}}return vec2(sqrt(d),id);}`;
const AZU=(()=>{ const fs=`varying vec2 u;uniform float uT;
 vec2 hs(vec2 c,float n){c=mod(c,n);vec3 p=fract(vec3(c.xyx)*vec3(.1031,.1030,.0973)+uT*.137);p+=dot(p,p.yzx+33.33);return fract((p.xx+p.yz)*p.zy);}
 vec3 wo(vec2 x,float n){vec2 i=floor(x),f=x-i;float a=9.,b=9.,id=0.;for(int k=-1;k<2;k++)for(int l=-1;l<2;l++){vec2 g=vec2(k,l),h=hs(i+g,n);float d=length(g+h*.92-f);if(d<a){b=a;a=d;id=fract(h.x*7.7+h.y*3.1);}else if(d<b)b=d;}return vec3(a,b,id);}
 float no(vec2 x,float n){vec2 i=floor(x),f=x-i;f=f*f*(3.-2.*f);return mix(mix(hs(i,n).x,hs(i+vec2(1,0),n).x,f.x),mix(hs(i+vec2(0,1),n).x,hs(i+vec2(1,1),n).x,f.x),f.y);}
 float po(vec2 x){vec3 c=wo(x*30.,30.);float r=.17+.17*c.z;return smoothstep(r,r*.25,c.x+(no(x*120.,120.)-.5)*.10)*step(.22,c.z);}
 float al(vec2 x){ vec2 w=(vec2(no(x*9.,9.),no(x*9.+4.,9.))-.5)*.05+(vec2(no(x*40.,40.),no(x*40.+9.,40.))-.5)*.010; vec2 y=x+w; vec3 a,b;
  if(uT<.5){a=wo(y*46.,46.);b=wo(y*104.,104.);return smoothstep(0.,.26,a.y-a.x)*.46+smoothstep(0.,.34,b.y-b.x)*.20+(no(x*15.,15.)-.5)*.35-po(x)*1.05;}
  a=wo(y*vec2(30.,54.),0.+270.);b=wo(y*vec2(74.,118.),4366.);a=wo(y*vec2(32.,56.),224.);return smoothstep(0.,.24,a.y-a.x)*.62+smoothstep(0.,.34,b.y-b.x)*.30+(no(x*22.,22.)-.5)*.30; }
 void main(){float e=1./1024.,h=al(u);vec2 g=vec2(al(u+vec2(e,0.))-h,al(u+vec2(0.,e))-h)*3.4;gl_FragColor=vec4(clamp(g*.5+.5,0.,1.),clamp(h*.6+.35,0.,1.),uT<.5?po(u):0.);}`;
 const m=new THREE.ShaderMaterial({vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:fs,uniforms:{uT:{value:0}},depthTest:false,depthWrite:false}),s=new THREE.Scene();const me=new THREE.Mesh(new THREE.PlaneGeometry(2,2),m);me.frustumCulled=false;s.add(me);const c=new THREE.Camera(),tm=R.toneMapping;R.toneMapping=THREE.NoToneMapping;
 const o=[0,1].map(t=>{const r=new THREE.WebGLRenderTarget(1024,1024,{wrapS:THREE.RepeatWrapping,wrapT:THREE.RepeatWrapping,generateMipmaps:true,minFilter:THREE.LinearMipmapLinearFilter,magFilter:THREE.LinearFilter,anisotropy:8,depthBuffer:false});m.uniforms.uT.value=t;R.setRenderTarget(r);R.render(s,c);return r.texture;});R.setRenderTarget(null);R.toneMapping=tm;return o;})();
const QS=['verm', 'man', 'sardas', 'sarea', 'stam', 'poros', 'oleo', 'olheira', 'pintas', 'vit', 'acne', 'sol', 'lt', 'lg', 'lo', 'lb', 'ln', 'lm', 'lp', 'lab', 'cic', 'cicf', 'barba', 'raspa', 'bat', 'blush', 'sombra', 'delin', 'hi', 'grao', 'sobd'];
const uP={uPele:{value:new THREE.Color()},uLabio:{value:new THREE.Color()},uPelo:{value:new THREE.Color()},uBat:{value:new THREE.Color()},uSom:{value:new THREE.Color()},tPor:{value:AZU[0]},tSul:{value:AZU[1]},q:{value:new Float32Array(QS.length)},uRf:{value:new THREE.Vector4()},uRg:{value:new THREE.Vector4()}}; const Qs=(n,x)=>{uP.q.value[QS.indexOf(n)]=x;};
uP.uRf.value.set(REF.olhoX,REF.olhoY,REF.boY,REF.queixo);uP.uRg.value.set(REF.nzY,REF.bocaX,REF.asaX,0);
const pele=new THREE.MeshPhysicalMaterial({roughness:.5,envMapIntensity:.8,specularIntensity:.62,clearcoat:.16,clearcoatRoughness:.30,sheen:.12,sheenRoughness:.4,sheenColor:new THREE.Color('#ffd9c4')});
pele.onBeforeCompile=s=>{Object.assign(s.uniforms,uP);
  s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nattribute vec3 rest,nrest;attribute vec4 aM,aZ;attribute float aHi,aS;varying float vSb;varying vec3 vR,vN0;varying vec4 vM,vZ;varying float vHi;').replace('#include <begin_vertex>','#include <begin_vertex>\nvR=rest;vN0=nrest;vSb=aS;vM=aM;vZ=aZ;vHi=aHi;');
  s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nuniform vec3 uPele,uLabio,uPelo,uBat,uSom;uniform vec4 uRf,uRg;uniform mat3 normalMatrix;uniform sampler2D tPor,tSul;varying float vSb;varying vec3 vR,vN0;varying vec4 vM,vZ;varying float vHi;float gLab,gFol,gH,gBat,gCic,gAlt,gPor,gOre;vec3 gGr;'+`uniform float q[31];
#define q_sobd q[30]
#define q_verm q[0]
#define q_man q[1]
#define q_sardas q[2]
#define q_sarea q[3]
#define q_stam q[4]
#define q_poros q[5]
#define q_oleo q[6]
#define q_olheira q[7]
#define q_pintas q[8]
#define q_vit q[9]
#define q_acne q[10]
#define q_sol q[11]
#define q_lt q[12]
#define q_lg q[13]
#define q_lo q[14]
#define q_lb q[15]
#define q_ln q[16]
#define q_lm q[17]
#define q_lp q[18]
#define q_lab q[19]
#define q_cic q[20]
#define q_cicf q[21]
#define q_barba q[22]
#define q_raspa q[23]
#define q_bat q[24]
#define q_blush q[25]
#define q_sombra q[26]
#define q_delin q[27]
#define q_hi q[28]
#define q_grao q[29]
  #define OX uRf.x
  #define OY uRf.y
  #define BY uRf.z
  #define QY uRf.w
  #define NY uRg.x
  #define BX uRg.y
  #define AX uRg.z
  `+RUIDO+`
  float su(float d,float s){return exp(-d*d/(s*s));}
  float seg(vec2 p,vec2 a,vec2 b,out float t){vec2 k=b-a;t=clamp(dot(p-a,k)/dot(k,k),0.,1.);return length(p-a-k*t);}
  // linhas do rosto, cada uma no lugar em que a pele dobra de verdade. Devolve a fundura
  float linhas(vec3 p){ float fr=smoothstep(.55,.85,p.z),h=0.; vec2 w=vec2(vn(p*5.),vn(p*5.+9.))-.5,w2=vec2(vn(p*17.),vn(p*17.+4.))-.5; float x=p.x+w.x*.03+w2.x*.008,y=p.y+w.y*.036+w2.y*.009,ax=abs(x);
   if(fr>.01){
    if(q_lt>.01&&y>OY+.3) for(int i=0;i<4;i++){float f=float(i),L=OY+.375+f*.083+.016*cos(x*5.5+f*1.3)-.12*ax*ax;h+=q_lt*su(y-L,.0095-.0012*f)*smoothstep(.50,.26,ax+.05*f)*(.35+1.1*vn(vec3(x*4.+f*7.,f*3.,2.)));}
    if(q_lg>.01) h+=q_lg*1.1*su(ax-.050-.16*max(0.,y-OY-.27),.0085)*smoothstep(OY+.12,OY+.18,y)*smoothstep(OY+.37,OY+.26,y);
    vec2 d=vec2(ax-OX-.155,y-OY+.012);float ra=length(d),an=atan(d.y,d.x);
    if(q_lo>.01&&d.x>-.02){float k=(an+.12)/.27+w.x*.8;h+=q_lo*.95*su(abs(fract(k+.5)-.5)*.27*ra,.0052)*smoothstep(.030,.075,ra)*smoothstep(.27,.13,ra+w.y*.08)*smoothstep(1.15,.75,abs(an+.05));}
    if(q_lb>.01){vec2 e=vec2(ax-OX+.012,(y-OY)*1.22);float re=length(e),so=smoothstep(-.05,-.10,y-OY)*smoothstep(.24,.10,abs(e.x));h+=q_lb*(su(re-.188,.0075)*.75+su(re-.232,.0085)*.8+su(re-.160,.005)*.4)*so;}
    {float y0=NY+.045,y1=BY-.045,t=(y0-y)/(y0-y1),X=AX+.018+(BX+.060-AX)*pow(clamp(t,0.,1.),.72);if(q_ln>.01)h+=q_ln*1.35*su(ax-X,.0135)*smoothstep(-.08,.12,t)*smoothstep(1.12,.72,t);}
    if(q_lm>.01){float t=(BY-.035-y)/.19;h+=q_lm*su(ax-BX-.018-.018*t,.0085)*smoothstep(-.05,.12,t)*smoothstep(1.05,.45,t);h+=q_lm*.8*su(y-(BY-.150)-.35*ax*ax,.010)*smoothstep(.17,.07,ax);}
    if(q_lab>.01){float b=smoothstep(BY+.040,BY+.065,y)*smoothstep(BY+.165,BY+.09,y)+smoothstep(BY-.075,BY-.1,y)*smoothstep(BY-.16,BY-.115,y);h+=q_lab*.7*b*su((fract(ax*21.+w2.x*.6)-.5)/21.,.0042)*smoothstep(BX+.02,BX-.06,ax)*(.3+vn(vec3(x*21.,1.,3.)));}
   }
   if(q_lp>.01&&y<QY-.2){for(int i=0;i<3;i++){float f=float(i);h+=q_lp*su(y-(QY-.40-f*.165)-.10*ax*ax+w.x*.05,.011)*(.5+.8*vn(vec3(x*3.,f,1.)));}}
   return h; }
  vec3 tresP(sampler2D tx,vec3 p,vec3 w,float s,inout float al,inout float po,float k){ vec4 a=texture2D(tx,p.zy*s),b=texture2D(tx,p.xz*s+.37),c=texture2D(tx,p.xy*s+.71); al+=k*(dot(w,vec3(a.b,b.b,c.b))-.6); po+=k*dot(w,vec3(a.a,b.a,c.a)); return k*2.*(w.x*vec3(0.,a.g-.5,a.r-.5)+w.y*vec3(b.r-.5,0.,b.g-.5)+w.z*vec3(c.r-.5,c.g-.5,0.)); }
  float poro(vec3 p0,float lb,float po,float fino){ vec3 p=mat3(.36,.48,-.8,-.8,.6,.0,.48,.64,.6)*p0; float h=-smoothstep(.40,.05,cel(p*mix(54.,42.,vZ.w)).x)*.55*po*(.45+.9*vZ.w); h+=(vn(p*105.)-.5)*.30; h+=(fb(p*26.)-.5)*.22*(1.-lb);
    h-=lb*pow(1.-abs(2.*vn(vec3(p0.x*52.,p0.y*7.,p0.z*9.))-1.),3.)*1.2; h-=(1.-lb)*fino*pow(1.-abs(2.*vn(p*vec3(21.,21.,21.))-1.),6.)*.75; return h; }`)
  .replace('#include <map_fragment>',`
   float lb=smoothstep(.24,.5,vM.x+(vn(vR*30.)-.5)*.10); gLab=lb; vec3 p=vR; float ax=abs(p.x),fr=smoothstep(.6,.9,p.z);
   float m1=fb(p*3.2),m2=vn(p*12.),m3=vn(p*29.),m4=fb(p*7.+5.); vec3 c=uPele;
   // zonas de cor: testa mais dourada, meio do rosto corado, baixo do rosto mais frio
   c*=mix(vec3(1.),vec3(1.045,1.0,.88),smoothstep(OY+.25,OY+.55,p.y)*fr*.55); c*=mix(vec3(1.),vec3(.955,.985,1.03),smoothstep(BY+.12,QY-.05,p.y)*fr*.6);
   c*=mix(vec3(1.),vec3(1.07,.83,.79),clamp((vZ.x*.9+(m1-.46)*.8)*q_verm,0.,1.)); c*=1.+((m2-.5)*.13+(m3-.5)*.09)*q_man; c*=mix(vec3(1.),vec3(1.05,.88,.83),(smoothstep(.40,.62,m4)-.35)*.85*q_man); c*=1.+(fb(p*17.)-.47)*.22*q_man;
   {float ve=pow(1.-abs(2.*vn(p*vec3(23.,31.,23.)+vn(p*9.)*2.)-1.),16.); c=mix(c,c*vec3(1.05,.55,.50),ve*vZ.x*q_verm*q_man*.55);}
   c*=mix(vec3(1.),vec3(.70,.60,.68),clamp(vZ.y*q_olheira*1.25,0.,1.));
   float cor2=dot(uPele,vec3(.33)); vec3 mel=mix(vec3(.60,.40,.29),vec3(.52,.42,.38),smoothstep(.35,.06,cor2));
   if(q_sardas>.01){ float ar=mix(vZ.z,max(vZ.z,fr*.8+.2),q_sarea),es=mix(1.35,.72,q_stam),f=0.; for(int k=0;k<3;k++){float g=(k==0?15.:k==1?26.:41.)*es;vec2 s1=cel(p*g+float(k)*7.3);float R=.20+.20*fract(s1.y*17.);f=max(f,smoothstep(R,R*.35,s1.x+(vn(p*g*3.1)-.5)*.22)*step(1.-q_sardas*(k==0?.42:.72),s1.y)*(k==0?.85:k==1?.75:.5));} c=mix(c,c*mel,f*smoothstep(.10,.55,ar+q_sardas*.12)*.92); }
   if(q_sol>.01){ vec2 s1=cel(p*5.2+3.);float f=smoothstep(.30,.10,s1.x+(vn(p*21.)-.5)*.26)*step(1.-q_sol*.7,s1.y)*(.3+.7*fr); c=mix(c,c*vec3(.70,.55,.44),f*.62); c*=1.-(smoothstep(.50,.72,fb(p*4.7+1.))*.16)*q_sol; }
   if(q_acne>.01){ float zo=clamp(vZ.x*.6+vZ.w*.7+smoothstep(.2,.45,ax)*fr*.6,0.,1.)*(1.-lb)*fr; vec2 s1=cel(p*10.5+6.);float at=step(1.-q_acne*.55*zo,s1.y);float r1=smoothstep(.34,.06,s1.x)*at; c=mix(c,c*vec3(1.12,.52,.47),r1*.75); c=mix(c,vec3(.86,.74,.56)*max(.25,cor2*1.6),smoothstep(.075,.03,s1.x)*at*step(.6,fract(s1.y*31.))*.55); vec2 s2=cel(p*14.+1.); c=mix(c,c*vec3(.78,.60,.57),smoothstep(.30,.12,s2.x)*step(1.-q_acne*.6*zo,s2.y)*.6); }
   { vec2 m=cel(p*3.3+2.);float rr=.030+.035*fract(m.y*23.);float f=smoothstep(rr+.012,rr-.008,m.x+(vn(p*50.)-.5)*.012)*step(1.-q_pintas*.72,m.y); c=mix(c,c*vec3(.30,.20,.17),f*.88); vec2 n=cel(p*6.7+8.);c=mix(c,c*vec3(.42,.30,.25),smoothstep(.055,.03,n.x)*step(1.-q_pintas*.5,n.y)*.8); }
   if(q_vit>.01){ vec3 ps=vec3(ax,p.yz); float cen=exp(-(pow((ax-OX)/.26,2.)+pow((p.y-OY)/.2,2.)))*.30+exp(-(pow(ax/.30,2.)+pow((p.y-BY)/.2,2.)))*.30; float f=fb(ps*2.4+vec3(0.,0.,p.x*.35))+cen+(vn(p*22.)-.5)*.07; f=smoothstep(.80-q_vit*.52,.83-q_vit*.52,f); c=mix(c,mix(vec3(.80,.58,.47),c,.10)*(1.+(m2-.5)*.08),f); }
   vec3 cl=uLabio*(1.+(vn(vec3(p.x*46.,p.y*9.,p.z*9.))-.5)*.30)*(1.-.18*smoothstep(.3,.9,vn(p*8.))); c=mix(c,cl,lb*.84);
   { float de=length(vec2((ax-OX)/.20,(p.y-OY-.015)/.125)); float an=smoothstep(1.75,1.0,de)*smoothstep(.55,.95,de)*fr; c=mix(c,c*vec3(.93,.74,.71),an*.62); float be=smoothstep(.10,.24,vM.x)*(1.-lb); c=mix(c,c*vec3(1.10,1.05,1.02),be*.45*fr); c=mix(c,c*vec3(.72,.58,.58),lb*smoothstep(.030,.0,abs(p.y-BY+.004+.02*ax))*.8); c*=mix(vec3(1.),vec3(.90,.95,1.02),smoothstep(.10,.8,vM.z)*q_barba*.75); }\n   // maquiagem
   if(q_blush>.01) c=mix(c,c*vec3(1.12,.62,.62),q_blush*.75*exp(-(pow((ax-.44)/.16,2.)+pow((p.y-(OY-.27)-.35*(ax-.44))/.10,2.)))*fr);
   if(q_sombra>.01){float so=exp(-(pow((ax-OX-.03)/.20,2.)+pow((p.y-OY-.115)/.075,2.)))*fr*smoothstep(OY-.03,OY+.03,p.y); c=mix(c,uSom*(.7+.6*m3),so*q_sombra*.8);}
   if(q_delin>.01){float t=(ax-OX)/.16;float L=OY+.052*sqrt(max(0.,1.-t*t))+.02+max(0.,t-.8)*.17;c=mix(c,vec3(.012),q_delin*su(p.y-L,.010+.006*smoothstep(-.5,1.,t))*smoothstep(-1.02,-.75,t)*smoothstep(1.55,1.35,t)*fr);}
   gBat=0.; if(q_bat>.01){gBat=lb*q_bat;c=mix(c,uBat*(.86+.28*vn(vec3(p.x*46.,p.y*9.,p.z*9.))),lb*q_bat*.92);}
   { float sb=smoothstep(.10,.95,vSb+(vn(p*vec3(34.,60.,30.))-.5)*.35*vSb); c=mix(c,mix(c*.62,uPelo*.7+.01,.42),sb*.62*q_sobd); }
   // fio raspado e raiz do cabelo
   { vec2 s1=cel(p*64.+4.);float fol=smoothstep(.36,.10,s1.x);float bz=vM.z*q_barba;float som=smoothstep(.05,.9,bz+(vn(p*9.)-.5)*.35*bz);c=mix(c,mix(c*vec3(.72,.75,.80),uPelo*.5+.012,.30),som*.55);c=mix(c,uPelo*.5,fol*som*.8); float cz=smoothstep(.15,.85,vM.w+(vn(p*16.)-.5)*.5)*q_raspa;c=mix(c,mix(c*.5,uPelo*.6,.7),cz*.88);c=mix(c,uPelo*.45,fol*cz*.7);gFol=max(som,cz); }
   // relevo fino: poros onde a pele é oleosa, sulcos cruzados onde ela dobra
   { vec3 w=pow(abs(normalize(vN0)),vec3(4.));w/=w.x+w.y+w.z; float zp=q_poros*(.22+1.05*vZ.w+.35*vZ.z)*(1.-lb),zs=(.34+.95*q_grao)*(1.-.45*vZ.w)*(1.-lb*.8); gAlt=0.;gPor=0.; mat3 M=mat3(.96,.28,0.,-.28,.96,0.,0.,0.,1.); vec3 p1=M*p;
     gGr=(tresP(tPor,p1,w,1.75,gAlt,gPor,zp)+tresP(tSul,p1,w,2.9,gAlt,gPor,zs)*.75+tresP(tPor,p1.yxz,w.yxz,6.1,gAlt,gPor,.28).yxz*.6)*M; gGr*=.55+.9*vn(p*6.5); c*=1.+clamp(gAlt,-.5,.35)*.20; c*=1.-gPor*vec3(.20,.26,.28); }
   gOre=smoothstep(.72,.79,ax);
   // relevo grande: linhas, espinhas, cicatriz
   float ln=linhas(p); gH=-ln*.0052; c*=1.-clamp(ln,0.,1.2)*vec3(.20,.27,.27);
   if(q_acne>.01){vec2 s1=cel(p*10.5+6.);gH+=smoothstep(.22,.0,s1.x)*step(1.-q_acne*.55*clamp(vZ.x*.6+vZ.w*.7+smoothstep(.2,.45,ax)*fr*.6,0.,1.)*fr,s1.y)*.0045;}
   gCic=0.; if(q_cic>.5&&fr>.05){ vec2 u=p.xy+vec2(vn(p*13.)-.5,vn(p*13.+3.)-.5)*.026;float t,d; int k=int(q_cic+.5);
     if(k==1) d=seg(u,vec2(OX+.05,OY+.36),vec2(OX+.015,OY+.115),t); else if(k==2) d=seg(u,vec2(-.36,OY-.17),vec2(-.56,BY+.10),t); else if(k==3) d=seg(u,vec2(.075,BY+.15),vec2(.095,BY-.02),t); else if(k==4) d=seg(u,vec2(-.05,QY+.10),vec2(-.20,QY+.03),t); else {d=seg(u,vec2(OX+.10,OY+.30),vec2(OX+.02,OY+.10),t);float t2;d=min(d,seg(u,vec2(OX+.01,OY-.10),vec2(OX-.02,BY+.16),t2));}
     float la=.010*(1.-.6*abs(2.*t-1.));float f=smoothstep(la+.007,la-.002,d);gCic=f*q_cicf;c=mix(c,mix(c*vec3(1.10,.80,.76),c*1.25+.03,.55),f*q_cicf*.85);c*=1.-.22*q_cicf*smoothstep(.012,.0,abs(d-la-.004));gH-=(su(d,la)*.0055-su(d-la-.006,.005)*.0022)*q_cicf; }
   c=mix(c,c*1.5+vec3(.10,.07,.0),vHi*q_hi*.42);
   diffuseColor.rgb=c;`)
  .replace('#include <roughnessmap_fragment>','float roughnessFactor=mix(mix(.66,.38,q_oleo*(.35+.65*vZ.w)),.31,gLab)+(vn(vR*38.)-.5)*.10-gAlt*.24+gPor*.25+gFol*.12-gCic*.1; roughnessFactor=clamp(roughnessFactor,.24,.95); roughnessFactor=mix(roughnessFactor,.26,gBat*.7);')
  .replace('#include <normal_fragment_maps>',`{ vec3 sx=dFdx(-vViewPosition),sy=dFdy(-vViewPosition),r1=cross(sy,normal),r2=cross(normal,sx);float de=dot(sx,r1)*faceDirection;vec3 gr=sign(de)*(dFdx(gH)*r1+dFdy(gH)*r2);normal=normalize(abs(de)*normal-gr); }
   { vec3 g=normalMatrix*gGr; g-=normal*dot(g,normal); normal=normalize(normal-g*.95); if(gLab>.02){ float e=.0015,k=smoothstep(.020,.0030,length(fwidth(vR)))*gLab; float h0=poro(vR,1.,.2,0.); vec3 l=vec3(poro(vR+vec3(e,0,0),1.,.2,0.),poro(vR+vec3(0,e,0),1.,.2,0.),poro(vR+vec3(0,0,e),1.,.2,0.))-h0; l=normalMatrix*(l/e)*.0030; l-=normal*dot(l,normal); normal=normalize(normal-l*k*.6); } }`)
  .replace('#include <lights_physical_pars_fragment>',THREE.ShaderChunk.lights_physical_pars_fragment.replace('reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );',`{ float nl=dot(geometryNormal,directLight.direction); vec3 w=vec3(.19,.115,.085); vec3 wr=clamp((nl+w)/(1.+w),0.,1.); wr=wr*wr*(3.-2.*wr)*.35+wr*.65; reflectedLight.directDiffuse+=directLight.color*wr*BRDF_Lambert(material.diffuseColor); float at=clamp(.25-nl,0.,1.); reflectedLight.directDiffuse+=directLight.color*at*gOre*vec3(.62,.13,.06)*(.25+material.diffuseColor)*.55; }`))
  .replace('#include <lights_physical_fragment>','#include <lights_physical_fragment>\nmaterial.clearcoat*=clamp(q_oleo*1.6*(.25+1.1*vZ.w)*vM.y*(1.-gFol*.8),0.,1.);')
  .replace('#include <aomap_fragment>',`{ float a=clamp(vM.y*1.08,0.,1.); vec3 ac=vec3(pow(a,.75),pow(a,1.15),pow(a,1.3)); reflectedLight.indirectDiffuse*=ac; reflectedLight.indirectSpecular*=a*a; reflectedLight.directDiffuse*=mix(vec3(1.),ac,.45)*smoothstep(.02,.22,a); reflectedLight.directSpecular*=mix(1.,a,.7); }`);};
const geo=new THREE.BufferGeometry(); const at=(n,a,k)=>{const b=new THREE.BufferAttribute(a,k);geo.setAttribute(n,b);return b;}; at('nrest',NR0,3); const gSb=at('aS',aS,1); const gP=at('position',P,3),gN=at('normal',N,3),gM=at('aM',aM,4),gZ=at('aZ',aZ,4),gH=at('aHi',aHi,1); at('rest',REST,3); geo.setIndex(new THREE.BufferAttribute(tri,1));
const corpo=new THREE.Mesh(geo,pele); corpo.castShadow=corpo.receiveShadow=true; corpo.frustumCulled=false; G.add(corpo);

/* ---------- olhos ---------- */
const uO={uIris:{value:new THREE.Color()},uPup:{value:.36},uEsc:{value:.25},uArco:{value:0}};
const matO=new THREE.MeshPhysicalMaterial({roughness:.16,clearcoat:1,clearcoatRoughness:.02,envMapIntensity:1.1,specularIntensity:.5});
matO.onBeforeCompile=s=>{Object.assign(s.uniforms,uO); s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vL;varying vec3 vWl;').replace('#include <begin_vertex>','#include <begin_vertex>\nvL=normalize(position);vWl=normalize(mat3(modelMatrix)*position);');
  s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nuniform vec3 uIris;uniform float uPup,uEsc,uArco;varying vec3 vL,vWl;'+RUIDO).replace('#include <map_fragment>',`
   float r=acos(clamp(vL.z,-1.,1.))/.485; float an=atan(vL.y,vL.x); vec3 esc=vec3(.46,.425,.40); esc=mix(esc,vec3(.52,.27,.23),smoothstep(1.2,3.2,r)*.6);
   float ve=pow(1.-abs(2.*vn(vec3(an*7.+vn(vL*9.)*2.5,r*2.2,3.))-1.),14.); esc=mix(esc,vec3(.62,.16,.12),ve*smoothstep(1.2,2.4,r)*mix(.25,1.,uEsc)); esc=mix(esc,esc*vec3(1.0,.80,.74),uEsc*.55); { float ca=exp(-(pow((abs(vL.x)-.88)/.16,2.)+pow(vL.y/.2,2.)));esc=mix(esc,vec3(.62,.30,.26),ca*.0); }
   float fi=vn(vec3(cos(an)*13.,sin(an)*13.,r*1.7)),fi2=vn(vec3(cos(an)*34.,sin(an)*34.,r*2.4+4.)); vec3 ir=uIris*(.35+fi*.62+fi2*.5); ir=mix(ir,uIris*vec3(1.5,1.3,.95)+.01,smoothstep(.62,.40,r)*.45*fi2); ir*=mix(1.,.16,smoothstep(.76,1.02,r)); ir*=.60+.42*smoothstep(.55,-.7,vL.y/.45);
   ir=mix(vec3(.004),ir,smoothstep(uPup-.03,uPup+.05,r)); ir=mix(ir,vec3(.42,.46,.47),uArco*.55*smoothstep(.74,.90,r)*smoothstep(1.06,.95,r)); esc=mix(esc,esc*vec3(1.02,.95,.78),uArco*.7); vec3 co=mix(ir,esc,smoothstep(.95,1.09,r)); co*=mix(1.,.22,smoothstep(.10,.44,vWl.y)); co*=mix(1.,.62,smoothstep(.30,.62,-vWl.y)); co*=mix(1.,.55,smoothstep(.45,.85,abs(vWl.x)));
   diffuseColor.rgb=co;`);};
const esf=new THREE.SphereGeometry(1,64,48),OE=new THREE.Mesh(esf,matO),OD=new THREE.Mesh(esf,matO); G.add(OE,OD);
// linha d'água e cílios: tiras auxiliares da malha, com os fios desenhados na transparência
const cil=[]; const matC=new THREE.ShaderMaterial({transparent:true,side:THREE.DoubleSide,depthWrite:false,uniforms:{uPelo:uP.uPelo,uCi:{value:.5}},vertexShader:'attribute vec2 st;varying vec2 q;void main(){q=st;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader:'varying vec2 q;uniform vec3 uPelo;uniform float uCi;float h(float n){return fract(sin(n*91.7)*4375.5);}void main(){float a=0.;for(int k=0;k<2;k++){float f=k==0?46.:31.;float s=q.x*f+(q.x-.5)*q.y*9.+float(k)*.37;float i=floor(s);float w=fract(s)-.5+(h(i)-.5)*.5;float c=(.62+.38*h(i+7.))*mix(.35,1.02,uCi);float fw=fwidth(q.x)*f; float le=mix(.10,.24,uCi)*(1.-q.y/c)+.02; float fi=smoothstep(le+fw*.6,max(.0,le*.3-fw*.2),abs(w))*step(q.y,c); a=max(a,mix(fi,.42*(1.-q.y),smoothstep(.35,1.1,fw)));}a=max(a,smoothstep(.14,.0,q.y)*.75);if(a<.02)discard;gl_FragColor=vec4(uPelo*.12,a*.92);}'});
for(const k in H.cil){const [li,co,ix]=H.cil[k],q=v(Uint16Array,ix),n=li*co,g=new THREE.BufferGeometry(),p=new Float32Array(n*3),st=new Float32Array(n*2),t=[]; for(let a=0;a<li;a++)for(let b=0;b<co;b++){st[(a*co+b)*2]=b/(co-1);st[(a*co+b)*2+1]=a/(li-1);if(a<li-1&&b<co-1){const u=a*co+b;t.push(u,u+1,u+co,u+1,u+co+1,u+co);}}
  g.setAttribute('position',new THREE.BufferAttribute(p,3));g.setAttribute('st',new THREE.BufferAttribute(st,2));g.setIndex(t);const m=new THREE.Mesh(g,matC);m.frustumCulled=false;m.renderOrder=3;G.add(m);cil.push([q,n,p,g.attributes.position]);}

/* ---------- pelos: fios em fita, presos à pele ---------- */
const uCen={value:new THREE.Vector3(.78,8.37,.42)},uTopo={value:.9};
// mapa do raio real da cabeça, do pescoço e do peito: o cabelo assenta nele em vez de numa bola
const MW=96,MH=64,mF=new Float32Array(MW*MH),mH=new Uint16Array(MW*MH),mT=new THREE.DataTexture(mH,MW,MH,THREE.RedFormat,THREE.HalfFloatType); mT.wrapS=THREE.RepeatWrapping;mT.minFilter=mT.magFilter=THREE.LinearFilter;
function fazMapa(){ mF.fill(0); const c=uCen.value,sp=(u,r,a,b,x)=>{const i=Math.floor(u),k=Math.floor(r);for(let q=0;q<2;q++)for(let w=0;w<2;w++){const l=k+w;if(l<a||l>b)continue;const o=l*MW+((i+q)%MW+MW)%MW;if(x>mF[o])mF[o]=x;}};
  for(let i=0;i<nS;i++){ if(ORE[i]>.3)continue; const x=P[i*3]-c.x*0,y=P[i*3+1]-c.y,z=P[i*3+2]-c.z,l=Math.hypot(x,y,z),el=Math.asin(y/l); if(el>-.66&&l<1.7)sp((Math.atan2(x,z)/6.28318+.5)*MW-.5,(el+.6)/2.1708*31,0,31,l); if(y<.12&&y>-2.35){const w=z+.10;sp((Math.atan2(x,w)/6.28318+.5)*MW-.5,32+(y+2.2)/2.2*31,32,63,Math.hypot(x,w));} }
  for(let t=0;t<14;t++){let f=0;for(let k=0;k<MH;k++)for(let i=0;i<MW;i++){const o=k*MW+i;if(mF[o])continue;const lo=k<32?0:32,hi=k<32?31:63;let s=0,n=0;for(const q of [k*MW+(i+1)%MW,k*MW+(i+MW-1)%MW,k>lo?o-MW:-1,k<hi?o+MW:-1])if(q>=0&&mF[q]>0){s+=mF[q];n++;}if(n){mF[o]=-s/n;f=1;}}for(let o=0;o<mF.length;o++)if(mF[o]<0)mF[o]=-mF[o];if(!f)break;}
  for(let k=0;k<MH;k++){let a=mF[k*MW+MW-1];const p0=mF[k*MW];for(let i=0;i<MW;i++){const o=k*MW+i,b=mF[o],d=i<MW-1?mF[o+1]:p0;const m=Math.max(b,(a+2*b+d)/4);a=b;mH[o]=THREE.DataUtils.toHalfFloat(m);}} mT.needsUpdate=true; }
const DIN={uGA:{value:0},uGB:{value:0},uT:{value:0},uLin:{value:new THREE.Vector3()}};
const LUZ={uCentro:uCen,uTopo,uMapa:{value:mT},...DIN,uK:{value:chave.position.clone().normalize()},uF:{value:contra.position.clone().normalize()},uG:{value:frio.position.clone().normalize()}};
const VS=`attribute vec3 raiz,nor,rr,gOff;attribute vec4 rnd;attribute vec3 gR;attribute float aF;uniform sampler2D uMapa;uniform vec3 uLin;uniform float uGA,uGB,uT,uMob,uFit,uEspe,uEntr,uCalv,uRalo,uTopoR,uLT,uLL,uFade,uVol,uOnda,uLarg,uGrav,uCres,uTufo,uFriz,uRisca,uFranja,uCoque,uTopo,uOY;uniform int uModo;uniform vec3 uCentro;varying float vT,vS;varying vec3 vTg,vNr,vV;varying vec4 vRd;
float gF;
vec3 rumo(vec3 n){ float x=rr.x,y=rr.y,z=rr.z,q=x-uRisca,s=q>0.?1.:-1.; vec3 a;
 if(uModo==0) a=vec3(s*.75*smoothstep(0.,.3,abs(q))+.10*s,.05-.60*smoothstep(.42,.78,abs(x)),mix(-.70,.45,smoothstep(.55,1.15,z)));
 else if(uModo==1) a=normalize(raiz-vec3(0.,uCentro.y,uCentro.z))+(gR-.5)*1.1+(rnd.yzw-.5)*.7;
 else if(uModo==2) a=vec3(sign(x)*.35,-1.,.10);
 else if(uModo==3) a=vec3(sign(x),mix(.95,-.32,smoothstep(.02,.36,abs(x)-.10)),-.1);
 else if(uModo==4) a=vec3(s*(.30+.75*smoothstep(.55,1.1,z)),-.75,-.20-.55*smoothstep(.6,1.2,z));
 else if(uModo==6) a=vec3(0.,.15,-1.);
 else if(uModo==7) a=vec3((x-uRisca*.3)*.25,mix(-.5,1.15,smoothstep(uOY+.35,uOY+.72,y)),mix(-1.,-.30,smoothstep(.75,1.15,z)));
 else a=vec3(0.,1.,-.25);
 if(gF>.5) a=vec3(x*.5+(uRisca>0.?-.25:.25),-1.,.42);
 return a; }
float raioS(vec3 d);
vec3 curva(float t,vec3 n,vec3 dir,vec3 b,float L){ vec3 p=raiz; vec3 r=vec3(uCentro.x,uTopo+.02,uCentro.x*1.30),c=vec3(0.,uCentro.y,uCentro.z);
 if(uModo==5){ float s=min(t/.42,1.),tt=max(0.,(t-.42)/.58); vec3 d0=normalize((raiz-c)/r),d1=normalize(vec3(0.,mix(.30,.62,uCoque),-1.)); vec3 d=normalize(mix(d0,d1,s)); vec3 sp=c+d*r*(1.015+.05*sin(s*3.14159)*(.4+rnd.x)*(.4+uVol)); p=mix(raiz,sp,smoothstep(0.,.16,s)); vec3 no=c+d1*(raioS(d1)+.02);
   if(tt>0.){ if(uCoque>.5){float a=tt*7.+gR.x*6.283,el=(gR.y-.5)*2.6;vec3 e=vec3(cos(a)*cos(el),sin(a)*cos(el),sin(el));p=mix(p,no+d1*.13+e*vec3(.25,.23,.20)*(.85+.25*rnd.y),smoothstep(0.,.12,tt));} else {float ag=gR.x*6.283+(rnd.x-.5)*1.4,ra=sqrt(rnd.y)*(.35+.65*sin(min(1.,tt*1.15)*2.5));vec3 lad=vec3(cos(ag)*.19,sin(ag)*.05,sin(ag)*.15)*ra;float LT=uLT*(.72+.34*rnd.z);p+=lad*smoothstep(0.,.30,tt)+vec3(0.,-LT*tt*tt*.85-LT*.15*tt,-.20*sin(min(1.,tt*1.6)*1.57)*(1.-.3*tt));p.xz+=vec2(sin(tt*uCres+gR.x*6.),cos(tt*uCres+gR.x*6.))*uOnda*.07*tt;} } return p; }
 p+=n*L*uVol*(t-.45*t*t)+dir*L*pow(t,1.35); p.y-=uGrav*L*t*t;
 float fase=mix(rnd.x,gR.z,uTufo)*6.283,am=uOnda*(.20+.80*t); p+=(b*sin(t*uCres+fase)+n*cos(t*uCres+fase)*.8)*am*min(L,.55)*.24;
 p+=gOff*uTufo*pow(t,.8)*(uModo==6?1.:.88); p+=(vec3(rnd.y,rnd.z,rnd.w)-.5)*uFriz*L*.30*t*t; 
 return p; }
float q2(float x){return x*x;}
float raioS(vec3 d){ return texture2D(uMapa,vec2(atan(d.x,d.z)*.15915494+.5,(clamp((asin(clamp(d.y,-1.,1.))+.6)/2.1708,0.,1.)*31.+.5)/64.)).r; }
float raioC(vec2 d,float y){ return texture2D(uMapa,vec2(atan(d.x,d.y)*.15915494+.5,(32.5+clamp((y+2.2)/2.2,0.,1.)*31.)/64.)).r; }
// assenta o fio na cabeça de verdade e não deixa atravessar rosto, pescoço nem peito
vec3 assenta(vec3 p,float t,float L){ vec3 c=vec3(0.,uCentro.y,uCentro.z),q=p-c; float l=max(length(q),.02),se=q.y/l,esp=-.006*(1.-smoothstep(0.,.035,t))+smoothstep(0.,uModo==5?.05:.10,t)*((uModo==5?.026:.007)+uEspe*rnd.z);
 vec3 qa=q,qb=q; float me=smoothstep(-.62,-.36,se);
 if(me>0.){ float R=raioS(q/l),s=max(1.,(R+esp*smoothstep(.0,.04,t))/l),h=esp+(uModo==5?.02:L*uVol*.95)*(t-.45*t*t)+(gF>.5?.02*t+.045*t*rnd.x:0.); if(uModo==6){ float fk=floor(rr.x/.165+.5),fu=(rr.x/.165-fk)/.33,s=q.z*26.+fk*1.7,b=abs(sin(s)); h=.006+.052*sqrt(max(0.,1.-fu*fu))*(.55+.45*b)*smoothstep(0.,.06,t); q.x+=sin(s)*.012*(1.-abs(fu))*sign(fu+.001); l=max(length(q),.02); } float fi=uFit*smoothstep(-.42,.02,se)*smoothstep(0.,.05,t); if(uModo==5) fi*=1.-smoothstep(.37,.46,t); qa*=mix(s,(R+h)/l,fi); }
 if(me<1.){ vec2 w=q.xz+vec2(0.,.10); float rh=max(length(w),.03),Rc=min(raioC(w/rh,q.y),.96); if(rh<Rc+esp) qb.xz=w*(Rc+esp)/rh-vec2(0.,.10); }
 q=mix(qb,qa,me);
 return c+q; }
// inércia: a ponta chega depois da raiz
vec3 balanca(vec3 p,float t,float L){ float m=uModo==5?q2(max(0.,(t-.40)/.60))*1.15:min(1.05,L*1.25+.04)*t*t; m*=uMob*(.70+.60*rnd.y); if(uModo==1) m*=.40; if(uModo==6||m<.0005) return p; vec3 q=p-vec3(0.,uCentro.y,uCentro.z); float a=mix(uGA,uGB,t)*m,co=cos(a),si=sin(a); q.xz=vec2(q.x*co+q.z*si,-q.x*si+q.z*co)*(1.+min(.22,abs(uGB)*.30)*m); q.y+=abs(a)*.16*L; q+=uLin*m; q.x+=sin(uT*1.25+gR.x*6.28+p.y*2.1)*.010*m; q.z+=cos(uT*.95+gR.y*6.28+p.y*1.7)*.008*m; return q+vec3(0.,uCentro.y,uCentro.z); }
vec3 ponto(float t,vec3 n,vec3 dir,vec3 b,float L){ vec3 p=curva(t,n,dir,b,L),c=vec3(0.,uCentro.y,uCentro.z); float x=rr.x;
  if(uModo==4&&gF<.5){ float ex=uCentro.x*1.04+.10*rnd.z+uVol*.30,ax=abs(p.x),nx=ax<ex*.8?ax:ex*.8+ex*.2*tanh((ax-ex*.8)/(ex*.2)); p.y-=(ax-nx)*.85; p.x=sign(p.x)*nx; float zb=c.z-uCentro.x*1.18-.10*rnd.y; if(p.z<zb){p.y-=(zb-p.z)*.85;p.z=zb-.04*rnd.x;} float fr=smoothstep(c.z+.05,c.z+.45,p.z)*smoothstep(c.y+.62,c.y+.30,p.y)*smoothstep(0.,.30,t),li=uCentro.x*(.90+.14*rnd.z);p.x=mix(p.x,(x-uRisca>0.?1.:-1.)*max(abs(p.x),li),fr);p.z=mix(p.z,min(p.z,c.z+.52+.2*rnd.y),fr); float om=smoothstep(c.y-1.15,c.y-1.65,p.y);p.z=mix(p.z,raiz.z>=c.z+.30?max(p.z,c.z+.42):min(p.z,c.z-.62),om);}
 if(uModo==2||uModo==3) return p; return assenta(balanca(p,t,L),t,L); }
void main(){ vec3 n=normalize(nor); float x=rr.x,y=rr.y,z=rr.z; gF=(uModo==0||uModo==4)&&uFranja>.02&&z>.72&&y>uOY+.5&&abs(x)<.44&&gR.y<uFranja?1.:0.;
 vec3 alvo=rumo(n),dir=alvo-n*dot(alvo,n)*((uModo==1||uModo==8)?.15:(uModo==7?.55:1.)); dir=normalize(dir+(rnd.yzw-.5)*(uModo==6?.02:uModo==3?.30:(uModo==2?.6:mix(.40,.12,uTufo)))); vec3 b=normalize(cross(n,dir)+1e-4);
 float top=smoothstep(uOY+.10,uOY+.56,y+.10*smoothstep(.9,.3,z)*0.),L=mix(uLL,uLT,top)*(.66+.46*rnd.w); if(uModo<2||uModo>3) L*=mix(1.,smoothstep(uOY-.75,uOY+.42,y),uFade); if(gF>.5) L=min(L,mix(.24,.40,uFranja)+.06*rnd.y);
 float fin=1.; if(uModo!=2&&uModo!=3){ float ax=abs(x),rec=uEntr*(.06+.34*exp(-q2((ax-.36)/.14))+.10*uEntr)*smoothstep(.68,.44,ax)*smoothstep(.90,1.06,z),cor=exp(-(q2(x/.40)+q2((z-.12)/.42)+q2((y-uTopoR)/.40)));
  float fx=x/.165,fk=floor(fx+.5),fu=(fx-fk); if(uModo==6&&abs(fu)>.33){gl_Position=vec4(2.,2.,2.,1.);return;} if((uModo==4&&y<uOY-.10&&z<.85)||aF<rec+(rnd.z-.5)*.12*min(1.,uEntr*2.)||rnd.x<uCalv*cor*1.25||fract(rnd.y*7.31+rnd.z)<uRalo*smoothstep(uOY+.2,uOY+.6,y)){gl_Position=vec4(2.,2.,2.,1.);return;}
  float pel=smoothstep(rec-.03,rec+.14,aF); if(uModo!=6&&fract(rnd.x*13.7+rnd.w)>.16+.84*smoothstep(rec-.01,rec+(uModo==4||uModo==5?.10:.19),aF)){gl_Position=vec4(2.,2.,2.,1.);return;} L*=mix(uModo==4||uModo==5?.88:mix(.30,1.,step(.6,rnd.w)),1.,pel); if(uModo==5) L*=1.; fin=mix(uModo==5?.35:.40,1.,pel)*(1.-.30*uRalo); }
 float t=position.y; vec3 p=ponto(t,n,dir,b,L),p2=ponto(min(t+.05,1.06),n,dir,b,L),tg=normalize(p2-p+1e-6);
 vec4 mv=modelViewMatrix*vec4(p,1.); vec3 vt=normalize(mat3(modelViewMatrix)*tg),lado=normalize(cross(vt,vec3(0,0,1))+vec3(1e-5,0,0)); mv.xyz+=lado*position.x*uLarg*fin*(1.-.75*t*t)*(.7+.6*rnd.y);
 vT=t;vS=position.x;vTg=normalize(mat3(modelMatrix)*tg);vNr=normalize(mat3(modelMatrix)*n);vV=normalize(cameraPosition-(modelMatrix*vec4(p,1.)).xyz);vRd=vec4(rnd.x,gR.x,rnd.z,rnd.w); gl_Position=projectionMatrix*mv; }`;
const FS=`uniform vec3 uPelo,uPonta,uK,uF,uG;uniform float uBrilho,uAlfa,uGris,uMec,uSomb;varying float vT,vS;varying vec3 vTg,vNr,vV;varying vec4 vRd;
float kk(vec3 t,vec3 h,float e){float d=dot(t,h);return pow(sqrt(max(0.,1.-d*d)),e);}
void main(){ vec3 t=normalize(vTg+vNr*(vRd.z-.5)*.25); vec3 c=uPelo*(.62+.45*vRd.x+.38*vRd.y); if(uMec>.01) c=mix(c,uPonta*(.7+.6*vRd.x),smoothstep(1.05-uMec,1.25-uMec*.7,vT*.75+vRd.y*.5)); if(vRd.w<uGris) c=mix(c,vec3(.33,.325,.32)*(.55+.75*vRd.x),.94); float som=mix(1.-.72*uSomb,1.,smoothstep(0.,.55,vT))*mix(1.,.62+.55*vRd.y,.7*uSomb); vec3 o=vec3(0.);
 float w1=smoothstep(-.35,.75,dot(vNr,uK)); float dk=sqrt(max(0.,1.-pow(dot(t,uK),2.))); o+=c*dk*w1*1.7*vec3(1.,.94,.86); vec3 h=normalize(uK+vV); o+=(kk(t,h,120.)*.085*vec3(1.,.95,.88)+kk(normalize(t+vNr*.12),h,22.)*.55*c*2.4)*w1*uBrilho;
 float w2=smoothstep(-.2,.7,dot(vNr,uF)); h=normalize(uF+vV); o+=(c*.9+kk(t,h,60.)*.05*uBrilho)*w2*vec3(1.,.70,.40)*.62; float w3=smoothstep(-.2,.7,dot(vNr,uG)); h=normalize(uG+vV); o+=(c*.6+kk(t,h,60.)*.035*uBrilho)*w3*vec3(.55,.74,1.)*.38; o+=c*.24;
 o*=som; float a=uAlfa*smoothstep(1.,.55,abs(vS)*1.0)*(1.-smoothstep(.8,1.,vT)*.7); if(a<.012)discard; gl_FragColor=vec4(o,a);
 #include <tonemapping_fragment>
 #include <colorspace_fragment>
}`;
const fz=M=>{const g=new THREE.BufferGeometry(),p=[],ix=[];for(let i=0;i<=M;i++){p.push(-1,i/M,0,1,i/M,0);if(i<M){const a=i*2;ix.push(a,a+1,a+2,a+1,a+3,a+2);}}g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setIndex(ix);return g;},fita=fz(7),fitaL=fz(30);
let semente=7; const rnd=()=>{semente=(semente+0x6D2B79F5)|0;let t=Math.imul(semente^(semente>>>15),1|semente);t=(t+Math.imul(t^(t>>>7),61|t))^t;return((t^(t>>>14))>>>0)/4294967296;};
const uOY={value:REF.olhoY};
function tufo(max,modo,ordem){ const g=new THREE.InstancedBufferGeometry(); g.index=fita.index; g.setAttribute('position',fita.attributes.position); const A={}; for(const [k,n] of [['raiz',3],['nor',3],['rnd',4],['rr',3],['gOff',3],['gR',3],['aF',1]]){A[k]=new THREE.InstancedBufferAttribute(new Float32Array(max*n),n);g.setAttribute(k,A[k]);}
  const un={uPelo:{value:new THREE.Color()},uPonta:{value:new THREE.Color()},...LUZ,uOY,uModo:{value:modo}}; for(const [k,x] of Object.entries({uLT:.1,uLL:.1,uFade:0,uVol:.4,uOnda:0,uLarg:.004,uGrav:.1,uCres:9,uTufo:0,uFriz:.2,uRisca:.2,uFranja:0,uCoque:0,uBrilho:1,uAlfa:1,uGris:0,uMec:0,uSomb:1,uMob:1,uFit:0,uEspe:.012,uEntr:0,uCalv:0,uRalo:0,uTopoR:REF.topo})) un[k]={value:x};
  const m=new THREE.ShaderMaterial({vertexShader:VS,fragmentShader:FS,side:THREE.DoubleSide,transparent:false,alphaToCoverage:true,uniforms:un}); const me=new THREE.Mesh(g,m); me.frustumCulled=false; me.renderOrder=ordem; G.add(me); return {me,g,m,A,max,n:0,t:new Uint32Array(max),b:new Float32Array(max*2),gi:new Uint32Array(max)}; }
const cabelo=tufo(48000,0,4),barba=tufo(20000,2,2),sobr=tufo(1700,3,2),velo=tufo(15000,2,1); velo.m.transparent=true;velo.m.alphaToCoverage=false;velo.m.depthWrite=false;velo.me.renderOrder=5;
const discoG=new THREE.PlaneGeometry(2,2);
function foliculo(T,raio,forca){ const g=new THREE.InstancedBufferGeometry(); g.index=discoG.index;g.setAttribute('position',discoG.attributes.position); for(const k of ['raiz','nor','rnd','rr','aF'])g.setAttribute(k,T.A[k]);
  const m=new THREE.ShaderMaterial({transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2,uniforms:{...T.m.uniforms,uRaio:{value:raio},uForca:{value:forca}},
   vertexShader:`attribute vec3 raiz,nor,rr;attribute vec4 rnd;attribute float aF;uniform float uRaio,uEntr,uCalv,uRalo,uTopoR,uOY,uGris;uniform int uModo;varying vec2 q;varying float vA;float q2(float x){return x*x;}
   void main(){ float x=rr.x,y=rr.y,z=rr.z,ax=abs(x),vivo=1.; if(uModo!=2&&uModo!=3){ float rec=uEntr*(.06+.34*exp(-q2((ax-.36)/.14))+.10*uEntr)*smoothstep(.68,.44,ax)*smoothstep(.90,1.06,z),cor=exp(-(q2(x/.40)+q2((z-.12)/.42)+q2((y-uTopoR)/.40))); if(aF<rec+(rnd.z-.5)*.12*min(1.,uEntr*2.))vivo=0.; if(rnd.x<uCalv*cor*1.25)vivo*=.25; float bo=smoothstep(rec-.01,rec+.19,aF); if(fract(rnd.x*13.7+rnd.w)>.16+.84*bo)vivo=0.; if(uModo==6&&abs(x/.165-floor(x/.165+.5))>.33)vivo=0.; }
    vec3 n=normalize(nor),t=normalize(cross(n,vec3(.31,.2,1.))),b=cross(n,t); float r=uRaio*(.75+.6*rnd.y); vec3 p=raiz+n*.0016+(t*position.x+b*position.y*1.25)*r; q=position.xy; vA=vivo*(1.-uGris*.45)*smoothstep(.10,.45,dot(normalize(cameraPosition-(modelMatrix*vec4(raiz,1.)).xyz),normalize(mat3(modelMatrix)*n))); gl_Position=vivo<.01?vec4(2.,2.,2.,1.):projectionMatrix*modelViewMatrix*vec4(p,1.); }`,
   fragmentShader:`uniform vec3 uPelo;uniform float uForca;varying vec2 q;varying float vA;void main(){float d=length(q);float nuc=smoothstep(.55,.12,d),hal=smoothstep(1.,.30,d);float a=(nuc*.62+hal*.20)*vA*uForca;if(a<.01)discard;gl_FragColor=vec4(mix(vec3(.16,.07,.05),uPelo*.35,nuc),a);
   #include <colorspace_fragment>
   }`}); const me=new THREE.Mesh(g,m);me.frustumCulled=false;me.renderOrder=1;G.add(me); return {me,g,m}; }
const folC=foliculo(cabelo,.0088,.80),folB=foliculo(barba,.0052,.55),folS=foliculo(sobr,.0055,.45);
const area=new Float32Array(tri.length/3+1); for(let k=0;k<tri.length/3;k++){const a=tri[k*3]*3,b=tri[k*3+1]*3,c=tri[k*3+2]*3,ux=REST[b]-REST[a],uy=REST[b+1]-REST[a+1],uz=REST[b+2]-REST[a+2],wx=REST[c]-REST[a],wy=REST[c+1]-REST[a+1],wz=REST[c+2]-REST[a+2]; area[k]=Math.hypot(uy*wz-uz*wy,uz*wx-ux*wz,ux*wy-uy*wx)/2;}
function planta(T,peso,nG=600){ semente=11+T.max; const acc=new Float64Array(area.length); let s=0; for(let k=0;k<tri.length/3;k++){const w=(peso(tri[k*3])+peso(tri[k*3+1])+peso(tri[k*3+2]))/3; s+=area[k]*w*w;acc[k]=s;} T.n=s<1e-4?0:T.max;
  for(let i=0;i<T.n;i++){const r=rnd()*s;let lo=0,hi=tri.length/3-1;while(lo<hi){const m=(lo+hi)>>1;if(acc[m]<r)lo=m+1;else hi=m;} let a=rnd(),b=rnd();if(a+b>1){a=1-a;b=1-b;} T.t[i]=lo;T.b[i*2]=a;T.b[i*2+1]=b;for(let q=0;q<4;q++)T.A.rnd.array[i*4+q]=rnd(); const A=tri[lo*3]*3,Bb=tri[lo*3+1]*3,C=tri[lo*3+2]*3;for(let j=0;j<3;j++)T.A.rr.array[i*3+j]=REST[A+j]*(1-a-b)+REST[Bb+j]*a+REST[C+j]*b; const q=T.A.rr.array;T.A.aF.array[i]=T.m.uniforms.uModo.value===2||T.m.uniforms.uModo.value===3?1:q[i*3+1]-linhaCab(q[i*3],q[i*3+2],0)+Math.sin(q[i*3]*61+q[i*3+2]*47)*.010;} T.A.aF.needsUpdate=true;
  // mechas: cada fio segue o guia mais próximo
  const g=Math.min(nG,T.n),rr=T.A.rr.array,gr=[]; for(let i=0;i<g;i++) gr.push([rnd(),rnd(),rnd()]); const C=.22,cel={}; const ch=(x,y,z)=>Math.floor(x/C)+','+Math.floor(y/C)+','+Math.floor(z/C); for(let i=0;i<g;i++){const k=ch(rr[i*3],rr[i*3+1],rr[i*3+2]);(cel[k]=cel[k]||[]).push(i);}
  for(let i=0;i<T.n;i++){const x=rr[i*3],y=rr[i*3+1],z=rr[i*3+2],a=Math.floor(x/C),b=Math.floor(y/C),c=Math.floor(z/C);let m=1e9,q=i;for(let u=-1;u<2;u++)for(let v=-1;v<2;v++)for(let w=-1;w<2;w++){const l=cel[(a+u)+','+(b+v)+','+(c+w)];if(l)for(const e of l){const d=(rr[e*3]-x)**2+(rr[e*3+1]-y)**2+(rr[e*3+2]-z)**2;if(d<m){m=d;q=e;}}}T.gi[i]=q;const t=gr[q]||[rnd(),rnd(),rnd()];T.A.gR.array.set(t,i*3);}
  T.A.rnd.needsUpdate=T.A.rr.needsUpdate=T.A.gR.needsUpdate=true; T.g.instanceCount=T.n; }
function prende(T){ const r=T.A.raiz.array,n=T.A.nor.array; for(let i=0;i<T.n;i++){const k=T.t[i]*3,a=tri[k]*3,b=tri[k+1]*3,c=tri[k+2]*3,u=T.b[i*2],w=T.b[i*2+1],q=1-u-w,o=i*3;for(let j=0;j<3;j++){r[o+j]=P[a+j]*q+P[b+j]*u+P[c+j]*w;n[o+j]=N[a+j]*q+N[b+j]*u+N[c+j]*w;}} const o=T.A.gOff.array;for(let i=0;i<T.n;i++){const q=T.gi[i]*3,k=i*3;o[k]=r[q]-r[k];o[k+1]=r[q+1]-r[k+1];o[k+2]=r[q+2]-r[k+2];} T.A.raiz.needsUpdate=T.A.nor.needsUpdate=T.A.gOff.needsUpdate=true; }
const pesoSob=i=>{const x=Math.abs(REST[i*3]),y=REST[i*3+1],z=REST[i*3+2]; if(z<.8||NR0[i*3+2]<.15)return 0; const u=(x-(REF.olhoX-.185))/mix(.34,.46,S.scor); if(u<0||u>1)return 0; const c=REF.olhoY+.185+mix(.030,.115,S.sarc)*Math.sin(Math.min(1,u*1.18)*Math.PI*.62)-.09*Math.max(0,u-.62), e=mix(mix(.014,.042,S.sesp),.010,sm(.35,1,u))*(.6+.4*sm(0,.12,u)); let w=Math.exp(-(((y-c)/e)**2))*sm(0,.06,u)*sm(1,.9,u); if((S.cic===1||S.cic===5)&&REST[i*3]>0&&Math.abs(REST[i*3]-REF.olhoX-.045)<.022)w=0; return w;};

/* ---------- roupa ---------- */
const uR={uCor:{value:new THREE.Color()},uTipo:{value:0},uBase:{value:REF.queixo}};
const rP=new Float32Array(nS*3),geoR=new THREE.BufferGeometry(),rA=new THREE.BufferAttribute(rP,3); geoR.setAttribute('position',rA);geoR.setAttribute('normal',gN);geoR.setAttribute('rest',geo.attributes.rest);
{const ix=[];for(let k=0;k<tri.length;k+=3)if(REST[tri[k]*3+1]<REF.queixo-.15&&REST[tri[k+1]*3+1]<REF.queixo-.15)ix.push(tri[k],tri[k+1],tri[k+2]);geoR.setIndex(ix);}
const pano=new THREE.MeshPhysicalMaterial({roughness:.92,envMapIntensity:.5,sheen:.5,sheenRoughness:.6,side:THREE.DoubleSide});
pano.onBeforeCompile=s=>{Object.assign(s.uniforms,uR);s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nattribute vec3 rest;varying vec3 vR;').replace('#include <begin_vertex>','#include <begin_vertex>\nvR=rest;');
  s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nuniform vec3 uCor;uniform float uTipo,uBase;uniform mat3 normalMatrix;varying vec3 vR;'+RUIDO+`
  float gola(vec3 p){ float ax=abs(p.x),b; if(uTipo<.5) b=uBase-.80+.30*smoothstep(.75,-.25,p.z)-.0*ax; else if(uTipo<1.5) b=uBase-1.0+.34*smoothstep(.7,-.25,p.z)+.05*ax; else if(uTipo<2.5) b=uBase-.40+.12*smoothstep(.6,-.2,p.z); else if(uTipo>3.5) b=uBase-.62+.30*smoothstep(.75,-.25,p.z); else b=uBase-.80+.30*smoothstep(.75,-.25,p.z)-.62*smoothstep(.30,.0,ax)*smoothstep(.3,.8,p.z); return b-p.y; }
  float pn(vec3 p){return (vn(p*vec3(7.,2.6,7.))-.5)*7.+(vn(p*vec3(15.,5.,15.))-.5)*2.+(vn(p*vec3(3.1,1.3,3.1)+4.)-.5)*13.;}`)
  .replace('#include <map_fragment>',`float g=gola(vR); if(g<0.) discard; if(uTipo>.5&&uTipo<1.5&&abs(vR.x)>1.28+.2*(vR.y-uBase+1.4)) discard; float faixa=smoothstep(.075,.068,g); vec3 c=uCor*(.93+.14*vn(vR*40.)); c*=mix(1.,.86,faixa*(uTipo<2.5||uTipo>3.5?1.:0.)); c*=1.-.5*smoothstep(.010,.0,abs(g-.074)); if(uTipo>2.5&&uTipo<3.5){float bt=length(vec2(vR.x,fract((vR.y)*3.2)-.5)/vec2(.034,.11)); c=mix(c,vec3(.75),smoothstep(1.,.8,bt)*step(.4,vR.z)); c*=1.-.35*smoothstep(.01,.0,abs(abs(vR.x)-.085))*step(.4,vR.z);} diffuseColor.rgb=c;`)
  .replace('#include <normal_fragment_maps>',`{float e=.002;float kk=smoothstep(.0075,.002,length(fwidth(vR)));float h0=pn(vR);vec3 q=vec3(pn(vR+vec3(e,0,0)),pn(vR+vec3(0,e,0)),pn(vR+vec3(0,0,e)))-h0;q=normalMatrix*(q/e)*.0085;q-=normal*dot(q,normal);normal=normalize(normal-q*mix(.12,.5,kk));}`);};
const roupa=new THREE.Mesh(geoR,pano); roupa.castShadow=roupa.receiveShadow=true; roupa.frustumCulled=false; G.add(roupa);

/* ---------- óculos, brinco e corrente ---------- */
const metal=new THREE.MeshPhysicalMaterial({color:'#d8b25a',metalness:1,roughness:.22}),acet=new THREE.MeshPhysicalMaterial({color:'#14100d',roughness:.22,clearcoat:.6}),lente=new THREE.MeshPhysicalMaterial({color:'#ffffff',transparent:true,opacity:.045,roughness:.02,specularIntensity:1,envMapIntensity:1.6,depthWrite:false}),fume=new THREE.MeshPhysicalMaterial({color:'#0b0d10',transparent:true,opacity:.86,roughness:.04,envMapIntensity:1.5});
const ocu=new THREE.Group(); G.add(ocu); const OC=[]; { const forma=(w,h,e)=>{const c=[];for(let i=0;i<64;i++){const a=i/64*6.2832,co=Math.cos(a),si=Math.sin(a);c.push(new THREE.Vector3(Math.sign(co)*Math.abs(co)**(2/e)*w,Math.sign(si)*Math.abs(si)**(2/e)*h,0));}return new THREE.CatmullRomCurve3(c,true);};
  for(const [w,h,e,esp,ma,le] of [[.205,.200,2,.011,metal,lente],[.225,.165,3.4,.021,acet,lente],[.232,.180,2.7,.020,acet,fume]]){const g=new THREE.Group();for(const s of [-1,1]){const a=new THREE.Group(),cv=forma(w,h,e);a.add(new THREE.Mesh(new THREE.TubeGeometry(cv,96,esp,10,true),ma));const l=new THREE.Mesh(new THREE.ShapeGeometry(new THREE.Shape(cv.getPoints(64).map(p=>new THREE.Vector2(p.x,p.y)))),le);l.renderOrder=6;a.add(l);a.userData.s=s;a.name='aro';g.add(a);const t=new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([new THREE.Vector3(0,0,0),new THREE.Vector3(s*.05,0,-.10),new THREE.Vector3(s*.07,.0,-.55),new THREE.Vector3(s*.05,-.10,-.86)]),40,esp*.85,8),ma);t.userData.s=s;t.name='haste';t.userData.w=w;g.add(t);}
    const p=new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([new THREE.Vector3(-1,0,0),new THREE.Vector3(-.4,.035,.02),new THREE.Vector3(.4,.035,.02),new THREE.Vector3(1,0,0)]),24,esp,8),ma);p.name='ponte';p.userData.w=w;g.add(p);g.visible=false;ocu.add(g);OC.push(g);} }
const lobo=[0,0]; for(const s of [1,-1]){let m=9;for(let i=0;i<nS;i++)if(ORE[i]>.8&&REST[i*3]*s>.6&&Math.abs(REST[i*3])>.7){const y=REST[i*3+1];if(y<m&&REST[i*3+2]>.1){m=y;lobo[s>0?0:1]=i;}}}
const BR=[]; for(const g of [new THREE.SphereGeometry(.026,20,16),new THREE.TorusGeometry(.062,.009,12,40),new THREE.TorusGeometry(.13,.010,12,56)]){const o=[0,1].map(()=>{const m=new THREE.Mesh(g,metal);m.visible=false;m.castShadow=true;G.add(m);return m;});BR.push(o);}
const colar=[]; { const n=96; for(let k=0;k<n;k++){const a=k/n*6.2832,sx=Math.sin(a),cz=Math.cos(a),Y=REF.queixo-.66-.26*Math.max(0,cz)+.16*Math.max(0,-cz);let m=9,b=0;for(let i=0;i<nS;i++){const x=REST[i*3],y=REST[i*3+1],z=REST[i*3+2]-.18;if(Math.abs(y-Y)>.16)continue;const l=Math.hypot(x,z)||1,d=Math.abs(y-Y)*1.5+Math.hypot(x/l-sx,z/l-cz)*.8;if(d<m){m=d;b=i;}}colar.push(b);} }
const elo=new THREE.InstancedMesh(new THREE.TorusGeometry(.021,.0068,8,18),metal,190); elo.frustumCulled=false; elo.castShadow=true; G.add(elo);
function acessorios(){ OC.forEach((g,i)=>g.visible=S.oculos===i+1); BR.forEach((o,i)=>o.forEach(m=>m.visible=S.brinco===i+1)); elo.visible=S.corrente>0; posAcess(); }
const v1=new THREE.Vector3(),v2=new THREE.Vector3(),m4=new THREE.Matrix4(),q4=new THREE.Quaternion(),e3=new THREE.Euler();
function posAcess(){ if(S.oculos){const g=OC[S.oculos-1],dx=(cE.x-cD.x)/2; let zf=-9; for(let i=0;i<nS;i++){const x=Math.abs(P[i*3]),y=P[i*3+1]-cE.y;if(x<.10&&y>-.02&&y<.14)zf=Math.max(zf,P[i*3+2]);} const z=Math.max(cE.z+.27,zf+.02); g.position.set((cE.x+cD.x)/2,(cE.y+cD.y)/2-.012,z); for(const c of g.children){const s=c.userData.s,w=c.userData.w;if(c.name==='aro'){c.position.set(s*dx,0,-.015);c.rotation.y=s*.10;}else if(c.name==='haste')c.position.set(s*(dx+w*.97),.03,-.035);else c.scale.set(Math.max(.02,dx-w),1,1);}}
  if(S.brinco){const o=BR[S.brinco-1];for(const k of [0,1]){const i=lobo[k]*3,d=[0,.055,.12][S.brinco-1];o[k].position.set(P[i]+N[i]*.02,P[i+1]+.03-d,P[i+2]);o[k].rotation.set(0,1.57+.25*(k?-1:1),0);}}
  if(S.corrente){const c=[];for(const i of colar)c.push(new THREE.Vector3(P[i*3]+N[i*3]*.055,P[i*3+1]+N[i*3+1]*.055+.01,P[i*3+2]+N[i*3+2]*.055));for(let r=0;r<4;r++){const d=c.map(p=>p.clone());for(let i=0;i<c.length;i++)c[i].copy(d[i]).multiplyScalar(.4).addScaledVector(d[(i+1)%c.length],.3).addScaledVector(d[(i-1+c.length)%c.length],.3);} const cv=new THREE.CatmullRomCurve3(c,true),n=elo.count,es=S.corrente===2?1.5:.85; for(let k=0;k<n;k++){cv.getPointAt(k/n,v1);cv.getTangentAt(k/n,v2);q4.setFromUnitVectors(new THREE.Vector3(1,0,0),v2);q4.multiply(new THREE.Quaternion().setFromEuler(e3.set(k%2?1.3:.25,0,0)));m4.compose(v1,q4,new THREE.Vector3(1.35,1,1).multiplyScalar(es));elo.setMatrixAt(k,m4);}elo.instanceMatrix.needsUpdate=true;} }

/* ---------- aplica o estado ---------- */
const cE=new THREE.Vector3(),cD=new THREE.Vector3(),hx=(l,t)=>{const x=clamp(t,0,1)*(l.length-1),i=Math.min(l.length-2,x|0);return new THREE.Color(l[i]).lerp(new THREE.Color(l[i+1]),x-i);};
function atualizaForma(st=S,soPisca=false){ forma(st); subdivide(P); normais(P,N); const off=[.036,.034,.075,.045,.085][st.roupa]||.036; for(let i=0;i<nS*3;i++) rP[i]=P[i]+N[i]*off; gP.needsUpdate=gN.needsUpdate=rA.needsUpdate=true;
  let r=olhoC('l',cE); OE.position.copy(cE);OE.scale.setScalar(r*1.0); r=olhoC('r',cD);OD.position.copy(cD);OD.scale.setScalar(r*1.0);
  const ey=(cE.y+cD.y)/2,ez=(cE.z+cD.z)/2; G.position.set(0,.18-ey,-ez+.83); let tp=0; for(let i=1;i<nS*3;i+=3) if(P[i]>tp)tp=P[i]; let lx=0; for(let i=0;i<nS;i++) if(P[i*3+1]>ey+.3)lx=Math.max(lx,P[i*3]); uCen.value.set(lx+.02,ey+.17,ez-.86); uTopo.value=tp-(ey+.17);
  for(const [q,n,p,a] of cil){for(let i=0;i<n;i++)for(let c=0;c<3;c++)p[i*3+c]=cur[q[i]*3+c];a.needsUpdate=true;} if(!soPisca){fazMapa();prende(cabelo);prende(barba);prende(velo);posAcess();} prende(sobr); }
function atualizaPele(){ const c=hx(TONS,S.tom),h={};c.getHSL(h);c.setHSL((h.h+(S.sub-.5)*.05+1)%1,clamp(h.s*(1+(S.sub-.5)*.3)*1.10,0,1),h.l); uP.uPele.value.copy(c); const I=IDD(S),id=I.id; c.lerp(new THREE.Color('#d9c6a6').multiplyScalar(mix(1,.35,S.tom)),I.velho*.16); uP.uPele.value.copy(c);
  {const l=uP.uLabio.value.copy(c),q=mix(.35,1,S.labio),e=S.tom;l.g*=mix(1,mix(.52,.66,e),q);l.b*=mix(1,mix(.60,.78,e),q);l.multiplyScalar(mix(.98,.90,S.labio)*(1-id*.08));}
  const pc=new THREE.Color(S.cabx||CAB[S.cab]),bc=pc.clone().lerp(new THREE.Color('#9b9894'),S.bgris*.7); uP.uPelo.value.copy(pc); uP.uBat.value.set(BATOM[S.batc]);uP.uSom.value.set(SOMB[S.somc]);
  const esc=1-S.tom; for(const k of ['man','sardas','sarea','stam','poros','oleo','olheira','pintas','vit','acne','bat','blush','sombra','delin','barba','cic','cicf'])Qs(k,S[k]); Qs('barba',S.barba*mix(.35,1,sm(17,27,S.idade)));Qs('olheira',clamp(S.olheira*mix(.6,1,sm(18,34,S.idade))+I.velho*.3,0,1.2));Qs('man',S.man+I.velho*.45);Qs('oleo',clamp(S.oleo+I.jovem*.12-I.velho*.22,0,1));Qs('pintas',clamp(S.pintas+I.velho*.3,0,1)); Qs('verm',S.verm*mix(.45,1.1,esc)); Qs('sol',clamp(S.sol*sm(20,40,S.idade)+id*id*.75,0,1)); Qs('grao',.15+id*.9+S.ruga*.25); Qs('raspa',S.corte===0?0:CORTES[S.corte].raspa??({4:.45,5:.5}[CORTES[S.corte].m]??.52));
  for(const [k,p] of [['lt',1],['lg',.8],['lo',1],['lb',.9],['ln',.9],['lm',.9],['lp',.9],['lab',.8]])Qs(k,clamp(S[k]*.9*sm(17,37,S.idade)+(k==='lp'||k==='lab'?id*id:Math.pow(id,1.2))*p*1.05,0,1.6));
  const ir=new THREE.Color(S.irisx||IRIS[S.iris]);ir.getHSL(h);ir.setHSL(h.h,clamp(h.s*mix(.4,1.5,S.isat),0,1),h.l);uO.uIris.value.copy(ir);uO.uPup.value=mix(.22,.56,S.pup);uO.uEsc.value=clamp(S.escl+I.velho*.25,0,1);uO.uArco.value=I.velho;Qs('sobd',S.sobr*(1-I.velho*.55));matC.uniforms.uCi.value=S.cilio; uR.uCor.value.set(S.rcorx||PANO[S.rcor]);uR.uTipo.value=S.roupa;
  cabelo.m.uniforms.uPelo.value.copy(pc);cabelo.m.uniforms.uPonta.value.set(S.pcorx||CAB[S.pcor]);cabelo.m.uniforms.uMec.value=S.ponta;cabelo.m.uniforms.uGris.value=Math.max(S.gris,I.gris); barba.m.uniforms.uPelo.value.copy(pc).lerp(uP.uPele.value,.28*(1-sm(.05,.35,S.bcomp)));barba.m.uniforms.uGris.value=Math.max(S.bgris*.9,clamp(I.gris*1.12,0,.95)); sobr.m.uniforms.uPelo.value.copy(pc).lerp(uP.uPele.value,.10);sobr.m.uniforms.uGris.value=sm(54,82,S.idade)*.8; }
// cada corte: modo de pentear, comprimentos e caráter do fio
const CORTES=[{n:'Careca'},{n:'Raspado',m:8,t:.035,l:.03,v:.9,w:.0026},{n:'Degradê',m:0,t:[.10,.34],l:[.02,.10],f:1,v:.42,g:.25,w:.0026,k:.42},{n:'Curto',m:0,t:[.12,.42],l:[.07,.24],f:.35,v:.42,g:.30,w:.0027,k:.45},{n:'Para trás',m:7,t:[.30,.75],l:[.06,.22],f:.5,v:.24,g:.12,w:.0030,k:.5},{n:'Topete',m:7,t:[.24,.52],l:[.03,.14],f:.9,v:.5,g:.04,w:.0030,k:.55},{n:'Moicano',m:8,t:[.22,.65],l:.02,v:.2,g:.04,w:.0040,k:.75,moi:1},{n:'Crespo curto',m:1,t:[.07,.20],l:[.04,.12],f:.6,v:.9,o:.8,c:24,w:.0030,k:.8,br:.45},{n:'Black power',m:1,t:[.26,.62],l:[.24,.58],v:1,o:.8,c:26,w:.0030,k:.7,br:.4},{n:'Cacheado',m:4,t:[.45,1.05],l:[.40,.95],v:.30,g:.62,o:.80,c:30,w:.0042,k:1.4,br:.8,g_:520,cr:1},{n:'Chanel',m:4,t:[.70,1.0],l:[.50,.72],v:.12,g:.85,w:.0050,k:.55},{n:'Longo',m:4,t:[.95,1.75],l:[.80,1.55],v:.10,g:.95,w:.0052,k:.6},{n:'Rabo de cavalo',m:5,t:[.5,1.5],l:.5,v:.25,w:.0056,k:.0,br:1.5,raspa:.92},{n:'Coque',m:5,t:.3,l:.3,v:.2,w:.0056,co:1,br:1.5,raspa:.92},{n:'Nagô',m:6,t:[.45,.75],l:[.40,.6],v:.02,g:.0,w:.0034,k:.30,br:.6,raspa:.10,rows:1}];
const lx=(a,x)=>Array.isArray(a)?mix(a[0],a[1],x):(a??0);
function pesoCab(i){ const c=CORTES[S.corte],w=aM[i*4+3]; if(w<=.35)return 0; const x=REST[i*3],y=REST[i*3+1],z=REST[i*3+2]; if(c.moi)return Math.abs(x)<.15?1:.30; if(c.rows){return 1;} return 1; }
let chM='',alfaV=.12; const pesoVelo=i=>{const x=Math.abs(REST[i*3]),y=REST[i*3+1],z=REST[i*3+2],o=Math.hypot((x-REF.olhoX)/.20,(y-REF.olhoY)/.13); if(z<.25||y<REF.queixo-.12||aM[i*4+3]>.25||ORE[i]>.6)return 0; return sm(1,1.35,o)*(1-aM[i*4])*(1-sm(.10,.0,x)*sm(REF.nzY-.25,REF.nzY,y)*sm(REF.nzY+.35,REF.nzY+.1,y)*.8)*(.55+.45*sm(.3,.6,x));};
function atualizaPelo(raiz){ const c=CORTES[S.corte],u=cabelo.m.uniforms,I=IDD(S); if(raiz){EF=0;CV=0;chM='';mascaras();planta(velo,pesoVelo,400);prende(velo);planta(cabelo,S.corte===0?()=>0:pesoCab,c.g_||(c.rows?260:700));planta(barba,i=>aM[i*4+2]>.08?aM[i*4+2]:0,500);planta(sobr,pesoSob,60);{const SS=REF.olhoY;for(let i=0;i<nS;i++)aS[i]=pesoSob(i);gSb.needsUpdate=true;}prende(cabelo);prende(barba);prende(sobr);}
  EF=I.entr;CV=S.corte?I.calv:0; {const k=[EF.toFixed(2),CV.toFixed(2),S.btipo,S.corte,S.linha].join();if(k!==chM){chM=k;mascaras();gM.needsUpdate=true;}}
  if(S.corte){ u.uEntr.value=EF;u.uCalv.value=CV;u.uRalo.value=I.ralo;u.uFit.value=c.cr?0:({0:.92,4:.95,5:1,6:1,7:.72}[c.m]??0)*(1-.4*sm(.4,1,S.onda));u.uEspe.value=c.m===4?.055:c.m===7?.03:.014; u.uModo.value=c.m;u.uLT.value=lx(c.t,S.comp);u.uLL.value=lx(c.l,S.lados);u.uFade.value=c.f||0;u.uVol.value=(c.v||0)*mix(.45,1.6,S.vol);u.uGrav.value=c.g||0;u.uOnda.value=(c.o||0)*mix(.7,1.2,S.onda)+(c.o?0:S.onda*1.25);u.uCres.value=c.c||mix(7,15,S.onda)*1;u.uLarg.value=c.w;u.uTufo.value=clamp((c.k||0)*mix(.35,1.35,S.mecha+.1),0,.97);u.uFriz.value=S.frizz*(c.cr?.22:c.m===1?.5:.6);u.uRisca.value=(S.risca-.5)*.62;u.uFranja.value=(c.m===0||c.m===4)?S.franja*(c.n==='Curto'||c.n==='Degradê'?.5:1):0;u.uCoque.value=c.co||0;u.uBrilho.value=c.br??1; const lon=(c.cr||c.m===1||c.rows||S.onda>.55)?fitaL:fita;if(cabelo.g.index!==lon.index){cabelo.g.index=lon.index;cabelo.g.setAttribute('position',lon.attributes.position);} cabelo.g.instanceCount=lon===fitaL?Math.floor(cabelo.n*(c.m===1?.75:.55)):cabelo.n; if(lon===fitaL&&!c.rows)u.uLarg.value*=1.3; } else cabelo.g.instanceCount=0; cabelo.me.visible=S.corte>0;
  const b=barba.m.uniforms;b.uLT.value=b.uLL.value=mix(.012,.46,S.bcomp*S.bcomp*.8+S.bcomp*.2);b.uVol.value=.42;b.uOnda.value=.35;b.uCres.value=8;b.uGrav.value=.35;b.uTufo.value=.35*sm(.1,.5,S.bcomp);b.uFriz.value=.35;b.uLarg.value=.0021;b.uBrilho.value=.6;barba.g.instanceCount=(S.barba<.22||S.bcomp<.06)?0:Math.floor(barba.n*sm(.2,.95,S.barba*mix(.35,1,sm(17,27,S.idade))));
  const s=sobr.m.uniforms;s.uLT.value=s.uLL.value=.062;s.uVol.value=.10;s.uOnda.value=.05;s.uGrav.value=0;s.uFriz.value=.1;s.uLarg.value=.0018;s.uBrilho.value=.35;s.uAlfa.value=.92;s.uSomb.value=.35;s.uLT.value=s.uLL.value=.062*(1+I.velho*(1-S.sexo)*.45);s.uFriz.value=.1+I.velho*.5;sobr.g.instanceCount=Math.floor(sobr.n*mix(.0,1,S.sobr)*(1-I.velho*mix(.15,.5,S.sexo)));
  folC.g.instanceCount=S.corte?Math.floor(cabelo.n*.5):0;folC.me.visible=S.corte>0&&c.m!==5;folB.g.instanceCount=S.barba>.05?Math.floor(barba.n*sm(.05,.95,S.barba*mix(.35,1,sm(17,27,S.idade)))):0;folS.g.instanceCount=sobr.g.instanceCount; const w=velo.m.uniforms;w.uLT.value=w.uLL.value=.050;w.uVol.value=.55;w.uGrav.value=.2;w.uFriz.value=.5;w.uLarg.value=.00085;w.uAlfa.value=alfaV=mix(.15,.10,S.tom);w.uBrilho.value=.5;w.uSomb.value=.2;w.uPelo.value.copy(uP.uPele.value).lerp(new THREE.Color(S.tom<.5?'#f0d9bd':'#a98a72'),.45);velo.g.instanceCount=velo.n; acessorios(); }
let sujo=true; const guarda=()=>{try{localStorage.setItem('ch-rosto3',JSON.stringify(S));}catch(e){}};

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
const P1=(k,n,m)=>({k,n,p:1,...m}); GR.Expressão=[{k:'expr',n:'Sério a sorrindo',a:-1,b:1,q:1},F('x_sobr','Sobrancelha, erguer'),{k:'x_aperta',n:'Olhos apertados',f:1,a:0},{k:'x_labio',n:'Lábios entreabertos',f:1,a:0},F('x_narina','Narinas abertas')]; GR.Formato.push({k:'asm',n:'Assimetria natural',p:1,q:1});
const ABAS={Rosto:null,Corpo:[P1('sexo','Traços: masculino a feminino',{q:1}),{k:'peso',n:'Peso',a:-1,b:1,q:1},{k:'musc',n:'Músculo',a:-1,b:1,q:1},P1('af','Origem africana',{q:1}),P1('as','Origem asiática',{q:1}),P1('eu','Origem europeia',{q:1})],
 Pele:[P1('tom','Tom de pele',{g:TONS}),P1('sub','Fundo: rosado a dourado'),P1('verm','Corado'),P1('man','Variação de cor'),P1('poros','Poros'),P1('oleo','Brilho'),P1('olheira','Olheira'),P1('labio','Cor dos lábios'),P1('sardas','Sardas'),P1('stam','Sardas, tamanho'),P1('sarea','Sardas, área'),P1('pintas','Pintas'),P1('sol','Manchas de sol'),P1('acne','Espinhas'),P1('vit','Vitiligo')],
 Marcas:[P1('lt','Linhas da testa'),P1('lg','Entre as sobrancelhas'),P1('lo','Pés de galinha',{q:0}),P1('lb','Sob os olhos',{q:1}),P1('ln','Bigode chinês',{q:1}),P1('lm','Canto da boca'),P1('lab','Em volta dos lábios'),P1('lp','Pescoço'),P1('ruga','Textura fina'),{k:'cic',n:'Cicatriz',o:['Nenhuma','Sobrancelha','Bochecha','Lábio','Queixo','Olho inteiro'],r:1},P1('cicf','Cicatriz, força')],
 Olhos:[{k:'iris',n:'Cor',c:IRIS,x:'irisx'},P1('isat','Intensidade da cor'),P1('pup','Pupila'),P1('escl','Vermelhidão'),P1('cilio','Cílios'),P1('sobr','Sobrancelha, densidade'),P1('sesp','Sobrancelha, espessura',{r:1}),P1('sarc','Sobrancelha, arco',{r:1}),P1('scor','Sobrancelha, comprimento',{r:1})],
 Cabelo:[{k:'corte',n:'Corte',o:CORTES.map(c=>c.n),r:1},{k:'cab',n:'Cor',c:CAB,x:'cabx'},P1('comp','Comprimento em cima'),P1('lados','Comprimento dos lados'),P1('vol','Volume'),P1('onda','Onda'),P1('mecha','Mechas marcadas'),P1('frizz','Frizz'),P1('franja','Franja'),P1('risca','Lado da risca'),P1('linha','Linha da testa',{r:1}),P1('entr','Entradas'),P1('calv','Tendência a calvície'),P1('gris','Grisalho'),P1('ponta','Pontas coloridas'),{k:'pcor',n:'Cor das pontas',c:CAB,x:'pcorx'}],
 Barba:[{k:'btipo',n:'Desenho',o:['Cheia','Cavanhaque','Bigode','Costeleta','Sem bigode','Mosca','Âncora'],r:1},P1('barba','Densidade'),P1('bcomp','Comprimento'),P1('bgris','Grisalha')],
 Maquiagem:[P1('bat','Batom'),{k:'batc',n:'Cor do batom',c:BATOM},P1('blush','Blush'),P1('sombra','Sombra'),{k:'somc',n:'Cor da sombra',c:SOMB},P1('delin','Delineado')],
 Estilo:[{k:'roupa',n:'Peça',o:['Camiseta','Regata','Gola alta','Camisa aberta','Moletom'],q:1},{k:'rcor',n:'Cor',c:PANO,x:'rcorx'},{k:'oculos',n:'Óculos',o:['Nenhum','Redondo','Quadrado','Escuro']},{k:'brinco',n:'Brinco',o:['Nenhum','Ponto','Argola','Argola grande']},{k:'corrente',n:'Corrente',o:['Nenhuma','Fina','Grossa']}]};
let aba='Rosto',grupo='Nariz',hist=[],fut=[]; const foto=()=>JSON.stringify(S); let ant=foto();
function marca(){const f=foto(); if(f!==ant){hist.push(ant);if(hist.length>80)hist.shift();fut=[];ant=f;guarda();} botoes();} function botoes(){$('#b-des').disabled=!hist.length;$('#b-ref').disabled=!fut.length;}
const ler=c=>c.f?(S.f[c.k]||0):S[c.k];
function pinta(e,c){const a=+e.min,b=+e.max,x=(e.value-a)/(b-a)*100,z=a<0?50:0; if(c.g) e.style.setProperty('--tr','linear-gradient(90deg,'+c.g.join(',')+')'); else e.style.setProperty('--tr',`linear-gradient(90deg,rgba(255,255,255,.17) ${Math.min(x,z)}%,#f5b800 ${Math.min(x,z)}% ${Math.max(x,z)}%,rgba(255,255,255,.17) ${Math.max(x,z)}%)`); const o=e.parentNode.querySelector('output'); if(o) o.textContent=c.k==='idade'?e.value:Math.round(e.value*100);}
function muda(c,x){ if(c.f){if(Math.abs(x)<.005)delete S.f[c.k];else S.f[c.k]=x;sujo=true;soP=false;} else {S[c.k]=x; if(c.q){sujo=true;soP=false;} if(c.k==='corte'){pisca=1;} atualizaPele(); atualizaPelo(!!c.r);} }
const bI=$('#i-idade'),pI=()=>{bI.value=S.idade;$('#n-idade').textContent=S.idade;bI.style.setProperty('--p',(S.idade-18)/62*100+'%');}; bI.oninput=()=>{S.idade=+bI.value;pI();sujo=true;soP=false;atualizaPele();atualizaPelo(false);}; bI.onchange=marca;
function painel(){ pI(); const d=$('#dir'); d.innerHTML=''; $('#abas').innerHTML=Object.keys(ABAS).map(a=>`<button role="tab" aria-selected="${a===aba}" data-a="${a}">${a}</button>`).join('');
  if(aba==='Rosto'){const c=document.createElement('div');c.className='chips';c.innerHTML=Object.keys(GR).map(g=>`<button aria-pressed="${g===grupo}" data-g="${g}">${g}</button>`).join('');d.append(c);}
  for(const c of aba==='Rosto'?GR[grupo]:ABAS[aba]){ if(c.t)continue; const w=document.createElement('div');
    if(c.c||c.o){w.innerHTML=`<div class="rot">${c.n}</div><div class="${c.c?'cores':'chips'}">`+(c.c||c.o).map((x,i)=>c.c?`<button aria-label="${c.n} ${i+1}" aria-pressed="${S[c.k]===i&&!S[c.x]}" data-i="${i}" style="background:${x}"></button>`:`<button aria-pressed="${S[c.k]===i}" data-i="${i}">${x}</button>`).join('')+(c.x?`<label class="livre" title="Escolher qualquer cor"><input type="color" value="${S[c.x]||c.c[S[c.k]]}" aria-label="${c.n}, qualquer cor"></label>`:'')+'</div>'; const ic=w.querySelector('input[type=color]'); if(ic){ic.oninput=()=>{S[c.x]=ic.value;atualizaPele();};ic.onchange=()=>{marca();painel();};} w.onclick=e=>{const b=e.target.closest('[data-i]');if(!b)return;if(c.x)delete S[c.x];muda(c,+b.dataset.i);marca();wom();painel();};}
    else {const a=c.a??(c.f&&!c.k.startsWith('f_')?-1:0),b=c.b??1,st=c.k==='idade'?1:.01; w.className='ct'; w.innerHTML=`<label for="i-${c.k}">${c.n}</label><output></output><input id="i-${c.k}" type="range" min="${a}" max="${b}" step="${st}" value="${ler(c)}">`; const i=w.querySelector('input'); pinta(i,c); i.oninput=()=>{muda(c,+i.value);pinta(i,c);}; i.onchange=marca; i.ondblclick=()=>{i.value=c.f?0:DEF[c.k];muda(c,+i.value);pinta(i,c);marca();};}
    d.append(w);} botoes(); }
$('#abas').onclick=e=>{const a=e.target.dataset.a;if(a){aba=a;wom();painel();vista(a);}};
$('#dir').addEventListener('click',e=>{const g=e.target.dataset&&e.target.dataset.g;if(g){grupo=g;wom();painel();vista(g);}});
function volta(de,pa){if(!de.length)return;pa.push(foto());S=JSON.parse(de.pop());ant=foto();tudo();wom();}
function tudo(){sujo=true;soP=false;atualizaPele();atualizaPelo(true);painel();guarda();}
$('#b-des').onclick=()=>volta(hist,fut);$('#b-ref').onclick=()=>volta(fut,hist);$('#b-zer').onclick=()=>{S=JSON.parse(JSON.stringify(DEF));marca();tudo();}; if(!CORTES[S.corte])S.corte=3;
let gira=0; $('#b-gir').onclick=()=>{gira=0;};
$('#b-sor').onclick=()=>{const R=Math.random,g=()=>(R()+R()+R()+R()-2)*.40,D=JSON.parse(JSON.stringify(DEF)); S=D; for(const [n,l] of Object.entries(GR)) if(n!=='Expressão') for(const c of l) if(c.f&&!/desvio|furo|covinha|marca_riso|bolsa/.test(c.k)){const x=c.k.startsWith('f_')?Math.max(0,g()*1.6-.25):g();if(Math.abs(x)>.04)S.f[c.k]=+x.toFixed(2);}
  const m=[Math.pow(R(),1.2),R()*.45,R()*1.1],sf=m[0]+m[1]+m[2];S.af=+(m[0]/sf).toFixed(2);S.as=+(m[1]/sf).toFixed(2);S.eu=+(m[2]/sf).toFixed(2);S.tom=clamp(.16+S.af*.76+(R()-.5)*.2,.03,1);S.sexo=R()<.5?R()*.1:.9+R()*.1;const F1=S.sexo>.5;S.idade=Math.round(19+Math.pow(R(),1.7)*56);S.peso=+(g()*1.1).toFixed(2);S.musc=+g().toFixed(2);S.asm=.3+R()*.5;S.sub=.3+R()*.5;S.verm=.3+R()*.5;S.man=.35+R()*.5;S.poros=.35+R()*.5;S.oleo=.2+R()*.5;S.olheira=R()*.6;S.pintas=R()*R()*.5;S.sardas=S.tom<.42&&R()<.35?.25+R()*.7:0;S.sarea=R();S.stam=R();S.acne=R()<.15?R()*.7:0;S.vit=R()<.04?.4+R()*.4:0;S.cic=R()<.12?1+Math.floor(R()*5):0;
  for(const k of ['lt','lg','lo','lb','ln','lm','lp','lab'])S[k]=R()*.35;S.cab=R()<.55?Math.floor(R()*2):R()<.75?2+Math.floor(R()*2):4+Math.floor(R()*4);if(S.af>.5)S.cab=Math.floor(R()*3);S.iris=R()<.72?Math.floor(R()*2):2+Math.floor(R()*5);const cr=S.af>.42;const L=F1?(cr?[7,8,9,12,13,14,9]:[9,10,11,11,12,13]):(cr?[1,2,7,7,14,0,8]:[1,2,3,3,4,5,0]);S.corte=L[Math.floor(R()*L.length)];for(const k of ['comp','lados','vol','onda','frizz','mecha','franja','risca'])S[k]=R();S.vol=.25+R()*.5;S.frizz*=.6;S.linha=.45+R()*.35;S.entr=F1?0:R()*.3;S.calv=R();S.sobr=.4+R()*.5;S.sesp=F1?.2+R()*.4:.35+R()*.5;S.sarc=R();S.barba=F1?0:R()*.95;S.bcomp=R()*R()*.6;S.btipo=R()<.55?0:Math.floor(R()*7);if(F1&&R()<.5){S.bat=.4+R()*.5;S.batc=Math.floor(R()*BATOM.length);S.delin=R()*.8;S.blush=R()*.5;S.cilio=.7;}
  S.oculos=R()<.2?1+Math.floor(R()*2):0;S.brinco=R()<(F1?.6:.12)?1+Math.floor(R()*3):0;S.corrente=R()<.18?1+Math.floor(R()*2):0;S.roupa=Math.floor(R()*5);S.rcor=Math.floor(R()*PANO.length);marca();tudo();};
{const b=$('#b-ant'),de=()=>{antes=true;sujo=true;},so=()=>{if(antes){antes=false;sujo=true;}};b.onpointerdown=de;addEventListener('pointerup',so);b.onkeydown=e=>{if(e.key===' '||e.key==='Enter')de();};b.onkeyup=so;} let antes=false;
let ac; function wom(){try{ac=ac||new AudioContext();const t=ac.currentTime,o=ac.createOscillator(),g=ac.createGain();o.frequency.setValueAtTime(166,t);o.frequency.exponentialRampToValueAtTime(122,t+.1);g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(.05,t+.02);g.gain.exponentialRampToValueAtTime(.0001,t+.22);o.connect(g);g.connect(ac.destination);o.start(t);o.stop(t+.25);}catch(e){}}

/* ---------- câmera e mão ---------- */
const V={a:-.38,e:.02,d:9.3,y:.06,x:0},A={...V}; const VIS={Rosto:[9.3,.06],Pele:[6.6,0],Marcas:[6.6,.05],Olhos:[4.9,.12],Barba:[6.6,-.25],Maquiagem:[5.8,0],Estilo:[9.8,-.32],Cabelo:[9.6,.10],Corpo:[10.2,-.35],Expressão:[7,0],Sobrancelha:[4.8,.2],Nariz:[4.8,0],Boca:[4.6,-.24],Queixo:[5.8,-.35],Orelha:[5.4,.05,-1.25],Testa:[6.2,.35],Bochecha:[5.6,-.05],Formato:[9.3,.06],Pescoço:[7,-.6]};
function vista(k){const q=VIS[k];if(!q)return;A.d=q[0];A.y=q[1];if(q[2]!==undefined)A.a=q[2];else if(Math.abs(A.a)>.9)A.a=-.32;}
const ray=new THREE.Raycaster(),mp=new THREE.Vector2(9,9); let reg=-1,puxa=null,olhar=new THREE.Vector2();
function toca(ev){const r=cv.getBoundingClientRect();mp.set((ev.clientX-r.left)/r.width*2-1,-(ev.clientY-r.top)/r.height*2+1);cam.setViewOffset&&0;ray.setFromCamera(mp,cam);const h=ray.intersectObject(corpo,false)[0];if(!h)return -1;const w=new Float32Array(NR);for(const i of [h.face.a,h.face.b,h.face.c])for(let k=0;k<NR;k++)w[k]+=rm[i*NR+k];let b=-1,m=90;for(let k=0;k<NR;k++)if(w[k]>m){m=w[k];b=k;}toca.lado=Math.sign(G.worldToLocal(h.point.clone()).x)||1;return b;}
function acende(k){if(k===reg)return;reg=k;cv.classList.toggle('reg',k>=0);if(k>=0){for(let i=0;i<nS;i++)aHi[i]=sm(60,220,rm[i*NR+k]);gH.needsUpdate=true;} alvoHi=k>=0?1:0; const n=k>=0?NOME[H.reg[k]]:''; $('#dica').innerHTML=n?`<b>${n}</b> · arraste para mudar, role para o tamanho`:'Arraste uma parte do rosto. Arraste o fundo para girar.';} let alvoHi=0;
const soma1=(t,d)=>{const l=Array.isArray(t)?(typeof t[1]==='number'?[[t[0],t[1]]]:t.map(x=>[x,1])):[[t,1]];for(const [k,s] of l){const x=clamp((S.f[k]||0)+d*s,-1,1);if(Math.abs(x)<.004)delete S.f[k];else S.f[k]=x;}sujo=true;soP=false;};
let cY=0,cX=0,psA=.38,peA=.02; const mA={x:0,v:0},mB={x:0,v:0},mE={x:0,v:0};
let mov=null; cv.addEventListener('pointermove',e=>{olhar.set(e.clientX/innerWidth*2-1,-(e.clientY/innerHeight*2-1)); if(puxa){const dx=e.clientX-puxa.x,dy=e.clientY-puxa.y;puxa.x=e.clientX;puxa.y=e.clientY; if(puxa.r<0){A.a-=dx*.0065;A.e=clamp(A.e+dy*.004,-.5,.6);V.a=A.a;V.e=A.e;} else {const m=MAO[H.reg[puxa.r]],z=170*8/V.d;soma1(m[0],dx*puxa.l*Math.sign(Math.cos(V.a))/z);soma1(m[1],-dy/z);sincroniza();}} else mov=e;});
cv.addEventListener('pointerdown',e=>{const r=toca(e);puxa={x:e.clientX,y:e.clientY,r,l:toca.lado};cv.setPointerCapture(e.pointerId);cv.classList.add('pega');if(r>=0){const g=MAO[H.reg[r]][3];if(aba!=='Rosto'||g!==grupo){aba='Rosto';grupo=g;painel();}wom();}});
const solta=()=>{if(puxa){puxa=null;cv.classList.remove('pega');marca();}}; cv.addEventListener('pointerup',solta);cv.addEventListener('pointercancel',solta);cv.addEventListener('pointerleave',()=>{mov=null;if(!puxa)acende(-1);});
let tw=0; cv.addEventListener('wheel',e=>{e.preventDefault();if(reg>=0&&!e.ctrlKey){soma1(MAO[H.reg[reg]][2],-Math.sign(e.deltaY)*.05);sincroniza();clearTimeout(tw);tw=setTimeout(marca,350);}else A.d=clamp(A.d*(1+Math.sign(e.deltaY)*.07),3.2,13);},{passive:false});
function sincroniza(){if(aba!=='Rosto')return;for(const c of GR[grupo]){const i=document.getElementById('i-'+c.k);if(i){i.value=ler(c);pinta(i,c);}}}
function tam(){const w=innerWidth,h=innerHeight;R.setPixelRatio(Math.min(devicePixelRatio,1.75));R.setSize(w,h,false);cam.aspect=w/h;const cel=w<=760;cam.setViewOffset(w,h,cel?0:w*.045,cel?h*.18:0,w,h);cam.updateProjectionMatrix();} addEventListener('resize',tam);

let ult=0,pisca=3,pt=-1,soP=false,sac=0,sx=0,sy=0; const calmo=matchMedia('(prefers-reduced-motion:reduce)').matches;
function quadro(t){ const dt=clamp((t-ult)/1000||0,0,.05);ult=t;const k=1-Math.exp(-dt*7);for(const q in V)V[q]+=(A[q]-V[q])*k; {const s=S.expr||0;EX.s=s*.8;EX.a=Math.max(0,s)*.28;EX.b=0; if(!calmo){pisca-=dt;if(pisca<0&&pt<0){pt=0;pisca=2.2+Math.random()*4;} if(pt>=0){pt+=dt;const u=pt/.22;EX.p=u<.4?sm(0,.4,u):1-sm(.4,1,u);if(u>=1){EX.p=0;pt=-1;}EX.p=clamp(EX.p,0,1);if(!puxa&&!sujo){sujo=true;soP=true;}}}}
  if(sujo){sujo=false;const sp=soP&&pt>=0&&!antes;soP=false;atualizaForma(antes?{...DEF,sexo:S.sexo,idade:S.idade}:S,sp);} if(mov&&!puxa){acende(toca(mov));mov=null;} {const h=uP.q.value,i=QS.indexOf('hi');h[i]+=((puxa&&puxa.r>=0?.35:alvoHi)-h[i])*k;}
  if(!puxa||puxa.r<0){cY+=(olhar.x*.11-cY)*k*.5;cX+=(-olhar.y*.05-cX)*k*.5;} let gy0=0; if(gira>=0){gira+=dt;const u=gira/2.6;gy0=Math.sin(u*Math.PI*4)*.62*sm(0,.08,u)*sm(1,.72,u);if(u>=1)gira=-1;}
  const ry=(calmo?0:Math.sin(t*.00055)*.012+cY)+gy0,rx=calmo?0:Math.sin(t*.0009)*.006+cX;G.rotation.set(rx,ry,0);
  if(dt>0){ const ps=ry-V.a,d=clamp(ps-psA,-.5,.5),de=clamp(rx+V.e-peA,-.3,.3);psA=ps;peA=rx+V.e; if(!calmo){ for(let q=0;q<2;q++){const h=dt/2; for(const [o,K,C,i] of [[mA,130,11,d],[mB,46,4.6,d],[mE,60,6,de]]){o.x=clamp(o.x-i*.5,-1.15,1.15);o.v+=(-K*o.x-C*o.v)*h;o.x+=o.v*h;} } DIN.uGA.value=mA.x;DIN.uGB.value=mB.x*1.15;DIN.uLin.value.set(0,-Math.abs(mE.x)*.1,-mE.x*.9);DIN.uT.value=t*.001; } } sac-=dt;if(sac<0&&!calmo){sac=.35+Math.random()*1.9;const g=Math.random()<.22?.13:.035;sx=(Math.random()-.5)*g*2;sy=(Math.random()-.5)*g;} const gx=clamp(olhar.x*.5+(V.a-ry)*.75+sx,-.45,.45),gy=clamp(olhar.y*.22+V.e*.6+sy,-.24,.24);for(const o of [OE,OD]){const ks=1-Math.exp(-dt*34);o.rotation.y+=(gx-o.rotation.y)*ks;o.rotation.x+=(-gy-o.rotation.x)*ks;}
  velo.m.uniforms.uAlfa.value=alfaV*sm(10.5,5,V.d); cam.position.set(Math.sin(V.a)*Math.cos(V.e)*V.d,Math.sin(V.e)*V.d+V.y,Math.cos(V.a)*Math.cos(V.e)*V.d);cam.lookAt(0,V.y,0);R.render(cena,cam); if(!window.PARADO)requestAnimationFrame(quadro);}
tam();mascaras();atualizaPele();atualizaPelo(true);atualizaForma();painel();acende(0);acende(-1);
window.PJ={EX,forma:()=>atualizaForma(S,true),DIN,mA,mB,fazMapa,velo,get S(){return S;},set(o){const f=o.f;S={...S,...o,f:f||S.f};tudo();},vista,A,V,quadro,cabelo,barba,R,toca,mede(){const a=performance.now();for(let i=0;i<20;i++)atualizaForma();return (performance.now()-a)/20;}};
requestAnimationFrame(t=>{quadro(t);$('#carga').classList.add('fim');});
