# A porta na Unreal, em Blueprint
Regra pronta e testada em `porta.js` e `mixa.js`. **Nada disto foi montado na Unreal nem jogado por gente.** Números sem fonte: são de jogo, ESTIMADOS e afinados em simulação.

**Visual:** realista, na própria porta. Vale o `VISUAL-MIXA.md`.

**Limite:** o minijogo é abstrato. Um ângulo escondido e dois sinais. Nada de desenho de fechadura por dentro, de nome de peça nem de gesto real, no texto ou na animação.

## Números
| O quê | Valor |
|---|---|
| Bolinha aparece / some | 2,5 m / 2,8 m da maçaneta, olhar com cosseno acima de 0,82 / 0,70 |
| Opções aparecem / somem | 1,0 m / 1,2 m |
| Partida | trancada 80%, fechada 14%, encostada 6% |
| Soma no trancada | rico +8, popular -12, vila -8, cortiço -18, porteiro +4, 0h às 5h +10; teto 93%. O resto divide 70% fechada, 30% encostada |
| O dia da porta vira | 6h |
| Tranca (comum, reforçada, multiponto) | rico 5/35/60, médio 50/40/10, popular 80/18/2 |
| Barulho (raio) | abrir 1,5 m, maçaneta trancada 3,5 m, mixa que quebra 3 m |
| Porta quebrada | conserto em 2 a 4 dias; cada pessoa que passa tem 12% de ligar, e só uma liga |

| Tranca | Largura do ponto (±) | Sinal começa a | Pontos falsos | Erros | Automático | Golpes | Raio do golpe |
|---|---|---|---|---|---|---|---|
| comum | 1,8° | 46° | 0 | 3 | 38%, 5 s | 2 a 4 | 16 m |
| reforçada | 1,2° | 36° | 1 | 2 | 33%, 7 s | 4 a 7 | 19 m |
| multiponto | 0,7° | 23° | 3 | 1 | 30%, 9 s | 8 a 12 | 22 m |

**Sinal.** `d` = distância até o ponto. Dentro da largura, `brilho = 1`. Fora, `brilho = 0,86 × (1 − (d − largura) / alcance)²`, nunca abaixo de 0. Ponto falso: `falso = (1 − distância / 14)²`.
`pressa` = 1 até 40°/s e desce até 0,25 a 150°/s. `vibra = max(brilho; 0,7 × falso) × pressa`. A cada 1,5° andado toca um clique: `(0,12 + 0,88 × max(brilho; 0,35 × falso)) × pressa × (1 − 0,35 × chuva)`.
Forçou no lugar errado: conta um erro e o ponto escorrega até 8°. Largura cresce até 60% com a habilidade (multiponto, 40%).
**O ponto certo avisa** (pedido do Victor, 29/12). Parado em cima dele, abaixo de 12°/s, por 0,12 s na comum, 0,20 s na reforçada e 0,30 s na multiponto:
- `soltou`: toca **uma vez** um "toc" grave de metal cedendo;
- `livre`: vibração **constante e lisa** no controle, com um zumbido baixo do metal, até sair do ponto ou forçar. No DualSense, o gatilho amolece.
O ponto falso treme irregular e **nunca** avisa. Passar por cima sem parar também não avisa. Na tela não aparece nada, só o sinal visual de acessibilidade.
**A mixa cansa**: a partir do primeiro giro, dura 16 s na comum, 14 s na reforçada e 11 s na multiponto. Passou de 65%, range e entorta à vista; no fim quebra e sai do bolso. Com o ponto livre ela não cansa. É isto que segura a dificuldade, já que o jogo agora diz a hora de forçar.
**Habilidade** (0 a 1): abriu, soma `(0,014 + 0,006 × tranca) × (1 − habilidade)`; quebrou, `0,003 × (1 − habilidade)`.

**Sons aprovados pelo Victor (29/12):** `campo/som/arquivos/porta/`, com `porta.json`. O rangido da mixa entra em 65, 74, 82, 88, 93 e 97% do cansaço.

## Passo a passo
1. **`E_EstadoPorta`** (Trancada, Fechada, Encostada, Aberta, Quebrada), **`E_Tranca`** e a tabela **`DT_Tranca`** com as colunas acima.
2. **`S_PortaGuardada`**: Dia, Estado, Tentou, Golpes, QuebradaAte, Visto. No SaveGame, um *Map* de `IdPorta` (Name) para essa estrutura.
3. **`BP_Porta`**: malha da folha com pivô na dobradiça e um *Scene* `Macaneta`. Variáveis: IdPorta, Semente, Perfil, Lugar, Porteiro, Material, Tranca.
4. **Função `PegaEstado`**: quebrada e dentro do prazo, devolve Quebrada. Dia guardado igual ao de hoje, devolve o guardado. Senão, *Make Random Stream* com `Semente × 1013 + Dia × 7919`, sorteia **uma vez** e grava no Map. Nunca sortear em *Begin Play*: a porta recarrega com o bairro.
5. **Bolinha**: um componente no jogador, num *Timer* de 0,1 s, com *Sphere Overlap* de 2,8 m. Guarda só a porta mais no centro do olhar; *Line Trace* até a maçaneta para não ver através da parede. **`CriancaEmCasa` verdadeiro: não mostra e nenhuma função da porta responde.** Conferir de novo a cada ação.
6. **Opções** a 1 m, com `IA_Usar` (F, Y/triângulo). Primeiro só Abrir. Trancada: a maçaneta mexe, `Tentou = verdadeiro`, e aí entram Mixa (se houver no bolso) e Arrombar (só madeira; aço e portão não).
7. **`AC_Mixa`** no jogador: no *Tick*, só enquanto ativo, lê o eixo de girar (analógico direito ou mouse), soma no ângulo (máximo 150°/s) e calcula os dois sinais. `clique` vai para o volume e o agudo do som. `vibra` vai para *Play Dynamic Force Feedback* (*Start*, *Update*, *Stop* ao sair). O mundo não pausa. `IA_Usar` força; andar para trás larga.
8. **Acessibilidade**: sinal visual (a bolinha cresce com `vibra`) e modo automático (a coluna da tabela, sem girar). Quem joga no mouse, sem controle, precisa do sinal visual ligado de fábrica.
9. **Arrombar**: um golpe a cada 1,4 s. Cada um chama *Report Noise Event* com o raio da tabela (30% menor na chuva). Somou os golpes: troca pela malha quebrada e grava `QuebradaAte`.
10. **Quem ouve**: morador, cachorro e vizinho com *AI Perception* (audição). A reação é a de `invasao.js`: acorda, pergunta quem é, se tranca, liga. O 190 cai entre 12 e 90 s depois.

## Conferir ao montar
- Sair do bairro e voltar no mesmo dia: a porta está igual.
- Criança chega com o jogador na maçaneta: tudo para e a mixa não é gasta.
- Em 30 quadros por segundo dá para parar dentro de 1,8° (e 0,7° na multiponto)? Se não der, aumente **a largura**: é o único número que muda a dificuldade sem mexer no resto.
