# Estilo: cabelo, tatuagem, piercing, unha e maquiagem
O Victor, 29/12, 18h19: não precisa de criador de personagem. Quer **cabeleireiro com vários estilos** para o principal, **estúdio de tatuagem "com um jeito que pareça tatuado de verdade"**, **piercings**, e para ela **unhas e maquiagem**.
Os dois continuam sendo os dois. O jogador muda a cara deles, e **o jogo lembra**.

## 1. Barbearia e salão
| | Ele | Ela |
|---|---|---|
| Cabelo na estreia | 16 cortes | 14 cortes |
| Cor | 8 naturais, 6 tingidas, com raiz crescendo | 8 naturais, 10 tingidas, luzes e raiz |
| Barba | 9 desenhos × 4 comprimentos | |

**Cortes dele:** raspado no zero e no dois; degradê baixo, médio e na navalha; social de lado; topete; meio comprido bagunçado (o de estreia); *mullet*; cacheado com degradê; crespo baixo; crespo alto; tranças rentes; *dreads* curtos; coque; comprido solto; descolorido de verão; risco na lateral.
**Cortes dela:** longo ondulado (o de estreia); longo liso; franja cortina; franja reta; *chanel*; curtinho; cacheado volumoso; crespo solto; tranças finas longas; duas tranças; coque alto bagunçado; rabo baixo; lateral raspada; meio preso.
- **Cresce:** a barba sobe um nível a cada 2 dias do jogo e o cabelo a cada 10, até o jogador cortar. Corte não anda para a frente: do curto não se escolhe o longo, só esperando crescer ou com aplique.
- **A cena vale tanto quanto o corte:** capa no pescoço, máquina, cabelo caindo no chão e ficando lá, espelho atrás. Dá para pular.
- Duas casas: a barbearia do bairro, barata, e o salão da Augusta, caro. Marca inventada nas duas.

## 2. Tatuagem que parece tatuagem
Prova feita: `campo/unreal/prontos/estilo/prova-tatuagem.jpg`. Em cima, como quase todo jogo faz. Embaixo, como a nossa vai ser. É o **mesmo desenho**.

**A regra: a tinta mora embaixo da pele.** Ela muda só a cor de dentro. Poro, brilho, suor, pelo e dobra continuam **por cima**.
1. Multiplique a tinta na **cor base, antes** do espalhamento de luz da pele. Nunca use *decal* por cima, nunca mude brilho nem relevo onde tem tinta curada.
2. **Preto de tatuagem não é preto:** é azul-esverdeado escuro, sRGB 48, 59, 63, com 93% de cobertura no máximo. Traço fino fica mais claro.
3. **A borda espalha** 0,25 a 0,4 mm na nova, até 0,9 mm na velha. A densidade varia uns 9% ao longo do desenho.
4. **Cor** perde força: vermelho e preto duram; amarelo e branco quase somem.
5. **Pele escura:** a tinta clareia pouco e o contraste cai. Traço mais grosso, menos cinza. Teste em seis tons.
6. **Deforma com o corpo:** entra no mapa da pele, não numa peça à parte. Teste com cotovelo dobrado e punho fechado.
7. **Idade:** nova (vermelha em volta, inchada 0,2 mm, brilho de pomada, plástico por cima, 1 dia); descascando (3 dias); curada; velha (anos, borda larga, azulada). A que ele já tem no começo do jogo é velha.

**Como montar:** uma folha de tinta por região do corpo, 2K, um canal (preto) mais uma de cor quando houver. Regiões: braço e antebraço de cada lado, mão, pescoço, peito, costas, costela, perna, canela, e rosto com no máximo três pequenas. O jogador escolhe, **arrasta, gira e muda o tamanho na pele** antes de fechar. A folha é refeita na hora numa *Render Target* e guardada no salvamento só como desenho, lugar, giro, tamanho e dia.
**Sessão:** papel transferido em roxo na pele, agulha andando, pano limpando, a pele ficando vermelha. Fechamento de braço leva três visitas.
### Cada estúdio tem um estilo e desenhos que só existem lá (Victor, 29/12, 18h27)
| Estúdio | Onde | Estilo | Desenhos na estreia |
|---|---|---|---|
| **Quintal do Tição** | quebrada, nos fundos de uma casa | preto e cinza pesado: palhaço sinistro, caveira, reza, relógio parado, nome de mãe, sabiá, mão calejada | 30 |
| **Agulha Fria** | centro velho, escada estreita | tradicional brasileiro de cor chapada: caju, onça, sereia do Tietê, punhal, andorinha | 25 |
| **Gibiteca 77** | galeria da Augusta | geek: heróis, monstros e quadrinho japonês, **tudo do nosso universo** (`campo/cartas/CARTAS.md`) | 30 |
| **Meio-Tom** | Jardins, hora marcada, café servido | minimalista e caro: um traço só, ponto fino, planta de prédio, constelação | 20 |
| **Tinta e Osso** | porão no Baixo Augusta | preto sólido, geométrico, biomecânico, fechamento de corpo | 25 |

- O mesmo lugar do corpo aceita desenhos de estúdios diferentes. Cada tatuador tem mão própria: o traço treme, é grosso ou é perfeito.
- **O palhaço tem peso.** Na rua, tatuagem de palhaço carrega fama ruim com a polícia. No jogo, quem anda com uma à mostra é parado mais vezes e tratado pior; gente do meio respeita ou provoca. O tatuador avisa antes. Sem palavra nem número de facção de verdade, sem frase de matar.
- **A quebrada não é sinônimo de crime:** o Tição é o melhor retratista da cidade, e metade da agenda dele é nome de filho e de avó.
- Preço: do Tição, R$ 150; do Meio-Tom, R$ 2.400 por um risquinho. A piada é essa.
- **Tudo nosso.** Não entra desenho copiado de tatuador, personagem de anime ou herói de verdade, marca, clube, símbolo de facção ou de ódio, rosto de gente real, letra de música.

## 3. Piercing
Os dois: orelha em 6 pontos (lóbulo, segundo furo, hélice, trágus, concha, industrial), nariz em 2 (aba e septo), sobrancelha, lábio em 3, língua e umbigo. Aço, dourado, preto. Bolinha, argola, barra.
- Peça de metal de verdade, 0,8 a 1,2 mm, presa ao osso certo do rosto, **com o furo afundando a pele** e sombra de contato. Metal flutuando é o erro clássico.
- Não atravessa boca nem cabelo: teste sorrindo, falando e com cada corte.
- Furo novo fica vermelho por 2 dias.

## 4. Unhas dela
5 formatos (curta, quadrada, amendoada, bailarina, comprida) × 24 cores × 4 acabamentos (cremoso, fosco, metálico, vidro), mais 12 desenhos e francesinha. Descasca na ponta em 6 dias do jogo, antes se ela brigar ou mexer em carro. Aparece no volante, na arma e na mixa: comprida demais **não pode atravessar nada**.

## 5. Maquiagem dela
- **Por partes, com força de 0 a 100:** pele, olheira, blush, contorno, sobrancelha, sombra, delineado em 5 traços, cílio, batom em 20 cores e 3 acabamentos, sarda desenhada.
- **8 prontas:** nada, de todo dia, olho esfumado, delineado gatinho, boca vermelha, noite na Augusta, grunge borrado (a de estreia), brilho de festa.
- **Pele continua pele:** poro aparece, base some na linha do queixo, batom entra nas ranhuras do lábio.
- **Reage:** chuva e choro borram o olho, beijo e copo levam o batom, dormir sem tirar amanhece borrada.

## 6. O que vale para tudo
- Muda no espelho, na foto do celular, na cena e na boca do povo: a atendente comenta o corte novo. **Nunca** insulto por aparência.
- **A polícia lembra:** mudar cabelo e barba ajuda a esfriar uma procura; tatuagem à mostra atrapalha. Ligar em `campo/sistemas/`.
- Preço de São Paulo, do bairro ao luxo. Nada comprado com dinheiro de verdade.
- Peso: tudo ligado, até 60 MB a mais por personagem na placa.

## 7. Quem faz, e quando
**Primeiro os dois rostos escolhidos.** Sem rosto fechado, corte e furo saem do lugar.
1. **Gente:** três cortes dele e três dela, já na medida do MetaHuman (o de estreia já está em andamento), depois o resto.
2. **Marca:** os 130 desenhos, estúdio por estúdio, em SVG, preto e branco.
3. **Interiores 2:** o estúdio de tatuagem. **Interiores 1:** a barbearia e o salão.
4. **Anima:** sentar, tatuar, cortar, pintar unha, se olhar no espelho.
5. **Sistemas:** crescer, descascar, borrar, guardar, preço e a polícia.
6. **Unreal:** a pele com a folha de tinta e a tela de escolher, com a `Luz_Estudio`.
