# Nélson, da Quitanda

63 anos, 1,71 m. Baixo, largo, barrigudo e forte de carregar caixote. Está de pé desde as duas e meia da manhã. Calmo, seco, faz graça sem rir. **Inventado, de ninguém real.**
Fotos em `fotos/`: cabelo e bigode num manequim sem rosto; corpo e manias no corpo de medida, com malha neutra. **O rosto ainda não existe:** nasce no MetaHuman, com o PC.

| Arquivo | O que é |
|---|---|
| `alvos.json`, `ficha.py` | os números; o script preenche corpo, pele e olho |
| `nelson_cabelo.abc`, `nelson_bigode_sobrancelha.abc` | grisalho fio a fio (branco misturado, não tinta cinza); a cor de cada fio vem em `groom_color` |
| `nelson_corpo.glb` | corpo com osso e peso, para a Moda vestir |
| `nelson_poses.json` | parado e as três manias, para a Anima partir delas (sem dedos) |

## Rosto
**Parta do ELE 3** (`gente-metahuman-ELE.jpg`): já tem a testa e a carne certas. Misture 25% de um preset mais velho e **de nariz diferente**.

| Medida (mm, de frente) | | Medida | |
|---|---|---|---|
| Largura do rosto | 147 | Boca | 54 |
| Mandíbula | 126 | Cada olho / vão | 29,5 / 34,5 |
| Sobrancelha ao nariz | 63 | Pupilas | 64 |
| Nariz ao queixo | 68 | Pescoço | 122 |
| Nariz (asas) | 43 | | |

- **Osso:** testa alta e larga, nariz grosso com a ponta caída 2 mm, maçã pesada, queixo largo com papada pequena. Orelha 6% maior, lóbulo comprido: a idade cresce ali.
- **Olho:** pequeno, castanho, pálpebra caindo por fora. Pé de galinha fundo de apertar o olho no sol do Ceasa, bolsa leve.
- **Boca:** quase escondida pelo bigode; canto direito 1,5 mm mais alto. É a única pista de que ele está brincando.
- **Ruga:** três linhas na testa, a do meio mais funda; sulco do nariz à boca; pescoço com dobra. Nada de rosto esculpido em pedra: a pele é macia e gasta.
- **Pele:** clara, rosada (208, 166, 140). Nariz, maçã e orelha vermelhos de madrugada fria. Nuca mais escura que a testa. Duas manchas de sol na têmpora esquerda.

## Mão: é onde ele mais trabalha
19,3 cm, punho de 18,5 de volta. Dedo grosso e reto, junta larga, unha curta e quadrada com terra no canto. Palma com calo amarelado na base dos dedos, rachadura fina no polegar direito, veia alta no dorso, um esparadrapo no indicador esquerdo. Aliança funda, que não sai mais.

## Cabelo e bigode
Entrada funda, coroa rala, penteado para trás com a mão molhada; lado mais cheio. Bigode de 1 cm, grisalho, cobrindo o lábio de cima, com a ponta caída. Sobrancelha cheia, com fio fora do lugar. Barba feita ontem. Escala do cabelo: largura do crânio acima da orelha dividida por 15,0; ou rode `../cabelo-gente/mede_cranio.py` e eu gravo na medida.

## Três manias
1. **O lápis na orelha.** A cada freguês ele tira, anota no papelão ou no caderno e devolve. Às vezes procura o lápis com ele na orelha. *Mão direita; 0,6 s para ir, 0,4 para voltar.*
2. **Vira a fruta.** Pega, gira com os dois polegares até achar o lado bonito, devolve com esse lado para a rua. Faz isso conversando, sem olhar. *2 a 3 s, a cada 15 ou 20.*
3. **Limpa a mão no avental** antes de tocar em dinheiro ou apertar a mão de alguém: duas passadas na barriga, uma palma e depois o dorso. Mesmo com a mão limpa. *1,2 s.*

**Parado:** peso numa perna, costas curvas, mão no balcão. Quando a pilha treme, a mão chega antes da cabeça.

## Roupa: quem faz é a Moda
Pedido em `campo/equipe/moda.md`. Camisa xadrez de manga dobrada até o meio do antebraço, camiseta branca por baixo, **avental verde-garrafa** gasto na barriga, calça de brim com cinto, sapatão de borracha. Eu prendo no osso quando chegar.

**Ainda não:** nada testado na Unreal.
