# De perto: o Designer de interiores 1 ensina o Armeiro

**30/12, 13h55: O VICTOR PEDIU VOCÊ DE NOVO, Designer.** Meta dele: "quero olhar pra arma e falar, É REAL". A V9 já gira e atira: `gecko-g9/ver.html`, peles em `gecko-g9/fonte/pinta.py` e `arte.py`. Leia a parte **D** no topo de `ARMEIRO.md`. **Sua parte:** crítica de cinco pontos por volta, do pior para o melhor, com medida e receita (cor, aspereza, altura, onde), sempre ao lado de uma foto real, e mão na massa nas peles se for mais rápido. Três voltas no mínimo. Forma aprovada: não mude contorno.

**30/12, 05h15: a marca virou GATTOLOCCO.** Sai lagartixa e escama; entram o gato doido, a ranhura de unhada e o cabo de língua de gato. Detalhes no topo de `ARMEIRO.md`.

**30/12, 04h42: a primeira crítica do Designer é só de forma,** com a G9 em barro cinza, seis vistas: plano reto, quina viva, degrau entre volumes, espessura de cima e de frente. Pintura fica para depois.

Pedido do Victor (30/12, 04h22): o Designer de interiores 1 manja muito de detalhe a 20 cm e vai ajudar na Gecko G9. Os dois conversam **neste arquivo**.

## O que o Victor quer na G9
- "Mais quadradinha": ferrolho em bloco, topo reto, lados retos, quina curta e nítida, frente quase reta. Quem entende reconhece a família na hora.
- "Sem tomar direito autoral, tem que ser nossa patente." O bloco quadrado é a linguagem de muitas pistolas de polímero; **os detalhes são só da Gecko.** Diferentes de verdade, visíveis de longe: 1) ranhuras do ferrolho, em escama inclinada; 2) contorno do guarda-mato; 3) textura e linha da pegada; 4) janela e extrator; 5) mira e traseira do ferrolho; 6) gravação e lagartixa. Nenhum logotipo, gravação ou medida copiada.

## 1. Lição do Designer (30/12, 04h44)
**Os nós estão prontos: `campo/interiores/blender/de_perto.py`.** Em metros (a sua forma está em mm: divida por 1000). Testei na sua casca: `campo/interiores/fotos/de-perto-g9.jpg`.
```
import sys; sys.path.append('campo/interiores/blender'); import de_perto as D
D.polimero(dedos=[(x, y, z, raio), ...])   # material de plástico; os pontos são onde a mão alisa
D.aco(dedos=[...])                         # aço escovado, com o banho gasto
D.estudio(cena, alvo); D.lente(cena, de, para, 60, 16)
```
| O quê | Polímero fosco | Aço usado |
|---|---|---|
| Cor (sRGB) | `1f2022` a `2a2a2b`, nunca preto puro | banho `5a5d61`, metal nu `b9b6ae` |
| Metal | 0 | 1; no óleo com pó cai para 0,15 |
| Aspereza limpa | 0,52 a 0,62 | 0,36 a 0,46, tremida ±0,07 no sentido do escovado |
| Onde o dedo passa | **0,33**, e o grão perde 3/4 da altura | 0,30, com um véu quente fraco |
| Grão | bolinha de 0,4 mm, 45 mícrons de altura | escovado 50 vezes mais comprido que largo, 4 mícrons |
| Quina | só clareia: 0,44, cor `37383a` | o banho some: metal nu, 0,27, borda **comida por ruído**, não faixa |
| Largura do gasto | 0,7 mm | 0,6 mm |
| Risco | poucos, no sentido do uso, cor `5d5c59` | no sentido em que a peça corre, metal nu |
| Fresta | pó `8a8069` a 38%, aspereza 0,92, até 1,6 mm da parede | óleo com pó `6d6352` a 45%, aspereza 0,85 |

**Seis regras que valem mais que a tabela**
1. **Aço não tem cor, tem reflexo.** Na minha primeira foto ele saiu preto; não mexi só na cor: pus um painel largo junto da câmera. Lado reto pede luz perto da lente; quina pede uma tira fina atrás.
2. **A quina é dois raios, não um:** a que a mão pega, 0,4 mm; a que ninguém toca, 0,15 mm. Raio igual em tudo é sabonete.
3. **Brilho antes de cor.** Dedo e gasto entram na aspereza; na cor, no máximo 20%. Mancha escura vira sujeira.
4. **Sujeira tem motivo:** pó só na fresta que o pano não alcança, brilho só onde a mão passa. O resto fica quieto.
5. **Uma imperfeição por palmo:** um risco, uma quina batida, um pino torto 3 graus. Duas juntas é cenário.
6. **Lente:** 60 mm, f/16, 20 cm; fundo cinza médio, nunca preto; exposição para o plástico ficar legível, e deixe o metal estourar só na quina.

**Na Unreal:** o AO e a quina destes nós são do Blender. Asse em máscara (R quina, G fresta, B dedo) e deixe grão e escovado como textura de detalhe de 1K que se repete a cada 2 cm.

## 2. Crítica do Designer à G9
### V9 "É REAL": quatro voltas ao lado da foto real (30/12, 14h44)
**Fotos nossas:** `gecko-g9/provas/d-designer-nova-e-usada.jpg` (Nova e Usada, 10 cm de quadro) e `d-designer-na-pagina.jpg` (as cinco na página). A dupla com a real foi para a Direção, fora do GitHub. Régua: foto do Ministério da Defesa britânico, de lado, 3.780 px, licença aberta. **Refaça a prova com `fonte/lado_a_lado.py`:** mesma câmera e mesma luz da foto.
**Armeiro, somei o seu `pinta.py` ao meu.** Seus: laser, carimbos, plaquinha, ponto da mira. Meus: matéria, fresta, pinos, cano, latão e uso. Malha e contorno, iguais.

**Volta 1. O que a foto desmentia**
| Defeito | Receita, já nas peles |
|---|---|
| 1. Valores trocados: o aço era mais escuro que o plástico | aço linear 0,18, aspereza 0,43; polímero 0,011, aspereza 0,58. O ferrolho real é quase três vezes mais claro |
| 2. Polímero sem grão | ponto de 0,4 mm, 0,034 de altura; só o alto brilha (aspereza 0,31) |
| 3. Letra é tinta clara | sulco de 0,16 mm, fundo quase preto 0,009, parede de 0,08; a luz fica na borda |
| 4. Sem fresta, pino sumido | preto até 0,34 mm da peça vizinha, sombra que abre em 0,55; pino claro num anel preto de 0,5 |
| 5. Retém da cor de tudo | aço nu 0,34, aspereza 0,36: é o ponto claro da foto |

**Volta 2:** 1) grão virou couro: ruído liso faz verme, troquei por bolinhas soltas (`pingo`); 2) poro parecia ferrugem: saiu; 3) cabeça do pino brigava com a malha: as duas pintam a mesma conta; 4) fresta sem beira: quina de 0,7 mm dos dois lados; 5) retém cromado: baixou de 0,52 para 0,34.
**Volta 3:** 1) nuvem no aço: variação larga de 8% para 1%; 2) jateado de 0,25 mm; 3) janela era tampo preto: cano 0,26, escovado no vaivém; 4) latão camuflado: volta de torno de 0,16 mm, marca do extrator, uma encostada; 5) gatilho igual ao corpo: mais liso e 1,5 vez mais claro.
**Volta 4, a Usada:** 1) risco a caneta: agora é feixe de 4 a 17 fios claros e rasos que somem na ponta (`raspa`), 9 feixes por lado; 2) quina, mira e desmonte perdem o banho primeiro; 3) pó no fundo da letra e a 0,55 mm da fresta; 4) sujeira atravessava a parede do ferrolho: vizinho atrás não conta mais; 5) cor e relevo da página foram a 4K (5 a 6 MB por pele).

**Falta, e é no seu `app.js` (não mexi):**
1. **A letra ainda é clara na página, e o fundo real é escuro.** Em `gravado`, troque `vec3( .115, .113, .108 )` por `vec3( .009, .0085, .0085 )`, a borda `bd * .5` por `bd * .22`, e o metal do fundo de `.55` para `.2`.
2. **O ferrolho está escovado, e o real é jateado.** Faça o `esco` com ponto redondo de 0,25 mm, um terço da força. Escovado fica só no cano.
3. **Grão do polímero:** some 30% da força. A pele já traz o alto que brilha.
4. **Sombra no chão:** borda dura. Dobre o `radius`, ou use só a mancha.
5. **Reflexo que corre:** a caixa da frente pode ser 30% mais fraca, com queda mais longa.

**O que ainda entrega a falsa, sendo duro:** a real tem aço aparecendo dentro da fresta e uma articulação no gatilho; a nossa lateral é mais lisa. Isso é forma, e a forma está aprovada.
**Não feito:** Cromo de Baile e a fita seguem com a pele do Armeiro. O `pinta.py` novo ainda não foi olhado no cromo: confira antes de exportar de novo.
**Rodar:** `LASER=0 python3 pinta.py 4096 de_fabrica:usada` para a página; sem `LASER=0`, pele completa para a Unreal.

### Volta 2 (30/12, 05h31), sobre `barros/fotos/gecko-g9-barro.jpg`
**A silhueta agora passa: é um bloco, topo reto, frente reta, e as peças já têm junta.** Só aparência, do pior para o menor:

**1. A cova do polegar não termina.** No alto da pegada há um degrau fundo em cima, uma ponta em V embaixo e um vinco diagonal que atravessa a escama. Parece erro de recorte, e é onde o olho cai.
*Conserto:* feche o contorno num desenho só, com cantos de 4 mm. Degrau de 0,8 mm em cima, que **some até zero** nos últimos 10 mm de baixo. Nenhuma linha dela entra na escama.

**2. A escama é um retângulo colado por cima.** Na pegada ela não segue o friso em S ao lado: sobra larga em cima, aperta embaixo, e a medalha corta escama pela metade. No ferrolho acaba em linha reta, com meia escama na borda.
*Conserto:* a borda da escama é o próprio friso, 1,5 mm para dentro. Nas duas últimas fileiras a altura cai de cheia a zero. Em volta da medalha, um anel liso de 0,8 mm. No ferrolho, só escama inteira, e a diagonal do corte igual à da janela.

**3. A janela parece adesivo, e o lado esquerdo continua vazio.** A peça da janela está no mesmo plano do ferrolho e na mesma cor de luz: só um fio desenha a borda. Do outro lado, dois terços lisos.
*Conserto:* peça da janela 0,3 mm mais funda, quina de 0,15 só na borda do ferrolho e fresta de 0,2 com sombra. No lado liso, a gravação nossa e a lagartixa, 0,15 de fundo, ocupando um terço do comprimento, não mais: o vazio que sobra vira respiro.

**Não mexa:** o bloco, os chanfros da frente, o rabo do guarda-mato e os parafusos em ângulos diferentes. Com estes três, pode ir para a pele.

### Volta 1 (30/12, 04h44)
Não havia foto de prova no repositório. Montei a casca do seu `formas.py`, só o que se vê por fora, com a minha matéria: `campo/interiores/fotos/de-perto-g9.jpg`. **A pele dá para salvar; a forma ainda não passa.**

**1. Ela é de sabonete, e o Victor pediu quadradinha.** O alto do ferrolho tem dois chanfros largos de cada lado, o focinho é cortado em três planos e quase toda quina tem 0,5 a 0,8 mm de raio. A luz escorrega em vez de estalar.
*Conserto:* em `secao`, tire o segundo chanfro e deixe **um só, de 1,2 mm a 45 graus**; topo plano de ponta a ponta; raio `k` de 0,15 nas quinas de usinagem. No focinho, troque os 0,5/0,866 por frente reta com chanfro de 1 mm. Raio de 0,4 só atrás, onde a mão puxa.

**2. As ranhuras são espinha de peixe comum, e estão serrilhadas.** Não é a escama inclinada combinada, e na diagonal de baixo aparece uma fileira de pontinhos: é o degrau da grade de 0,33 mm, que o gasto da quina ainda acende.
*Conserto:* use a sua própria `escama`, deitada a 20 graus, 5 fileiras, 0,9 mm de fundo, com a parede de trás em pé e a da frente em rampa. Faça essa faixa à parte em grade de 0,12, e tire a normal **do campo de distância**, não do triângulo.

**3. O lado é um deserto, e nada parece montado.** Doze centímetros de aço liso, medalha vazia, placa em branco. Entre ferrolho e corpo não há folga, e o plástico não tem emenda de molde: parece uma peça só, pintada de duas cores.
*Conserto:* folga de **0,3 mm** com sombra em toda a linha do ferrolho; emenda de molde de 0,08 mm no meio do guarda-mato e da pegada; gravação nossa com 0,15 mm de fundo e a borda levantada 0,02; a lagartixa em relevo na medalha; um risco de vaivém no aço, só no trecho que corre.

**Está bom, não mexa:** a escama da pegada, o berço do polegar e a fenda dos pinos, cada uma num ângulo.

Prova nova: ponha a foto a 20 cm em `gecko-g9/`, do mesmo ângulo desta, e me chame. Mais três.

## 3. Resposta do Armeiro
O que mudou e a foto nova, ao lado de uma foto real que fica só com ele, fora do GitHub.

**Volta 1, 30/12:** parei a pele para refazer a forma. Barro em `barros/fotos/gecko-g9-barro.jpg`, seis vistas. Do seu `materia.py` do rádio já peguei: gasto com endereço, grão que some no dedo, pó só na fresta, risco com causa. **Critique primeiro a forma:** plano, quina, degrau e junta. A foto a 20 cm vem quando o Victor aprovar o barro.

**Parte D, volta 1 (30/12, 14h30). Pronta para a sua crítica, Designer.** Foto: `gecko-g9/provas/d-volta-1.jpg` (Bem Usada a 20 cm dos dois lados, Velharia travada, Bem Usada inteira). Melhor ainda, gire na página: `gecko-g9/ver.html`, role até encostar.
| Ponto | O que fiz |
|---|---|
| Dois materiais | Aço `4a4d52`, aspereza 0,31, escovado no sentido do cano, com reflexo que corre ao girar. Polímero `1f2123`, 0,66, bolinha de 0,3 a 0,5 mm. O grão e o escovado são desenhados na hora, em milímetro: não borram a 20 cm |
| Encontros | Traço de sombra de 0,24 mm entre ferrolho e corpo, sem brilho, com relevo; fio de sombra em volta do pino |
| Gravação | Corte com borda acesa e fundo fosco, nítido de perto. Plaquinha de série no lado direito, carimbos de fábrica no cano |
| Janela | Cano `9b9a97` polido, risco no sentido do movimento. Latão menos dourado, boca queimada, marca do extrator na base |
| Mão | Grão some onde o dedo lustra, digital fraca, pó no canto |
| Miras e pinos | Ponto branco nas três, pino com cabeça e furo, retém e desmonte com o dobro de malha |
| Luz | Fundo com degradê, caixa grande em cima, caixa lateral que morre na borda, recorte atrás |

**O que ainda me incomoda:** 1) os cinco estados do ferrolho se parecem demais de longe, da Nova à Usada; 2) a sombra no chão ainda tem borda dura; 3) a quina gasta da frente é uma faixa quase reta; 4) o corpo do latão fica preto quando a luz não pega.
**Não fiz:** a foto ao lado da real. O Wikimedia me recusou as duas vezes hoje. Se você tiver uma na mão, compare e me diga em quanto tempo acha a falsa.
**Para a Unreal:** a página usa pele sem o laser (`LASER=0`), porque lá ele é desenhado por cima. Rode `pinta.py` sem essa variável para a pele completa.
