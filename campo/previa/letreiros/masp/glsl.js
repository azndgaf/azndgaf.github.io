// Só texto de sombreador e a lista de fotos: sem importar nada, para `obra.js` rodar em qualquer página.
export const COMUM = /* glsl */`
  #ifndef FOTO_T
  #define FOTO_T sampler2D
  #define tGr textureGrad
  #endif
  varying vec3 vP, vNl; uniform mat3 normalMatrix; uniform float uChuva, uTempo; uniform sampler2D tRu;
  float h1(vec2 p){ vec3 q=fract(vec3(p.xyx)*.1031); q+=dot(q,q.yzx+33.33); return fract((q.x+q.y)*q.z); }
  vec2 h2(vec2 p){ vec3 q=fract(vec3(p.xyx)*vec3(.1031,.1030,.0973)); q+=dot(q,q.yzx+33.33); return fract((q.xx+q.yz)*q.zy); }
  // risco de meia largura w a uma distância d; px = tamanho do ponto na peça. Longe, vira a média certa em vez de serrilhar.
  float risco(float d,float w,float px){ float e=max(w,px*.5); return clamp((e-d)/px+.5,0.,1.)*min(1.,2.*w/px); }
  vec4 ruL(vec2 p,float l){ return textureLod(tRu,p,l); }
  float lum(vec3 c){ return dot(c,vec3(.3,.6,.1)); }
  // três amostras em malha triangular com sorteio: tira a repetição da foto
  vec3 tW3; vec2 tO1,tO2,tO3,tU,tX,tY;
  void semRep(vec2 uv){ tU=uv; tX=dFdx(uv); tY=dFdy(uv); vec2 s=vec2(uv.x-uv.y*.57735,uv.y*1.1547)*1.7; vec2 b=floor(s), f=fract(s); float k=step(1.,f.x+f.y); vec2 v1=b+vec2(k), v2=b+vec2(1.-k,k)*1.+vec2(0.), v3=b+vec2(k,1.-k); v2=b+vec2(1.,0.); v3=b+vec2(0.,1.); vec3 w=k<.5?vec3(1.-f.x-f.y,f.x,f.y):vec3(f.x+f.y-1.,1.-f.y,1.-f.x); w=w*w; w=max(w*w-.012,0.); tW3=w/(w.x+w.y+w.z); tO1=h2(v1+3.); tO2=h2(v2+3.); tO3=h2(v3+3.); }
  vec3 le3(FOTO_T t){ vec3 o=vec3(0.); if(tW3.x>0.) o+=tGr(t,tU+tO1,tX,tY).rgb*tW3.x; if(tW3.y>0.) o+=tGr(t,tU+tO2,tX,tY).rgb*tW3.y; if(tW3.z>0.) o+=tGr(t,tU+tO3,tX,tY).rgb*tW3.z; return o; }
  vec2 gr(vec3 n){ n=n*2.-1.; return n.xy/max(n.z,.3); }
  vec3 cor; float rug, ao, molha, poca; vec2 gd; float px;`;
export const TABUA = /* glsl */`
  // forma de madeira: cada tábua tem comprimento, tom, veio e nível próprios; a nata que vazou pela fresta virou rebarba
  uniform vec4 uTab; uniform float uEm; float tJ, tId, tBut;
  vec2 tabua(vec2 q, out vec2 uvT, out float tom, out vec2 g){ vec2 p=uTab.z>.5?q.yx:q; float j=floor(p.y/uTab.x), of=h1(vec2(j,7.))*uTab.y, i=floor((p.x+of)/uTab.y); vec2 id=vec2(i,j); vec2 r=h2(id+11.); float fb=fract(p.y/uTab.x), db=min(fb,1.-fb)*uTab.x, da=min(fract((p.x+of)/uTab.y),1.-fract((p.x+of)/uTab.y))*uTab.y;
    float on=(texture2D(tRu,vec2(p.x*.31,j*.37)).g-.5)*.004; tJ=risco(abs(db+on*.5),.0011,px); tBut=risco(da,.0010,px); tId=h1(id+3.); tom=h1(id+29.); float viz=h1(vec2(floor((p.x+h1(vec2(j+(fb>.5?1.:-1.),7.))*uTab.y)/uTab.y),j+(fb>.5?1.:-1.))+29.);
    uvT=p+r*13.; // degrau entre tábuas e rebarba: relevo de 1 a 2 mm
    float s=fb>.5?1.:-1.; float de=exp(-pow(db/.0035,2.))*min(1.,.007/px); g=vec2(0.,s*de*(viz-tom)*.9-s*exp(-pow((db-.0030)/.0022,2.))*min(1.,.0044/px)*.55*step(.35,h1(id+51.)));
    float per=1.-smoothstep(.0010,.0050,px); vec2 v=vec2(p.x*.45+r.x*7.,p.y*5.5+r.y*3.); float e=.0022, a=texture2D(tRu,v).g, b=texture2D(tRu,v+vec2(0.,e*5.5)).g; g.y+=(b-a)*.24*per*uTab.w; if(uTab.z>.5) g=g.yx; return vec2(a,per); }`;
export const TIPOS = {
  bloco: /* glsl */`
  uniform sampler2D tG, tGn; uniform float uGasto;
  // bloco de concreto de 20 x 10 cm em amarração, chanfro de 4 mm, junta de areia; q = (ao longo da rua, distância da guia)
  void corpo(vec2 q, vec3 nl){ vec2 T=vec2(.20,.10); vec4 r0=texture2D(tRu,q*.057+.21), r1=texture2D(tRu,q*.31+.4), r2=texture2D(tRu,q*2.3);
    // remendo: tiraram os blocos para mexer no cano e fecharam com cimento, no contorno dos blocos
    vec2 cr=vec2(6.2,2.9), ci=floor(q/cr), ch=h2(ci+9.); vec2 c0=(ci+vec2(.12+.55*ch.x,.15+.45*ch.y))*cr, m0=floor(c0/T)*T, m1=m0+T*floor(vec2(3.,5.)+3.*h2(ci+31.)); vec2 mm=min(q-m0,m1-q); float dm=min(mm.x,mm.y), rem=step(.42,h1(ci+4.))*smoothstep(-px,px,dm);
    float lin=floor(q.y/T.y); vec2 p=vec2(q.x+mod(lin,2.)*T.x*.5,q.y); vec2 id=vec2(floor(p.x/T.x),lin), f=vec2(p.x-id.x*T.x,p.y-lin*T.y); vec2 r=h2(id+3.), s=h2(id+71.); vec2 d=min(f,T-f); float dj=min(d.x,d.y);
    vec2 X=dFdx(q)/.9, Y=dFdy(q)/.9; vec2 uv=q/.9+r*7.; vec3 g=tGr(tG,uv,X,Y).rgb; float lg=lum(g)/.20; float per=1.-smoothstep(.0015,.008,px);
    // cada bloco tem o tom da fornada, um nível e uma inclinação própria; uns poucos foram trocados e são mais claros
    float novo=step(.990,s.x), vel=smoothstep(.40,.70,r0.r); vec3 b=vec3(.125,.124,.122)*mix(.80,1.22,r.x)*mix(1.,clamp(lg,.3,2.2),.70); b*=mix(vec3(1.),vec3(1.06,1.0,.93),r.y*.7); b=mix(b,vec3(.20,.196,.188)*(.9+.2*r.x),novo*.7); b*=mix(1.,.72+.56*r2.g,per); b*=1.-.22*smoothstep(.022,.0,dj)*(.4+r1.b); 
    float passo=exp(-pow((q.y-1.5)/.85,2.)); b*=1.+.16*passo*uGasto; b=mix(b,b*vec3(.80,.77,.72),vel*.45*uGasto); // pisada limpa o meio; a beira encarde
    float jun=risco(dj,.0024+.0012*r1.g,px), chf=(1.-smoothstep(.0024,.0075,dj))*per; vec3 areia=mix(vec3(.105,.092,.072),vec3(.045,.043,.038),r1.r); float mus=smoothstep(.58,.80,r1.b+.35*smoothstep(1.7,2.6,q.y)+.25*smoothstep(.35,.0,q.y)-.35*passo)*uGasto; areia=mix(areia,vec3(.050,.066,.022)*(.7+.7*r2.g),mus);
    float qb=step(.955,s.y)*smoothstep(.052,.040,length(f-T*step(.5,r))+.012*(r2.r-.5)); // canto lascado
    cor=mix(b*(1.-.25*chf),areia,clamp(jun+qb*.8,0.,1.)); vec2 cl=vec2(f.x<T.x*.5?-1.:1.,f.y<T.y*.5?-1.:1.); vec2 inc=(r-.5)*.045*mix(1.,2.6,step(.93,s.y)); vec2 e=chf*(1.-jun)*.55*(d.x<d.y?vec2(cl.x,0.):vec2(0.,cl.y)); gd=inc*(1.-smoothstep(.01,.05,px))+e+gr(px<.012?tGr(tGn,uv*1.6,X*1.6,Y*1.6).rgb:vec3(.5,.5,1.))*.30;
    rug=.80-.13*passo*(1.-jun)+.08*(r2.g-.5); ao=1.-.45*jun*per;
    // cimento do remendo: liso, mais claro, com borda e trinca
    if(rem>0.){ vec3 cm=vec3(.27,.262,.245)*(.80+.4*r0.g)*(.90+.2*r1.r); cm*=1.-.55*risco(dm,.004,px); cm*=1.-.45*risco(abs(texture2D(tRu,q*.6+.2).r-.5)*.09,.0016,px); cor=mix(cor,cm,rem); gd=mix(gd,vec2(texture2D(tRu,q*1.3+vec2(.003,0.)).g-texture2D(tRu,q*1.3).g,texture2D(tRu,q*1.3+vec2(0.,.003)).g-texture2D(tRu,q*1.3).g)*1.6,rem); rug=mix(rug,.72,rem); ao=mix(ao,1.,rem); }
    // chiclete pisado, pingo de óleo e a mancha da água que escorre do ar-condicionado
    vec2 gq=q/.34, gi=floor(gq), go=h2(gi+17.)*.7+.15; vec2 gv=(fract(gq)-go)*.34; gv.x*=.6+.8*h1(gi+41.); float gl=length(gv)+.010*(textureLod(tRu,q*3.1,1.).r-.5), ch1=step(.60+.30*(1.-passo),h1(gi+5.))*(1.-smoothstep(.007,.013+px,gl+.007*h1(gi)))*uGasto; cor=mix(cor,vec3(.060,.057,.054),ch1*.75); rug=mix(rug,.45,ch1); gd*=1.-.8*ch1;
    vec2 oq=q/1.9, oi=floor(oq); float ol=length((fract(oq)-(h2(oi+23.)*.5+.25))*1.9)+.10*(r1.r-.5); float o1=step(.62,h1(oi+8.))*(1.-smoothstep(.04,.17,ol))*uGasto; cor*=1.-.42*o1; rug=mix(rug,.50,o1*.6);
    molha=uChuva; float al=textureLod(tRu,q*.09+.3,3.).r*.75+textureLod(tRu,q*.31+.1,3.).r*.25; poca=uChuva*smoothstep(.55,.62,al+.05*jun-.03*r.x); }`,
  mosaico: /* glsl */`
  uniform sampler2D tG, tGn; uniform float uGasto;
  // mosaico português: pedra partida a martelo, 4 a 6 cm, calcário e basalto, assentada em areia; onda larga
  float onda(vec2 q){ return step(.5,fract((q.y+.17*sin(q.x*3.4)+.05*sin(q.x*6.8))/.62)); }
  void corpo(vec2 q, vec3 nl){ float T=.052; vec4 r0=texture2D(tRu,q*.057+.21), r1=texture2D(tRu,q*.31+.4), r2=texture2D(tRu,q*2.3); vec2 g=q/T, c=floor(g), f=g-c, a1=vec2(0.), i1=c; float d1=9., d2=9.;
    if(px<.035){ for(int y=-1;y<=1;y++) for(int x=-1;x<=1;x++){ vec2 o=vec2(float(x),float(y)), k=o+.5+(h2(c+o)-.5)*.52-f; float d=max(abs(k.x),abs(k.y))*.62+dot(abs(k),vec2(.24)); if(d<d1){ d2=d1; d1=d; a1=k; i1=c+o; } else if(d<d2) d2=d; } } else { i1=c; d1=0.; d2=1.; }
    float dj=(d2-d1)*T*.8; vec2 r=h2(i1+5.), s=h2(i1+77.); vec2 ce=(i1+.5+(h2(i1)-.5)*.52)*T; float pr=onda(ce); pr=mix(pr,.5,smoothstep(.06,.22,px)); vec2 X=dFdx(q)/.7, Y=dFdy(q)/.7; vec3 gg=tGr(tG,q/.7+r*9.,X,Y).rgb; float lg=clamp(lum(gg)/.20,.4,2.), per=1.-smoothstep(.0015,.008,px);
    vec3 cal=vec3(.42,.40,.355)*mix(.74,1.10,r.x)*mix(vec3(1.),vec3(1.05,.97,.86),r.y), bas=vec3(.052,.053,.056)*mix(.7,1.6,r.x); vec3 b=mix(cal,bas,pr)*mix(1.,lg,.30); float passo=exp(-pow((q.y-1.5)/.85,2.)); b=mix(b,b*vec3(.70,.66,.58),smoothstep(.4,.75,r0.r)*.5*uGasto*(1.-pr*.6));
    float jun=risco(dj,.0030+.0016*r1.g,px), falta=step(.988-.02*smoothstep(.55,.75,r0.b)*uGasto,s.x); vec3 areia=mix(vec3(.12,.104,.080),vec3(.050,.046,.040),r1.r); float mus=smoothstep(.60,.82,r1.b+.3*smoothstep(1.7,2.6,q.y)-.3*passo)*uGasto; areia=mix(areia,vec3(.050,.066,.022),mus);
    float fu=max(jun,falta); cor=mix(b,areia*(1.-.4*falta),fu); vec2 bo=a1*T; float ab=(1.-smoothstep(.003,.011,dj))*per; gd=((r-.5)*.16-normalize(a1+1e-4)*ab*.42)*(1.-fu)*(1.-smoothstep(.008,.035,px))+gr(px<.012?tGr(tGn,q/.7+r*9.,X,Y).rgb:vec3(.5,.5,1.))*.35; ao=1.-.5*fu*per; rug=mix(mix(.62,.42,passo*uGasto),.92,fu)+.08*(r2.g-.5);
    molha=uChuva; float al=textureLod(tRu,q*.09+.3,3.).r*.75+textureLod(tRu,q*.31+.1,3.).r*.25; poca=uChuva*max(smoothstep(.55,.62,al+.05*jun),falta*.9); }`,
  concreto: TABUA + /* glsl */`
  uniform sampler2D tA, tB, tBn, tS, tSn, tBd; uniform vec3 uTinta; uniform float uPint, uGasto; uniform vec4 uCx0, uCx1;
  void corpo(vec2 q, vec3 nl){ vec2 uvT, g; float tom; vec2 vt=tabua(q,uvT,tom,g); float per=1.-smoothstep(.0012,.0060,px), topo=uCx1.y-vP.y, alt=max(uCx1.y-uCx0.y,.5), lado=1.-smoothstep(.5,.8,abs(nl.y));
    vec2 X=dFdx(q)/3., Y=dFdy(q)/3.; vec3 a=tGr(tA,uvT/3.,X,Y).rgb, b=tGr(tB,uvT.yx/2.3+.3,X.yx*1.3,Y.yx*1.3).rgb; vec3 bd=tGr(tBd,uvT.yx/2.3+.3,X.yx*1.3,Y.yx*1.3).rgb; float la=lum(a)/.235, lb=lum(b)/.088;
    semRep(q/2.); vec3 s=le3(tS), sn=px<.014?le3(tSn):vec3(.5,.5,1.); float ls=lum(s)/.235; vec4 r0=texture2D(tRu,q*.061+.13), r1=texture2D(tRu,q*.23+.41), r2=texture2D(tRu,q*1.9);
    // emenda de concretagem: junta aberta e mudança de tom de um pano para o outro
    float ei=floor(q.x/uEm), ef=fract(q.x/uEm), ed=min(ef,1.-ef)*uEm; float ej=lado*risco(abs(ed+(r1.g-.5)*.006),.0024,px); float pano=h1(vec2(ei,5.));
    // buraco do tensor da forma, tapado com massa
    vec2 fu=vec2(uEm*.25,uTab.x*4.); vec2 fi=floor(q/fu)+.5; vec2 fd=q-fi*fu; float ft=length(fd), fo=lado*step(.12,h1(fi)); float tampa=fo*(1.-smoothstep(.016,.019,ft)), anel=fo*risco(abs(ft-.0185),.0012,px);
    // escorrido: nasce no topo, no buraco e na junta, sempre para baixo
    vec2 qe=q+vec2((r1.g-.5)*.030+(r2.g-.5)*.010,0.); float f1=texture2D(tRu,vec2(qe.x*.33,q.y*.165)).b, f2=texture2D(tRu,vec2(q.x*.071+.5,q.y*.05)).b; float desce=exp(-topo/(alt*(.16+.55*r0.r))); float esc=lado*(.72+.5*r2.g)*smoothstep(.56,1.02,f1*.62+f2*.38+.24*desce-.10)*mix(.25,1.,desce); float largo=lado*smoothstep(.50,.85,f2*.7+r0.r*.3)*desce;
    float jun=lado*exp(-pow(max(0.,abs(q.x-(ei+step(.5,ef))*uEm))/.035,2.))*smoothstep(.45,.8,r1.b)*.8;
    float quina=1.; { vec3 d=min(vP-uCx0.xyz,uCx1.xyz-vP); d+=step(.6,abs(nl))*9.; quina=min(d.x,min(d.y,d.z)); }
    gd=g*mix(1.,1.65,uPint)*lado+ (gr(px<.014?tGr(tBn,uvT.yx/2.3+.3,X.yx*1.3,Y.yx*1.3).rgb:vec3(.5,.5,1.)).yx*.70*mix(1.,.62,uPint)+gr(sn)*.55*mix(1.,.30,uPint)); ao=mix(1.,.72,max(tJ,ej)*lado)*mix(1.,bd.b,.8);
    vec3 cru=vec3(.335,.325,.300)*mix(.80,1.20,tom)*mix(.86,1.10,pano)*mix(1.,la,.70)*mix(1.,clamp(lb,.3,2.),.26)*mix(1.,ls,.42)*(.88+.24*r0.r);
    cru*=1.-.42*tJ-.55*ej; cru=mix(cru,cru*vec3(1.12,1.08,1.02)+.02,tampa*.7); cru*=1.-.5*anel; float bolha=per*step(.965,texture2D(tRu,q*3.1).g)*step(.55,r2.r); cru*=1.-.65*bolha;
    if(uPint<.5){ // concreto aparente: fungo preto onde a água corre, sal branco que sai da junta, ferrugem de espaçador
      float bio=clamp(esc*.95+largo*.75+smoothstep(.10,.0,topo)*.35,0.,1.)*uGasto; cor=mix(cru,cru*vec3(.22,.225,.22)+.004,bio*(.55+.45*r1.g)); float sal=jun*uGasto*(1.-bio); cor=mix(cor,vec3(.52,.51,.48),sal*.6); vec2 ci=floor(q/vec2(.9,.7)); vec2 cp=(ci+.2+.6*h2(ci+77.))*vec2(.9,.7), cd=q-cp; float fe=step(.90,h1(ci+91.))*lado; float gota=exp(-dot(cd,cd)/.00012), cho=step(cd.y,0.)*exp(cd.y/.16)*exp(-pow((cd.x+(r1.g-.5)*.01)/.007,2.)); cor=mix(cor,vec3(.16,.062,.022),fe*uGasto*clamp(gota+cho*.7,0.,1.)*.8);
      rug=clamp(.80+.12*(ls-1.)-.10*bio+.06*tom,.55,.97); }
    else { // borracha vermelha de impermeabilizar, em cima da marca da forma
      float sol=clamp(smoothstep(.55,.0,topo/alt)*.75+.35*r0.r-.12+step(.6,nl.y),0.,1.)*uGasto; vec3 t=uTinta*mix(.93,1.07,tom)*mix(.90,1.08,pano)*(.93+.14*r0.r)*mix(1.,ls,.16)*mix(1.,la,.10);
      // retoque de rolo: remendo retangular de outro lote de tinta
      vec2 re=vec2(3.7,1.9), ri=floor(q/re), rf=fract(q/re); vec2 rm=h2(ri+5.)*.35+.06; float rq=step(.72,h1(ri+17.))*step(rm.x,rf.x)*step(rf.x,rm.x+.45)*step(rm.y+(r1.g-.5)*.03,rf.y)*step(rf.y,rm.y+.5); t=mix(t,t*vec3(1.10,.80,.78),rq*.55*uGasto); sol*=1.-.55*rq;
      vec3 giz=vec3(.50,.150,.115)*(.9+.2*r1.r); cor=mix(t,giz,sol*.46); cor*=1.-.34*tJ*lado-.50*ej-.42*anel;
      cor=mix(cor,vec3(.055,.030,.026)*(.8+.5*r1.g),clamp(esc*.16+largo*.10,0.,.9)*uGasto); float lava=lado*smoothstep(.80,.97,texture2D(tRu,vec2(q.x*.41+.3,q.y*.13)).b)*desce; cor=mix(cor,cor*1.22+vec3(.012),lava*.5*uGasto);
      // bolha estourada e lasca na quina: aparece o cinza de baixo, com a beira da película levantada
      float lm=ruL(q*.80+.3,2.).r*.93+r2.g*.05; float li=smoothstep(.948,.952,lm+.16*exp(-quina/.012)*uGasto+.012*smoothstep(1.2,.0,vP.y-uCx0.y)); float be=smoothstep(.937,.948,lm+.16*exp(-quina/.012)*uGasto+.012*smoothstep(1.2,.0,vP.y-uCx0.y))-li; li*=uGasto; cor=mix(cor,cru*.95,li); cor*=1.-.25*be*uGasto; ao*=1.-.25*li;
      float cas=per; vec2 cu=q*7.; float c0=texture2D(tRu,cu).g; gd+=(vec2(texture2D(tRu,cu+vec2(.004,0.)).g,texture2D(tRu,cu+vec2(0.,.004)).g)-c0)*.10*cas*(1.-li);
      rug=mix(.36,.62,clamp(sol*.8+esc*.6,0.,1.))+.05*(r1.g-.5); rug=mix(rug,.86,li); }
    // peitoril, topo e pé: pó no que olha para cima, respingo e mão até 1,6 m
    float po=smoothstep(.6,.9,nl.y); cor=mix(cor,vec3(.13,.115,.095),po*uGasto*(.45+.35*r1.r)); rug=mix(rug,.92,po*.7); float pe=uCx0.w*smoothstep(.55,.0,vP.y-uCx0.y+.35*(r1.r-.5)); cor=mix(cor,vec3(.060,.052,.044),pe*.70*uGasto); float mao=uCx0.w*smoothstep(1.9,1.2,vP.y-uCx0.y)*smoothstep(.5,.9,r0.r*.5+r1.r*.5); cor*=1.-.30*mao*uGasto; rug-=.10*mao;
    float fm=lado*uChuva*smoothstep(.45,.75,f1*.6+f2*.4+.35*desce); molha=max(fm,uChuva*po); }`,
  paralelo: /* glsl */`
  uniform sampler2D tA, tAn, tG; uniform vec4 uPed; uniform float uGasto;
  void corpo(vec2 q, vec3 nl){ // granito rachado a martelo, em fiada; areia e sujeira na junta
    vec4 r0=texture2D(tRu,q*.047+.2), r1=texture2D(tRu,q*.21); vec2 w=(vec2(ruL(q*.21,3.).r,ruL(q*.21+.5,3.).r)-.5)*.030; vec2 p=q+w; float hr=uPed.y; float j=floor(p.y/hr); float of=h1(vec2(j,3.))*uPed.x; float i=floor((p.x+of)/uPed.x); float fx=(p.x+of)/uPed.x-i;
    float c0=(h1(vec2(i,j))-.5)*.36, c1=(h1(vec2(i+1.,j))-.5)*.36; if(fx<c0){ i-=1.; c1=c0; c0=(h1(vec2(i,j))-.5)*.36; fx+=1.; } else if(fx>1.+c1){ i+=1.; fx-=1.; c0=c1; c1=(h1(vec2(i+1.,j))-.5)*.36; }
    vec2 id=vec2(i,j), r=h2(id+13.), s=h2(id+47.); float W=(1.+c1-c0)*uPed.x; vec2 hs=vec2(W,hr)*.5-uPed.z*(.8+.7*s.x); vec2 c=vec2((fx-c0)*uPed.x-W*.5,(p.y/hr-j-.5)*hr); float an=(r.x-.5)*.10; c=mat2(cos(an),sin(an),-sin(an),cos(an))*c;
    float ra=.012+.012*r.y; vec2 b0=abs(c)-hs+ra; float ir=(ruL(q*.9+r,3.).r-.5)*.022+(ruL(q*2.1+s,2.5).r-.5)*.009; float d=length(max(b0,0.))+min(max(b0.x,b0.y),0.)-ra+ir; float per=1.-smoothstep(.0015,.0070,px);
    float pe=1.-smoothstep(-px*.5,px*.5+.0006,d); float pm=mix(.80,pe,min(1.,.03/px)); // longe: média entre pedra e junta
    vec2 dg=(b0.x>0.&&b0.y>0.)?normalize(b0)*sign(c):(b0.x>b0.y?vec2(sign(c.x),0.):vec2(0.,sign(c.y))); float bor=exp(-max(-d,0.)/.0085); float vis=min(1.,.02/px);
    vec2 u=(mat2(cos(r.x*6.28),sin(r.x*6.28),-sin(r.x*6.28),cos(r.x*6.28))*q+r*9.)/.62; vec2 X=dFdx(q)/.62,Y=dFdy(q)/.62; vec3 a=tGr(tA,u,X,Y).rgb, an3=tGr(tAn,u,X,Y).rgb; vec2 u2=q/1.1+s*5.; vec3 g2=tGr(tG,u2,dFdx(q)/1.1,dFdy(q)/1.1).rgb; float la=lum(a)/.19, lg=lum(g2)/.10;
    vec3 pal=mix(vec3(.330,.318,.298),vec3(.235,.232,.228),step(.55,r.y)); pal=mix(pal,vec3(.355,.300,.262),step(.84,s.y)); pal=mix(pal,vec3(.165,.163,.162),step(.90,s.x)); vec3 ped=pal*(.82+.36*r.x)*mix(1.,la,.70)*mix(1.,clamp(lg,.4,1.8),.40);
    float gra=per*step(.86,texture2D(tRu,q*5.3+r).g); ped=mix(ped,ped*2.1+.03,gra*.35); float mic=per*step(texture2D(tRu,q*6.1+s).g,.12); ped*=1.-.55*mic; // quartzo e mica
    vec2 pg=floor(q/.0075+(texture2D(tRu,q*2.1).rg-.5)*1.5); float seixo=h1(pg); vec3 jt=mix(vec3(.105,.094,.078),vec3(.26,.245,.22)*(.5+.8*h1(pg+7.)),step(.62,seixo)*per)*(.55+.7*texture2D(tRu,q*1.7).g)*mix(1.,la,.5); float mus=smoothstep(.74,.86,r0.r)*uGasto; jt=mix(jt,vec3(.045,.060,.020),mus*.7); vec2 bi=floor(q/.31); vec2 bp=(bi+h2(bi+5.))*.31; 
    float uso=smoothstep(.35,.75,r0.r); cor=mix(jt,ped*mix(.86,1.10,uso),pm); cor*=mix(1.,.72,bor*pe*vis*.8); rug=mix(.93,mix(.78,.50,uso*uGasto)+.10*(la-1.),pm); ao=mix(1.,mix(.58,1.,pe),vis)*mix(1.,.80,bor*vis);
    gd=dg*bor*1.05*pe*vis+(h2(id+71.)-.5)*.10*pe*vis+gr(an3)*.85*pm; { vec2 k=q*1.6+r*3.; float k0=ruL(k,3.).r; gd+=(vec2(ruL(k+vec2(.012,0.),3.).r,ruL(k+vec2(0.,.012),3.).r)-k0)*1.1*pe*vis; } gd*=1.; float ch=risco(length(q-bp),.011*step(.955,h1(bi+9.)),px); cor=mix(cor,vec3(.030,.029,.028),ch*.85*step(d,-.004)); cor*=1.-.22*smoothstep(.55,.85,r1.r)*uGasto;
    poca=uChuva*smoothstep(.52,.66,(1.-r0.r)*.7+(1.-pe)*.35); molha=uChuva; }`,
  placa: /* glsl */`
  uniform sampler2D tA, tAn, tG, tGn; uniform vec4 uPl; uniform float uGasto;
  void corpo(vec2 q, vec3 nl){ // calçada da Paulista: concreto moldado no lugar, vassourado, com junta de latão
    vec2 pc=q/uPl.xy, id=floor(pc), f=fract(pc); vec2 r=h2(id+7.), s=h2(id+31.); vec2 e=min(f,1.-f)*uPl.xy; float d=min(e.x,e.y); vec4 r0=texture2D(tRu,q*.053+.3), r1=texture2D(tRu,q*.27+.1), r2=texture2D(tRu,q*2.3); float per=1.-smoothstep(.0012,.0055,px);
    vec2 uv=(r.x>.5?q.yx:q)/1.7+r*5.; vec2 X=dFdx(uv),Y=dFdy(uv); vec3 g=tGr(tG,uv,X,Y).rgb, gn=tGr(tGn,uv,X,Y).rgb; semRep(q/.8); vec3 a=le3(tA); float la=lum(a)/.19, lg=lum(g)/.10;
    cor=vec3(.232,.224,.207)*(.86+.28*s.x)*mix(1.,clamp(lg,.4,1.8),.42)*mix(1.,la,.34)*(.86+.28*r0.r); rug=.80; ao=1.; gd=gr(gn)*.6; if(px<.014) gd+=gr(le3(tAn))*.40;
    { float v=q.y+(r1.g-.5)*.004; vec2 k=vec2(q.x*.8,v*13.)+r*3.; float b0=texture2D(tRu,k).g, b1=texture2D(tRu,k+vec2(0.,.03)).g; float bv=per*smoothstep(.03,.05,d); gd.y+=(b1-b0)*1.0*bv; cor*=1.-.10*(b0-.5)*bv; } // vassoura
    float lis=smoothstep(.055,.045,d)*step(.006,d); cor*=1.+.05*lis; gd*=1.-.5*lis; // borda desempenada
    float lat=risco(d,.0020,px), fr=risco(abs(d-.0032),.0010,px); vec3 cl=mix(vec3(.34,.23,.085),vec3(.10,.085,.055),smoothstep(.3,.8,r1.r)); cor=mix(cor,cl,lat); cor*=1.-.6*fr; metal=lat*.85; rug=mix(rug,mix(.34,.62,r1.r),lat);
    // troca de placa: concreto mais novo. Trinca que sai da grelha. Chiclete velho. Gordura. Pingo.
    float nova=step(.90,s.y); cor=mix(cor,cor*1.22,nova*.7); float cam=smoothstep(.30,.70,r0.r); cor*=1.-uGasto*.40*cam*(.4+.8*r1.r);
    for(int k=0;k<2;k++){ float tm=k==0?.42:.27; vec2 ci=floor(q/tm+float(k)*3.7); vec2 cr=h2(ci+float(k)*19.); vec2 cp=(ci-float(k)*3.7+.15+.7*cr)*tm; vec2 dd=q-cp; float rr=.009+.012*h1(ci+3.); float an=atan(dd.y,dd.x); float dq=length(dd)*(1.+.09*sin(an*2.+cr.x*9.)+.045*sin(an*3.+cr.y*7.)); float on=step(1.-.22*uGasto,h1(ci+41.+float(k))); float m=on*clamp((rr-dq)/max(px,.0012)+.5,0.,1.)*min(1.,rr*2./px); cor=mix(cor,mix(vec3(.050,.049,.046),vec3(.17,.165,.155),step(.7,cr.y)),m*.86); rug=mix(rug,.58,m); gd+=on*normalize(dd+1e-5)*exp(-pow((dq-rr)/.0022,2.))*.35*per; }
    vec2 oi=floor(q/1.9); vec2 op=(oi+.2+.6*h2(oi+3.))*1.9; float od=length(q-op)/(.05+.20*h1(oi+8.))+(r1.r-.5)*.9; float ol=step(.66,h1(oi+12.))*smoothstep(1.,.35,od)*uGasto; cor*=1.-.50*ol; rug-=.16*ol; float bolha=per*step(.972,r2.g); cor*=1.-.55*bolha; float jd=exp(-d/.018)*(.4+.6*r1.g); cor*=1.-.32*jd*uGasto*(1.-lat);
    poca=uChuva*smoothstep(.62,.74,ruL(q*.053+.3,2.).r*.62+.34*ruL(q*.21+.6,2.5).r+.04*(1.-lg)); molha=uChuva; }`,
  asfalto: /* glsl */`
  uniform sampler2D tA, tAn, tAd, tT; uniform vec4 uFx; uniform float uGasto;
  void corpo(vec2 q, vec3 nl){ // uFx: z da primeira faixa, largura da faixa, quantas faixas, 1 = rua corre em x
    vec2 p=uFx.w>.5?q:q.yx; float fl=(p.y-uFx.x)/uFx.y, fi=floor(fl), ff=fract(fl), den=step(0.,fl)*step(fl,uFx.z); vec4 r0=texture2D(tRu,q*.031+.6), r1=texture2D(tRu,q*.17+.2), r2=texture2D(tRu,q*1.1+.5); float per=1.-smoothstep(.0012,.0055,px);
    semRep(q/1.25); vec3 a=le3(tA), ad=le3(tAd); vec2 an=px<.014?gr(le3(tAn)):vec2(0.); float la=lum(a)/.19, alt=ad.g; semRep(q/2.); float lt=.9; if(px<.014&&r0.r>.35) lt=lum(le3(tT))/.095;
    float ge=.5+.5*r0.r; vec3 lig=vec3(.040,.040,.040), ped=mix(vec3(.128,.124,.117),vec3(.086,.085,.083),step(.5,r2.g)); float ex=mix(.55,smoothstep(.45,.78,alt+.30*(la-1.)+.18*uGasto),mix(.25,1.,per)); cor=mix(lig,ped,ex*.72*uGasto+.10)*mix(1.,la,mix(.30,.60,per))*(.80+.40*r0.r); rug=mix(.90,.76,ex); gd=an*1.15; ao=mix(.70,1.,smoothstep(.25,.6,alt));
    float per2=per; float lc=step(.90,texture2D(tRu,q*4.7).g)*per2; cor=mix(cor,ped*1.7,lc*.30);
    // trilha do pneu polida e escura, óleo no meio da faixa, borracha antes do semáforo fica por conta do decalque
    float on=(r1.r-.5)*.10; float tr=den*(exp(-pow((ff-.24+on)/.095,2.))+exp(-pow((ff-.76+on)/.095,2.))); cor*=1.-.27*tr*uGasto; rug-=.13*tr*uGasto; gd*=1.-.35*tr; float ole=den*exp(-pow((ff-.5+on)/.075,2.))*smoothstep(.30,.85,ruL(q*.17+.2,3.).r*.5+ruL(vec2(p.x*.023,.3+fi*.21),3.).r*.5); cor=mix(cor,vec3(.022,.021,.021),ole*.42*uGasto); rug-=.10*ole;
    // emenda entre faixas, trinca e couro de jacaré onde a base cedeu
    float jz=min(ff,1.-ff)*uFx.y+(r1.g-.5)*.02; float jj=den*risco(jz,.0045,px)*smoothstep(.2,.5,r1.r); float cede=smoothstep(.70,.88,r0.r*.6+texture2D(tRu,q*.09+.1).r*.4+.10*tr)*uGasto; float tc=mix(.16,smoothstep(.80,.42,lt),1.-smoothstep(.002,.012,px))*cede; cor*=1.-.70*tc-.55*jj; ao*=1.-.35*tc; rug=mix(rug,.95,tc);
    { float a1=ruL(q*.047+.15,1.).r-.5+(ruL(q*.31,2.).r-.5)*.10, b1=ruL(q*.083+.55,1.).r-.5+(ruL(q*.37+.2,2.).r-.5)*.12; float da=abs(a1)/max(length(vec2(dFdx(a1),dFdy(a1))),1e-6)*px, db1=abs(b1)/max(length(vec2(dFdx(b1),dFdy(b1))),1e-6)*px; float ond=smoothstep(.42,.62,ruL(q*.019+.4,1.).r)*uGasto; float lg1=.0016+.0040*r2.r; float tl=max(risco(da,lg1,px)*ond,risco(db1,lg1*.7,px)*ond*smoothstep(.45,.7,ruL(q*.041,2.).r)); cor*=1.-.80*tl; ao*=1.-.4*tl; float bq=max(exp(-da/.018)*ond,0.); cor*=1.-.16*bq; }
    // remendo de concessionária: corte reto, massa mais nova, betume brilhante na borda
    for(int k=0;k<2;k++){ vec2 cs=k==0?vec2(7.3,3.1):vec2(13.7,5.9); vec2 u=p/cs+float(k)*.37, ci=floor(u), cf=(fract(u)-.5)*cs; vec2 cr=h2(ci+23.+float(k)*7.); float ok=step(k==0?.80:.72,h1(ci+61.+float(k))); vec2 h=k==0?vec2(.35+.9*cr.x,.30+.6*cr.y):vec2(.28,2.4)*(.8+.4*cr); vec2 b=abs(cf-(cr-.5)*cs*.25+(r1.g-.5)*.012)-h; float d=max(b.x,b.y); float m=ok*clamp(-d/max(px,.003)+.5,0.,1.); vec3 nv=mix(vec3(.036,.036,.038),vec3(.090,.089,.088),cr.y*.7)*mix(1.,la,.55)*(.9+.2*r1.r); cor=mix(cor,nv,m*.92); rug=mix(rug,.86,m); float bt=ok*risco(abs(d+.004)+(r2.g-.5)*.012,.022*(.6+.8*r1.r),max(px,.002)); cor=mix(cor,vec3(.014,.014,.015),bt*.88); rug=mix(rug,.42,bt*.8); gd*=1.-.65*bt; }
    // selante de trinca, em cobrinha
    { float sx=p.y-uFx.x-uFx.y*(fi+.5)+(ruL(vec2(p.x*.021,fi*.3),4.).r-.5)*1.7; float sl=den*step(.45,h1(vec2(fi,floor(p.x/19.))))*risco(abs(sx),.017*(.7+.6*r1.g),px); cor=mix(cor,vec3(.013),sl*.9); rug=mix(rug,.38,sl*.8); gd*=1.-.7*sl; }
    cor=mix(cor,vec3(.12,.105,.085)*(.6+.6*r1.g),uGasto*.40*smoothstep(uFx.y*.18,.0,min(abs(p.y-uFx.x),abs(p.y-uFx.x-uFx.y*uFx.z)))); // pó na sarjeta
    float ba=(1.-ruL(q*.031+.6,2.).r)*.52+tr*.22+(1.-alt)*.07+.20*ruL(q*.13,2.5).r; poca=uChuva*smoothstep(.56,.68,ba); molha=uChuva; }`,
};
export const FOTO = { bloco: { tG: ['grao_c', 'cor'], tGn: ['asfalto_h', 'normal'] }, mosaico: { tG: ['grao_c', 'cor'], tGn: ['asfalto_h', 'normal'] }, concreto: { tA: ['forma_a', 'cor'], tB: ['forma_b', 'cor'], tBn: ['forma_b', 'normal'], tBd: ['forma_b', 'dados'], tS: ['sujo_c', 'cor'], tSn: ['sujo_c', 'normal'] }, paralelo: { tA: ['asfalto_h', 'cor'], tAn: ['asfalto_h', 'normal'], tG: ['grao_c', 'cor'] }, placa: { tA: ['asfalto_h', 'cor'], tAn: ['asfalto_h', 'normal'], tG: ['grao_c', 'cor'], tGn: ['grao_c', 'normal'] }, asfalto: { tA: ['asfalto_h', 'cor'], tAn: ['asfalto_h', 'normal'], tAd: ['asfalto_h', 'dados'], tT: ['trinca_c', 'cor'] } };
