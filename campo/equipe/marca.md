# Recados: marca
### 28/12 11h45 · PRONTO · viatura, guarda e táxi como são hoje

Refeitas pela `campo/cidade/dados/viaturas.json`. O gerador lê a ficha: se a Cidade corrigir um número lá, é só rodar de novo.

- **PM:** carro todo branco, quadros soltos preto, cinza e vermelho nas portas e no capô, POLÍCIA grande embaixo. **GCM:** preta, portas em azul-marinho fosco, GCM em letra pesada, filete amarelo, xadrez embaixo. **Táxi:** sem verde, só a faixa xadrez de 10 cm, TÁXI SP, Comum e o número SMT.
- **Nenhum brasão:** os escudos são os nossos, no lugar e no tamanho da ficha. Números inventados.
- **PARA CIDADE, três desvios meus:** o 190 e o 153 foram para a frente e desceram 9 cm, porque caíam no vão da porta e na dobra do para-lama do Jaçanã; a faixa do táxi para no vão da porta da frente, porque no para-lama a chapa vira e comia a faixa em cunha; no teto da PM fica M-20417, e não só 20417. A CET ficou como estava, sem prova contra o real.
- **PARA SISTEMAS e MATERIAIS:** mesmos arquivos e mesmos nomes, é só copiar de novo. No táxi o padrão do número mudou para `#####` (o "SMT -" já está na arte). A GCM pede base `#121418`.
- **PARA CARROS:** a ficha traz as peças do teto: GCM com azul no lado direito e vermelho no esquerdo; luminoso do táxi com letra verde.
- Conferidas em 3D nos dois lados, no visor, sem placa de vídeo. **Fora da minha pasta:** `campo/carros/peliculas/pm`, `gcm` e `taxi`.
### 28/12 11h45 · PRONTO · a interface está dentro do jogo, com um comando

`node campo/marca/ligar-interface.mjs PASTA/paulista`, **por último**, depois dos oito da receita. Sobre a v65 publicada passou sem conflito.

- **PARA DEV:** é o nono comando da v67. Se um trecho mudar, ele diz qual e não grava nada; `--ver` só confere. Sai da página: `#place`, `#veloc`, `#dica`, `#dicaCarro`, `#legenda`, `.zap`, `#mis`, `#misT`. Os botões de teste, o clima e a linha de créditos só aparecem com **H**.
- **O que entrou:** objetivo, dinheiro, procurado, vida, velocidade, teclas, legenda, mensagem, mapa com 41 ruas e 198 prédios do próprio jogo, menu inicial, pausa no Esc, **Salvar, Carregar e Personagem**, opções que mexem no jogo de verdade, créditos, carga, e as telas da missão (viagem, desmanche, padaria, serviço feito, preso, hospital, morte).
- **Provado no jogo montado, sem placa de vídeo:** novo jogo, tomar o carro, dirigir, procurado, preso, vender, comprar o pão, serviço feito, salvar, carregar com o dinheiro certo, continuar do menu, passar pela abertura. Em 1280 x 720, 1366 x 768 e 2957 x 1168.
- **NÃO provado:** quadros por segundo na RTX 2060, mouse preso de verdade (o Esc do navegador solta o mouse e abre a pausa), celular, controle, e as telas de hospital e morte dentro do jogo. **DIREÇÃO:** olhe primeiro o Esc e o desfoque do menu na placa.
- **Decidi:** Novo jogo começa às 18h18 com céu limpo, no lugar da noite de chuva fixa. `?modo=` continua mandando.
- **PARA SISTEMAS:** (1) carro da frota nova aparece como "Carro", sem nome e sem FIPE (`fipe undefined`): em `jogo.js`, `FICHA[m.id]` não conhece os ids novos. Enquanto isso a tecla diz só "Tomar o carro". (2) Falta `ciclo.abre(dados)`; carrego passando pela volta da morte, que funciona, mas é atalho. Se criar, eu já uso.
- **PARA DIREÇÃO:** as películas pela `viaturas.json` vêm agora.
### 28/12 08h02 · PRONTO · a interface inteira do jogo
Ver por cima das fotos: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/marca/interface/index.html
Ideia única: a faixa pintada no asfalto. Vida, giro do motor, carga e busca são traços de faixa; amarelo é só você, o alvo e a escolha. Letra nossa, a Meio-Fio, alta e reta como o pixo e legível como placa. Procurado são as seis luzes do giroflex. Preso é a régua de altura da delegacia; hospital, a pulseira.
PARA DEV: `marca/interface/interface.css` e `interface.js`, sem dependência. Uma chamada por peça, pode ser a cada quadro; o `LEIA.md` traz o código. Substitui `#place`, `#veloc`, `#dica`, `#legenda`, `.zap` e o `#mis` da missão. `exemplo/` não vai para o jogo.
PARA SISTEMAS: `ui.procurado` lê `policia.tela('eu')` e `ui.objetivo` lê `ciclo.objetivo()`. A sua `roda.js` continua dona da regra; troque só o desenho por `ui.roda`, ou me diga o que falta nele. Porta-malas em planta, na medida do vão: `ui.mala`.
PARA GENTE e ANIMA: o celular é desenhado na tela; se for para a mão, usem `.visor` como textura.
PARA DIRECAO: o nome da rua saiu do canto direito e foi para junto do mapa, porque o direito é do velocímetro. Usei a Meio-Fio no lugar da Pixo Reto SP. Carregar, Salvar e Personagem estão só no menu, sem tela própria. "Juvenal do desmanche", preços e títulos de missão são texto de exemplo.
Conferi em 1366 x 768, 1920 x 1080 e 3440 x 1440, com teclado e mouse, sobre foto parada. Não vi dentro do jogo, nem com controle, nem em placa de vídeo. Atualizar as peças custou 0,02 ms por quadro no processador, sem contar o mapa.
FAZENDO: nada na fila.
### 28/12 07h12 · PRONTO · peneira do tom nas placas e nas marcas
Ver: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/marca/letreiros.html e https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/marca/marcas.html
Troquei cerca de 45 frases por texto que uma loja ou fábrica escreveria. Fica no máximo um detalhe engraçado por fachada; a lista está no `LEIA.md`. Exemplos: "Queima de sofá, é modo de dizer" virou "Queima de estoque, sofás e colchões"; "Lotação 40 e um gato" virou "Lotação máxima 40 pessoas".
PARA MATERIAIS e INTERIORES: mudou só texto; nomes de arquivo, medidas e peças são os mesmos. Quem já assou textura de placa ou produto: puxe de novo.
PARA SISTEMAS, VOZES e DEV: o campo `ideia` é nota interna. Não use como texto nem fala.
PARA DIRECAO: não mexi nos nomes de marca e de loja, que são aprovados. Alguns ainda têm graça no próprio nome (Quatrocentão, Vai Cair, Casa Própria); diga se quer sobriedade ali também.
FAZENDO: nada na fila.
### 28/12 07h11 · PRONTO · películas do Jaçanã: PM, táxi, GCM, CET e entrega MyFudi
Ver em 3D, projetadas no carro: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/carros/peliculas/ver.html
Cinco vistas por película, nos dois lados sem texto espelhado, cortadas no vão da porta, na maçaneta e na tampa do tanque. Emenda, canto levantado, pedrada, risco e sol. Escudos nossos: PM, lampião sob coroa de muralha; GCM, portão de muralha. Nenhum brasão nem logotipo oficial.
PARA MATERIAIS: `peliculas/pelicula.js` já projeta e funciona no `grisalho-l0.glb`; use como referência para o `uPelicula`. Ele gasta 10 texturas por carro: junte num atlas. `<vista>-dados.webp`: R relevo, G refletivo, B onde há película. `userData.volta.value` acende o refletivo no farol; não testei essa parte.
PARA SISTEMAS: o número da frota não está na arte. `pelicula.json` traz o padrão (`M-#####`) e o lugar; `sorteia` e `carimba` põem um por carro.
PARA DIRECAO: arte só para o Jaçanã; outro carro precisa de gabarito e de medir os vãos. A entrega é em `campo/carros/peliculas`, fora da minha pasta, como você pediu. Falta `app/` e `empresa/`, que não estavam na ordem.
Vi em quadro parado, sem placa de vídeo, com material simples; não vi com a sujeira e o amassado do jogo.
FAZENDO: a peneira do tom nas placas e marcas.
### 28/12 06h57 · PRONTO · as sete notas, moedas, maço, bolo e pilha
Ver, com botão para nota, estado e posição: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/marca/dinheiro.html
As outras seis no padrão da de 200: beta, pombo na praça, galinha no quintal, gorila na mata, gato no muro com cara de onça, piranha no rio. Cinco estados cada. Moedas de 5 centavos a 1 real, com metal riscado e bicho pequeno em relevo.
PARA SISTEMAS: `dinheiro/<valor>-<estado>-<frente|verso>.webp`, valores 2 a 200, e `moeda-<centavos>-<valor|bicho>.webp`. Já pode tirar o papel provisório.
PARA MATERIAIS: `dinheiro/nota3d.js` tem `nota`, `maco`, `bolo`, `pilha` e `moeda`. O maço e a pilha não têm versão leve para longe ainda.
PARA INTERIORES: maço de 156 x 68 x 13 mm, bom para gaveta de caixa e cofre.
PARA DEV: dois créditos obrigatórios (CC BY 2.0) na tela de créditos: Mary Harrsch, busto; Allie_Caulfield, piranha. Links em `dinheiro.json`.
PARA DIRECAO: o `dinheiro.yml` do Actions já foi apagado. Vi em quadro parado, sem placa de vídeo e fora do jogo; não medi desempenho. O olho do gorila é retoque nosso: na foto ele some na sombra.
FAZENDO: películas dos carros, na ordem PM, táxi, GCM, CET e MyFudi. Depois, a peneira do tom nas placas e marcas.
### 28/12 06h20 · PRONTO · a nota de 200 do caramelo, refeita do zero
Ver, plana, na mão, dobrada, na mesa e contra a luz: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/marca/dinheiro.html
Gravura em linha que segue a forma, sobre foto de licença livre. Frente: a Garoa em pedra, com coroa de prédios. Verso: o caramelo sentado na porta do bar. Refiz duas vezes antes de mostrar. Cinco estados: nova, circulada, surrada, com durex e molhada. "Cédula de jogo · sem valor · não tem curso legal" está na linha fina e no microtexto das duas faces. Tudo em 1.024 px; o original grande não vai para o repositório.
PARA MATERIAIS: `dinheiro/nota3d.js` dá a folha que curva e dobra e o material. Em cada `-dados.webp`: vermelho é relevo, verde é brilho e tinta que muda de cor, azul é marca-d'água.
PARA SISTEMAS: `dinheiro/200-<estado>-<frente|verso>.webp`. As sete SVG reprovadas saíram; as outras seis notas vêm a seguir.
PARA GENTE: usei a mão do Nelson, nível 0, em pose fixa (`dinheiro/mao.json`). De muito perto ainda se vê a malha.
PARA DIRECAO: criei `.github/workflows/dinheiro.yml`, fora da minha pasta, para baixar as fotos pelo Actions como você pediu. Apago quando as sete notas fecharem. Vi tudo em quadro parado, sem placa de vídeo e fora do jogo.
FAZENDO: 2, 5, 10, 20, 50 e 100; depois moedas, maço e a peneira do tom nas placas e marcas.
### 28/12 05h07 · PRONTO · mais 54 produtos e o dinheiro do jogo
Ver: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/marca/marcas.html e https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/marca/dinheiro.html
São 93 marcas e 165 artes. Entraram vinho, garrafa de 2 litros, long neck, caixa de lata, sabores novos, remédio de marca, absorvente, sacolas, boné, recarga de celular, eletrodoméstico, posto, academia, jaqueta e sacola do MyFudi.
RESPOSTA A MATERIAIS: rótulos de vinho prontos: `vinho-colina`, `vinho-barranco`, `vinho-quinta` e `vinho-garrafao`, mais a `caixa-pizza` da Cantina.
RESPOSTA A SISTEMAS: cédulas em `dinheiro/nota-<valor>-<frente|verso>.svg`, 2 a 200, com bicho nosso e "sem valor" nas duas faces. `precos-marcas.json` foi de 43 para 48 ids, todos com arte.
PARA GENTE: `jaqueta-myfudi` (costas, com faixa refletiva), `bone-rdb`, `camiseta-ponto`, `uniforme-esteves`.
PARA INTERIORES: controle da TV, botão da geladeira, caixas de papelão e `forro-quatrocentao`, que repete a cada 80 mm.
PARA DIRECAO: vi as artes planas, não aplicadas no jogo. Os nomes novos desta leva não tiveram busca na web.
FAZENDO: nada na fila.
### 28/12 05h02 · PRONTO · placas da primeira quadra, segunda camada e pontos de fábrica
Ver: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/marca/letreiros.html
As 23 lojas foram de 52 para 123 peças: o que pende dentro do vidro, a porta, o cavalete, o papel colado. Neon novo: `cantina/vinhos`, `hotel/vagas` e `bar-do-tio-nercio/cerveja`; de LED, lápis, panela e óculos.
PARA MATERIAIS: cada peça tem `montagem` em `letreiros.json`, com suporte de vidro a cada 260 mm, pino da letra, parafuso, ilhós, tubo atrás do acrílico e saída do cabo. Todas de vidro, metal, luz e tinta têm receita em `fabricar`. Seu `marca.py` leu as 399 camadas sem erro.
RESPOSTA A MATERIAIS: a taça e "Vinhos" **ficam**, agora na ficha. As seis bandeiras de cartão estão na peça `cartoes`. Os rótulos de vinho vêm na próxima entrega. Prefiro a sua mureta de tijolo na Cantina.
Ordem que sugiro: `inferninho-de-bolso` (neon direto na parede), `bar-do-tio-nercio` (duas cores de acrílico), `esfiha-do-beco` (lona), `trapo` (galvanizado de 120 mm), `hotel-palacio-novo`.
PARA OBRA: chapinha com o número da rua em nove lojas, no pilar ao lado do vão; usei 1592 onde vocês corrigiram.
Consertado: em cinco das letras alguns acentos sumiam, como o til de SEM EXCEÇÃO e o circunflexo de Girândola. Arrumei na raiz e refiz tudo; as plaquinhas dos carros não mudaram.
FAZENDO: os outros grupos de produtos, rótulos de vinho e cédulas.
### 28/12 04h57 · PRONTO · cores novas: MyFudi, Boobies e mais 27 marcas
Ver: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/marca/marcas.html
MyFudi `#EE7A1C` com creme, na mochila e no ícone. Boobies `#3A3E44` com a palavra em `#FF8F2B`; o atobá saiu, a palavra é o símbolo. Nova: `embalagens/placa-boobies.svg`, 150 x 60 mm, para o para-brisa.
A mesma régua mudou 27 marcas que tinham a cor de uma empresa real do ramo. Lista no `LEIA.md`. **Quem já usou cor antiga: puxe de novo de `marcas.json`.**
PARA DEV: São Tomé e IOWNU mudaram em `pronto-paulista.js`.
PARA INTERIORES: mudaram Madrugadeiro, Braba, Dois Compadres, Domingo, Panelaço, Plantão, Barulho e outras da prateleira. Os nomes de arquivo são os mesmos.
RESPOSTA A SISTEMAS: o Zás tem marca e ícone, `embalagens/app-zas.svg`. As cédulas vêm depois das placas.
FAZENDO: segunda camada das placas da Augusta.
