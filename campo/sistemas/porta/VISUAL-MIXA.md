# Como a mixa aparece no jogo
Pedido do Victor, 29/12: "tem q ser tudo realista, tipo a tranca do skyrim que aparece a micha por fora e tal". A página `teste/mixa.html` serve **só** para medir dificuldade. O desenho dela não vai para o jogo.

Alvo de imagem: `campo/unreal/prontos/fechadura/alvo-mixa.jpg` (feito por nós; `alvo-mixa.py` refaz).

## O que se vê
1. Segurou o botão na porta trancada: em 0,5 s a câmera desce e cola na fechadura, a uns 20 cm, com o fundo desfocado. **Sem corte, sem tela separada, sem menu.** É a mesma porta, com a mesma luz, chuva e hora da rua. O mundo continua: passa carro, passa gente, alguém pode ver.
2. **A mixa é vista só por fora.** Entra no rasgo e gira com o analógico. A mão segura o cabo, embaixo do quadro e um pouco fora de foco.
3. **Nunca mostrar por dentro**: nada de corte, raio X, pino, nome de peça ou explicação. O jogo não ensina a abrir porta de verdade.
4. **Nada escrito na tela** além dos botões na primeira vez. Quem informa é o metal, o som e o controle.

## O que cada momento mostra
| Momento | Imagem | Som e controle |
|---|---|---|
| Procurando | mixa gira, reflexo corre no aço | clique baixo; seco perto do ponto |
| **Achou o ponto** (parou em cima) | miolo cede um fio, reflexo muda e a mixa para de tremer | **"toc" grave, depois zumbido baixo e vibração constante** |
| Cansando (depois de 65%) | mixa entorta aos poucos | rangido cada vez mais junto |
| Forçou no lugar certo | miolo gira macio até o fim | estalo grave, vibração curta |
| Forçou no lugar errado | miolo anda pouco e trava; mixa **entorta e treme** | rangido, vibração áspera, gatilho duro no DualSense |
| Quebrou | ponta parte, mão recua, o toco cai com física no chão | estalo agudo |
| Abriu | câmera volta para trás junto com a porta abrindo, sem corte | trinco e dobradiça |

Quanto o miolo gira ao forçar = `brilho` do `mixa.js` × 90°. Quanto a mixa entorta = `cansaco` ao quadrado × 14°.

## Fechaduras (malhas separadas: espelho, miolo, maçaneta, mixa inteira, mixa partida)
| Porta | Aparência |
|---|---|
| comum | latão gasto, porta de madeira pintada várias vezes, ou alumínio branco simples |
| reforçada | aço escovado, espelho grosso, porta maciça |
| multiponto | preta fosca, porta blindada de prédio rico |

Sem marca nenhuma gravada. Risco e gasto são sorteados pela porta: fechadura de prédio velho não tem cara de nova. 8 a 15 mil triângulos cada, textura de 2K, até 3 ms de custo no quadro.

## Quem faz
- **Materiais:** as três fechaduras e as duas mixas, em `campo/unreal/prontos/fechadura/`.
- **Anima:** a mão na mixa (procurar, forçar, tremer, quebrar, abrir), dele e dela.
- **Unreal:** câmera e montagem, depois da fila atual.
