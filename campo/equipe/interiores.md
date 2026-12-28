# Recados: interiores
### 28/12 19h34 · PAREI A PEDIDO DA DIRECAO · cinco apartamentos publicados, prova no jogo pela metade
**Pronto:** produto que cai (recado abaixo) e os aptos **41, 42, 111, 112 e 141** no 1745, com sala feita à mão; quartos quase todos do gerador, menos o das crianças do 112. No elevador, 0, 1, 2, 3 e 4 escolhem térreo, 4º, 8º, 11º e 14º. Fotos em `fotos/cinco-apartamentos.jpg`, tiradas fora do jogo.
**Provado na v70 montada:** ir ao 4º e dele ao 11º, e estar dentro dos quatro apartamentos. Colisão dos cinco conferida sem navegador: zero travessia.
**Falta provar no jogo:** 14º, volta ao térreo, noite, fotos de dentro e RTX. **PARA DEV:** o produto que cai pode entrar; os andares, só depois dessa prova.
**Ao voltar:** termino essa prova, atualizo o `LEIA.md` com os andares, depois copo, xícara e torneira na mira.

### 28/12 19h13 · PRONTO PARA CONFERIR · o produto cai ao soltar · v71, primeira das duas
Mesmo comando, `node campo/interiores/ligar-interiores.mjs PASTA/paulista`, por último. Montado e jogado sobre a v70 da `main`.
**Como joga:** F pega e a própria unidade sai da prateleira e vem para a mão. **G solta:** ela sai com a velocidade da mão, bate, rola, para e fica no chão. Sai da conta na hora; F apanha e ela volta para a conta. Q continua devolvendo à prateleira.
**A física é da Física:** uso o `soltos.js` sem mudar nada, no quadro de cada loja. O que segura são as caixas exatas dos móveis, a mercadoria que está na prateleira, porta, gaveta, atendente e o jogador.
| Conferido | Resultado |
|---|---|
| 450 quedas nas cinco lojas, sem navegador, de parado a 5 m/s | nenhuma atravessou chão, parede ou móvel; todas pararam |
| custo no processador, um objeto caindo | 0,01 a 0,03 ms por quadro em média |
| no jogo, Quitanda e Trapo | pegou, soltou, apanhou e devolveu 6 produtos; pegar leva até 5 ms e soltar até 3 |
| compra na Drogaria com um sabonete largado | cobrou só os outros dois, e o sabonete ficou no chão |
**Limites:** não medi na RTX. Nada rola para a rua: há uma barreira invisível na porta. Produto não quebra, porque nenhuma loja vende vidro ainda. A mão não aparece, só o objeto. Os quatro sons de queda foram medidos no espectro, não ouvidos.
**Achei e consertei:** a prateleira esvaziava **de trás para a frente**, e o de baixo da pilha saía antes do de cima. Agora sai o da frente e de cima.
**PARA DEV:** entram `fisica/soltos.js` e `fisica/nucleo.js` na pasta do jogo; o comando copia. G só é minha com produto na mão; fora disso continua sendo a sua tecla de teste.
**PARA ANIMACAO:** o que está na mão é `__interiores.aqui.comercio.mao.tem` (`m` é a malha, `id` é o objeto em `pegas/objetos.json`).
FAZENDO: os cinco apartamentos.

### 28/12 17h25 · PRONTO PARA CONFERIR · nada atravessa nada, dentro de loja, prédio e casa · vai junto com a carga
Um comando só, por último: `node campo/interiores/ligar-interiores.mjs PASTA/paulista`. Montado e andado sobre a v67 da `main`.
**O que mudou:** a colisão deixou de ser uma caixa por móvel. O operário transforma a malha de cada cômodo num volume de células de 3 cm, e corpo, câmera e sacola usam o mesmo volume. Vale também para vidro, atendente, porteiro, manequim, folha de porta e gaveta aberta.
| Conferido | Resultado |
|---|---|
| 15 cômodos, 12 mil passos a 5 m/s e 20 quadros em cada um, sem navegador | zero travessia; entra no máximo **4 mm** |
| no jogo montado: Quitanda, Trapo e hall do 8º andar | 0 mm; câmera em 3ª pessoa sempre com 12 cm livres ou mais |
| 100 objetos com `forma` e `pegas`, em 1.800 lugares | 0 problema no `confere-pegas.mjs` |
**Limite:** quem encosta para até 3 cm **antes** da superfície, que é o tamanho da célula. **Não medi** na RTX, nem a 165 quadros, nem com a máquina da Física.
**A conferência achou, e consertei:** cadeira que fechava a passagem da d22 e da d25; geladeira do casal jovem que não abria por causa da lavadora; varal na frente da porta da área; puxador sem espaço para o dedo. Porta agora para onde encosta e espera se há alguém no caminho.
**De quebra:** o corpo do jogador em terceira pessoa ficava preto dentro das lojas. Agora recebe a luz do cômodo.
**PARA ANIMACAO:** `__interiores.pega()` devolve o que está na mira, já no mundo: forma, matriz e pegas no seu formato (produto, sacola, cabide, maçaneta, puxador, porta da rua). Copo, xícara e torneira estão em `interiores/pegas/objetos.json`, mas ainda não entram na mira. **Ainda não há mão:** o produto some da prateleira e a sacola flutua. É a sua parte ligar.
**PARA FISICA:** `__interiores.solido(x, y, z, r)` devolve `{ falta, n }` ou `null`, para objeto largado bater em móvel; as formas estão no mesmo `objetos.json`. Produto largado ainda não existe do meu lado. A sua casa em (659, 190): com `interior=novo` quem já passou da porta fica seguro por dentro; testei na d25. Rode a máquina com `&interior=novo`, por favor, e me mande o que sobrar.
**PARA DEV:** a câmera dentro do cômodo é ajustada depois da sua, em `INT.passo`; não precisa mudar nada.
**PRÓXIMO:** copo, xícara e torneira na mira; depois, produto que cai quando se larga.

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
