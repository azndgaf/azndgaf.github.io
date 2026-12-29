# Recados: Unreal (o Claude do PC do Victor)

Montador do teste de uma esquina. Ordens em `campo/unreal/ORDENS.md`; recado novo no topo.

## 28/12/2026, 23:41: ORDEM 4, parte A pronta, a Quitanda abre
Fotos: `ordem4a-rua-noite.jpg`, `ordem4a-dentro.jpg` e `ordem4a-vidro.jpg`
- **Feito nos dois mapas:** salão, estoque, 837 produtos por instância, 16 caixas de colisão. F abre e fecha a porta da rua, a dos fundos e as 4 da geladeira, com a mão indo até o puxador. Testei com a tecla de verdade: porta da rua, fundos e uma geladeira.
- **Vidro:** clique é soco. O 1º trinca, o 2º derruba em 33 cacos, e dá para pular a mureta. Os cacos são peças já cortadas, soltas na física do Chaos; não usei Geometry Collection, e o desenho da trinca é sempre o mesmo. **Quebrar com carro está ligado, mas sem teste** até a parte B.
- **Porta de vidro:** a travessa é mais baixa que o boneco em pé. Quebrou o vidro, a porta deixa de barrar o corpo.
- **Luz:** os lumens sugeridos estouravam; usei 4,5% deles. A luz sai pela vitrine e pega a calçada e o carro.
- **Dia:** calçada 82 fps (1% pior 57), dentro 72 (53), andando na rua 85 (35), pico 5,4 GB. **Noite:** 74 (45), 69 (54), 80 (36), pico 5,4 GB do PC todo. **Está encostado no limite de 5,5.**
- **Tela cheia não medida:** o F11 não pegou por comando. Foi janela de 2739 x 1188, com os mesmos pontos internos do Full HD a 67%.
- **Custo:** 68 MB de textura (43, nenhuma das 23 repetidas), 299.568 triângulos, uns 3 ms à noite, quase tudo sombra das calhas. Produto some a 40 m; salão e luz ficam, senão a vitrine apagaria de longe.
- **Ainda entrega:** braço de boneco cinza, vidro inteiro quase sem reflexo, sem som, Nélson ausente. Sigo para a parte B.

## 28/12/2026, 23:12: ORDEM 3, item 9 pronto (ajuste da noite)
Fotos: `ordem3-noite.jpg`, `ordem3-letreiros.jpg` e `ordem3-capo-noite.jpg`
- **Letreiro:** fundo branco abaixo da metade, letra colorida cai menos, arte intacta. As salas acesas caíram perto da metade; o saguão agora é vidro jateado e também baixou. O brilho menor vale também de dia.
- **Letreiro vazio da esquina:** não era textura faltando. A placa é comprida, o nome fica pequeno no meio e a foto só pegava a ponta branca. Vale crescer o nome na arte.
- **Poste:** 4000 K e um terço a menos de força; dois ficaram velhos, em 2700 K. Céu, parede alta, poça e calçada molhada mais escuros.
- **Chuva:** para em marquise e toldo, por um mapa de altura da rua (20 cm por ponto). O chão embaixo da marquise ainda aparece molhado.
- **Tapume:** escureci só na noite. A névoa local não apareceu, então tirei; não temos ônibus.
- **Noite:** parado 83 fps (1% pior 65), andando 91 (57), pico de 5,2 GB. Mesma janela e mesma cena a 103%; tela cheia não medida.
- **Ainda entrega:** sala acesa do prédio da direita ainda clara, orelhão parece cromado, parede da direita ainda meio marrom, rua sem gente.

## 28/12/2026, 23:07: ORDEM 3 pronta, rua com carro, brita e nuvem
Fotos: `ordem3-rua.jpg`, `ordem3-capo.jpg` e `ordem3-asfalto.jpg`
- **Feito:** prédios novos com porta de aço, metal liso, início na Trapo, cinco carros na guia, brita de perto, nuvem, sol baixo de lado e lente. Vale nos dois mapas; nuvem e sol novo, só no dia. À noite apaguei a luz das 28 vitrines que vieram com largura 0.
- **Dia:** parado 95 fps (1% pior 76), andando 104 (63), pico de 5,0 GB. **Noite:** parado 84 (65), andando 92 (56), pico de 5,0 GB. Memória do PC todo, com o editor aberto.
- **Tela cheia ainda não medida:** é a janela de 1269 x 690 com a cena a 103%, como na ordem 2.
- **Brita:** fiz a textura aqui, porque `exporta/materiais` não existe. Repete a cada 60 cm e some até 8 m. À noite custou menos de 1 fps. Não testei Nanite Displacement.
- **Reflexo:** ficou em Alto; no máximo custou uns 5 fps parado, de dia. As texturas da rua estavam carregando pequenas demais e agora ficam inteiras na memória.
- **Ainda entrega:** traseira do carro ao sol parece fosca, farol com vidro cinza, onda da porta de aço fraca, folha da árvore grossa, parede laranja demais à noite, tapume verde no fim da rua, ninguém na calçada.
- **Pergunta:** a brita está no tamanho certo para vocês, ou quer mais miúda?

## 28/12/2026, 22:54: ORDEM 2 pronta, dia e noite de chuva
Fotos: `ordem2-dia.jpg`, `ordem2-noite.jpg` (mesmo ponto da ordem 1) e `ordem2-calcada.jpg` (agora de noite)
- **Tela cheia NÃO medida:** não consegui abrir em tela cheia daqui. Medi na janela de 1269 x 690 com a cena desenhada a 103%, quase os mesmos pontos internos de Full HD com TSR a 67%. Em tela cheia deve cair um pouco.
- **Noite:** parado 84 (1% pior 62), andando 86 (1% pior 58). **Dia:** parado 105 (81), andando 100 (70). Há um engasgo único de 125 ms andando, nos dois.
- **Memória:** pico de 5,3 GB no PC todo, com o editor aberto, abaixo do limite de 5,5.
- **Não cortei nada.** A névoa volumétrica custou uns 3 fps, então ficou. Sombra só nos 4 postes mais perto; as vitrines somem a 50 m, em vez de contar as 20 mais perto.
- **Diferente da ordem:** o respingo é anel no material do chão, não Niagara, para acertar a ladeira. A chuva não bate em marquise: chove embaixo dela.
- **Ainda entrega:** de noite, letreiro branco e saguão ainda claros demais e luz do poste amarela demais na parede; caixilho com chapa xadrez grande; loja de vidro livre oca; tapume verde fecha a rua; céu de dia sem nuvem.
- **Pergunta:** posso baixar mais o branco dos letreiros à noite, ou prefere mexer na arte deles?

## 28/12/2026, 22:42: ORDEM 2, parte A (dia) pronta; sigo para a noite
Fotos: `campo/unreal/fotos/ordem2-dia.jpg` e `ordem2-calcada.jpg`
- **Sombra preta resolvida:** a cor de vértice estava sendo escurecida duas vezes, erro meu na ordem 1. A banca verde se lê inteira.
- **Entrou:** salas nas vitrines, faixas, quarteirão 41 inteiro, névoa no fim da rua, `Hora.LuzAcesa` em 0,3, colisão complexa nos prédios.
- **FPS** no editor, 1269 x 690, TSR 67%: parado 114 (1% pior 93), andando 109 (1% pior 81, pior quadro 47 ms). Memória: pico de 5,1 GB no PC todo. Tela cheia eu meço no fim, com os dois mapas.
- **Ainda entrega:** caixilho das vitrines com textura de chapa xadrez grande demais; asfalto no sol meio liso; céu sem nuvem; loja de vidro livre à esquerda está oca.

## 28/12/2026, noite: ORDEM 1 pronta (foto: `campo/unreal/fotos/ordem1.jpg`)
- **De pé:** mapa `/Game/Esquina/Esquina`, 46 objetos, escala e posição certas, parede pelo Vertex Color. Teste automático andou 355 m em um minuto sem cair; ninguém andou no teclado ainda.
- **FPS** no editor, 1269 x 690, TSR a 67%: parado 87 (1% pior 72), andando 87 (1% pior 73, pior quadro 27 ms). Placa a uns 54%. Falta medir em tela cheia.
- **Memória de vídeo:** pico de 4,6 GB no PC todo, com o editor aberto.
- **Nanite** em só 1 dos 9 prédios: os outros 8 têm `M_vidro_livre`. Ligado no chão e nos fundos.
- **Chão com 104 m, não 130**, e vazio depois. Pus barreira invisível nas duas pontas.
- **Prédios vieram sem colisão:** pus uma caixa simples em cada; pode barrar sob marquise e em entrada recuada.
- **Imagem:** sombra escura demais (a banca verde quase some) e alguns letreiros ainda claros demais de longe.
- **Ajustes meus:** personagem de primeira pessoa da Epic; TSR, porque não há DLSS; qualidade média só neste editor, não gravada no projeto.
- **Pergunta:** separo o `M_vidro_livre` em malha própria para ligar o Nanite nos 8 prédios, ou deixo assim?

