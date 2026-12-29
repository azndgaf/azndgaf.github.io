# Régua de detalhe (Victor, 28/12/2026)

Ele viu a brita na chuva, amou o relevo e pediu: **"quero esse nível de detalhe em tudo".** Vale para toda peça que o jogador chega perto.

## As cinco perguntas
Encoste a câmera a 40 cm, com luz rasante. Passou se:
1. **Tem altura?** A superfície sobe e desce de verdade; não é desenho de relevo.
2. **O brilho varia?** Nenhuma peça tem uma rugosidade só. Gasto brilha, sujo apaga.
3. **Conta uso?** Dá para dizer onde a mão pega, onde o sol bate, onde a chuva escorre.
4. **É irregular?** Dois iguais lado a lado têm diferença visível.
5. **Molha certo?** Cada material muda do seu jeito na chuva.

Uma resposta "não": volta.

## Três exemplos que ele deu
| | Seco, de perto | Uso | Molhado |
|---|---|---|---|
| **Pneu** | sulco com fundo, risquinho nas travas, pelinho de borracha do molde, letra em relevo na lateral, marca nossa, medida e seta | banda cinza e lisa no meio, preta no sulco; pedrinha presa; pó de freio perto do aro; lateral ressecada com microtrinca | preto fundo, filme de água no sulco, brilho só na lateral |
| **Porta de aço e metal da loja** | lâmina com dobra funda, amassado de chute, solda, furo do cadeado, trilho com graxa, rebite | tinta em três camadas com lasca, ferrugem começando na borda e escorrendo, metal polido na maçaneta e no puxador, cola velha de cartaz, pichação **por cima** do relevo | fio de água por lâmina, gota pendurada na borda, ferrugem mais escura |
| **Fruta** | casca de laranja com poro e brilho de cera, banana com pinta e quina, maçã com risco e pontinho claro, mamão manchado, melancia com listra irregular, cabinho e folha | uma batida, uma verde demais, uma murcha em cada banca; etiqueta torta em algumas; pó no abacaxi | gota redonda inteira na cera, casca que absorve não brilha |

## Onde gastar
Memória da placa é curta (5,5 GB). **Textura de detalhe pequena que se repete, 1K, dividida por muitas peças**, mais máscara de uso, em vez de 4K por objeto. O detalhe some entre 3 e 8 m. Primeiro o que a mão toca: pneu, maçaneta, porta de aço, balcão, fruta, embalagem, volante, guidão, roupa, pele.

## Leve de propósito (Victor: "vamos otimizando o que der, pra não ficar enorme")
Medido em 28/12: as 161 texturas exportadas, todas inteiras na placa, dariam perto de **490 MB**; os arquivos somam 178 MB. Cortes que não se veem:
1. **Uma textura, um arquivo no projeto.** A quitanda traz 23 texturas idênticas às da `obra` (`T_reboco_*`, `T_metal_*`, `T_concreto_*`, `T_granito_*`, `T_cimento_*`, `T_porta_enrolar_*`, `T_atlas0`, `T_sala_*`). Aponte para a que já existe e não importe de novo. Toda loja nova segue isso.
2. **4K só na cor e no relevo do asfalto.** Rugosidade em 2K; calçada e cimento em 2K. Use *Maximum Texture Size* na Unreal; o arquivo original fica. Só isso tira uns 100 MB.
3. **Material mestre só um por família** (pedra, metal, vidro, tecido, casca, tinta), e o resto é instância.
4. **Streaming de textura ligado**, com piscina de 2,5 GB, e textura virtual para a parede dos prédios.
5. **Instância** para tudo que repete: produto, fruta, bicicleta, cadeira, lixeira.
6. **Longe é barato:** carro a mais de 25 m usa `-l1`; interior de loja só existe a menos de 40 m; sombra só do que está perto.
7. **O jogo final** mede no máximo **3 GB** para esta esquina. Acima disso, alguém explica por quê.

A cada entrega: quantos MB entraram, quantos triângulos, quantos ms custou.
