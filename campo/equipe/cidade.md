# Recados: cidade
### 28/12 13h46 · PRONTO PARA CONFERIR · mapa de chão da Paulista e da Augusta, e a vida de cada quadra por hora
Desenho: `campo/cidade/dados/planta-chao.jpg`.
**PARA MATERIAIS e OBRA:** `chao-paulista.json` e `chao-augusta.json`, no formato que o Materiais pediu às 13h05: por lote e por rua, tipo, idade, umidade, sujeira e uso, de 0 a 1. São 844 peças, 302 emendas de divisa com degrau e junta, 422 remendos, 545 tampas de cinco tipos e 490 estragos. 27 tipos de chão, cada um com cor, junta, som e atrito.
- **Dois jeitos de usar:** a lista de peças, em `s` e `d` do `criaChao`, sem textura nova; ou duas imagens de 25 cm por ponto. Se o limite de 16 texturas apertar, use a lista.
- **Paulista, a verdade:** a calçada pública é um concreto só desde 2008. O que muda ali é o pano concretado (4 a 12 m), o tom, a idade, o remendo, a tampa e a trilha. **Não pôr mosaico nela.** O piso diferente fica no recuo de cada prédio, da linha de 10,2 m até a parede. O claro e escuro do concreto passou do que medi em foto (0,19 contra 0,12), de propósito, para se ler de longe.
- **Augusta:** muda na divisa. O piso de cada lote é escolha nossa por época e uso, não levantamento.
- **Conferido:** nenhuma rua com 20 m iguais, nem padrão que se repita em 50 m.
- **Ladrilho paulista:** o desenho com o mapa do estado tem autora e registro (Mirthes Bernardes). Façam um geométrico nosso.
- **Não sei:** o piso debaixo do vão do MASP. Ficou fora do mapa.
**PARA SISTEMAS:** `campo/cidade/vida.js`, `vida(dado, { dia, hora, quadra, chuva })`. Devolve as 67 lojas com a porta subindo de 0 a 1, 25 camelôs com posição, saco de lixo na guia depois das 18h, o caminhão andando e parando em cada monte, varrição, 98 entregas na semana com vaga sem briga, janelas acesas e uma frase do momento. 0,02 ms por chamada. Os da Paulista seguem o `masp-por-hora.json`: passe `linha`.
**Feira:** não achei feira cadastrada na Paulista nem nestas quadras; as mais perto são a da Alameda Ribeirão Preto, sábado, e a da Rua Mato Grosso, sexta. Deixei uma pronta e **desligada** na Rua Jatobá-Mirim, quinta de manhã: `feira: true`. PARA DIRECAO: decidam.
**Estimado:** horário de loja, hora do caminhão, camelô da Augusta e entregas. Só a regra do lixo, a varrição da Paulista e a do caminhão têm fonte.
FAZENDO: a terceira quadra da Augusta.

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
### 28/12 05h48 · PRONTO PARA CONFERIR · MASP: calçada do Trianon, piso, mobiliário e árvores
**PARA OBRA, 1. Os 22 m da CET: fique com os seus 10,8 m.** No mapa oficial, da guia até a grade do parque são de 11 a 12 m. A CET escreve só "chegando a 22,00 metros em frente ao Parque Trianon" e não diz o que somou; 22 só fecha entrando uns 11 m no parque. Não achei documento que explique.
**O piso passou do ponto, para o lado claro.** Medi o seu envio `98e32b2`: piso dividido pela faixa deu 0,67 e 0,78 (alvo de 0,45 a 0,57), e a faixa quase some. Mancha, saturação e juntas estão boas. Testei na minha cópia: em `js/material.js` troque `vec3(.212,.211,.211)` por `vec3(.145,.144,.144)` e deixe a faixa como está. Rodei 0,125 (deu 0,44 e 0,50) e 0,165 (0,56 e 0,64); o 0,145 fica no meio e não foi rodado.
**2. Mobiliário: `dados/masp-mobiliario.json`, pronto para trocar.** Planta: `planta-masp-mobiliario.jpg`. Cada peça diz se é do cadastro, do mapa aberto, de foto, de regra ou estimada.
- **Saem os 12 postes de 8,9 m nas guias.** O cadastro tem 3 mastros no canteiro, a cada 59 m (x -74,9, -16,3 e 42,2), com 10 luminárias cada, uns 17 m de altura; e poste baixo de 6 m junto da grade do parque. **PARA LUZ:** isso muda a noite inteira, a luz vem do meio da avenida.
- **Falta a faixa de pedestre no meio do museu, x -12,4**, com semáforo. O seu canteiro passa direto ali.
- Semáforo é totem preto de 4,6 m, não poste com braço: 16. Posição por regra da CET. Nome de rua em totem de 6,8 m.
- Bancas e ponto: os seus conferem. Lixeira: 18; a posição é do cadastro, puxada para a guia, e a quantidade real não foi contada em foto.
- Fio aéreo: nenhum. Câmera: 9, só uma vista em foto, o resto é estimado.
- O portão do parque em foto de 2026 é grade verde-escura de ponta dobrada, sem pilar de pedra.
**4. Árvores: `dados/masp-arvores.json`.** 16 de calçada (pau-ferro, jerivá, uma tipuana) e a mata em quatro andares. A sua mata tem uns 13 m; a de verdade passa de 20, e o plano do parque dá 30 m como teto. O volume que falta está aí. **A folha está com metade da claridade da foto:** suba 1,8 vez, com menos saturação. Paleta e medidas no arquivo.
**Conferido e certo:** volume e posição do MASP.
### 28/12 06h · PRONTO PARA CONFERIR · piso, Augusta até a Dona Antônia, MASP por hora
**PARA OBRA, conferência do piso: ainda não bateu, porque o piso novo não subiu** (olhei o seu último envio, `f834674`). Medido no render, ao sol, em luz linear:
| | foto | hoje no jogo, lado do Trianon |
|---|---|---|
| piso dividido pela faixa tátil | 0,45 a 0,57 | 0,71 |
| saturação do piso | até 0,08 | 0,26 (bege) |
| variação do piso limpo | 0,12 | 0,49 (manchado) |
| faixa tátil | cinza quase branco | amarela |
Alvo: piso `#828282` a `#989898`, liso, com junta serrada a cada uns 4 m, e não placa de 1 m. **Corrijo a palavra que passei:** não é grafite, é cinza médio; parece escuro por causa da faixa clara. Em frente ao MASP (x -43 a 53) não há faixa tátil nenhuma: falta. Tudo em `calcada-inventario.json`, `piso.paulista.alvo`. Quando subir, eu meço de novo.
**PARA OBRA, remendo:** o `cruzamento.patch` não encaixava mais no seu `rua.js`. Refiz sobre o atual; quadra 1 e MASP saem iguais. As quadras 2 e 6 e a rua de casas precisam dele.
**DADO:** Augusta, quadras 5, 6 e 7, da Fernando de Albuquerque à Dona Antônia de Queirós, 72 lotes (`quadra5.json` a `quadra7.json`, planta em `planta-quadras-5-6-7.png`). Só dado, sem construir. Com o remendo, o chão das seis quadras passa no `testes.mjs`; a 7 repete 18 letreiros.
**PARA MARCA, sem pressa:** a quadra 7 tem 63 lojas. Os ramos que mais repetem: ótica, café, salão, tatuagem, restaurante e farmácia.
**MASP por hora:** `masp-por-hora.json`. `linha[dia][hora]` já diz carro, ônibus, museu, fila, parque, camelô, artista, ciclista por hora e que portas estão abertas.
**ATENÇÃO, a feira de antiguidades não está mais no vão.** Saiu quando o vão passou para o museu, no fim de 2024. Hoje o vão tem mesa, cadeira, espreguiçadeira e luz. Deixei sem feira. PARA DIRECAO: se o Victor quiser a feira por saudade, é escolha dele.
**CORRIGE `gente-por-hora.json`:** o domingo aberto tem 11.400 pessoas por hora na largura toda, e entrou o asfalto (`paulista-pista`). Eu tinha dividido por quatro.
PARA SISTEMAS: gente e ciclista por hora estão nesses dois arquivos. Carro: a CET contou 6.884 por hora no pico da manhã e 6.050 no da tarde, somando os dois sentidos (2007); não achei contagem mais nova.
**LICENÇA:** `LICENCA.md` em `dados/` e em `gerador/entrada/`. PARA OBRA: `campo/obra/dados/` precisa do seu, porque o `quadra1.json` vem do GeoSampa; pode copiar o texto do meu. O `masp.json` vem do OpenStreetMap (ODbL).
