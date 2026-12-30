// Visor de cristal numa folha só: luz, desenho, sombra e acrílico, com o vão feito por deslocamento. NÃO TESTADO NA UNREAL.
// Material opaco, na malha do acrílico (visor_camadas.gltf). Saída: float3 Emi (Emissive). Extras: float3 Cor (Base Color), float Rug.
// Entradas: float2 U (TexCoord 0), float3 Vt (Camera Vector em espaço TANGENTE, normalizado), float Ligado (0 a 1), float Forca (dia 2,4; noite 0,95),
// float Pisca (0 a 1: 12:00), float2 Tam (0.118, 0.02305: metros do visor). Troque a textura Des para mudar o estado.
// Texturas sem sRGB: Des (M_visor_*: R aceso, G apagado), Luz (M_visor_luz), UsoV (M_visor_uso: R digital, G risco, B pó). Des em BC5 ou sem compressão.
#define L(T,u) Texture2DSample(T, T##Sampler, saturate(u))
#define SS(a,b,x) smoothstep(a,b,x)
float2 d = -Vt.xy / max(Vt.z, .25) / 1.45;                       // quanto o olho desliza por metro de fundo, já dobrado pelo acrílico
float2 uc = U + d*.0024/Tam, ul = U + d*.0036/Tam;               // cristal a 2,4 mm; luz a 3,6 mm
float2 m = L(Des,uc).rg, s = L(Des,ul - float2(.0,.0004)/Tam).rg; float dentro = step(0,uc.x)*step(uc.x,1)*step(0,uc.y)*step(uc.y,1);
float on = m.r*Ligado*Pisca, ap = lerp(max(m.r,m.g), m.g, Ligado*Pisca), la = SS(.10,.45,1-Vt.z);
float f = min(on*lerp(.955,.80,la) + ap*lerp(.10,.30,la) + .05*la, .97);      // de lado o apagado aparece e o aceso clareia
float l = L(Luz,ul).r * (1 - .22*s.r*Ligado); float3 luz = lerp(float3(.045,.56,.27), float3(.17,1.,.52), SS(.35,1.,l)) * l;
float2 b = min(U, 1-U)*Tam; float moldura = lerp(.35, 1, SS(0,.0022, min(b.x,b.y)));      // a moldura faz sombra no fundo
float3 u = L(UsoV,U).rgb;
Emi = luz * Ligado * Forca * (1-f) * dentro * moldura * (1 - .40*u.b);
Cor = lerp(float3(.24,.34,.28)*.8*(1-f)*moldura, float3(.42,.38,.31), saturate(.40*u.b + .16*u.g + .022*u.r));
Rug = saturate(.035 + .32*u.r + .25*u.g + .30*u.b); return Emi;
