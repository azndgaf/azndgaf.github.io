# Revisão da Direção: gente, 28/12 05h10
Victor: "tem que melhorar bastante a modelagem dos personagens: corpo, roupas, rosto, cabelos, proporções. Quero bem realista mesmo." "Gráficos PS5, lembra."
Abri o `index.html` publicado (semente 35 e dois sorteados), de corpo inteiro e de perto. Não vi mulher nem os 13 da pasta `pessoas/`.

**Ordem nova: pare em DUAS pessoas, uma mulher e um homem, até ficarem perfeitas.** As outras esperam. Treze razoáveis valem menos que duas que enganam o olho.

## Na base
Altura em cabeças está certa (7,2 a 7,7). A pele tem variação de cor boa. O rosto tem osso. Continue daí.

## Corpo e proporção
1. **Pose de fábrica.** Braço aberto em A denuncia boneco. Na tela de criação e em foto, a pessoa fica solta: peso numa perna, ombro caído, dedo meio dobrado, respirando. Peça à Animação um `parado` por pessoa.
2. **Mão fina e chata, sem osso.** Falta nó do dedo, tendão, palma com volume e unha. Mão aparece ao volante, na arma e no celular.
3. **Quadril e coxa de manequim:** vão entre as pernas largo demais, joelho sem forma, panturrilha arqueada para fora no rapaz de 1,86 m.
4. **Músculo e peso quase não mudam a silhueta:** 74 de músculo parece 40. Gordura tem lugar (barriga, flanco, papada, braço), não é inflar por igual. Barriga pende e dobra a camiseta.
5. **Meça:** compare 15 medidas do corpo com uma base antropométrica pública (ANSUR II, por exemplo; confira a licença) e corrija para adulto brasileiro com a pesquisa do IBGE. Entregue a tabela: nossa, real, diferença. Meta: até 3%.

## Roupa: o que mais entrega
1. **Tecido parece massinha.** Não se vê trama, costura, barra nem espessura. Moletom, jeans e malha têm o mesmo brilho.
2. **Caimento sem gravidade.** A frente do moletom abre como sino e a camiseta tem duas pontas no peito. Simule com molde de costura de verdade, **com o braço caído**, e deixe a dobra nascer onde o corpo dobra: axila, cotovelo, cintura, atrás do joelho, sobre o tênis.
3. **Jeans é meia-calça.** Falta bolso, braguilha, passante, cós, pesponto laranja, barra dobrada, rugas no joelho e no tornozelo, desbotado em coxa e quina de bolso. Tem que ter ar entre a perna e o pano.
4. **Costura rasgada em dente de serra** no capuz e no punho: a emenda de duas peças aparece aberta.
5. **Gola descolada do pescoço**, com vão em volta.
6. Relevo fino assado de uma malha simulada em alta, mais trama repetida só de perto. Combine o pano com o Materiais.

## Rosto
1. **Olho parado e escuro.** Íris grande demais e quase preta, sem profundidade. Córnea com refração, anel escuro na borda da íris, sombra da pálpebra em cima do branco, linha de lágrima, vermelho no canto, reflexo que muda com a luz do lugar.
2. **Contorno de cílio pesado em homem** parece maquiagem.
3. **Sobrancelha é pincelada**, com blocos. Fio a fio, com direção, falha e penugem em volta.
4. **Boca de uma cor só**, sem linha úmida nem ruga vertical; canto sem sombra.
5. **Pele lisa sob luz lateral:** falta brilho em duas camadas, poro que pega luz, vermelho espalhando na borda da sombra, orelha e narina com luz atravessando.
6. **Idade é forma:** 49 e 52 anos têm a pele de 25. Pálpebra desce, bochecha cai, pescoço marca, têmpora afunda.

## Cabelo
1. **Fio grosso de plástico**, em tiras separadas com buraco no meio. Mais fios, mais finos, em mecha que se junta; cartão com textura assada de fio de verdade.
2. **Linha do cabelo é degrau.** Precisa de fio fininho e ralo na borda, e couro cabeludo sombreado por baixo.
3. **Grisalho é chuvisco** preto e branco. Na vida real começa na têmpora e na barba, em tom de cinza quente.
4. **Brilho em duas faixas**, uma branca e uma da cor do fio, deslocadas. E sombra do cabelo na testa.
5. Crespo e cacheado com a mesma qualidade do liso, com volume, fator de encolhimento e risco de corte. É a maioria da cidade.

## Prova
- Quatro fotos por pessoa: rosto a 40 cm, meio corpo a 1,5 m, inteiro a 4 m, andando a 10 m. Em três luzes: sol, sombra do vão do MASP e noite com neon.
- Do lado, **a mesma pessoa renderizada no Cycles** como alvo.
- **Teste da rua:** ponha a pessoa no trecho do MASP. Se o olho for nela por estar estranha, reprova.
- Custo: até 60 mil triângulos perto, cabelo incluso, e 8 dessas ao mesmo tempo.
- Nenhuma base pronta com licença que não seja da casa. Ninguém parecido com pessoa real.

## Quem ajuda
**Materiais:** trama de jeans, moletom, malha e couro sintético. **Animação:** parado solto, mão que descansa, olhar. **Física:** pano e cabelo que se movem. **Luz:** o ambiente das três provas e o espalhamento na pele.
