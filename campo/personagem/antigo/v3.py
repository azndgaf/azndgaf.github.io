j=open('rosto-v2.js').read()
def r(a,b,n=1):
    global j
    assert j.count(a)>=1,('FALTA',a[:100]); j=j.replace(a,b)
def corta(a,b,novo):
    global j
    i=j.index(a); k=j.index(b,i); j=j[:i]+novo+j[k:]
# ================= idade
r("entr:.2,cab:1","entr:.1,calv:.45,cab:1")
r("let S=JSON.parse(JSON.stringify(DEF));","""let S=JSON.parse(JSON.stringify(DEF));
// tudo que a idade mexe sai daqui: 0 a 1 em cada frente
let EF=0,CV=0; const IDD=st=>{const a=st.idade,h=1-st.sexo; return {jovem:1-sm(18,29,a),meia:sm(30,52,a),velho:sm(48,80,a),id:sm(34,80,a),entr:clamp(st.entr+h*(st.calv??.45)*1.15*sm(26,66,a),0,1.15),calv:clamp(h*((st.calv??.45)*1.6-.35)*sm(34,72,a)+(1-h)*.12*sm(60,80,a),0,1),ralo:sm(42,82,a)*mix(.42,.30,st.sexo),gris:clamp(Math.pow(sm(33,76,a),1.25)*.98,0,1)};};""")
r("  if(st.idade>45) soma(ALVO.cab_velho[1],sm(45,80,st.idade)*.35);","""  {const I=IDD(st),q=(k,x)=>{if(Math.abs(x)>.004)soma(ALVO[k]&&ALVO[k][x<0?0:1],Math.abs(x));}; q('cab_velho',I.velho*.35-I.jovem*.18);q('nariz_tam',I.velho*.16);q('nariz_ponta_alt',-I.velho*.22);q('orelha_tam',I.velho*.32-I.jovem*.06);q('orelha_lobo',I.velho*.5);q('labio_cima_vol',-I.velho*.42+I.jovem*.12);q('labio_baixo_vol',-I.velho*.30+I.jovem*.10);q('boca_cantos',-I.velho*.22);q('olho_fundo',-I.velho*.20);q('olho_abre',-I.velho*.16);q('papada',I.meia*.12+I.velho*.30);q('boch_vol',I.jovem*.14-I.velho*.22);q('testa_temp',-I.velho*.22);q('cab_gord',I.jovem*.10);}""")
r("soma(ALVO.olho_bolsa[1],(st.lb||0)*.7)","soma(ALVO.olho_bolsa[1],(st.lb||0)*.7*sm(17,36,st.idade)+sm(44,78,st.idade)*.55)")
r("soma(ALVO.marca_riso[1],clamp((st.ln||0)*.55,0,1))","soma(ALVO.marca_riso[1],clamp((st.ln||0)*.55*sm(17,36,st.idade)+sm(38,72,st.idade)*.55,0,1))")
r("+S.entr*.10*sm(.12,.0,x)*0; const entrada=S.entr*(.05+.30*Math.exp(-(((x-.36)/.13)**2)));","; const entrada=EF*(.06+.34*Math.exp(-(((x-.36)/.14)**2))+.10*EF);")
r("cab=sm(-.03,.07,dh)*(1-ore);","cor=Math.exp(-((x/.40)**2+((z-.12)/.42)**2+((y-REF.topo)/.40)**2)), cab=sm(-.03,.07,dh)*(1-ore)*(1-.88*clamp(CV*cor*1.25,0,1));")
# ================= mapa do crânio
r("const LUZ={uCentro:uCen,uTopo,","""// mapa do raio real da cabeça, do pescoço e do peito: o cabelo assenta nele em vez de numa bola
const MW=96,MH=64,mF=new Float32Array(MW*MH),mH=new Uint16Array(MW*MH),mT=new THREE.DataTexture(mH,MW,MH,THREE.RedFormat,THREE.HalfFloatType); mT.wrapS=THREE.RepeatWrapping;mT.minFilter=mT.magFilter=THREE.LinearFilter;
function fazMapa(){ mF.fill(0); const c=uCen.value,sp=(u,r,a,b,x)=>{const i=Math.floor(u),k=Math.floor(r);for(let q=0;q<2;q++)for(let w=0;w<2;w++){const l=k+w;if(l<a||l>b)continue;const o=l*MW+((i+q)%MW+MW)%MW;if(x>mF[o])mF[o]=x;}};
  for(let i=0;i<nS;i++){ if(ORE[i]>.3)continue; const x=P[i*3]-c.x*0,y=P[i*3+1]-c.y,z=P[i*3+2]-c.z,l=Math.hypot(x,y,z),el=Math.asin(y/l); if(el>-.66&&l<1.7)sp((Math.atan2(x,z)/6.28318+.5)*MW-.5,(el+.6)/2.1708*31,0,31,l); if(y<.12&&y>-2.35){const w=z+.10;sp((Math.atan2(x,w)/6.28318+.5)*MW-.5,32+(y+2.2)/2.2*31,32,63,Math.hypot(x,w));} }
  for(let t=0;t<14;t++){let f=0;for(let k=0;k<MH;k++)for(let i=0;i<MW;i++){const o=k*MW+i;if(mF[o])continue;const lo=k<32?0:32,hi=k<32?31:63;let s=0,n=0;for(const q of [k*MW+(i+1)%MW,k*MW+(i+MW-1)%MW,k>lo?o-MW:-1,k<hi?o+MW:-1])if(q>=0&&mF[q]>0){s+=mF[q];n++;}if(n){mF[o]=-s/n;f=1;}}for(let o=0;o<mF.length;o++)if(mF[o]<0)mF[o]=-mF[o];if(!f)break;}
  for(let k=0;k<MH;k++){let a=mF[k*MW+MW-1];const p0=mF[k*MW];for(let i=0;i<MW;i++){const o=k*MW+i,b=mF[o],d=i<MW-1?mF[o+1]:p0;const m=Math.max(b,(a+2*b+d)/4);a=b;mH[o]=THREE.DataUtils.toHalfFloat(m);}} mT.needsUpdate=true; }
const DIN={uGA:{value:0},uGB:{value:0},uT:{value:0},uLin:{value:new THREE.Vector3()}};
const LUZ={uCentro:uCen,uTopo,uMapa:{value:mT},...DIN,""")
# ================= fios
r("attribute vec3 gR;uniform float uLT","attribute vec3 gR;attribute float aF;uniform sampler2D uMapa;uniform vec3 uLin;uniform float uGA,uGB,uT,uMob,uFit,uEspe,uEntr,uCalv,uRalo,uTopoR,uLT")
r("if(uModo==6){vec3 c=vec3(0.,uCentro.y,uCentro.z),r=vec3(uCentro.x,uTopo+.02,uCentro.x*1.30);p=c+normalize((p-c)/r)*r*max(length((raiz-c)/r),.9);} if(uModo==6) p+=n*(.020+.014*abs(sin(t*26.+gR.x*9.)));\n","\n")
i=j.index(" if((uModo<2||uModo==4||uModo==7)&&L>.16){"); k=j.index("\n vec4 mv=modelViewMatrix",i); velho=j[i:k]
q0=velho.index("  if(uModo==4&&gF<.5){"); m4=velho[q0:].rstrip(); assert m4.endswith('} }'); m4=m4[:-2].rstrip()
# pescoço agora vem do mapa
a=m4.index("float pe=smoothstep"); b=m4.index("float fr=smoothstep"); m4=m4[:a]+m4[b:]
j=j[:i]+j[k+1:]
r("void main(){ vec3 n=normalize(nor); float x=rr.x,y=rr.y,z=rr.z; gF=","""float q2(float x){return x*x;}
float raioS(vec3 d){ return texture2D(uMapa,vec2(atan(d.x,d.z)*.15915494+.5,(clamp((asin(clamp(d.y,-1.,1.))+.6)/2.1708,0.,1.)*31.+.5)/64.)).r; }
float raioC(vec2 d,float y){ return texture2D(uMapa,vec2(atan(d.x,d.y)*.15915494+.5,(32.5+clamp((y+2.2)/2.2,0.,1.)*31.)/64.)).r; }
// assenta o fio na cabeça de verdade e não deixa atravessar rosto, pescoço nem peito
vec3 assenta(vec3 p,float t,float L){ vec3 c=vec3(0.,uCentro.y,uCentro.z),q=p-c; float l=max(length(q),.02),se=q.y/l,esp=smoothstep(0.,.10,t)*(.007+uEspe*rnd.z);
 vec3 qa=q,qb=q; float me=smoothstep(-.62,-.36,se);
 if(me>0.){ float R=raioS(q/l),s=max(1.,(R+esp)/l),h=esp+(uModo==5?.02:L*uVol*.95)*(t-.45*t*t)+(gF>.5?.02*t+.045*t*rnd.x:0.); if(uModo==6) h=.016+.018*abs(sin(t*24.+gR.x*9.))*smoothstep(0.,.08,t); float fi=uFit*smoothstep(-.42,.02,se)*smoothstep(0.,.05,t); if(uModo==5) fi*=1.-smoothstep(.37,.46,t); qa*=mix(s,(R+h)/l,fi); }
 if(me<1.){ vec2 w=q.xz+vec2(0.,.10); float rh=max(length(w),.03),Rc=min(raioC(w/rh,q.y),.96); if(rh<Rc+esp) qb.xz=w*(Rc+esp)/rh-vec2(0.,.10); }
 q=mix(qb,qa,me);
 return c+q; }
// inércia: a ponta chega depois da raiz
vec3 balanca(vec3 p,float t,float L){ float m=uModo==5?q2(max(0.,(t-.40)/.60))*1.15:min(1.05,L*.95)*t*t; m*=uMob*(.70+.60*rnd.y); if(uModo==1) m*=.40; if(uModo==6||m<.0005) return p; vec3 q=p-vec3(0.,uCentro.y,uCentro.z); float a=mix(uGA,uGB,t)*m,co=cos(a),si=sin(a); q.xz=vec2(q.x*co+q.z*si,-q.x*si+q.z*co)*(1.+min(.22,abs(uGB)*.30)*m); q.y+=abs(a)*.16*L; q+=uLin*m; q.x+=sin(uT*1.25+gR.x*6.28+p.y*2.1)*.010*m; q.z+=cos(uT*.95+gR.y*6.28+p.y*1.7)*.008*m; return q+vec3(0.,uCentro.y,uCentro.z); }
vec3 ponto(float t,vec3 n,vec3 dir,vec3 b,float L){ vec3 p=curva(t,n,dir,b,L),c=vec3(0.,uCentro.y,uCentro.z); float x=rr.x;
"""+m4+"""
 if(uModo==2||uModo==3) return p; return assenta(balanca(p,t,L),t,L); }
void main(){ vec3 n=normalize(nor); float x=rr.x,y=rr.y,z=rr.z; gF=""")
r("float t=position.y; vec3 p=curva(t,n,dir,b,L),p2=curva(min(t+.05,1.06),n,dir,b,L)","""float fin=1.; if(uModo!=2&&uModo!=3){ float ax=abs(x),rec=uEntr*(.06+.34*exp(-q2((ax-.36)/.14))+.10*uEntr)*smoothstep(.68,.44,ax)*smoothstep(.90,1.06,z),cor=exp(-(q2(x/.40)+q2((z-.12)/.42)+q2((y-uTopoR)/.40)));
  if((uModo==4&&y<uOY-.10&&z<.85)||aF<rec+(rnd.z-.5)*.12*min(1.,uEntr*2.)||rnd.x<uCalv*cor*1.25||fract(rnd.y*7.31+rnd.z)<uRalo*smoothstep(uOY+.2,uOY+.6,y)){gl_Position=vec4(2.,2.,2.,1.);return;}
  float pel=smoothstep(rec-.03,rec+.12,aF); L*=mix(mix(.30,1.,step(.6,rnd.w)),1.,pel); fin=mix(.55,1.,pel)*(1.-.30*uRalo); }
 float t=position.y; vec3 p=ponto(t,n,dir,b,L),p2=ponto(min(t+.05,1.06),n,dir,b,L)""")
r("mv.xyz+=lado*position.x*uLarg*","mv.xyz+=lado*position.x*uLarg*fin*")
r("['gOff',3],['gR',3]]","['gOff',3],['gR',3],['aF',1]]")
r("uMec:0,uSomb:1})","uMec:0,uSomb:1,uMob:1,uFit:0,uEspe:.012,uEntr:0,uCalv:0,uRalo:0,uTopoR:REF.topo})")
r("T.A.rr.array[i*3+j]=REST[A+j]*(1-a-b)+REST[Bb+j]*a+REST[C+j]*b;}","T.A.rr.array[i*3+j]=REST[A+j]*(1-a-b)+REST[Bb+j]*a+REST[C+j]*b; const q=T.A.rr.array;T.A.aF.array[i]=T.m.uniforms.uModo.value===2||T.m.uniforms.uModo.value===3?1:q[i*3+1]-linhaCab(q[i*3],q[i*3+2],0)+Math.sin(q[i*3]*61+q[i*3+2]*47)*.010;} T.A.aF.needsUpdate=true;")
r("const cabelo=tufo(44000,0,4),barba=tufo(20000,2,2),sobr=tufo(1700,3,2);","const cabelo=tufo(48000,0,4),barba=tufo(20000,2,2),sobr=tufo(1700,3,2),velo=tufo(15000,2,1);")
# ================= forma: piscada barata
r("function atualizaForma(st=S){","function atualizaForma(st=S,soPisca=false){")
r("prende(cabelo);prende(barba);prende(sobr);posAcess(); }","if(!soPisca){fazMapa();prende(cabelo);prende(barba);prende(velo);posAcess();} prende(sobr); }")
r("if(!puxa)sujo=true;}}}","if(!puxa&&!sujo){sujo=true;soP=true;}}}}")
r("  if(sujo){sujo=false;atualizaForma(antes?{...DEF,sexo:S.sexo,idade:S.idade}:S);}","  if(sujo){sujo=false;const sp=soP&&pt>=0&&!antes;soP=false;atualizaForma(antes?{...DEF,sexo:S.sexo,idade:S.idade}:S,sp);}")
r("let ult=0,pisca=3,pt=-1;","let ult=0,pisca=3,pt=-1,soP=false;")
r("else S.f[c.k]=x;sujo=true;} else {S[c.k]=x; if(c.q)sujo=true;","else S.f[c.k]=x;sujo=true;soP=false;} else {S[c.k]=x; if(c.q){sujo=true;soP=false;}")
r("else S.f[k]=x;}sujo=true;};","else S.f[k]=x;}sujo=true;soP=false;};")
r("function tudo(){sujo=true;","function tudo(){sujo=true;soP=false;")
# ================= atualizaPelo
r("function atualizaPelo(raiz){ const c=CORTES[S.corte],u=cabelo.m.uniforms; if(raiz){mascaras();gM.needsUpdate=true;","let chM=''; const pesoVelo=i=>{const x=Math.abs(REST[i*3]),y=REST[i*3+1],z=REST[i*3+2],o=Math.hypot((x-REF.olhoX)/.20,(y-REF.olhoY)/.13); if(z<.25||y<REF.queixo-.12||aM[i*4+3]>.25||ORE[i]>.6)return 0; return sm(1,1.35,o)*(1-aM[i*4])*(1-sm(.10,.0,x)*sm(REF.nzY-.25,REF.nzY,y)*sm(REF.nzY+.35,REF.nzY+.1,y)*.8)*(.55+.45*sm(.3,.6,x));};\nfunction atualizaPelo(raiz){ const c=CORTES[S.corte],u=cabelo.m.uniforms,I=IDD(S); if(raiz){EF=0;CV=0;chM='';mascaras();planta(velo,pesoVelo,400);prende(velo);")
r("prende(cabelo);prende(barba);prende(sobr);}\n  if(S.corte){","prende(cabelo);prende(barba);prende(sobr);}\n  EF=I.entr;CV=S.corte?I.calv:0; {const k=[EF.toFixed(2),CV.toFixed(2),S.btipo,S.corte,S.linha].join();if(k!==chM){chM=k;mascaras();gM.needsUpdate=true;}}\n  if(S.corte){ u.uEntr.value=EF;u.uCalv.value=CV;u.uRalo.value=I.ralo;u.uFit.value=c.cr?.30:({0:.92,4:.95,5:1,6:1,7:.72}[c.m]??0)*(1-.4*sm(.4,1,S.onda));u.uEspe.value=c.m===4?.055:c.m===7?.03:.014;")
r("sobr.g.instanceCount=Math.floor(sobr.n*mix(.0,1,S.sobr));","s.uLT.value=s.uLL.value=.062*(1+I.velho*(1-S.sexo)*.45);s.uFriz.value=.1+I.velho*.5;sobr.g.instanceCount=Math.floor(sobr.n*mix(.0,1,S.sobr)*(1-I.velho*mix(.15,.5,S.sexo)));\n  const w=velo.m.uniforms;w.uLT.value=w.uLL.value=.050;w.uVol.value=.55;w.uGrav.value=.2;w.uFriz.value=.5;w.uLarg.value=.00085;w.uAlfa.value=mix(.34,.24,S.tom);w.uBrilho.value=.5;w.uSomb.value=.2;w.uPelo.value.copy(uP.uPele.value).lerp(new THREE.Color(S.tom<.5?'#f0d9bd':'#a98a72'),.45);velo.g.instanceCount=velo.n;")
r("Math.floor(barba.n*sm(.2,.95,S.barba))","Math.floor(barba.n*sm(.2,.95,S.barba*mix(.35,1,sm(17,27,S.idade))))")
# ================= pele: idade
r("const id=sm(38,80,S.idade);","const I=IDD(S),id=I.id; c.lerp(new THREE.Color('#d9c6a6').multiplyScalar(mix(1,.35,S.tom)),I.velho*.16); uP.uPele.value.copy(c);")
r("Qs('verm',S.verm*mix(.45,1.1,esc));","Qs('barba',S.barba*mix(.35,1,sm(17,27,S.idade)));Qs('olheira',clamp(S.olheira*mix(.6,1,sm(18,34,S.idade))+I.velho*.3,0,1.2));Qs('man',S.man+I.velho*.45);Qs('oleo',clamp(S.oleo+I.jovem*.12-I.velho*.22,0,1));Qs('pintas',clamp(S.pintas+I.velho*.3,0,1)); Qs('verm',S.verm*mix(.45,1.1,esc));")
r("Qs('sol',clamp(S.sol+id*.45,0,1))","Qs('sol',clamp(S.sol*sm(20,40,S.idade)+id*id*.75,0,1))")
r("Qs(k,clamp(S[k]*.9+id*p*.85,0,1.5));","Qs(k,clamp(S[k]*.9*sm(17,37,S.idade)+(k==='lp'||k==='lab'?id*id:Math.pow(id,1.2))*p*1.05,0,1.6));")
r("uO.uEsc.value=S.escl;","uO.uEsc.value=clamp(S.escl+I.velho*.25,0,1);uO.uArco.value=I.velho;")
r("Math.max(S.gris,sm(45,85,S.idade)*.85*(S.gris<0?0:1))","Math.max(S.gris,I.gris)"); r("Math.max(S.bgris*.9,sm(42,80,S.idade)*.9)","Math.max(S.bgris*.9,clamp(I.gris*1.12,0,.95))"); r("sm(58,85,S.idade)*.6","sm(54,82,S.idade)*.8")
r("uEsc:{value:.25}};","uEsc:{value:.25},uArco:{value:0}};"); r("uniform float uPup,uEsc;","uniform float uPup,uEsc,uArco;")
r("vec3 co=mix(ir,esc,smoothstep(.95,1.09,r));","ir=mix(ir,vec3(.42,.46,.47),uArco*.55*smoothstep(.74,.90,r)*smoothstep(1.06,.95,r)); esc=mix(esc,esc*vec3(1.02,.95,.78),uArco*.7); vec3 co=mix(ir,esc,smoothstep(.95,1.09,r));")
# ================= pele: rede de sulcos e poros feita na placa de vídeo
r("const QS=","""const AZU=(()=>{ const fs=`varying vec2 u;uniform float uT;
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
const QS=""")
r("q:{value:new Float32Array(QS.length)}","tPor:{value:AZU[0]},tSul:{value:AZU[1]},q:{value:new Float32Array(QS.length)}")
r("attribute vec3 rest;attribute vec4 aM,aZ;attribute float aHi;varying vec3 vR;varying vec4 vM,vZ;varying float vHi;').replace('#include <begin_vertex>','#include <begin_vertex>\\nvR=rest;","attribute vec3 rest,nrest;attribute vec4 aM,aZ;attribute float aHi;varying vec3 vR,vN0;varying vec4 vM,vZ;varying float vHi;').replace('#include <begin_vertex>','#include <begin_vertex>\\nvR=rest;vN0=nrest;")
r("uniform mat3 normalMatrix;varying vec3 vR;varying vec4 vM,vZ;varying float vHi;float gLab,gFol,gH,gBat,gCic;","uniform mat3 normalMatrix;uniform sampler2D tPor,tSul;varying vec3 vR,vN0;varying vec4 vM,vZ;varying float vHi;float gLab,gFol,gH,gBat,gCic,gAlt,gPor,gOre;vec3 gGr;")
r("  float poro(vec3 p0","""  vec3 tresP(sampler2D tx,vec3 p,vec3 w,float s,inout float al,inout float po,float k){ vec4 a=texture2D(tx,p.zy*s),b=texture2D(tx,p.xz*s+.37),c=texture2D(tx,p.xy*s+.71); al+=k*(dot(w,vec3(a.b,b.b,c.b))-.6); po+=k*dot(w,vec3(a.a,b.a,c.a)); return k*2.*(w.x*vec3(0.,a.g-.5,a.r-.5)+w.y*vec3(b.r-.5,0.,b.g-.5)+w.z*vec3(c.r-.5,c.g-.5,0.)); }
  float poro(vec3 p0""")
r("   // relevo grande: linhas, espinhas, cicatriz","""   // relevo fino: poros onde a pele é oleosa, sulcos cruzados onde ela dobra
   { vec3 w=pow(abs(normalize(vN0)),vec3(4.));w/=w.x+w.y+w.z; float zp=q_poros*(.22+1.05*vZ.w+.35*vZ.z)*(1.-lb),zs=(.34+.95*q_grao)*(1.-.45*vZ.w)*(1.-lb*.8); gAlt=0.;gPor=0.; mat3 M=mat3(.96,.28,0.,-.28,.96,0.,0.,0.,1.); vec3 p1=M*p;
     gGr=(tresP(tPor,p1,w,1.75,gAlt,gPor,zp)+tresP(tSul,p1,w,2.9,gAlt,gPor,zs)*.75+tresP(tPor,p1.yxz,w.yxz,6.1,gAlt,gPor,.28).yxz*.6)*M; gGr*=.55+.9*vn(p*6.5); c*=1.+clamp(gAlt,-.5,.35)*.20; c*=1.-gPor*vec3(.20,.26,.28); }
   gOre=smoothstep(.72,.79,ax);
   // relevo grande: linhas, espinhas, cicatriz""")
i=j.index("   c*=1.-smoothstep(.35,.05,cel(mat3("); k=j.index("\n",i); j=j[:i]+j[k+1:]
r("+(vn(vR*38.)-.5)*.13+gFol*.12-gCic*.1;","+(vn(vR*38.)-.5)*.10-gAlt*.24+gPor*.25+gFol*.12-gCic*.1; roughnessFactor=clamp(roughnessFactor,.24,.95);")
i=j.index("   { float d=length(fwidth(vR)); float k=smoothstep"); k=j.index("`)",i)
j=j[:i]+"""   { vec3 g=normalMatrix*gGr; g-=normal*dot(g,normal); normal=normalize(normal-g*.62); if(gLab>.02){ float e=.0015,k=smoothstep(.020,.0030,length(fwidth(vR)))*gLab; float h0=poro(vR,1.,.2,0.); vec3 l=vec3(poro(vR+vec3(e,0,0),1.,.2,0.),poro(vR+vec3(0,e,0),1.,.2,0.),poro(vR+vec3(0,0,e),1.,.2,0.))-h0; l=normalMatrix*(l/e)*.0030; l-=normal*dot(l,normal); normal=normalize(normal-l*k*.6); } }"""+j[k:]
r("reflectedLight.directDiffuse+=directLight.color*wr*BRDF_Lambert(material.diffuseColor); }","reflectedLight.directDiffuse+=directLight.color*wr*BRDF_Lambert(material.diffuseColor); float at=clamp(.25-nl,0.,1.); reflectedLight.directDiffuse+=directLight.color*at*gOre*vec3(.62,.13,.06)*(.25+material.diffuseColor)*.55; }")
r("vec3 w=vec3(.36,.13,.07);","vec3 w=vec3(.19,.115,.085);")
r("const pele=new THREE.MeshPhysicalMaterial({roughness:.5,envMapIntensity:.8,specularIntensity:.5,sheen:.12,","const pele=new THREE.MeshPhysicalMaterial({roughness:.5,envMapIntensity:.8,specularIntensity:.62,clearcoat:.16,clearcoatRoughness:.30,sheen:.12,")
r("  .replace('#include <aomap_fragment>',`{","  .replace('#include <lights_physical_fragment>','#include <lights_physical_fragment>\\nmaterial.clearcoat*=clamp(q_oleo*1.6*(.25+1.1*vZ.w)*vM.y*(1.-gFol*.8),0.,1.);')\n  .replace('#include <aomap_fragment>',`{")
r("const gP=at('position',P,3","at('nrest',NR0,3); const gP=at('position',P,3")
# ================= painel, barra de idade e movimento
r("{k:'idade',n:'Idade',a:18,b:80,q:1},P1('sexo'","P1('sexo'")
r("P1('entr','Entradas',{r:1}),","P1('entr','Entradas'),P1('calv','Tendência a calvície'),")
r("function painel(){","const bI=$('#i-idade'),pI=()=>{bI.value=S.idade;$('#n-idade').textContent=S.idade;bI.style.setProperty('--p',(S.idade-18)/62*100+'%');}; bI.oninput=()=>{S.idade=+bI.value;pI();sujo=true;soP=false;atualizaPele();atualizaPelo(false);}; bI.onchange=marca;\nfunction painel(){ pI();")
r("$('#b-sor').onclick=","let gira=-1; $('#b-gir').onclick=()=>{gira=0;};\n$('#b-sor').onclick=")
r("S.entr=F1?0:R()*sm(25,60,S.idade);","S.entr=F1?0:R()*.3;S.calv=R();")
r("  const ry=calmo?0:Math.sin(t*.00055)*.012;G.rotation.set(calmo?0:Math.sin(t*.0009)*.006,ry,0);","""  if(!puxa||puxa.r<0){cY+=(olhar.x*.11-cY)*k*.5;cX+=(-olhar.y*.05-cX)*k*.5;} let gy0=0; if(gira>=0){gira+=dt;const u=gira/2.6;gy0=Math.sin(u*Math.PI*4)*.62*sm(0,.08,u)*sm(1,.72,u);if(u>=1)gira=-1;}
  const ry=(calmo?0:Math.sin(t*.00055)*.012+cY)+gy0,rx=calmo?0:Math.sin(t*.0009)*.006+cX;G.rotation.set(rx,ry,0);
  if(dt>0){ const ps=ry-V.a,d=clamp(ps-psA,-.5,.5),de=clamp(rx+V.e-peA,-.3,.3);psA=ps;peA=rx+V.e; if(!calmo){ for(let q=0;q<2;q++){const h=dt/2; for(const [o,K,C,i] of [[mA,130,11,d],[mB,46,4.6,d],[mE,60,6,de]]){o.x=clamp(o.x-i*.5,-1.15,1.15);o.v+=(-K*o.x-C*o.v)*h;o.x+=o.v*h;} } DIN.uGA.value=mA.x;DIN.uGB.value=mB.x*1.15;DIN.uLin.value.set(0,-Math.abs(mE.x)*.1,-mE.x*.9);DIN.uT.value=t*.001; } }""")
r("let mov=null; cv.addEventListener","let cY=0,cX=0,psA=.38,peA=.02; const mA={x:0,v:0},mB={x:0,v:0},mE={x:0,v:0};\nlet mov=null; cv.addEventListener")
r("window.PJ={get S(){return S;},","window.PJ={EX,DIN,mA,mB,fazMapa,velo,get S(){return S;},")
r("vec3(.52,.51,.50)*(.75+.5*vRd.x),.92)","vec3(.33,.325,.32)*(.55+.75*vRd.x),.94)")
r("n:'Curto',m:0,t:[.12,.42],l:[.07,.24],f:.35,v:.26","n:'Curto',m:0,t:[.12,.42],l:[.07,.24],f:.35,v:.42"); r("f:1,v:.28,g:.25","f:1,v:.42,g:.25"); r("v:.14,g:.12,w:.0030","v:.24,g:.12,w:.0030")
r("w.uAlfa.value=mix(.34,.24,S.tom)","w.uAlfa.value=mix(.24,.18,S.tom)")
r("*smoothstep(c.y+.62,c.y+.30,p.y),li=","*smoothstep(c.y+.62,c.y+.30,p.y)*smoothstep(0.,.30,t),li=")
r("const dt=Math.min(.05,(t-ult)/1000||0);","const dt=clamp((t-ult)/1000||0,0,.05);"); r("let m=1e9,q=i<g?i:0;","let m=1e9,q=i;"); r("const t=gr[q]||[0,0,0];","const t=gr[q]||[rnd(),rnd(),rnd()];"); r("c.cr?.30:","c.cr?0:")
# fotografia
r("R.toneMapping=THREE.ACESFilmicToneMapping; R.toneMappingExposure=1.02;","R.toneMapping=THREE.AgXToneMapping; R.toneMappingExposure=1.16; cv.style.filter='contrast(1.10) saturate(1.09)';")
r("new THREE.DirectionalLight('#fff1e0',2.3); chave.position.set(-2.9,2.7,4.2);","new THREE.DirectionalLight('#fff3e4',3.5); chave.position.set(-3.6,3.0,3.3);")
r("new THREE.DirectionalLight('#ffb669',2.0); contra.position.set(3.6,1.6,-3.2);","new THREE.DirectionalLight('#ffd9b0',2.1); contra.position.set(3.8,2.2,-3.0);")
r("new THREE.DirectionalLight('#c6d8f2',.45)","new THREE.DirectionalLight('#cfdcf0',.22)")
r("frio.intensity=.8;","frio.intensity=1.0;")
r("cx('#ffb35a',3.2,","cx('#ffd2a0',2.6,"); r("cx('#fff1de',7,2.6,3.4,-4,2.6,4)","cx('#fff4e6',8,3.0,3.6,-4.4,2.8,3.2)"); r("cx('#bcd4ff',2.4,2,4,5,1,2.4)","cx('#c4d6f2',1.3,2,4,5,1,2.4)")
# rosto inicial com osso
r("const DEF={ruga:.4,sexo:0,idade:32,peso:0,musc:.1,af:.4,as:.12,eu:.48,f:{},","const DEF={ruga:.4,sexo:0,idade:34,peso:-.12,musc:.25,af:.36,as:.10,eu:.54,f:{cab_gord:-.35,boch_osso:.35,boch_vol:-.30,mand_ossos:.40,queixo_frente:.15,queixo_alt:.12,sobr_frente:.35,sobr_alt:-.18,olho_fundo:-.35,olho_abre:-.10,labio_cima_vol:-.25,labio_baixo_vol:-.20,boca_larg:.12,nariz_osso:.22,nariz_ponta_larg:-.18,testa_incl:.12,pesc_larg:.18},")
r("localStorage.getItem('ch-rosto2')","localStorage.getItem('ch-rosto3')"); r("localStorage.setItem('ch-rosto2'","localStorage.setItem('ch-rosto3'")
r("corte:3,comp:.45,lados:.35,vol:.45,onda:.2,","corte:3,comp:.85,lados:.35,vol:.6,onda:.35,"); r("barba:.45,bcomp:.08,","barba:.62,bcomp:.10,")
r("min(1.05,L*.95)*t*t; m*=","min(1.05,L*1.25+.04)*t*t; m*=")
r("clamp(h.s*(1+(S.sub-.5)*.3)*.94,0,1)","clamp(h.s*(1+(S.sub-.5)*.3)*1.10,0,1)")
r("c*=mix(vec3(1.),vec3(1.06,.90,.86),(smoothstep(.42,.62,m4)-.3)*.55*q_man);","c*=mix(vec3(1.),vec3(1.05,.88,.83),(smoothstep(.40,.62,m4)-.35)*.85*q_man); c*=1.+(fb(p*17.)-.47)*.22*q_man;")
r("vec3 esc=vec3(.60,.565,.54);","vec3 esc=vec3(.46,.425,.40);")
# folículos: um disco escuro na pele para cada fio, no mesmo ponto em que ele nasce
r("const area=new Float32Array(tri.length/3+1);","""const discoG=new THREE.PlaneGeometry(2,2);
function foliculo(T,raio,forca){ const g=new THREE.InstancedBufferGeometry(); g.index=discoG.index;g.setAttribute('position',discoG.attributes.position); for(const k of ['raiz','nor','rnd','rr','aF'])g.setAttribute(k,T.A[k]);
  const m=new THREE.ShaderMaterial({transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2,uniforms:{...T.m.uniforms,uRaio:{value:raio},uForca:{value:forca}},
   vertexShader:`attribute vec3 raiz,nor,rr;attribute vec4 rnd;attribute float aF;uniform float uRaio,uEntr,uCalv,uRalo,uTopoR,uOY,uGris;uniform int uModo;varying vec2 q;varying float vA;float q2(float x){return x*x;}
   void main(){ float x=rr.x,y=rr.y,z=rr.z,ax=abs(x),vivo=1.; if(uModo!=2&&uModo!=3){ float rec=uEntr*(.06+.34*exp(-q2((ax-.36)/.14))+.10*uEntr)*smoothstep(.68,.44,ax)*smoothstep(.90,1.06,z),cor=exp(-(q2(x/.40)+q2((z-.12)/.42)+q2((y-uTopoR)/.40))); if(aF<rec+(rnd.z-.5)*.12*min(1.,uEntr*2.))vivo=0.; if(rnd.x<uCalv*cor*1.25)vivo*=.25; float bo=smoothstep(rec-.01,rec+.19,aF); if(fract(rnd.x*13.7+rnd.w)>.16+.84*bo)vivo=0.; if(uModo==6&&abs(x/.165-floor(x/.165+.5))>.33)vivo=0.; }
    vec3 n=normalize(nor),t=normalize(cross(n,vec3(.31,.2,1.))),b=cross(n,t); float r=uRaio*(.75+.6*rnd.y); vec3 p=raiz+n*.0016+(t*position.x+b*position.y*1.25)*r; q=position.xy; vA=vivo*(1.-uGris*.45)*smoothstep(.10,.45,dot(normalize(cameraPosition-(modelMatrix*vec4(raiz,1.)).xyz),normalize(mat3(modelMatrix)*n))); gl_Position=vivo<.01?vec4(2.,2.,2.,1.):projectionMatrix*modelViewMatrix*vec4(p,1.); }`,
   fragmentShader:`uniform vec3 uPelo;uniform float uForca;varying vec2 q;varying float vA;void main(){float d=length(q);float nuc=smoothstep(.55,.12,d),hal=smoothstep(1.,.30,d);float a=(nuc*.62+hal*.20)*vA*uForca;if(a<.01)discard;gl_FragColor=vec4(mix(vec3(.16,.07,.05),uPelo*.35,nuc),a);
   #include <colorspace_fragment>
   }`}); const me=new THREE.Mesh(g,m);me.frustumCulled=false;me.renderOrder=1;G.add(me); return {me,g,m}; }
const folC=foliculo(cabelo,.0088,.80),folB=foliculo(barba,.0052,.55),folS=foliculo(sobr,.0055,.45);
const area=new Float32Array(tri.length/3+1);""")
r("const w=velo.m.uniforms;","folC.g.instanceCount=S.corte?Math.floor(cabelo.n*.5):0;folC.me.visible=S.corte>0&&c.m!==5;folB.g.instanceCount=S.barba>.05?Math.floor(barba.n*sm(.05,.95,S.barba*mix(.35,1,sm(17,27,S.idade)))):0;folS.g.instanceCount=sobr.g.instanceCount; const w=velo.m.uniforms;")
# borda rala: na frente os fios são poucos, finos e curtos; o fio nasce debaixo da pele
# olho, pálpebra e boca
r("ir*=.75+.75*smoothstep(.55,-.7,vL.y/.45);","ir*=.60+.42*smoothstep(.55,-.7,vL.y/.45);")
r("co*=mix(1.,.34,smoothstep(.16,.46,vWl.y));","co*=mix(1.,.22,smoothstep(.10,.44,vWl.y));")
r("   // maquiagem","   { float de=length(vec2((ax-OX)/.20,(p.y-OY-.015)/.125)); float an=smoothstep(1.75,1.0,de)*smoothstep(.55,.95,de)*fr; c=mix(c,c*vec3(.93,.74,.71),an*.62); float be=smoothstep(.10,.24,vM.x)*(1.-lb); c=mix(c,c*vec3(1.10,1.05,1.02),be*.45*fr); c=mix(c,c*vec3(.72,.58,.58),lb*smoothstep(.030,.0,abs(p.y-BY+.004+.02*ax))*.8); c*=mix(vec3(1.),vec3(.90,.95,1.02),smoothstep(.10,.8,vM.z)*q_barba*.75); }\\n   // maquiagem")
r(",.36,gLab)",",.31,gLab)")
# base da sobrancelha na pele
r("const cur=new Float32Array(nV*3)","const aS=new Float32Array(nS);const cur=new Float32Array(nV*3)")
r("const gP=at('position',P,3","const gSb=at('aS',aS,1); const gP=at('position',P,3")
r("attribute float aHi;varying vec3 vR,vN0;","attribute float aHi,aS;varying float vSb;varying vec3 vR,vN0;"); r("vR=rest;vN0=nrest;","vR=rest;vN0=nrest;vSb=aS;")
r("uniform sampler2D tPor,tSul;varying vec3 vR,vN0;","uniform sampler2D tPor,tSul;varying float vSb;varying vec3 vR,vN0;")
r("   // fio raspado e raiz do cabelo","   { float sb=smoothstep(.10,.95,vSb+(vn(p*vec3(34.,60.,30.))-.5)*.35*vSb); c=mix(c,mix(c*.62,uPelo*.7+.01,.42),sb*.62*q_sobd); }\n   // fio raspado e raiz do cabelo")
r("'hi', 'grao']","'hi', 'grao', 'sobd']"); r("uniform float q[30];","uniform float q[31];\n#define q_sobd q[30]")
r("planta(sobr,pesoSob,60);","planta(sobr,pesoSob,60);{const SS=REF.olhoY;for(let i=0;i<nS;i++)aS[i]=pesoSob(i);gSb.needsUpdate=true;}")
r("uO.uArco.value=I.velho;","uO.uArco.value=I.velho;Qs('sobd',S.sobr*(1-I.velho*.55));")
# olhar vivo
r("let ult=0,pisca=3,pt=-1,soP=false;","let ult=0,pisca=3,pt=-1,soP=false,sac=0,sx=0,sy=0;")
r("const gx=clamp(olhar.x*.8+V.a*.55,-.42,.42),gy=clamp(olhar.y*.35,-.22,.22);","sac-=dt;if(sac<0&&!calmo){sac=.35+Math.random()*1.9;const g=Math.random()<.22?.13:.035;sx=(Math.random()-.5)*g*2;sy=(Math.random()-.5)*g;} const gx=clamp(olhar.x*.5+(V.a-ry)*.75+sx,-.45,.45),gy=clamp(olhar.y*.22+V.e*.6+sy,-.24,.24);")
r("o.rotation.y+=((gx)-o.rotation.y)*k*.9;o.rotation.x+=((-gy)-o.rotation.x)*k*.9;","const ks=1-Math.exp(-dt*34);o.rotation.y+=(gx-o.rotation.y)*ks;o.rotation.x+=(-gy-o.rotation.x)*ks;")
r("let gira=-1;","let gira=0;") if "let gira=-1;" in j else None
# nagô: fileiras com risco de pele à mostra, cada uma trançada; linha do cabelo sem serra
r("const u=Math.abs(((x/.150)%1+1.5)%1-.5);return u<.27?1:0;","return 1;")
r("const t=gr[q]||[rnd(),rnd(),rnd()];T.A.gR.array.set(t,i*3);","const t=gr[q]||[rnd(),rnd(),rnd()];T.A.gR.array.set(t,i*3);")
r("if((uModo==4&&y<uOY-.10&&z<.85)||","float fx=x/.165,fk=floor(fx+.5),fu=(fx-fk); if(uModo==6&&abs(fu)>.33){gl_Position=vec4(2.,2.,2.,1.);return;} if((uModo==4&&y<uOY-.10&&z<.85)||")
r("if(uModo==6) h=.016+.018*abs(sin(t*24.+gR.x*9.))*smoothstep(0.,.08,t);","if(uModo==6){ float fk=floor(rr.x/.165+.5),fu=(rr.x/.165-fk)/.33,s=q.z*26.+fk*1.7,b=abs(sin(s)); h=.006+.052*sqrt(max(0.,1.-fu*fu))*(.55+.45*b)*smoothstep(0.,.06,t); q.x+=sin(s)*.012*(1.-abs(fu))*sign(fu+.001); l=max(length(q),.02); }")
r("fin=mix(.55,1.,pel)*","if(uModo==5) L*=1.; fin=mix(uModo==5?.35:.40,1.,pel)*")
r("raspa:.35,rows:1","raspa:.10,rows:1")
r("vec3 curva(float t,vec3 n,vec3 dir,vec3 b,float L){","float raioS(vec3 d);\nvec3 curva(float t,vec3 n,vec3 dir,vec3 b,float L){")
r("vec3 lad=vec3((rnd.y-.5)*.30+(gR.x-.5)*.16,0.,(rnd.z-.5)*.24);p+=lad*smoothstep(0.,.35,tt)+vec3(0.,-uLT*tt*tt*.85-uLT*.15*tt,","float ag=gR.x*6.283+(rnd.x-.5)*1.4,ra=sqrt(rnd.y)*(.35+.65*sin(min(1.,tt*1.15)*2.5));vec3 lad=vec3(cos(ag)*.19,sin(ag)*.05,sin(ag)*.15)*ra;float LT=uLT*(.72+.34*rnd.z);p+=lad*smoothstep(0.,.30,tt)+vec3(0.,-LT*tt*tt*.85-LT*.15*tt,")
r("vec3 no=c+d1*r*1.03;","vec3 no=c+d1*(raioS(d1)+.02);")
r("no+vec3(0.,.05,-.17)+e*vec3(.23,.21,.20)","no+d1*.13+e*vec3(.25,.23,.20)")
r("esp=smoothstep(0.,.10,t)*(.007+uEspe*rnd.z);","esp=smoothstep(0.,uModo==5?.05:.10,t)*((uModo==5?.026:.007)+uEspe*rnd.z);")
r("l:.5,v:.25,w:.0048,k:.0}","l:.5,v:.25,w:.0056,k:.0,br:1.5,raspa:.92}"); r("l:.3,v:.2,w:.0046,co:1}","l:.3,v:.2,w:.0056,co:1,br:1.5,raspa:.92}"); r("v:.34,g:.62,o:.60,c:30","v:.30,g:.62,o:.80,c:30")
r("normal=normalize(normal-g*.62);","normal=normalize(normal-g*.95);")
r("window.PJ={EX,","window.PJ={EX,forma:()=>atualizaForma(S,true),")
r("mix(mix(.30,1.,step(.6,rnd.w)),1.,pel)","mix(uModo==4||uModo==5?.88:mix(.30,1.,step(.6,rnd.w)),1.,pel)")
r("velo=tufo(15000,2,1);","velo=tufo(15000,2,1); velo.m.transparent=true;velo.m.alphaToCoverage=false;velo.m.depthWrite=false;velo.me.renderOrder=5;")
r("w.uAlfa.value=mix(.24,.18,S.tom)","w.uAlfa.value=alfaV=mix(.15,.10,S.tom)"); r("let chM='';","let chM='',alfaV=.12;")
r("cam.position.set(Math.sin(V.a)","velo.m.uniforms.uAlfa.value=alfaV*sm(10.5,5,V.d); cam.position.set(Math.sin(V.a)")
r("if(a<.03)discard;","if(a<.012)discard;")
r("vec3(1.12,.76,.69)","vec3(1.07,.83,.79)")
r("CORTES[S.corte].raspa??.95","CORTES[S.corte].raspa??({4:.45,5:.5}[CORTES[S.corte].m]??.8)")
r("(kk(t,h,120.)*.16*","(kk(t,h,120.)*.085*"); r("(c*.9+kk(t,h,60.)*.10*uBrilho)","(c*.9+kk(t,h,60.)*.05*uBrilho)"); r("(c*.6+kk(t,h,60.)*.09*uBrilho)","(c*.6+kk(t,h,60.)*.035*uBrilho)")
r("float pel=smoothstep(rec-.03,rec+.12,aF);","float pel=smoothstep(rec-.03,rec+.14,aF); if(uModo!=6&&fract(rnd.x*13.7+rnd.w)>.16+.84*smoothstep(rec-.01,rec+(uModo==4||uModo==5?.10:.19),aF)){gl_Position=vec4(2.,2.,2.,1.);return;}")
r("esp=smoothstep(0.,uModo==5?.05:.10,t)*","esp=-.006*(1.-smoothstep(0.,.035,t))+smoothstep(0.,uModo==5?.05:.10,t)*")
r("float R=raioS(q/l),s=max(1.,(R+esp)/l)","float R=raioS(q/l),s=max(1.,(R+esp*smoothstep(.0,.04,t))/l)")
r("CORTES[S.corte].m]??.8)","CORTES[S.corte].m]??.52)")

# ================= modelos prontos e limites
r("const DEF={","const DEF={mod:'Marcos',")
r('fumaca','fumaca') if 0 else None; import runpy; _js=runpy.run_path('/home/claude/rosto/modelos.py')['js']
r("const DEF={mod:'Marcos',","""/* ---------- limites: nada sai do que existe em gente ---------- */
const LIMV=[[/^x_/,1],[/^(cab_|f_)/,.42],[/^testa_/,.45],[/^olho_(tam|dist|alt)/,.40],[/^olho_/,.55],[/^sobr_/,.55],[/^nariz_(tam|desvio)/,.40],[/^(nariz|ponte|meio|base|narina)/,.50],[/^(labio|boca|arco|filtro|covinha|marca)/,.50],[/^mand_progn/,.30],[/^(queixo|mand)/,.45],[/^orelha/,.40],[/^(pesc|papada)/,.40],[/^boch/,.45]],LM={},limk=k=>LM[k]??(LM[k]=(LIMV.find(q=>q[0].test(k))||[0,.5])[1]);
const REG=k=>/^(cab_|f_|testa)/.test(k)?'c':/^(olho|sobr)/.test(k)?'o':/^(nariz|ponte|meio|base|narina)/.test(k)?'n':/^(labio|boca|arco|filtro|covinha|marca)/.test(k)?'b':/^x_/.test(k)?'x':'q',TETO={c:.95,o:1.05,n:1.15,b:1.05,q:1.35,x:9};
const absF=f=>{const o={};for(const k in f)o[k]=+clamp(f[k]/limk(k),-1,1).toFixed(3);return o;};
"""+_js+"""const estado=m=>JSON.parse(JSON.stringify({...DEF,...TB,...m.s,f:absF(m.f),mod:m.n}));
const DEF={mod:'Marcos',""")
r("for(const k in st.f){const x=st.f[k]; if(x) soma(ALVO[k]&&ALVO[k][x<0?0:1],Math.abs(x));}","{const t={};for(const k in st.f){const g=REG(k);t[g]=(t[g]||0)+Math.abs(st.f[k])*limk(k);} for(const k in st.f){const g=REG(k),x=st.f[k]*limk(k)*Math.min(1,TETO[g]/(t[g]||1)); if(x) soma(ALVO[k]&&ALVO[k][x<0?0:1],Math.abs(x));}}")
r("w*(1-Math.abs(st.peso)-Math.abs(st.musc))","w*(1-Math.abs(st.peso)*.8-Math.abs(st.musc)*.8)"); r("w*Math.abs(st.peso));","w*Math.abs(st.peso)*.8);"); r("w*Math.abs(st.musc));","w*Math.abs(st.musc)*.8);")
i=j.index("f:{cab_gord:-.35",j.index("const DEF={mod")); k=j.index("},",i); j=j[:i]+"f:{"+j[k:]
r("ch-rosto3","ch-rosto4")
r("let S=JSON.parse(JSON.stringify(DEF));","let S=estado(MODELOS[0]);")
r("try{const g=JSON.parse(localStorage","try{const g=window.SEM_MEMORIA?null:JSON.parse(localStorage")
# estado() usa clamp, que já existe; DEF fica como base neutra
i=j.index("$('#b-zer').onclick=()=>{S=JSON.parse(JSON.stringify(DEF));"); r("$('#b-zer').onclick=()=>{S=JSON.parse(JSON.stringify(DEF));","$('#b-zer').onclick=()=>{S=estado(MODELOS.find(m=>m.n===S.mod)||MODELOS[0]);")
r("atualizaForma(antes?{...DEF,sexo:S.sexo,idade:S.idade}:S,sp)","atualizaForma(antes?estado(MODELOS.find(m=>m.n===S.mod)||MODELOS[0]):S,sp)")
# sortear: mistura de dois modelos do mesmo sexo mais uma variação pequena
i=j.index("$('#b-sor').onclick="); k=j.index("{const b=$('#b-ant')",i)
j=j[:i]+"""$('#b-sor').onclick=()=>{const R=Math.random,fem=R()<.5,L=MODELOS.filter(m=>!!m.s.sexo===fem),a=estado(L[Math.floor(R()*L.length)]),b=estado(L[Math.floor(R()*L.length)]),t=R()*.55; S=JSON.parse(JSON.stringify(a)); for(const k of ['af','as','eu','tom','sub','peso','musc','sesp','sarc','sobr','comp','lados','vol','poros','oleo','verm','labio','olheira'])S[k]=+mix(a[k],b[k],t).toFixed(3); for(const k in {...a.f,...b.f})S.f[k]=+mix(a.f[k]||0,b.f[k]||0,t).toFixed(3);
  for(const [n,l] of Object.entries(GR))if(n!=='Expressão')for(const c of l)if(c.f&&!c.k.startsWith('f_')&&!/desvio|furo|covinha|marca_riso|bolsa|progn/.test(c.k)&&R()<.5)S.f[c.k]=+clamp((S.f[c.k]||0)+(R()+R()-1)*.42,-1,1).toFixed(2);
  S.idade=Math.round(clamp(a.idade+(R()-.5)*16,18,80));S.tom=clamp(S.tom+(R()-.5)*.08,.03,1);S.asm=.35+R()*.4;S.pintas=R()*.3;S.mod=a.mod;if(!fem)S.barba=R()<.3?0:clamp(a.barba+(R()-.5)*.4,0,1);S.rcor=Math.floor(R()*PANO.length);S.roupa=Math.floor(R()*5);marca();tudo();};
"""+j[k:]
# aba Rostos
r("const ABAS={Rosto:null,","const ABAS={Rostos:[],Rosto:null,"); r("let aba='Rosto',","let aba='Rostos',")
r('''  if(aba==='Rosto'){const c=document.createElement('div');c.className='chips';''','''  if(aba==='Rostos'){const g=document.createElement('div');g.className='rostos';g.innerHTML=MODELOS.map((m,i)=>`<button data-m="${i}" aria-pressed="${S.mod===m.n}"><i style="background-position:${i%5*25}% ${Math.floor(i/5)*100/3}%"></i><span>${m.n}</span><small>${m.s.idade} anos</small></button>`).join('');const h=document.createElement('p');h.className='nota';h.textContent='Escolha alguém e continue mudando o que quiser nas outras abas.';d.append(h,g);g.onclick=e=>{const b=e.target.closest('[data-m]');if(!b)return;S=estado(MODELOS[+b.dataset.m]);marca();wom();tudo();};}
  if(aba==='Rosto'){const c=document.createElement('div');c.className='chips';''')
r("const VIS={Rosto:[9.3,.06],","const VIS={Rostos:[9.3,.06],Rosto:[9.3,.06],")
r("window.PJ={EX,","window.PJ={MODELOS,modelo(i){S=estado(MODELOS[i]);tudo();},EX,")
# ================= barba, boca, olho e pele de perto
r("folB=foliculo(barba,.0052,.55)","folB=foliculo(barba,.0034,.42)")
r("barba=tufo(20000,2,2)","barba=tufo(34000,2,2)")
r("b.uLarg.value=.0021;","b.uLarg.value=mix(.00125,.0019,sm(.05,.4,S.bcomp));")
r(".lerp(uP.uPele.value,.28*(1-sm(.05,.35,S.bcomp)))",".lerp(uP.uPele.value,.10*(1-sm(.05,.35,S.bcomp)))")
r("mix(.012,.46,S.bcomp*S.bcomp*.8+S.bcomp*.2)","mix(.010,.46,S.bcomp*S.bcomp*.85+S.bcomp*.15)")
r("alfaV=mix(.15,.10,S.tom)","alfaV=mix(.085,.06,S.tom)")
r("normal=normalize(normal-l*k*.6);","normal=normalize(normal-l*k*.26);")
r("vec3 cl=uLabio*(1.+(vn(vec3(p.x*46.,p.y*9.,p.z*9.))-.5)*.30)*(1.-.18*smoothstep(.3,.9,vn(p*8.)));","vec3 cl=uLabio*(1.+(vn(vec3(p.x*46.,p.y*9.,p.z*9.))-.5)*.16)*(1.+(fb(p*11.)-.47)*.55)*mix(vec3(1.),vec3(1.06,.86,.86),smoothstep(.45,.62,fb(p*5.+2.)));")
r("normal=normalize(normal-g*.95);","normal=normalize(normal-g*mix(.62,.95,q_grao));")
r("float r=acos(clamp(vL.z,-1.,1.))/.485;","float r=acos(clamp(vL.z,-1.,1.))/.485; float dentro=-vWl.x*vLado;")
r("ve*smoothstep(1.2,2.4,r)*mix(.25,1.,uEsc));","ve*smoothstep(1.15,2.2,r)*mix(.45,1.,uEsc)); { float v2=pow(1.-abs(2.*vn(vec3(an*15.+vn(vL*14.)*3.,r*3.4,8.))-1.),18.); esc=mix(esc,vec3(.55,.20,.16),v2*smoothstep(1.3,2.0,r)*.55); }")
r("{ float ca=exp(-(pow((abs(vL.x)-.88)/.16,2.)+pow(vL.y/.2,2.)));esc=mix(esc,vec3(.62,.30,.26),ca*.0); }","{ float ca=smoothstep(.66,.80,dentro+(vn(vL*16.)-.5)*.10-abs(vWl.y)*.15); esc=mix(esc,vec3(.50,.20,.17)*(.8+.5*vn(vL*24.)),ca*.92); esc=mix(esc,esc*vec3(1.04,.82,.78),smoothstep(.45,.70,dentro)*.6); }")
r("vec3 ir=uIris*(.35+fi*.62+fi2*.5);","float f3=vn(vec3(cos(an)*70.,sin(an)*70.,r*3.)),cr=smoothstep(.10,.0,abs(r-uPup-.16-.05*fi)); vec3 ir=uIris*(.22+fi*.55+fi2*.62+f3*.45); ir=mix(ir,uIris*vec3(1.35,1.15,.8)+vec3(.02,.012,.0),cr*.55); ir*=1.-.35*smoothstep(.55,.75,vn(vec3(cos(an)*9.,sin(an)*9.,r*6.)));")
r("varying vec3 vL;varying vec3 vWl;","attribute float lado;varying float vLado;varying vec3 vL;varying vec3 vWl;"); r("vL=normalize(position);vWl=","vLado=lado;vL=normalize(position);vWl=")
r("uniform float uPup,uEsc,uArco;varying vec3 vL,vWl;","uniform float uPup,uEsc,uArco;varying float vLado;varying vec3 vL,vWl;")
r("OE=new THREE.Mesh(esf,matO),OD=new THREE.Mesh(esf,matO);","esl=l=>{const g=esf.clone();g.setAttribute('lado',new THREE.BufferAttribute(new Float32Array(g.attributes.position.count).fill(l),1));return g;},OE=new THREE.Mesh(esl(1),matO),OD=new THREE.Mesh(esl(-1),matO);")
# cílios de baixo curtos e linha d'água
r("attribute vec2 st;varying vec2 q;void main(){q=st;","attribute vec2 st;attribute float inf;varying float vI;varying vec2 q;void main(){vI=inf;q=st;")
r("fragmentShader:'varying vec2 q;uniform vec3 uPelo;uniform float uCi;","fragmentShader:'varying float vI;varying vec2 q;uniform vec3 uPelo;uniform float uCi;")
r("*mix(.35,1.02,uCi);","*mix(.35,1.02,uCi)*mix(1.,.62,vI);")
r("a=max(a,smoothstep(.14,.0,q.y)*.75);if(a<.02)discard;gl_FragColor=vec4(uPelo*.12,a*.92);","a*=mix(1.,.62,vI);float ba=smoothstep(.12,.0,q.y);vec3 co=mix(uPelo*.12,mix(vec3(.10,.045,.035),vec3(.46,.25,.21),vI),ba);a=max(a,ba*mix(.70,.55,vI));if(a<.02)discard;gl_FragColor=vec4(co,a*.92);")
r("g.setAttribute('st',new THREE.BufferAttribute(st,2));","g.setAttribute('st',new THREE.BufferAttribute(st,2));g.setAttribute('inf',new THREE.BufferAttribute(new Float32Array(n).fill(k.endsWith('1')?INFK:1-INFK),1));")
r("const cil=[];","const INFK=0;const cil=[];")

# ================= segunda revisão dos 20
r("gOre=smoothstep(.72,.79,ax);","gOre=smoothstep(.72,.79,ax)*smoothstep(QY+.12,QY+.26,p.y);")
r("sm(REF.queixo-.42,REF.queixo-.22,y)*sm(.30,.50,z)","sm(REF.queixo-.30,REF.queixo-.12,y)*sm(.34,.56,z)")
r("let bar=sm(.09,-.10,","let bar=sm(.12,-.20,")
r("sb*.62*q_sobd)","sb*.90*q_sobd)")
r("const pc=new THREE.Color(S.cabx||CAB[S.cab]),","const pc=new THREE.Color(S.cabx||CAB[S.cab]); if(!S.cabx&&S.cab<11){const q={};pc.getHSL(q);pc.setHSL(q.h,q.s*(S.cab===8||S.cab===9?.80:.62),q.l*.92);} const ")
r("mv.xyz+=lado*position.x*uLarg*fin*(1.-.75*t*t)*(.7+.6*rnd.y);","float lg=uLarg*fin*(1.-.75*t*t)*(.7+.6*rnd.y),px=uModo==3?-mv.z*uPix*.50:0.,lw=max(lg,px); vFx=clamp(lg/lw,.75,1.); mv.xyz+=lado*position.x*lw;")
r("varying float vT,vS;varying vec3 vTg,vNr,vV;varying vec4 vRd;\nfloat gF;","uniform float uPix;varying float vFx;varying float vT,vS;varying vec3 vTg,vNr,vV;varying vec4 vRd;\nfloat gF;")
r("varying float vT,vS;varying vec3 vTg,vNr,vV;varying vec4 vRd;\nfloat kk","varying float vFx;varying float vT,vS;varying vec3 vTg,vNr,vV;varying vec4 vRd;\nfloat kk")
r("float a=uAlfa*smoothstep(1.,.55,abs(vS)*1.0)","float a=uAlfa*vFx*smoothstep(1.,.55,abs(vS)*1.0)")
r("const DIN={","const DIN={uPix:{value:.003},")
r("cam.updateProjectionMatrix();}","cam.updateProjectionMatrix();DIN.uPix.value=2*Math.tan(cam.fov*Math.PI/360)/(h*Math.min(devicePixelRatio,1.75));}")
r("roupa.castShadow=roupa.receiveShadow=true;","roupa.receiveShadow=true;")

# ================= sombra da roupa e expressões
r("roupa.receiveShadow=true;","roupa.receiveShadow=true; {const m=new THREE.MeshDepthMaterial({depthPacking:THREE.RGBADepthPacking});m.onBeforeCompile=q=>{q.fragmentShader=q.fragmentShader.replace('void main() {','void main() { discard;');};roupa.customDepthMaterial=m;}")
r("const ASM=[","""const EMO=[{n:'Neutro',m:{}},{n:'Desconfiado',m:{x_aperta:.80,x_sobr:-.45,x_sobr_e:.75,x_presa:.45,x_queixo:.12},g:[.20,-.02],h:-.10},{n:'Bravo',m:{x_sobr:-1,x_sobr_fora:.35,x_aperta:.60,x_narina:.8,x_presa:.65,x_nojo:.18},g:[0,-.03],h:0},{n:'Em alerta',m:{x_pisca:-.55,x_sobr:.35,x_presa:.25,x_narina:.35},g:[.10,0],h:.05},{n:'Assustado',m:{x_pisca:-1,x_sobr:.85,x_sobr_dentro:.7,x_estica:.35,x_abre:.10,x_pescoco:.3},g:[0,.02],h:0},{n:'Triste',m:{x_sobr_dentro:1,x_sobr:-.15,x_sorri:-.55,x_queixo:.45,x_aperta:.2},g:[0,-.14],h:0},{n:'Nojo',m:{x_nojo:.70,x_sobr:-.5,x_aperta:.55,x_sobr_e:.3},g:[.10,-.04],h:.06},{n:'Cansado',m:{x_pisca:.32,x_sobr:-.12,x_sobr_dentro:.3,x_sorri:-.18},g:[0,-.08],h:0},{n:'Sorriso',m:{x_sorri:.75,x_aperta:.45,x_sobr:.10},g:[0,0],h:0},{n:'Deboche',m:{x_sorri:.35,x_sobr_e:.85,x_aperta:.45,x_presa:.2},g:[.12,-.02],h:-.06}],EV={},EH=[0,0,0]; let emoQ=9;
// cada expressão entra e sai com inércia própria; devolve true enquanto o rosto ainda se mexe
function passoEmo(dt){ const e=EMO[S.emo||0]||EMO[0],k=1-Math.exp(-dt*9);let m=0; for(const q of new Set([...Object.keys(EV),...Object.keys(e.m)])){const a=(e.m[q]||0)*(S.emof??1),b=EV[q]||0,d=a-b;if(Math.abs(d)>.004){EV[q]=b+d*k;m=1;}else EV[q]=a;} const g=e.g||[0,0];EH[0]+=(g[0]-EH[0])*k;EH[1]+=(g[1]-EH[1])*k;EH[2]+=((e.h||0)-EH[2])*k; return m; }
const ASM=[""")
r("soma(ALVO.x_pisca[0],.38*(1-EX.p));","soma(ALVO.x_pisca[0],.58*(1-EX.p)); for(const k in EV){const x=EV[k];if(x&&ALVO[k]){const y=k==='x_pisca'?x*(1-EX.p):x;soma(ALVO[k][y<0?0:1],Math.abs(y));}}")
r("{const s=S.expr||0;EX.s=s*.8;","if(passoEmo(dt)&&!puxa){sujo=true;soP=false;} {const s=S.expr||0;EX.s=s*.8;")
r("+cY)+gy0,","+cY+EH[2])+gy0,"); r("+sx,-.45,.45)","+sx+EH[0],-.45,.45)"); r("+sy,-.24,.24)","+sy+EH[1],-.24,.24)")
r("const ABAS={Rostos:[],Rosto:null,","const ABAS={Rostos:[],Rosto:null,Expressão:[{k:'emo',n:'Expressão',o:EMO.map(e=>e.n)},P1('emof','Força'),{k:'expr',n:'Boca: séria a sorrindo',a:-1,b:1,q:1}],")
r("const DEF={mod:'Marcos',","const DEF={mod:'Marcos',emo:0,emof:.8,")
r("Marcas:[6.6,.05],","Marcas:[6.6,.05],Expressão:[7.4,0],")
r("window.PJ={MODELOS,","window.PJ={MODELOS,EMO,EV,")
r("if(!calmo){pisca-=dt;","if(!calmo&&!window.SEM_PISCAR){pisca-=dt;")

# ================= pele medida: brilho e cor por zona, luz que se espalha
r("float gLab,gFol,gH,","vec3 gNg;float gBr;float gLab,gFol,gH,")
r("   float cor2=dot(uPele,vec3(.33));","""   { // zonas medidas num rosto real: claridade, vermelho e brilho mudam juntos
     float te=exp(-(q2z(ax/.42)+q2z((p.y-OY-.42)/.24)))*fr, na=clamp(exp(-(q2z(ax/.13)+q2z((p.y-NY-.02)/.17)))*smoothstep(1.05,1.25,p.z),0.,1.), du=exp(-(q2z(ax/.055)+q2z((p.y-OY+.10)/.20)))*fr, ma=exp(-(q2z((ax-.43)/.15)+q2z((p.y-OY+.17)/.10)))*fr, bo=exp(-(q2z((ax-.42)/.17)+q2z((p.y-OY+.42)/.17)))*fr, qu=exp(-(q2z(ax/.13)+q2z((p.y-QY-.10)/.10)))*fr, pe=smoothstep(QY+.02,QY-.22,p.y), ba=smoothstep(.05,.8,vM.z)*clamp(q_barba*1.3,0.,1.);
     c*=mix(vec3(1.),vec3(1.13,1.10,1.06),te*.8); c*=mix(vec3(1.),vec3(1.05,.88,.86),na*(.5+q_verm*.6)); c*=mix(vec3(1.),vec3(1.05,.90,.92),bo*(.35+q_verm*.7)); c*=mix(vec3(1.),vec3(1.06,1.05,1.03),ma*.7); c*=mix(vec3(1.),vec3(.86,.85,.84),pe*.85); c*=mix(vec3(1.),vec3(1.05,.86,.76),gOreC(p)*.8);
     c*=1.+vec3(1.,-.55,-.35)*(fb(p*13.)-.47)*.17*q_man*fr; c*=1.+vec3(.8,-.6,-.4)*(fb(p*28.+7.)-.47)*.09*q_man;
     gBr=clamp(.10+te*.72+na*.42+du*.38+ma*.42+bo*.18+qu*.20,0.,1.)*(1.-pe*.8)*(1.-ba*.88)*(.80+.45*fb(p*9.))*mix(.45,1.45,q_oleo); }
   float cor2=dot(uPele,vec3(.33));""")
r("  float poro(vec3 p0","  float q2z(float x){return x*x;} float gOreC(vec3 p){return smoothstep(.72,.79,abs(p.x))*smoothstep(QY+.12,QY+.26,p.y);}\n  float poro(vec3 p0")
r("float roughnessFactor=mix(mix(.66,.38,q_oleo*(.35+.65*vZ.w)),.31,gLab)","float roughnessFactor=mix(mix(.74,.40,clamp(gBr,0.,1.)),.33,gLab)")
r("material.clearcoat*=clamp(q_oleo*1.6*(.25+1.1*vZ.w)*vM.y*(1.-gFol*.8),0.,1.);","material.clearcoat*=clamp((gBr*1.25+gLab*.5)*vM.y*(1.-gFol*.8),0.,1.); material.specularColor*=mix(.38,1.15,clamp(gBr+gLab*.6,0.,1.));")
r("gH=-ln*.0052;","gH=-ln*.0052+(fb(p*5.3+4.)-.47)*.0095*mix(.5,1.35,q_grao)*fr+(fb(p*11.)-.47)*.0022*fr;")
j=j.replace("  .replace('#include <normal_fragment_maps>',`{","  .replace('#include <normal_fragment_maps>',`gNg=normal; {",1)
r("px=uModo==3?-mv.z*uPix*.50:0.","px=uModo==3?-mv.z*uPix*.36:0."); r("s.uLarg.value=.0018","s.uLarg.value=.00125"); r("sobr=tufo(1700,3,2)","sobr=tufo(3000,3,2)")
r("*mix(1.,.62,vI);","*mix(1.,.46,vI);"); r("a*=mix(1.,.62,vI);","a*=mix(1.,.42,vI);")
r("soma(ALVO.x_pisca[0],.58*(1-EX.p));","soma(ALVO.x_pisca[0],mix(.55,.30,st.sexo)*(1-EX.p));")
r("float R=.20+.20*fract(s1.y*17.);","float R=.11+.21*pow(fract(s1.y*17.),2.2);")
r("chave.shadow.mapSize.set(1024,1024)","chave.shadow.mapSize.set(2048,2048)"); r("normal=normalize(normal-g*mix(.62,.95,q_grao));","normal=normalize(normal-g*mix(.95,1.25,q_grao));")
r("   // relevo fino: poros","""   { // imperfeições soltas: pontinho vermelho, mancha apagada, poro escuro no nariz
     float im=q_man*fr*(1.-lb); vec2 a=cel(p*8.3+11.);float f=smoothstep(.17,.03,a.x+(vn(p*60.)-.5)*.05)*step(.86,a.y);c=mix(c,c*vec3(1.08,.70,.66),f*im*.75);
     vec2 b=cel(p*4.1+21.);c=mix(c,c*vec3(.90,.80,.74),smoothstep(.40,.10,b.x+(vn(p*17.)-.5)*.3)*step(.62,b.y)*im*.42); vec2 d=cel(p*31.+5.);c*=1.-smoothstep(.24,.06,d.x)*step(.45,d.y)*exp(-(q2z(ax/.13)+q2z((p.y-NY)/.14)))*.38*im;
     c=mix(c,c*vec3(1.06,.74,.70),exp(-(q2z((ax-AX-.01)/.045)+q2z((p.y-NY+.03)/.075)))*fr*(.35+q_verm*.5)); }
   // relevo fino: poros""")
r("u.uEspe.value=c.m===4?","u.uSomb.value=c.m===4?.62:1;u.uEspe.value=c.m===4?")
r("chave.shadow.radius=7;","chave.shadow.radius=11;")
r("{ float nl=dot(geometryNormal,directLight.direction); vec3 w=","{ float nl0=dot(gNg,directLight.direction),nl1=dot(geometryNormal,directLight.direction),nl=nl0; vec3 w=")
r("vec3 wr=clamp((nl+w)/(1.+w),0.,1.);","vec3 wr=clamp((mix(vec3(nl0),vec3(nl1),vec3(.24,.50,.70))+w)/(1.+w),0.,1.);")
r("c*=1.+clamp(gAlt,-.5,.35)*.20;","c*=1.+clamp(gAlt,-.5,.35)*.19;")
r("setPixelRatio(Math.min(devicePixelRatio,1.75))","setPixelRatio(Math.min(devicePixelRatio,2))")
r("*Math.min(devicePixelRatio,1.75))","*Math.min(devicePixelRatio,2))")
j=j.replace("'Rostos'","'Prontos'").replace('Rostos:[','Prontos:[')
open('web/rosto.js','w').write(j)
h=open('index-v2.html').read()
h=h.replace("#dica{position:fixed;left:46%;bottom:64px;","""#idade{position:fixed;left:46%;bottom:62px;transform:translateX(-50%);width:min(460px,46vw);display:grid;grid-template-columns:auto 1fr;align-items:center;gap:0 16px;z-index:3;background:rgba(11,16,22,.80);border-radius:8px;padding:10px 18px 8px 14px}
#idade output{font:700 40px/1 var(--disp);min-width:1.15em;text-align:right;font-variant-numeric:tabular-nums}#idade label{font:600 14px/1 var(--cond);letter-spacing:.08em;color:var(--concreto);grid-column:2;margin-bottom:2px}#idade .n{grid-row:1/3;display:flex;align-items:baseline;gap:6px;font:500 15px/1 var(--cond);color:var(--concreto)}#idade .n output{color:var(--cal)}
#idade input{grid-column:2;-webkit-appearance:none;appearance:none;width:100%;height:24px;margin:0;background:none;cursor:pointer}
#idade input::-webkit-slider-runnable-track{height:6px;border-radius:3px;background:linear-gradient(90deg,var(--faixa) var(--p),rgba(255,255,255,.2) var(--p))}#idade input::-moz-range-track{height:6px;border-radius:3px;background:linear-gradient(90deg,var(--faixa) var(--p),rgba(255,255,255,.2) var(--p))}
#idade input::-webkit-slider-thumb{-webkit-appearance:none;width:22px;height:22px;margin-top:-8px;border-radius:50%;background:var(--cal);box-shadow:0 2px 8px rgba(0,0,0,.6)}#idade input::-moz-range-thumb{width:22px;height:22px;border:0;border-radius:50%;background:var(--cal)}
#dica{position:fixed;left:46%;bottom:138px;""")
h=h.replace("#dica{display:none}","#dica{display:none}#idade{left:50%;bottom:calc(42% + 8px);width:88vw}#idade output{font-size:30px}")
h=h.replace('.rot{','.rostos{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}.rostos button{display:block;border-radius:6px;overflow:hidden;background:rgba(255,255,255,.05);padding-bottom:7px;transition:transform .16s var(--ease),background .16s}.rostos button:hover{background:rgba(255,255,255,.12);transform:translateY(-2px)}.rostos i{display:block;aspect-ratio:4/5;background:url(rostos.webp) 0 0/500% 400%}.rostos span{display:block;font:600 14.5px/1.1 var(--cond);letter-spacing:.03em;padding:6px 8px 0}.rostos small{display:block;font:500 12.5px/1.2 var(--cond);color:var(--concreto);padding:2px 8px 0}.rostos [aria-pressed=true]{box-shadow:0 0 0 2px var(--faixa)}.nota{margin:0 0 12px;font-size:14px;color:var(--concreto)}\n.rot{',1)
h=h.replace('<div class="pe">','<div id="idade"><div class="n"><output id="n-idade" for="i-idade">32</output>anos</div><label for="i-idade">Idade</label><input id="i-idade" type="range" min="18" max="80" step="1" value="32"></div>\n<div class="pe">').replace('<button id="b-ant">','<button id="b-gir">Virar a cabeça</button><button id="b-ant">')
open('web/index.html','w').write(h)
