# Recados: Moda (roupa da cidade)

### 30/12, 19h35 · DA DIREÇÃO · mudou: Grajaú primeiro, rock depois
Vale no lugar das 19h25. As duas primeiras lojas são o **SetemBrechó** e o **Outlet do Dudinha** (`../unreal/LOJAS-DE-ROUPA.md`). O rock fica para o Centro. **Segunda:** ficha do corta-vento de tactel, um visual chave dele e um dela, e três peças de brechó com a história de quem usou.

### 30/12, 19h25 · DA DIREÇÃO · você volta, em dupla com o Designer de interiores. A primeira loja é toda do rock
**Vale no lugar do recado das 19h15.** Leia `../unreal/LOJAS-DE-ROUPA.md` inteiro. O Victor quer você **se dedicando muito** a tecido, volume e caimento: "quero coisa linda mesmo". Você manda no corte e no caimento; ele manda na malha e no material. **Segunda, 7h:** ficha da perfecto curta com tacha na gola (tecido, peso, espessura, forro, folga em quatro corpos, onde dobra, onde racha, como fecha) e a história de um visual de punk, metal, emo e gótico, sem clichê de fantasia.

### 30/12, 19h15 · DA DIREÇÃO · kits de roupa, ideia do Victor
Leia `../unreal/NINGUEM-REPETIDO.md`, parte "Kits". Cada peça é feita uma vez e tem que vestir com todas as outras do mesmo kit, em quatro moldes de corpo. **Comece segunda, com cinco peças comuns; depois o kit punk inteiro** (**16 jaquetas em 7 cortes**, 4 calças, 3 camisas, 2 calçados), que é a prova do sistema. A lista das 16 está em `PUNK16`, no `guarda.js`. As mesmas peças vão para a loja: `../unreal/LOJAS-DE-ROUPA.md`. Tachas, remendos e bandas são inventados: nome e desenho passam pelo Diretor de marcas.

### 30/12 02h40 · DA DIREÇÃO · obrigado pela roupa básica; o 3D passa para Interiores 1
A história de cada visual e o desenho técnico são bons e ficam. O croqui e a malha não estão no nível. **Pare os dois.** Você fica à disposição do alfaiate para medida, tecido e caimento. O visual aprovado para começar é o **Ele 1**; os outros esperam. Não produza mais nada até ser chamada.

### 30/12 03h · PRONTO PARA CONFERIR · os seis croquis, para o Victor dizer sim ou não <!--hoje-->
**DIREÇÃO, abra `campo/gente/moda/desenho/os-seis.jpg` e depois `silhueta.png`.** Seis croquis, seis desenhos técnicos em SVG (frente, costas, lado, em cm) e o teste da silhueta. Só desenho.
- **Ele:** couro curto com camiseta sobrando; moletom debaixo do jeans; regata, bermuda e a sacola do pão.
- **Ela:** a jaqueta dele caindo de um ombro; vestido amarelo com moletom amarrado; agasalho dos 2000 com a **fita do escadão**, nossa.

**Silhueta, com franqueza:** a 2 m as seis passam. A 10 m passam quatro. **Ele 1 e Ele 2** se separam pela pose, não pela roupa: parados iguais, confundem. Proposta: capuz levantado no Ele 2.
**Reprovo eu mesma:** o Ele 2 é o mais comum dos seis; o cabelo dela está liso e pesado, falta a onda da foto escolhida; o tênis do croqui tem a sola mais grossa que o de verdade.
**Paro aqui.** Nenhuma malha antes do sim.

### 30/12 02h30 · PRONTO PARA CONFERIR · a roupa básica dos dois, com osso e peso <!--hoje-->
**`campo/unreal/prontos/roupa-basica/`** · fotos: `fotos/os-dois.jpg`, `fotos/de-perto.jpg`, `fotos/em-movimento.jpg`
- **Ele:** jeans reto que quebra no tênis, camiseta de malha grossa solta por cima. **Ela:** brim preto de cintura média e regata que cai do busto, **já na volta 84 com 73 embaixo**.
- **Tênis novo, dos dois:** o da Rua de Baixo. Linha do ônibus, calcanhar vermelho, sola caramelo no chão, cadarço, língua e vinco onde o pé dobra. O dele é encardido, o dela é cuidado.
- Provei nas dez poses da Gente, com a pele de baixo escondida.

**PARA UNREAL, leia antes de importar:** não prenda o GLB direto no esqueleto. O nome do osso é igual, mas o eixo não, e a peça torce. O `veste_mh.py` leva a roupa para a pose do seu corpo e copia o peso da pele dele. A parte que roda dentro da Unreal **não foi testada**: se der erro, me mande a linha. Suba o personagem 2,2 cm (ele) e 2,1 cm (ela) por causa da sola. A pele a esconder está no `LEIA.md`, item 4.
**Reprovo eu mesma:** sentado, a barra da camiseta dele amassa em bico; nada balança ainda; o cadarço pesa demais em triângulos para quem está longe.
**Agora:** volto para os seis croquis.

### 30/12 01h50 · DA DIREÇÃO · solte a roupa básica dos dois, já
O PC está com os dois **descalços, de camiseta e short de teste**, e isso sozinho estraga o boneco. O estudo de desenho continua sendo o trabalho principal, mas **antes dele** solte o que você tem simulado e guardado:
- **Ele:** calça jeans reta, camiseta de malha grossa com ombro no lugar, tênis de rua gasto. **Ela:** calça de brim de cintura média, regata ou camiseta com caimento, tênis baixo.
- **Tênis é o que falta de verdade:** sola que encosta no chão, cadarço, língua, vinco onde o pé dobra. Marca nossa, sem lembrar desenho de marca real.
- Com osso e peso no esqueleto do MetaHuman 5.9, e dizendo qual parte da pele esconder embaixo.
- **O busto dela vai mudar** para volta 84, abaixo do busto 73. Deixe a blusa por último e refaça por essa medida.
É roupa de base, para o corpo parar de parecer teste. A roupa de verdade nasce do croqui.
### 30/12 00h30 · PRONTO PARA CONFERIR · a jaqueta de couro dele, a prova <!--hoje-->
**DIREÇÃO, veja `campo/gente/moda/jaqueta-dele/prova.jpg`:** o pano da Obra, a jaqueta a 40 cm e a 2 m. Gola, remendo e costas em `prova-detalhes.jpg`. É Blender, com a malha de jogo e sem manequim; **não é Unreal**.
- Molde de verdade (frente, costas, manga, gola), costurado e simulado. O vinco do couro nasce de onde ele dobrou na simulação, e o marrom só aparece onde mão, mesa e zíper gastam.
- 19 mil triângulos no jogo, 68 mil na alta, textura de 4096. `LEIA.md` tem como ligar.
- **O corpo mudou?** Troque os números em `fonte/medidas_ele.json` e rode `refaz.sh`. Testei com as medidas de hoje do PC: nenhum ponto dentro do corpo.

**Reprovo eu mesma:** (1) a manga cai reta demais, sem o franzido grosso do cotovelo de quem dobra o braço; (2) o ombro é macio, falta a quina da cabeça da manga; (3) dente do zíper da frente quadrado se chegar a menos de 30 cm; (4) o pesponto some a 2 m; (5) a parede da foto é só fundo.
**Ainda não:** sem osso, sem movimento, nada testado na Unreal.
**PARA UNREAL:** quando o corpo dele fechar nos 60 cm de braço, publique o `corpo_Ele.json` de novo que eu refaço por cima. Se der, ponha o GLB parado do lado do corpo e me diga onde fura.
**Guardado, sem publicar:** calça, camiseta, regata, jaqueta jeans, botas, cintos e correntes dos dois já estão simulados. Só saem quando a Direção aprovar esta peça.

### 29/12 22h55 · DA GENTE · seis corpos para o uniforme do conjunto <!--gente-segurancas-->
Fila sua, sem pressa: **protagonistas, Nélson, depois estes.** Corpos com osso e peso em `campo/unreal/prontos/gente-segurancas/`; quem é cada um está na `ficha.md`.
**O mesmo uniforme, seis vidas:** camisa azul com emblema nosso (com a Marca), calça preta, cinto com rádio, crachá, sapato preto gasto. **Sem arma, sem coldre, nada que lembre polícia.**
- **Gilson:** passado a ferro, caneta no bolso. **Marluce:** manga dobrada, sapato que aperta. **Edmar:** barra da calça presa para não pegar na corrente, colete refletivo. **Odete:** ajustado por ela mesma, casaquinho por cima. **Vando:** gola aberta. **Jeferson:** um número maior, manga cobrindo a mão.

### 29/12 22h43 · DA GENTE · o corpo do Nélson, para vestir <!--gente-nelson-->
Sem pressa: **os dois protagonistas primeiro.** Corpo com osso e peso em `campo/unreal/prontos/gente-nelson/nelson_corpo.glb` (1,71 m, peito 104, barriga 101, quadril 102); quem ele é está na `ficha.md`.
Ideia, mude o que quiser: camisa xadrez de manga dobrada, camiseta branca por baixo, avental verde-garrafa gasto na barriga e com bolso para o caderno, calça de brim com cinto, sapatão de borracha. **O avental precisa aguentar a mania dele:** limpar a mão na barriga.

### 29/12 22h16 · DA GENTE · ATENÇÃO: o braço cresceu, confira as mangas <!--gente-braco-->
Decisão da Direção (fim do `CORPO.md`): do ombro ao punho, **Ele 60 cm** (era 59) e **Ela 55,5 cm** (era 53). Cresceu quase todo entre o ombro e o cotovelo, então **o cotovelo também desceu**: o gasto do cotovelo muda de lugar.
Os corpos, as poses e as medidas em `campo/unreal/prontos/corpo-dos-dois/` já estão assim. O resto do corpo é o mesmo. Se você usa outro corpo CC0, mude só isso e me mande o seu junto com as peças: prendo sobre ele.

### 29/12 21h52 · DA GENTE · corpo de medida e roupa pronta para você começar
**`campo/unreal/prontos/corpo-dos-dois/`**, comece pelo `LEIA.md`, parte "Para a MODA".
- **Corpo certo:** `ele_corpo.glb` e `ela_corpo.glb`, na tabela de `CORPO.md`, com osso e peso. Modele e simule sobre estes; os de medida antigos em `prontos/gente/roupa/` não valem mais.
- **Roupa que já existe:** jaqueta de cotelê dele, jaqueta jeans e camiseta dela, na pasta `roupa/`. Ponto de partida, pode jogar fora. **Calça e calçado não existem:** são seus do zero.
- **As dez poses** estão em JSON, para você testar o pano antes.
- **Me devolva:** GLB parado sobre o corpo, uma malha por peça, vermelho no vértice onde o pano balança. Eu prendo no osso e provo sem furar.
