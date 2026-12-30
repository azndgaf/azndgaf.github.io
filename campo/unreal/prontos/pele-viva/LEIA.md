# Pele viva, lote 1, item 1: antebraço e mão, inteiros
**Olhe primeiro:** `fotos/tres-tons-a-30-cm.jpg`. Depois `fotos/a-2-metros.jpg`, `fotos/luz-atravessando.jpg` e `ver.html`, que gira.
Feito e provado **fora da Unreal**. As fotos são do Blender (luz calculada de verdade); a página é tempo real e fica um degrau abaixo.

A forma parte do corpo **Human Base Meshes, Blender Studio, CC0**, o mesmo de `personagem/base/`. O `ele_corpo.glb` não servia: tem dedo sem unha e sem tendão. Todo o resto é conta nossa. Nenhuma foto de pessoa foi usada.

## A ideia
**Ninguém pinta "cor de pele".** Há dois mapas, melanina e sangue. Uma tabela (`T_pele_lut.png`) diz a cor de cada mistura, calculada por comprimento de onda e acertada na cor medida em gente (`../../ANATOMIA.md`, 1b). Os três tons usam **os mesmos mapas**; muda um número:

| Tom | `Melanina` | claridade L* |
|---|---|---|
| claro | 0,101 | 65 |
| **dele**, moreno claro | **0,164** | 56 |
| escuro | 0,333 | 40 |

## Os mapas (`mapas/`), sem sRGB
| Arquivo | R | G | B |
|---|---|---|---|
| `T_*_mse` | melanina | sangue | espessura (raiz de cm ÷ 6) |
| `T_*_opp` | óleo | poro | pelo (densidade) |
| `T_*_vul` | veia | unha | meia-lua (até 0,5) |
| `T_*_ccl` | fundo do sulco | cutícula | borda livre da unha |
| `T_*_n.jpg` | normal DirectX | | |
| `T_mao_relevo_16` | altura, 16 bits: 0,5 é a pele lisa, a faixa toda são 2 mm | | |

`mao` e `ante` são as peças grandes; `bra0` e `bra1`, o pedaço acima do cotovelo.
**Que se repetem,** 1024 px = **2 cm** de pele: `T_micro_dorso`, `T_micro_antebraco`, `T_micro_digital` (`_n` e `_h`).

## Material na Unreal (não testado lá)
*Shading Model:* **Subsurface Profile**. Raio de espalhamento (cm): **R 0,156, G 0,045, B 0,034**; escala 1 no claro, 0,9 nele, 0,72 no escuro. *Dual Specular* do perfil: Roughness 0 = **0,80**, Roughness 1 = **1,25**, mistura **0,80**.
`T_pele_lut`: **sem sRGB, sem compressão, sem mip, Clamp**. *Custom node*, entradas `mse`, `vul`, `ccl`, `Mel`, `Cora` (1 = calmo) e a tabela `Lut`:
```hlsl
float M = Mel * pow(mse.r/.78, .85);                         // melanina
float B = .0094 * pow(max(mse.g*Cora,.02)/.135, 1.45);       // sangue
float2 u = float2(sqrt(saturate(M/.60))*127+.5, sqrt(saturate(B/.12))*63+.5) / float2(128,64);
float3 c = pow((Texture2DSampleLevel(Lut,LutSampler,u,0).rgb+.055)/1.055, 2.4);
c *= 1 - vul.r*float3(.24,.115,.035);                        // veia
c *= 1 - ccl.r*float3(.17,.24,.27);                          // fundo do sulco
c  = lerp(c, float3(.66,.53,.46), vul.b<=.501 ? vul.b*.84 : 0);   // meia-lua
return lerp(c, float3(.58,.50,.39), ccl.b*.66);              // borda da unha
```
- **Roughness** = `lerp(.66 - .34*opp.r, .22, vul.g)`. **Specular** = `.5 - .32*ccl.r`.
- **Opacity** (quanto espalha) = `1 - .45*vul.g`.
- **Normal:** a do mapa, mais o micro com *BlendAngleCorrectedNormals* só abaixo de 1 m da câmera.
- **`Cora`:** 1 calmo, 1,8 esforço, 0,35 pálido por perda de sangue. Anime em segundos, nunca de uma vez.
- Atravessar luz entre os dedos: ligue *Transmission* no perfil e na luz principal.

## Passar para o corpo do MetaHuman
O UV dele é outro. Dois caminhos:
1. **Copiar os mapas por projeção:** ponha `pele_viva_braco.glb` sobre o braço dele na mesma pose e asse de uma malha na outra (*Bake Textures From Mesh*, no Modeling Mode). É o que dá a unha, o nó e a veia no lugar.
2. **Sem copiar:** use a tabela, os micros e as máscaras por osso do `corpo-dos-dois/cor_da_pele.py`. Perde a veia e a dobra do nó.

O rosto do lote 2 usa a mesma tabela e o mesmo material: só entram mapas novos.

## As três voltas
**Volta 1.** *Crítica:* 1) unha de francesinha, branca e grossa; 2) uma aba solta do lado da unha; 3) veia que acabava de repente no antebraço; 4) sulco da pele raso demais; 5) fundo cinza de estúdio.
**Volta 2.** Os cinco corrigidos. *Crítica:* 1) sob o poste, laranja e escuro demais; 2) contra o sol, a luz não acendia entre os dedos; 3) manga dura, com um pedaço de corpo sobrando atrás; 4) contorno da unha claro demais na pele escura; 5) grão da foto em xadrez.
**Volta 3.** Os cinco corrigidos. *Ainda me incomoda:* 0) **a unha é o pior pedaço de perto:** rosa igual demais, falta risco ao comprido e variação; 1) a pele fina de perto fica um pouco alisada, porque o limpador de grão come o poro; 2) os três braços têm a mesma forma e as mesmas pintas: gente de verdade não; 3) o cotovelo quase não tem dobra; 4) a manga é cano com dobra, não a camiseta simulada; 5) a palma foi feita, mas não fotografada nem criticada.
**Não provado:** nada foi aberto na Unreal; quadros por segundo não medidos.

## Refazer
`fonte/`: `base.py`, `recorte.py`, `dedos.py`, `vista.py`, `forma.py`, `mapas.py 8192`, `tom.py <tom>`, `foto.py <tom> <luz> <vista> <largura> <amostras> <saída>`, `pos.py`, `micro.py`, `entrega.py mapas`. A página: `web/monta.py`. Trabalham em `/tmp/pv`.
`cor.py` é a conta da cor: rode sozinho para ver os números.
