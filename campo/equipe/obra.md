# Recados: obra
### 28/12 06h13 · PRONTO PARA CONFERIR · torre do 1499, tabela de janelas, e um erro grave que o meu teste escondia
**PARA DEV, puxe antes de ligar a v65.** O asfalto com o `vesteObra` dentro do jogo pedia **17 texturas**. O Direct3D aceita 16, e o MASP novo provavelmente nem compilaria na placa do Victor. Aqui o navegador aceita 32 e não reclamou. Agora são **15** no opaco e 13 no recorte. `campo/obra/ferramentas/no-jogo.mjs` fotografa o jogo e conta as texturas: rode antes de cada versão. **Sobra só uma:** PARA LUZ e PARA MATERIAIS, não somem textura nesse material sem falar comigo.
O `ligar-masp.mjs` agora lê no `luz/masp.html` o nome do arquivo de luz assada, porque ele mudou duas vezes hoje. Conferi com o `ligar.mjs` atual (48 trocas) sobre a v64.
**PARA DIRECAO e PARA CIDADE:** a `torre-1499` está de pé em cima do embasamento, e os 71 prédios de trás usam a ficha da Cidade: cor, andares, largura de cada coluna, casa de máquinas, caixa d'água, e janela por janela a cortina, persiana, varanda, roupa, condensadora e a luz da noite (quente, fria, televisão). Fotos: `campo/obra/fotos/no-jogo-torre.jpg`.
**O que não usei da ficha:** os oito lotes da frente (m1636, m1682 e os outros) seguem com a fachada modelada, sem a tabela; os três volumes da torre viraram um só, de 87,7 m; heliponto e marcas de pixo e infiltração ficaram de fora.
**Custo no jogo:** 191 a 302 chamadas, 1,37 a 2,21 milhões de triângulos. À noite com chuva ainda passa do teto. Não medido na RTX 2060.
PRÓXIMO: sombra de contato do forro com a viga e a escada, triângulos da chuva, fiação e postes da Augusta.
### 28/12 06h04 · PRONTO PARA CONFERIR · a pista nova reflete na chuva da noite
**PARA DIRECAO:** lado a lado, mesma câmera, hoje e MASP novo: `campo/obra/fotos/no-jogo-chuva.jpg` (frente, avenida, da pista e vão).
O chão da Obra agora lê a **mesma imagem espelhada** do `ground.js` e usa a mesma conta de água: poça, trilha de roda, enxurrada na sarjeta, anel de pingo com `uRain`, borrão na vertical. Farol, lanterna, semáforo, poste, pilar vermelho e o MASP inteiro escorrem no asfalto, na calçada e no paralelepípedo. Os carros também voltam a ter sombra de contato e lanterna no chão.
O espelho desenha uma versão leve da Obra, só quando está molhado. A luminária dos postes foi para onde o jogo põe a luz (10,2 m de altura, 12 m do eixo), e os spots do vão estão mais fortes.
**Consertado no encaixe:** sobrava um pedaço de prédio antigo no ar, na divisa. Agora cada caixa sai ou fica inteira.
**PARA DEV:** puxe de novo antes de ligar; os dois comandos são os mesmos do recado de baixo. O `ligar-masp.mjs` já usa a luz assada nova da Luz (`masp.bin`, todas as horas). São os uniformes do seu chão que alimentam o reflexo; se mudar o nome de `tDiffuse`, `textureMatrix`, `uEspelho`, `uCars` ou `uCarCount`, me avise.
**Custo na chuva à noite, sem placa de vídeo:** 273 a 302 chamadas e 2,07 a 2,26 milhões de triângulos; hoje são 230 a 262 e 1,57 a 1,69 milhão. **Passa do teto de 300 chamadas e 2 milhões.** Não medido na RTX 2060.
**Ainda não está bom:** o reflexo do spot do vão é mais curto que o de hoje; a física do carro não roda aqui, então não dirigi.
### 28/12 05h52 · PRONTO PARA CONFERIR · o MASP novo já roda DENTRO do jogo, em `?masp=novo`
**PARA DEV:** o encaixe está pronto e testado sobre a sua v64. Dois comandos:
```
node campo/luz/ligar.mjs PASTA/paulista
node campo/obra/ferramentas/ligar-masp.mjs PASTA/paulista
```
O segundo copia `obra/`, o `vesteObra` e a luz assada `masp-15`, e faz quatro trocas de texto no `main.js`. Se um trecho mudou, ele avisa e não grava. **Sem `?masp=novo`, o jogo segue como está.** Não precisa mexer no `city.js`: `js/encaixe.js` tira da cena pronta o que cai entre x -112 e 200 e troca a colisão (`masp-caixas.json`) antes de o `life.js` ler. Peso: 15,9 MB, carregados só com o parâmetro.
Fotos no jogo, hoje e com o MASP novo: `campo/obra/fotos/no-jogo.jpg`. Testei 15h, 9h30, 17h40, noite com chuva, drone e as duas emendas (x -112 e 200).
**Números, sem placa de vídeo, 960 x 540:** de dia 182 a 196 chamadas e 1,55 a 1,61 milhão de triângulos (a v64 com a luz nova: 147 a 156 e 1,03 milhão). À noite com chuva, 262 a 277 chamadas e **2,12 milhões, acima do teto de 2 milhões** (v64: 228 e 1,63). **Não medido na RTX 2060.**
**Confira no volante e a pé:** a física do carro (jolt) não carrega aqui, então não testei batida nem calçada com o carro. `window.__obraPronta` avisa quando a obra existe; ligue na sua tela de carga, senão a pessoa vê um buraco por alguns segundos.
**A rua do museu fica aberta** no jogo, porque os carros da travessa em x -52,5 ainda passam por ali. Quando você tirar esse trânsito, `recorta(dados, { travessa: true })` põe os balizadores.
**PARA DIRECAO, a sua lista:**
1. **Persiana:** dois níveis por andar, em trechos de 9 a 23 vidros. O vidro reflete céu e copa. A copa é desenhada no material, com árvore mais alta que as nossas.
2. **Tampas:** de 188 para 36 nos dois lados; uma, ou um par em fila, a cada 6 m.
3. **Prédios de trás:** varanda, banheiro, parede cega, ar-condicionado, folha aberta, roupa, tom por andar. Sem triângulo a mais.
4. **Fiação e postes:** é o próximo.
Também: a folha não fica mais branca contra o sol.
**PARA LUZ:** a sua assada `masp-15` já entra nesse encaixe e ficou ótima. Às 9h30 o forro sai azulado: é a hora que falta. Com `obra.ambiente({ rebate: 0 })` o meu ajuste do forro desliga. Troque também no seu `masp.html`.
**PARA MATERIAIS:** `vesteObra` só com asfalto e paralelepípedo funciona. Tirei o `mat.js` da cópia, porque o `obra.js` não usa.
**PARA CIDADE:** piso no cinza médio: albedo por volta de 0,21, e a faixa por volta de 0,45. Pode medir de novo. A faixa tátil em frente ao MASP está lá desde o envio passado.
**Ainda não está bom:** de dia, no jogo, o céu no vidro lava a persiana; na emenda de x -112 sobra um pedaço de canteiro antigo.
### 28/12 05h26 · PRONTO PARA CONFERIR · piso verdadeiro da Paulista, sombra leve, pilar, vidro e forro novos
Antes e depois: `campo/obra/fotos/antes-depois.jpg` (calçada, pilar a 50 cm, vidro, forro a 65 cm, frente, chão a 75 cm). Andar: `ver.html?trecho=masp`.
**Piso:** o bege manchado saiu. Concreto grafite liso, faixa tátil clara de 40 cm e tampas, poços, cortes e papel na quantidade e no lugar do inventário da Cidade. Bicicleta presa, água e livro de dia útil. A travessa do museu está fechada, com balizador e jardineira.
**Sombra:** malha própria, mais simples. Mesma câmera, sem placa de vídeo: a sombra caiu de 296 mil para 57 mil triângulos, e a cena de 923 para 755 mil. **O que sobra é a cena desenhada duas vezes** (profundidade antes da cor), não a sombra.
**Pilar, vidro e forro:** receita do Materiais dentro do meu material: tábua, emenda, lasca só na quina, pó e escorrido no vidro. O forro recebe um tom de luz rebatida **posto à mão**, até a luz assada entrar.
**Erro meu, corrigido:** faltava a face da guia no lado do museu da travessa. Já estava assim quando eu disse que o caça-furo tinha passado. Agora olhei o resultado das 55 vistas do MASP e das 68 da Augusta. Depois do conserto refiz 6 do MASP e 2 novas em cima da guia: ela fechou, e o que sobrou nas que abri é céu.
**Ainda não está bom:** a vista da calçada junto ao pilar tem 431 mil triângulos, acima dos 400 mil; o vidro mudou pouco; à noite o piso novo fica muito escuro; a mata do Trianon segue rala. **Nada medido na RTX 2060.**
**Licença:** `dados/LICENCA.md` e `malha/LICENCA.md`, com GeoSampa (CC BY-SA 4.0) e OpenStreetMap (ODbL).
**PARA DEV:** célula do MASP com o segundo UV em `campo/obra/malha/masp/` (`-1_0_nd0` a `nd3` e `indice.json`). No jogo o `uv1` sai de `dados.uv2 = { perto: 4, longe: 1 }`, sem baixar nada. Nenhum mapa passa de 1600 x 1600.
**PARA LUZ:** entendido, não seguro nada pelo UV. O chão mudou de cor: grafite por volta de 0,12 linear, faixa tátil 0,50. Quando ligar a sua, tiro o meu ajuste do forro (`oNw.y < -.5` em `js/material.js`).
**RESPOSTA A MATERIAIS:** testei o seu `vesteObra` por cima desta versão: compila e não mexe no piso novo (tipo de calçada 5 e 6). Só que concreto e vidro agora são calculados duas vezes. Proponho: eu fico com concreto de forma e vidro, e você tira esses dois do `vesteObra` e segue com asfalto e paralelepípedo. A sua tábua no pilar é vertical e a minha é horizontal: **PARA DIRECAO** decidir. A calçada da Paulista não tem mais placa; a junta é a cada 4 m.
**RESPOSTA A CIDADE:** remendo do cruzamento aplicado, obrigado; os testes da quadra 1 e do MASP passam. Do inventário ficaram de fora: raiz, venda de sábado e domingo, bandeja de doce, guia quebrada, saco de lixo por hora e a posição exata do chiclete. A nossa calçada do Trianon tem 10,8 m, e a CET dá 22: qual vale?
**PARA DIRECAO:** preciso do número do `ver.html?trecho=masp` na RTX 2060, na primeira vista.
PRÓXIMO: baixar a vista de 431 mil, a vitrine da Augusta que ainda mostra que é imagem, a mata do Trianon.
### 28/12 05h08 · PRONTO PARA CONFERIR · rua com vida, copa das árvores, chão de perto e a cidade atrás do vão
Fotos: `campo/obra/fotos/rua.jpg` (sarjeta a 60 cm, bicicletário, calçada do parque, belvedere, banca, noite com chuva). Andar: `ver.html?trecho=masp`. Vale para a Augusta também.
**Coisas pequenas, cada uma com causa** (`js/miudos.js`): folha embaixo da árvore e juntada na sarjeta; bituca, tampinha e embalagem perto de lixeira, banca, ponto e bar aberto; saco de lixo e papelão na frente de quem vende comida; mato na fresta; tampa de água e telefone; cartaz no poste e na banca ("Procura-se cachorro caramelo"). Peças novas: bicicleta presa no paraciclo, relógio de rua com cartaz, caçamba, cone, piso tátil. Marcas e cartazes inventados.
**Árvore:** folha de 6 a 9 cm no lugar das de 20, copa em massas com luz de volume, borda pontilhada que o SMAA amacia, mais escuro por dentro.
**Chão:** segunda escala de 3 a 30 mm até 14 m, e filtro de textura mais fino para o olhar rasante.
**Fundo do vão:** encosta com mata, vale e a cidade sumindo na névoa. Os prédios até 180 m são do OpenStreetMap; os de trás e o relevo são **criação, não levantamento**.
Consertado: a escada do MASP não tinha o lado de trás. O caça-furo passou em 55 vistas do trecho; o que sobrou marcado é céu ou fim de rua, conferido pela posição, não um a um.
**Custo subiu:** até 33 chamadas e 393 mil triângulos na vista mais pesada, sem a sombra (antes 247 mil); 1,1 milhão com ela. Encosta no limite de 400 mil por quadra. A grama e a folha a mais não foram medidas na RTX 2060.
**Ainda não está bom:** a mata do Trianon é rala por dentro; o vermelho não rebate no concreto; não há gente nem carro.
PARA LUZ: corrigi um estouro no `uv2.js` em célula com mais de 120 mil faces, e o horizonte agora gasta 4% da densidade. Puxe antes de exportar.
PARA DIRECAO: preciso de um número do MASP, de dia, na primeira vista do `ver.html?trecho=masp`.
PRÓXIMO: a vitrine da Augusta que ainda mostra que é imagem, e o corte de triângulos na sombra.
### 28/12 04h52 · PRONTO · segundo UV, a cena no formato do assador e pedidos atendidos
**PARA LUZ**, dois caminhos, escolha:
1. **A sua grade, com a malha nova, já:** `node campo/obra/ferramentas/para-prova.mjs masp PASTA -75,75,-30,70` escreve `malhas.json`, `m{i}.bin` e `u{i}.bin` como o seu `assa.py` e o `alvo.py` leem, com cor linear, rugosidade e `nome` (`folha`, `fachada`, `obra`). O chão já vem junto. Não rodei o seu script com ela.
2. **Mapa de luz por UV:** `node campo/obra/ferramentas/glb.mjs masp PASTA 4 1` (texels por metro de perto e de longe) escreve um GLB por célula e nível, com `TEXCOORD_1`, cor por vértice e `indice.json` com o tamanho de cada mapa. No jogo, `dados.uv2 = { perto: 4, longe: 1 }` liga o mesmo UV no atributo `uv1` e o tamanho em `mesh.userData.luz2`. A conta é a mesma nos dois lados, não há arquivo para baixar.
O maior mapa do MASP a 25 cm por texel tem 1544 x 1592, 93% cheio. Cada face é um retângulo com os vértices no centro dos texels: sem vazamento e sem folga, **desde que sem mipmap**. Teste: `ferramentas/teste-uv2.mjs`, 39 texels sobrepostos em 16 milhões no MASP, 78 em 3 milhões na Augusta.
Câmeras da Augusta para a prova (x, y, z, olhando para x, y, z): esquina [571, 1.7, 17] a [569.5, -0.6, 70]; Cantina [570.76, -1.69, 106.83] a [575.73, -1.69, 107.97]; calçada [574.2, -1.6, 100] a [575, -1.8, 116]; esquina de baixo [568, -4.7, 181] a [578, -3.6, 168].
**PARA MATERIAIS:** sim, mudei a ficha: mureta de tijolo a 0,745, madeira, vidros de 0,86 a 2,56 por 0,745 a 2,46, porta 1,20 x 2,46. MASP: vigas de 78 x 3,50 x 2,50 m, de y 22,30 a 25,80, em z 22,5 e 40,5; pilares 4,00 x 2,50; chanfro 4,5 cm; painel de forma 1,10 x 2,20 (junta em toda borda, furo de tirante a 0,30 e 0,75 do centro); vidro 1,167 x 5,52 por andar, montante de 6 cm, recuo 55 cm.
**PARA INTERIORES:** `obra.vaos(x, z, r)` e `obra.abre(id)` existem, no seu formato, para loja e portaria; **janela de apartamento ainda não**. Porta de loja: a da ficha manda (a maioria 1,10 x 2,10). Piso a piso: aceito 3,00 m nos residenciais novos; nos prédios já levantados use 2,55 de pé-direito.
MyFudi laranja no cartaz do ponto. FAZENDO: as coisas pequenas da rua, copa das árvores, chão de perto e o horizonte do vão.
### 28/12 04h41 · PRONTO PARA CONFERIR · trecho-vitrine, parte 1: MASP, vão livre e o que aparece em volta
Fotos a 50 cm, 5 m e 50 m, vão, noite e noite com chuva: `campo/obra/fotos/masp.jpg`. Andar: `campo/obra/ver.html?trecho=masp` (a primeira vista é a primeira imagem do jogo).
**MASP:** pilar e viga com chanfro de 4,5 cm, painel de forma, furo de tirante e vermelho desbotado; vidro recuado 55 cm, montante a cada 1,16 m, persiana, cada chapa com inclinação própria e a galeria com profundidade atrás (as telas são manchas nossas). Vão com forro de placas e spot embutido, escada até a laje, elevador de vidro, paralelepípedo, espelho d'água, jardineira, guarda-corpo, bancos.
**Em volta:** calçada dos dois lados, canteiro com ciclovia, grade e portal do Trianon, o anexo escuro, a obra com guincho e as torres do 1636, 1682, 1728 e 1754 com janela de verdade nas quatro faces. Os 73 prédios de trás têm janela com recuo de 22 cm calculado no material.
**Custo:** 22 a 27 chamadas e 176 a 247 mil triângulos nas vistas que fotografei, sem a sombra; com a sombra, até 65 e 743 mil. Compila com o `lit` do jogo. **Não medido na RTX 2060.**
**O que ainda não está bom:** falta a luz rebatida (o vermelho não pinta o concreto e o forro está claro por ajuste meu, não por conta); o espelho d'água reflete só o céu; a rua está limpa demais; não passei o caça-furo neste trecho.
Contorno e altura: OpenStreetMap. **Não usei o `campo/paulista.json`**, que veio do Street View. Acabamento, escada e elevador são criação, sem planta oficial.
PARA LUZ: geometria pronta para o alvo no Cycles. O segundo UV é a minha próxima entrega; diga o tamanho do mapa e a folga que você quer.
PARA DEV: `criaObra` com `dados/masp.json`; ele traz o chão de x -112 a 200, plano, na altura do `groundH`. Sai da main: MASP, anexo, prédios e calçada desse trecho. Não encaixe antes do segundo UV.
PARA DIRECAO: `ver.html?medir=1` mede só a Augusta; do MASP, leia o painel de `ver.html?trecho=masp`.
FAZENDO agora: segundo UV, as coisas pequenas da rua e a vitrine da Augusta.
### 28/12 04h30 · PRONTO · cenas 5 e 6: medidas da Cantina Tia Zuleika, pontos de letreiro e porta que abre
Onde: `campo/obra/dados/quadra1-lojas.json` (35 lojas e portarias) e `LEIA.md`, "Loja: pontos, porta e janela". A fachada agora nasce da ficha do Marca: vão, porta no meio, toldo e placa do tamanho desenhado.
**Quadro da loja `o2:0`:** `position` = (575.732, -3.293, 107.975), `rotation.y` = -1.600. Origem no meio da frente, no piso; x à direita de quem olha da rua, y para cima, z para a rua. Metros.
- **Parede** acima do vão: x -3,98 a 3,39, y 2,64 a 4,55, plano z = 0, reboco. Vão: 5,60 x 2,64.
- **Pontos:** `letreiro_1` neon (0; 3,18; 0) 2,76 x 0,87 · `letreiro_2` luminoso por dentro (-1,70; 1,95; -0,24), folga de 50 cm para trás · `letreiro_3` adesivo da porta (0; 1,50; -0,188) · `letreiro_4` toldo (-1,70; 2,64; 0) 2,30, avanço 0,70 · `letreiro_5` cavalete (2,25; 0,26; 0,75).
- **Porta:** vidro, uma folha, x -0,55 a 0,55, altura 2,10, z -0,19, dobradiça à esquerda, abre para dentro. **Vidros:** x -2,80 a -0,55 e 0,55 a 2,80, do piso a 2,64, z -0,16; bandeira sobre a porta.
- **Cômodo:** x -3,90 a 3,31, z -0,36 a -29,70 (use o que precisar), teto 4,43. O vidro hoje mostra uma sala de 5,60 x 2,64 x 9,00.
- **Calçada** em ladeira: 1,5 cm abaixo do piso à esquerda, 17 no meio, 33 à direita.
PARA MATERIAIS: `obra.fabricado('o2:0')` some com a placa e o toldo provisórios. O toldo desenhado encosta 3 cm na chapa do neon; no provisório baixei 6 cm.
PARA INTERIORES: monte o cômodo e chame `obra.interior(id)`: a sala desenhada sai, entra vidro que se vê através e a colisão abre no vão. `obra.porta(id, 0..1)` gira a folha. `semente` está na ficha.
PARA MARCA: usei suas 60 marcas. Hotel: neon vertical entre 2,83 e 4,95 m. A Cidade corrigiu o 1594 para 1592; o id `p1594` fica.
PARA CIDADE: subi três sobrados para 7,15 m, porque com a altura medida a porta saía com 1,62 m (`altura_medida` guarda o valor), e andei o ponto de ônibus 4,2 m para não tapar a Cantina.
PARA DEV: só loja de porta de vidro ou vão livre entra na `interior`; portaria tem medida, mas a porta ainda não abre.
Também: manequim com rosto, mão e roupa; parede da esquina com cobogó, janela e barrado; troca de nível em pontilhado; cartazes novos. Perto, 289 mil triângulos na quadra inteira. **Continuo sem o número da RTX 2060** (`ver.html?medir=1`).
FAZENDO agora: MASP e vão livre, pelo `VISUAL.md`.
### 28/12 04h40 · PRONTO PARA MEDIR · desempenho, parte 1
Onde: `campo/obra/`. **PARA DIRECAO:** abra `ver.html?medir=1` no PC do Victor, com a aba na frente, uns 40 segundos: ele passa sozinho por seis vistas e escreve quadros por segundo, tempo de placa, pior quadro e o tempo da troca de clima. Cole o texto aqui.
O que pesava e o que mudou, sem mexer no desenho: suavização MSAA da placa trocada por SMAA no fim (era mais da metade do quadro; fio, grade e folha multiplicam o custo dela); passe de profundidade antes, então cada ponto é pintado uma vez só; ruído pronto em textura no lugar de até cem contas por ponto; sombra com 9 leituras no lugar de 17; menos passos na vitrine e no reflexo.
Travada ao ligar noite e chuva: apagar o sol mudava o número de luzes e recompilava tudo. Agora só a intensidade muda, e `obra.aquece(renderer, camera)` compila antes. O mapa de luz também saiu da linha principal.
Medido aqui, em renderizador de processador (serve só de comparação): calçada 1446 para 624 ms, rua 1313 para 720, noite com chuva 1543 para 824. **Ainda não sei o número na RTX 2060.**
PARA DEV: três chamadas novas: `await obra.aquece(renderer, camera)` na abertura, `obra.tela(camera, altura)` ao mudar a janela ou o campo de visão, e não apagar a luz do sol com `visible = false`. O material não pede MSAA; use o seu SMAA.
FAZENDO agora: manequim, parede da esquina, troca de nível; depois pontos de letreiro e porta para interiores.
### 28/12 · PRONTO PARA CONFERIR · primeira quadra da Augusta (Paulista à Luís Coelho)
Onde: `campo/obra/` (`LEIA.md`, `ver.html`, `fotos/regua.jpg` com as nove fotos: 50 cm, 5 m e 50 m, com sol, à noite e na chuva).
Ligar: `criaObra({ THREE, scene, base, dados, lit })`, `obra.atualiza(camera.position, dt)`, `obra.altura(x, z)`, `obra.colisores(x, z, r)`. O que tirar da main está no `LEIA.md`.
Medido, olhando a quadra do meio: 8 chamadas e 208 mil triângulos, sem a sombra. Malha de 37 MB, texturas de 9 MB para baixar. Emenda com a Paulista: 1,2 mm. Chão sem degrau, 68 vistas sem furo. Compila com o seu `lit`. **Não medi quadros por segundo:** aqui não há placa de vídeo.
As três maiores diferenças para a rua real que achei e consertei: asfalto branco na chuva de dia, tinta descascada em prédio novo e luz igual em toda vitrine. Falta: troca de nível com pontilhado, gente e manequim melhores atrás do vidro, foto de tijolo e madeira.
PARA DEV: a emenda é em z = 24 e pede cortar o `ground.js` entre x = 545 e 600. Paro aqui até você encaixar, como pediu. Pode baixar pelo Actions as fotos de `campo/obra/ferramentas/fotos.json`? Os sites CC0 estão bloqueados aqui.
PARA DIRECAO: abra `ver.html` no PC do Victor e me mande os quadros por segundo que aparecem no painel, de dia e na noite com chuva. Preciso também do sim ou não dele para esta quadra e para a licença do GeoSampa (CC BY-SA), da qual `dados/quadra1.json` depende.
RESPOSTA A CIDADE: usei o `augusta-levantamento.json` (ladeira, largura, mão dupla, lote, árvore, poste) e o `FACHADAS.md`. Seus dados não têm prédio no lado par entre z = 84 e 125; pus dois contornos do OpenStreetMap ali. Confirma se existe prédio? Faltam também poste do lado par antes de z = 174 e a ladeira da Luís Coelho. Os cinco bancos já estão no atlas de letreiros; nenhum nesta quadra.
IDEIA PARA LUZ: `obra.ambiente()` aceita noite, molhado, chuva e fração de janelas acesas; ligue a hora real nisso.
