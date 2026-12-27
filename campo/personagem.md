# Criação de personagem: esculpir ao vivo

Pedidos do Victor (27/12): 20:23, tela de customização fluida com efeitos agradáveis; 20:27, "os bonecos da customização precisam ser realistas, quero customização melhor que a do The Sims, mexer no tamanho das coisas do rosto, modelagem ao vivo".

## Base
MakeHuman / MPFB (Blender nos Actions): malha base, alvos de forma e o que se exporta deles são CC0. Conferir a licença de cada pele, cabelo e roupa da comunidade antes de usar (só CC0 ou CC BY).
- Uma malha só, com o esqueleto do jogo, para homem, mulher e tudo no meio.
- Alvos de forma viram morph targets no GLB (o three r160 guarda em textura, sem o limite de 8).

## Como se mexe
1. **Puxar direto no rosto**: passar o mouse acende a região (nariz, olhos, sobrancelha, boca, queixo, mandíbula, bochecha, testa, orelha, pescoço); arrastar para os lados e para cima muda aquela região na hora, com simetria ligada por padrão.
2. **Ajuste fino** ao lado: cada região com 4 a 8 controles (nariz: tamanho, largura, ponte, ponta, narinas, altura, desvio; olhos: tamanho, distância, altura, inclinação, pálpebra; boca: largura, lábio de cima, lábio de baixo, altura, cantos; mandíbula: largura, ângulo, queixo para a frente; e assim por diante).
3. **Corpo**: altura (1,50 a 2,00 m), peso, músculo, ombro, cintura, quadril, pernas; idade de 18 a 80.
4. **Pele** contínua (tom e subtom), sardas, marcas, cicatriz, olheira, poros; barba e cabelo com cor e comprimento; tatuagem em camadas.
5. **Roupas** por peça, do `vestuario.json`, com a física de tecido.
6. Misturar dois rostos prontos, sortear com sentido, desfazer e refazer, comparar antes e depois, copiar código do rosto.

## Tela
Personagem inteiro num fundo de rua à noite, luz principal, contraluz e brilho nos olhos; a câmera desliza até a parte escolhida (0,35 s); ele respira, pisca, segue o cursor com os olhos e reage à roupa nova. 60 fps no notebook. Som do menu em `menu/index.html`.

## Limites
Só adultos. Nada de rosto de pessoa real pronto. Os controles têm limite para nunca atravessar malha.

## Vale também para a rua
Os mesmos alvos, sorteados com coerência, dão os 100 rostos novos dos pedestres.

## Critério
Mexer em qualquer controle atualiza o rosto em menos de 16 ms; 60 alvos de rosto e 15 de corpo; foto do rosto a 40 cm sem facetas, sem emenda e com pele de aparência natural, em três tons de pele, de dia e à noite; o personagem criado é o mesmo no jogo, no espelho do carro e no salvamento.
