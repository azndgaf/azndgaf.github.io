# Título, capa e menu: Cr1me Hed1ondo: São Paulo

Pedido do Victor em 27/12/2026. `index.html` nesta pasta é um protótipo que roda sozinho (abra no navegador): capa, menu principal, personagem, carregar, salvar, opções e créditos, com as transições e o som. Serve de referência de aparência, tempo e som; o código do jogo pode ser outro.

## Nome
- Nome escrito: **Cr1me Hed1ondo: São Paulo**. Em texto corrido, busca e título da página: "Cr1me Hed1ondo".
- Marca: duas linhas, CR1ME em cima e HED1ONDO embaixo, com os dois "1" na mesma coluna e em amarelo, formando um 11 na vertical; um "0" pequeno, só em contorno, acima da coluna (lê-se 0, 1, 1 de cima para baixo). Embaixo, "SÃO PAULO 011" em letra pequena e espaçada.
- A pasta e o endereço continuam `paulista/`.

## Identidade
| Papel | Valor |
|---|---|
| Fundo | asfalto molhado à noite, #0B1016 a #141C25 |
| Texto | branco de cal #F4F2EC; texto secundário concreto #AAB3BD |
| Destaque | amarelo de faixa de rua #F5B800 (os "1", a barra de seleção, números) |
| Painel | placa de rua: faixa azul #1464A5 com título branco, parte de baixo branca com texto escuro #14181D |
| Letra de título | Big Shoulders Display 700 e 900 (licença livre OFL) |
| Letra de menu e rótulos | Barlow Condensed 500 e 600, maiúsculas espaçadas (OFL) |
| Letra de texto | Barlow 400 e 500 (OFL) |
| Nome da rua no jogo | Pixo Reto SP (ver sinalizacao-e-pixo.md) |

No jogo, o fundo do menu é a própria cidade: câmera lenta sobre a avenida, desfocada e escurecida, no clima e na hora ao vivo. O protótipo usa luzes desfocadas e chuva só para dar o clima.

## Telas
1. **Capa:** marca grande no centro, "Aperte qualquer tecla". O primeiro toque libera o som (regra do navegador).
2. **Menu principal:** Continuar, Novo jogo, Carregar, Salvar, Personagem, Opções, Créditos. À direita, uma placa de rua resume o item escolhido.
3. **Personagem:** nome, corpo, tom de pele, rosto, cabelo, barba, roupa (perfis de vestuario.json), calçado, acessório, com prévia 3D girando.
4. **Carregar / Salvar:** seis espaços, cada um com lugar (nome da rua), dia e hora, tempo e clima, tempo de jogo. Gravar por cima pede confirmação.
5. **Opções:** volume dos efeitos, volume da música, legendas, qualidade, minimapa.
6. **Créditos:** autoria e lista de licenças.

## Movimento (tudo por transform e opacity, para manter 60 quadros)
| Coisa | Tempo e curva |
|---|---|
| Marca indo do centro para o canto | 620 ms, cubic-bezier(.22,.8,.24,1) |
| Tela que sai | some em 200 ms, desliza 30 px para a esquerda |
| Tela que entra | aparece em 300 ms com 80 ms de atraso, vem 30 px da direita em 420 ms |
| Barra amarela de seleção | desliza em 200 ms |
| Item escolhido | avança 12 px e clareia em 160 a 220 ms |
| Placa trocando de conteúdo | some 150 ms, troca, volta |
Com "reduzir movimento" ligado no sistema, sem animação.

## Som: "wom" grave, curto e baixo (sintetizado, sem arquivo)
Onda senoidal mais uma triangular uma oitava abaixo (30%), passa-baixa em 820 Hz, ataque de 28 ms e cauda de 140 ms.
| Ação | Frequência | Duração | Ganho |
|---|---|---|---|
| mover seleção | 166 a 122 Hz | 100 ms | 0,07 |
| abrir / confirmar | 148 a 76 Hz | 260 ms | 0,20 |
| voltar | 82 a 128 Hz | 200 ms | 0,13 |
| mudar valor | 190 a 150 Hz | 70 ms | 0,06 |
| ação sem efeito | 110 a 96 Hz | 90 ms | 0,05 |
Volume geral: o de efeitos das opções (padrão 60%).

## Controles
Setas ou W/S escolhem; setas laterais ou A/D mudam valor; Enter ou espaço confirma; Esc volta. Mouse: passar escolhe, clicar confirma.

## Salvar e carregar no jogo
- Guardar no IndexedDB do navegador: seis espaços manuais e um automático (ao trocar de rua e a cada 2 minutos).
- Exportar e importar um arquivo .json, para levar o jogo a outro computador.
- Conteúdo: versão do formato, data, posição e rumo, rua, hora e modo de clima, personagem, nível de procurado, veículo em uso e seu estado, sementes do sorteio de pessoas e trânsito, tempo de jogo, opções.
- Versão do formato no arquivo, com conversão quando mudar.

## Protótipo 2 (27/12, 20:25)

Título: "Cr1me Hed1ondo" com uma munição de fuzil no lugar de cada I (duas balas, o 11 do 011); desenho próprio em SVG, função `bala()`. As balas entram de cima ao abrir, recebem um brilho ao trocar de tela, e a bala deitada é o marcador de seleção, com recuo curto ao confirmar. Opções novas: dicas de teclas (só no começo, sempre, escondidas), relógio e clima, minimapa escondido, tela de Controles. No jogo, **H** esconde tudo da tela e mostra de novo. A prévia desenhada do personagem é só marcador: no jogo entra a tela de `personagem.md`.

Protótipo 3 (20:35): a munição do título agora é `municao-762.png` (348x1866, fundo transparente), imagem nossa calculada do perfil real do cartucho 7,62x51, com latão, cobre e luz de estúdio. O Victor pediu "uma munição real na letra". Usar esta no lugar do desenho em SVG.

20:34: o Victor tirou o "011" depois de São Paulo. O subtítulo é só "São Paulo", na largura do título.


20:35, versão que vale: "Cr1me Hed1ondo" com as munições, "São Paulo" embaixo na largura do título, sem o 011 no fim..

20:37: saiu também o 0 de cima. Título final: "Cr1me Hed1ondo" com as duas munições e "São Paulo" embaixo, mais nada.
