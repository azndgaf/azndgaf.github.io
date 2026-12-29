# Tudo quebra, e quebra do seu jeito (Victor, 29/12, 4h04)
> "Tem que se aplicar a tudo. Tudo é destrutível: impacto do carro em objetos, poste cai, tem fios, sai faísca. A física de destruição do BeamNG. Triplo A mesmo, melhor que GTA 6."

**Uma lei só:** todo objeto tem massa, material, força para soltar e força para quebrar. Carro, tijolo, corpo e tiro usam a **mesma** conta: energia no ponto (`½ m v²`) contra o que a peça aguenta. Nada tem "animação de quebrar". O que não puder quebrar bem **não quebra ainda**: fica firme, sem versão feia.

## 1. O carro
`prontos/destruicao/`: o Tor Quintal foi desmontado em **17 mil pontos e 232 mil hastes** que esticam, dobram, amassam de vez e rompem (o princípio do BeamNG, com código nosso, `feixe.cpp`). A simulação roda fora do jogo e cada batida vira uma forma. **25 batidas de verdade**, não desenhadas. Ela substitui as nove de `carros/batido/` assim que você encaixar; mesmo formato, mais formas. Leia o `LEIA.md` de lá.
**Se um dia houver compilador:** o mesmo código roda ao vivo com uns 500 pontos por carro, e aí toda batida é única.

## 2. A rua, peça por peça
Choque de um carro de 1 tonelada. Fontes no fim; o que não tem fonte é estimativa da Direção **[E]**.

| Peça | Cede a | Como cede |
|---|---|---|
| Cone, saco de lixo, caixote, cadeira | qualquer toque | voa pela massa; caixote abre em ripas; saco rasga e **derrama** |
| Lixeira de poste | 10 km/h [E] | amassa em C, abraçadeira solta, tampa bate, papel voa |
| Placa de rua | 15 [E] | poste fino dobra na base e deita **por cima do capô**; a chapa bate no para-brisa |
| Orelhão | 25 [E] | bolha de fibra racha em lascas com fio branco; haste entorta; o fone balança no cabo |
| Banca de jornal | 20 amassa, 45 entra [E] | chapa afunda, porta cai, **centenas de folhas** no ar, a luz de dentro pisca |
| Ponto de ônibus | 30 [E] | vidro temperado vira chuva de cubinhos, cobertura inclina |
| Semáforo (coluna de aço) | 40 [E] | dobra na base, cai devagar; o foco pisca, depois apaga |
| **Poste de luz de aço** | **35, solta da base** | ensaios de poste que se solta usam justo a faixa de 31 a 72 km/h |
| **Poste de concreto com rede** | **racha a 40, cai a 65** [E] | ver seção 3 |
| Guia, muro, prédio | não cai | lasca de 2 a 6 cm no ponto, reboco solta, marca de tinta do carro |
| Porta de aço de loja | 20 [E] | barriga para dentro com os gomos abrindo; sai do trilho de um lado |
| Vitrine | 10 | `ORDENS.md`, parte E |
| Árvore de rua | não cai | casca arranca, chove folha molhada, galho fino cai |
| Hidrante, registro | 35 [E] | jato d'água, a rua alaga de verdade no ponto mais baixo |

## 3. O poste de concreto: a cena da demo
É o que toda rua de São Paulo tem e o GTA não.
1. **0 s:** o carro para nele (o poste ganha; o carro amassa com `poste_*`). Racha a 60 cm do chão, estilhaço de concreto, **vergalhão enferrujado aparece**.
2. **0,1 s:** o tranco sobe: transformador e luminária chicoteiam, a lâmpada pisca.
3. **0,4 a 2,5 s:** abaixo de 65 km/h fica **torto, pendurado nos fios**, e geme. Acima, tomba para o lado do carro, **freado pelos cabos**, que esticam e puxam o poste vizinho 5 a 10 graus.
4. **Fio arrebenta** no ponto mais fraco: chicote, estalo e o **clarão medido da seção 7**. Não é um piscar branco: dura segundos, muda de cor e ilumina a rua inteira.
5. **A luz do quarteirão cai em sequência**, loja por loja, poste por poste. Sobra farol, celular e a nuvem. **Esse é o momento.** Luz de emergência acende em duas lojas 1,5 s depois.
6. Fio no chão: estala de tempos em tempos sobre a poça. Quem chega perto leva choque; os pedestres recuam e filmam. **Criança nunca entra na área.**
7. Fica assim. Volta outro dia com fita zebrada e cone.
**Fios:** cabo de verdade (*Cable Component*) com 8 a 12 partes, peso e vento, preso em poste e fachada; rompe acima de uma tensão. Rede de cima, telefonia embaixo, embolada.

## 4. Faísca, pó, som
- **Faísca só de aço contra coisa dura**, na direção do arrasto, dourada, 0,3 a 0,8 s, quica, apaga na água. Plástico **não** faz faísca. Fio elétrico faz azul.
- **Pó tem a cor do material** e esconde a troca do inteiro pelo quebrado: é o truque que os bons jogos usam. Na chuva o pó cai em 1 s e vira lama.
- **Som em três camadas**, nunca um por pedaço: a pancada, três a cinco toques dos pedaços grandes, uma chuva fina dos miúdos (`arquivos/material/`).
- **A borda conta a história:** tijolo aparece debaixo do reboco, espuma no banco, fibra na madeira, vergalhão no concreto. Cada um por dentro é diferente do lado de fora.

## 5. Como cabe na 2060
- **Quebrado antes, montado depois:** pedaços prontos em *Geometry Collection*, unidos em grupos; só o grupo tocado acorda. Até 50 pedaços em coisa que quebra toda hora, até 200 em coisa grande, vidro 30 a 60.
- **No máximo 200 corpos acordados.** Passou, dormem os mais longe e os menores. Miúdo é Niagara na placa, com colisão pelo mapa de profundidade.
- Menos de 10 kg some, **sem ser visto**, depois de 60 s e fora da tela. Grande **fica**. O cenário lembra do que você fez.
- Alvo: até 4 ms de física no pico, zero depois de 3 s. Além de 30 m, só os pedaços grandes; além de 100, um corpo só.

## 6. Pronto quando
Uma folha de 8 quadros seguidos da mesma batida no poste, e outra da banca, tiradas **jogando**. O Victor bate em dez coisas diferentes e nenhuma parece feita de borracha, isopor ou nada.

## 7. Medido quadro a quadro na madrugada de 29/12
### O clarão do fio (filmagem real de vento forte à noite, 24 quadros em 6 s)
Cor média do **chão** da cena, de 0 a 255:

| Tempo | Chão (R, G, B) | O que se vê |
|---|---|---|
| 0,0 s | 94, 92, 140 | estoura **azul-violeta**, sombra dura de tudo |
| 0,25 | 117, 90, 106 | rosa |
| 0,5 | 111, 50, 44 | **vermelho** no quarteirão inteiro |
| 0,75 a 1,5 | 80, 76, 70 | volta a azul, passa por amarelado, treme |
| 1,5 a 3,5 | 62 a 95, puxando a azul | **a bola anda pelo fio**; segundo arco menor ao lado |
| 3,75 a 4,5 | 60, 110, 95 | **verde-água**, o mais forte de todos: é o cobre queimando |
| 4,75 | 16, 9, 2 | **corta em menos de 0,25 s. Breu.** |
| 5 a 6 | 50, 36, 18 | chuva de faísca **laranja** caindo devagar, só ela ilumina |

**Na Unreal:** uma luz pontual que **caminha** pelo cabo (1 a 2 m/s), com curva de cor dessas linhas, intensidade tremendo 25% a 12 vezes por segundo, **sombra ligada**, e a névoa pegando a cor. Céu e nuvem baixa ficam quase tão claros quanto o chão. Bola branca estourada no centro, cor só em volta. Depois do corte, 150 a 300 faíscas com gravidade, vida de 1,5 s, quicando. **No jogo dura 3 s, não 5.** Aviso de luz piscando na abertura e opção de reduzir no menu.
O apagão acontece **no corte**, não no começo: a rua passa de verde-água para breu. É aí que o jogador larga o controle.

### Poste derrubado de verdade (reportagem, mesmo dia)
O poste **quase nunca chega ao chão**: fica deitado no ar, pendurado nos fios, a 1 ou 2 m. O toco fica de pé, com a quebra em lasca. Cruzeta e transformador pendem de cabeça para baixo. Os vizinhos inclinam na mesma direção.

### GTA 6, batidas em 4K (15 quadros por segundo de cena)
- **Farol quebrado ainda acende torto:** o facho lava a grama e a guia de lado. É metade da beleza da batida à noite. **Cada farol é uma luz própria presa no próprio farol.**
- **Capô sai inteiro voando** e cai 4 m adiante, girando. Para-choque fica onde bateu.
- **O chão guarda tudo:** dezenas de cacos escuros espalhados num raio de 6 m, marca de pneu, e ninguém some.
- Faísca laranja às centenas **só enquanto o metal raspa**.
- Fumaça clara do motor sobe por muito tempo; o para-brisa trinca antes de sair.
- Asfalto à noite **cintila grão por grão** com a luz de trás. O nosso é liso demais: suba o relevo fino.
- A câmera de batida: corta para o alto ou para o lado, 40% da velocidade, borda escura, **1,5 a 3 s**, e devolve o controle. Só em batida acima de 60 km/h, e dá para desligar.
- **Onde ganhamos dele:** a placa grande nem mexeu com um carro a mais de 100. Poste, fio e luz são cenário. Aqui caem.

### BeamNG em 4K
- A roda da batida **entorta e trava**; o carro segue puxando para aquele lado. É o que mais diz "bateu".
- O para-lama abre como asa e o para-choque **arrasta por um lado só** antes de soltar.
- Depois de parar, ainda **balança uma vez** na suspensão, vaza vapor e pinga. O silêncio de dois segundos vale tanto quanto a pancada.

**Ordem:** carro → lixeira, placa e cone → vitrine → banca → poste e apagão → o resto.

**Fontes (li resumos e trechos):** documentação de física do BeamNG (nós, hastes, força que deforma e que rompe); ensaios de poste de luz do Texas Transportation Institute e da National Academies 27869 (22 a 45 milhas por hora); GMTK, *How Games Do Destruction* (Control troca o inteiro pelo quebrado atrás de partícula; The Finals calcula esforço por andar); StraySpark, limites de peças e corpos no Chaos.
