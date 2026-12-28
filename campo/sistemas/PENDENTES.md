# PENDENTES: o que falta dos pedidos do Victor

Conferido em 28/12/2026 contra o `paulista/ROTEIRO.md` da main (v61) e os recados do mural. O estado vem do que está escrito no roteiro e nos arquivos entregues; **eu não joguei para conferir**.

**O roteiro diz 124 pedidos no topo, mas a tabela já tem 176 linhas** (0a a 0d e 1 a 172): a contagem de lá parou em 27/12. Aqui estão todas.

| Estado | Pedidos |
|---|---|
| feito | 32 |
| em parte | 78 |
| **não feito** | **61** |
| regra de trabalho | 5 |

## O que precisa de atenção já

1. **A voz tem prazo: 4/1/2027 às 16h40 de Brasília** (19h40 UTC). O crédito do ElevenLabs acaba e não renova; restavam 61.872 na última leitura do DEV. Escritas e sem gravar: as 438 falas e 13 conversas de `campo/dialogo`. Sem texto ainda: 40 monólogos ao telefone, atendentes de 190, 192 e 193, comerciante. **Falas de policial não estavam em lista nenhuma** e a polícia depende delas: escrevi 117 em `campo/sistemas/falas-policia.json`, com atendente, abordagem, briga de trânsito, carro tomado e comerciante (3.517 letras, perto de 1.550 de crédito). O DEV grava tudo de uma vez até 30/12.
2. **A polícia já funciona, mas ainda não dá para ver.** A DIREÇÃO faz a viatura depois do primeiro sedã aprovado. Farda, colete e sirene ainda não têm dono: pedi para GENTE e SOM.
3. **`cars.js` e `life.js` só andam em linha reta.** Viatura que faz curva e carro que entra na transversal dependem de o DEV aceitar posição livre por carro. O `c.fis` do carro do jogador já faz isso, então o caminho existe.
4. **Dinheiro não tem módulo** (pedido 149): saque, carteira e CarrosOnline estão só no texto. Sou eu quem faz, depois desta entrega.

## A ordem

Segue a do DEV no mural: v62 diálogos, gente e voz; v63 primeiro carro; v64 luz do dia; v65 tomar o carro; v66 denúncia e polícia. Depois, armas e Rua Augusta. Os itens da voz que faltam entram junto da v62, por causa do prazo.


### 1. Em curso no DEV (v62 diálogos e gente, v63 primeiro carro, v64 luz do dia): 7 pedidos

| Pedido | Assunto | Estado | O que falta | Quem |
|---|---|---|---|---|
| 19 | Orçamento por quadro | em parte | Medir na RTX 2060 com `?teste=peso` | DEV, DIREÇÃO |
| 31 | Volumétricos | não feito | Névoa e feixe de luz | LUZ |
| 63 | Revisão de luz | em parte | Sombra do sol feita; falta luz única (d. 5) | LUZ |
| 82 | Teste da v20 | em parte | Desempenho, junto do 168 | DEV |
| 168 | Avenida a 38 quadros na RTX 2060 | em parte | Chão 35% mais leve na v61; falta medir na RTX 2060 com `?teste=peso` e aliviar as folhas do Trianon | DEV, DIREÇÃO |
| 169 | Luz do dia | não feito | v64 | LUZ, DEV |
| 170 | Falas novas e gerador de pessoa | não feito | v62; gravar antes de 4/1 | DEV, SOM |

### 2. VOZ, COM PRAZO: 4/1/2027 às 16h40 (o crédito do ElevenLabs acaba e não renova): 5 pedidos

| Pedido | Assunto | Estado | O que falta | Quem |
|---|---|---|---|---|
| 35 | Vozes e banco de falas | em parte | Conversa feita; falta o lote do 170 e o do item 2 desta lista | SOM, DIREÇÃO |
| 42 | Diálogos com vários falantes | em parte | 13 cenas escritas; faltam gravar e tocar | SOM, DEV |
| 90 | 40 conversas e 30 telefonemas | em parte | 13 conversas escritas; o resto tem prazo de 4/1 | DIREÇÃO, SOM |
| 92 | 3.000 frases curtas | não feito | Prazo de 4/1; hoje há 438 escritas | DIREÇÃO, SOM |
| 109 | Voz, diálogo, telefone, celular, denúncia | em parte | Voz e diálogo feitos; denúncia em `denuncia.js`; 40 monólogos e atendentes têm prazo de 4/1 | SOM, SISTEMAS, DEV |

### 3. Carro (primeiro carro nosso, mecânica, tomar o carro, motos): 37 pedidos

| Pedido | Assunto | Estado | O que falta | Quem |
|---|---|---|---|---|
| 8 | Dirigir os carros | em parte | Feito para carro de passeio; falta moto, ônibus e micro | FÍSICA, DEV |
| 11 | Direção para pessoas e veículos | em parte | Superado pelos carros e pessoas nossos (166, 144) | DIREÇÃO |
| 16 | Colisão em tudo | em parte | Vitrine ainda se atravessa a pé (d. 63) | DEV, FÍSICA |
| 24 | Física de verdade, um motor só | em parte | Carro e boneco no Jolt; faltam músculos | FÍSICA |
| 34 | Frota de 50 com chance real | em parte | Catálogo de 50 pronto; falta modelar e carregar | DIREÇÃO, DEV |
| 44 | Física com peso em tudo | em parte | Objetos de rua ainda não tombam | FÍSICA |
| 45 | Lataria, dano mecânico, fogo | em parte | `mecanica.js` pronta; falta ligar, combustível e fogo | DANO, DEV |
| 46 | Massa real e materiais com fonte | em parte | Massa dos 50 pronta; falta `materiais.json` | FÍSICA, CATÁLOGO |
| 48 | Física e dano valem para modelo real | em parte | Superado: os modelos passam a ser nossos | DIREÇÃO |
| 56 | F entra, E interage, 20 formas de tomar carro | em parte | Teclas feitas; variações em `roubo.js`, faltam animações | SISTEMAS, ANIMA, DEV |
| 59 | Moto e ônibus em bloco, orçamento | em parte | Restam ônibus e moto nossos | DIREÇÃO |
| 60 | Motorista visível com gestos | em parte | Senta desde a v26; faltam gesto, passageiro e gente no ônibus | ANIMA |
| 67 | Rodas, `fisica.html` | em parte | Laboratório feito; falta objeto solto | FÍSICA |
| 72 | 30, 50 e 150 carros | em parte | 50 no catálogo, 10 antigos no jogo | DIREÇÃO, CATÁLOGO |
| 75 | Marcas fictícias de carro | em parte | 12 montadoras prontas no catálogo; entram no jogo com o primeiro carro nosso | DIREÇÃO, DEV |
| 76 | Nomes fictícios de carro | em parte | 50 nomes prontos no catálogo; o Victor ainda não aprovou a lista nova | VICTOR, DIREÇÃO |
| 78 | Defeitos da v17 | em parte | Restam os de carro antigo | DEV |
| 91 | Boneco ativo e vida entre pessoas | em parte | Músculos; sentar e encontrar | FÍSICA, ANIMA |
| 93 | Veículos V1 a V6 | em parte | Suspensão, pneu e amassado feitos | FÍSICA |
| 107 | Rodas, capacete, pintura, poça | em parte | Rodas alinhadas; capacete e poça abertos | DIREÇÃO, MATERIAIS |
| 113 | Músculos | não feito | Ficar em pé, passo de recuperação | FÍSICA |
| 118 | Teste da v40 | em parte | Faltam poça e vitrine | DEV |
| 119 | Rodas e mais modelos | em parte | Rodas feitas; modelos agora são nossos | DIREÇÃO |
| 122 | Colisão muito melhor | em parte | Peças soltam; faltam roda, escapamento e mecânica | DANO, DEV |
| 123 | Motor e buzina únicos por carro | em parte | Batida gravada; motor falta | SOM |
| 127 | Guia e canteiro | em parte | Critério passa em quase tudo; SUV e sedã por pouco | FÍSICA |
| 132 | Três motos pilotáveis | não feito | Física e modelo | FÍSICA, DIREÇÃO |
| 136 | Som de freada e de dentro | em parte | Faltam trânsito, freio a ar, limpador, seta | SOM |
| 137 | Teste da v47 | em parte | Faltam painel, interior por comércio, roupa repetida | DEV, DIREÇÃO |
| 145 | Carros fracos e freio longo | em parte | Falta o corpo inclinando | ANIMA |
| 151 | Músculos, peças, dano por parte, motos | não feito | Um assunto por versão | FÍSICA, DANO |
| 152 | Som de freada refeito | em parte | Espera gravação | SOM |
| 155 | Fila EG | em parte | Faltam controle, menos comércio e elenco | DEV, CIDADE |
| 157 | Dano permanente | em parte | Mecânica pronta fora do jogo; ferrugem e cofre faltam | DANO, DEV |
| 158 | Tomar o carro com animação | não feito | Regra em `roubo.js`; faltam animação e som | SISTEMAS, ANIMA, SOM, DEV |
| 164 | Indicador do motor | não feito | `m.saude` já existe | DEV |
| 166 | Carros do zero | em parte | Contrato feito; falta o primeiro no jogo | DIREÇÃO, DEV |

### 4. Denúncia, polícia e viatura (pedido 159): 8 pedidos

| Pedido | Assunto | Estado | O que falta | Quem |
|---|---|---|---|---|
| 37 | Veículos de serviço com taxa | não feito | `transito.js` já sorteia; faltam os modelos | DIREÇÃO, DEV |
| 55 | Percepção por visão e luz, polícia que persegue | não feito | `denuncia.js` e `policia.js`; falta ligar | SISTEMAS, DEV |
| 57 | Testemunha só corre a policial que vê, óculos | não feito | `denuncia.js`; falta ligar | SISTEMAS, DEV |
| 64 | Ônibus, motos, vans, polícia, ambulância | não feito | Superado: modelar os nossos | DIREÇÃO |
| 69 | Procurado, minimapa, painel funcional | não feito | Procurado em `policia.js`; minimapa e painel com o DEV | SISTEMAS, DEV |
| 89 | Legenda, polícia, seis níveis, frequências | em parte | Polícia e níveis em `policia.js`; faltam viatura, farda e escudo nossos | SISTEMAS, DIREÇÃO |
| 95 | Roupa com sentido, serviços de emergência, mapa | em parte | Roupa feita; faltam PM fictícia, bombeiro e ambulância | DIREÇÃO, SISTEMAS |
| 159 | Denúncia, polícia e viatura | não feito | Módulos entregues; faltam viatura, farda, sirene e ligar | DEV, DIREÇÃO, SOM |

### 5. Armas, briga e dano a pessoas (pedido 160): 12 pedidos

| Pedido | Assunto | Estado | O que falta | Quem |
|---|---|---|---|---|
| 21 | Controles padrão, tabela única | não feito | Uma tabela de teclas só, com a roda de armas dentro | DEV |
| 47 | Pegar, arremessar, quebrar, consertar, guincho | não feito | Depois das armas | FÍSICA, DANO, SISTEMAS |
| 58 | Golpes e machucado no ponto | não feito | Impacto de um lado, marca na pele do outro | ANIMA, FÍSICA, DANO |
| 68 | Reações de quem é agredido | em parte | Escritas em parte no 170; faltam gestos | DIREÇÃO, ANIMA |
| 80 | Conversar, esbarrar, colisão exata | em parte | Falta empurrão de volta | ANIMA, FÍSICA |
| 88 | Tecla E e esbarrão | em parte | Falta o empurrão físico | FÍSICA, ANIMA |
| 110 | Armas e comerciante | não feito | Regra em `armas.js`; faltam modelo, gesto, som e o prédio | SISTEMAS, DIREÇÃO, ANIMA, SOM, CIDADE |
| 112 | Primeira pessoa, mouse, rádio | em parte | Corpo feito na v60; faltam mãos, mouse e rádio | ANIMA, DEV, SOM |
| 114 | Boneco nos bonecos do jogo | em parte | Atropelado feito; faltam esbarrão e jogador | FÍSICA, DEV |
| 121 | Nível de violência escolhido | não feito | Entra com as armas; `armas.js` não muda com o nível | DEV, DANO |
| 130 | Dano a pessoas | não feito | Atropelamento por altura do para-choque, golpe por região | FÍSICA, DANO, ANIMA |
| 160 | Armas | não feito | `armas.js`; faltam modelo, som e marca por material | DEV, DIREÇÃO, SOM, DANO |

### 6. Rua Augusta e o resto da avenida (pedido 161): 9 pedidos

| Pedido | Assunto | Estado | O que falta | Quem |
|---|---|---|---|---|
| 7 | Base pronta para crescer | em parte | Blocos existem desde a v52; falta o gerador de trecho | CIDADE, DEV |
| 15 | Mapa do nº 620 ao 2100 | não feito | Feito de -345 a +945; falta o lado do Paraíso | CIDADE |
| 28 | Expansão em blocos | em parte | Consolação feita na v52; falta o resto | CIDADE, DEV |
| 79 | Avenida quadra por quadra | em parte | 20 lotes do lado par e ímpar; falta o resto | CIDADE |
| 83 | Corpo dos prédios por lote | em parte | Restam lotes e retoques | CIDADE |
| 111 | Relevo real | não feito | Vai com a Augusta | CIDADE, FÍSICA |
| 135 | Carros ao longe, drift, expansão, Blender | em parte | Falta sumir só a 900 m e a esteira | DEV, DIREÇÃO |
| 140 | Conversa, carga | em parte | Falta conferir fila de 4 a 6 e o trecho provisório | DEV, CIDADE |
| 161 | Rua Augusta | não feito | Levantamento e grafo de ruas | CIDADE |

### 7. Rua viva (rotina, concentrações, trânsito com personalidade, pessoas do criador): 26 pedidos

| Pedido | Assunto | Estado | O que falta | Quem |
|---|---|---|---|---|
| 12 | Hiper-realismo de perto, pessoas em Blender | não feito | Primeira pessoa do criador entrar no jogo | DIREÇÃO, MATERIAIS |
| 17 | Densidade mínima de textura e KTX2 | não feito | Entra com os atlas | MATERIAIS, DEV |
| 22 | Movimento por dia e hora, eventos | em parte | Pessoas por hora feito; eventos e trânsito por hora saem de `transito.js` e `rotina.js` | SISTEMAS, DEV |
| 23 | Pele, roupa, andar | em parte | Pessoas novas (144) | DIREÇÃO, ANIMA |
| 30 | Nada só com cor | em parte | Lista de remendos (162) | MATERIAIS |
| 33 | Catálogo de texturas por id | não feito | Junto do 17 | MATERIAIS |
| 36 | 1% ao celular, 1% digitando, bicicleta | não feito | Taxas prontas em `rotina.js`; falta gesto e bicicleta | SISTEMAS, ANIMA |
| 38 | Roubos raros, pessoas em situação de rua | não feito | Regra em `rotina.js` e `denuncia.js`; falta cena e gesto | SISTEMAS, ANIMA |
| 39 | Roubo 70% a pé, 20% moto, 10% carro | não feito | Taxas prontas; faltam 25 variações de cena por tipo | ANIMA, SISTEMAS |
| 40 | 13 tipos de pedestre por combinação | não feito | O gerador do 170 resolve | DEV, DIREÇÃO |
| 43 | Artistas, comida de rua, origem e destino | não feito | Destino em `rotina.js`; falta montar os pontos na rua | DEV, ANIMA |
| 51 | Mais de 200 pessoas distintas | não feito | Criador e gerador por semente | DIREÇÃO |
| 52 | Composição pelo Censo, sotaque | não feito | Entra no sorteio de rosto, nunca no de papel | DIREÇÃO |
| 53 | Discussão rara e briga | não feito | Regra e chance prontas em `transito.js`; 25 variações de cena | ANIMA, SISTEMAS |
| 54 | 1% de reação no assalto | não feito | Pronto em `rotina.js`; falta a cena | ANIMA |
| 61 | Pintura, chuva no vidro, limpador | em parte | Faltam gota no vidro, limpador, spray | MATERIAIS, DEV |
| 81 | Pedestre numa chamada, conversão, equilíbrio | em parte | Conversão resolvida em `transito.js`; falta ligar | SISTEMAS, DEV |
| 86 | Fila BZ | em parte | Faltam conversão, articulado e mais modelos | SISTEMAS, DIREÇÃO |
| 94 | Cérebro do pedestre | em parte | Camada rápida na v42; `rotina.js` dá casa, trabalho, abrigo e memória | SISTEMAS, DEV |
| 96 | 100 rostos novos | não feito | Pelo criador | DIREÇÃO |
| 100 | Cérebro de motorista, batida que nasce de erro | não feito | `transito.js` e `rotina.js`; falta ligar | SISTEMAS, DEV |
| 103 | Personalidade própria | em parte | Traços em `rotina.js` e `transito.js`; falta aparecer no corpo | SISTEMAS, ANIMA |
| 131 | Menos gente, mais vida | não feito | Concentrações com hora e chance em `rotina.js` | SISTEMAS, DEV |
| 144 | Todas as pessoas saem do criador | não feito | Espera a primeira pessoa | DIREÇÃO |
| 147 | Até 90 pessoas, concentradas | não feito | Pontos e hora em `rotina.js` | SISTEMAS, DEV |
| 162 | Só textura escaneada | em parte | Falta a lista dos remendos | MATERIAIS |

### 8. Interface e acabamento (menu, salvar, minimapa, placas, marcas): 16 pedidos

| Pedido | Assunto | Estado | O que falta | Quem |
|---|---|---|---|---|
| 18 | Letreiros variados | em parte | Telão e topo existem; faltam os cinco tipos completos | CIDADE |
| 26 | Levantamento de assets | não feito | Superado pela regra de carros e pessoas nossos; vale para mobiliário | CIDADE, MATERIAIS |
| 27 | Referências da Prefeitura | não feito | Calçada, placa e mobiliário no padrão | CIDADE |
| 49 | Relatório da frota Senatran | não feito | O catálogo já usou a frota; falta só o relatório | CATÁLOGO |
| 50 | Auditoria do roteiro, PROMPT-MESTRE em dia | em parte | Esta lista é a auditoria; falta a seção T em diante | DEV, SISTEMAS |
| 74 | Teste automático nos Actions | em parte | O painel de `campo/sistemas` roda em Node e pode entrar lá | DEV, SISTEMAS |
| 87 | Casarão, arcada, torre anexa | em parte | Retoques (d. 45) | CIDADE |
| 105 | Nome da rua, minimapa, placas, pixação | não feito | Minimapa também mostra a testemunha e a área de busca | DEV, CIDADE |
| 108 | Nome, capa, menu, salvar | não feito | Igual ao 165 | DIREÇÃO, DEV |
| 134 | Teste da v45 e ordem | em parte | Minimapa, menu, rodas, concentrações | DEV |
| 141 | Ordem DY | em parte | Som gravado em parte; o resto está nos itens próprios | DEV |
| 142 | Gente a qualquer distância | em parte | Caminhada feita; título novo entrou na v61 | DEV |
| 143 | Carregamento, título, marcas do Victor | em parte | Abertura feita na v59; faltam as marcas na rua | CIDADE, DEV |
| 146 | Menu, carregamento e jogo em sequência | em parte | Abertura sim, menu não | DEV |
| 150 | Abertura nova | em parte | Abertura feita; menu não | DEV |
| 165 | Menu completo, seis lugares de salvar | não feito | Os módulos de sistemas têm `salva()` e `abre()` | DEV, DIREÇÃO |

### 9. Dinheiro, interiores, comerciante, missões: 4 pedidos

| Pedido | Assunto | Estado | O que falta | Quem |
|---|---|---|---|---|
| 0d | Cinco interiores em que dê para entrar | não feito | Porta, colisão e cômodo de verdade; o primeiro é o prédio do comerciante | CIDADE, DEV |
| 104 | Placa integrada, dados do ramo campo | em parte | Falta usar comércio e vestuário nos interiores | CIDADE, DEV |
| 148 | Personagens das artes como fixos | não feito | Precisa de missão | DIREÇÃO, SISTEMAS |
| 149 | Saúde, ferimento, saque, dinheiro, CarrosOnline | não feito | Dano por parte em `armas.js`; falta `dinheiro.js` | SISTEMAS, DANO |

### 10. Longo prazo (metrô, cidade inteira, modo foto, fala ao vivo): 10 pedidos

| Pedido | Assunto | Estado | O que falta | Quem |
|---|---|---|---|---|
| 6 | Metrô e trem funcional | não feito | Estações, trem, embarque | CIDADE, SISTEMAS, DEV |
| 29 | Metrô detalhado | não feito | Igual ao 6 | CIDADE |
| 32 | Modo foto e luz global | não feito | Primeiro a luz do dia (169) | LUZ, DEV |
| 65 | Fila sem esperar teste | em parte | Restam para-brisa, modo foto e copas | DEV |
| 97 | Cidade inteira em anéis, distância real | não feito | Estudo com números | CIDADE |
| 98 | Banco de dados da cidade | não feito | `BANCO.md` e repositório à parte | CIDADE |
| 101 | `fala-ao-vivo.html` | não feito | Página de medição, fora do jogo | DEV |
| 102 | Cérebro em duas camadas | não feito | Primeiro a rápida | SISTEMAS |
| 115 | Rádio com login Audius | não feito | Ler as regras antes | SOM, DEV |
| 129 | Cabelo e roupa ao vento | não feito | Precisa das pessoas novas | ANIMA |

### Sem versão própria: 5 pedidos

Contínuos ou superados por decisão posterior.

| Pedido | Assunto | Observação | Quem |
|---|---|---|---|
| 2 | Recursos livres com crédito | Contínuo: cada um anota a licença do que trouxer | TODOS |
| 70 | Baixar do Sketchfab | Superado pelos carros nossos | DEV |
| 73 | Conserto automático de modelo | Superado: o portão agora é o visor do DANO | DANO |
| 106 | Licenças | Feito; cada entrega nova precisa entrar | DEV, TODOS |
| 128 | Tela preta na árvore, roda do Voyage | Primeira feita; segunda feita na v46 | DEV |

## Já feitos (32)

0a Cena da Paulista; 0b Teleportes, fps, colisão do drone; 0c Plantas do OpenStreetMap; 1 Projeto em `paulista/`; 3 Modo Ao vivo; 4 Marcas fictícias; 5 Negócios na posição real; 10 Art bible e orçamento; 13 PROMPT-MESTRE; 14 Teste sem mouse; 41 Chave do ElevenLabs; 62 Nove vozes aprovadas; 66 Página de vozes; 71 Versão e novidades; 77 Escolha de vozes; 84 Pessoas que sumiam; 85 Tela preta da v22; 99 Levantamento pelo ramo `campo`; 116 Marco jogável; 120 Carro de ré e elenco; 124 Voz MarcusAlemao (trocada pela 125); 125 Voz Lax Whisper e pensamentos; 126 Travada da v43; 133 Rodas, câmera, guia; 138 Vozes decididas; 139 Voz da protagonista; 153 Comandos escondidos; 154 Aviso da abertura; 156 Ré com ABS; 163 Abertura final; 167 Menos borrão; 171 Título novo.

Regras de trabalho em vigor (5): 9 roteiro com todos os pedidos, 20 critério de aceite, 25 usar o que já existe livre, 117 nada cancelado, 172 equipe no ramo `campo` e mural.

## Carga por pessoa

| Quem | Puxa | Participa |
|---|---|---|
| DEV | 32 | 67 |
| DIREÇÃO | 23 | 37 |
| SISTEMAS | 19 | 28 |
| CIDADE | 18 | 22 |
| ANIMA | 9 | 21 |
| FÍSICA | 15 | 19 |
| SOM | 7 | 15 |
| DANO | 4 | 11 |
| MATERIAIS | 5 | 8 |
| LUZ | 4 | 4 |
| CATÁLOGO | 1 | 3 |
| TODOS | 1 | 2 |
| VICTOR | 1 | 1 |
