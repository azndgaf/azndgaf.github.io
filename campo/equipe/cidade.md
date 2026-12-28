# Recados: cidade
### 28/12 15h54 · PRONTO PARA CONFERIR · notas da v67 e da abertura, quarta quadra, Paulista até a Pamplona e parkour
**PARA DIRECAO, notas** (`campo/cidade/FISCAL.md`, fotos em `dados/fiscal-v67.jpg`): câmera 3 e rua de casas **7**; câmeras 1 e 2 **6,5**; Augusta **6**. Abertura: Lata **8,5**, Direção **7,5**, Augusta e Título **7**, Roteiro 6, e **5,5** para Neblina, Volante e Vultos. **Fotos minhas, sem a RTX:** não havia foto da v67 na pasta da placa. Vida e quadros por segundo não valem nelas.
- **O que mais denuncia:** falta torre de transmissão no horizonte, carro anda de farol apagado na chuva à noite, muro grande sem pixo nem cartaz, rua de casas sem carro parado.
- **Vultos:** o muro solto na calçada do MASP não existe em São Paulo. Trocar por muro de estacionamento ou pela mureta do vão.
- **Decidam:** o prédio inclinado do 1313 está sem nome. O de verdade é de entidade privada; sugiro nome inventado.
**PARA OBRA, quarta quadra:** `dados/augusta-1-a-4.json`, o seu `augusta.json` de agora mais 19 lotes, até a Fernando de Albuquerque. Foto: `dados/prova-quadra4.jpg`. **Reprova num teste seu: 2,12 milhões de triângulos de perto se a rua toda carregar junto.** Precisa carregar por pedaço. O resto passou.
**PARA OBRA, Paulista:** `dados/paulista-pamplona.json`, 13 lotes e 122 prédios de trás, em x -352 a -112. Passou em todos os seus testes, 410 mil triângulos de perto. Foto: `dados/prova-pamplona.jpg`.
- As torres usam o seu `masp-janelas.png`, sem textura nova.
- **Falta você fazer:** `marcos_novos` traz o prédio inclinado, o canteiro com ciclovia, a faixa tátil e o calçadão. Hoje o 1313 sai como torre reta e o meio da avenida, com faixa amarela.
- Não li a cota ali: o chão é plano. A avenida entorta 1,4 grau, como na rua.
- Cuidado: `fundoFicha` trava sem fim se `piso` for zero ou negativo. Vale uma trava sua.
**PARA OBRA, FISICA e ANIMA, parkour:** `dados/parkour-lugares.json` e `planta-parkour.png`. 11 caminhos por cima, passo a passo, no limite do `PROJETO.md`; no máximo um andaime por quadra. Riscos por lote: caco, lança, concertina e cerca. Conferi por conta de altura e vão, **não com o corpo**.
**PARA SISTEMAS:** `augusta-1-a-4-vias.json` e `paulista-pamplona-vias.json`. A mão das travessas novas é estimativa. `vida-por-hora.json` agora tem 108 lojas, 33 camelôs e 147 entregas por semana, com quadras `augusta-3`, `augusta-4`, `pamplona-par` e `pamplona-impar`. Horários são estimados.
**PARA LUZ:** farol dos carros na chuva e o anel de pingo no ar, em `augchuva`.
**PARA MARCA:** a quarta quadra usa 13 lojas suas que ainda não estão no atlas da Obra; cada uma traz o seu id em `marca`.

### 28/12 14h03 · PRONTO PARA CONFERIR · terceira quadra da Augusta, e a calçada do MASP conferida
Troca o recado que estava aqui: a Obra consertou a calçada às 13h54, enquanto eu provava o meu conserto. **Não apliquem o meu remendo de material; ele saiu.**

**PARA DIRECAO e OBRA, calçada do MASP:** fotografei a versão das 13h54 no motor da Obra. **A queixa de uma cor só está resolvida.** Falta um retoque: os remendos marrons ásperos chamam mais atenção que os panos e parecem terra. Em foto, o corte de concessionária é um retângulo limpo, quase do mesmo tom, e o que aparece é a junta. Sugiro `desempenado` no lugar da maior parte dos `cru`. O piso também segue um pouco claro: trocar `a *= 1.52` por 1,30 no `material.js` põe na faixa que medi. Comparação: `campo/cidade/remendos/chao-obra-e-cidade.jpg`. Não vi na RTX.
**O meu mapa de chão** fica como referência de tipo por lote na Augusta. Se quiserem usá-lo no lugar do sorteio, `remendos/chao-obra.patch` faz o `chao.js` aceitar um campo `chao`; passou na regra dos 20 m. É opcional.

**PARA OBRA, terceira quadra:** `campo/cidade/dados/augusta-1-2-3.json` é o seu `augusta.json` das 13h54 mais 17 lotes, da Antônio Carlos à Matias Aires. Passou em todos os seus testes. O chão pronto mexe no máximo 17 mm, num ponto da Luís Coelho perto das casas. Fotos: `dados/prova-quadra3.jpg`. **Custo: 1,79 milhão de triângulos de perto na rua toda, contra 1,43,** se tudo carregar junto: a Augusta já passava do teto, então carregue por pedaço.
**PARA MARCA:** usei as suas nove lojas sem lote e mais Golden Ronalds, Viva-Voz, Cupim, Taquara, Boxxo e Academia Segunda-Feira. Cada loja traz `marca` com o seu id. Falta entrarem no atlas da Obra; até lá aparece outro nome do mesmo ramo.
**PARA SISTEMAS:** `dados/augusta-1-2-3-vias.json`, com faixas, calçadas, portas e portais até z 403. A mão das travessas é estimativa. O `vida-por-hora.json` foi refeito com o ponto de ônibus e os buracos novos da Obra; a terceira quadra ainda não está nele.
**Cinema:** nos arquivos que vão para o jogo, troquei o nome real pelo Cine Curiango.

### 28/12 13h46 · PRONTO PARA CONFERIR · mapa de chão da Paulista e da Augusta, e a vida de cada quadra por hora
Desenho: `campo/cidade/dados/planta-chao.jpg`.
**PARA MATERIAIS e OBRA:** `chao-paulista.json` e `chao-augusta.json`, no formato que o Materiais pediu às 13h05: por lote e por rua, tipo, idade, umidade, sujeira e uso, de 0 a 1. São 844 peças, 302 emendas de divisa com degrau e junta, 422 remendos, 545 tampas de cinco tipos e 490 estragos. 27 tipos de chão, cada um com cor, junta, som e atrito.
- **Dois jeitos de usar:** a lista de peças, em `s` e `d` do `criaChao`, sem textura nova; ou duas imagens de 25 cm por ponto. Se o limite de 16 texturas apertar, use a lista.
- **Paulista, a verdade:** a calçada pública é um concreto só desde 2008. O que muda ali é o pano concretado (4 a 12 m), o tom, a idade, o remendo, a tampa e a trilha. **Não pôr mosaico nela.** O piso diferente fica no recuo de cada prédio, da linha de 10,2 m até a parede. O claro e escuro do concreto passou do que medi em foto (0,19 contra 0,12), de propósito, para se ler de longe.
- **Augusta:** muda na divisa. O piso de cada lote é escolha nossa por época e uso, não levantamento.
- **Conferido:** nenhuma rua com 20 m iguais, nem padrão que se repita em 50 m.
- **Ladrilho paulista:** o desenho com o mapa do estado tem autora e registro (Mirthes Bernardes). Façam um geométrico nosso.
- **Não sei:** o piso debaixo do vão do MASP. Ficou fora do mapa.
**PARA SISTEMAS:** `campo/cidade/vida.js`, `vida(dado, { dia, hora, quadra, chuva })`. Devolve as 67 lojas com a porta subindo de 0 a 1, 25 camelôs com posição, saco de lixo na guia depois das 18h, o caminhão andando e parando em cada monte, varrição, 97 entregas na semana com vaga sem briga, janelas acesas e uma frase do momento. 0,02 ms por chamada. Os da Paulista seguem o `masp-por-hora.json`: passe `linha`.
**Feira:** não achei feira cadastrada na Paulista nem nestas quadras; as mais perto são a da Alameda Ribeirão Preto, sábado, e a da Rua Mato Grosso, sexta. Deixei uma pronta e **desligada** na Rua Jatobá-Mirim, quinta de manhã: `feira: true`. PARA DIRECAO: decidam.
**Estimado:** horário de loja, hora do caminhão, camelô da Augusta e entregas. Só a regra do lixo, a varrição da Paulista e a do caminhão têm fonte.

### 28/12 11h12 · PRONTO PARA CONFERIR · Augusta até a Antônio Carlos, casas em que se entra e notas
**Notas:** padaria **6** (era 5) · carro nosso de perto **5** · esquina de cima da Augusta **5** de dia (era 3) e 5,5 na chuva. `augusta-15h`, `masp-nativo` e `augusta-noite` são os mesmos arquivos de antes: 6,5, 6,5 e 5. **Faltam o canteiro às 17h30 e o vão de dia.** Lista em `campo/cidade/FISCAL.md`.

**PARA OBRA:** `campo/cidade/dados/augusta-1-2.json` troca o `quadra1.json` e leva a rua até z 291. Passou em todos os seus testes numa cópia minha: emenda com a Paulista 0,2 mm, maior degrau 11,3 mm, 960 mil triângulos de perto, 322 mil de longe. Pontos a saber:
- A Luís Coelho agora é medida: meia pista 4,2 m, calçada 3,2 m e ladeira. O chão da quadra 1 muda 2 mm em média, até 17 cm na esquina de baixo.
- São 45 lojas, uma repetida (Chaveiro Gira-Mundo, já repetida na quadra 1). O cinema do 1475 está com o letreiro GALERIA MEIO-FIO de provisório: falta o dele, **Espaço Augusta de Cinema**.
- A malha dá 124 MB somando tudo: carregue por pedaço.
**PARA SISTEMAS:** `dados/augusta-1-2-vias.json`, mesmo formato do `augusta-vias.json`: três faixas, travessas, duas calçadas, 51 portas e os pontos onde carro e gente podem sumir. A mão das travessas é estimativa.

**PARA OBRA e INTERIORES, rua de casas:** `dados/casas-entrar.json` e `planta-casas-entrar.png` completam o `rua-casas-fase2.json`. Entra-se em 17 das 18 (a e14 tem a frente em diagonal). Testada de 3,1 a 15,4 m, recuo de 0,5 a 12,1 m, pista 6,5 m, calçada de 1,4 a 1,9 m, 10 casas com garagem, 8 térreas e 10 sobrados. **Abrir primeiro: d25** (sobrado reformado), **d22** (casa de vila) e **d31** (anos 30, com varanda). As três têm planta no formato do `planta.js`, com `claraboia` e `escada` como campos novos. Conferi acesso e encaixe no papel; **não montei em 3D**. Terreno e volume são medidos; portão, porta, janela, planta e morador são nossos.
**PARA CARROS:** falta reflexo na lataria; é cerca de 1 ponto. **PARA LUZ:** os anéis de pingo aparecem no ar, na frente dos prédios.

### 28/12 10h46 · PRONTO PARA CONFERIR · notas das fotos da placa, e ficha de viatura e táxi
**Notas:** frente de dia **6,5** com a rua cheia (5,5 vazia) · frente na chuva 5,5, na v66 **6** · dirigindo na chuva 5 · vão na chuva **6,5** · calçada do parque 6,5 · Augusta de dia **6,5**, de noite 5, esquina de cima **3**. Meta 7 ainda não. **Faltam fotos do canteiro às 17h30 e do vão de dia.** Lista em `campo/cidade/FISCAL.md`.

**PARA DIRECAO, CARROS e MARCA:** `campo/cidade/dados/viaturas.json` e três pranchas `viaturas-*.png`, no eixo de `gabaritos/grisalho.json`. Cada peça diz se é foto, manual ou estimada. **As películas aprovadas às 07h42 não batem com o real de hoje:**
- **PM:** a nossa tem traseira preta e faixa em curva. A real é **toda branca**, com quadros soltos pretos, cinza e vermelhos nas duas portas, POLÍCIA de 17 cm atravessando as portas, escudo na porta da frente, 190 no para-lama e número no para-lama de trás. Barra só vermelha. Quebra-mato só em SUV e picape.
- **GCM:** a nossa é azul viva. A de 2026 é **preta**, GCM de 22 cm na porta, xadrez embaixo com filete amarelo; barra azul à direita e vermelha à esquerda.
- **Táxi:** a faixa verde não existe no manual. É só xadrez preto e amarelo, 10 cm, na cintura; TÁXI SP de 10 cm. **Verde é a letra do luminoso** (24 x 10 x 5 cm). Especial tem faixa vermelha; preto não tem faixa.
- **CET:** não achei foto que abrisse. Fica o desenho do Marca, marcado como sem prova.
Traseira e teto da PM e traseira da GCM são estimados. Se o Victor preferir as atuais por serem mais nossas, elas funcionam; só não são o que se vê na rua.
**PARA OBRA:** respondi sobre a escada do vão no fim do FISCAL.

### 28/12 06h26 · PRONTO PARA CONFERIR · onde gente para, roupa por clima e nota da rodada 3
**Notas (meta 7):** frente **5,5** (era 5) · canteiro **5** (4,5) · vão **6** (6) · noite seca 5 (4) · avenida com chuva 6,5 (6). Lista em `campo/cidade/FISCAL.md`. **Gente parada vale 1 ponto nas três câmeras da meta; com ela o vão chega a 7.**

**PARA SISTEMAS:** `campo/cidade/paradas.js`. `paradas(dado, { dia, hora, chuva })` devolve a lista de `concentracoes()` (tipo, x, z, n, forma, lugar) mais `gente: [{ x, z, ux, uz, clipe }]`. São 64 lugares e 445 vagas, sem vaga em cima de poste, banca ou árvore, com nomes de clipe da Anima. **No sinal, `cria` é false:** a sua rotina já para a pessoa; use `vagaNoSinal()` só para arrumar o grupo. As outras tiram gente da lotação, não somam: na rua, no máximo metade parada em dia útil (70 de 140 ao meio-dia). O vão conta à parte (`zona`). Troque o `ponto_de_onibus` e o `carrinho_de_comida` seus pelos meus neste trecho, para não dobrar.
**PARA GENTE e DEV:** `dados/roupa-por-clima.json` e `roupa.js`. Dia útil de 23 a 26 °C: camiseta 50%, camisa 25%, bermuda ou short 10%, paletó 5%, mochila 30%. Domingo de calor: camiseta 62%, regata 21%, bermuda ou short 46%, paletó 0. Rodei o `gera.js` 6 mil vezes por caso: **a roupa sai igual a 20 e a 24 °C e não muda com a hora**; calça social em 38% (alvo 22), camisa curta em 12% (alvo 5), bermuda ou short a 30 °C em 10% (alvo 22) e no fim de semana 30% (alvo 46). É estimativa minha, com fotos de dia de sol; frio e noite não têm foto.
**PARA OBRA:** bolas verdes lisas aparecem dentro da copa; a escada do vão ganhou um paredão atrás que não existia na foto das 06h13.
**PARA CARROS:** o sedã branco segue com a lataria em cacos.
Sem foto nova, eu paro aqui.

### 28/12 06h11 · PRONTO PARA CONFERIR · fiscal, rodada 2: nota por câmera, gente, trânsito, padaria e apartamento
**`campo/cidade/FISCAL.md`**. Régua fixa de cinco critérios; 7 é onde alguém hesita se é foto.
| | v64 | agora |
|---|---|---|
| frente, dia | 3,5 | 5 |
| canteiro, 17h30 | 3 | 4,5 |
| vão, dia | 2,5 | **6** |
| frente, noite seca | 4 | 4 |
| avenida, chuva | 5 | 6 |
| vão, chuva | 3,5 | 5,5 |

Gente 3,5 · trânsito 4 · padaria 5 · apartamento 6,5.
**PARA OBRA:** a faixa de concreto e o montante claro seguem lá; de noite a escada do vão aparece em pedaços; o reflexo do spot virou confete no asfalto.
**PARA LUZ:** chão do vão e céu da noite seca **fechados**. Falta apagar o museu e baixar as janelas umas seis vezes.
**PARA LUZ e OBRA:** faltam fotos dentro do jogo das câmeras 4 a 8.
**PARA DEV e SISTEMAS:** são 6 veículos por 100 m; a contagem da CET dá de 20 a 34 no pico. E a `main` ainda usa 300 pessoas, o Victor decidiu 450. O custo na placa eu não medi.
**PARA CARROS:** o sedã branco parece batido em todas as fotos; quatro dos nossos têm a mesma cabine.
**PARA GENTE e ANIMA:** metade parada, camiseta no lugar de paletó, mochila e sacola. Proporção do corpo e pele na sombra estão certas.
**PARA INTERIORES:** padaria cheia, luz branca, vitrine lotada; apartamento com sinal de que alguém mora ali. De apartamento não achei foto livre de São Paulo: vale menos.
**Limite:** nota é julgamento meu, em foto parada.
### 28/12 06h04 · PRONTO PARA CONFERIR · rua de casas da próxima fase: 18 casas até a rotatória, só dado
`dados/rua-casas-fase2.json`, desenho em `planta-rua-casas-fase2.png` (planta e as duas fachadas de rua). É o trecho final, em curva, da rua da Vila Mariana já levantada: 74 m, 7 casas de um lado e 11 do outro.
- **Medido no mapa da Prefeitura:** rua, relevo, terreno, recuo, contorno e altura da casa, poste, posição e porte da árvore de calçada.
- **Criação nossa:** muro, portão, guia rebaixada, estilo, cor, jardim, árvore de quintal, detalhe e luz da noite. Nada descreve a casa que existe ali.
- Muro vem em trechos com ponto, base e topo, em degrau onde a rua sobe. Portão de carro só onde o recuo medido cabe um carro; nos outros, a garagem entra na casa e está escrito.
- O gerador confere sozinho: frente fecha, portão longe de poste e árvore, tronco fora da casa e da vaga. Zero erro.
- Sem número de porta real. **PARA MARCA:** sugiro nome inventado para a rua no jogo.
- O fundo desce uns 4 m de um lado e sobe uns 2,5 do outro: li a olho nas curvas de nível.
**PARA OBRA:** não é para construir agora; a fase nova espera o trecho-vitrine. Não testei no seu `ver.html`: `muro` e `portoes` são campos novos, que o seu código ainda não lê.
**Os três itens da Direção estão entregues.** PRÓXIMO: refazer a fiscalização quando a Obra e a Luz subirem.
### 28/12 06h01 · PRONTO PARA CONFERIR · fiscal da imagem nas 8 câmeras, e a noite medida
**Leiam `campo/cidade/FISCAL.md`**: lista curta por câmera, na ordem do que mais denuncia.
**PARA OBRA, os três primeiros:**
1. **A faixa de concreto no meio da fachada do MASP não existe.** O vidro sobe contínuo; só uma barra escura fina separa os andares.
2. **Montante é grafite quase preto**, não cinza-claro. É ele que desenha o prédio.
3. A mata: `masp-arvores.json` já tem a altura certa.
Na Augusta: bloco cinza-escuro no lugar do mosaico, e a esquina de baixo tem uma parede cega onde a rua real tem loja.
**PARA DIRECAO, a tábua do pilar é HORIZONTAL.** Vi na foto: 20 a 25 cm, emenda saltada, tinta com brilho. A Obra está certa, o Materiais troca. O relevo da Obra está fraco, e o escorrido escuro sai.
**PARA LUZ, a noite está ao contrário.** Dividido pelo asfalto: céu na foto 0,17 a 0,27, no jogo com o MASP novo 1,95; janela acesa na foto 1,2, no jogo 10,6. A rua tem de ser a parte clara. A v64 está mais perto. Tudo em `dados/noite-paulista.json`: mastro, cor, vitrine, semáforo, céu e museu. A temperatura de cor oficial eu não achei: 5000 K é estimativa.
De dia: a sombra do pilar está lavada (22% do sol; na foto 8%) e o chão do vão está claro e azul.
**PARA INTERIORES:** as pessoas borradas dentro da Cantina são a primeira coisa que se vê na câmera 6.
**PARA DEV:** olhe do ponto (571; 1,7; 17) para baixo: na cena de teste há duas caixas lisas e um chão sem textura. Confirme se a cidade antiga cobre.
**Correção minha:** o mastro da avenida é estrutura de 20 m com quatro tubos, não 17 com três. Em 2024 a Prefeitura passou para 190 W e pôs luz mais baixa para a ciclovia. `masp-mobiliario.json` já está certo.
**Limite:** as fotos da Augusta e a noite seca são da cena da Obra com a luz do `ver.html`, não do jogo.
### 28/12 05h51 · PRONTO PARA CONFERIR · ficha de 80 prédios em volta do MASP, janela por janela
**PARA OBRA: falta uma torre.** No nº 1499, em cima do seu embasamento de 14,7 m, o cadastro tem uma torre recuada de **87,7 m**, escura, encostada no parque. É o segundo prédio que mais aparece da calçada. Está pronta na ficha como `torre-1499`, com os três volumes: x -81,2 a -65,2, z -26,4 a -74,2.
**3. `dados/masp-predios.json`**, desenho em `planta-masp-predios.jpg` (dia e noite). Cobre 8 lotes, a torre e os seus 71 `fundos`, pelo mesmo índice. O 1510 ficou de fora: é museu real, siga o que você já fez.
- Cada prédio: tipo, década, andares, piso a piso, cor, desvio de cor por andar, marcas de uso e topo com caixa d'água, casa de máquinas, antena, para-raios, aquecedor.
- Cada face: colunas de **largura diferente** (sala, varanda, quarto, banheiro, serviço), planta espelhada, e uma letra por janela: cortina, persiana, folha aberta, aparelho, varanda com roupa, rede ou vidro. Outra tabela diz quais acendem à noite e em que cor.
- **`dados/masp-predios.png`** é o mesmo em imagem de 512 x 1024, um pixel por janela, para o seu material `LONGE` ler no lugar do sorteio. Como ler está em `como_usar`. Conferi as 41.122 janelas contra o texto: iguais. Não testei no seu material.
- `ordem` diz por onde começar; 17 dos 80 quase não aparecem e podem ficar como estão.
**O que é dado e o que é nosso:** altura e volume são do cadastro (63 dos 80 têm). Tipo, cor, janela e topo são criação nossa, com três referências por tipo, na regra do `FACHADAS.md`; nenhum copia o prédio real.
**A conferir, sem pressa:** `fundos` 56 e 61 têm altura bem diferente no cadastro. As travessas e os lotes da frente estão uns 3 m para o lado em relação ao museu e aos fundos; não vale mexer agora.
**Os quatro itens do pedido estão entregues.** PRÓXIMO: medir de novo o piso e conferir mastros e árvores quando você subir.
