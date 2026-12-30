// Calçada de concreto e ciclovia, num nó Custom. Mesma conta do Blender (ferramenta/cena.py, função calcada). NÃO TESTADO NA UNREAL.
// Saída: float3 Cor (linear). Extras: float3 Nor (normal do MUNDO), float Rug, float Alt (m). Desligue "Tangent Space Normal".
// Entradas float: Chuva, Poca (0 a 1), Tempo (s), Dist (Pixel Depth, cm), CantoX (-46.2 no oeste, 5.0 no leste), Ciclo (0 calçada, 1 ciclovia).
// Entrada float3 Pw: Absolute World Position, cm. Unreal X = x, Y = z da rua, Z = altura.
// Texturas: PisoA, PisoB, PisoC, PisoD (sem sRGB; A, B e C sem compressão de bloco), ConC (sRGB), ConN, ConO, ConH, Vari, PocaT, Pingo.
#define L(T,u) Texture2DSample(T, T##Sampler, u)
#define SS(a,b,x) smoothstep(a,b,x)
float2 p = Pw.xy * 0.01; float2 q = float2(p.x, -p.y);
#define UV(m) float2((m).x, -(m).y)
struct G { static float2 gira(float2 v, float g){ float c = cos(g), s = sin(g); return float2(c*v.x - s*v.y, s*v.x + c*v.y); } };
float2 uv = float2((p.x - CantoX) / 51.2, (p.y + 47.2) / 51.2);
float3 a_ = L(PisoA,uv).rgb, b_ = L(PisoB,uv).rgb, c_ = L(PisoC,uv).rgb; float pe = L(PisoD,uv).r;      // pe: por onde se pisa ou roda
float v17 = L(Vari,UV(q/17.0)).g, v7 = L(Vari,UV(q/7.1)).g, v3 = L(Vari,UV(q/0.9)).g, v4 = L(Vari,UV(q/0.37+float2(.3,.1))).r, v5 = L(Vari,UV(q/2.7+float2(.6,.2))).g;
float d = Dist*0.01, f = 1 - SS(8.0,16.0,d), g1 = radians(37.0), t = SS(.45,.55,v7);
// 1. concreto, 2 m, duas leituras trocadas por mancha
float2 u1 = q*.5, u2 = G::gira(q,g1)*.5 + float2(.37,.61); float3 n1 = L(ConN,UV(u1)).xyz*2-1, n2 = L(ConN,UV(u2)).xyz*2-1; n2.xy = G::gira(n2.xy,-g1);
float3 c = lerp(L(ConC,UV(u1)).rgb, L(ConC,UV(u2)).rgb, t), n = lerp(n1,n2,t); float r = lerp(L(ConO,UV(u1)).g, L(ConO,UV(u2)).g, t), hb = lerp(L(ConH,UV(u1)).r, L(ConH,UV(u2)).r, t);
float dJ = abs(a_.r-.5)*.16, dR = (a_.g-.5)*.16, dT = (1-b_.b)*.06, dD = abs(c_.b-.5)*.16;
// 2. tom do pano (cada placa é uma concretagem) e encardido fora do caminho do pé
c *= lerp(.62,1.34,a_.b) * lerp(.82,1.14,v17); c = lerp(c, c*float3(.70,.685,.66), SS(.42,.80,.6*v5+.4*v4)*lerp(.9,.35,pe)); r -= .12*pe;
float bR = exp(-pow(dR/.0045,2)) * SS(.30,.5,v4); c *= 1-.55*bR; Alt = -.0022*bR; float tt = 0;
// 3. ciclovia: vermelho que desbotou, some onde a roda passa; amarela e branca por cima
if (Ciclo > .5) {
  float ga = .13 + .70*pe + .85*(v3-.5) + .75*(v5-.5);
  float3 mt = float3(1, SS(-.0015,.0020,(c_.g-.5)*.16-.004*hb), SS(-.0015,.0020,(c_.r-.5)*.16-.004*hb)), ex = float3(-.06,.02,.02), su = float3(.75,.5,.5);
  float3 cc[3] = { lerp(float3(.205,.062,.045), float3(.305,.160,.125), .85*SS(.15,.95,v5)), float3(.52,.315,.045), float3(.58,.57,.53) };
  [unroll] for (int i = 0; i < 3; i++) { float m = mt[i]*SS(-.13,.13, 1.05*(1-ga-ex[i]) - .75*hb); float3 k = lerp(cc[i], cc[i]*float3(.50,.49,.48), min(.40*pe+su[i]*v4,1)); c = lerp(c, k*lerp(.85,1.11,hb), m); tt = max(tt,m); }
  r = lerp(r,.60,tt); n.xy *= lerp(1,.7,tt);
}
// 4. junta serrada, dilatação com mástique, trinca, gordura
float lj = .0040 + .0012*(v4-.5) + .0022*(hb-.5), fj = 1-SS(lj*.7,lj*1.35,dJ), hj = 1-SS(.002,.045,dJ); c *= lerp(1,.50,hj*lerp(.45,1,v3)); c = lerp(c, lerp(float3(.020,.017,.014),float3(.075,.060,.044),SS(.35,.7,v3)), fj*.94); r = lerp(r,.95,fj);
float pi_ = 1-SS(.0085,.0110, dD+.006*(v4-.5)+.003*(hb-.5)); c = lerp(c,float3(.014,.0135,.0135),pi_*.95); r = lerp(r,lerp(.42,.62,v3),pi_); n.xy *= lerp(1,.3,pi_);
float lar = .0008+.0040*SS(.25,.85,v3), dt = dT+.0022*(hb-.5), fr = (1-SS(lar*.5,lar*1.2,dt))*SS(.12,.34,v5); c *= lerp(1,.72,(1-SS(0,.016,dT))*v4); c = lerp(c,float3(.012,.010,.009),fr*.92);
float mm = SS(.22,.70,b_.g*(1+.35*(v4-.5))); c = lerp(c, c*float3(.34,.31,.27), mm*.85); r = lerp(r,.52,mm*.7);
Alt += -.0035*fj + .0022*pi_ - .004*fr;
// 5. molhado
float pp = .5+.72*(L(PocaT,UV(q/12.0)).r + L(PocaT,UV(G::gira(q,g1)/17.3)).r - 1);
float a = SS(.44,.70, .95*b_.r + .50*(pp-.5) + .16*(.5-hb) + .40*max(fr,fj)) * Poca;
float3 cw = c*lerp(.52,.44,a), nw = lerp(n*float3(1.5,1.5,1), float3(0,0,1), a*.97); float rw = max(r*lerp(.30,.42,tt),.12);
float fq = floor(Tempo*30.0); float2 k1 = float2(fmod(fq,4),fmod(floor(fq/4),4)), k2 = float2(fmod(fq+7,4),fmod(floor((fq+7)/4),4));
nw.xy += ((L(Pingo,(frac(UV(q))+k1)/4).xy*2-1)+(L(Pingo,(frac(UV(G::gira(q,g1)/1.4))+k2)/4).xy*2-1))*(.05+.5*a)*f; rw = lerp(rw,.035,a);
float lon = SS(12.0,25.0,d); nw.xy *= lerp(1,.45,lon); rw = lerp(rw,max(rw,.28),lon*(1-a));
c = lerp(c,cw,Chuva); r = lerp(r,rw,Chuva); n = normalize(lerp(n,nw,Chuva));
Nor = float3(n.x,-n.y,n.z); Rug = saturate(r); return c;
