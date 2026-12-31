# O jogo é um executável de PC (Direção, 31/12, 04h50)
Victor: **"não quero fazer pra Chrome, quero fazer executável de PC nível foda"**; **"botar os detalhes que estamos desenhando e tudo mais, de quantos gigas que der"**.
**Regra nova:** nada novo do jogo nasce para o navegador. Página só serve para rascunho, prova e livro. Tudo o que é jogo termina dentro da Unreal.

## A pedra no caminho
Toda a regra do jogo (andar, soco, bala, sangue, porta, dor) está em **Python**, umas 4 mil linhas. **Python da Unreal só existe dentro do editor.** A Epic diz isso na página "Scripting the Unreal Editor Using Python": não roda em executável. Então, hoje, um `.exe` abriria a rua e os bonecos **parados**.
- **Python continua** para montar mapa, importar, gerar malha e tirar foto: isso roda antes, no editor.
- **O que acontece durante a partida passa para C++.** Daqui em diante, regra nova de partida já nasce em C++.
- Plugin de terceiros que roda Python no jogo: não. É dependência a mais no coração do jogo, e mais lento que C++ no que roda a cada quadro.

## Degraus. Cada um termina num `.exe` que abre com dois cliques
| Degrau | O que tem | Passa quando |
|---|---|---|
| **0. Ferramenta** | Compilador da Microsoft (autorizado em 30/12), projeto virando C++, um módulo `Crime` vazio | compila e o editor abre igual |
| **1. A rua abre** | A esquina, luz, chuva, andar e olhar, menu com Sair. Bonecos respirando | abre fora da Unreal, 60 quadros, sem erro em 5 min |
| **2. A pancada** | Soco, bala, braço na ferida, sangue, roupa, em C++ | igual ao Python, lado a lado, na mesma semente |
| **3. O Grajaú** | Casa, condomínio, a rua do mapa com prédio de verdade, porta que abre | da cama à esquina sem tela de carregar |
| **4. A ilha** | Chão, ruas, 148 mil prédios, árvores, carro para atravessar | Paulista ao Grajaú de carro, sem engasgo |

## Quantos gigas
**Disco pode ser grande. O aperto é a memória da placa (6 GB na RTX 2060).** Gastar disco compra variedade e nitidez de perto; não compra tudo na tela ao mesmo tempo.
- **Alvo de disco:** até 100 GB instalado, se couber. Antes de tudo, o PC mede e anota quanto há livre em cada unidade. Construir pede folga: conte três vezes o tamanho do jogo.
- **Textura:** 4K no que se vê a um palmo (pele, arma, roupa, asfalto, muro, balcão), 2K no resto, em textura virtual, que só carrega o pedaço visto.
- **Malha:** Nanite no que é duro (prédio, muro, objeto, carro parado). Detalhe esculpido de verdade, não pintado.
- **Mundo:** World Partition, em pedaços; o interior carrega quando se chega perto da porta.
- **Onde instalar:** jogo que carrega andando precisa de SSD. O D: é HD comum e vai engasgar.
- **Duas qualidades no mesmo executável:** *Alta*, travada em 60 na RTX 2060, e *Máxima*, para placa mais forte, com a textura inteira e a luz sem economia. A diferença é ajuste, não outra arte: ninguém nivela por baixo.

## O que não vai para o executável
Nada em `exporta/`, prova, câmera de foto, música do ElevenLabs sem licença conferida, nem arquivo bruto do Mixamo. A tela de créditos com OpenStreetMap, GeoSampa, BodyParts3D e os demais entra **no degrau 1**, porque a licença pede.
**O executável não sobe para o GitHub**, que recusa arquivo grande. Fica no PC do Victor.
