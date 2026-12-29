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
