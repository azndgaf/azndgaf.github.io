// Esmalte de azulejo, num nó Custom. Mesma conta do Blender (ferramenta/prova_esmalte.py). NÃO TESTADO NA UNREAL.
// Saída: float3 Cor (linear). Extras: float3 Nor (normal de TANGENTE, OpenGL: troque o sinal do Y), float Rug, float Alt (m).
// Entradas: float2 U0 (TexCoord 0, o pano), float2 U1 (TexCoord 1, o fino), float3 Tinta (linear), float Uso (0 novo, 1 como na foto).
// Texturas: Azu (M_azulejo), UsoT (M_azulejo_uso), Craq (M_craquelado), Fino (T_esmalte_fino_normal), Barro (T_barro_cor, sRGB). As três M_ sem sRGB e sem compressão de bloco.
#define L(T,u) Texture2DSample(T, T##Sampler, u)
#define SS(a,b,x) smoothstep(a,b,x)
float3 a = L(Azu,U0).rgb, u = L(UsoT,U0).rgb * Uso, k = L(Craq,U1).rgb; float bo = a.g*.010;
float3 bar = L(Barro,U0*4).rgb; float sd = (a.r-.5)*.010 + .0012*(bar.g-.28), la = SS(-.00012,.00012,sd);
float3 c = Tinta * lerp(.90,1.05,a.b); c = lerp(c, c*float3(.88,.85,.80), 1-SS(.0012,.0055,bo));                 // esmalte empoçado na borda
float cr = u.r, d1 = (1-k.r)*.0012, d2 = (1-k.g)*.0012, li = max((1-SS(.00003,.00011,d1))*SS(.05,.45,cr), (1-SS(.00002,.00008,d2))*SS(.55,1,cr)*.75);
c = lerp(c, float3(.40,.28,.16), (1-SS(0,.0007,d1))*SS(.4,1,cr)*.22); c = lerp(c, lerp(float3(.21,.145,.085),float3(.085,.055,.035),cr), li*.88);
c = lerp(c, float3(.10,.075,.055), k.b*.75); c = lerp(c, float3(.23,.17,.105), u.b*.62); c = lerp(c, float3(.50,.46,.38), .05*u.g);
float r = .035 + .34*SS(.10,.80,u.g) + .42*u.b + .18*li + .25*k.b;
float br = SS(-.0004,0,sd)*(1-SS(.0001,.0006,sd)); c = lerp(c, lerp(bar,float3(.62,.56,.47),br*.55), la); r = lerp(r,.93,la);
float3 n = L(Fino,U1).xyz*2-1; n.xy *= .125*(1-la); Nor = normalize(n); Alt = la*(-.0011+.0011*bar.g) - .00002*li; Rug = saturate(r); return c;
