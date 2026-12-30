# As três teclas: receita para sair do "duro"
Para o PC. Faça na ordem **3, 2, 1**: a manhã acerta sol, céu e curva, que servem às outras. Números tirados da rua da Quitanda no Blender, com um cartão cinza de 18% deitado no asfalto. **Nada foi testado na Unreal.** Onde digo "confira", confira.

## O que achei na sua foto (`fotos/tres-luzes.jpg`)
Na tela, o asfalto no sol está 21 vezes mais claro que na sombra. Desfazendo a curva de fábrica da Unreal, na cena são **7,5 vezes**: quase o certo. **O que esmaga a sombra é a curva do filme.** Veja `mesma-luz-duas-curvas.jpg`: mesma luz, mesma exposição; muda a curva e entra a *Local Exposure* (que sozinha é a parte menor).
Isso vale se o *Film* estiver de fábrica e sem contraste por cima. **Meça primeiro com o cartão**; se der mais de 9, aí falta céu também.
**Erro meu, já corrigido:** a tabela do céu mandava pôr o *Sky Light* em 0,59 de dia. Isso endurecia a sombra. Agora é **1,0**, com mais lux de céu. Puxe os `dia/*.csv` de novo.

## Antes de tudo, uma vez só
| Onde | Ajuste | Valor |
|---|---|---|
| Project Settings > Rendering > Default Settings | *Extend default luminance range in Auto Exposure settings* | ligado; sem isso não existe EV100 |
| Post Process > Film | *Toe* | **0,38** (fábrica 0,55). *Slope* 0,88, *Shoulder* 0,26, *Black clip* 0, *White clip* 0,04 ficam |
| Post Process > Color Grading | *Contrast*, *Gamma*, *Gain*, LUT | tudo neutro |
| Post Process > Exposure | *Metering Mode* | Auto Exposure Histogram, com *Min EV100* e *Max EV100* **iguais** ao da tecla |
| idem | *Exposure Compensation* | 0 |
| Post Process > Global Illumination | *Skylight Leaking* 0; *Diffuse Color Boost* 1; *Final Gather Quality* | 1, suba a 2 só se houver mancha |
| idem | *Lumen Scene View Distance* e *Max Trace Distance* | 20000 (200 m) |
| Sky Light | *Mobility* Movable, *Real Time Capture* ligado, *Intensity Scale* | **1,0** |
| Directional Light | *Atmosphere Sun Light* ligado, *Light Color* branca, *Use Temperature* | desligado: o ar pinta |

**A curva é a mesma nas três teclas.** Só muda o que está nas fichas.

**Sombra do sol (console):**
- `r.Shadow.Virtual.ProjectionMethodDirectional 0`. A 5.9 trouxe um método barato (valor 1), ligado sozinho quando *Shadows* está em Low ou Medium. O 0 é o bom.
- `r.Shadow.Virtual.SMRT.RayCountDirectional 16` e `r.Shadow.Virtual.SMRT.SamplesPerRayDirectional 8`. Sumiu o grão? Desça os raios para 12, depois 8, até ele voltar.
- `r.Shadow.Virtual.ResolutionLodBiasDirectional`: deixe como está. Sombra mais nítida não é o problema.
- **Prova da borda:** largura = distância até quem faz a sombra x ângulo. Com 0,8 grau: 1 m dá 1,4 cm; 6 m dá 8 cm. Se a folha da árvore a 6 m tem a mesma borda do pé da lixeira, o ângulo não está valendo.

**Lumen vê a rua?** *View Mode > Lumen > Surface Cache*. Fachada em **rosa** não devolve luz: suba *Max Lumen Mesh Cards* na malha (fábrica 12, tente 24) ou parta o prédio. Em *Buffer Visualization > Base Color*, asfalto velho 0,10 a 0,14, calçada 0,25 a 0,35, parede clara 0,55 a 0,70.

## Como medir
Placa de 50 cm, *Base Color* 0,18, *Roughness* 1, *Specular* 0. Deitada no asfalto, uma no sol e outra na sombra, a mais de 1 m da borda. *Show > Visualize > HDR (Eye Adaptation)* dá os nits no centro da tela. **Razão = nits no sol / nits na sombra.** Depois, foto limpa e conta-gotas na placa.

## Tecla 3: manhã de sol (09h36)  ·  alvo: `alvo-3.jpg`
| Ajuste | Valor |
|---|---|
| Directional Light *Intensity* | **94.900 lux** (coluna `sol_fora_lux`; chegam 82.000 na rua) |
| Rotação | *Yaw* -37,7, *Pitch* -55,2 |
| *Source Angle* | 0,8; *Source Soft Angle* 0 |
| Céu, placa branca em campo aberto | **24.000 lux** |
| *Min* e *Max EV100* | **13,4** |
| *Local Exposure*: *Highlight Contrast* / *Shadow Contrast* | 0,8 / 0,9 |
| Height Fog: *Fog Density*, *Start Distance* | 0,015; 6000 (60 m). *Volumetric Fog* desligado: ele ignora o *Start Distance* |
| `molhado` | 0 |

**Cartão:** sol 4.370 nits, sombra 560. **Razão 7,8; aceito de 6 a 8.** Na tela: sol perto de 160, sombra perto de **64**. A sombra é um pouco azul: vermelho dividido por azul 0,95 na cena, contra 1,15 no sol.

## Tecla 2: sol depois da chuva (17h48)  ·  alvo: `alvo-2.jpg`
| Ajuste | Valor |
|---|---|
| Directional Light *Intensity* | **42.600 lux** (chegam 26.000) |
| Rotação | *Yaw* 115,2, *Pitch* -13,4 |
| *Source Angle* | 1,2 |
| Céu | **7.000 a 7.400 lux** |
| *Min* e *Max EV100* | **10,9** |
| *Local Exposure* | **0,65** / 0,9. É ela que segura o céu sem apagar a rua |
| Height Fog | 0,016; 6000 |
| `molhado` | 0,85, `Secando` 1 (`ceu/MOLHADO.md`) |

**Cartão:** nesta hora o sol não toca o asfalto daqui; meça a sombra, **216 nits, 3.770 lux**, tela perto de 95. Para a razão, ponha a placa em pé, virada para o sol, no alto do prédio da esquerda: pela conta, 7 a 8.
O céu fica bem mais claro que a parede na sombra (na cena, 4.200 contra 124 nits), mas com nuvem dentro: **nenhuma área grande acima de 245**.

## Tecla 1: noite de chuva (22h)  ·  alvo: `alvo-1.jpg`
| Ajuste | Valor |
|---|---|
| Directional Light | sem sombra; não pode iluminar o chão |
| Céu | 0,6 lux, cinza neutro. A linha das 22h da tabela é seca, com 0,35: multiplique as `nuvem_baixo_*` por 1,7 |
| *Min* e *Max EV100* | **4,4** (até 4,8 se seus postes forem mais fortes) |
| *Local Exposure* | 0,8 / 0,85 |
| Height Fog | 0,04, *Start Distance* 0, *Volumetric Fog* ligado, *Scattering Distribution* 0,6 |
| Postes | *Intensity Units* **Lumens**, 12.000, 4.000 K; velho 9.000, 2.000 K. *Use Inverse Squared Falloff* ligado, *Attenuation Radius* 3000, *Source Radius* 10 |
| `molhado` | 1 |

**Cartão deitado na rua:** 20 a 30 lux perto do poste (1,2 a 1,7 nit) e **6 no vão entre dois**. Na tela, perto de 80 e de 40. Se o vão der 0, falta luz de céu; se der 20, o alcance da lâmpada está comprido demais.
**Aqui muda a sua conta antiga:** as lâmpadas estão a 12% dos lumens, porque a exposição era de outra escala. Com EV100 valendo, volte **todas** a 100% de uma vez e mexa só no EV. Uma por uma, a proporção se perde.

## Volta zero: a crítica da foto que está no ar
**3, manhã.** (a) Sombra da árvore em 30 na tela; o alvo do asfalto na sombra é 45 a 55, com ele a 0,12 de cor. (b) Borda igual na folha alta e no pé do carro: é o ângulo ou o método barato. (c) Céu azul-anil; São Paulo de manhã tem azul lavado e muita nuvem. (d) O muro preto no fim da rua: sem ar entre ele e a câmera, vira recorte.
**2, tarde.** (a) **É a pior das três:** o asfalto velho e o novo têm brilho diferente e a emenda corta a rua em duas. Não é luz: iguale a rugosidade molhada dos dois. (b) O céu do lado da Paulista está em 245 chapado, sem nuvem. (c) O Hotel e a Quitanda estão azuis demais: falta o laranja que volta do prédio aceso em frente.
**1, noite.** A melhor. (a) O asfalto velho não reflete e o novo reflete tudo: a mesma emenda. (b) Copa das árvores e fachada da esquerda em preto sem desenho. (c) A luz azulada do cruzamento é mais forte que tudo e não tem dono.
**Os dois na rua** (`dois_na_rua.jpg`): o chuvisco na perna e no braço está na borda da sombra da lâmpada. Prove com `r.Shadow.Virtual.SMRT.RayCountLocal 16` e *Source Radius* 10. Sumiu, era isso.

## O que mandar a cada volta
1. A foto da rua **na câmera do alvo**, limpa, e a mesma com as duas placas.
2. Uma linha: nits no sol, nits na sombra, razão, EV e quadros por segundo.
3. O que mudou desde a anterior. **Uma coisa por vez.**
Câmera do alvo: a rua subindo, a Quitanda à direita, olho a 95 cm do chão, lente de 30 mm (*Field Of View* 62), virada para o azimute 245 (*Yaw* -70), 5 graus para cima.

## Onde o próprio alvo não passa na régua
Manhã: só o branco (222, alvo 248), porque não há parede branca no sol neste quadro. Tarde: medida com a régua de dia de sol, que não é a dela; meio e branco baixos, claro alto. Noite: preto 19 (alvo até 16) e quente alto, pela parede laranja. O reflexo do farol tem grão do Blender: não copie.
