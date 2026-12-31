# Pele viva no material do MetaHuman: mesma conta e mesmo número de melanina no rosto, no pescoço, no braço e na mão. As rugas que mexem continuam sendo as dele.
import re
import unreal as X
E=X.EditorAssetLibrary; ML=X.MaterialEditingLibrary; MP=X.MaterialProperty; T='/Game/Gente/Pele/Tex/'
VISTA=('frente','esq','dir'); SUF=('mse','opp','ccl','n')
GENTE={'ELE_2':dict(Melanina=.275,Olho=171.85,Nariz=166.78,Boca=164.65,Queixo=160.3,Pup=6.57,Meio=.035,PontaNariz=13.04,FrenteOrelha=.94,OmbroX=18.1,CotoveloX=36.4,PunhoX=50.84,PunhoY=16.58,PunhoZ=104.29),
       'ELE_3':dict(Melanina=.108,Olho=165.74,Nariz=160.73,Boca=159.2,Queixo=152.9,Pup=6.5,Meio=-.02,PontaNariz=13.27,FrenteOrelha=-.5,OmbroX=19.,CotoveloX=35.9,PunhoX=49.43,PunhoY=15.44,PunhoZ=100.72)}
import bala_mat as BALA                                  # furo de bala: a conta fica lá, igual para pele e pano
GERAL=dict(Forca=.75,Cora=1.5,ForcaRelevo=.7,ForcaBrilho=.8,ForcaMicro=1.,ForcaMao=1.,ForcaVeia=.7,ForcaBraco=.9,QuebraRuga=1.,Raspa=1.,Avanca=2.1,ForcaTendao=1.,Nuca=0.,Fecha=0.,Coroa=0.,SobPano=0.,MusculoD=0.,MusculoE=0.,Roxo=0.)
COMUM='''
#define LE(t,u) Texture2DSample(t, View.MaterialTextureBilinearClampedSampler, u)
float3 n0 = normalize(Np); float Ep = 640/Pup; float ax = abs(P.x-Meio);
float v = P.z>Nariz ? lerp(1000,1450,(Olho-P.z)/(Olho-Nariz)) : P.z>Boca ? lerp(1450,1660,(Nariz-P.z)/(Nariz-Boca)) : P.z>Queixo ? lerp(1660,2100,(Boca-P.z)/(Boca-Queixo)) : 2100+(Queixo-P.z)*Ep;
v += 200; float2 uf = float2(1024+(P.x-Meio)*Ep, v)/float2(2048,4096);
float2 ul = float2(200+(PontaNariz-P.y)*930/(PontaNariz-FrenteOrelha), v)/float2(2048,4096);
float wf = smoothstep(.12,.62,n0.y); float we = smoothstep(-.6,.6,P.x-Meio);
#define MIX(a,b,c) (LE(a,uf)*wf + (LE(b,ul)*we + LE(c,ul)*(1-we))*(1-wf))
float3 mse = MIX(frente_mse,esq_mse,dir_mse).rgb, opp = MIX(frente_opp,esq_opp,dir_opp).rgb, ccl = MIX(frente_ccl,esq_ccl,dir_ccl).rgb;
float2 nf = LE(frente_n,uf).rg*2-1, ne = LE(esq_n,ul).rg*2-1, nd = LE(dir_n,ul).rg*2-1;
float3 d = float3(1,0,0)*nf.x*wf + float3(0,0,-1)*nf.y*wf; float2 nl = (ne*we+nd*(1-we))*(1-wf); d += float3(0,-1,0)*nl.x + float3(0,0,-1)*nl.y;
// fora da folha (ombro, costas, braço e mão): base de cada parte, sem divisa
float dentro = max(smoothstep(-2,1,P.z-Queixo), smoothstep(10.2,7.5,ax)*smoothstep(4090,3700,v)*smoothstep(-.2,.35,n0.y));
float tb = smoothstep(OmbroX,OmbroX+7,ax), ta = smoothstep(CotoveloX-5,CotoveloX+4,ax), tm = smoothstep(PunhoX-2,PunhoX+3,ax);
struct RU { float h(float3 p){ p=frac(p*.3183099+.1); p*=17; return frac(p.x*p.y*p.z*(p.x+p.y+p.z)); }
 float n(float3 x){ float3 i=floor(x),f=frac(x); f=f*f*(3-2*f); return lerp(lerp(lerp(h(i),h(i+float3(1,0,0)),f.x),lerp(h(i+float3(0,1,0)),h(i+float3(1,1,0)),f.x),f.y),lerp(lerp(h(i+float3(0,0,1)),h(i+float3(1,0,1)),f.x),lerp(h(i+float3(0,1,1)),h(i+float3(1,1,1)),f.x),f.y),f.z)*2-1; } } ru;
float r1 = ru.n(P*.55+7)*.6+ru.n(P*1.3+31)*.4, r2 = ru.n(P*4.1+13);
float2 base = lerp(lerp(lerp(Tronco.xy,Braco.xy,tb),Antebraco.xy,ta),Mao.xy,tm); float oleo = lerp(lerp(lerp(Tronco.z,Braco.z,tb),Antebraco.z,ta),Mao.z,tm);
// mão e antebraço, em cm a partir do punho: os ossos de cima das juntas são iguais (2 mm) nas três pessoas
float3 Q = float3(ax-PunhoX,P.y-PunhoY,P.z-PunhoZ), nq = float3(n0.x*sign(P.x-Meio),n0.y,n0.z);
static const float3 J[14] = {float3(4.09,7.66,-2.67),float3(4.89,10.35,-6.57),float3(4.73,11.72,-8.89),float3(5.32,5.35,-4.05),float3(6.67,8.41,-8.14),float3(6.14,10.02,-11.06),float3(5.29,3.17,-5.32),float3(6.63,5.34,-9.33),float3(6.08,6.58,-12.24),float3(4.83,1.07,-6.37),float3(5.36,2.36,-9.72),float3(4.97,3.15,-11.76),float3(-2.02,7.5,-.99),float3(-1.55,10.27,-3.45)};
float palma = tm*smoothstep(.15,.65,-n0.x*sign(P.x)); base.x *= lerp(1,.62,smoothstep(.1,.75,-n0.x*sign(P.x))*tb*(1-tm)); base = lerp(base, float2(.13,.27), palma);
base *= 1+float2(.07,.16)*r1+float2(.05,.10)*r2;
struct VE { float um(float t,float s,float l,float c){ float e=(s-c)/l; return exp(-e*e); }
 float h(float3 q,float3 a,float3 e1,float3 e2){ float t=dot(q,a), s=dot(q,e2)+.35*sin(t*.55)+.18*sin(t*1.37+1.3); float f=smoothstep(-22,-16,t)*smoothstep(1.5,-1.5,t);
  return f*(um(t,s,.24,.9+.05*t)+.7*um(t,s,.19,-1.1-.11*t)*smoothstep(-4,-9,t)+.6*um(t,s,.17,1.0+.24*(t+9))*smoothstep(-10,-7,t)); } } ve;
float3 ea = normalize(float3(14.4,17.6,-17.2)), e1 = float3(.92,.2,.33); e1 = normalize(e1-ea*dot(e1,ea)); float3 e2 = cross(ea,e1);
float dorso = ta*smoothstep(0,.45,dot(nq,e1)), VEIA = ve.h(Q,ea,e1,e2)*dorso*ForcaVeia;
// tendões: relevo em cm, nunca mais de 0,9 mm. T: indicador, outros dedos, punho (lado da palma); mu: músculo. A cinta do punho segura: somem antes da dobra
struct TE { float corda(float r,float l,float w){ float e=(r-l)/w; return exp(-e*e); }
 float h(float3 q,float3 nn,float3 a,float3 e1,float3 e2,float3 T,float mu){ float t=dot(q,a), r=-dot(q,e2), o=0; const float3 no_[4]={float3(4.09,7.66,-2.67),float3(5.32,5.35,-4.05),float3(5.29,3.17,-5.32),float3(4.83,1.07,-6.37)}, pol=float3(-2.02,7.5,-.99);
  float cinta = t>0 ? smoothstep(1.4,4.2,t) : .45*smoothstep(-5,-2.6,t)*smoothstep(-1.4,-2.8,t);
  float cimad = smoothstep(0,.45,dot(nn,e1)), baixo = smoothstep(.05,.5,-dot(nn,e1));
  const float al[4]={.55,.25,-.05,-.45}, at[4]={.090,.090,.082,.070};
  for(int k=0;k<4;k++){ float3 K=no_[k]; float tk=dot(K,a), rk=-dot(K,e2), lin = t>0 ? lerp(al[k],rk,saturate(t/tk)) : al[k]; o=max(o,at[k]*(k==0?T.x:T.y)*corda(r,lin,.27)*smoothstep(tk+.1,tk-1.1,t)*cinta*cimad); }
  { float3 A=pol, B=a*-.4-e2*2.1+e1*.7, d=normalize(A-B), ld=normalize(-e2*.75+e1*.65), sd=normalize(cross(d,ld)); float u=dot(q-B,d), L=length(A-B); o=max(o,.080*T.y*corda(dot(q-B,sd),0,.29)*smoothstep(1.0,2.6,u)*smoothstep(L-.2,L-1.4,u)*smoothstep(.25,.7,dot(nn,ld))); }
  const float rp[3]={.15,1.15,-1.95}, ap[3]={.090,.082,.070}, wp[3]={.19,.23,.24};
  for(int m=0;m<3;m++) o=max(o,ap[m]*T.z*corda(r,rp[m]*(1-.02*(-t-3)),wp[m])*smoothstep(-.8,-2.6,t)*smoothstep(-9.5,-5.5,t)*baixo);
  float3 F=(no_[0]*.55+pol*.45)*.62+float3(0,.4,0), qf=q-F; o+=.20*mu*exp(-dot(qf,qf)/(1.35*1.35))*cimad;      // carne entre o polegar e o indicador
  float x1=(t+17)/5.2; o+=.24*mu*exp(-x1*x1-(r-.4)*(r-.4)/5)*cimad; return o; } } te;
float ladoE = step(Meio,P.x); float3 TT = lerp(TendaoD,TendaoE,ladoE); float MU = lerp(MusculoD,MusculoE,ladoE);
mse = lerp(float3(base,0),mse,dentro); opp = lerp(float3(oleo*(1+.3*r2),.2,0),opp,dentro); ccl *= dentro; d *= dentro;
'''
COR='''#define DQ(p,g) (dot((p)-g.xyz,(p)-g.xyz)/max(g.w,.5))
float junta = 0, unha = 0, lua = 0;
if (tm > .01) {
 for (int i=0;i<14;i++) { float3 q = Q-J[i]; float r = i%3==0&&i<12 ? 1.05 : .72; float3 D = i>11 ? float3(-.2,.7,.68) : float3(.92,.2,.33); junta = max(junta, exp(-dot(q,q)/(r*r))*smoothstep(-.1,.5,dot(nq,D))); }
 for (int k=0;k<5;k++) { int e = k<4 ? k*3+2 : 13; float3 fr = normalize(J[e]-J[e-1]); float3 D = k>3 ? float3(-.2,.7,.68) : float3(.92,.2,.33); D = normalize(D-fr*dot(D,fr)); float3 q = Q-J[e]; float z = k==3 ? .8 : k==4 ? 1.2 : 1;
  float2 g = float2((dot(q,fr)-1.5*z)/(.62*z), dot(q,cross(fr,D))/(.56*z)); float m = smoothstep(1.2,.8,pow(pow(abs(g.x),2.6)+pow(abs(g.y),2.6),.385))*smoothstep(.25,.5,dot(nq,D)); unha = max(unha,m); lua = max(lua,m*smoothstep(-.45,-.8,g.x)); }
}
junta *= 1-unha; mse.g *= 1+junta*1.1*ForcaMao; mse.r *= 1+junta*.12*ForcaMao;
float VERM = 0; if (dot(GolpeF,1)+dot(GolpeF2,1) > .001) { float3 pt_ = P+.45*float3(ru.n(P*.9+3),ru.n(P*.9+17),ru.n(P*.9+41)); float nn = 1+.35*r1+.25*r2; VERM = saturate(dot(GolpeF, exp(-nn*float3(DQ(pt_,GolpeA),DQ(pt_,GolpeB),DQ(pt_,GolpeC))))+dot(GolpeF2, exp(-nn*float3(DQ(pt_,GolpeG),DQ(pt_,GolpeH),DQ(pt_,GolpeK))))); mse.g += VERM*(.62+.16*r2)*(1-.6*Roxo); }      // onde pegou: sangue sobe na pele, borda torta
mse.g += FR*.10; float M = Melanina*pow(max(mse.r,.01)/.78,.85), S = .0094*pow(max(mse.g*Cora,.02)/.135,1.45);
float2 u = float2(sqrt(saturate(M/.60))*127+.5, sqrt(saturate(S/.12))*63+.5)/float2(128,64);
float3 c = pow((Texture2DSampleLevel(Lut,View.MaterialTextureBilinearClampedSampler,u,0).rgb+.055)/1.055,2.4);
c *= 1-mse.b*float3(.24,.115,.035); c *= 1-ccl.r*float3(.17,.24,.27); c *= 1-ccl.b*float3(.46,.44,.38);
c = lerp(c, lerp(c,c*float3(1.12,1.2,1.3)+float3(.03,.015,.015),.8)+lua*.03, unha*ForcaMao);
c *= 1-VEIA*float3(.16,.07,.05); c *= lerp(1, float3(.60,.46,.62), saturate(VERM*1.2)*Roxo);
// têmpora e testa: raiz do cabelo na pele, torta e com falha, passando um pouco dos fios para a divisa não ser um corte
float avz = Avanca*Ep/2048*(1+.6*r1); float cab = LE(frente_opp,uf+float2(sign(P.x-Meio)*avz*saturate(ax/4),-avz*.35)).b*wf + (LE(esq_opp,ul+float2(avz,0)).b*we + LE(dir_opp,ul+float2(avz,0)).b*(1-we))*(1-wf);
if (Fecha > 0) for (int s=-2;s<=2;s++) { float2 o = float2(avz*.6, s*.7*Ep/4096); cab = max(cab, Fecha*(LE(esq_opp,ul+o).b*we + LE(dir_opp,ul+o).b*(1-we))*(1-wf)); }      // fecha a falha entre o tufo da têmpora e o cabelo
cab *= smoothstep(Olho-1.6,Olho+.6,P.z)*dentro*Raspa;
cab = max(cab, Nuca*smoothstep(FrenteOrelha-2.2,FrenteOrelha-4.2,P.y+.8*r1)*smoothstep(Boca-3.2,Boca+1.2,P.z+1.1*r1)); cab = max(cab, Nuca*smoothstep(FrenteOrelha+3.2,FrenteOrelha+.6,P.y+.9*r1)*smoothstep(Olho+.2,Olho+2.4,P.z+.6*r1));      // raiz atrás da orelha e na nuca
cab = max(cab, Coroa*smoothstep(FrenteOrelha+9.5,FrenteOrelha+7.2,P.y+.7*r1)*smoothstep(Olho+5.2,Olho+7.4,P.z+.9*r1+.28*max(0,FrenteOrelha+2-P.y)));      // couro do alto da cabeça: raiz escura embaixo do fio
float3 pf = P + .05*float3(ru.n(P*2.3),ru.n(P*2.3+5),ru.n(P*2.3+9)); float gir = ru.n(P*1.7+3)*.9; float2 hv = float2(pf.y+pf.x*sign(P.x)*.7, pf.z); hv = float2(hv.x*cos(gir)-hv.y*sin(gir), hv.x*sin(gir)+hv.y*cos(gir));
float perto = saturate(1.4-length(fwidth(P))*30); float fio = lerp(.35, smoothstep(.18,.5,ru.n(float3(hv.x*24,hv.y*6,3))), perto);
c *= 1-saturate(cab*lerp(.22+.62*fio,.62+.30*fio,Nuca))*float3(.80,.84,.86);
Aspero = lerp(RB,.63-.25*opp.r,ForcaBrilho*Forca); Espelho = lerp(SB,.5-.32*ccl.r,ForcaBrilho*Forca);
Aspero = lerp(Aspero,.30,unha*ForcaMao);
float pescoco = smoothstep(Queixo+3,Queixo-3,P.z)*smoothstep(-1,-5,P.y-PontaNariz); // debaixo do queixo a cor passa a ser toda a nossa, senão o corpo de origem aparece
float3 cor = lerp(BC,c,max(Forca,max(tb,pescoco)*ForcaBraco)); cor = lerp(cor, c*.6, saturate(cab*Coroa*1.25));      /* embaixo do cabelo a pele de origem nao vaza */
float br = saturate(FR*(1+.22*r2)); cor *= exp(-br*float3(.58,1.18,1.02));      // roxo escurece a pele, não pinta por cima
cor = lerp(cor, float3(.115,.012,.010)*(1+.35*r2), saturate(FC*2.6));      /* fundo do corte, mais escuro embaixo da beirada de cima */ float eb = FE*lerp(1,1.25,FerA.x);
cor = cor*exp(-eb*float3(3.3,14,14)) + float3(.044,.0017,.0015)*(1-exp(-eb*9))*lerp(1,.45,FerA.x);      // fino vermelho, grosso quase preto
float mo = saturate((FE-.07)*8); Aspero = lerp(Aspero, lerp(v < 1700 ? .23 : .18,.45,FerA.x*saturate(1.3-FE*3)), mo); Espelho = lerp(Espelho,.5,mo); float fu = saturate(FC*2.6-.2); Aspero = lerp(Aspero,.34,fu); Espelho *= 1-.85*fu;      /* o fundo do corte nao espelha a janela: fica escuro, e o fio em volta brilha */
'''+BALA.PELE_COR+'return cor;\n'
RELEVO='''// relevo fino do Designer, 1 volta = 2 cm de pele, por posição: não depende do mapa da peça
float3 wt = pow(abs(n0),4); wt /= wt.x+wt.y+wt.z; float fm = ForcaMicro*(1-dentro)*(1-.6*palma)*lerp(1,.35,tm);
float2 mx = Texture2DSample(Micro,View.MaterialTextureBilinearWrapedSampler,P.yz*.5).rg*2-1, my = Texture2DSample(Micro,View.MaterialTextureBilinearWrapedSampler,P.xz*.5).rg*2-1, mz = Texture2DSample(Micro,View.MaterialTextureBilinearWrapedSampler,P.xy*.5).rg*2-1;
d += fm*(wt.x*float3(0,mx.x,mx.y)+wt.y*float3(my.x,0,my.y)+wt.z*float3(mz.x,mz.y,0));
if (dorso > .01) { float3 gr = float3(ve.h(Q+float3(.05,0,0),ea,e1,e2),ve.h(Q+float3(0,.05,0),ea,e1,e2),ve.h(Q+float3(0,0,.05),ea,e1,e2))-ve.h(Q,ea,e1,e2); gr *= -20*.11*ForcaVeia*dorso; gr.x *= sign(P.x-Meio); d += gr/max(ForcaRelevo*Forca,.05); }
if (ta > .01 && dot(TT,1)+MU > .01) { float t0 = te.h(Q,nq,ea,e1,e2,TT,MU); float3 gt = float3(te.h(Q+float3(.04,0,0),nq,ea,e1,e2,TT,MU),te.h(Q+float3(0,.04,0),nq,ea,e1,e2,TT,MU),te.h(Q+float3(0,0,.04),nq,ea,e1,e2,TT,MU))-t0; gt *= -25*ForcaTendao; gt.x *= sign(P.x-Meio); d += gt/max(ForcaRelevo*Forca,.05); }
float3 p1=ddx(P),p2=ddy(P); float2 a1=ddx(UV),a2=ddy(UV); float de=a1.x*a2.y-a2.x*a1.y; float sg = de<0?-1:1;
float3 tg=normalize((p1*a2.y-p2*a1.y)*sg+1e-7), bt=normalize((p2*a1.x-p1*a2.x)*sg+1e-7);
// a ruga da bochecha dele é paralela demais: quebra a força dela em manchas, diferente em cada lado
float boch = dentro*smoothstep(2.2,3.4,ax)*smoothstep(Queixo,Queixo+2,P.z)*smoothstep(Olho-1.2,Olho-2.6,P.z);
float quebra = lerp(1, lerp(.25,1,saturate(.5+.8*ru.n(P*.95+float3(P.x>Meio?5:19,0,0)))), boch*QuebraRuga);
float mo = saturate((FE-.03)*9); d += float3(-FG.x,0,FG.y)*.85/max(ForcaRelevo*Forca,.05); quebra *= 1-.75*mo;
'''+BALA.PELE_RELEVO+BALA.RELEVO_FIM+'\n'
GOLPE='''// a carne do rosto: afunda onde pegou, atrasa embaixo do nariz (bochecha, boca, queixo) e incha. Os vetores chegam prontos, em cm no mundo
float ax = abs(Pv.x-Meio); float3 q = Pv-SocaP; float3 o = SocaD*exp(-dot(q,q)/9.5)*smoothstep(Queixo-.5,Queixo+2,Pv.z);
float mole = smoothstep(Nariz+3.2,Boca+.4,Pv.z)*smoothstep(Queixo+.2,Queixo+3.2,Pv.z)*smoothstep(8.2,6.2,ax)*smoothstep(FrenteOrelha,FrenteOrelha+4.5,Pv.y)*lerp(.75,1,smoothstep(.8,3.2,ax)); o += Mole*mole;
#define DV(g) dot(Pv-g.xyz,Pv-g.xyz)/5.5
o += Nw*(dot(GolpeI, exp(-float3(DV(GolpeA),DV(GolpeB),DV(GolpeC))))+dot(GolpeI2, exp(-float3(DV(GolpeG),DV(GolpeH),DV(GolpeK)))))*smoothstep(.55,1.3,length(float2((ax-3.2)/1.7,(Pv.z-Olho)/.75)));
/* inchaco pela folha (1 = 8 mm), sem mexer na beirada da palpebra, e o nariz quebrado em S: raiz volta, meio vai, ponta vai menos */
if (dot(FerR,1)+dot(abs(NarizV),1) > .001) { float Ep = 640/Pup; float v = 200+(Pv.z>Nariz ? lerp(1000,1450,(Olho-Pv.z)/(Olho-Nariz)) : Pv.z>Boca ? lerp(1450,1660,(Nariz-Pv.z)/(Nariz-Boca)) : lerp(1660,2100,(Boca-Pv.z)/(Boca-Queixo))); float x = Pv.x-Meio; float2 u = float2(.5+x*Ep/2048, v/4096);
 float a = Texture2DSampleLevel(Fe_corte,View.MaterialTextureBilinearClampedSampler,u,1).b, b = Texture2DSampleLevel(Fe_corte,View.MaterialTextureBilinearClampedSampler,float2(1-u.x,u.y),1).b; float2 ol = float2((ax-3.2)/1.7,(Pv.z-Olho)/.75); float abre = 1-exp(-dot(ol,ol)); float fr = smoothstep(FrenteOrelha+2,FrenteOrelha+4,Pv.y);
 o += Nw*fr*(v < 1700 ? (x>0 ? a*FerR.z : b*FerR.w)*.55*abre : (FerL.y>0 ? a : b)*FerR.y*.38);
 float t = (Olho-Pv.z)/(Olho-Nariz); float s3 = -.15*exp(-pow((t+.05)/.2,2)) + .40*exp(-pow((t-.42)/.26,2)) + .25*exp(-pow((t-1.)/.28,2)); o += NarizV*1.35*s3*smoothstep(2.3,.7,ax)*smoothstep(PontaNariz-3.8,PontaNariz-2.,Pv.y); }
/* pele debaixo da camiseta encolhe um pouco: com o braco erguido ela furava a manga */
o -= Nw*SobPano*smoothstep(Queixo-10.,Queixo-12.5,Pv.z-7*smoothstep(8.,11.,ax))*smoothstep(CotoveloX-9.5,CotoveloX-12.5,ax);
return o;'''
FOLHAS=('corte','nariz','boca','sup')
ZERADOS=('GolpeA','GolpeB','GolpeC','GolpeF','GolpeI','SocaP','SocaD','Mole','FerA','FerB','FerR','FerL','NarizV','GolpeG','GolpeH','GolpeK','GolpeF2','GolpeI2','TalhoA','TalhoB','TalhoDA','TalhoDB','TalhoC')+BALA.NOMES      # quem manda é o jogo; parado, tudo zero
FERIDA='''
/* ferida do rosto, folhas de prontos/feridas-rosto na mesma regua da vista frente. FerA: secura, corte da boca, corte sup esq, corte sup dir. FerB: quanto o sangue ja correu (nariz, boca, sup esq, sup dir). FerR: roxo (mesma ordem). FerL: lado do nariz, lado da boca */
struct FZ { float es(float2 a, float q){ return a.r*.8*saturate((q-a.g)/.05); } float ab(float r, float p){ return p > .01 ? saturate((r-(1-p))/p) : 0; } } fz;
float FE = 0, FC = 0, FR = 0; float2 FG = 0; float2 fgx = ddx(uf), fgy = ddy(uf);
[branch] if (dot(FerA.yzw,1)+dot(FerB,1)+dot(FerR,1) > .001 && P.y > FrenteOrelha+1.5 && dentro > .01) {
 #define SG(t,u) Texture2DSampleGrad(t, View.MaterialTextureBilinearClampedSampler, u, fgx, fgy)
 #define UE(o) (uf+(o))
 #define UD(o) float2(1-uf.x-(o).x, uf.y+(o).y)
 float2 dE = float2(FerL.z*Ep/2048,0), dD = float2(FerL.w*Ep/2048,0);      /* o corte da sobrancelha anda para onde a mao pegou */
 #define EST(o) max(max(fz.es(SG(Fe_nariz, FerL.x>0?UE(o):UD(o)).rg,FerB.x), fz.es(SG(Fe_boca, FerL.y>0?UE(o):UD(o)).rg,FerB.y)), max(fz.es(SG(Fe_sup,UE(o)-dE).rg,FerB.z), fz.es(SG(Fe_sup,UD(o)-dD).rg,FerB.w)))
 float dx = (P.x-Meio)*Ep; float3 a = SG(Fe_corte,uf).rgb, b = SG(Fe_corte,float2(1-uf.x,uf.y)).rgb; float baixo = step(1700,v), le = step(145,dx), ld = step(145,-dx); float3 m = FerL.y>0 ? a : b;
 FR = lerp(a.g*(1-le)*FerR.x + a.g*le*FerR.z + b.g*ld*FerR.w, m.g*FerR.y, baixo);
 FC = lerp(fz.ab(SG(Fe_corte,uf-dE).r,FerA.z)*le + fz.ab(SG(Fe_corte,float2(1-uf.x,uf.y)-dD).r,FerA.w)*ld, fz.ab(m.r,FerA.y), baixo);
 float h = .03*Ep; float2 ox = float2(h/2048,0), oy = float2(0,h/4096); FE = EST(float2(0,0)); FG = float2(EST(ox)-FE, EST(oy)-FE)/.3; FG *= lerp(1.1,1,baixo);
 FE = max(FE, FC*.25);
 float nar = smoothstep(1655,1635,v)*smoothstep(-.55,-.25,n0.z); nar = max(nar, smoothstep(1660,1640,v)*smoothstep(PontaNariz-1.4,PontaNariz-1.,P.y)); FE *= 1-nar*(1-ld)*(1-le); FG *= 1-nar;      /* na ponta e na asa do nariz nada por fora: o sangue nasce dentro da narina */
 float lim = smoothstep(.985,.86,ax > 0 ? abs(n0.x) : 0); FE *= lim; FC *= lim; FR *= lim; FG *= lim;
}
/* talho em qualquer lugar: nasce no ponto da batida, na direcao da batida. T: lugar e abertura; D: direcao e meio comprimento; c: quanto correu. Devolve (corte, sangue) */
struct TL { RU r; float2 f(float3 p, float3 n, float4 T, float4 D, float c){ if (T.w < .01) return 0; float3 q = p-T.xyz; if (dot(q,q) > 90) return 0; float t = dot(q,D.xyz), s = dot(q,normalize(cross(n,D.xyz)));
  s += .10*r.n(float3(t*1.9,T.x,3))+.05*r.n(float3(t*6.5,T.z,9))+.02*r.n(float3(t*19,T.y,4)); float u = t/D.w+.18*r.n(float3(T.x,T.y,T.z)*3), e = saturate(1-u*u); float w = (.05+.115*T.w)*pow(e,.7)*(1+.45*r.n(float3(t*4,T.y,1)));
  float k = e > 0 ? smoothstep(w,w*.45,abs(s)) : 0; float b = w+.05+.07*saturate(.5+r.n(p*4)); float ench = saturate(c*6)*smoothstep(b,b*.3,abs(s))*smoothstep(0,.35,e)*(.12+.16*saturate(.5+r.n(p*3.1+T.x)));
  float3 h = normalize(cross(float3(0,0,1),n)); float x = dot(q,h); float comp = c*8.5, fio = 0; float bx = dot(D.xyz,h)*D.w*(D.z < 0 ? .45 : -.45), bz = abs(D.z)*D.w*.45; float desc = -q.z-bz;      /* escorre da parte mais baixa do corte */
  for (int i=0;i<2;i++) { float L = i ? max(0,c-.55)*7 : comp; if (L < .05) continue; float sz = i ? .72 : 1;
   #define CAM(d) ((i ? -bx*.8 : bx)+(.30*r.n(float3((d)*.40+T.x*3,T.y+i*7,2))+.10*r.n(float3((d)*1.3,i+T.x,5))+.022*r.n(float3((d)*4.5,i,8)))*saturate((d)*.7))
   float y = x-CAM(desc), g = sz*(.052+.022*r.n(float3(desc*1.2,i*3,T.z))+.012*r.n(float3(desc*4.3,i,T.x))+.07*exp(-desc*desc*9)); float a_ = saturate(abs(y)/g);
   float corpo = smoothstep(1,.72,a_)*(.055+.05*a_*a_+.07*saturate(.4+r.n(float3(desc*1.7,T.x,i))))*smoothstep(-.10,.02,desc)*smoothstep(L-.05,L-.25,desc);      /* filme fino, beirada mais escura */
   float2 gq = float2(x-CAM(L-.12), (desc-(L-.12))*(desc < L-.12 ? .45 : 1))/(sz*.105); float gota = sqrt(saturate(1-dot(gq,gq)))*.30*saturate(L*4); fio = max(fio, max(corpo, gota)); }
  return float2(k, max(ench, fio)); } } tl;
[branch] if (TalhoA.w+TalhoB.w > .01 && dentro > .01) { float3 ex = float3(.03,0,0), ez = float3(0,0,-.03); float2 a = tl.f(P,n0,TalhoA,TalhoDA,TalhoC.x), b = tl.f(P,n0,TalhoB,TalhoDB,TalhoC.y); float e = max(a.y,b.y), g = max(a.x,b.x);
 float e1_ = max(tl.f(P+ex,n0,TalhoA,TalhoDA,TalhoC.x).y, tl.f(P+ex,n0,TalhoB,TalhoDB,TalhoC.y).y), e2_ = max(tl.f(P+ez,n0,TalhoA,TalhoDA,TalhoC.x).y, tl.f(P+ez,n0,TalhoB,TalhoDB,TalhoC.y).y);
 float2 gg = float2(e1_-e,e2_-e)/.3; FG = e > FE ? gg : FG; FE = max(FE, max(e, g*.25)); FC = max(FC, g); FR = max(FR, .55*exp(-min(dot(P-TalhoA.xyz,P-TalhoA.xyz)/(.9*max(TalhoA.w,.01)), dot(P-TalhoB.xyz,P-TalhoB.xyz)/(.9*max(TalhoB.w,.01))))); }
'''
def nos(m,c):                                           # os nós deste material, por classe
    return [o for o in X.ObjectIterator(c) if o.get_path_name().startswith(m.get_path_name()+':') or o.get_outer()==m]
def poe_na_mae(caminho):
    m=E.load_asset(caminho); sw=[e for e in nos(m,X.MaterialExpressionStaticSwitchParameter) if str(e.get_editor_property('parameter_name'))=='Pele viva']; x0=6000
    novo=lambda c,x,y: ML.create_material_expression(m,c,x,y)
    if sw:                                               # já tem: troca só os dois nós de conta e aproveita o resto
        for e in nos(m,X.MaterialExpressionCustom):
            if str(e.get_editor_property('description')).startswith('PeleViva'): ML.delete_material_expression(m,e)
        F={}
        for c in (X.MaterialExpressionTextureObjectParameter,X.MaterialExpressionScalarParameter,X.MaterialExpressionVectorParameter):
            for e in nos(m,c):
                n=str(e.get_editor_property('parameter_name'))
                if n.startswith('Pele'): F[n[5:]]=(e,'')
        br=nos(m,X.MaterialExpressionBreakMaterialAttributes)[-1]; mk=[e for e in nos(m,X.MaterialExpressionMakeMaterialAttributes)][-1]
    else:
        raiz=ML.get_material_property_input_node(m,MP.MP_MATERIAL_ATTRIBUTES); br=novo(X.MaterialExpressionBreakMaterialAttributes,x0,0); ML.connect_material_expressions(raiz,'',br,''); mk=novo(X.MaterialExpressionMakeMaterialAttributes,x0+1100,0); F={}; y=300
        for vi in VISTA:
            for sf in SUF: t=novo(X.MaterialExpressionTextureObjectParameter,x0-500,y); y+=180; t.set_editor_property('parameter_name','Pele_%s_%s'%(vi,sf)); t.set_editor_property('texture',E.load_asset(T+'T_ele2_%s_%s'%(vi,sf))); t.set_editor_property('sampler_type',X.MaterialSamplerType.SAMPLERTYPE_NORMAL if sf=='n' else X.MaterialSamplerType.SAMPLERTYPE_MASKS); F['%s_%s'%(vi,sf)]=(t,'')
        t=novo(X.MaterialExpressionTextureObjectParameter,x0-500,y); t.set_editor_property('parameter_name','Pele_Lut'); t.set_editor_property('texture',E.load_asset(T+'T_pele_lut')); t.set_editor_property('sampler_type',X.MaterialSamplerType.SAMPLERTYPE_LINEAR_COLOR); F['Lut']=(t,'')
        for n in ML.get_material_expression_input_names(mk):
            if str(n) not in('BaseColor','Normal','Roughness','Specular'): ML.connect_material_expressions(br,str(n),mk,str(n))
        s=novo(X.MaterialExpressionStaticSwitchParameter,x0+1500,0); s.set_editor_property('parameter_name','Pele viva'); s.set_editor_property('default_value',False); ML.connect_material_expressions(mk,'',s,'True'); ML.connect_material_expressions(raiz,'',s,'False'); ML.connect_material_property(s,'',MP.MP_MATERIAL_ATTRIBUTES)
    if 'Micro' not in F: t=novo(X.MaterialExpressionTextureObjectParameter,x0-500,-200); t.set_editor_property('parameter_name','Pele_Micro'); t.set_editor_property('texture',E.load_asset(T+'T_micro_antebraco_n')); t.set_editor_property('sampler_type',X.MaterialSamplerType.SAMPLERTYPE_NORMAL); F['Micro']=(t,'')
    for n in FOLHAS:
        if 'Fe_'+n not in F: t=novo(X.MaterialExpressionTextureObjectParameter,x0-900,FOLHAS.index(n)*200); t.set_editor_property('parameter_name','Pele_Fe_'+n); t.set_editor_property('texture',E.load_asset('/Game/Gente/Ferida/T_fe_'+n)); t.set_editor_property('sampler_type',X.MaterialSamplerType.SAMPLERTYPE_LINEAR_COLOR); F['Fe_'+n]=(t,'')
    y=300
    for n,v in {**GERAL,**GENTE['ELE_2']}.items():
        if n not in F: s=novo(X.MaterialExpressionScalarParameter,x0-100,y); y+=90; s.set_editor_property('parameter_name','Pele '+n); s.set_editor_property('default_value',v); F[n]=(s,'')
    for n,v in PARTES.items():
        if n not in F: s=novo(X.MaterialExpressionVectorParameter,x0-100,y); y+=180; s.set_editor_property('parameter_name','Pele '+n); s.set_editor_property('default_value',X.LinearColor(*v,1)); F[n]=(s,'')
    for n in ZERADOS:
        if n not in F: s=novo(X.MaterialExpressionVectorParameter,x0-100,y); y+=180; s.set_editor_property('parameter_name','Pele '+n); s.set_editor_property('default_value',X.LinearColor(0,0,0,0)); F[n]=(s,'')
    F['Pv']=(novo(X.MaterialExpressionPreSkinnedPosition,x0,1200),''); F['Nw']=(novo(X.MaterialExpressionVertexNormalWS,x0,1300),'')
    for n,c in (('P',X.MaterialExpressionPreSkinnedPosition),('Np',X.MaterialExpressionPreSkinnedNormal)): a=novo(c,x0,-900); v=novo(X.MaterialExpressionVertexInterpolator,x0+250,-900); ML.connect_material_expressions(a,'',v,''); F[n]=(v,'')
    F['UV']=(novo(X.MaterialExpressionTextureCoordinate,x0,-700),''); r=[]
    # dois nós: a cor original depende do relevo, então o relevo não pode depender da cor
    for nome,cod,extra,saidas,liga in (('PeleViva cor',COMUM+FERIDA+COR,dict(BC=(br,'BaseColor'),RB=(br,'Roughness'),SB=(br,'Specular'),OB=(br,'Opacity')),('Aspero','Espelho','Opa'),(('return','BaseColor'),('Aspero','Roughness'),('Espelho','Specular'),('Opa','Opacity'))),('PeleViva relevo',COMUM+FERIDA+RELEVO,dict(NB=(br,'Normal')),(),(('','Normal'),)),('PeleViva golpe',GOLPE,{},(),(('','WorldPositionOffset'),))):
        cu=novo(X.MaterialExpressionCustom,x0+600,0 if saidas else 600); cu.set_editor_property('description',nome); cu.set_editor_property('output_type',X.CustomMaterialOutputType.CMOT_FLOAT3); cu.set_editor_property('code',cod); I=[]; usa={n:v for n,v in {**F,**extra}.items() if re.search(r'\b%s\b'%n,cod)}
        for n in usa: i=X.CustomInput(); i.set_editor_property('input_name',n); I.append(i)
        cu.set_editor_property('inputs',I); O=[]
        for n in saidas: o=X.CustomOutput(); o.set_editor_property('output_name',n); o.set_editor_property('output_type',X.CustomMaterialOutputType.CMOT_FLOAT1); O.append(o)
        cu.set_editor_property('additional_outputs',O); r+=[n for n,(e,s) in usa.items() if not ML.connect_material_expressions(e,'RGBA' if n in ('FerA','FerB','FerR','FerL','GolpeA','GolpeB','GolpeC','GolpeG','GolpeH','GolpeK','TalhoA','TalhoB','TalhoDA','TalhoDB','TalhoC')+BALA.NOMES else s,cu,n)]+[a+'>'+b for a,b in liga if not ML.connect_material_expressions(cu,a,mk,b)]
    ML.recompile_material(m); return dict(sem_ligar=r)
def veste(mi,q,cinema=None):                             # liga a pele na pessoa: mesmos números em toda parte dela
    r=ML.set_material_instance_static_switch_parameter_value(mi,'Pele viva',True); k=q.lower().replace('_','')
    for vi in VISTA:
        for sf in SUF: ML.set_material_instance_texture_parameter_value(mi,'Pele_%s_%s'%(vi,sf),E.load_asset(T+'T_%s_%s_%s'%(k,vi,sf)))
    for n,v in {**GERAL,**GENTE[q]}.items(): ML.set_material_instance_scalar_parameter_value(mi,'Pele '+n,v)
    for n,v in PARTES.items(): ML.set_material_instance_vector_parameter_value(mi,'Pele '+n,X.LinearColor(*v,1))
    ML.update_material_instance(mi); return [bool(r),E.save_loaded_asset(mi)]
PARTES=dict(Tronco=(.74,.15,.45),Braco=(.689,.133,.2),Antebraco=(.78,.165,.2),Mao=(.826,.20,.15),TendaoD=(0.,0.,0.),TendaoE=(0.,0.,0.))   # de regioes.json: mapa de melanina, mapa de sangue, óleo

GENTE['ELE_1']=dict(Melanina=.164,Olho=171.,Nariz=166.,Boca=164.,Queixo=159.,Pup=6.5,Meio=0.,PontaNariz=13.,FrenteOrelha=2.,OmbroX=18.,CotoveloX=36.,PunhoX=51.93,PunhoY=16.6,PunhoZ=101.53)
def veste_braco(mi,q,**mais):                            # só o corpo de quem está de camiseta: sem as folhas do rosto, para não pesar na placa
    r=ML.set_material_instance_static_switch_parameter_value(mi,'Pele viva',True)
    for vi in VISTA:
        for sf in SUF: ML.set_material_instance_texture_parameter_value(mi,'Pele_%s_%s'%(vi,sf),E.load_asset(T+'T_bra1_'+sf))
    for n,v in {**GERAL,**GENTE[q],**mais}.items(): ML.set_material_instance_scalar_parameter_value(mi,'Pele '+n,v)
    for n,v in PARTES.items(): ML.set_material_instance_vector_parameter_value(mi,'Pele '+n,X.LinearColor(*v,1))
    ML.update_material_instance(mi); return [bool(r),E.save_loaded_asset(mi)]
