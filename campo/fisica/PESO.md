# Peso, material e queda de moto

Pedido do Victor (28/12, 15h51): "tem que ter queda de moto, colisão de carro com moto joga o caba longe, cada objeto tem um peso, precisa melhorar a colisão das partes do carro soltas, tipo uma porta com objetos, nada atravessa, objetos sólidos feitos do material que são, com peso e resistência equivalentes."

Completa o `CONTATO.md`. **Dono: Física.** Dano é dono do carro e das peças; Animação, do corpo que cai e levanta; Som, do som.
**Já existe e é para aproveitar:** `moto.js` cai e solta o piloto (`queda`, `Pessoa.doPiloto`), `soltos.js` já tem massa e material por objeto. **Falta** ligar os dois ao carro, às peças soltas e ao jogo.

## 1. Uma tabela só, `campo/fisica/materiais.json`
O peso **sai do material e do volume**, não do gosto: densidade x volume de matéria (oco conta a parede). Quando houver peso de catálogo, vale o de catálogo.
Valores de partida, de ordem de grandeza conhecida; a Física confere com fonte e anota.

| Material | kg/m³ | Como falha | Jeito |
|---|---|---|---|
| aço em chapa | 7.850 | dobra e fica, rasga na borda | amassa, raspa, solta faísca |
| alumínio | 2.700 | dobra menos, trinca | mais leve, sem faísca forte |
| ferro fundido | 7.200 | quase não dobra, quebra | tampa de bueiro, hidrante |
| vidro temperado | 2.500 | estoura em grão | vidro de porta |
| vidro laminado | 2.500 | trinca em teia e segura | para-brisa |
| plástico de para-choque | 1.050 | dobra, volta, racha no frio e na quina | leve, quica |
| borracha | 1.150 | não quebra, quica | pneu rola longe |
| concreto | 2.400 | lasca | não anda; quem bate é que perde |
| madeira | 600 | lasca e parte no veio | |
| papelão, papel, isopor | 20 a 700 | amassa, voa | vento leva |
| tecido, saco de lixo | | cede, rasga | não quica |
| gente | 1.000 | não quebra, mole por partes | dona da conta: `corpo.js` |

**Resistência:** cada material tem energia para marcar, para deformar e para quebrar, por área de contato. A mesma pancada marca o aço, estoura o vidro temperado e não faz nada no concreto.
**Quem leva a pior:** a energia se divide pela rigidez dos dois. Porta contra poste: a porta dobra. Porta contra lixeira de plástico: a lixeira voa.

## 2. Peças soltas do carro
| Peça | Peso de partida (estimado) |
|---|---|
| porta da frente, com vidro e forro | 20 a 32 kg, conforme o carro e a época |
| capô | 10 a 18 |
| tampa traseira | 10 a 20 |
| para-choque | 4 a 8; de ferro, nos antigos, 8 a 12 |
| roda com pneu | 13 a 22 |
| para-brisa | 10 a 14 |
| bateria | 11 a 15 |
| retrovisor, farol, calota | 0,4 a 3 |

- **Forma própria, já amassada:** a porta que cai leva o amassado, o furo e o vidro que ainda tem. Dois a cinco cascos convexos por peça, com o vão da janela **aberto**: dá para passar uma garrafa por ele.
- **Bate em tudo:** chão, guia, poste, parede, pessoa, outro carro, outra peça e objeto solto. **O carro que passa por cima** sente o calço, arrasta a peça e pode levá-la presa embaixo.
- **Presa por um lado:** porta e capô pendurados giram na dobradiça que sobrou e arrastam no chão, com faísca, até soltar.
- **Movimento:** cai de quina, gira, escorrega e assenta deitada. Raspa conforme o par de materiais. Depois de 1 s parada, não treme.
- **Porta aberta batendo:** andando com ela aberta, poste e carro parado fecham, dobram para trás ou arrancam, pela força. Quem estiver na frente é derrubado.
- **Dá para pegar:** peça até 25 kg pode ser erguida com as duas mãos, com esforço no corpo; acima disso, só arrastada.

## 3. Queda de moto e carro contra moto
**A conta é a de verdade:** quantidade de movimento, sem empurrão inventado. O piloto **não** é colado na moto: ele segue com a velocidade que tinha, bate no que está na frente e só então voa.

| Batida | O que acontece |
|---|---|
| carro pega a moto por trás | moto é empurrada para a frente; o piloto senta no capô, sobe no para-brisa e, forte, passa por cima do teto |
| carro cruza e a moto bate na lateral | a moto para; o piloto passa por cima do guidão, bate na porta, no teto ou voa por cima |
| carro pega a moto de lado | perna primeiro; piloto rola no capô, moto deita e escorrega, solta faísca |
| de frente | as velocidades somam; piloto vai ao para-brisa ou por cima |
| moto sozinha: areia, óleo, faixa molhada, buraco, trilho, guia | a roda perde o chão; de leve, deita e escorrega; se a roda volta a pegar de repente, **joga o piloto por cima** |
| freada só da frente | levanta a traseira e capota por cima |
| porta de carro que abre | a clássica do corredor: mão e ombro na porta, piloto por cima |

**Distância, para conferir** (conta minha, fórmula de Searle, corpo no asfalto seco com atrito 0,7): arremessado a 30 km/h, uns 5 m; a 50, uns 14; a 80, uns 36. Na chuva, mais. É a distância até parar, voo mais arrasto.
**No chão:** corpo rola e escorrega por partes, perde velocidade pelo atrito e **bate no que encontrar**, guia, poste, carro parado. A moto pesa 110 a 200 kg, segue escorregando de lado, gira, larga retrovisor, pedaleira, seta e baú. O baú abre e a entrega se espalha.
**Capacete:** fica na cabeça na maioria das quedas, risca e racha; solta raramente. Sem capacete, o dano é maior.
**Depois:** conforme a pancada, levanta e reclama, senta tonto, manca, fica no chão e alguém liga para o SAMU. O trânsito para e junta gente. Quem fugiu do lugar é procurado.
**Vale para o jogador também**, com a câmera acompanhando o corpo sem entrar em nada.
**Regras do jogo que não mudam:** criança nunca é atingida nem vai na garupa. O sangue segue o nível escolhido nas opções. Nenhuma câmera lenta de comemoração.

## 4. Metas
| Critério | Meta |
|---|---|
| quantidade de movimento antes e depois, por batida | diferença até 5% |
| distância do arremesso contra a conta | até 25% de diferença |
| 200 batidas de carro e moto sorteadas, de 10 a 120 km/h, em todo ângulo | nenhuma travessia, nenhum valor inválido, ninguém preso dentro do carro |
| porta solta jogada contra 30 objetos da rua | zero travessia, para em até 3 s |
| peças soltas ativas ao mesmo tempo | 40, dentro de 1 ms; as mais velhas dormem |

**Provas:** `?teste=moto` com botões para cada batida da tabela, câmera lenta e repetição; `?teste=pecas` com porta, capô, para-choque e roda contra poste, lixeira, vidro, gente e carro.

## 5. Ordem
1. Física: `materiais.json`, e a primeira lista do `atravessa.mjs`, que já está em andamento.
2. Física e Dano: porta e roda soltas com forma, peso e contato com tudo. É a peça que mais aparece.
3. Física: carro contra moto e piloto solto. Dano: peças da moto que caem, tanque amassado, roda torta.
4. Animação: proteger o rosto com os braços no voo, encolher, rolar, levantar de quatro jeitos.
5. Obra, Interiores, Marca e Catálogo: `material` em cada peça; o peso sai sozinho.
6. Som: par de materiais e força. Sistemas: trânsito para, SAMU, curiosos, seguro da moto.
