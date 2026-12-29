# Realismo: o que o DLSS 5 faz na imagem, e como chegamos perto sem ele
O Victor, 29/12, 17h55: "quero me aproximar mais ainda da realidade como o DLSS 5 se aproxima, porém sem usá-lo". E: "parecido com GTA, o mais próximo da visão da realidade".
Vimos três vídeos de GTA 6 com DLSS 5 (um deles ligado contra desligado) e dois de chuva sem ele. Só olhamos: nenhum quadro foi salvo nem entra no projeto. **O DLSS 5 é só para placa da série 50; a nossa 2060 não roda.** Ele é a régua, não a ferramenta.

## O que muda quando ligam, e o nosso jeito
| O que se vê | Nosso jeito na Unreal | Custo |
|---|---|---|
| **Menos cor.** Céu azul vira cinza, pele laranja vira pele, branco fica neutro. Cor forte sobra só no que é forte de verdade: letreiro, lanterna, roupa | cor base das texturas sem exagero (saturação até 0,55 em parede, terra e pele) e a LUT nova | zero |
| **Sombra de contato.** Embaixo do nariz e do queixo, na gola, atrás do braço, embaixo do carro, no encontro da parede com o chão | *Contact Shadows* 0,02 a 0,05 nas luzes principais; *Ambient Occlusion* de tela com raio de 30 a 60 cm; mancha escura macia embaixo de cada carro (*decal* preso à roda) | 0,6 ms |
| **Textura fina em tudo.** Malha da camiseta mesclada, areia com grão, concreto com poro | segunda normal de detalhe, repetida a cada 10 a 30 cm, até 4 m da câmera, em roupa, parede, calçada e painel | 0,3 ms |
| **Nada é uniforme.** O brilho muda dentro do mesmo material | mapa de rugosidade com variação de 0,15 a 0,25; dedo, pó, escorrido | zero |
| **Luz atravessa coisa fina:** orelha, folha, toldo, cabelo contra a luz | *Subsurface Profile* na pele, *Two Sided Foliage*, contorno de cabelo | 0,3 ms |
| **Claro estoura macio e escuro fica escuro** ao mesmo tempo, como câmera | exposição travada, curva da LUT, *Local Exposure* leve (0,8 nas duas) | 0,2 ms |

**O que ele faz de ruim, e nós não copiamos:** contorno duro nas bordas, rosto que muda de cara e nitidez demais no fundo.

## A noite do GTA 6, em cinco linhas
1. **O escuro é preto, neutro e limpo.** O céu quase não tem cor. Não há véu de névoa por cima de tudo.
2. **A névoa existe só dentro da luz:** cone curto embaixo do poste, halo pequeno na lâmpada.
3. **Ilhas de luz com nada no meio.** Árvore acesa de baixo, vitrine, poste, e preto entre elas.
4. **Dezenas de luzinhas no fundo:** janelas, torres com ponto vermelho, semáforo, farol. O fundo é escuro **e** cheio.
5. **Chuva: poucas gotas vistas**, curtas, só perto da luz. No chão, coroinhas de água pequenas.

## Onde ganhamos dele
O chão molhado do GTA é quase fosco. O da Augusta de verdade é espelho quebrado. É aí que o nosso passa na frente.

# Estudo de 29/12, 18h20: 164 quadros tirados de sete vídeos (uns 990 minutos no total)
Cinco de GTA 6 (dois com DLSS 5, um de seis horas de noite com chuva, um de cinco horas de dia com chuva, um dirigindo à noite) e **dois da São Paulo de verdade**, Paulista e Augusta, de noite na chuva e de dia. Tudo na mesma conta. Não assistimos corrido: são quadros espalhados do começo ao fim. Nenhum foi salvo.

| Valor do meio, 0 a 255 | preto (10%) | meio (50%) | claro (90%) | pico (99%) | cor | quente |
|---|---|---|---|---|---|---|
| **São Paulo real, noite e chuva** | 12 | 42 | **112** | **238** | 0,22 | 1,2 |
| GTA 6, noite e chuva, a pé | 18 | 31 | 66 | 166 | 0,27 | 1,0 |
| GTA 6, noite, dirigindo | 2 | 15 | 46 | 180 | 0,36 | 0,8 |
| Nossa noite hoje | 10 | 28 | 51 | 183 | 0,24 | 1,1 |
| Nosso alvo novo | 14 | 27 | 75 | 219 | 0,19 | 1,1 |
| **São Paulo real, dia** | 33 | 104 | 182 | **251** | 0,21 | |
| GTA 6 com DLSS 5, dia | 30 | 94 | 177 | 249 | 0,16 | 1,1 |
| GTA 6, dia de chuva | 35 | 68 | 144 | 209 | 0,16 | 1,0 |
| **Nossa de dia** | **52** | 100 | 175 | **194** | 0,17 | 1,1 |
| Rua da Quitanda (Blender) | 20 | 52 | 133 | 219 | **0,42** | **2,5** |

## O que isso ensina
1. **São Paulo na chuva tem muito mais contraste que o GTA 6:** preto mais preto e claro quase duas vezes mais claro. É por aqui que passamos na frente. O claro vem de **farol de frente batendo no asfalto** e de **loja aberta**: todo quadro de rua à noite tem um dos dois.
2. **O nosso dia está lavado.** Falta preto na sombra e falta branco: nada passa de 194, quando na rua real há sempre céu, parede clara ou reflexo de para-brisa estourando em 250. Conserto: sombra mais funda (menos *Sky Light* na sombra), branco verdadeiro no céu e brilho de sol na lataria.
3. **Dia de chuva é quase sem cor** (0,12 a 0,18): céu cinza claro, folha escura, e o chão espelhando o céu. Cor só em toldo, carro e semáforo.
4. **Quem dá realismo de dia em São Paulo não é o prédio, é a rua:** calçada portuguesa remendada, faixa gasta, tapume, porta de aço pichada, fio, árvore quebrando a calçada, sombra de copa no chão. Prédio alto fecha o céu dos dois lados.
5. **A Quitanda está linda, mas quente e colorida demais** para virar regra. Alvo: cor até 0,27, quente até 1,3.

## A ferramenta: `ferramentas/regua.py`
`python3 regua.py noite foto.jpg` diz se está **ok, BAIXO ou ALTO** em cada linha. Toda foto de entrega de rua vem com ela. Não é lei: close, interior e estúdio fogem. Mas foto de rua com três linhas fora não é aprovada.

# O que os manuais e fóruns dizem, já virado em ordem
| Assunto | Regra para nós | Fonte |
|---|---|---|
| Orçamento de luz a 60 quadros | luz rebatida e reflexo juntos em até 4 ms; cada nível de qualidade custa metade do de cima | guia de desempenho do Lumen, Epic |
| Reflexo do chão molhado | **reflexo fica no nível 2** (`sg.ReflectionQuality 2`): no 1 o Lumen desliga e sobra só o reflexo de tela, que some na borda. Se faltar tempo, baixe a **luz rebatida** para 1, não o reflexo | idem |
| Quem ganha reflexo | *Max Roughness To Trace* em 0,30 a 0,40; folha em 0 (`r.Lumen.Reflections.MaxRoughnessToTraceForFoliage 0`) | idem |
| Muita luz com sombra | até 5: sombra comum. De 10 a 30: medir os dois jeitos. Acima de 50: *MegaLights*. Lâmpada pequena e forte ferve: dê raio a ela e encurte o alcance | StraySpark e fórum da Epic |
| Exposição | travada, com valores reais de lâmpada; nunca aumentar luz para clarear foto | Epic e 80 Level |
| Cor de textura | seco e não metálico entre 50 e 243 em sRGB. Nada preto puro, nada branco puro. Metal de 186 a 255 | tabela de Sébastien Lagarde |
| Molhado | escurece quem **absorve** (asfalto, reboco, tijolo, pano) e quase não muda quem não absorve (azulejo, vidro, metal, tinta) | MIT, *Rendering of Wet Materials*, e Lagarde |
| Cabelo | fio a fio só em cena e a menos de 2 m; jogando, cartão. É a parte mais cara de uma pessoa | Epic e fóruns |
| Rosto | nível de detalhe 0 só em close; na rua, a partir do 3 | fórum da Epic |

**Nada disto foi medido na nossa placa.** Uma mudança por vez, com os quadros por segundo antes e depois.
