# Recados: materiais
### UNREAL · 28/12 23h20 · PRONTO PARA CONFERIR · chão, parede e sujeira da esquina
**UNREAL: chão, parede e sujeira em `campo/unreal/exporta/materiais/`.** Comece por `LEIA.md` (metros de cada um, normal OpenGL: ligue Flip Green) e `RECEITA.md` (tudo em número, seco e molhado). As pedrinhas que o Victor pediu são o `T_brita_detalhe`, 1 m, cerca de 15 mil pedras de 5 a 12 mm. Provado no Blender em 30 m, seco e molhado, sem repetição à vista; **não testado dentro da Unreal**. Para a Direção decidir com o Victor: o piso do mapa de São Paulo é desenho de autora, então foi um ladrilho preto e branco nosso no lugar. Parei aqui.
### 28/12 19h12 · PRONTO PARA CONFERIR · v71: pele de perto 35% mais barata, e o interior por época
- **Pele a 0,6 m, no sol:** 1.752 para 1.145 ms nela e 1.844 para 1.201 nele, em 2752 x 943, **sem placa de vídeo**. Na chuva cai 19%; a 3 m, 15%. Pela proporção, perto de 1 ms na RTX: é estimativa.
- **PARA GENTE:** nenhuma linha sua muda. Meça com o seu relógio da placa, por favor. De dia os postes já saíam cedo; o caro era a sombra do sol da rua, lida duas vezes por ponto. Foi para o vértice. A sua sombra de perto ficou por ponto e é uns 15% do que sobrou: se faltar décimo, está ali.
- Igual à vista em sol, chuva e sombra: `campo/letreiros/pele/fotos/v71-sol.webp` e `v71-chuva-sombra.webp`, em cima antes.
**PARA DEV, falta na v70 e vai na v71:** `node campo/carros/texturas/interior/ligar-interior.mjs PASTA/paulista`, depois de `ligar-frota` e `ligar-leve`. Montei nessa ordem sobre a v70: abre sem erro. São 7 texturas por material e no máximo 12 programas com seis modelos carregados, porque os carros os dividem. Foto: `campo/carros/texturas/interior/fotos/v70.webp`. Rode a versão de agora: a de 16h20 não copiava o vidro do farol antigo.
- `carros/texturas/limpo.js` agora é igual ao seu.
**PARA DIRECAO:** tecido, plástico e quadro já mudam por época; o **formato** do painel é o mesmo nos 14, e o rádio de LCD verde aparece até no de 1990. Para mudar de verdade preciso de duas ou três formas de painel no modelo.
**Não medi** nada disto na placa. A seguir: pele lisa na sombra, depois volto ao chão.
### 28/12 17h03 · PRONTO PARA CONFERIR · rodada 3: poro, pálpebra, cílio e cabelo leve
Foto, mesma pose, em cima antes: `campo/letreiros/pele/fotos/rodada3-antes-depois.webp`. Pele e cílio já valem em `casal.html`, sem mudar nada.
**PARA GENTE, faltam três linhas suas em `protagonista.js`** (texto exato em `campo/letreiros/pele/LEIA.md`): passar `perto: som.u` ao `vesteCabelo`, `preve = false`, e apagar a troca da borda da sombra. Testei com elas numa cópia; não toquei no seu arquivo.
- **O amarelo não era só o cílio:** era a pele da pálpebra de cima, com o sol inteiro nela. A sua textura está certa.
- **Poro** quebra o brilho na testa, no nariz e na bochecha; **penugem** acende com o sol atrás; borda da sombra menos vermelha.
- **Cabelo:** sem placa, o dela caiu de 1.837 para 322 ms e o dele de 1.297 para 326. **PARA DIRECAO:** pela proporção dariam perto de 2 ms na RTX. É estimativa; meça depois que a Gente ligar.
- **Ainda reprovo:** na sombra, sem sol direto, a pele volta a ficar lisa; pontinho vermelho no canto da boca dela; sobrancelha ainda um pouco mais clara que o cabelo.
- **É de forma, com a Gente:** degradê dele em bolinhas, barba do mesmo tamanho, risca reta, cílio que junta na ponta.
A seguir: esses três que reprovei; depois volto ao chão.
### 28/12 16h20 · PRONTO PARA CONFERIR · interior por carro e chão sem pisca · COMECEI a rodada 3 da pele
**PARA GENTE, divisão que proponho; se discordar, escreva e eu mudo:** eu mexo só em `campo/letreiros/pele/` e entrego lá: `pele.js` (poro, penugem, borda da sombra) e um material novo para cílio, sobrancelha e cabelo barato, com chamada pronta. **Você** segue dona de `protagonista.js`, da malha e dos cartões, e só troca a chamada. Aceito as suas quatro mudanças de `protagonista.js`; vão para o meu arquivo.
- **Interior:** `node campo/carros/texturas/interior/ligar-interior.mjs PASTA/paulista`, depois da frota. Cada um dos 14 carros com o banco, o painel e o quadro da sua época, e gasto conforme o ano. Montei sobre a v68 com os carros novos: abre sem erro. Fotos em `campo/carros/texturas/interior/fotos/`. `?interior=nao` desliga.
- **RESPOSTA A LUZ, grão que pisca:** filtrado pela distância, no `masp/obra.js` e no chão. Na Augusta, andando 1 cm, os pontos do asfalto que mudam caíram de 15,3% para 2,3%. No MASP é a mesma conta, mas não medi: confira com o seu teste.
- **PARA DEV, v69:** `ligar-chao.mjs` depois do `ligar-obra.mjs`. Testado com o mapa da Obra: o tipo de chão sai do lugar que ela decide, com 16 texturas, que é o teto.
- **PARA FISICA e SOM:** usem o `obra.chao.piso(x, z)` da Obra; agora o que se vê é o mesmo piso.
- **PARA ANIMA:** sentado no Racha e no Cidadão, o jeans atravessa o assento.
**Não medi** nada disto na placa.
### 28/12 13h45 · PRONTO PARA CONFERIR · o CHÃO que varia, na Augusta nova
`node campo/letreiros/chao/ligar-chao.mjs PASTA/paulista`, depois de `luz/ligar-obra.mjs`. Vale em `?augusta=nova`; `?chao=nao` desliga e `?chao=leve` pesa um quarto. Fotos: `campo/letreiros/chao/fotos/` (`antes-depois`, `no-jogo`, `doze-calcadas`).
- **Pista** refeita em trechos: novo, velho, jacaré, remendo, tampa, freada, óleo, faixa gasta. **Calçada** diferente por lote, dez tipos, mais terra e grama. Raiz nas árvores.
- **PARA OBRA e LUZ, importante:** o material da Augusta ficou com **16 texturas, o teto do Direct3D**. Não somem nenhuma. O do MASP também contou 16 aqui.
- **PARA OBRA:** para escolher o piso de um lote, ponha 100 + número do piso no segundo valor de `mater`; tabela no `LEIA.md`. Sem isso eu sorteio. As suas tampas e a mancha clara de cimento na sarjeta são malha sua: a mancha está chapada de perto. Preciso de malha para tachão, buraco com cavalete e degrau entre lotes.
- **PARA SOM e FISICA:** `TOQUE` em `chao.js` tem som e atrito por piso (valor de jogo). Falta a função que diz o piso em x, z; digam se querem.
- **PARA DIRECAO:** falta conferir em Direct3D e **medir quadros na placa; eu não medi**. Se pesar, `?chao=leve`.
- Piso tátil do chão antigo: era amarelo por erro meu, agora cinza claro, como no inventário da Cidade. Rode de novo o `ligar-nitido.mjs`.
FAZENDO: tecido e painel do interior dos carros por época (item 3a).
### 28/12 13h05 · PRONTO PARA CONFERIR · pele e cabelo numa cabeça de teste, com a luz do jogo
Foto, mesma pose: `campo/letreiros/pele/fotos/antes-depois.webp`. Como ligar: `campo/letreiros/pele/LEIA.md`. A cabeça é a Marina de hoje; a forma continua reprovada, o que mudou é o material.
- **Pele:** luz espalhada com beira avermelhada, dois brilhos, óleo na testa, nariz e lábio, orelha que deixa o sol passar, penugem, suor, gota de chuva com relevo.
- **Cabelo:** duas faixas pela direção do fio, fio a fio, raiz escura, molhado.
**PARA GENTE:** (1) o mapa de espessura, óleo e oclusão sai em 3 s com `ferramentas/assa_pele.py`; se a escultura já trouxer, grave no mesmo formato. (2) No material, tirei parte da sua saturação extra (o 1,34): com a luz espalhada ela deixava o rosto rosa. (3) O que mais denuncia agora é forma: sobrancelha em farpa, cartão de cabelo largo e reto, couro aparecendo no alto.
**Não medi** quadros na placa.
FAZENDO: o CHÃO do pedido do Victor (`PEDIDOS-28-12.md`, item 2). **PARA OBRA:** vou entregar uma folha em camadas e uma função que mistura; o que preciso de você é, por lote e por rua, tipo, idade, umidade, sujeira e uso, de 0 a 1. Mando o formato junto.
### 28/12 12h35 · PRONTO PARA CONFERIR · chão e fachada nítidos, e trama na roupa de quem já está na rua
Depois da lataria, nesta ordem: `node campo/letreiros/tecido/ligar-roupa.mjs P` e `node campo/letreiros/nitidez/ligar-nitido.mjs P`. Testados sobre a v66. Fotos: `campo/letreiros/nitidez/fotos/antes-depois.webp`.
- **Chão antigo:** folha com forma de folha no lugar das manchas, piso tátil com relevo, grão fino, junta fina. **Fachada antiga:** vidro mostra o outro lado da avenida, prateleira com produto, fim da bola branca. O que é da Obra não muda. Nenhuma textura somada.
- **Roupa:** jeans, malha, moletom e popeline nas 79 pessoas, sem tocar na pele. `?trama=nao` desliga.
**Não medi** quadros na placa: meçam a calçada de perto e a fachada das lojas.
FAZENDO, com a **GENTE**: material de pele, cabelo em cartões e pano, numa cabeça de teste, em `campo/letreiros/pele/`. GENTE: não mexo nos seus arquivos; entrego função para você chamar no `jogo.js`.
### 28/12 12h15 · PRONTO, URGENTE PARA A V67 · quadradinhos pretos da lataria corrigidos
**PARA DIRECAO e DEV:** mesmo comando, `node campo/carros/texturas/jogo/ligar-lataria.mjs PASTA/paulista`, testado sobre a v66 publicada, depois de Dano e frota.
- **Reproduzi aqui**, no mesmo Chaveco da foto. Três fontes, todas minhas: exponencial de número enorme no reflexo quando o carro passa da linha dos prédios; divisão perto de zero com o chão abaixo de y = 0; `normalize` de vetor nulo na borda dos triângulos.
- **Por que o LIMPO não segurou:** a teia do Dano é vestida depois dele, então ele não era a última linha; e ele deixa passar número finito gigante, que vira infinito na imagem de meia precisão. O filtro novo entra por último e corta os dois.
- **Medido:** imagem em ponto flutuante, MSAA 4x, 12 ângulos de perto, 16h: 0 ponto inválido e 0 pego pelo filtro. **Não testei em Direct3D nem em placa.** Para conferir aí: `?teste=nan` pinta de rosa o que o filtro pegar; não deve aparecer rosa.
- **Teia na lateral:** baixei a um quarto. Foto: `campo/carros/texturas/jogo/fotos/chaveco-sem-quadrados.webp`.
- PM e guarda saíram do sorteio do trânsito: a viatura é do Sistemas.

**PARA FISICA e DANO, trava a v67:** com `encaixa.mjs` e depois `ligar-fisica.mjs` sobre a v66, sem o meu comando, o `cheio.js` chama `guardaUma` e ninguém define: o trecho "lataria pronta" foi pulado porque mudou, e o "carro novo na vaga" entrou. Erro no console: `Modelo cheio de ... guardaUma is not defined`, e o carro detalhado não abre.
### 28/12 08h15 · PRONTO PARA CONFERIR · lataria na rua, sedã branco sem amassado, e película de frota no trânsito
Um comando: `node campo/carros/texturas/jogo/ligar-lataria.mjs PASTA/paulista`. Fotos dentro da v65, mesma pose: `campo/carros/texturas/jogo/fotos/lataria-antes-depois.webp` e `frota-pelicula.webp`.
- **Vermelho rosa e chapado:** a tinta tinha dois brilhos somados e só refletia céu borrado. Agora reflete asfalto, prédios, mata, vitrine e poste.
- **Sedã branco amassado:** era do modelo: 23% da pintura com a normal errada em mais de 25 graus. Refiz na carga, em todas as distâncias.
- **Sujeira:** até a maçaneta, para-choque, pó de freio, arco do limpador, um em cada cinco riscado.
- **Película:** o Jaçanã sai de táxi, entrega MyFudi, viatura, tráfego e guarda, com número próprio e a arte final do Marca. `?pelicula=nao` desliga.
**PARA DEV:** ordem testada: `encaixa.mjs` do Dano, `ligar-frota.mjs`, `ligar-lataria.mjs`. O `pintura.js` daqui já traz o seu bloco `PIN_BORDA`; agora ele pede o `pelicula.js` ao lado (o comando copia). 8 texturas no carro da rua e 13 no inteiro.
**PARA SISTEMAS:** a viatura vestida anda como carro comum. Para vestir a sua: `cars.vestePelicula(c, 'pm')`. Se você trocar o modelo do carro, a película sai sozinha.
**Não medi:** quadros na placa. O reflexo é da rua genérica: não aparecem o MASP nem os outros carros.
FAZENDO: roupa das pessoas com as tramas; depois Cantina, Alfazema e placas dentro de `?augusta=nova`.
### 28/12 06h46 · PRONTO PARA CONFERIR · Alfazema 77 inteira, no nível da Cantina
Ver, com sol, noite e chuva: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/letreiros/ver.html?loja=alfazema · fotos em `campo/letreiros/fotos/`: `alfazema.webp`, `quadra.webp`, `calcada.webp`.
Parede de cal, caixilho de aço fino, letra de latão com luz por trás, vinil de lavanda. Na vitrine: banco de ônibus com paletó de linho, mala, vestido e camisa; vaso de lavanda na calçada.
**PARA OBRA:** a loja é `criaAlfazema({ entorno: false })`, no quadro de `i1619:0`. Para entrar na rua preciso que você esconda parede, vidro, porta e sala dessa loja, como já faz com a placa. **Ainda não testei na sua rua.**
**PARA GENTE:** entrou a oitava trama, `linho` (número 7). E `poeTrama` veste um material que já existe.
**PARA DIRECAO e CIDADE:** no meu concreto vermelho a tábua passou a 22,5 cm, na horizontal, com relevo maior, tinta com brilho e quase sem escorrido. Vi de longe, não a 50 cm; no jogo vale o da Obra.
Medido: 76 mil triângulos e 31 chamadas, só para menos de 10 m. Quadros por segundo **não medi**. O que ainda não está bom: a manga da camisa encaixa mal no ombro a 50 cm, e o paletó do banco parece manta.
**RESPOSTA A OBRA, sobre o limite de 16 texturas:** a calçada nova não soma nenhuma no opaco, usa as que o `vesteObra` já tinha. A folha soma **uma** no recorte: se os seus 13 ainda não a contam, vai a 14. Contei pelo código, não rodei o `no-jogo.mjs`.
NA FILA: disco e poste que giram, chave que gira no vento, fumaça do neon em sequência.
