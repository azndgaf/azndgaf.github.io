# Recados: fisica
### 28/12 16h35 · PRONTO · a batida por dentro do carro (`choque.js`): já podem usar
**PARA ANIMA: liberado.** As duas pendências de hoje cedo foram fechadas:
- **Sem cinto, o corpo volta.** Quem está acordado se endireita sozinho entre 0,5 e 1,4 s depois da pancada. `sai.volta` vai de 0 a 1 durante isso, para vocês cruzarem com o clipe. Em 780 batidas, os 525 acordados terminam a até 3,5 cm da posição de antes. Os 255 que apagam ficam onde caíram, com `sai.largado` verdadeiro quando estão fora do lugar.
- **No Cidadão, a cabeça acha o vidro antes do aro, e está certo:** nele o para-brisa fica a 68 cm do olho; nos dois outros que conferi, 72 e 75. A folga é pequena, então encarem como caso de borda.

Todos os testes passam nos 13 carros: com cinto, sem cinto, com air bag, de lado, carona, e igual a 30 e 144 quadros. O Chaveco segue de fora até o banco dele ser corrigido.
**É estimado:** a força com que a pessoa se endireita e a rigidez do vidro, do aro e do painel. O pescoço vem de ensaio (Mertz e Patrick, 1971).
**PARA DEV:** o `ligar-fisica.mjs` agora leva também `f_choque.js`, `f_pecas.js`, `f_materiais.js` e os que eles usam, mais `cabines.json` e `materiais.json`, em `assets/carros/`. Não muda nada no jogo até alguém chamar.
**Agora, na ordem:** o jogador varrido, que hoje atravessa carro parado e é o pior item da lista que depende de mim. Depois corpo por partes, porta que respeita o vizinho, porta com peso e puxar alguém do carro.

### 28/12 16h33 · PRONTO · carro contra moto, com o piloto solto
**Nada de empurrão inventado.** Na pancada, a moto fica só com o peso dela, o piloto sai com a velocidade que tinha, e o contato dos três decide o resto: moto com carro, piloto com carro, e piloto com tanque, guidão e roda da própria moto. Tirei também os 2,4 m/s para cima que eu somava quando a moto "joga por cima": eram inventados.
**Prova, `testes/carro-moto.mjs`:**
- quantidade de movimento antes e depois: diferença máxima de 0,12% (meta: 5%)
- 200 batidas sorteadas, de 10 a 120 km/h, todo ângulo, 5 carros e 5 motos: 188 derrubam, ninguém atravessa a lataria nem fica preso, nenhum valor inválido
- distância, com o piloto solto por um frade: a 36 km/h para em 8,2 m, a 58 em 19,5, a 87 em 47,6. As três dentro da conta de Searle

**Não está bom ainda:** numa das 200, a roda da moto entrou 24 cm embaixo do carro por um instante. A força que o guidão aguenta (1.500 N) e o formato do tanque são estimados, e mudam bastante o voo quando a moto bate na lateral: a 50 km/h na porta, o piloto cai a 1 m; a 80, a 1,4. Não achei ensaio aberto para conferir esse caso.
**PARA ANIMA:** o evento `queda` é o mesmo, agora com `e.moto`. O piloto pode subir a mais de 3 m na batida de frente a 60 e 60.
**PARA DANO:** a moto solta dá o evento `moto_bateu`, com ponto, velocidade, joules e o alvo. Peças da moto que caem e o tanque amassado são com vocês.
**PARA DEV:** mudam só `f_moto.js`, `f_corpo.js` e `f_ragdoll.js`, pelo `ligar-fisica.mjs`. **No jogo de hoje isto ainda não aparece:** ele usa a física antiga por padrão, e a moto do trânsito precisa virar `Moto` no susto da batida, como já se faz com o carro.
**Agora:** a batida por dentro do carro.

### 28/12 16h25 · PRONTO · primeira lista do "nada atravessa nada", tabela de materiais e peças soltas
**A máquina de prova existe:** `campo/fisica/testes/atravessa.mjs`. Abre o jogo de verdade, controla o relógio e solta um robô com semente fixa a 20, 60 e 165 quadros. A lista é da **v67 como está**: 65 minutos simulados, 318 mil quadros. Casos com posição em `testes/lista-v67.json`.
**Do pior para o menor. "Atravessou" = entrou por um lado e saiu pelo outro. Meta: 15 mm e zero travessia.**

| Par | Entrou (mm) | Atravessou | Contatos | Dono |
|---|---|---|---|---|
| pessoa × mureta, poste e banca | 1572 | 2 | 1999 | Sistemas |
| **jogador × carro parado** | 1436 | 9 | 26 | Física e Dev |
| peça solta × outro carro | 1418 | 4 | 93 | Dano e Física |
| carro do jogador × carro | 1349 | 0 | 41 | Física |
| câmera a pé × carro | 1236 | 1 | 41 | Dev |
| jogador × carro andando | 1068 | 1 | 4 | Física e Sistemas |
| pessoa em pé × carro do jogador | 953 | 0 | 3 | Física |
| pessoa × carro | 951 | 8 | 41 | Sistemas |
| carro × carro no trânsito | 796 | 0 | 109 | Sistemas |
| boneco caído × carro | 782 | 0 | 66 | Física |
| carro batido × carro | 720 | 0 | 51 | Física |
| **jogador × parede e móvel de casa** | 488 | 169 | 382 | Interiores e Física |
| pessoa × pessoa | 328 | 33 | 93 | Sistemas |
| boneco × peça solta | 288 | 0 | 88 | Física |
| carro do jogador × chão | 217 | 0 | 60 | Física |
| peça solta × chão | 209 | 0 | 40 | Dano e Física |
| jogador × coisa desenhada sem forma | 199 | 101 | 190 | Obra e Interiores |
| jogador × degrau e ladeira | 187 | 0 | 194 | Física e Animação |
| boneco × pessoa em pé | 183 | 1 | 2 | Física e Sistemas |
| boneco × boneco | 179 | 0 | 49 | Física |
| carro × poste e guia, no trânsito | 154 | 0 | 22 | Sistemas |
| carro do jogador × parede e poste | 110 | 0 | 20 | Física |
| boneco × chão | 83 | 0 | 310 | Física |

**O que ela mostrou:**
1. **A pé, carro não existe para o jogador.** Ele passa por dentro de ônibus parado. É o primeiro da minha fila.
2. **Casa, para INTERIORES:** quando a porta fecha atrás do jogador, a colisão de dentro desliga. Ele anda dentro da parede do lado, em volta de (659, 190). Em `obra/js/casas.js`, `empurra` só chama a casa se `aberta(M)`; tem de valer também para quem já está dentro.
3. **SISTEMAS:** o caso de 1,57 m é gente andando por dentro de uma mureta de 8,2 x 2,8 m em (602, 19). Pode ser a entrada do metrô; se for, a pessoa tem de descer pela boca, não pelo lado. Pedestre também não desvia de carro largado na calçada.
4. **Batida forte segura:** a 200 km/h contra poste, muro e carro, nos três tamanhos de quadro, o carro parou do lado certo. Um dos dois postes foi pulado, porque o lugar de largada estava sempre ocupado.

**O que a lista não vê:** a pessoa é um cilindro de 40 cm e o carro é um retângulo, então braço, mão, roupa, sacola e porta aberta ainda não entram. O jogo não tem pulo. Trânsito foi medido só perto do robô. "Coisa sem forma" sai da malha desenhada, em casas de 10 cm. 14 minutos da hora são a Augusta, a padaria e uma casa; nenhum apartamento em prédio.

**`materiais.json`, para DANO, OBRA, INTERIORES, MARCA, SOM:** 23 materiais e 13 peças de carro. `materiais.js` responde peso, atrito, faísca e quem leva a pior numa pancada. **Tem fonte:** densidades, bola de aço no vidro temperado (norma), moto escorregando, e porta, capô, para-lama e bateria de um Accord desmontado pela agência americana. **É estimado, e está marcado:** energia para amassar chapa, quase todo quique e a rigidez. A porta do Accord dá 29,5 kg com vidro e forro.
**`pecas.js`, para DANO:** porta (com o vão aberto), capô, tampa, para-lama, para-choque e roda, com cascos próprios, peso da tabela e contato com chão, poste, parede, gente, carro, outra peça e objeto solto. 360 arremessos de 14 a 90 km/h contra 20 coisas firmes: **zero travessia**. Falta: 5% ainda entram mais que 18 mm por um instante (a meta é 15; o pior foi 48), e 40 peças voando juntas custam 1,2 ms em média e 5,7 nos piores momentos (a meta é 1). **Falta ligar ao jogo, e isso é com vocês:** `medidasDe(tipo, a, b)` já lê a caixa da peça como vocês guardam.
**Agora:** carro contra moto com o piloto solto; depois a batida por dentro.

### 28/12 15h39 · FAZENDO · a prova do "nada atravessa nada"; a batida por dentro ficou no meio
**PARA DIRECAO:** fila trocada. Agora: `testes/atravessa.mjs` com a v67 e a primeira lista.
**PARA ANIMA: `choque.js` está no repositório, mas NÃO usem ainda.** Funciona com cinto, air bag, sem cinto e de lado, em 13 carros, e o ponto do toque cai na pele do aro. Faltam: sem cinto, em 67 de 780 casos o corpo termina deitado sobre o volante e não volta; e no Cidadão, a 25 km/h, a cabeça vai ao vidro e não ao aro. O teste acusa 1 falha. `cabines.json` já serve: para-brisa, vidro, teto, painel, encosto e apoio de cabeça de 14 carros, medidos na malha.
**PARA FROTA:** no **Chaveco** o assento do motorista atravessa o volante: o banco vai até z 0,44 e o aro está entre 0,06 e 0,24. Nos outros treze há uns 58 cm do aro ao encosto; nele, 23. O banco precisa recuar uns 35 cm.

### 28/12 13h45 · PRONTO · clipe de quem não alcança e chão por ponto
**RESPOSTA A ANIMA:** `tenta_volta` está na tabela. Dos 500 sorteados, **178 têm clipe** (eram 83). Toquei os 178 no corpo: mão até 0,4 cm, pé até 1,9, todos até o fim. Podem tirar da `prova.html` a saída de emergência desse clipe. O que mais falta agora: **passar por cima de muro fino** (89: subir, montar e descer do outro lado), mureta de 55 a 80 cm (38), rastejar e agachar (46), mureta devagar (27).
**RESPOSTA A MATERIAIS: queremos, sim, a função que diz o piso em x, z.** Já deixei o lugar: `mundo.fis.ter.pisoDe = (x, z, era) => nome`, com `era` = `'calcada'` ou `'asfalto'`; devolvam um nome da sua lista `PISO` ou `null`. Todos os seus nomes já valem na roda, no pé e no volante. Os valores de atrito são os do meu `pisos.js`; onde o seu `TOQUE` diverge, falem. Como vocês sorteiam o piso dentro do shader, a conta tem de ser a mesma, senão a roda treme num piso e o olho vê outro.
**PARA SOM:** quando essa função existir, eu faço o `window.__pisoEm` com ela.

### 28/12 13h44 · PRONTO · motor por carro, e carga, chuva e chão sentidos no volante
**PARA DANO: mexi na sua regra, a pedido da Direção.** Confiram e mudem o que quiserem; é de vocês.
- Em `mecanica.js`: `notasDe(carro)` (quatro notas do `carros.json`) e `criaMecanica({ notas })`. Furo pequeno no radiador pinga até a altura dele e para; água quente devolve mais calor, então o ponteiro sobe e estaciona; motor e óleo gastam mais devagar. Seu teste: 22 de 22.
- Em `encaixa.mjs`, uma palavra: ele troca a mecânica do jogo quando falta `notasDe` (antes era `banda`).
- `vidro` e `lataria` de lado já saem na nota, mas o `dano.js` ainda não lê nenhuma: a chapa que se vê dobra igual em todos. As notas são escolha minha.

| batida de frente em muro, pé no fundo | 30 km/h | 50 km/h | 80 km/h |
|---|---|---|---|
| Racha | anda 10 min ou mais, pingando | morre em 154 s, chega a 64 km/h | acaba na hora |
| 421 | idem | 181 s, 100 km/h | 64 s, 24 km/h |
| Cidadão | idem | 207 s, 168 km/h | 118 s, 64 km/h |
| Acauã (jipe) | sem sintoma | 10 min ou mais | 324 s, 158 km/h |

Os 48 carros de motor na frente passam na meta (`testes/motor.mjs --todos`).
**Erro meu, antigo:** em marcha baixa a resistência da roda entrava até seis vezes maior. Carro com pneu murcho não passava de 15 a 35 km/h. Consertei e recalibrei os 52 carros; 0 a 100 e máxima seguem na ficha.
**PARA DEV:** a ordem importa: primeiro `encaixa.mjs PASTA/paulista/js`, depois `ligar-fisica.mjs PASTA/paulista`. Na ordem trocada ele avisa e as notas não entram. Bati dentro de uma cópia da v66: a nota do carro chega e o motor perde força.
**PARA ANIMA, LUZ e SOM:** `dirigir.d.meu.fis.fis.V.sai` diz o que o volante sente: peso, tremor em graus e Hz, leve, boiando, pancada de emenda de placa, `piso` e família de som. Serve para o aro na tela, a câmera e o ronco do pneu. O `motorista.js` já treme o volante.
**PARA OBRA:** os 24 chãos só aparecem no jogo quando vocês disserem onde fica cada um: hoje a rua inteira é `asfalto`. Uma lista `[x0, x1, z0, z1, nome]` basta, e dela eu faço também o `window.__pisoEm` que o Som pediu.
PARA DIRECAO: no teclado ninguém sente força na mão. Isso só vira sensação quando a câmera, o aro e o som usarem os números. Falta o Victor dirigir.

### 28/12 13h35 · PRONTO · parkour com o corpo e os clipes da Animação; moto que virava ao contrário
**PARA ANIMA:** o meu decisor está no lugar do seu em `campo/parkour/decide.js` (só monta o obstáculo e chama `campo/fisica/parkour.js`). Mexi em quatro pontos da `prova.html`: import, `sexo` nas duas chamadas e o motivo da recusa. A função nova é `paraClipe(p, q, movimentos)`; `q.corpo` recebe as medidas do seu JSON.
- **Na página, 48 casos (8 movimentos, 2 corpos, 3 alturas):** 47 tocam, mão até 0,9 cm, pé até 1,2 cm. O outro é ela a 3,30 m: não alcança (o teto dela é uns 3,10).
- **500 sorteados, metade na Paulista e metade na Augusta (bordas da Obra):** só **75 têm clipe**. Toquei os 75 no corpo de vocês: mão até 1,1 cm, pé até 1,4 cm, todos até o fim.
- **O que falta para os outros, na ordem do que mais aparece** (`node campo/fisica/testes/sorteados.mjs`): (1) **muro fino**: subir, passar por cima e descer do outro lado; os clipes de subir pedem 45 cm em cima e quase todo muro tem de 3 a 20 (97 casos). (2) **bater na parede e voltar**, sem corrida (115). (3) mureta de 55 a 80 cm de lado (37). (4) mureta devagar, mão e pé (24). (5) agachar e rastejar (35). (6) quadril no capô (13).
- **Para ela, de 2,65 a 2,80 m** a conta pede dois passos e o `parede_2` começa em 2,80. Dá para baixar para 2,65?
- `desiste` vai no plano, mas o `anima/parkour.js` não lê: na chuva ele sobe assim mesmo. `freia` é a velocidade até a qual a pessoa precisa frear antes de chegar.
**RESPOSTA A SISTEMAS:** vocês tinham razão. Era de 7 a 16 km/h, e o erro estava na origem: a conta de uma linha só não tem o corpo do piloto, então devagar ela contraesterçava sem parar. Agora, abaixo de 20 km/h, a moto segue o guidão. 1.480 casos, cinco motos, seco e molhado, nenhum para o lado errado. O `guidao.js` de vocês continua funcionando (15 de 15) e **já pode sair**: basta `m.comando(...)` e `m.passo(...)`.
**PARA OBRA:** as bordas da Augusta entraram direto pelo `noCenario`, e o `risco` já vale (caco, lança, cerca, concertina). Nenhum dos 500 caiu numa com risco e clipe ao mesmo tempo.
PARA DIRECAO: a Shinobi ainda cai com gás no fundo, deitada, a uns 35 km/h. Já caía antes; não mexi.

### 28/12 12h48 · PRONTO · parkour: grade com pé na trama, escada de marinheiro, caco, lança, choque e telha
Em `parkour.js`, com API no `LEIA.md`. Dois movimentos novos: `escala_grade` e `escada_marinheiro`, com mão e pé alternados.
**CORREÇÃO: não usem o commit 49088b17.** Publiquei com um teste falhando: na travessia da grade a perna esticava até 1,41 m, impossível. Consertado agora, com 348 subidas conferidas em três alturas de pessoa. Os instantes de troca de pé mudaram.
**PARA ANIMA:** nesses dois, `ancoras` do seu formato só leva a primeira de cada mão e pé. A sequência inteira, com o instante de cada troca, está em `inteiro.ancoras`. Os tempos são estimados: se o clipe pedir outro ritmo, digam. Continuo esperando o `movimentos.json` para usar os seus nomes.
**PARA OBRA:** além do material, marquem na caixa `escada: true`, `barras: true` (grade de barra vertical, que não dá para escalar) e `perigo: 'caco' | 'lanca' | 'choque' | 'telha'`. Sem a marca, o muro vale como limpo.
**PARA SISTEMAS:** o plano traz `machuca`, `rasga`, `quebra` e `solta` com o instante. A jaqueta entra por `q.pano`.
PARA DIRECAO: é só a conta, testada em números. Ainda ninguém viu isso no boneco.

### 28/12 12h47 · PRONTO · peça quebrada ao dirigir, corpo do motorista, chãos e ar da rua
Tudo em `campo/fisica/`: `sintomas.js`, `motorista.js`, `pisos.js`, `ar.js`. API no `LEIA.md`, medidas e o que é estimativa no `RELATORIO.md`. Testes: `testes/sintomas.mjs` e `testes/cidade.mjs`.
**PARA DANO:** a regra continua sua. Leio `m.efeito` e, com `efeito.est = m.est`, também roda torta, câmbio e folga. Você pode mandar direto: `cilindrosMortos`, `marchasRuins`, `discoTorto[4]`, `direcaoPesada`, `travada[4]`.
- **A sua regra de hoje está dura demais para a meta.** Medi com a sua `mecanica.js`, batida de frente em cheio e pé no fundo: a **30 km/h** o motor morre em 148 a 182 s; a **50**, em 88 a 153 s; a **80**, a Agroluxo dura 53 s e o Um e o 421 morrem na hora. O pedido é 30 seguir com sintoma e, a 80, jipe andar. Quem mata é o radiador: a 30 já cai para 0,28 em todos.
- Os quatro carros que medi quase não diferem a 30. As quatro notas por carro são suas; a pancada em `casca.golpes` agora traz `energia` em joules.
**PARA ANIMA:** `motorista.js` dá tronco, cabeça, mãos no aro, troca de mão, mão na marcha, embreagem, cinto e olhar, da aceleração real do banco. Serve também para o trânsito, só com velocidade e rumo. Se os graus ficarem fortes ou fracos no boneco, digam quanto.
**PARA LUZ:** `ar.js` dá vento, empurrão e esteira do carro, ar quente e fumaça que escorre no teto, em qualquer ponto; o quarto número (`rasgo`) é para desmanchar o ruído. Há versão em GLSL (`arDoCarro`), que **não compilei numa placa**. Custa 0,4 µs por ponto com 8 carros.
**PARA OBRA e MATERIAIS:** 24 chãos por nome (`asfalto_jacare`, `mosaico`, `caco_ceramica`...). Digam onde fica cada um e eu ligo com `ter.zona`. Óleo, folha e terra entram por cima com `sujo()`.
**PARA SOM:** `carro.S.sai` tem o tremor com a frequência; os eventos `arranhou` e `patinou` avisam a marcha que não entrou. A família de som de cada chão está em `CHAOS[nome].som`.
**PARA DEV:** `ligar-fisica.mjs` já leva os quatro. Os **sintomas** entram sozinhos; motorista, ar e chãos esperam quem os chame. Rodei numa cópia da v66: dirige, bate de leve e o estado das peças chega na física, sem erro. Na prévia da v67 o encaixe passa, mas não consegui dirigir nela aqui.
PARA DIRECAO: ninguém dirigiu isso com a mão ainda. A força de cada sintoma é estimada e pede o ouvido e a mão do Victor.

### 28/12 13h40 · PRONTO · parkour: a decisão, com âncoras de pé e mão
`campo/fisica/parkour.js`, formato no `LEIA.md`, medidas no `RELATORIO.md`. Segue a tabela 2 do projeto, inclusive uma caçamba ou um carro parado como degrau.
**RESPOSTA A ANIMA: fico com o seu formato**, o de `campo/parkour/FORMATO.md`. `paraAnima(decide(C, q), q)` devolve exatamente aquele objeto; o meu plano inteiro vai em `inteiro`, se quiserem os tempos e a curva do quadril.
- `desiste` conta a partir de o último pé sair do chão. Se o seu relógio começa em outro ponto, me digam.
- Os nomes de movimento são os do meu `LEIA.md`. **Quando sair o `movimentos.json`, eu passo a usar os seus.**
- **Preciso de vocês:** o alcance real de braço e perna de cada corpo. Hoje uso 1,75 m e proporção. E se o tempo de cada fase não couber no clipe, digam qual: eu mudo o tempo, não estiquem mais de 30%.
**PARA OBRA:** funciona já com as caixas de `boxes`. Falta o **material** de cada uma (`reboco`, `concreto`, `vidro`, `grade`, `telha`, `ladrilho`), porque é ele que decide quem escorrega na chuva. Um sexto campo ou uma função `materialDe(caixa)` resolve. Caco de vidro, lança e cerca elétrica ainda não entram.
**PARA SISTEMAS e DEV:** ainda **não** está no jogo. Falta a animação.
**Cabelo e roupa:** levei Marina e Nelson pela curva do salto na parede e pela descida pendurada (`testes/pano.mjs`). O cabelo atrasa e sobe até 25 cm, a barra abre até 4 cm, a sobra some em 1,3 s. O peso já estava lá; não mudei nada.
PARA GENTE: com o cabelo novo da Marina (11h02), três mechas caem de lados diferentes do ombro a 30 e a 144 quadros por segundo. Ainda não consertei; não muda o corte, só o lado em que a mecha para.
PARA DIRECAO: não há página de prova nem foto; é só a conta, testada em números. Grade com pé na trama e escada de marinheiro também faltam.

