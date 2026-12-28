# Chão que varia

Dezesseis pisos em camadas, misturados na conta por lugar. Fotos: `fotos/antes-depois.webp` (bancada, mesma pose), `fotos/no-jogo.webp` (dentro do jogo) e `fotos/doze-calcadas.webp` (teste, um piso a cada 3 m; na rua cada lote tem um só).

## Ligar
`node campo/letreiros/chao/ligar-chao.mjs PASTA/paulista`, depois de `campo/luz/ligar-obra.mjs`. Vale em `?augusta=nova`. `?chao=nao` volta ao chão da Obra; `?chao=leve` usa 512 em vez de 1024.

## O que varia
- **Pista:** a rua é refeita em trechos de uns 23 m, ora de fora a fora, ora numa faixa só, com emenda. Asfalto novo, velho com pedra à mostra, couro de jacaré onde a base cedeu, remendo, tampa com anel, freada, óleo, faixa gasta e resto da faixa antiga, pó na sarjeta, folha e papel.
- **Calçada, sorteada por lote:** mosaico em onda, losango e faixa, ladrilho, cimento, intertravado, placa, granito, caco vermelho, miracema. Terra e grama só quando pedidas. Cor e desgaste próprios, peça trocada, trinca, musgo na junta, chiclete, encardido no canto e meio pisado.
- **Raiz:** trinca e terra em volta de cada árvore da Obra, nas oito mais perto da câmera.

## Para a Obra dizer onde vai cada um
- **Piso do lote:** no segundo número de `mater` (`vOM.y`), 100 + o número do piso na lista `PISO` de `chao.js` (de 4 a 15). Exemplo: 111 é granito. Sem isso, sorteio pelo número do lote.
- **Concreto e tátil da Paulista** (tipos 5 e 6 da Obra) não são tocados.
- `vesteObra(THREE, obra, { chao: true, tam, raizes: [[x, z, raio, força]], onibus: nº da faixa de concreto, tampas: [pista, calçada] de 0 a 1, geral: [idade, umidade, sujeira, uso] de 0 a 1 })`.
- **Tipo por lugar:** vem do `obra/js/chao.js`, pela troca de texto que a Obra faz em `carga.js` (`casaChao`). Quem mudar os trechos que ela procura em `chao.js` e `masp/obra.js` desliga isso: aparece um aviso no console.
- **Idade, umidade, sujeira e uso** ainda vêm de um ruído do lugar, somado a `geral`.

## Para Som e Física
`TOQUE` em `chao.js`: por piso, o som do passo e o atrito seco e molhado. São valores de jogo, não medidas. O número do piso ainda não chega até vocês: falta uma função que responda por x, z.

## Conta
- **Texturas:** 16 no material do prédio e do chão, contadas no jogo com `?masp=novo&augusta=nova`. É o teto do Direct3D: **ninguém pode somar mais uma.** Para caber, cor e dados foram para uma pilha só.
- **Memória de vídeo, calculada:** cerca de 200 MB em 1024 e 50 MB em `?chao=leve`. Arquivos: 12,9 MB.
- **Não medido:** quadros na placa, Direct3D de verdade.

## Pisca
O grão borra antes de ficar menor que o ponto da tela (`mFiltro`, 1 ligado). Medido na bancada, 1280 x 720, sem placa, câmera andando 1 cm: pontos do asfalto que mudam mais de 12 em 255, de **15,3% para 2,3%**.

## Falta
Tachão, buraco com cavalete, placa solta que espirra, degrau entre lotes, posto, garagem e feira. Os três primeiros e o degrau pedem malha da Obra.

Refazer as texturas: `python3 ferramentas/chao.py fonte PASTA/paulista/assets/tex chao/tex`.
