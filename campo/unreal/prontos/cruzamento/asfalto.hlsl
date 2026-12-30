// Asfalto do cruzamento, num nó Custom. Mesma conta do Blender (ferramenta/cena.py). NÃO TESTADO NA UNREAL.
// Saída do nó: float3 Cor (linear). Saídas extras: float3 Nor (normal do MUNDO, já em eixos da Unreal), float Rug, float Alt (m).
// No material: desligue "Tangent Space Normal". Entradas float: Chuva (0 a 1), Poca (0 a 1), Tempo (s), Dist (Pixel Depth em cm),
// CantoX (-46.2 na instância oeste, 5.0 na leste).
// Entrada float3 Pw: Absolute World Position em cm. Convenção do rua.json: Unreal X = x, Y = z da rua, Z = altura.
// Texturas (Texture Object): Tinta, Dano, Trato, Agua, AsfC, AsfN, AsfO, AsfH, BriC, BriN, BriO, BriH, Vari, PocaT, Pingo.
// sRGB ligado só em AsfC e BriC. Tinta e Dano SEM compressão de bloco (B8G8R8A8 ou Masks em alta qualidade): são distâncias, não desenho.
#define L(T,u) Texture2DSample(T, T##Sampler, u)
#define SS(a,b,x) smoothstep(a,b,x)
float2 p = Pw.xy * 0.01;                       // metros; p.y é o z da rua
float2 q = float2(p.x, -p.y);                  // eixos das texturas repetidas (v para cima)
#define UV(m) float2((m).x, -(m).y)
struct G { static float2 gira(float2 v, float g){ float c = cos(g), s = sin(g); return float2(c*v.x - s*v.y, s*v.x + c*v.y); } };
float2 uv = float2((p.x - CantoX) / 51.2, (p.y + 47.2) / 51.2);      // CantoX: -46.2 no oeste, 5.0 no leste
float3 ti = L(Tinta, uv).rgb, da = L(Dano, uv).rgb, tr = L(Trato, uv).rgb, ag = L(Agua, uv).rgb;
float v17 = L(Vari, UV(q/17.0)).g, v9 = L(Vari, UV(q/9.3)).g, v31 = L(Vari, UV(q/3.1)).g, v3 = L(Vari, UV(q/0.9)).g, v4 = L(Vari, UV(q/0.37 + float2(.3,.1))).r, v5 = L(Vari, UV(q/2.7 + float2(.6,.2))).g;
float d = Dist * 0.01, f = 1 - SS(6.0, 11.0, d);
// 1. massa: duas leituras do asfalto, trocadas pela brita de 1 m perto da câmera
float g1 = radians(37.0), g2 = radians(53.0), t1 = SS(.45,.55,v9), t2 = SS(.46,.54,v31);
float2 a1 = q/4.0, b1 = G::gira(q,g1)/4.0 + float2(.37,.61), a2 = q, b2 = G::gira(q,g2) + float2(.37,.61);
float3 nA1 = L(AsfN,UV(a1)).xyz*2-1, nA2 = L(AsfN,UV(b1)).xyz*2-1; nA2.xy = G::gira(nA2.xy,-g1);
float3 nB1 = L(BriN,UV(a2)).xyz*2-1, nB2 = L(BriN,UV(b2)).xyz*2-1; nB2.xy = G::gira(nB2.xy,-g2);
// texturas OpenGL importadas SEM Flip Green neste material: o eixo y é virado no fim
float3 cA = lerp(L(AsfC,UV(a1)).rgb, L(AsfC,UV(b1)).rgb, t1), cB = lerp(L(BriC,UV(a2)).rgb, L(BriC,UV(b2)).rgb, t2);
float3 nA = lerp(nA1,nA2,t1), nB = lerp(nB1,nB2,t2);
float rA = lerp(L(AsfO,UV(a1)).g, L(AsfO,UV(b1)).g, t1), rB = lerp(L(BriO,UV(a2)).g, L(BriO,UV(b2)).g, t2);
float hb = lerp(lerp(L(AsfH,UV(a1)).r, L(AsfH,UV(b1)).r, t1), lerp(L(BriH,UV(a2)).r, L(BriH,UV(b2)).r, t2), f);
float3 c = lerp(cA, lerp(cA,cB,.8), f), n = lerp(nA, float3(nA.xy*.5,0) + nB, f); float r = lerp(rA,rB,f);
c *= lerp(.30,1.34,tr.b) * lerp(.80,1.16,v17);
float alto = SS(.48,.74,hb); c = lerp(c, c*1.15 + float3(.010,.0098,.0095), tr.r*alto*.70); c *= lerp(1,.62,tr.r*(1-alto)); r -= .17*tr.r;
// 2. remendo e o cordão de piche dele
float dR = (da.b-.5)*.16, g3 = radians(17.0); float2 u3 = G::gira(q,g3)/.62; float hp = L(BriH,UV(u3)).r; float3 np = L(BriN,UV(u3)).xyz*2-1; np.xy = G::gira(np.xy,-g3);
float kR = SS(-.003,.003, dR + .014*(hb-.5)); c = lerp(c, float3(.046,.0445,.043)*lerp(.34,1.55,tr.b)*lerp(.55,1.45,hp), kR*.93); n = lerp(n, np*float3(.75,.75,1), kR); r = lerp(r, lerp(.62,.82,tr.b), kR); float h2 = lerp(hb,hp,kR);
float bd = exp(-pow((dR+.006)/.016,2)) * SS(.36,.56,v3); c = lerp(c, float3(.011,.0105,.011), bd*.85); r = lerp(r,.42,bd);
// 3. piche que selou a trinca
float dP = (1-da.g)*.10, pi_ = 1 - SS(-.004,.004, dP - (.016 + .028*(v4-.35) - .016*(h2-.5))); c = lerp(c, float3(.0125,.012,.0128), pi_*.92); r = lerp(r, lerp(.34,.52,v3), pi_); n.xy *= lerp(1,.35,pi_);
// 4. tinta: come onde o pneu passa, primeiro no topo da pedra
float gasto = .17 + .62*tr.r + .75*(v3-.5) + .55*(v5-.5); float3 ext = float3(0,.04,.30), suj = float3(.45,.45,.8);
float3 mt = SS(-.0015,.0020, (ti-.5)*.16 - .007*h2) * SS(-.16,.16, 1.05*(1-gasto-ext) - .80*h2);
float3 cc[3] = { float3(.600,.590,.550), float3(.560,.330,.030), float3(.235,.066,.046) };
[unroll] for (int i = 2; i >= 0; i--) { float3 k = lerp(cc[i], cc[i]*float3(.42,.41,.40), min(.55*tr.r + suj[i]*v4, 1)); c = lerp(c, k*lerp(.86,1.10,h2), mt[i]); }
float tt = max(mt.r, max(mt.g, mt.b)); r = lerp(r,.58,tt); n.xy *= lerp(1,.55,tt);
// 5. óleo e trinca aberta, por cima de tudo
float ol = SS(.18,.75, tr.g + .5*(v4-.5)*tr.g + .20*(.5-h2)*tr.g); c = lerp(c, c*.16 + float3(.006,.0055,.005), ol*.86); r = lerp(r,.36,ol*.8);
float dT = (1-da.r)*.06, lar = .0025 + .0085*SS(.25,.80,v3), dt = dT + .0045*(h2-.5), fr = (1 - SS(lar*.45,lar,dt)) * SS(.10,.30,v5);
c *= lerp(1,.55,(1-SS(0,.028,dT))*lerp(.4,1,v4)); c = lerp(c, float3(.0045,.004,.0035), fr*.93); r = lerp(r,.9,fr);
// parede da trinca: a direção vem da própria distância
float e = 1.0/4096.0; float2 gd = -float2(L(Dano,uv+float2(e,0)).r - L(Dano,uv-float2(e,0)).r, -(L(Dano,uv+float2(0,e)).r - L(Dano,uv-float2(0,e)).r)); gd /= max(length(gd),1e-4);
float ladeira = (SS(lar*.45,lar,dt+.001) - SS(lar*.45,lar,dt-.001)) * .0075/.002; n.xy -= gd * ladeira * SS(.10,.30,v5) * f;
Alt = -.0075*fr + .0012*tt - .0015*pi_ + .0008*kR + .0010*bd;
// 6. molhado
float pp = .5 + .72*(L(PocaT,UV(q/12.0)).r + L(PocaT,UV(G::gira(q,g1)/17.3)).r - 1);
float a = SS(.42,.72, .95*ag.r + .55*(pp-.5) + .20*(.5-h2) + .45*fr - .18*tt) * Poca;
float3 cw = c * lerp(lerp(.50,.66,tt),.42,a); float rw = max(r*lerp(.17,.42,tt),.09); float3 nw = n * float3(lerp(2.2,1.2,tt).xx,1); nw = lerp(nw, float3(0,0,1), a*.97);
float fq = floor(Tempo*30.0); float2 c1 = float2(fmod(fq,4), fmod(floor(fq/4),4)), c2 = float2(fmod(fq+7,4), fmod(floor((fq+7)/4),4));
nw.xy += ((L(Pingo,(frac(UV(q))+c1)/4).xy*2-1) + (L(Pingo,(frac(UV(G::gira(q,g1)/1.4))+c2)/4).xy*2-1)) * (.05+.5*a) * f; rw = lerp(rw,.035,a);
float lon = SS(12.0,25.0,d); nw.xy *= lerp(1,.45,lon); rw = lerp(rw, max(rw,.28), lon*(1-a));      // de longe, sem ferver
c = lerp(c,cw,Chuva); r = lerp(r,rw,Chuva); n = normalize(lerp(n,nw,Chuva));
Nor = float3(n.x, -n.y, n.z); Rug = saturate(r); return c;
