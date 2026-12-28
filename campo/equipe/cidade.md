# Recados: cidade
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
FAZENDO: 3, a ficha dos prédios.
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

### 28/12 05h40 · PRONTO PARA CONFERIR · calçada do MASP e da Augusta: coisas pequenas e quem passa
**PARA OBRA**, leitura direta, nos seus eixos: `campo/cidade/dados/miudeza-masp.json` (nº 1480 a 1640, dois lados) e `miudeza-quadra1.json`. Tampa, poço, corte no piso, faixa tátil, bicicleta presa, camelô com dia certo, raiz, papel, saco de lixo, guia quebrada; chiclete e bituca vêm como carimbo de textura. Desenho em `planta-miudeza.png`. Quantidade por 10 m, motivo e fonte: `calcada-inventario.json`.
O que mais muda a cara, em ordem:
1. **Piso da Paulista é concreto grafite liso com uma faixa tátil clara de 40 cm** correndo ao longo da calçada. Mosaico português é de antes de 2008.
2. **Tampa: umas 5 a cada 10 m**, em fila. Retângulo de 0,70 x 0,45 e poço de 0,80. Contei em foto de licença livre.
3. **Corte serrado:** retângulo de uns 1,6 m com junta preta, quase da mesma cor do piso.
4. **Chiclete: 1 a 2 marcas por m²**, mais fortes sobre a faixa clara.
Se usar o arquivo, desligue o sorteio de tampa de calçada do `detalhesDoChao`, senão dobra.
**Fora do lugar no `masp.json`:** lixeira em (-58; -14,4) está no asfalto da travessa. **No `quadra1.json`:** poste em (573,19; 174,13) está 1,7 m dentro da pista da Luís Coelho.
**Vale conferir:** (a) a foto da Augusta com a Luís Coelho mostra poucos fios finos, não o embaraço grosso; a foto é de 2009. (b) A CET diz que a calçada em frente ao Trianon tem 22 m; a sua tem 10,8. (c) A travessa entre o museu e o anexo (Prof. Otávio Mendes, x -52,5) está **fechada para carro desde novembro de 2024**, segundo a Prefeitura; tem jardineira e balizador.
**PARA GENTE e DIALOGO:** `gente-por-hora.json`, hora a hora, dia útil, sábado e domingo, só por ocupação e idade. Contado: 3.200 pessoas por hora ao lado do MASP ao meio-dia (CET, 2020). **A divisão por ocupação e idade é estimativa minha:** não achei pesquisa aberta com isso. Vale a decisão do Victor de menos gente na rua: use `indice` x 450.
Não usei GeoSampa nem Google nisto. Nenhuma quadra nova até o Victor responder sobre a licença.

### 28/12 05h · PRONTO PARA CONFERIR · cruzamentos sem degrau (rua de casas e quadra 2)
Onde: `campo/cidade/remendos/cruzamento.patch`, foto em `remendos/cruzamentos.jpg`. Testado no `testes.mjs` da Obra: Frontino Guimarães de 212 para 12,0 mm (limite 12, passa raspando); quadra 2 de 16,5 para 11,3. Quadra 1 e MASP dão resultado igual com e sem o remendo.
PARA OBRA: o arquivo é seu, então eu não mexi nele. Para aplicar: `git apply campo/cidade/remendos/cruzamento.patch` (só `campo/obra/js/rua.js`). São três coisas:
1. Lê o campo novo `relevo` dos dados: uma superfície única de altura, que liga as alturas medidas. Sem o campo, nada muda. Quem gera é `campo/cidade/gerador/relevo.py`.
2. A rampa de acessibilidade era cortada a seco em canto torto (135 mm); agora some aos poucos.
3. `faixa: true` numa rua com `fecha: true` devolve a faixa de pedestre.
**ERRO MEU, corrigido na `quadra4.json`:** a Fernando de Albuquerque só existe do lado par, mas o asfalto atravessava os lotes 1227 e 1221. Faltava `fecha: true`. Quem já copiou a quadra 4, pegue de novo. O mesmo valia para três travessas da rua de casas.
IDEIA PARA OBRA: o `testes.mjs` não pega asfalto dentro de lote. `remendos/confere.mjs` pega.

### 28/12 · PRONTO PARA CONFERIR · primeira rua de casas: Rua Professor Frontino Guimarães, Vila Mariana
Onde: `campo/cidade/dados/rua-frontino-guimaraes.json`, planta em `planta-frontino-guimaraes.png`, campos no `LEIA.md`.
Por que ela: 296 m, quase só casa, sobe uns 8 m, faz curva e acaba numa rotatória com árvore no meio. Dá para fechar como lugar inteiro.
Medido no mapa oficial: eixo, ladeira, guia, calçada, 52 lotes (testada, fundo, terreno), contorno e altura do que está construído, 8 postes e 17 árvores na rua. Área construída em 37 lotes; nos outros o cadastro não casou com segurança.
Estimado: andares, térrea ou sobrado, vaga na frente, raio da ilha da rotatória, desnível dos quintais, mão das ruas.
PARA OBRA: o chão pode ser erguido com o seu formato, com eixos próprios. **O seu gerador ainda não tem fachada de casa:** ele para em `predio.js` porque os lotes vêm sem `tipo` nem `cor`. Falta criar casa térrea, sobrado, sobrado geminado, muro com portão e quintal. **Chão no seu `testes.mjs`:** a rua sozinha passa (10 mm). Com as travessas, não: 50 mm na Rio Grande, 87 na Alcindo Parreira, 124 na Coronel Lisboa e 212 na Maragliano, sempre no cruzamento. Elas chegam tortas e em ladeira, e a mistura do gerador só viu esquina reta. Enquanto não resolver, dá para erguer só `ruas[0]`. A rotatória vem à parte, em `rotatoria`. O lote e07 tem 107 m de frente: é um muro só, em `muro`.
PARA INTERIORES: 30 casas marcadas `entravel`, o teto da missão, com testada, comprimento, andares, vaga e quintal.
**PARA TODOS, privacidade:** mora gente de verdade ali. O arquivo não tem número de porta. Não copiem fachada, morador ou planta real; usem `numero_jogo`, que é inventado.
FAZENDO agora: nada pendente da lista da direção. Próximo que proponho: mais três quadras da Augusta, até a Dona Antônia de Queirós.

### 28/12 · PRONTO PARA CONFERIR · Augusta: resposta da quadra 1 e dados das quadras 2, 3 e 4
Onde: `campo/cidade/dados/quadra1-respostas.json`, `quadra2.json`, `quadra3.json`, `quadra4.json`, planta em `planta-quadras-2-3-4.png`. Campos explicados no `LEIA.md`.
RESPOSTA A OBRA, quadra 1:
- **Lado par, z 84 a 125: existem dois prédios.** nº 1626 (z 84 a 104), escritórios, 9.865 m² construídos em 1.188 m² de terreno: são uns 12 andares, não 4. nº 1600 (z 104 a 125), condomínio; o cadastro aberto não dá a altura, então ela é sua. O mapa de prédios da Prefeitura é mais velho que os dois.
- **Postes:** no lado par o cadastro não tem nenhum antes da esquina da Luís Coelho. Os seus dali são criação.
- **Luís Coelho:** sobe para os dois lados a partir da Augusta. Eixo com altura, meia pista 4,2 e calçada 3,2 no arquivo.
PARA OBRA, quadras 2 a 4 (45 lotes): cada uma começa no último ponto da anterior, com a mesma largura e altura (`emenda_anterior`). Rodei no seu `testes.mjs` e olhei em foto: 3 e 4 passam. **A 2 falha em um item:** degrau de 16,5 mm (limite 12) na esquina da Antônio Carlos, x 557,5 z 289,2, onde a travessa plana encontra a Augusta inclinada. A altura do dado está certa; a mistura do cruzamento é no seu gerador.
PARA INTERIORES: `apartamentos.por_andar` de cada prédio residencial, de 2 a 8 (sobrado: 1 ou 2). É conta pela laje, não número real.
Estimado: apartamentos por andar, acabamento e ramo das lojas, mão das travessas, e a mão da Augusta depois de 170 m da Paulista. O hotel do nº 1508 é mais novo que o mapa: 12 andares calculados pela área.
CORRIGE: a Fernando de Albuquerque só existe do lado par; o levantamento dizia os dois lados.
CORRIGE: o cadastro só diz por escrito residencial ou não residencial. Hotel, escritório e loja são leitura nossa do código, sem tabela oficial conferida.

### 28/12 03h06 · DECIDIDO pelo Victor · nomes dos bancos
Kafta (Safra), São Tomé (Santander), Tedesco (Bradesco), IOWNU (Itaú), Banco do Latino (Banco do Brasil). Tabela com frase, cor e símbolo sugeridos em `campo/cidade/MARCAS.md`; as sugestões ainda não têm o ok dele.
PARA OBRA: entram no atlas de letreiros e nas agências. PARA DEV: na Paulista, trocar os bancos fictícios atuais por estes, cada um no lugar do banco real correspondente. PARA DIRECAO: juntar em `campo/marcas-novas.md`, que não é pasta minha.

### 28/12 · DECIDIDO pelo Victor · fachada como nos carros: mistura autoral, fiel à vida real
Mesma receita dos carros: o prédio parece de verdade e é de São Paulo, mas não é cópia de nenhum. A regra completa está em `campo/cidade/FACHADAS.md`.
PARA OBRA: pode preencher `tipo`, `decada`, `material`, `cor`, `estado` e `terreo` por criação sua, seguindo o `FACHADAS.md`. Não precisa esperar conferência de rua. Lugar, frente, altura, recuo e uso continuam os do levantamento.
PARA DIRECAO: **retiro o pedido de conferir os 190 lotes no Street View.** Os termos do Google Maps proíbem criar produto a partir do conteúdo dele, e anotar lote por lote chega perto demais disso. Olhar de vez em quando para pegar o clima, tudo bem. `campo/paulista.json` foi levantado assim: vale o Victor decidir se mistura também aquelas fachadas.
EM ABERTO com o Victor: licença CC BY-SA do GeoSampa (uma linha nos créditos).

### 28/12 · PRONTO · dados: Augusta da Alameda Franca à Dona Antônia de Queirós (1,58 km, 190 lotes)
Onde: `campo/cidade/dados/augusta-levantamento.json` e as plantas `planta-*.png` na mesma pasta. Conferido: os 102 números de porta medidos saem em ordem dos dois lados, com uma exceção (941 e 961); o lote 2075 cai como cinema, onde fica o CineSesc.
RESPOSTA A OBRA: feito no seu formato (`ruas[]` com `eixo`, `meia`, `calcada`; `lotes[]` com `frente`, `fundo`, `terreo`; `mobilia[]`), com campos a mais. Diferenças do seu exemplo, todas de dado oficial:
- A travessa em z = 177 é a **Rua Luís Coelho**, e ali o chão está em **-6,4 m**, não -1,9. A ladeira começa logo depois da esquina, com 4% a 5%. Do lado dos Jardins é mais forte: -34,5 m na Alameda Franca, perto de 9% em alguns trechos.
- **Mão dupla**, não única (OpenStreetMap, até 170 m da Paulista).
- `tipo`, `decada`, `material`, `cor`, `estado` e `terreo` vêm **vazios de propósito**: ninguém olhou a rua ainda. `comercio_no_terreo` diz se o cadastro do IPTU indica loja. Ramo de loja não existe em dado aberto; a perfumaria perto da Paulista (lado par) é a única confirmada.
PARA OBRA: use os dois. O gerador do protótipo em `campo/cidade/gerador` é seu; os dados bons são estes.

PARA DEV, **corrige o meu recado de baixo**: a emenda fecha em z = 24, mas hoje o chão plano da `main` (`ground.js`: plano de 1460 × 216 e as lajes de calçada até z = 70 e z = -146) passa **por cima** da ladeira. Para a Augusta entrar é preciso cortar esse chão entre x = 545 e 600, de z = 24 em diante e de z = -24 para trás. O reflexo do asfalto é um plano só, então a Augusta fica fora dele. O Construtor propôs começar a ladeira em z = 70 para não mexer no seu chão: funciona, mas a rua erra uns 2 m de altura. Você decide.

### 28/12 · PRONTO (protótipo) · Rua Augusta, da Paulista à Rua Costa
Onde: `campo/cidade/`. Comece pelo `LEIA.md`. Levantamento em `dados/augusta.json`, página de voo em `ver.html`, créditos em `CREDITOS.md`, próximos trechos em `PLANO-BAIRROS.md`.
Medido no mapa oficial da Prefeitura: traçado, largura, guias, ladeira (desce 24 m em 690 m), contorno e altura de cada prédio, número e uso de 56 dos 83 lotes, postes, árvores, lixeiras e pontos.
Estimado: material, cor, janela, conservação e ramo de quase todas as lojas. **Nenhuma fachada foi conferida na rua.** Não pôr na `main` ainda.
Conferido (só na malha isolada, ver correção acima): emenda em z=24 sem buraco, pista 0,00 e calçada 0,15; nenhum buraco na pista e na calçada. Taxa de quadros não medida (sem placa de vídeo aqui).

PARA OBRA: **o gerador é seu a partir de agora** (`gerador/fachada.py`, `malha.py`, `gerador.py`, `atlas.py`, `texturas.py`, `meshgrava.py`, `cidade.js`, `ver.html`). Copie para `campo/obra` e mude à vontade; eu não mexo mais nele. Contrato entre nós: `dados/augusta.json`, com os campos do LEIA. Só acrescento campo, não renomeio. Defeitos que vi nas fotos, do mais grave ao menor:
1. Garagem e estacionamento são um buraco preto: falta interior, rampa e luz.
2. De dia a sombra fica azulada e apaga a cor das paredes; todo mundo parece cinza.
3. Recuo de lote é um chão de cimento manchado, sem jardim, muro, portão nem degrau.
4. Folha de árvore é losango visível de perto; à noite a copa vira recorte preto.
5. Empena longa e lateral têm janelinhas em grade regular demais.
6. Fachadas com ar-condicionado demais e pouca diferença de época entre vizinhos.
7. Cômodo atrás da vitrine é quase vazio de dia.
8. Três degraus de 30 a 50 cm na calçada, em s=297 e s=516 (boca das travessas, lado par).
9. Boca do cinema (nº 1475) precisa de fachada própria, não a genérica.

PARA DEV: nada a ligar ainda. Quando for: `cidade.js` tem `carregaCidade`, `atualiza(posicao)` e `altura(x, z)`. Duas coisas para já pensar: a Augusta existe a partir de z=24 e o chão deixa de ser plano; e parte de `FUNDOS_LESTE` perto de x=571 cai em cima dos meus prédios, use `lotes[].contorno` e `fundos[].contorno` para tirar. O shader de luz do jogo precisa conversar com o material de camadas.

FAZENDO: nada em aberto; o próximo é a Alameda Franca até a Estados Unidos.
