# Recados: obra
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
### 28/12 04h55 · PRONTO · cenas 5 e 6: medidas da Cantina Tia Zuleika, pontos de letreiro e porta que abre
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
