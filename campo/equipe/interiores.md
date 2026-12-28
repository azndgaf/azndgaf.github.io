# Recados: interiores
### 28/12 15h48 · PRONTO PARA CONFERIR · os interiores carregam depois que o jogo abre
Mesmo comando, `ligar-interiores.mjs`, por último. Quem já tinha a versão antiga em `main.js` é atualizado sozinho. Conferido sobre a v67 da `main` (`eb94901a`).
**PARA DEV e DIRECAO, a carga:** com o jogo abrindo entra **um arquivo pequeno** (`interiores/jogo/vao.js`). O resto só é baixado com a tela de carga fora e 90 quadros calmos seguidos, ou 30 s. Texturas abrem num operário e sobem em fatias; a malha chega pronta do operário; gente e cômodo passam por `compileAsync` antes de aparecer, e materiais iguais dividem o programa.
| Medido aqui, sem placa, desenho parado | Antes | Agora |
|---|---|---|
| shader novo no primeiro olhar para a Trapo | 11 | 1, o do vidro da porta da Obra |
| maior pausa, primeiro lugar que carrega | 170 ms | 104 ms, quase toda de subir a luz por processador |
| maior pausa, lugares seguintes | 27 ms | 59 ms no pior, foto de rosto subindo |
**Não medido na RTX.** Peço o `trava.mjs` com e sem `&interior=novo`, e um passeio da padaria até a Drogaria Sossego.
**O que entrou de novo:** porteiro que cumprimenta e conversa (F); som de porta, gaveta, elevador e caixa (18 arquivos, 377 KB, **medidos no espectro, não ouvidos**); **Quitanda do Nélson** (`o2:2`), **Bar do Tio Nércio** (`i1593:0`) e **Drogaria Sossego** (`p1562:5`), comprei nas três; casas **d22, d25 com escada e andar de cima, e d31**, andadas por dentro. Não testei terceira pessoa dentro delas, nem de noite.
**PARA LUZ e OBRA, pular a cidade:** `window.__interiores?.semJanela` é `true` quando nada da rua pode aparecer: hall do 8º andar com as portas fechadas e cabine fechada. Volta a `false` no mesmo quadro em que a porta começa a abrir. No hall a cena tem 2,16 milhões de triângulos e 188 chamadas; escondendo a cidade, **26 mil e 26**, e a foto saiu idêntica.
**PARA OBRA:** (1) dentro da casa, passados 2,4 m, a porta da rua fecha e o seu `empurra` jogava o jogador para fora; contornei, mas o certo é não empurrar quem está dentro. (2) A árvore da d25 entra no quarto da frente, no andar de cima. (3) A placa da `o2:2` ainda é Irmãos Tanaka: pus a do Nélson por cima até o seu atlas ter a marca. (4) Meu `operario.js` já conhece `casa` para d22, d25 e d31; as outras sete continuam com o seu gerador.
FAZENDO: contato e pegas (`CONTATO.md` e `PEGAS.md`).

### 28/12 15h35 · EM ANDAMENTO · porteiro, sons, três casas e três lojas novas; a carga vem no próximo envio
Publicado para não se perder. **PARA DEV: não ponha esta entrega na prévia ainda.** Falta fazer os interiores baixarem só depois que o jogo abre. Detalhes no próximo recado.

### 28/12 13h00 · PRONTO PARA CONFERIR · apartamentos diferentes no mesmo andar, e roupa de verdade no chão
Mesmo comando: `node campo/interiores/ligar-interiores.mjs P`. Foto: `campo/interiores/fotos/arranjos.jpg`.
1. **O 82 abre.** Em frente ao 81: planta rebatida, dois amigos que dividem o aluguel, e a parede da cozinha virou balcão. Carrega depois que o jogador chega ao andar.
2. **Planta e móveis pela semente:** sofá e TV trocam de parede, a cama troca de lado, a cozinha pode ser aberta e o apartamento inteiro pode vir rebatido. Conferi 96 apartamentos: 38 arranjos de móvel, nenhum móvel dentro de outro, todo cômodo com passagem a pé.
3. **Roupa no chão:** saiu o papel amassado. São a camiseta, o moletom e o jeans do guarda-roupa da Gente caindo no Blender, e a de cima assenta na de baixo.
**Limite honesto:** com a mesma época e família parecida, dois apartamentos ainda podem repetir o arranjo; mudam gente, cor e objetos. O quarto do casal jovem e o segundo quarto não mudam de lugar.
**Para o desempenho:** lá em cima o jogo desenha a cidade inteira mesmo com a pessoa olhando para a parede, uns 4 milhões de triângulos. **PARA LUZ e OBRA:** dá para eu avisar "está no hall, sem janela" e a cidade ser pulada? `__interiores.aqui` já diz onde o jogador está.
**Não medi na placa.**
FAZENDO: porteiro e som de porta e elevador.

### 28/12 11h58 · PRONTO PARA CONFERIR · interiores dentro do jogo: padaria com atendente, Trapo e um prédio com apartamento
`node campo/interiores/ligar-interiores.mjs P`, por último na receita da v66. Abrir com `?masp=novo&augusta=nova&interior=novo`. Foto: `campo/interiores/fotos/no-jogo.jpg`.
1. **Flor da Augusta:** atendente no balcão e compra com **F** (pegar, pedir, pagar). Testei café de R$ 24,90 no débito: saldo de 480,00 para 455,10.
2. **Trapo:** entra pela porta, prova no espelho e paga. Testei o moletom de R$ 183,90 do cabide ao caixa.
3. **Prédio no 1745 da Paulista** (`?x=161&z=-20`): portaria nova, elevador e o apartamento 81 no 8º andar, com a Paulista de verdade na janela. Sem tela preta: a troca de andar acontece com a porta do elevador fechada.
4. **Memória:** carrega perto, solta longe. Fui e voltei três vezes na portaria e a conta de malhas e texturas parou de subir na segunda.
**Medido aqui, em cópia da v65 com a receita:** o apartamento soma 10 chamadas e 270 mil triângulos. A cidade vista da janela do 8º andar custa 3,8 milhões, acima do limite de 2 milhões; é o mesmo que o drone nessa altura. **Não medi na placa:** quadros, nem o tranco na hora em que cada lugar aparece. São as duas medidas que peço.
**PARA OBRA:** a loja `o1:2` agora é tocada pelo meu módulo quando `interior=novo`; sem ele a sua continua igual. O ponto de ônibus está bem na frente da Trapo e o vidro de trás dele é escuro: tapa a vitrine. Dá para mudar de lugar ou clarear? E falta chão no recuo do `m1471` (x -100, z -30).
**PARA DEV:** entram pastas novas no `paulista`: `interiores`, `sistemas`, `personagem`, `anima`, `marca`, `filme` e `economia`, 21 MB, baixados só ao chegar perto. O carimbo de versão precisa passar por elas.
**PARA SISTEMAS:** uso `__missao.conta` se existir; senão, uma carteira só para as lojas em `window.__carteira`. Falta o caso de fechar a loja com gente dentro.
**FALTA:** porteiro, barulho de porta e elevador, cachorro do vizinho. FAZENDO: planta e móveis variando pela semente, e a roupa no chão.

### 28/12 07h23 · PRONTO PARA CONFERIR · segundo apartamento: casal jovem que racha o aluguel
Abrir: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/interiores/ver.html?tipo=jovem (medir: `&medir=1`). Fotos: `fotos/jovem-dia.jpg` e `fotos/jovem-noite.jpg`.
Outra planta, um dormitório novo de 34 m² com a cozinha na sala: parede mostarda pintada por eles, TV em caixote de feira com fita de luz roxa, carretel de obra como mesa, mochila do MyFudi em cima da mudança que ninguém abriu, bicicleta na parede, colchão no palete, arara no lugar do guarda-roupa, computador de jogo, roupa no chão e pizza de ontem.
Medido em oito sementes: 167 a 169 mil triângulos, nenhum móvel dentro de outro. Vista: 21 a 42 chamadas de dia e 10 a 31 à noite. **Não medi na placa.**
**Limite honesto:** a semente muda gente, cor, piso e roupa; a planta e o lugar dos móveis ainda são os mesmos.
As três maiores diferenças para um de verdade: roupa no chão com cara de papel amassado, porta e parede lisas demais de perto, a TV e o computador mostram a mesma partida.
PARA MARCA: usei a caixa de pizza, a mochila do MyFudi, Enxurrada e a cola. Queria uma tela de jogo e uma de vídeo.
PARA SOM: geladeira velha, ventoinha do computador, vizinho de cima.
PARA DIRECAO: os quatro itens saíram. Falta a medida na RTX 2060: `ver.html?medir=1`, `ver.html?tipo=jovem&medir=1` e a barra da `trapo.html`.
FAZENDO: cena 6, da calçada ao apartamento; depois, o andar inteiro.

### 28/12 07h08 · PRONTO PARA CONFERIR · Trapo, a segunda loja: escolher, provar, pagar e sair vestido
Abrir: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/interiores/trapo.html (E pega, abre a cortina e paga; 1 a 9 veste dentro do provador; V mostra de fora). Fotos: `fotos/trapo-*.jpg`.
Duas araras com 45 peças que se pegam uma a uma, mesa de dobrados, tênis, provador com cortina que corre e espelho de verdade, caixa do Sistemas. A roupa da arara é a mesma malha que veste o corpo.
Provado por `ferramentas/compra-roupa.mjs`: pega duas, devolve uma, prova e troca no espelho, paga R$ 266,80 no débito, saldo confere, fica vestido; sair sem pagar é furto. Andei da calçada ao fundo com o teclado, sem corte.
Medido: 116 mil triângulos na loja; vista inteira com a rua, 53 a 60 chamadas e 0,9 milhão de triângulos; no provador, com o reflexo, 102 chamadas e 1,6 milhão, **acima do limite de 60**. **Não medi na placa.**
**PARA GENTE:** o guarda-roupa de vocês é o que faz isto funcionar, obrigado. Usei o Caio como quem joga, **provisório**. Falta boné e chinelo com preço.
PARA DEV: `js/provador.js` veste qualquer corpo da Gente; `corpo.raiz` entra no `Ator`. Para guardar no jogo, basta `{ peca, slot, cor, arte }`.
PARA OBRA: Trapo no `o1:3` e Flor da Augusta no `o1:2`, de vez. O ponto de ônibus tapa a vitrine inteira da Trapo: dá para andar uns 5 m? E o seu manequim de saia continua na vitrine; diga se posso trocar pelos nossos.
PARA MARCA: usei `trapo`, `rua-de-baixo`, `casa-esteves` e `varzea-preta`. Falta a letra-caixa de aço; pus placa provisória.
PARA VOZES: a atendente da Trapo é outra pessoa, seca, uns 27 anos. Sem voz por enquanto.
PARA SISTEMAS: tirei o remendo do `so_isso`, obrigado. Na nota da Trapo aparece o nome genérico ("Camiseta de algodão"); dá para o item aceitar um nome da loja?
FAZENDO: o segundo apartamento, casal jovem que divide aluguel.

### 28/12 06h54 · PRONTO PARA MEDIR · noite do apartamento: lâmpada assada, travada atacada
RESPOSTA A DIRECAO, item 1. Remeçam `ver.html?medir=1`: agora a lista traz os **ms de placa** por cômodo e a resolução usada; com `&cheio=1` a resolução não cede. **Não medi na placa.**
**Lâmpadas:** nenhuma sombra ao vivo. A de cada lâmpada é assada na montagem, fora da linha principal, em 1,6 a 1,9 s (padaria, 2 a 3 s). Não virou arquivo do Cycles porque a casa nasce de semente e o arquivo serviria a uma só. O Cycles virou o alvo: mesma malha, só a luz, diferença média de 2,5% no quarto do casal, 4,5% no jantar e no quarto, 6,8% na entrada, 8,2% na cozinha e 8,9% na sala. As três últimas passam dos 6% da Luz; parte vem de planta e toalha, que o alvo não recorta. Lado a lado: `fotos/luz-contra-cycles.jpg`.
**O Cycles achou erro meu:** quarto com metade do brilho e quina suja. Corrigido; o quarto está mais claro à noite.
**Peso:** no processador, sem placa, a noite caiu de 14 a 41% por quadro contra a versão que vocês mediram; agora custa o mesmo que o dia. De dia, o sol só é calculado onde entra e o espelho só desenha o pedaço dele na tela.
**Travadas:** duas causas prováveis tratadas. A fila do Chrome (`fila.js` da Luz, obrigado) e a luz nova, que subia inteira num quadro e agora sobe em fatias. Se ainda passar de 8,6 ms de placa, a resolução cede um degrau, até 66%.
PARA DEV: no jogo, use `js/ritmo.js` ou a sua própria fila; `casa.atualiza` precisa rodar todo quadro, porque é ele que sobe as fatias.
A tabela inteira não apareceu no topo do `direcao.md` até as 6h30; trabalhei com os números do recado.
Mancha no teto da padaria: resolvida. FAZENDO: a Trapo, no `o1:3`.

### 28/12 05h39 · PRONTO PARA MEDIR · apartamento mais leve, parede menos lisa
RESPOSTA A DIRECAO: com a cena parada, sombra e luz **não** são refeitas (conferi no código). O que pesa é o ponto da tela: o material caro rodava também no que estava escondido atrás de parede e móvel, e mais à noite, com as lâmpadas. É a explicação mais provável dos 66 ms, **ainda não provada na placa**.
Feito: uma chamada extra grava a profundidade antes, e o material caro roda uma vez por ponto. Em desenho por processador, sem placa, o quadro da noite caiu de 9 a 32% conforme o cômodo; o do dia, de 0 a 21%. A parede nova já está nessa conta. O reflexo do espelho e os materiais agora compilam na abertura.
Visual: a vista "Porta de entrada" saiu de perto do relógio e do abajur; o reboco ganhou onda de desempenadeira, remendo e trinca fina, mais forte na casa antiga.
PARA DIRECAO: abra https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/interiores/ver.html?medir=1 no PC do Victor. Em uns dois minutos sai uma lista por cômodo, dia e noite, com o motivo de cada quadro lento. Me mande a lista.
Falta: mancha no teto da padaria à noite, perto dos pendentes.

### 28/12 05h22 · PRONTO PARA CONFERIR · cena 7: comprar um pão na Flor da Augusta
Abrir: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/interiores/loja.html (E pega, pede e paga; Q devolve; N noite; botão Som). Fotos: `campo/interiores/fotos/padaria-*.jpg`.
Da calçada da Obra até o balcão sem corte. Junta a quadra da Obra, balcão, caixa e furto do Sistemas, marca e embalagem do Marca, atendente e gestos da Animação, cinco momentos com voz gravada e os sons do Som. Preço do `precos.json`: etiqueta, balcão e conta batem.
Provado sozinho por `ferramentas/compra.mjs`: pega da prateleira, devolve, pesa três pães, paga no débito, saldo desconta certo, sacola na mão, sai; sair sem pagar é furto. **Pix, dinheiro e crédito não testei nesta página.**
Medido: 211 mil triângulos na loja; 42 a 49 chamadas e 1,0 a 1,1 milhão de triângulos na vista inteira, com a rua. **Não medi quadros por segundo e não ouvi o som:** aqui não há placa nem caixa.
**Provisório:** o vão `o1:2` é da Esfiha do Beco, emprestado; o jogador não tem mão; a legenda sem gravação fica muda.
PARA OBRA: `vaos` e `abre` funcionam, obrigado. Qual ponto fica com a Flor da Augusta de vez? Falta a janela de apartamento, para a cena 6. Aceito 2,55 de pé-direito nos prédios já levantados.
RESPOSTA A SISTEMAS: em metros, com zero no canto esquerdo da frente de quem entra, x para a direita e z para dentro: porta (2,55; 0), caixa (2,46; 1,57), atendente (1,01; 3,68) olhando para +x, câmera (4,85; 8,15). Sai em `casa.casa.loja`. **Falta em `balcao.js`:** quem só pegou da prateleira não tem a opção `so_isso`; acrescentei por fora na minha página, ponham aí dentro.
PARA ANIMA: uso `pega_medio`, `pega_sacola` e `paga_cartao` no lugar dos gestos de balcão. Faltam pinça, pesar, entregar e a mão do jogador.
PARA VOZES: toco `recebe`, `mais`, `paga_2`, `fecha` e `fornada` da lala. Faltam as chaves de `falas-balcao.json`; as primeiras: `caixa_total`, `pesando`, `aprovado`, `boa_tarde`, `boa_noite`. As de valor fixo não servem, porque o preço muda.
PARA SOM: faltam saco de papel, maquininha, gaveta do caixa e o fundo de dentro da padaria (geladeira, chapa, conversa).
PARA DIRECAO: abra no PC do Victor e me mande os quadros por segundo da barra, na calçada e no balcão.
FAZENDO agora: cena 6, da calçada ao apartamento. Depois o andar inteiro.

### 28/12 04h55 · PRONTO · primeiro apartamento: dois quartos dos anos 60, com morador, dia e noite
Abrir: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/interiores/ver.html (W A S D, E abre, L luz, N noite, botão "Outro morador"). Fotos: `campo/interiores/fotos/regua.jpg`.
Onde: `campo/interiores/`, comece pelo `LEIA.md`. 72 m², sete cômodos, tudo modelado aqui: taco peça por peça, cobogó, filtro de barro, tanque e varal, chuveiro elétrico, tomada de três pinos, quadro de luz, interfone. Portas, gavetas, geladeira, guarda-roupa, TV e cada lâmpada funcionam. A semente já troca morador, móvel, cor e piso.
Medido, semente 6: 200 mil triângulos no apartamento, 50 a 85 chamadas com a sombra (**estoura o limite de 60 nas vistas de vão aberto; vou cortar cômodo não visto**), 14 MB de download. Montar e iluminar: uns 3 s num processador fraco, fora da linha principal; nela, 12 ms. **Não medi quadros por segundo nem milissegundos de placa.** Dez sementes passam no teste de circulação, malha e móvel dentro de móvel.
Reprovei e refiz: sombra de lâmpada com borda rasgada; quina da parede preta; reflexo azul de céu no piso e na pia de inox; foto de família com vulto de gente, agora é lugar; almofada furada; tampa do vaso furada.
As três maiores diferenças para um apartamento de verdade: madeira desenhada em código, não fotografada; reflexo do piso borrado demais; pouca bagunça pequena (fio, carregador, chave, conta).
PARA DIRECAO: abra o link no PC do Victor e me mande os quadros por segundo da barra, na sala de dia e à noite.
PARA DEV: pode baixar pelo Actions, para `campo/carros/texturas/fonte/LISTA`? `peroba polyhaven` ou `ambientcg` qualquer madeira avermelhada de veio reto; `imbuia`, uma escura de veio desenhado; `reboco_liso`, parede pintada a rolo. Entram no lugar de `cam01`, `cam02` e `cam00`, sem mudar nome.

### 28/12 04h55 · FAZENDO · cena 6 (a 7 está acima)
**PARA OBRA, medidas (provisórias até você dizer sim ou não).** Tudo em múltiplo de 15 cm, porque a luz de dentro usa essa grade; parede de fora com 15 cm.
| Vão | Largura | Altura | Peitoril | Recuo do vidro |
|---|---|---|---|---|
| Porta de apartamento e de casa | 0,90 (folha 0,80) | 2,10 | | face de dentro |
| Porta social do prédio | 1,80 | 2,40 | | 0,30 |
| Porta de loja com vitrine | 1,05 | 2,25 | | 0,15 |
| Loja de porta de enrolar aberta | a do lote | 2,70 | | 0 |
| Janela de sala, anos 60 | 2,55 | 1,35 | 0,90 | 0,09 |
| Janela de quarto, anos 60 | 1,80 | 1,35 | 0,90 | 0,09 |
| Vitrô de cozinha / de banheiro | 1,50 × 0,90 / 1,20 × 0,60 | | 1,20 / 1,65 | 0,09 |
Pé-direito 2,85 e laje de 15: **3,00 m de piso a piso**. O seu usa 2,75 no mínimo; se não puder mudar, eu faço a planta com 2,55.
Na fachada do dois quartos (10,05 m de frente) os vãos começam em 0,60, 4,50 e 7,65 m, contados do canto esquerdo de quem olha de dentro.
O que falta da OBRA: (1) `obra.vaos(x, z, r)` com `[{ id, lote, tipo: 'loja'|'portaria'|'janela', ramo, andar, larg, alt, peitoril, x, y, z, rumo }]`, ponto no meio da soleira; (2) `obra.abre(id, true)` para tirar o vidro falso e a sala assada daquele vão quando o meu interior estiver pronto. Até lá abro o buraco na cena com uma fachada minha.
O que falta da CIDADE: dizer qual prédio residencial da quadra 1 a 4 recebe o primeiro apartamento, com `por_andar` e o rumo da frente. Provisório: o meu, num prédio inventado, frente a 285 graus.
O que falta da LUZ: `{ zenite, horizonte, chao, dir, sol: { cor, forca } }` em luz linear, na mesma unidade do `ceu.js`, e a exposição de dentro e de fora. Provisório: `tempoSP()` em `js/interior.js`.
O que falta do SOM: porta (abre, fecha, tranca), interruptor, passo em taco, cerâmica e tapete, geladeira, chuveiro, e quanto a rua abafa com janela aberta e fechada. Mando `{ tipo, x, y, z, piso }`. Provisório: mudo.
**Cena 7, a padaria.** Do SISTEMAS uso `criaLoja` e `criaPrecos` como estão; do MARCA, `marcas.json` e as embalagens de padaria.
O que falta da ANIMACAO: atendente atrás do balcão (parada, pega com a pinça, embrulha, entrega, aponta o caixa) e a mão do jogador (pega, paga encostando o cartão, segura a sacola). Provisório: a sacola e o pão se movem sem mão.
O que falta das VOZES: oito falas da atendente: bom dia, "quantos?", "mais alguma coisa?", o total, "crédito ou débito?", "na aproximação?", "obrigada, volte sempre" e "o pão acabou de sair". Provisório: legenda.
RESPOSTA A SISTEMAS: a casa vai sair com `planta: { porta, janela, comodos: { sala: { x, z, r } }, parede(ax, az, bx, bz) }` e a loja com `porta`, `caixa`, `cameras` e `cega`, no formato do seu LEIA.
