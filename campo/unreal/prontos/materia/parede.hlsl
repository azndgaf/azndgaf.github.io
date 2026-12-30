// Parede pintada, num nó Custom. Mesma conta do Blender (ferramenta/prova_parede.py). NÃO TESTADO NA UNREAL.
// Saída: float3 Cor (linear). Extras: float3 Nor (tangente, OpenGL: troque o sinal do Y), float Rug, float Alt (m).
// Entradas: float2 U0 (TexCoord 0, o pano de 2,40 m), float3 Cima, float3 Baixo (as duas tintas, linear), float Evento (0 parede quieta, 1 com lasca, retoque e mancha).
// Texturas: Par (M_parede), UsoT (M_parede_uso), sem sRGB; RolC/RolN/RolO, PinC/PinN/PinO, MasC/MasN (cor em sRGB); CasN (T_casca_normal, PNG), CasM (M_casca), RolM (M_rolo),
// RebC (T_reboco_cru_cor, sRGB), AreN (T_areia_normal), AreC (T_areia_cor, sem sRGB); Vari (exporta/materiais/M_variacao).
#define L(T,u) Texture2DSample(T, T##Sampler, u)
#define SS(a,b,x) smoothstep(a,b,x)
float2 m = U0*2.4, ur = m/.92, up = m/.5; float3 a = L(Par,U0).rgb, u = L(UsoT,U0).rgb; u.rg *= Evento;
float sd = lerp(-.02,(a.r-.5)*.020,Evento), dt = lerp(.012,(1-a.g)*.012,Evento), dr = lerp(-.02,(a.b-.5)*.020,Evento), pi_ = u.b;
float a4 = L(Vari,m/.37).r, a9 = L(Vari,m/.09).g, a2 = L(Vari,m/1.7).g;
float g1 = radians(41.0), cg = cos(g1), sg = sin(g1); float2 c1 = m/.24, c2 = float2(cg*m.x+sg*m.y, -sg*m.x+cg*m.y)/.24+float2(.33,.18); float tk = SS(.42,.58,L(Vari,m/.31).g), ab = L(RolM,ur).r*.90;
float2 k1 = L(CasN,c1).xy*2-1, k2 = L(CasN,c2).xy*2-1; k2 = float2(cg*k2.x+sg*k2.y, -sg*k2.x+cg*k2.y); float2 cas = lerp(k1,k2,tk)*ab; float cah = lerp(L(CasM,c1).r,L(CasM,c2).r,tk);      // casca, girada para não repetir; T_casca_normal guarda o dobro da inclinação
float3 cr = L(RolC,ur).rgb, nr = L(RolN,ur).xyz*2-1, nm = L(MasN,up).xyz*2-1; nr.xy += cas; float ac = L(AreC,m*5).r; nm.xy += (L(AreN,m*5).xy*2-1)*1.1;
float3 cm = lerp(L(RebC,m/1.2).rgb*float3(1.35,1.33,1.30), L(MasC,up).rgb, .55*SS(.45,.6,L(Vari,m/.06).g))*lerp(.70,1.28,ac);      // embaixo: reboco com areia
float3 n = lerp(nr, L(PinN,up).xyz*2-1, pi_); float r = lerp(L(RolO,ur).g-.07*cah, L(PinO,up).g, pi_);
float3 c = Cima * lerp(cr, L(PinC,up).rgb, pi_) * lerp(.90,1.08,a2);
float q = SS(-.001,.001,dr); n = lerp(n, nr*float3(.55,.55,1), q); c = lerp(c, c*float3(1.22,1.16,1.05), q); r += .10*q;            // retoque de outra lata
c = lerp(c, c*float3(.50,.42,.33), u.r*.80); r -= .17*u.r; n.xy *= lerp(1,.55,u.r*.6);                                               // mão e encosto: escurece e lustra
c = lerp(c, c*float3(.75,.62,.40)+float3(.030,.018,.004), u.g*.80); r += .18*u.g;                                                     // infiltração
float e = sd + .0010*(a9-.5), l1 = SS(-.00015,.00015,e), e2 = e - (-.0015+.020*pow(.55*L(Vari,m/.13).g+.45*L(Vari,m/.043).r,1.6)), l2 = SS(-.00015,.00015,e2);                     // lasca: tinta de baixo, depois massa
float3 cb = Baixo*cr*lerp(.82,1.05,a9); c = lerp(c, Cima*float3(1.7,1.6,1.5), SS(-.0004,-.0001,e)*(1-l1)*.35); c = lerp(c,cb,l1); c = lerp(c,cb*.62,l1*(1-SS(0,.0014,e))*.7);
c = lerp(c,cm,l2); c = lerp(c,cm*.60,l2*(1-SS(0,.0010,e2))*.7); r = lerp(lerp(r,.62,l1),.92,l2); n = lerp(lerp(n,nr*float3(.6,.6,1),l1),nm,l2);
c = lerp(c, c*float3(.62,.56,.48), (1-SS(0,.005,dt))*lerp(.15,.6,a9));                                                                 // encardido em volta da trinca
Alt = -.00022*l1 - .00034*l2 + .00010*(1-SS(.0004,.0022,dt))*(1-l1)+ .0004*l2*(ac-.5);                             // ligue em Bump ou use o degrau abaixo
float2 px = float2(1./2048,0); float2 g = float2(L(Par,U0+px).r-L(Par,U0-px).r, L(Par,U0+px.yx).r-L(Par,U0-px.yx).r); g /= max(length(g),1e-4);
float deg = (SS(-.00015,.00015,e+.0003)-SS(-.00015,.00015,e-.0003))*.37 + (SS(-.00015,.00015,e2+.0003)-SS(-.00015,.00015,e2-.0003))*.57; n.xy += float2(g.x,-g.y)*deg*Evento;
Nor = normalize(n); Rug = clamp(r,.22,.96); return c;
