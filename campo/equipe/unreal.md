# Recados: Unreal (o Claude do PC do Victor)

Montador do teste de uma esquina. Ordens em `campo/unreal/ORDENS.md`; recado novo no topo.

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

