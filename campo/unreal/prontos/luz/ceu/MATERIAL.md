# M_Ceu: o céu inteiro num material só
A conta é a de `fonte/compoe.py`, a mesma das fotos. **Não abri na Unreal.** Alvo: até 0,6 ms (não medido).

**Por que é barato:** nenhuma marcha. A nuvem em volume já foi calculada fora do jogo, com a luz vindo de quatro lados, de cima, do céu e da cidade. O material só escolhe quanto de cada uma usar pelo lugar do sol. É por isso que o lado claro gira. Fora da troca de tempo, são **duas leituras de textura** por ponto.

## 1. As texturas (`texturas/`, 4096 x 1024)
| Textura | R | G | B | A |
|---|---|---|---|---|
| `T_ceu_TIPO_lados` | sol vindo de +X | de +Y | de -X | de -Y |
| `T_ceu_TIPO_resto` | sol de cima | luz do céu | luz de baixo (chão, cidade) | cobertura |

Importar: *Compression* **BC7**, **sRGB desligado**, *Address X* **Wrap**, *Address Y* **Clamp**, *Mip Gen* padrão, *Flip Green* não. São 5,6 MB cada na placa (conta), 11 MB por céu; na troca, 22 MB.
**Desfazer a raiz:** cor = valor² x 1,4. A cobertura (A do `resto`) entra direta, sem o quadrado.

## 2. A casca
Esfera de uns 50 km de raio, faces para dentro, presa na câmera, sem sombra e sem colisão. Sem *Volumetric Cloud*. Só uma malha com *Is Sky* no mapa: tire a `SM_SkySphere`.

`M_Ceu`: *Domain* Surface, *Blend* **Opaque**, *Shading Model* **Unlit**, *Two Sided* ligado, **Is Sky ligado**. Opaca de propósito: o céu limpo e a nuvem saem juntos, sem camada transparente, e o *Sky Light* em tempo real pega tudo.

## 3. Parâmetros, num *Material Parameter Collection* `MPC_Ceu`
O Blueprint lê a linha do minuto em `dia/*.csv`, mistura com a seguinte e grava. **Tudo que é caro fica aqui, uma vez por quadro.**
| Nome | Tipo | De onde |
|---|---|---|
| `SolDir` | vetor | para o sol: X = cos(altura) x cos(azimute - 315), Y = cos(altura) x sen(azimute - 315), Z = sen(altura) |
| `CorSol`, `CorCeu`, `CorBaixo`, `CorFundo` | cor | `nuvem_sol_*`, `nuvem_ceu_*`, `nuvem_baixo_*`, `fundo_*` (já em nits) |
| `FatorCeu` | cor | `ceu_fator_*` |
| `Mistura` | número | `mistura`, de 0 a 1 |
| `PesoA`, `PesoB` | vetor de 4 | os quatro lados, seção 4 |
| `AltoA`, `AltoB` | número | SmoothStep(LADO do tipo; 72; altura do sol) |
| `GiroA`, `GiroB` | número | `giro_a` / 360, `giro_b` / 360 |
| `TipoA`, `TipoB` | vetor de 4 | contraste, km até sumir, altura em km, camada (0 aberta, 1 cheia, 2 chumbo), da seção 5 |

As duas texturas de cada lado entram como parâmetros de textura num *Dynamic Material Instance*: A e B. **Troque a textura só do lado que está com peso zero.**

## 4. O peso dos quatro lados (no Blueprint)
`f = azimute do sol - 315 - giro`; `c = cos f`, `s = sen f`.
`Peso = ( max(c,0)², max(s,0)², max(-c,0)², max(-s,0)² )`. A soma dá sempre 1, então nada pisca ao virar.

## 5. Os seis
| Tipo | LADO | contraste | some em km | altura km | camada | Quando |
|---|---|---|---|---|---|---|
| `limpo` | 22 | 1,0 | 60 | 1,8 | 0 | manhã, inverno |
| `algodao` | 24 | 1,2 | 55 | 1,6 | 0 | verão das 9h às 17h |
| `nublado` | 24 | 2,0 | 26 | 1,0 | 1 | sem sol |
| `chumbo` | 14 | 2,2 | 30 | 0,8 | 2 | temporal; a fresta clara fica em +X da casca: **o giro decide para onde ela olha** |
| `fogo` | 3,5 | 1,15 | 75 | 3,5 | 0 | sol abaixo de 10 graus, e logo depois que ele some |
| `noite` | 24 | 5,0 | 30 | 0,9 | 1 | noite seca e garoa |

## 6. Os nós, na ordem
**Direção**
1. `Absolute World Position` - `Camera Position` → `Normalize` = **V**. `ComponentMask` separa X, Y e Z.
2. `Saturate`(Z) = **z**.

**Onde ler a textura**
3. `Arctangent2Fast`(Y, X) / 6,28318 = **a**.
4. `ArcsineFast`(z) / 1,5708 → `Power` 0,7 → `OneMinus` = **v**.
5. `Append`(a - GiroA; v) = **uvA**.
6. *TextureSampleParameter2D* `LadosA` e `RestoA` em uvA, *MipValueMode* = **MipLevel**, valor **0**. Obrigatório: com mip automático aparece um risco vertical onde o ângulo dá a volta.

**A luz na nuvem**
7. Lados² x 1,4 → `Dot4` com `PesoA` = **lado**.
8. Resto.RGB² x 1,4 = **cima, céu, baixo**.
9. `Lerp`(lado; cima; AltoA) = **luz**.
10. Contraste, com `k = TipoA.R`: luz = max(0; 0,30 + (luz - 0,30) x k); céu = max(0; 0,62 + (céu - 0,62) x k); baixo = max(0; 0,78 + (baixo - 0,78) x k).

**A borda que acende contra o sol**
11. `Saturate`(`Dot`(V, SolDir)) = **c**. `Power`(1 - cobertura; 0,7) = **borda**.
12. fase = 0,80 + 0,55 x c³ + borda x (1,6 x c⁸ + 5 x c⁹⁰).
13. **nuvem** = CorSol x luz x fase + CorCeu x céu + CorBaixo x baixo.

**O ar limpo**
14. `SkyAtmosphereViewLuminance` x `FatorCeu` = **ar**. De dia, menos cor e um pouco de poeira de cidade: ar = ar x 0,70 + brilho x (0,57; 0,60; 0,64). Na hora azul, com o sol abaixo de -3,5 graus, o ar fica como veio. Faça essa passagem por um número no Blueprint.
15. Mais `SkyAtmosphereLightDiskLuminance` (o disco do sol), x (1 - cobertura)².
16. Camada 0: **fundo** = ar. Camada 1 ou 2: fundo = `Lerp`(ar; CorFundo; 0,75). Só na 2, antes disso: ar = `Lerp`(brilho do ar; ar; 0,45) x 0,42, porque a fresta clara é vista através da chuva.

**A distância**
17. km = min(TipoA.B / (z + 0,018); 90). **perto** = exp(-km / TipoA.G).
18. nuvem = `Lerp`(fundo; nuvem; perto).
19. cobertura = cobertura x SmoothStep(-0,002; 0,02; V.z).
20. **céu A** = `Lerp`(ar; nuvem; cobertura).

**A troca de tempo**
21. Repita de 5 a 20 para B dentro de um `If` dinâmico (*Custom*, abaixo): com Mistura igual a 0, B não é lido.
22. `Lerp`(céu A; céu B; Mistura), direto em *Emissive Color*. Sem multiplicar por exposição: os números já são nits.

## 7. O mesmo, num nó *Custom* (HLSL)
Entradas: V, Sol, LA, RA, LB, RB (*TextureObject*), PA, PB, AA, AB, GA, GB, TA, TB, S, B, G, Fu, Ar, Mis. Saída *Float3*. Faz do nó 2 ao 22; `Ar` já chega com o fator e o disco.
```hlsl
struct F{ static float3 ceu(float3 V,float3 Sol,Texture2D L,SamplerState ls,Texture2D R,SamplerState rs,float4 P,float Al,float gi,float4 T,float3 S,float3 B,float3 G,float3 Fu,float3 Ar){
  float z=saturate(V.z); float2 uv=float2(atan2(V.y,V.x)/6.2831853-gi, 1-pow(asin(z)/1.5707963,0.7));
  float4 l=L.SampleLevel(ls,uv,0), r=R.SampleLevel(rs,uv,0); l=l*l*1.4; r.rgb=r.rgb*r.rgb*1.4;
  float luz=lerp(dot(l,P),r.r,Al); float3 q=max(0,float3(.30,.62,.78)+(float3(luz,r.g,r.b)-float3(.30,.62,.78))*T.x);
  float c=saturate(dot(V,Sol)), c2=c*c, c8=c2*c2*c2*c2, bo=pow(1-r.a,0.7);
  float3 n=S*q.x*(.80+.55*c2*c+bo*(1.6*c8+5*pow(c,90)))+B*q.y+G*q.z;
  if(T.w>1.5) Ar=lerp(dot(Ar,float3(.2126,.7152,.0722)),Ar,.45)*.42; float3 f=lerp(Ar,Fu,T.w>0?.75:0);
  n=lerp(f,n,exp(-min(T.z/(z+.018),90)/T.y)); return lerp(Ar,n,r.a*smoothstep(-.002,.02,V.z)); } };
float3 a=F::ceu(V,Sol,LA,LASampler,RA,RASampler,PA,AA,GA,TA,S,B,G,Fu,Ar);
[branch] if(Mis>0.001) a=lerp(a,F::ceu(V,Sol,LB,LBSampler,RB,RBSampler,PB,AB,GB,TB,S,B,G,Fu,Ar),Mis);
return a;
```
**O ruído de vida (se sobrar tempo):** some a `uv` um empurrão de `(M_variacao(uv x 6 + tempo x 0,002) - 0,5) x 0,0012`. A nuvem ferve devagar. Mais uma leitura.

## 8. O que muda no resto do mapa
- **Sol:** use `sol_fora_lux`, e **não** `sol_lux`, na *Directional Light* com *Atmosphere Sun Light*. A *Sky Atmosphere* desconta o ar sozinha; com `sol_lux` o fim de tarde escurece duas vezes. `sol_lux` é o que tem de chegar na rua: confira com uma placa branca. Cor da luz em branco; o ar pinta.
- **De noite:** `sol_fora_lux` continua alto com o sol abaixo do horizonte. É o que acende a hora azul. Desligue só a **sombra** dele.
- **Branco de verdade:** de dia o céu sai até 1,7 vez mais claro para a câmera do que ilumina. Ponha a coluna `sky_light` na *Intensity Scale* do *Sky Light* e a rua fica no lux certo.
- ***Sky Light*:** *Movable*, *Real Time Capture*, fatias ligadas (`r.SkyLight.RealTimeReflectionCapture.TimeSlice 1`).
- **Horizonte:** a *Height Fog* não pinta malha de céu. Deixe a cor dela vir da atmosfera.
- **Nada repete:** cada céu é uma volta inteira de 360 graus, sem ladrilho. O vento gira a casca 3 graus por hora do jogo; mude o giro inicial a cada dia e a rua vê outra nuvem.

## 9. Medir na RTX 2060
`stat gpu`, 1440p, câmera a 30 graus para cima. Anote *BasePass* com e sem a casca, com Mistura 0 e 0,5. Passou de 0,6 ms: texturas em 2048 x 512, depois tire o nó 12.
