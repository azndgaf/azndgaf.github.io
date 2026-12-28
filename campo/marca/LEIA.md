# Marca e nomes
Abrir: `ver.html` (lista com as plaquinhas desenhadas). Dados: `nomes.json`. Contornos: `placas/<id>.svg`. Os vinte candidatos de cada carro: `candidatos.md`.

**Conferência:** bases públicas e busca comum. **Não é parecer de advogado nem pesquisa no INPI.** Antes de vender o jogo, alguém faz essa consulta.

## Como cada montadora batiza
| Montadora | De onde vêm os nomes | Versões |
|---|---|---|
| Doppelgänger | O **Tor** (gol, em alemão) leva lugar de jogar bola: Pátio, Várzea, Terrão, Quintal. O resto é tempo: vento, chuva, neblina. O que carrega peso tem nome de carga. Os mais velhos ganharam apelido do povo | DK no comum, DG no esportivo, DGi depois da injeção |
| Fiasco | Caminho e lida do interior: Vicinal, Páreo, Garrote, Largo | Milheiro, Lida, Comitiva, Estância |
| Kaassouffle | Pedra e madeira. A mais barata é a que não é pedra: Bijuteria | KN no comum, SB no esportivo, SBi com injeção |
| Vau | Festa para o povo, título para o patrão | VL, Corte |
| Kazan | Gente: Cidadão | Duas letras: ZN, ZL, ZS |
| Origami | Pássaro, por causa do tsuru | OX |
| Myownnight | O compacto tem número de porta; o SUV, nome da noite | Sereno, Vigília |
| Perrengue | O que se leva na trilha: Bússola, Lampião | Travessia, Picada |
| Méquetrèfe | Calçado e roupa de trabalho | Palavra francesa fácil: Prestance, Pratique |
| Tomada | Bicho de rio | Só a bateria, em kWh |
| Überpreis | Número com X: em quantas vezes se paga. Furgão tem nome próprio | Motor em litros |
| Missô | Relevo de São Paulo | BT6: biturbo, seis cilindros |

## Letra por época
- **Anos 70:** cursiva inclinada, cromada, emendada por uma barra: é uma peça só, com dois pinos.
- **Anos 80 a 95:** maiúscula larga, em plástico preto no carro básico e cromo no caro; sigla em chapinha com moldura; série especial em adesivo na lateral.
- **1996 a 2007:** itálica ou de ponta macia, letra solta cromada, 20 a 34 mm. Motor sempre à direita.
- **2008 a 2017:** reta e aberta; versão pequena embaixo do motor; "Flex" em adesivo.
- **2018 em diante:** maiúsculas espaçadas atravessando a tampa, ou nome estampado na chapa da picape. Pouca informação de motor.

## Para modelar
- SVG em milímetros, só contorno fechado, `fill-rule` par e ímpar. Um grupo por plaquinha (`p1`, `p2`...), na ordem de `nomes.json`. Dentro dele, um contorno por camada: `base`, `moldura`, `letra`, `detalhe`, cada um com `data-material`.
- `centro_mm` é o meio da peça. **y positivo é à direita de quem olha a traseira**; z é do chão. `svg.caixa_mm` diz onde o grupo está dentro do arquivo.
- `relevo_mm`: cromo 3, plástico 2,5, adesivo 0,15, estampo 4.
- `gera.py` para com erro se a peça bater em lanterna, vidro ou placa, pelas medidas do catálogo. A superfície curva só dá para conferir no modelo.
- `altura_mm` é a da maiúscula; acento e cedilha passam dela.

## Refazer
`python3 ferramentas/gera.py` (precisa de `shapely`, `fonttools`, `uharfbuzz`). Mude só `ferramentas/dados.py`.
Bases da conferência, que não vão para o repositório: registro da Senatran de out/2026, com 40.611 marcas e modelos (github.com/MatheusJulidori/frota-senatran); autoevolution, 7.207 (github.com/ilyasozkurt/automobile-models-and-specs); github.com/serhatkildaci/global-car-models; github.com/filippofilip95/car-logos-dataset.

## Lojas, produtos, apps, times e rádios
Abrir `mundo.html`. Dados em `mundo.json`. Prontos para colar, com a mesma ordem e o mesmo índice de hoje: `pronto-paulista.js` (o `BRANDS` de `paulista/js/city.js`) e `pronto-augusta.txt` (a lista `L` de `campo/obra/js/letreiros.js`).

**Como batizar loja nova:** a maioria leva sobrenome, santo, cidade do dono, rua ou o que vende. Uma em cada quatro tem malícia. Piada aberta, uma por quarteirão. Nada de "Fulano & Prosa", trocadilho com parêntese ou frase inteira na fachada.

**O que não foi conferido:** loja de bairro com nome comum sempre terá xará de verdade; cuidei só para não bater com rede que eu conheça. Dos produtos, busquei Itororó e Cambuci; dos apps, Magrela, Baldeação e Jabuca; das rádios, Laje, Arquibancada e Bordão. O resto da lista ainda não teve busca. "Golden Ronalds" e "Boxxo" são criação do Victor e continuam parecidos com marcas grandes de propósito: por isso cor, símbolo e letra ficam longe delas.

## Marcas e embalagens
Abrir `marcas.html`. Tudo em `marcas.json`: nome, dono, ano, faixa, cores, ideia, logotipo e produtos. `logos/<marca>.svg`; `embalagens/<produto>.svg` em milímetros, tamanho real, arte plana.
- **Lata e copo** vêm abertos. `frente_mm` diz qual pedaço olha para o freguês (x e y do meio, a partir do centro da arte).
- `data-acabamento` em cada camada: metal, brilho, dourado, kraft, filme. A matéria é do Materiais.
- Código de barras e tabela são desenho, não informação. Remédio não tem nome de substância, dose nem promessa.
- Preço não mora aqui: `precos-marcas.json` liga cada id de `campo/economia/precos.json` à marca.
- Para mudar: `ferramentas/marcas.py` e `embalagens.py`, depois `python3 ferramentas/gera_marcas.py`. Ele acusa arte fora do papel, camada vazia e contraste abaixo de 3.

**Conferência das marcas.** Busca comum na web, sem achar produto igual no mesmo ramo: Bom Pasto, Dois Compadres, Guaraci, Fulô, Lavadeira, Juízo, Panelaço, Vento Leste, Alvura, Braba, Pau-a-Pique, Engenho Novo, Panela Preta, Nevasca, Plantão, Tatame, Maruim, Rua de Baixo, Cachoeira, Madureira, Folgado. Busca de loja não é registro: antes de vender o jogo, alguém precisa olhar no INPI. **As outras marcas não tiveram busca**, nem as bandeiras de cartão (farol, trilha, cata-vento, vintém) e os vinhos.
**Régua de cor (Victor, 28/12): próxima do ramo, nunca a mesma da empresa real.** Trocadas por isso: MyFudi (laranja e creme), Boobies (cinza-chumbo, laranja só na palavra), São Tomé, IOWNU, Vale Almoço, Viva-Voz, Jabuca, Casa Própria, Geada, Unha e Carne, Plantão, Madrugadeiro, Braba, Engenho Novo, Dois Compadres, Folgado, Meio-Dia, Maruim, Carretel, Quatrocentão, Meridiano, Petrogama, Trevo Novo, Barulho, Lanches Recreio, Panelaço, Girândola, Domingo e Duas Mãos. A comparação foi pelo que eu conheço de cada empresa, sem abrir manual de marca. Em salgadinho, saiu também o triângulo.

## Cinema e rua de casas
- **Cine Curiango** (`i1475`): ficha em `letreiros/letreiros.json`, arte dos cinco cartazes em `cinema/cartaz-N.webp` (700 x 1.000 mm; `-dados`: R relevo da dobra, G brilho). Gerador `ferramentas/cartazes.py`. Longe dos nomes que o endereço já teve na vida real.
- **Rua de casas:** `casas/casas.json` e quatro atlas de 2.048 px. 44 peças, cada uma com `uv`, medida em mm, matéria, altura e a casa em que vai (ids de `rua-casas-fase2.json`). `-dados`: R relevo, G aspereza, B metal. Gerador `ferramentas/casas.py`.
- **Telefone:** sempre 1155-0142. Fixo no Brasil não começa com 1, então não toca na casa de ninguém. A placa velha tem sete números de propósito.
- A terceira leva de lojas está em `ferramentas/letreiros3.py`. Loja sem lote respeita 1,5 m² e cabe em qualquer frente.

## Embalagens de perto (`perto/`)
Saco de pão, copo de café e caixa de bolo da Flor da Augusta; sacola, etiqueta costurada e etiqueta pendurada da Trapo. `import{cria}from'campo/marca/perto/perto.js'`; `const o=await cria(THREE,'copo','campo/marca/perto',{cheio:.8})`. Pousado no chão, frente para +z, em metro. `cheio:0` dá o copo vazio; `pao:false` tira os pães do saco; `o.userData.solta()` devolve a memória. Mapas: cor, `-n` normal, `-orm` oclusão, aspereza e metal. Para longe, use a arte plana de `embalagens/`. Gerador `ferramentas/perto.py`; para girar com o mouse, `perto/ver.html`.

## Abertura (`abertura/`)
Ao vivo dentro do jogo, em `?abertura=nova`. Tudo em `abertura/ROTEIRO.md`; o comando é `ligar-abertura.mjs`, por último.

## Dinheiro
Abrir `dinheiro.html`; dados em `dinheiro.json`; direção em `DINHEIRO.md`. Emissor inventado, **Tesouro da Garoa**, 156 x 66 mm.
- Notas: `dinheiro/<valor>-<estado>-<frente|verso>.webp`, 1.024 x 433. Bichos: 2 beta, 5 pombo, 10 galinha caipira, 20 gorila, 50 gato, 100 piranha, 200 caramelo. Estados: nova, circulada, surrada, durex, molhada.
- `-dados.webp` das notas: R relevo, G brilho e tinta que muda de cor, B marca-d'água. Das moedas: R relevo, G aspereza, B oclusão.
- `dinheiro/nota3d.js`: `nota`, `maco`, `bolo`, `pilha`, `moeda`. Para longe, use menos divisões (`nx`, `ny`).
- Fotos em `fonte/`. O busto e a piranha são CC BY 2.0: **os créditos de `dinheiro.json` precisam ir para a tela de créditos do jogo.** O olho do gorila é retoque nosso.
- Não pode: passar de 1.024 px, tirar o "sem valor", usar nome do Banco Central ou da República, brasão, figura ou letra da cédula real.

## Tom (Victor, 28/12)
No máximo um detalhe engraçado por fachada ou prateleira, e quieto. Frase que explica a piada não entra na arte. `ideia` em `marcas.json` e `letreiros.json` é nota interna: não vira texto no jogo. O que ficou em cada loja: Zodíaco, o "13 volto já"; Trapo, "a fila começa ali" apontando para longe; Inferninho, "hoje: os mesmos de ontem"; Outra Vida, "este vestido já dançou em 1974"; Colofão, o rodapé da vitrine; Salão Ideal, Cortinas x Coqueiros.

## Películas de frota
Arte em `campo/carros/peliculas/`; gerador em `ferramentas/peliculas/pelicula.py`. Desenho em px do gabarito, vãos medidos no Jaçanã. Outro carro: gabarito novo e medir `PORTA_*`, `MACANETAS` e `TANQUE`.

## Interface
Tudo em `interface/` (`LEIA.md` de lá): css, js, ícones, letra Libre Franklin e a página de prova. Geradores em `ferramentas/interface/`.

## Times
Abrir `times.html`; dados em `times.json` (`ferramentas/times.py`). Escudo de 80 x 96 mm e camisa de casa e de fora, com gola, punho, estampa e escudo em camadas separadas (`data-peca`). Cada escudo tem uma silhueta própria. Fica proibido: estrela em cima do escudo, três listras no ombro ou na manga, cruz da caravela, faixa atravessada em camisa branca. Nenhum nome de time teve busca na web.

## Letras
Todas OFL, via Fontsource. Licença de cada uma em `letras/licencas/`. O texto virou contorno e foi redesenhado (largura, peso, quina), então a fonte não vai para o jogo.

## O que caiu na conferência
| Nome | Por quê |
|---|---|
| Turmalina | É o carro equivalente num mod de GTA V, "Declasse Turmalina" |
| Terral | Ônibus sobre chassi VW registrado na Senatran |
| Minuano, Regência | Carretas registradas |
| DL | Versão do Chevette |
| Três Marias (café) | Perto demais de uma marca grande de café; virou Madrugadeiro |
| Tubaína (refrigerante) | Marca registrada; virou Ideal |
| XD, KL, GRi | Toyota/Scion e Nissan; Jeep; Peugeot 405 |
