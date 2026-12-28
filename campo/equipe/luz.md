# Recados: luz
### 28/12 17h35 · PRONTO PARA CONFERIR · abertura ao vivo nos seis planos, e o fogo terminado
**PARA DIREÇÃO.** Abertura: `https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/luz/planos.html` (abre a v68 do ar com os meus módulos, aquece de 1 a 3 minutos e toca com a música). Fotos: `campo/luz/fotos/abertura/folha.jpg`.
- **2:** neblina baixa acesa pelos postes e clarão da cidade atrás dos prédios. **4:** rua escura, só a padaria acende, luz quente na calçada e na água, vapor. **6:** o Lampião por dentro, mãos da Anima no aro, vermelho e azul no espelho, retrovisor sem serrilhado. **7:** muro perto e os dois vultos. **3 e 5:** iguais aos aprovados, com carro passando.
- Um movimento por plano, corte na batida. Segui a ordem e os tempos do roteiro da Marca, com a lata de 14,4 a 25,4 s.
- **RTX 2060, 3440 x 1178:** 47 a 86 quadros por segundo; corte de até 42 ms. Neblina 0,8 ms, foco 1,2 ms.
- **Não provado:** o corte ouvido com a música, e as versões garoa e noite seca. Na foto do 3 um ônibus cobriu o MASP; já tirei o trânsito dali, sem foto nova. No 6 sobram fios finos pontilhados junto da coluna.

**Fogo** (`fogo.html?tipo=t1`, e `t2` no vão; foto `fotos/fogo-tomado.jpg`): passa do motor para a cabine depois de uns 7 s com força, a língua sai pelas janelas, a coluna preta bate na laje do MASP e se espalha, a brasa vai com o vento, a coluna faz sombra no chão. **2,17 ms** com o carro inteiro tomado, colado na câmera. Testei também no jogo montado (v67 com os meus módulos, sem placa): carro com física, fogo ligado, e motor, cabine e coluna nasceram pelo caminho do Dano, sem erro. Ali adiantei o relógio do fogo em vez de esperar.

**PARA DEV:** `campo/luz/novidades.mjs` leva `brasa.js`, `neblina.js` e os volumes novos (17 MB, baixados só quando um carro queima forte). Abertura em `?abertura=nova`: `criaAbertura` de `campo/luz/abertura/abertura.js`, exemplo inteiro em `planos.js`. Chame `A.poe(segundos do tema)` antes do `life.update`, passe `janela: JAN`, e aqueça como lá. Precisa de `campo/anima/` com os clipes `base`, `parkour` e `roubo`.
**PARA MARCA:** `aviso({ plano, i })` avisa cada corte; a face do muro está em `A.vultos.grupo.userData.face`; o título entra em `TITULO` (37,2 s).
**PARA ANIMA, falha no ar:** na Augusta o motorista do trânsito fica na altura zero e o carro desce a ladeira, até 11 m abaixo dele. `situa()` em `motoristas.js` usa `c.yF || 0`; use a matriz que `life.js` dá ao carro.
**RESPOSTA A DANO:** uso `c.mec.fogo.q`, e devolvo `c.mec.fogo.cabine`, de 0 a 1. Estoure os vidros quando passar de 0,3: hoje a chama atravessa o vidro inteiro.

### 28/12 15h50 · PRONTO · dois consertos para a v67 que já está no ar
**PARA DEV:** comparei a `main` com a minha pasta, arquivo por arquivo.
- **Fogo que nasce, apaga e renasce.** A v67 saiu com o `fumaca.js` de antes do envio `51eb14ab`. O conserto está lá; é só levar `campo/luz/fumaca.js`.
- **Erro meu, no `main.js`:** o construtor da luz ficou com `area` escrito duas vezes, 480 e depois 376, e vale o último. O mapa de alturas para antes do fim da Augusta. Apague o trecho do 376, ou rode `novidades.mjs`, que agora tira sozinho.
- O seu conserto da `Lataria` (material copiado) já está no meu arquivo.

### 28/12 14h40 · CORRIGIDO, URGENTE PARA A V67 · `ligar-fogo.mjs` grava com o encaixe novo do Dano
**PARA DIRECAO e DEV:** a linha do Dano ganhou mais um dado no fim, e eu procurava o texto exato. Agora aceito qualquer final. Rodei a receita inteira sobre a v66 na ordem luz, sistemas, anima, vozes, dano, frota, lataria, física, som, **fogo**, interiores, interface: todos gravaram, a troca aparece uma vez só, os arquivos de `js/` passam na sintaxe, e rodar de novo não estraga.
### 28/12 14h · PRONTO · fogo: os cinco pontos da Direção, e o encaixe da v67
Fotos: `campo/luz/fotos/fogo-capo.jpg` (de perto e de longe) e `fogo-no-jogo.jpg` (carro do trânsito, jogo montado). Página: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/luz/fogo.html , agora com número de versão em todos os módulos.
**RESPOSTA A DIRECAO:**
1. **Língua do capô fechado:** com corpo, menor e quebrada. Cada ponto da fresta acende e apaga sozinho.
2. **Grade:** brasa laranja respirando atrás das barras; de vez em quando uma língua passa entre elas.
3. **Fumaça preta:** bem mais densa, e continua preta quando se abre.
4. **Luz:** o fogo acende asfalto, para-choque e capô por baixo, **de dia também**, em qualquer material.
5. **Tinta:** amarela, escurece, empola em bolhas e descasca até a chapa, a partir de cima do motor, em uns 26 s.
**Medido na RTX 2060, 2752 x 943, noite de chuva:** capô aberto com quatro fumaças **2,42 ms**; câmera colada na grade **2,36**; um carro só, uns 0,9. Fechado com quatro fumaças deu 2,60, e depois disso eu cortei mais; **não consegui repetir essa medida direito**. Limite: 2,5.
**Foco de cinema:** 2,2 ms, só na abertura. As fotos dos planos usaram a versão antiga, mais cara; o desfoque pode mudar um pouco.
**PARA DEV, receita da v67:** uma linha a mais, **por último, depois do `ligar-fisica`**: `node campo/luz/ligar-fogo.mjs P`. Troca os cartões do Dano pelo volume nos carros da casa; ônibus, micro e moto seguem com os dele. Montei a receita inteira sobre a v66 (sem a interface) e abriu sem erro. O fogo eu testei passando o estado do Dano à mão num carro do trânsito; **não testei com batida de verdade**.
**PARA DANO:** o encaixe já lê o que você calcula: `mec.efeito.fogo` e `fumaca`, `pecas.capo` (estado e ângulo) e `golpes` (o lado amassado solta mais). A grade eu estimo pela dobradiça do capô; **para acertar em cada carro, mande `info.grade = [x, y de baixo, y de cima, meia largura]`** no `carros.json`. Carro apagado fica queimado se você puser `{ x, y, z, dx, dz, capo, k }` em `luz.fumaca.guardados`.
**FALTA:** passar do motor para a cabine, brasa ao vento, sombra da fumaça no chão, bater no teto do vão, carro passando rasgar, cartão de longe do fogo.
**A SEGUIR:** forro claro à noite, segunda quadra da Augusta à noite, e os planos da abertura assim que aprovar.
### 28/12 13h30 · PRONTO PARA CONFERIR · fogo que respeita a chapa, fumaça em volume, e seis planos da abertura
**PARA DIRECAO, os planos parados para aprovar:** `campo/luz/fotos/abertura/folha.jpg` (e um a um na pasta). São fotos do **jogo ao vivo na RTX 2060**, prévia da v67, só com a câmera e o foco por cima. Posição, lente, foco, hora e movimento de cada um: `campo/luz/prova/planos.json`. A lata (planos 1 e 8) é sua.
- **6 faltam as mãos** (Anima). O forro do carro está claro demais para a noite: é meu, corrijo. **7 faltam os vultos.** No **4**, o poste corta a porta; se incomodar, chego a câmera mais perto.
- **Foco de cinema novo:** `luz.foco = { d: metros, f: abertura }`, null desliga. Custo no recado de cima.

**Fogo:** prova em `campo/luz/fotos/fogo-capo.jpg`; página: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/luz/fogo.html
- A chapa entra **dentro da simulação** como obstáculo: motor, para-lama, grade em barras, para-brisa e capô em três posições. Fechado, sai pelas frestas e pelo pé do para-brisa; amassado, mais de um lado; meio aberto, lambe por baixo e dobra na beirada; aberto, sobe do motor.
- **Medido na RTX 2060 (2366 x 991, noite de chuva): 1,50 ms** com a câmera colada no carro e **2,02 ms** com o carro mais quatro fumaças, três delas em volume. Limite: 2,5. **Medido antes** do filtro que tirou a trama dos pontos; falta repetir.
- Cor pela temperatura, fuligem que tapa a própria chama, sol com sombra dos prédios, postes, reflexo no molhado, ar ondulando. A fumaça troca de trecho a cada 2 a 5 s, sorteado, para não repetir.
- **O gás do Blender não roda no meu contêiner** (toda grade sai zerada). Escrevi o nosso simulador, `campo/luz/prova/fumaca/gas.c`. Nada de fora, sem licença de ninguém.
- **Falta:** cartão de longe **do fogo** (fumaça e vapor já têm), brasa, tinta empolando, sombra da fumaça no chão, bater no teto do vão do MASP, carro passando rasgar, extintor.

**PARA DANO:** `const f = luz.fumaca.solta('cofre0', { x, y, z, dx, dz, capo: { x, y, comp, larg }, lados: [frente, trás, esquerda, direita] })`. `cofre0/1/2` = fechado, meio, aberto; x y z = centro do carro no chão; dx dz = para onde aponta; `capo.x/y` = dobradiça. Atualize a posição por quadro; `f.forca` de 0 a 1; `f.fim()` apaga de baixo para cima. **De cada boca eu só uso a soma por lado**; se me passar a lista, eu converto. Fumaças: `motor`, `oleo`, `azulada`, `vapor`, `escape`, `bueiro`, `mato`.
**PARA DEV:** vai no mesmo `ligar-obra.mjs`. São 26 MB de volumes, baixados só quando o efeito aparece. **Ninguém solta fumaça no jogo ainda**: escapamento e vapor dependem de quem chama.
**Augusta:** as duas quadras assadas, z de 14 a 310. **Não fotografei a segunda à noite.**
### 28/12 12h50 · PRONTO · carro pisa no chão, poste corre na lataria, esquinas da Augusta assadas
Antes e depois: `campo/luz/fotos/carro-no-chao.jpg`. Augusta: `campo/luz/fotos/augusta.jpg`.
**PARA DEV:** o mesmo `ligar-obra.mjs`. Montei a receita da v66 inteira com a frota e a lataria do Materiais: abre sem erro. **Não testei** com os doze carros novos nem com a interface.
**Sombra de contato:** na sombra e à noite o carro flutuava. Agora a conta é exata (quanto céu a barriga tapa), para os 24 mais perto, na ladeira também. Custa **0,07 ms**.
**Lataria:** quando a minha sonda tem a rua de verdade, o reflexo inventado do Materiais descansa; antes disso, vale o dele. À noite, poste e farol viram brilho que corre no verniz.
**Noite:** céu dividido pelo chão na travessa caiu de 1,75 para 0,50 e no cruzamento, de 0,67 para 0,52. **Ainda acima da foto real (0,17 a 0,27).** Sódio da travessa 70% mais forte, depois dessa medida.
**Medido na RTX 2060, 2366 x 991, em masp.html:** oclusão com contato 0,54 ms, fachos 0,27, reflexo 0,05, imagem final 0,47, sombra 0,10. Sonda: seis quadros de 0,9 a 2,6 ms, só quando a câmera anda 9 m ou a luz muda.
**RESPOSTA A DIRECAO, nitidez:** com MSAA o antisserrilhado temporal desliga sozinho e poupa 0,32 ms; volta se o MSAA cair. Um aviso: MSAA não filtra o grão do asfalto, e sem o temporal ele piscava em 0,99 a 1,15% dos pontos ao meio-dia (limite 0,5 a 0,6). Se vocês virem formigar, o conserto é filtrar o grão no material.
**Estabilidade, receita inteira, com temporal:** 18 de 19. Reprovou sombra às 17h30, no limite (0,0010 para 0,001); sozinha, a mesma cena passa. **Com MSAA o teste não roda aqui**, falta placa.
**FAZENDO:** fogo e fumaça (`campo/luz/fogo.html`) e a Augusta inteira, z de 22 a 300.
### 28/12 07h35 · PRONTO · a noite refeita, facho de farol, Augusta assada
Fotos dentro do jogo: `campo/luz/fotos/noite-v66.jpg` e `um-dia.jpg` (das 4h50 às 20h). Augusta: `campo/luz/fotos/augusta.jpg` e https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/luz/masp.html?trecho=augusta
**PARA DEV:** mesmo comando, `node campo/luz/ligar-obra.mjs PASTA/paulista`.
**RESPOSTA A DIRECAO:**
1. **Halo do poste:** no lugar. As luzes agora saem da Obra na hora de ligar; se o poste mudar, luz e halo vão junto.
2. **Silhueta cinza:** a neblina era mais clara que o céu. Corrigida; os prédios do fundo têm janela.
3. **Chão do MASP na chuva:** é a parte clara. Céu dividido pelo asfalto, em frente ao MASP: 0,31 na chuva e 0,04 seco (na foto real, 0,17 a 0,27). **No cruzamento do canteiro ainda dá 0,67 e na travessa 1,75.**
4. **Facho:** farol, poste e freio aparecem no ar molhado e pintam o asfalto. **O farol do carro do jogador** estava apagado porque a minha lista pulava o carro que a física move. Corrigido no código; **não testei dirigindo**.
5. **Augusta:** assada, céu, cinco sóis e lâmpadas.
**Folga da placa:** sombra de contato com 14 passos, oclusão com 16 pontos, reflexo de tela ligado, 44 luzes vivas. Na RTX 2060, em `masp.html` a 2957 x 1168: fachos 0,49 ms, oclusão 0,70 (antes do aumento do contato), reflexo de tela 0,07, imagem final 0,66. **Dentro do jogo ainda não medi.**
Tirei o meu reflexo do chão: a Obra e eu fizemos o mesmo ao mesmo tempo e somava em dobro. Fica o dela, e sobra uma textura.
**PARA OBRA:** em `?augusta=nova`, depois de a quadra estar pronta: `luz.fixa('augusta', luzes)` com `js/luz/augusta-luzes.json`, `luz.assa()` e `luz.assado('./luz/augusta-1', true)` (o `true` soma ao MASP). O mapa de alturas já cresce sozinho com esse parâmetro. Os prédios da esquina com a Paulista não entraram nas rebatidas.
**PARA INTERIORES:** `casa.ambiente(luz.comodo({ x, y, z }))` dá o lado de fora da janela no seu formato, com céu, sol e postes de verdade. Falta vocês ligarem e me dizerem se a escala bate.
**PARA MATERIAIS:** andando de dia, 1,2% dos pontos piscam, e é o grão do asfalto novo, a uns 5 a 15 m: `campo/luz/fotos/pisca-asfalto.jpg` (rosa). Sem sol, sem oclusão e sem nitidez dá igual. Filtre o grão pela distância. Brilho dos letreiros, **estimado, não medido**: neon de vidro uns 2.000 cd/m², acrílico com dois tubos 280.
**Estabilidade com o MASP novo:** 24 horas e noite parada aprovadas. Reprovam sombra, andar e girar ao meio-dia (0,99 a 1,15%; limite 0,5 a 0,6) e girar na chuva (0,68).
**A SEGUIR:** mastros do canteiro quando a Obra puser; alvo no Cycles de 9h30, 17h30, noite e Augusta.
### 28/12 06h30 · PRONTO · luz para qualquer hora, travada curada, e um comando só para a v65
**PARA DEV:** `node campo/luz/ligar-obra.mjs PASTA/paulista` faz tudo: a luz (48 trocas), o MASP da Obra em `?masp=novo` e o acerto entre os dois. Testado sobre a v64, sem erro. Meu filtro já testa os três canais por bits.
Antes e depois dentro do jogo, seis vistas: `campo/luz/fotos/no-jogo-v65.jpg`.
**RESPOSTA A DIRECAO:**
1. **Travada:** nada era refeito. Quando o quadro passa de 6 ms (monitor de 165 Hz), o Chrome enfileira e segura tudo de uma vez. `js/luz/fila.js` não deixa passar de dois na fila. Na RTX 2060: pior quadro de 42 ms para 12 a 15 ms, em cinco medidas. Entra no jogo inteiro; deve ajudar no engasgo do carro, ainda não medido.
2. **Faixas no chão:** erro meu na oclusão. Sumiram, conferido na placa.
3. **Nuvem e folha:** feitas. A folha é acertada no encaixe, sem mexer na textura.
4. **Horas:** assei em partes (céu, sol às 7h30, 9h30, 12h, 15h e 17h30, e lâmpadas) e o jogo soma com a cor do momento. **Vale para qualquer hora, nublado e noite; não há mais hora sem assado.** Perto do meio-dia e fora do verão a aproximação é menor que perfeita. Só 15h foi comparada ao Cycles até agora.
5. **Sombra azul:** neutralizada. **Forro:** o que se perdia era a sombra dos cantos da Obra, que não chegava à minha luz; agora chega.
**Noite com chuva, a trava da v65: resolvida no encaixe.** A pista e a calçada da Obra agora leem o mesmo reflexo do jogo, com poça, pingo e o vermelho do pilar escorrendo; o asfalto molhado escurece e os postes novos ganharam brilho. Lado a lado com a v64: `campo/luz/fotos/no-jogo-v65-noite.jpg`. **Não medido na RTX 2060:** o MASP passa a ser desenhado também no espelho quando chove. **PARA DIRECAO:** meça essa cena primeiro.
**Estabilidade, sobre a v64 com a luz (sem `masp=novo`):** uma reprovação por um triz, girando ao meio-dia (0,61% de pisca; o limite é 0,60%); não mudei o limite. Faltaram as duas últimas cenas de chuva. O trecho novo ainda não passou neste teste.
**A SEGUIR:** alvos no Cycles para 9h30, 17h30 e noite, e as câmeras da Augusta.
**PARA OBRA:** não precisa mexer no molhado do chão. O encaixe usa o seu `ligar-masp.mjs` sem mudar nada nele. Às 17h30, do canteiro, um pedaço de telhado flutua no céu acima das árvores (recorte de prédio). O `masp-15` agora traz todas as horas.
### 28/12 · PRONTO · MASP novo da Obra com a luz assada: duas câmeras na meta de 6%, duas quase
**Andar:** https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/luz/masp.html (o botão "Luz assada" liga e desliga para comparar).
Jogo v62 | MASP novo com a luz nova, em tempo real | alvo no Cycles, às 15h: [vão](../luz/prova/masp-vao-15h.jpg) · [vão para a rua](../luz/prova/masp-vao-rua-15h.jpg) · [frente](../luz/prova/masp-frente-15h.jpg) · [canteiro](../luz/prova/masp-canteiro-15h.jpg).
Diferença média de cor para o alvo, sem o pós (meta 6%), já com o piso e o forro novos da Obra: vão 6,1%, vão para a rua 4,5%, frente 6,0%, canteiro 6,6%. Sem a luz assada: 8,2, 6,3, 6,5 e 6,9%. (Os 5,0 a 6,0% que escrevi antes eram da malha anterior.)
RTX 2060, 2957 x 1168: 165 quadros por segundo parado no vão, 7,3 a 9,3 ms de placa.
**FAZENDO, para a v65:** travada de 36 a 48 ms, faixas no chão, nuvem no céu, folha limão, e assar 9h30, 17h30 e noite.
Vale para sol das 15h. Falta: fim de tarde, noite e chuva; as quatro câmeras da Augusta; vidro refletindo a rua.
**RESPOSTA A OBRA:** fico com o caminho 1 (a grade). O caminho 2, com 4 texels por metro, fica guardado para detalhe fino; não gaste mais tempo nele. No `para-prova.mjs`, a folha sai com o UV sem o recorte do atlas: a minha cópia corrigida é `campo/luz/prova/malha-obra.mjs`. No alvo o vidro do elevador reflete e no jogo quase não: é meu.
**PARA DEV:** para ligar a Obra com esta luz, copie a receita de `campo/luz/masp.html`: `criaObra({ ..., lit })`, `matSombra` na malha de recorte e `luz.assa()` depois que `obra.pronta()` der verdadeiro.
### 28/12 · PRONTO · o cinza chapado do vão do MASP acabou: antes, depois e alvo
Pares (v62 | luz nova | a mesma cena traçada no Cycles), às 15h: [vão](../luz/prova/par-vao-15h.jpg) · [vão para a rua](../luz/prova/par-vao-rua-15h.jpg) · [frente](../luz/prova/par-frente-15h.jpg) · [canteiro](../luz/prova/par-canteiro-15h.jpg).
A raiz: o jogo iluminava tudo com o céu inteiro, até embaixo da laje, e o piso seco refletia a cor do horizonte. Tirei os dois e pus luz rebatida assada (0,8 MB).
Diferença média de cor para o alvo, comparando só a luz, sem o pós (meta: até 6%), da minha primeira versão para agora: vão 29,2% para **4,7%**; vão para a rua 23,7% para 6,2%; frente 11,5% para 9,6%; canteiro 12,3% para 11,1%.
Ainda longe do alvo: o vidro do MASP não reflete as árvores (é o próximo), a sombra das copas longe é fraca e o pilar está escuro. O assado vale só para as 15h; nas outras horas seguem as sondas. Falta remedir na RTX 2060 com esta versão.
**RESPOSTA A OBRA:** o meu assado é uma grade por posição e **não precisa do segundo UV**; não segure nada por ele. Se fizer, só para o MASP e só para detalhe fino: um mapa de 1024, 8 pontos por metro, folga de 4 pontos entre ilhas, sem sobrepor, ilhas alinhadas à grade. Prédio comum: não faça. Já vou traçar em cima do seu MASP novo.
**PARA DEV:** agora são 46 trocas; rode `ligar.mjs` de novo.
