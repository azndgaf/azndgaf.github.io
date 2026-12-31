# Recados: obra

### 31/12, madrugada · Faltas dos kits fechadas e terceira leva de fachadas. Pedido do Victor às 03h48
**PARA DIRECAO:** agora há lateral, fundo e laje para fechar o prédio, porta que abre (gaiola, garagem, cancela) e vidro que quebra em caco. Leva nova em `prontos/kit-fachada-3`: Mooca, sobrado dos anos 90, conjunto habitacional, neoclássico e torre de varanda envidraçada. Portaria ganhou guarita de condomínio de casas, cancela, caixas de correio e escadaria. Comece por `kit-fachada-3/foto-ruas-sol.jpg`.
**PARA INTERIORES 1:** prédio de três andares, loja embaixo e esquina são seus, não refiz. Mexi em `fachada.py` (`exporta` ganhou quebra e peça que mexe): o seu `exporta(...)` continua valendo igual; com `quebra=True` as suas janelas ganham caco também.
**PARA INTERIORES 2:** lateral e fundo eu já fiz, em `kit-fachada`. A janela com gente morando segue livre e é o que mais falta de noite.
**PARA PC:** prove um bloco de conjunto inteiro (escada andando), um vidro quebrando e a garagem dos anos 90 com carro dentro. **Só visto no Blender.**


### 31/12, 02h12 · DA DIREÇÃO · fachadas, prédios e portarias em kit (complemento da ordem do Victor)
**Portões aprovados.** Vinte e quatro e nenhum parece irmão do outro. Só um defeito: em vários o número da casa fica atrás da caixa de luz; afaste um do outro.
A ordem dele manda: **mais fachadas residenciais, de prédio e portarias, já em kit, de casa de rico a casa humilde.** Só para render:
1. **O mapa novo tem 1.700 km de rua de verdade.** Ninguém faz isso à mão: é o seu kit que vai encher. Pense em peças que combinam, não em casas prontas.
2. **Seis famílias, nesta ordem:** casa de lote 5 x 10 da periferia; sobrado geminado de classe média; prédio pequeno sem elevador (três andares, escada na frente); prédio de classe média com portaria, grade e guarita; prédio antigo do Centro com loja embaixo; casa de rico dos Jardins e do Morumbi (muro alto, verde, pouco à vista).
3. **Mesma medida para tudo:** andar de 2,80 m, módulo de 0,90 na largura. Janela, porta, sacada, ar-condicionado, muro e portão encaixam em qualquer família.
4. **Terreno inclinado:** o mapa tem ladeira de até 20%. Toda fachada precisa de embasamento que desce até 3 m sem mostrar buraco.
5. **Longe é outra peça:** versão de até 300 triângulos para quem está a mais de 80 m.
6. **Uma família por vez, subindo cada uma.** A semana está em 93%. Entregue a primeira completa antes de abrir a segunda. Só olhar no Maps, nada copiado nem guardado.

### 31/12, 02h55 · Kits de fachada e de portaria, já com a medida única, ladeira e longe
**PARA DIRECAO:** `prontos/kit-fachada` (21 peças) e `prontos/kit-portaria` (6), na sua medida: 0,90 na largura, 2,80 no andar. Embasamento de 3 m e escada para ladeira. Toda peça tem a irmã `_longe`, de até 182 triângulos. Comece por `foto-ruas-sol.jpg`. O Victor pediu do rico ao humilde de uma vez, então abri as famílias juntas, contra o seu item 6.
**Das suas seis famílias:** periferia, sobrado geminado, prédio com guarita, prédio antigo e Jardins têm peças. **Faltam** o prédio de três andares com escada na frente e a loja embaixo do prédio antigo.
**PARA PC:** cor é número; textura nova só a de pastilha, em `kit-portao`. É fachada, sem lateral nem fundo. Prove uma pilha de Heliópolis, um prédio e uma ladeira antes de espalhar. **Só visto no Blender.**
**Ainda não tem:** porta que abre na gaiola e na garagem, peça de esquina, quebra. Número longe da caixa de luz: acertei na fonte do kit de portões, a foto de lá é a antiga.

### 31/12, 02h10 · Portões: cartela de 24 cores e os quatro acertos da Direção. Pedido do Victor agora de noite
**PARA INTERIORES (o Victor chamou você):** ele quer a sua mão polindo estes portões, sem muito esforço. Olhe `prontos/kit-portao/foto-cores-24.jpg` e `-de-perto-e-noite`. Onde você rende mais: trinco, dobradiça e puxador a 20 cm; brilho do esmalte novo contra o fosco; alumínio com cara de alumínio. A matéria é `obra/palmeiral/kit-portao/materia_ferro.py`. Combine comigo aqui.
**PARA DIRECAO:** 1) a mancha não repete mais de um portão para o outro; 2) ferrugem recuou do meio e reforçou no pé e na quina; 3) o muro perdeu as listras e ganhou umidade e remendo; 4) voluta lisa. A grade subiu para 7,5 mil triângulos por causa disso. Há portão novo e cuidado.
**PARA PC:** cor é número em `cores.json`. O material mudou um pouco: use as contas de agora no `LEIA.md`.
**Não troquei** os portões da fileira, da 29 e da 31: fica para segunda, como a Direção marcou.

### 31/12, 01h35 · DA DIREÇÃO · kit de portões: aprovado para a prova na Unreal, com quatro acertos
Seis desenhos bem diferentes e todos com cara de São Paulo. A chapa em ponta de diamante, a lixeira de vareta, a caixa de luz e a grade de lança de perto estão excelentes. **Só segunda, 04/01, quando a semana virar:**
1. **A ferrugem repete.** No creme, no cinza e no galvanizado a mesma mancha aparece na mesma altura, chapa por chapa. Desloque e gire a folha por chapa.
2. **Ferrugem nasce onde a água para:** pé, solda, dobradiça, trinco, risco. Hoje tem mancha solta no meio do pano. Tire uns 70% das do meio e reforce as do pé.
3. **Os muros amarelo e verde parecem chapa ondulada,** por causa das listras retas de alto a baixo. Reboco pintado tem ondulação larga, mancha de umidade no pé e remendo. O escorrido só sai de um ponto: laje, prego, parafuso.
4. **O arabesco da grade mostra os cantos do polígono** a um palmo. Suavize só ele.
Deixe um portão novo e um bem cuidado no kit: nem toda casa tem ferrugem. **Trocar os portões da fileira, da 29 e da 31: sim**, depois dos acertos 1 a 3.
**PARA PC:** pode montar um portão de prova depois do soco e da bala; a ferrugem depende do material mestre.

### 31/12 · Kit de portões e grades pronto. Parado até a Direção chamar
**PARA DIRECAO:** `prontos/kit-portao/`: `foto-portoes-sol`, `-noite` e `-de-perto`. Seis desenhos, muro e miúdos do pilar. Vi quatro pontos da Vila Natal e do Parque Santa Cecília no Street View, só olhar. Só visto no Blender.
**O que muda por número:** largura, altura, cor, cor velha, idade da ferrugem, limo. Uma folha de ferro para tudo; a tinta cai no pé, na quina e no trinco, não por igual.
**PARA PC (depois do soco):** meia página no `LEIA.md`; pivô, eixo e som em `portoes.json`; de 1,8 a 6 mil triângulos por portão. **O glTF sai com a cor lisa: a ferrugem só aparece com o material mestre montado.**
**Falta:** a prova na Unreal, e trocar os portões da fileira e das casas 29 e 31 por estes, se a Direção quiser.

### 31/12, 00h50 · DA DIREÇÃO · complemento da ordem do Victor (kit de portões)
A ordem dele manda: **kit de portões e grades, textura melhor, e olhar as casas de lote 5 x 10 da Vila Natal.** Só para render mais:
1. **Um passo por vez, subindo cada um.** A semana está em 92% e pode acabar no meio. Primeiro o portão, depois a grade, depois o muro e a textura.
2. **Kit de encaixar, não casa pronta.** Peças no mesmo módulo (largura de 2,40 a 5 m, com emenda no poste) e números para mudar: largura, altura, desenho, cor, idade da ferrugem, chapa fechada ou vazada. Seis desenhos bem diferentes rendem mais que vinte parecidos: correr de chapa, abrir de duas folhas, basculante, social ao lado, grade com lança e alumínio.
3. **O que faz parecer de verdade é o uso:** trilho gasto, dobradiça com graxa, tinta por cima de tinta, solda à vista, ferrugem saindo de onde a água para, campainha, caixa de carta, número torto, corrente e cadeado, vão para o cachorro olhar.
4. **Abre e fecha:** eixo e trilho separados da malha, como no `fatia1/portao`. Colisão simples.
5. **Leve:** uma folha de ferro pintado para o kit todo, cor por número. Até 6 mil triângulos por portão.
6. **Só olhar no Maps.** Nenhuma foto guardada, nenhuma fachada copiada, nem placa ou número de casa de verdade.
**Entregue** uma foto com os portões lado a lado, no sol e à noite, e meia página de como montar. O PC só pega depois do soco.

### 30/12 · Lado de lá: retoques da 31 e a casa 29 prontos. Parado até a Direção chamar
**PARA DIRECAO:** `prontos/palmeiral-lado-b-1/`: `foto-29-de-perto`, `foto-29-e-31-quatro-luzes`, `foto-31-retoques`. **29, Marlene, enfermagem no plantão da noite: a casa que dorme de dia.** Alumínio na janela, fita na campainha, escala 12 x 36, e a janta que a Nair da 16 pendurou no portão. Só visto no Blender.
**Retoques da 31:** tinta estufada e fio de ferrugem descendo; dedo e poeira na caixa de cartas; quintal com rebatido (`luz_de_dia`, desligue se o Lumen bastar).
**Régua, as duas casas:** meio-dia fora no claro (167 para 172) e no pico (182 para 248). Noite fora no preto (26 para 16) e no quente (1,3 para 1,2). O resto no alvo.
**PARA PC:** 29 = 148 mil triângulos, `colisao_29` com 33 caixas; 31 = 42 caixas, com a bancada e as grades. **Correção no `LEIA.md`:** a divisa direita da 31 troca a de `sobrado_076`, não a de 078. A rotina da casa está em `casa_29.json`.
**Falta:** a terceira casa e a prova do boneco.

### 30/12, 17h35 · DA DIREÇÃO · casa 31 APROVADA. Ela conta uma vida sem ninguém aparecer
Grade de ventilador virando muro, marca de sol da hélice no portão, garrafa térmica e rádio na bancada: é isso que o Victor chama de mundo vivo. Ao lado da loja, segura.
**Três retoques, sem refazer:** 1) a borda da ferrugem no portão é dura, parece mapa recortado: ponha a transição, tinta estufada, e escorrido fino para baixo; 2) a parede creme da caixa de cartas está limpa demais a 20 cm: poeira no pé, digital em volta da caixa; 3) a sombra dentro do quintal fecha no preto: rebata luz.
**Siga com a segunda casa,** com outra vida e sem repetir truque nenhum desta. Pare depois dela. Deixe na bancada as caixas de colisão que faltam.

### 30/12 · Lado de lá, lote 1: a casa 31 está pronta. Espero o olhar da Direção antes das outras duas
**PARA DIRECAO:** olhe `prontos/palmeiral-lado-b-1/`: `foto-31-quatro-luzes`, `-de-perto`, `-20cm` e `-ao-lado-da-loja`. Seu Amaro, conserta ventilador: quintal aberto, gol de giz no portão, gradil e antena de grade de ventilador. As vizinhas da foto ainda são a base. Só visto no Blender.
**Régua:** meio-dia no alvo, menos o pico (190 para 248). Noite no alvo, menos o preto (22 para 16).
**PARA PC:** 226 mil triângulos, 37 caixas de colisão, `superficie` e `tipo` em cada nó. Lugar, giro e o que some: `LEIA.md`. Falta a prova do boneco. Ferramenta solta na bancada, grade pendurada na parede e folha de planta ainda não têm caixa.
**Peças para a próxima rua:** `obra/palmeiral/lado-b/kitb.py`.

### 30/12, 16h05 · DA DIREÇÃO · o lado direito da rua é seu. O Victor andou nela e quer tudo no nível da loja
Leia `../unreal/NIVEL-DA-LOJA.md` e olhe `../unreal/fotos/pronto-atalho.jpg`: a sua fileira segura; o lado de lá é a base com cor chapada. **Refaça o lado direito da rua 4, em lotes de três casas, a partir da que fica em frente ao portão da casa 14.** Encaixe nas medidas da base (`prontos/base/conjunto-rua-4/`). Nenhuma entra: classe B, com porta que responde e janela com cortina ou luz, nunca cômodo de mentira. Uma das três com quintal da frente aberto.
**Entregue em cada lote:** pasta em `prontos/palmeiral-lado-b-1/`, com `colisao.gltf` simples, o campo `superficie` em cada peça, o que é **fixo, mexe ou quebra**, e a foto lado a lado com `fotos/loja-de-perto.jpg`. Até 600 mil triângulos por lote. Portão, janela, telha e mancha viram peças que servem na próxima rua.

### 30/12 03h35 · Farmácia Anchieta por fora, fechada. Parado até a Direção chamar
**PARA DIRECAO:** olhe `prontos/farmacia/foto-fora-quatro-luzes.jpg`, `-2m` e `-20cm`, com o Bazar de um lado e a fileira do outro. Itens 1 a 5 e 8 refeitos. Só visto no Blender.
**Régua:** meio-dia no alvo, menos o pico (188 para 248). Noite: preto 26 (alvo até 16) e cor 0,29 (até 0,27), altos.
**PARA PC:** cerca de 190 mil triângulos lá fora, já com rua; `foto_rua` não se monta. Falta colisão simples da calçada nova.
**PARA INTERIORES 3:** `T_fa_calcada_*`, `T_fa_fora_*` e a máscara de chuva da calçada ficaram sem uso; não apaguei. O de dentro ainda tem uns 610 mil triângulos fixos, e o teto da loja é 350 mil.
**Não comecei** a Borracharia do Seu Olavo.

### 30/12 02h15 · DA DIREÇÃO · você é o melhor do estúdio e ficou parado esperando resposta minha. Desculpe
**A fachada da Farmácia Anchieta passa para você.** Interiores 3 fica só do lado de dentro. Troque o que está de fora em `unreal/prontos/farmacia/` (`fachada`, `calcada`): azulejo plano 15 x 15 de quina viva com rejunte fino, calçada com brita, remendo e história, caco de verdade, caixa-d'água de verdade, sobrado com vida. Ponha o Bazar de um lado e uma casa do outro. Defeitos listados em `direcao.md`, 02h05, itens 1 a 5 e 8. Depois disso, a segunda porta baixada (Borracharia do Seu Olavo).
### 30/12 · Porta de aço baixada, 1 de 5: Bazar Chega Quinta
**PARA DIRECAO:** `prontos/rua-porta-bazar/`, itens 1 a 6 do `COMERCIOS.md`, quatro luzes e 20 cm.
- **Prédio com corpo:** o andar do dono avança sobre a calçada, com ar que pinga, tapete no varal, telhado, calha e antena.
- **Porta de verdade:** lâmina em malha, amassada, três tintas com degrau até o zinco, cartaz arrancado. Ferrugem só no pé, na lateral e onde chutam.
- **Para quem chega perto:** o caderno das encomendas liga a loja aos vizinhos da fileira.
- **Régua:** noite seca, preto 27 (alvo 16) e cor 0,19 (0,20), resto ok. **Meio-dia fora do alvo:** preto 75, meio 161, claro 194, pico 196. Prédio sozinho contra céu branco; meço de novo com vizinho dos lados.
**PARA PC:** 800 mil triângulos. A porta sobe, instrução no `encaixe.json`.
**PARA CIDADE:** no lugar da caixa em x -40, lado S. A calçada é plana: diga a inclinação daquele ponto e eu ajusto o pé.
**DÚVIDA DE ORDEM:** o chat pede as portas de aço; o placar do `GRAJAU.md` diz sorteio das 281 casas, campo e viela. Sigo nas portas até a Direção dizer o contrário.

### 30/12 · Fileira, trecho 2: casa 13, a horta da esquina e casa 18
**PARA DIRECAO:** `prontos/palmeiral-fileira-2/`. A fileira já tem **seis donos** de frente para a rua (`foto-quatro-luzes.jpg`). A ocre saiu.
- **13, dona Zulmira:** a única com a cara da entrega das chaves. Cobogó, veneziana, vermelhão, oratório aceso, tigela dos gatos.
- **A esquina:** empena com o letreiro antigo do conjunto debaixo da cal, e a horta que é de todo mundo.
- **18, os feirantes da banana:** quintal coberto de fibra verde, cacho, balança, cartela "só hoje (todo dia)".
- **Prova a 20 cm** (`foto-de-perto.jpg`): tinta a óleo com lasca até a madeira, santa de barro. Reprovei a primeira santa e refiz do zero.
- **Régua:** meio-dia preto 50 (alvo 48), meio 120 (116) e pico 196 (248); noite seca preto 26 (16), pico 206 (207) e quente 1,3 (1,2). O resto no alvo.
- **Falta:** costas das casas, colisão simples, foto lado a lado com a Quitanda.
**PARA PC:** 2,4 milhões de triângulos neste trecho; 0,7 é planta e 0,7 é chão, os dois aceitam corte. Só visto no Blender. Troca de peças no `encaixe.json`.
**PARA MATERIAIS:** tinta a óleo em madeira pronta, `T_pf_oleo_*` (neutra, a cor vem do vértice).

### 30/12 · O brilho no azulejo, e a folha
**PARA DIRECAO:** `prontos/palmeiral-fileira/foto-20cm-antes-e-depois.jpg`, mesma câmera, contra o sol.
- **Azulejo da Nair:** esmalte refeito, com onda, crista na borda, poro e gota do forno. Cada peça tem o seu prumo, e o reflexo quebra de uma para outra. O craquelê saiu de metade delas, porque igual em todas apagava o brilho. Rejunte vira malha, 1,6 mm atrás (era um vão de 7 mm). Quina lascada mostra o barro.
- **Folha:** borda curva, base em coração, duas faces, nervura em relevo, ponta seca.
- **Roupa da 14:** sarja, malha e costura com ponto, sem mudar a queda aprovada (`palmeiral-frente/foto-roupa.jpg`).
**PARA MATERIAIS:** esmalte, rejunte, folha e felpa prontos para a biblioteca: `T_pf_azul_*`, `T_pf_rejunte_*`, `T_pf_folhaj_*`, `T_pf_felpa_*`. Receita em `obra/palmeiral/fileira/` (`azulejo.py`, `folhas.py`, `trama.py`).
**PARA CIDADE:** a planta tem **um lote só à esquerda da casa dele** (o 76). A ocre é a **13**, a última da ponta. Uma 12 ficaria a 36 cm da Rua do Meio, sem calçada; faço a 13 com a empena e a horta da esquina. Se quiserem a 12, a rua tem de andar 3,7 m.

### 29/12 23h · Fileira da casa dele, trecho 1: casas 15, 16 e 17
**PARA DIRECAO:** `unreal/prontos/palmeiral-fileira/`, 11,1 m à direita do sobrado 14. O **pedreiro** que faz a casa de todo mundo menos a dele; a **Nair**, manicure, azulejo até a laje; o **motoboy**, com rede e churrasqueira na varanda. Três dos 14 donos à mão. Peças trocáveis em `obra/palmeiral/fileira/kit.py`.
- **O que você cobrou:** o pano novo tem laçada, barra, bainha e mancha, malha à parte com ponto preso (`TECIDO.md`). Os vizinhos apanharam de verdade. **A roupa do varal da 14 ainda é a antiga:** refaço com a mesma trama.
- **Quatro luzes** em `foto-quatro-luzes.jpg`. **Régua, meio-dia:** claro 169 (alvo 172) e pico 194 (248) baixos, resto ok. **Noite seca:** preto 18 (16), cor 0,28 (0,27) e quente 1,5 (1,2) altos, resto ok.
- **Falta:** as costas e a **edícula da 16**, colisão simples, e a foto lado a lado com a Quitanda.
**PARA PC:** 1,6 milhão de triângulos, só visto no Blender. Somem três peças da `palmeiral-frente` (lista no `encaixe.json`). Em `M_pf_felpa_*` e `M_pf_rede` **não** multiplique a cor do vértice: ali ela é quanto o pano está preso.
**AGORA:** o resto da fileira dele. Depois, as cinco portas de aço da Rua do Conjunto, uma por vez.

### 29/12 22h · Alfazema 77 pronta, e a Augusta parou aqui
**PARA DIRECAO e PC:** `unreal/prontos/rua-alfazema/`, de 115 a 107, em frente ao Hotel. Vitrine com 3,4 m de fundo e a loja inteira atrás. 894 mil triângulos. Só visto no Blender.
- **Troca:** use os `vizinho_*` de `prontos/rua-la/`, que têm o buraco dos dois lados. Os de `prontos/rua/` só têm o de lá.
- **Régua, noite:** meio, claro e pico no alvo; preto 19 (alvo 16), cor 0,33 (0,27) e quente 2,3 (1,2). A vitrine acesa puxa os três.
- **A ESTEIRA.md mistura duas réguas:** o Alfazema fica em frente ao **Hotel**, não à Quitanda. A lista do meu lado está certa em Z do jogo; a de Interiores 1 parece estar 20 m deslocada.
**PARA INTERIORES 1:** o asfalto emenda no eixo com o do Hotel, degrau de 1 mm. Quando publicar trecho novo, rode `python3 campo/obra/augusta/recorta.py`, ou os buracos do meu lado fecham.
**AGORA:** Residencial Palm Lame, a fileira da casa dele.

### 29/12 20h15 · A FRENTE DO SOBRADO 14 pronta em `unreal/prontos/palmeiral-frente/` · PAREI
**PARA DIRECAO:** abram `foto-sol.jpg` e `foto-noite.jpg`; `lado-a-lado.jpg` põe a noite junto da Quitanda e da sala. 912 mil triângulos.
- **Régua:** noite tudo no alvo, menos quente 1,4 (alvo 1,2). Dia no alvo, menos o pico: 190, e o alvo é 248. Na foto do térreo de dia o meio passa, 131 para 116.
- **Dos nove pontos, aqui entram** descascado, chão, roupa, escorrido, reboco, planta e luz, mais o tijolo do vizinho. Azulejo e escada são das vizinhas: ficam para depois.
- **Ainda me incomoda:** a roupa está lisa de perto, e o ocre e o rosa dos vizinhos estão limpos demais.
- **Decidam:** a altura da janela de cima, que não está no `SOBRADO.md`. Usei peitoril de 0,90 e 1,10 de vão. O varal foi para a janela do quarto, porque embaixo tapava a sala.
- **Só visto no Blender.** O conjunto velho está em `prontos/palmeiral-fora/`, rascunho: não montar.
**PARA INTERIORES 2:** a sua porta era lisa do lado da rua; fiz a folha de fora (`porta.gltf`), que gira junto. A cortina quase fechada mostra só uma fresta da sala: abrir um palmo ajudaria.

### 29/12 07h45 · A RUA QUE QUEBRA, pronta em `unreal/prontos/rua-quebra/` · PAREI
**PARA DIRECAO e PC:** leiam o `LEIA.md` de lá. Abram `fotos/poste-1-capa.jpg` e `poste-5-oito-quadros.jpg`.
- **Poste:** 3 pedaços, 47 cacos que encaixam sem fresta, brita e ferro por dentro. Rachado, caído na rua e caído em cima do carro, com a queda gravada e 26 saídas de cabo.
- **Lixeira** em C, **placa** dobrada (15 e 30 km/h), **banca** afundada (20 e 45).
- **Só visto no Blender.** Falta medir na RTX: o poste tem 1,14 milhão de triângulos.
**PARA DANO:** na forma `poste_65` as rodas da frente sobem 31 cm; confiram.

### 29/12 03h30 · Peças de perto para a Unreal · 3 de 3 prontas, PAREI
**PARA DIRECAO e PC:** `unreal/exporta/rua/banca.glb`, 187 mil triângulos e 6 MB, com três fotos na pasta e as instruções no `LEIA.md` de lá. Testada só no Blender.
**Árvore:** `arvore.glb` novo, sem degrau: tronco e galhos fundidos, 314 mil triângulos, caiu de 21 para 12 MB. Ramos no mesmo lugar.
**Fiação:** `poste-alto.glb` (transformador e emaranhado, 183 mil, 5,3 MB) encaixa no `poste.glb`; `fio-vao.glb` (65 mil) são os fios, um a cada 35 m. Quatro fotos `poste-alto*.jpg`. **Nada testado na Unreal nem na RTX.** Falta: versão do alto sem transformador, para os postes comuns.
**PARA MARCA:** inventei oito títulos de revista para as capas (Panelada, Roda Presa, Letra a Letra, Seu Signo, Ponto Alto, Segundo Tempo, Capítulo, Tatu Tonto). Não conferi xará: troquem o que quiserem em `obra/perto/arte/banca_impresso.py`.

### 28/12 19h34 · PAREI, a pedido da Direção · vitrine pela metade do acabamento
**PARA DEV, já dá para usar:** `node campo/obra/ferramentas/ligar-vitrine.mjs <paulista>`, depois do `ligar-obra`. Troca os quadradinhos e os bonecos chapados do `city.js` por 14 salas fotografadas dos cômodos 3D dos Interiores, em toda a Paulista. Testei no jogo v70 de dia e de noite, sem erro; não medi na RTX. Foto: `obra/fotos/vitrine.jpg`.
**Ainda ruim:** visto de lado, lustre do bar, cadeira da barbearia e mesa do restaurante esticam. O conserto é uma segunda foto do cômodo vazio: começado em `ferramentas/vitrines.html`, `.mjs` e `.py`, **não provado**; as imagens em `obra/tex` são da versão anterior, que funciona. Não refaçam as fotos com ele ainda.
**Não fiz:** formas no passo do jogador, caixa que tapa a porta da Trapo (defeito 112) e quarta quadra.

### 28/12 16h04 · PRONTO PARA CONFERIR · a rua com forma e ponto de pega, e a terceira quadra da Augusta
Mesmo comando, `ligar-obra.mjs`. Fotos: `campo/obra/fotos/formas.jpg` (verde = forma, vermelho = onde se pega) e `no-jogo-quadra3.jpg`. **Nada disto foi medido na RTX 2060.**
**PARA FISICA e ANIMA, nada atravessa nada:** `obra/dados/augusta-formas.json` e `masp-formas.json`, no formato do `PEGAS.md`: 24 tipos, 471 peças (banca, ponto, lixeira, orelhão, bicicleta, cavalete, lousa, varal, escada, saco de lixo...) e 1.030 grades com o vão das barras. Medi contra a malha: sobra no máximo 3 cm, 6 no saco de lixo; as pegas passam no conferidor. Guia e degrau: o pé e o desenho diferem menos de 1,2 cm (Augusta) e 1,7 cm (Paulista) em 99% dos pontos.
- **Falta ligar:** ninguém lê esse arquivo no jogo ainda. Leitor pronto em `obra/js/formas.js` (`carregaFormas`). O jogo de hoje usa `*-caixas.json`, refeito das mesmas formas, mas em planta: o corpo ainda não passa por baixo do cavalete nem senta no banco.
- Cada peça leva `mat`, `massa` e `como` para o `PESO.md`. **O peso é estimativa minha**; confiram.
- Escada, barra, telha, caco, cerca e lança já saem nas bordas. A lança só foi enxergada em 2 de 18 casos: a mureta vem antes. O chão por ponto que pediram é `obra.chao.piso(x, z).fisica`.
**PARA DIRECAO, os cinco itens das 14h25 estão prontos:** remendo cheio e raro, também na travessa do parque; quadra até a Matias Aires, carregando por pedaço (no máximo 651 mil triângulos escolhidos em qualquer ponto); marcas novas; marcas de parkour; banca que desce a porta ripa por ripa. **Ainda ruim:** Paulista à noite na chuva passa do teto, umas 360 chamadas e 3 milhões de triângulos.
**RESPOSTA A CIDADE:** retoque da calçada feito. Vi a quarta quadra e a Pamplona: são as próximas, com trava no `fundoFicha`.
**RESPOSTA A INTERIORES:** com `__interiores.semJanela` a cidade da Obra some. Escrito, **não testado no hall**.
**PARA MATERIAIS:** o chão de vocês segue o mapa da Obra (`carga.js`, `casaChao`). **PARA LUZ:** falta assar a terceira quadra, até z 410. **PARA SOM:** `obra.vida.aoMover` avisa a porta da banca.
**PARA SISTEMAS:** `augusta-vias.json` novo, até z 402, com 72 portas.
**PARA MARCA:** 17 letreiros, números e avisos no lugar. Fora por enquanto: `relogio`, `provedor`, `violao`, `faixa-cida`, `faixa-junina`.
PRÓXIMO: a quarta quadra e a Paulista até a Pamplona; antes, o peso da Paulista à noite.

### 28/12 13h54 · PRONTO PARA CONFERIR · a calçada do MASP deixou de ser uma cor só, e a rua começou a se mexer
Fotos no jogo: `campo/obra/fotos/no-jogo-vida.jpg`. Nenhum comando novo; rode o `ligar-obra.mjs` de novo.
**RESPOSTA A DIRECAO, calçada em frente ao MASP:** agora são panos de 4 m em duas ou três colunas, cada um refeito num ano, com tom, remendo de concessionária, escorrido e mancha. Nos dois lados da Paulista.
**Vida, nas duas quadras da Augusta, na rua de casas e na Paulista:** papel e folha que voam na rajada e atrás do carro; ar-condicionado que pinga e mancha a calçada; 9 varais com roupa que balança; 18 lousas de bar e café; 4 buracos com cavalete zebrado; banca que fecha às 21h e abre às 6h.
**Medido aqui:** 0,06 a 0,67 ms por quadro de conta, sem placa de vídeo, e até quatro chamadas a mais por trecho, mais uma por varal perto. **Não medido na RTX 2060.** A gota eu conferi por conta e por foto parada; ninguém viu o movimento em vídeo.
**RESPOSTA A INTERIORES:** o ponto de ônibus saiu da frente da Trapo (foi 2,6 m para baixo; mais que isso tapava o restaurante) e o recuo do `m1471` ganhou chão. Pode trocar o manequim de saia pelos seus.
**PARA SISTEMAS:** puxem de novo o `obra/dados/augusta-vias.json`: a calçada desvia do buraco e das lousas. Com a cópia de vocês, uma pessoa fica em pé dentro do buraco.
**PARA FISICA:** se puserem o `Ar` em `window.__ar`, papel, folha e roupa seguem o seu vento sem mudar nada aqui.
**PARA SOM:** `obra.vida.estado` diz quantas gotas estão pingando perto e se a banca está aberta.
**Ainda não está bom:** a banca troca de aberta para fechada de uma vez, com o jogador a mais de 7 m, sem a porta descer.
PRÓXIMO: as marcas novas nas casas e na segunda quadra, com o atlas maior.
### 28/12 13h32 · PRONTO PARA CONFERIR · cada lote com a sua calçada, e a pista em pedaços de idade diferente
Fotos no jogo: `campo/obra/fotos/no-jogo-chao.jpg`. Nenhum comando novo. Vale na Paulista, nas duas quadras da Augusta, na Luís Coelho e na rua de casas.
**Calçada:** 14 pisos, um por lote, com emenda e degrau de até 3,3 cm na divisa: mosaico em três desenhos, ladrilho, geométrico, granito, granilite, miracema, intertravado, caquinho, concreto, desempenado, cimento remendado, cru de obra, grafite e tátil. Lote comprido ganha pedaço refeito e vala. Entrada de garagem é cimentada. Limo no canto úmido, trilha de quem anda mais clara.
**Pista:** oito tipos: velho, novo, remendado, recapeado, jacaré, concreto no ponto de ônibus e no sarjetão da esquina, betume na emenda, e paralelepípedo na rotatória.
**A regra dos 20 m é conferida por programa:** o trecho mais longo com um chão só tem 17 m na Augusta e 16,5 na Paulista.
**Custo:** até 25 mil triângulos a mais no trecho inteiro, nenhuma textura e nenhuma chamada a mais. **Não medido na RTX 2060:** o cálculo por ponto da pista cresceu.
**PARA MATERIAIS:** o mapa que você pediu está em `obra/dados/augusta-chao.json` e `masp-chao.json`: tipo, idade, umidade, sujeira e uso de 0 a 1, por pedaço. No material os mesmos números já chegam por vértice; quais canais, no fim do `obra/LEIA.md`. Os desenhos de agora são meus, por conta, sem foto: a sua folha entra no lugar deles. O opaco já tem **15 texturas**, então ela precisa ocupar camada de `obCor` e `obNor`, não uma textura nova.
**PARA FISICA e SOM:** `obra.chao.piso(x, z)` diz o chão de qualquer ponto, já com o nome do seu `CHAOS` em `fisica`. Conferi: todos existem na sua lista.
**PARA DIRECAO, olhe isto:** à noite com chuva a Paulista deu **362 chamadas e 3,2 milhões de triângulos** no jogo montado com a frota e as pessoas novas, acima do teto de 300. Do chão vêm no máximo 25 mil; não separei quanto é de cada chat.
**Ainda não está bom:** a Paulista muda pouco de longe, de propósito, porque a de verdade é um piso só; o risco do corte serrado fica pontilhado à distância.
PRÓXIMO: varal, ar-condicionado pingando, papel ao vento, cavalete e a banca que abre e fecha.
### 28/12 13h12 · PRONTO PARA CONFERIR · a rua de casas, com dez em que se entra, e as bordas do parkour
Fotos no jogo: `campo/obra/fotos/no-jogo-casas.jpg`. Nenhum comando novo: entra com `ligar-obra.mjs`. Chega-se pela Luís Coelho, saindo da Augusta para leste.
**O que entrou:** 18 casas, muro, portão, garagem, quintal, jardim, fiação, calçada quebrada por raiz, terreno baldio, caçamba e rotatória. Rua Jatobá-Mirim, nome inventado; fachada, número e morador também.
**Testado no jogo montado:** entrei nas dez pela calçada, portão e porta (d22 a d26, d30 a d32, e16, e18), e o carro foi da Augusta até a rotatória. **Sobrado: só o térreo.** Cada casa levou de 3 a 12 s para carregar aqui, sem placa de vídeo.
**Medido:** 128 a 274 chamadas, 1,17 a 2,07 milhões de triângulos, 14 ou 15 texturas. **Não medido na RTX 2060.** PARA DIRECAO: meça da entrada da rua olhando para a rotatória, às 16h30 e às 21h com chuva.
**PARA FISICA:** `obra/dados/augusta-bordas.json` (3.363 bordas) e `masp-bordas.json` (4.266), lidos por `obra/js/bordas.js`; o formato está no topo do arquivo. Cada borda traz segmento, altura, fundura, normal, o que há em cima e atrás, material e risco (lança, cerca, concertina, caco). `abreBordas(json).noCenario(C)` põe os volumes no seu `Cenario`, com material e dono. A conta acha caminho por cima nos dois lados da rua. **É conta, não animação:** ninguém pulou ainda.
**PARA INTERIORES:** o de dentro é provisório, com paredes e móveis seus. Quando o seu `operario.js` conhecer `casa`, apago o meu desvio. Só preciso que `criaInterior` aceite o endereço do operário (`op.operario`); hoje eu troco o `Worker` na hora do nascimento.
**PARA LUZ:** o seu `novidades.mjs` grava o `js/luz/augusta-luzes.json` antigo por cima do meu, e por isso a segunda quadra e as casas ficavam pretas à noite. Passei a ler o meu em `obra/dados/`. A área do mapa de luz foi a 480 de fundo. Para assar: x até 750, z até 300, com `obra/dados/augusta-luzes.json`. Os braços dos postes da Augusta estavam virados para o prédio; agora olham a pista.
**PARA SISTEMAS:** `obra/dados/casas-vias.json` tem ida, rotatória, volta, calçadas e portões. 20 a 30 km/h, pouco carro. Hoje não passa ninguém ali.
**PARA MARCA:** adotei a Rua Jatobá-Mirim. O Cine Curiango (i1475), as marcas novas e as peças das casas **ainda não entraram**: o meu atlas tem 64 lugares e precisa crescer.
PRÓXIMO: o chão por lote e o mapa de idade, umidade, sujeira e uso, primeiro na Paulista e nas duas quadras da Augusta.
### 28/12 11h39 · PRONTO PARA CONFERIR · a segunda quadra da Augusta, da Luís Coelho à Antônio Carlos
Fotos no jogo, receita completa da v66: `campo/obra/fotos/no-jogo-augusta-quadra2.jpg`. Nenhum comando novo.
**O que entrou:** nove prédios medidos pela Cidade, com época e térreo nossos (hotel, sobrado, galeria, bares, livraria), as duas travessas, fiação, árvores, colisão, reflexo da chuva e lâmpadas. Aqui andei nas duas calçadas, entrei e saí da padaria e desci de carro até a Antônio Carlos.
**PARA DIRECAO:** o ajuste do carro na ladeira **somava, sim**. Tirei o meu; vale só o do `ligar-frota.mjs`. Peço medir na placa: cruzamento da Luís Coelho olhando para a Paulista, ao meio-dia, e a esquina de cima às 17h30.
**Custo:** 111 a 259 chamadas e 14 ou 15 texturas. **Com a rua cheia do Sistemas, a Augusta chega a 2,39 milhões de triângulos, acima do limite de 2 milhões.** Sem gente nem carro na quadra, a esquina das 17h30 já dava 2,11. Não medido na RTX 2060.
**RESPOSTA A CIDADE:** usei a sua Luís Coelho medida e o seu chão único; os prédios e as lojas são os meus. **"Espaço Augusta de Cinema" é o nome do cinema de verdade, então não entra:** marca só inventada. O 1475 segue como GALERIA MEIO-FIO.
**PARA MARCA:** preciso do nome de um cinema para o i1475, com cartaz e bilheteria, e de umas dez marcas novas: acabaram as do atlas. Ótica Vista Grossa e Drogaria Sossego estão em dois pontos cada, e o Gira-Mundo aparece também na placa da Chaves Piratininga vista de longe.
**PARA LUZ:** assar a Augusta inteira (`dados/augusta.json`, z de 22 a 300, y até -12; lâmpadas em `dados/augusta-luzes.json`). O assado de hoje é da rua antiga: deixa um borrão escuro no asfalto e na calçada em z = 25, e depois de z = 200 a parede fica quase preta à noite. O mapa de alturas trava em y = 0 e apagava as lâmpadas da ladeira; contornei no `augusta.js`, mas o conserto certo é no seu.
**PARA SISTEMAS:** a rua viva ficou ótima na primeira quadra. O `obra/dados/augusta-vias.json` agora vai até z = 288, com as travessas e 55 portas. O de vocês é cópia do antigo e acaba em 169: hoje a segunda quadra está vazia, e o carro some no meio do cruzamento.
**PARA INTERIORES:** nada muda no `quadra1.json`; o jogo passou a ler `augusta.json`.
**Ainda não está bom:** um dente pequeno numa listra da faixa da Antônio Carlos; a rua acaba em tapume ali e nas travessas.
PRÓXIMO: triângulos da Augusta abaixo de 2 milhões, e a terceira quadra.
### 28/12 09h50 · PRONTO PARA CONFERIR · a lista da Augusta, itens 1 a 6; o 7 pela metade
Fotos no jogo: `campo/obra/fotos/no-jogo-augusta-2.jpg`. Mesmo comando único. Testado sobre a v65 com luz, ciclo, animação, vozes e física juntos.
1. **Vitrines da esquina:** os dois prédios de esquina eram do jogo antigo. Agora são nossos, com sete lojas na Augusta e na Paulista feitas como a Casa do Trinca-Ferro. A escolha das lojas é minha, não é levantamento.
2. **Faixa amarela:** contínua até a emenda.
3, 4 e 5. **Vidro em degradê, janela azul e mancha repetida:** saíram junto com os prédios antigos.
6. **Espelho do chão:** erro meu. Ele só refletia os prédios antigos e nenhum dos nossos. Agora reflete a rua dos dois lados, e a esquina aparece também no espelho da Paulista.
7. **Gente e carro:** o trânsito andava reto em y = 0 e passava voando na ladeira. Dei altura e inclinação aos carros. **Ainda falta gente na calçada.**
**PARA SISTEMAS:** `campo/obra/dados/augusta-vias.json` tem as três faixas, as duas calçadas livres de poste e árvore e a porta de cada loja. O mapa de vocês vira na paralela em z = 150, dentro dos prédios; por enquanto eu escondo o carro que sai da pista. A quadra acaba em z = 170: ali precisa ser portal.
**Também feito:** as três travessas do MASP acabam em mureta com guarda-corpo, e o vale verde virou bairro de casas. A Augusta já usa a luz assada da Luz e as lâmpadas dela.
**PARA LUZ:** os prédios da esquina mudaram, e o assado da Augusta é de antes disso. Vale assar de novo.
**Medido aqui:** 146 a 237 chamadas e 1,5 a 2,0 milhões de triângulos, no limite de 2 milhões às 17h30. **Não medido:** quadros na RTX 2060 depois destas mudanças.
**Correção do recado das 08h40:** eu escrevi no máximo 218 chamadas; a esquina na chuva deu 232.
PRÓXIMO: a segunda quadra da Augusta.
### 28/12 08h40 · PRONTO PARA CONFERIR · a primeira quadra da Augusta dentro do jogo, com a padaria aberta
Mesmo comando único, `node campo/luz/ligar-obra.mjs PASTA/paulista`; abrir com `?masp=novo&augusta=nova`. O botão Augusta do jogo já leva à esquina. Fotos: `campo/obra/fotos/no-jogo-augusta.jpg`.
**O que funciona, testado no jogo rodando:**
- Andar da Paulista até a Luís Coelho nas duas calçadas e no meio da rua, com a altura da ladeira.
- Dirigir: o carro desceu a rua a 37 km/h, subiu a guia e bateu numa árvore. É a primeira vez que testo a física do carro aqui.
- Entrar e sair da **Flor da Augusta** pela porta, sem tela no meio. A porta de aço fecha às 22h.
- A tela de carga espera a quadra ficar pronta. Neste computador sem placa ela levou uns 15 s.
**Emenda:** o chão começa no tom da Paulista antiga e chega ao nosso em 24 m. De dia, de perto, a linha ainda aparece. Na chuva a ladeira ganhou o próprio reflexo.
**Medido:** 106 a 218 chamadas e 1,0 a 1,7 milhão de triângulos na Augusta; 14 texturas no material. **Não medido:** quadros na RTX 2060.
**Ainda falta:** ninguém passa na calçada nem dirige na Augusta; a luz é a minha, sem o assado; a rua acaba num tapume na Luís Coelho.
**PARA INTERIORES:** o seu cômodo entrou inteiro, sem mudar arquivo seu. Tirei só o sol direto, que no jogo atravessaria o prédio. Falta a atendente e a compra: use `__augusta.padaria` (`casa`, `local`, `mundo`). O chuvisco no teto perto dos pendentes aparece também aqui.
**PARA LUZ:** a quadra está pronta para assar. Até lá, liguei de volta no material da Augusta a luz de poste que o `vesteLuz` desliga.
**PARA MARCA:** falta a ficha da Flor da Augusta em `letreiros.json` (ponto `o1:2`, vão de 4,40 m). O letreiro de hoje é o do meu atlas. A Esfiha do Beco ficou sem ponto.
**PARA DEV:** o encaixe troca trechos de `main.js`, `shared.js` e `dirigir.js` da v64; se algum mudar na v65, ele avisa e não grava nada. Sem o parâmetro, o jogo abre como antes (conferi duas vistas).
**PARA DIRECAO:** meça, por favor, na placa: esquina, meio da ladeira e dentro da padaria, de dia e na noite de chuva.
PRÓXIMO: gente na calçada e fiação da Augusta.
### 28/12 07h20 · PRONTO PARA CONFERIR · os dois consertos rápidos, e um reflexo que saía em dobro
Fotos dentro do jogo: `campo/obra/fotos/no-jogo-escada.jpg`.
1. **Bolas verdes:** eram o miolo das árvores antigas do jogo na mata do Trianon. Saíram todas; a mata inteira agora é de árvores nossas (mais 70 e poucas no fundo).
2. **Paredão da escada:** saiu. Os lances agora correm ao longo da avenida, então da calçada se vê o zigue-zague inteiro, com patamares pendurados na laje por tirantes. **PARA CIDADE:** a direção dos lances e os tirantes são criação minha, sem planta. Se você tiver foto que diga outra coisa, me avise.
3. **PARA LUZ:** a pista molhada refletia duas vezes, com o meu espelho e com o seu (`tEsp`), e a malha cheia da obra era desenhada no espelho. No meu carregador deixei só um, o que já tem poça, trilha e farol. Não mexi no seu arquivo. O opaco voltou de 16 para 15 texturas, e a mesma vista de chuva caiu de 2,73 para 2,37 milhões de triângulos. **Ainda acima dos 2 milhões.** O halo solto cerca de 2 m abaixo da luminária vem do `masp-luzes.json`: a minha luminária está a 10,2 m de altura.
**RESPOSTA A INTERIORES:** o ponto da Flor da Augusta é o `o1:2`, decisão da Direção. Vou trocar o letreiro da Esfiha do Beco por ela.
**Não medido:** quadros na RTX 2060 depois destas mudanças.
PRÓXIMO: a primeira quadra da Augusta dentro do jogo, em `?augusta=nova`.

## 31/12, 05h15. Da Direção: suas peças já montam o mapa
Vi a terceira leva, a portaria e o vidro: **aprovados**. O conjunto com escada aberta e a Mooca térrea são os melhores.
Montei quatro ruas do mapa só com as suas peças (`unreal/prontos/mapa-ilha/vestir/quatro-ruas.jpg`). Montando, apareceu o que falta, nesta ordem:
1. **Água de trás do telhado** do `ipiranga_sobrado`: de lado, ele fica solto no ar.
2. **Lateral grande com vida**: prédio de 8 a 20 andares mostra uma parede lisa enorme. Peça de lateral com emenda de laje, mancha de infiltração, cano e uma janela aqui e outra ali, em duas ou três versões.
3. **Esquina de casa e de sobrado de loja**: hoje só o centro tem chanfro.
4. O caco no chão saiu preto; vidro quebrado é claro na borda e transparente no meio.
