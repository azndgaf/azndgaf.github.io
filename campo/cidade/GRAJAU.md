# Grajaú: é daqui que a cidade cresce

## 30/12, 01h12: PLANTA APROVADA PELO VICTOR ("está certo"). E A FAVELA É DE VERDADE
"A favela tem que ser real, porque vamos cercar tudo de mar no fim das contas."
- **Nada de pano de fundo.** A favela atrás do muro (`favela_atras`) é lugar onde se anda, inteira, até onde ela acaba. Quando a vista vai longe, o que se vê existe: outro bairro, represa, serra ou mar.
- **Como caber na placa:** uma família de umas 14 casas (tijolo, reboco, laje, puxadinho, escada externa, garagem embaixo) que se combinam e empilham, e três tipos de viela: a que passa carro, a que passa moto e a que passa um só. Perto, detalhe; de longe, a mesma casa mais leve. **Nunca a mesma casa duas vezes na mesma vista.**
- **Relevo:** sobe o morro. Laje de um é quintal do outro. Dá para atravessar por cima.
- **Vida:** mercadinho na janela, salão, igreja de porta de aço, fio, caixa-d'água, pipa, roupa, som de cinco casas ao mesmo tempo. Uma em cada quinze casas entra. É bairro, não cenário de crime.
- **Ordem:** depois do bloco B, das portarias e da rua do comércio. **Cidade** desenha as 14 casas e as três vielas; **Obra** e **Interiores** dão o acabamento.

## 30/12, 01h05: A BIQUEIRA MUDOU DE LUGAR (vale por cima do texto antigo)
Continua perto, dá para ir a pé em uns cinco minutos, mas entra **umas quadras para dentro da favela inventada**, do outro lado do muro: `biqueira` e `viela_alta` no `conjunto.json`. O caminho é campo, favelinha, viela que sobe, aperta e perde a luz. **Lugar inventado, sem base em ponto real nenhum.** Criança só até a metade da favelinha. No antigo lugar, no fim da favelinha, fica um terreno com horta e galinheiro. **Cidade:** tire a biqueira da base da `favelinha` quando chegar nela, depois do bloco.

## 30/12, 01h: A FORMA CERTA DOS BLOCOS, conferida pela Direção em foto e de cima. Vale por cima de tudo que veio antes
Victor: "esses prédios são tudo de escadinha por fora". A Direção foi olhar como é de verdade. **A base de hoje está errada** (prédio sozinho, portinha e escada fechada). O certo:

**1. Um bloco são DUAS LÂMINAS paralelas**, compridas e finas, de quatro andares, com um **pátio estreito de 5 m no meio**. Uma lâmina fica mais alta que a outra, porque o morro desce. Na planta: 26 por 8 m cada, grupo `blocos` no `conjunto.json`, com `cima`, `baixo`, `patio`, `escadas`, `viela` e `garagem`.
**2. As escadas atravessam o pátio pelo ar.** É a cara do lugar: lances e passarelas de concreto, grossos, em zigue-zague, ligando uma lâmina à outra em cada andar. Três conjuntos por bloco. Como os níveis são diferentes, a passarela sai de meio andar de um lado e chega no andar do outro. Laterais de concreto pintadas de salmão, guarda-corpo de ferro azul. **De ponta, dá para ver todas elas empilhadas, e o céu entre elas.**
**3. O pátio** é jardim apertado e escuro: mamoeiro, palmeira, bananeira, vaso, piso de cerâmica quebrada junto da parede, tampa de ralo, janela gradeada baixa, ar-condicionado. O sol só entra por entre as escadas.
**4. Fachada:** placa de concreto pintada, com a junta de cada andar e a vertical marcadas. Duas cores alternando por trecho (verde acinzentado e pêssego, já desbotados). Janela branca de veneziana de correr, grade por dentro, janelinha de banheiro. Ponta quase cega, com uma porta de metal no térreo e o cano de chuva descendo por fora da caixinha do alto. **Telhado não aparece:** platibanda reta, telha de fibrocimento baixa atrás, antena, caixa mais alta no meio. Número do bloco em letra branca grande na quina: o nosso formato, `B 7`.
**5. Entre um bloco e o vizinho, viela de degrau**, piso claro, canteiro e muretinha.
**6. Entre as fileiras, rua de estacionamento** com garagem aberta: pilar de madeira escura ou ferro, telha ondulada escura de fibrocimento, vaga pintada, planta espinhuda na frente.
**7. Em volta:** gramado em barranco, guia baixa de concreto, caminho de asfalto estreito que desce, poste de tubo galvanizado, árvore grande, cupinzeiro no gramado.
**8. A estradinha de terra** corre do lado do trem, por trás de tudo, e acaba no pátio de carro da churrasqueira.

**É o tipo, não o endereço:** o nosso é o Palmeiral. Não use nem cite o nome do lugar real, não publique as fotos, não copie numeração nem placa.
**No jogo:** as escadas são o melhor brinquedo do Grajaú. Subir, trocar de lâmina no terceiro andar, ver a pessoa passar embaixo, perder alguém ali dentro, conversar de uma porta para a outra. Colisão certa em cada degrau.
**Vida:** tapete na porta, bicicleta presa no guarda-corpo, vaso, varal de janela, saco de lixo, gato no degrau, cada patamar com lâmpada de uma cor, uma queimada.

**Ordem de trabalho:** Cidade faz **UM bloco**, com pátio, três escadas e garagem, e manda duas fotos: de ponta, com as escadas empilhadas, e de dentro do pátio olhando para cima. **Só depois do sim da Direção repete.** Interiores 2 pega esse mesmo bloco para o acabamento.

## 30/12, 00h44: O VICTOR OLHOU A PLANTA. O formato está certo, faltavam três coisas
`palmeiral/planta/conjunto.py`, `.json` e `.png` já têm as três. **Casas, favelinha, comércio e ruas não mudaram de lugar.** A casa dele fica onde está.
1. **Garagem aberta e coberta na frente de cada bloco**, entre uma fileira e outra (`garagens`): 9 vagas de 2,6 m, 5 m de fundo. Pilar fino de ferro pintado, telha de fibrocimento ou zinco com mancha de folha, número da vaga no chão ou na viga, guia de concreto batida de para-choque, mancha de óleo, uma luz que falha. **Dentro, carro de gente de verdade:** um na capa, um sem roda no cavalete, moto acorrentada, vaga que virou depósito, bicicleta pendurada, varal clandestino.
2. **Estradinha de terra** (`estradinha`), 3,4 m: sai da rua de cima das casas, desce **por trás dos blocos B**, encostada na mata. Terra batida com dois sulcos, mato no meio, poça depois da chuva, raiz, garrafa, atalho de quem não quer dar a volta. Sem poste: de noite só chega luz dos blocos.
3. **Área de churrasqueira** (`churrasqueira`), no fim dela, ao lado da portaria dos blocos A: quiosque de telha, churrasqueira de tijolo preta de fumaça, pia, mesas de concreto, banco, tomada gambiarra, placa de regra que ninguém lê. **Usa-se de verdade:** fim de semana tem carvão, som e gente; segunda tem saco de lixo e cachorro.
**Mudou:** os blocos. Agora 8 pares nos B e 8 pares nos A. A forma está no recado de cima.

| O quê | Dono |
|---|---|
| Refazer a base dos blocos A e B, estradinha, churrasqueira e a borda da mata pelo `.json` novo | **Cidade** (volta a titular para isto) |
| O bloco B de perto, com a **garagem dele** no mesmo nível | **Interiores 2** |
| A churrasqueira de perto | **Interiores 1**, depois da portaria |
| Os carros das vagas | Dano e Catálogo, os que já existem |

## PLACAR DO CONDOMÍNIO (29/12, 23h25). O Victor: "quero ver o condomínio nos mínimos detalhes, funcionando"
**A Augusta para depois do que já está aberto. Todo mundo que faz coisa à vista vem para cá.** Atualize a sua linha a cada entrega.
| Peça | Estado | Dono | Próximo passo |
|---|---|---|---|
| Traçado, ruas, relevo, muro, 285 casas e 27 blocos em base | pronto, anda e dirige sem buraco | Cidade (parada) | só mede |
| Casa dele por dentro | pronta, com dois quartos, banheiro e quintal | Interiores 2 | passe de maluco |
| Casa dele por fora | pronta | Obra | |
| Vizinhos: 15, 16 e 17 | prontos | Obra | 12, 13 e 18 |
| As outras 281 casas | base | Obra | o `kit.py` com os 14 donos vira **sorteio com acabamento**: portão, grade, tinta, puxadinho, planta, carro na garagem. Trinta combinações à vista antes de repetir |
| **Fatia 1 dentro do jogo** | não começou | **PC** | ver abaixo |
| Portaria principal, ADM e as duas guaritas | base | **Interiores 1**, por dentro e por fora | logo depois da padaria |
| Blocos A e B: fachada, escada, hall, caixa de correio, um apartamento | base | **Interiores 2** | depois da edícula: **um bloco B perfeito**, que depois se repete com variação |
| Árvore, jardim e grama | base, a mais feia de todas: recorte de papel | **Catálogo** | depois do trem: sibipiruna, ipê, mangueira, aroeira, moita e grama, de perto e de longe (`ESTACOES.md`) |
| Muro, calçada, asfalto, sarjeta | base | **Materiais** | depois do esmalte e da parede |
| Campo, favelinha e viela | base | **Obra** | depois da fileira |
| Rua do Conjunto | Farmácia por dentro pronta | Interiores 3 | fachada, e as lojas uma a uma |
| Seis porteiros e vizinhança | fichas e cabelos prontos | PC e Moda | depois dos protagonistas |
| Cancela, interfone, encomenda, ônibus escolar | tabelas prontas | Sistemas (parada) | PC liga |
| Sons: portão, trem, noite do conjunto | prontos para o Victor ouvir | Som | |

### Fatia 1: sair de casa. É a primeira coisa do Grajaú que se joga
Acordar no quarto, descer a escada, abrir a porta, atravessar o quintal da frente, abrir o portão e andar na rua até a esquina e voltar, **sem carregar tela**. Vizinhos 15, 16 e 17 em volta; o resto da rua em base escondida pela curva, pela noite ou por carro parado. Três luzes. Nada de base à vista na foto.
Pedido do Victor, 29/12, 21h37: "melhorar muito mesmo a qualidade, e acho que começar expandindo a partir do Grajaú, criar o condomínio todo, depois os arredores, a Teotônio ligando tudo, e talvez já começar a criar o trem que sai dali também."

**Por que faz sentido:** a história começa aqui, o sobrado dele já existe, e **o trem resolve a distância**. Grajaú e Paulista ficam longe; ninguém vai modelar 25 km de avenida agora. A viagem de trem é a ponte: o jogador entra na plataforma, senta, vê a cidade passar, e enquanto isso o outro lado carrega. Dois mundos prontos valem mais que um corredor vazio entre eles.

## MAIS DO VICTOR, 21h39 (vale por cima do que contradisser)
"Pega a planta dele na net, faz coisa linda mesmo, mas na nossa escala; já faz a rua que liga ele na Teotônio, e na rua tem farmácia, bar, praticamente um de cada comércio dos legais, e mais pra trás do condomínio tem uma biqueira."

**1. A planta está pronta: `campo/palmeiral/planta/conjunto.png` e `conjunto.json`** (metros, gerada por `conjunto.py`). O Victor mostrou como o lugar se organiza e a Direção desenhou o nosso, com metade do tamanho:
- **Casas** ao norte e a leste, em fileiras geminadas, de costas uma para a outra, rua de dentro na frente. 285 sobrados de 3,70. **Blocos B** no meio, **blocos A** ao sul, dos dois lados da rua. Quatro andares, copa de árvore grande entre eles.
- **De cima se vê:** telhado de barro laranja nas casas, cobertura escura nos blocos, **muito verde em volta**: mata fechada dos dois lados da linha e um campo. É um lugar cercado de mato, e isso é bonito.
- **A avenida passa a oeste, na diagonal, e a estação fica entre ela e o conjunto.** Então a Rua do Conjunto sai da portaria, passa pelos comércios, cruza por cima dos trilhos na porta da estação e chega na Teotônio.
- 285 casas não são 285 modelos: 14 donos feitos à mão, um conjunto de peças trocáveis (portão, grade, varanda, laje, cor, antena, planta) e regra para nenhuma repetir a menos de dez casas. As da rua dele são as de mão.
- **Nome, ruas, números e estação são nossos: Residencial Palm Lame e Estação Palm Lame**, na linha 9. Nada no repositório cita lugar real. Cidade: relevo e avenida pelo GeoSampa, sem etiqueta de endereço.

**2. A Rua do Conjunto**, da portaria até a Teotônio, uns 220 metros, com a ponte sobre os trilhos no meio. É **a rua mais viva do jogo**: som saindo de porta, mesa na calçada, moto parada, gente que se cumprimenta.
| | Entra de verdade, na ordem | Fachada funda, porta que abre depois |
|---|---|---|
| **Norte** | **Farmácia Anchieta** (a primeira da rede é aqui), **padaria**, **barbearia**, e o **bar com sinuca** na esquina da avenida | salão e açaí |
| **Sul** | **mercadinho com caixa eletrônico**, **tabacaria** | tatuagem, loja de tudo, borracharia perto da avenida |
Na calçada: churrasquinho, banca, ponto de moto, gente esperando ônibus.
A Teotônio, no fim da rua, é o choque: larga, barulhenta, ônibus, letreiro grande. A esquina das duas é a foto do bairro.

**3. A biqueira, mais para trás do conjunto.** Fora dos muros, no fim da viela da favelinha, que **só existe no nosso mapa**. É lugar de tensão, não vitrine: sofá velho debaixo de um telheiro, lâmpada só, cachorro, rádio, um olheiro que assobia, silêncio quando você entra. O jogador é **notado** antes de chegar: passa reto, conversa, deve favor, arruma encrenca.
**Nunca:** nome ou símbolo de facção, preço, quantidade, modo de fazer ou de vender, criança por perto, cor de pele ou sotaque marcando quem é do crime. Quem mora no conjunto tem opinião, e quase todo mundo só quer dormir. A volta por trás é escolha do jogador; a vida do bairro acontece na rua da frente.
Quem faz: Obra (lugar), Luz (uma lâmpada e o resto escuro), Som (o silêncio), Sistemas (ser notado), por último, depois da rua.

**4. Do Victor, 21h47** (a planta já mudou):
- **Duas saídas.** Portaria dos blocos A, na Rua do Conjunto, a principal; portaria das casas, a leste, que dá no campo. São dois jeitos de sair de casa e dois climas: uma cai no comércio, a outra na várzea.
- **ADM** ao lado da portaria principal: balcão com vidro, quadro de aviso, claviculário, câmera de quatro imagens com uma sempre sem sinal, livro de ocorrência, caixa de encomenda até o teto, café na térmica, mural com multa de barulho. **Entra de verdade.** Interiores 2, depois do sobrado.
- **Seguranças do conjunto:** camisa azul e calça preta, rádio na mão, **sem arma nenhuma**. Seis pessoas, dois por turno em cada portaria, uma faz ronda de bicicleta à noite. Conhecem todo mundo, abrem a cancela para quem mora, anotam a placa de quem não mora, chamam a polícia e não correm atrás de ninguém. Emblema nosso, sem copiar empresa. Gente (rostos), Moda (uniforme gasto de verdade), Vozes (uma frase para cada hora), Sistemas (reconhecer morador).
- **Campo, favelinha e biqueira são um lugar só, ligado.** Campo de várzea na frente, com trave torta, arquibancada de tábua e refletor que falha; depois a favelinha, umas 90 casas pequenas em volta de uma viela que sobe torcendo; **a biqueira na ponta mais longe do campo**. São uns 150 metros de viela entre um e outro, e o clima muda no caminho.
- **A favelinha é casa de gente:** tijolo, madeira e telha, gato de luz, antena, vaso, varal, som, porta aberta, cachorro dormindo no meio da passagem, uma vendinha na janela, uma laje com festa. Dois moradores com história antes de qualquer figura do crime. Doze casas à mão e peças trocáveis para o resto; duas em que se entra.
- **Criança joga bola no campo e não passa da metade da viela.** Nunca perto da biqueira, nunca alvo.

**5. Do Victor, 21h52 a 21h54** (planta atualizada):
- **ADM no meio do conjunto**, entre os blocos B e os A, com portaria própria.
- **Cada portaria tem duas passagens separadas e dois guardas:** um cuida da cancela dos carros, com guarita e pista de entrada e de saída; o outro cuida do portão de pedestre, com catraca ou portinhola e interfone. Um não faz o trabalho do outro, e conversam de longe.
- **A última rua de casas, no alto,** dá de frente para um barranco e um gramado comprido, do tamanho de um campo de futebol. No fim dele, **um muro. Depois do muro, só favela até onde a vista alcança.** É a foto mais forte do conjunto: fim de tarde, varal, luz acendendo uma por uma no morro. As casas de trás são volume com janela e luz de verdade, em três distâncias; ninguém entra nelas agora.
- **O terreno desce.** A rua do alto é a mais alta de todas e o conjunto vai descendo **de leve, sem ladeira brava**, até os blocos A. A Cidade mede a inclinação no GeoSampa e usa a proporção de verdade. As fileiras acompanham em degraus baixos: soleira, muro e telhado de uma casa um pouco abaixo do da vizinha. Da rua do alto se vê o conjunto inteiro.

## Os quatro trechos, nesta ordem
**G1. O Residencial Palm Lame inteiro.** Portaria com porteiro que conhece todo mundo e cancela que empena; os sobrados geminados (já temos frente, sala e quarto); três blocos de quatro andares, quatro donos por escada; pátio, quadra com tabela torta, parquinho, caixa-d'água, bicicletário, lixeira, varal, horta de pneu, vaga pintada à mão, gato que é de todos. **Dá para andar em tudo e entrar em pelo menos seis casas.**
**G2. Os arredores.** Ladeira, escadão, viela, casa de bloco com laje e ferro de espera, sobrado com portão e azulejo, muro com pintura nossa, poste carregado de fio. Comércio da `COMERCIOS.md` que é **daqui**: padaria, boteco, borracharia, barbearia, adega, tabacaria, farmácia, igreja de garagem, mercadinho, loja de tudo, campo de várzea. O bairro é de gente que trabalha: 5h da manhã o ponto está cheio, domingo tem churrasco e pipa.
**G3. Avenida Senador Teotônio Vilela.** Primeiro o pedaço que liga o conjunto à estação, dos dois lados, com corredor e parada de ônibus. Depois ela cresce nos dois sentidos, quadra a quadra.
**G4. Estação Palm Lame e trem.** Passarela, catraca, plataforma, e **um carro do trem inteiro por dentro, no nível da Quitanda**: banco, barra, janela riscada, mapa da linha, ambulante, celular tocando, gente dormindo em pé. Linha 9 de verdade no nome e no traçado; **marca de empresa operadora não entra**, nem cópia fiel de um modelo de trem: desenho nosso, com cara de trem de São Paulo.
A viagem: Palmeiral, Grajaú, para o norte pela margem do rio, baldeação em Pinheiros e metrô até a Paulista. No começo, uma viagem de uns 90 segundos com paisagem passando, dia e noite; as estações do meio nascem depois.

## Verdade e invenção
- **De verdade:** relevo, ruas, avenida, linha do trem, estação e o nome das ruas (GeoSampa, crédito CC BY-SA 4.0). Rua é o mapa certo, com subida certa.
- **Nosso:** o conjunto, cada casa, cada loja, cada pintura, cada pessoa. O conjunto ocupa um terreno escolhido pela Cidade, perto da avenida e a pé da estação; **não copia nem aponta condomínio real**. Nenhuma casa de alguém é copiada.
- Quebrada não é sinônimo de crime. É capricho, solução, barulho, comida e vizinho. Nada de facção, nem nome, nem símbolo. Criança nunca é alvo.

## O portão de qualidade: "melhorar muito mesmo"
Nada entra no jogo sem passar por estes cinco, e quem fez não aprova o próprio trabalho:
1. **Três distâncias:** foto a 40 cm, 3 m e 30 m. As três ao lado de `prontos/quitanda/foto-de-perto.jpg` e `foto-da-porta.jpg`.
2. **Quatro luzes:** meio-dia, fim de tarde, noite seca, noite de chuva (`campo/unreal/LUZ-24H.md`). Bonito só à noite não vale.
3. **A pergunta do dono:** em cada casa ou loja, três coisas que contam quem vive ali. Se trocar de lugar com a vizinha e ninguém notar, refaz.
4. **Nada repetido à vista:** nenhuma peça igual duas vezes na mesma foto sem diferença de uso.
5. **Joga:** anda, sobe, entra e não enrosca (`confere.py`, degrau até 6,5 mm sem aviso).
Reprovou duas vezes no mesmo ponto? Para, estuda foto de verdade, e recomeça aquela peça do zero. Não remenda.

## Quem faz
| Quem | Agora | Depois |
|---|---|---|
| **Cidade** | guarda a Paulista onde está; mapa do Grajaú: relevo, ruas, calçada, avenida, linha e estação; escolhe o terreno do conjunto | base andável de G1, G2, G3 no mesmo padrão do cruzamento |
| **Obra** | termina o trecho que está aberto na Augusta; depois **os três blocos, portaria, muro e pátio** | arredores |
| **Interiores 2** | sobrado dele até o fim | quatro apartamentos do bloco, quatro donos |
| **Interiores 1 e 3** | terminam padaria e farmácia já pensadas para servir também aqui | comércio do Grajaú |
| **Materiais** | fecha o cruzamento; depois bloco, chapisco, reboco, telha ondulada, asfalto remendado, terra batida, muro pintado | |
| **Catálogo** | **o trem**: um carro por dentro e por fora | ônibus do bairro, carro velho de quintal |
| **Luz** | céu; depois a luz do bairro: poste, lâmpada fria de cozinha, janela acesa, neblina que vem da represa | |
| **Som, Vozes** | trem, portão, cachorro, rádio longe, panela; avisos do trem escritos por nós | |
| **Gente, Moda, Anima, PC** | os dois protagonistas primeiro | moradores do conjunto |

**A Augusta não morre:** a Quitanda, o hotel, a Cantina e o cruzamento ficam prontos e são o outro fim da viagem. Só não abre quadra nova lá até o Grajaú ter G1 e G4.
