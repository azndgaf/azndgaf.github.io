# Obra de arte: a régua de beleza do jogo
Palavra do Victor, 29/12: "quero que o bgl seja lindo tipo filme da Netflix mesmo", "tipo GTA 6, coisa linda". E sobre o estúdio dos rostos: "essa iluminação é foda".

E completou: **"não necessariamente cinema, mas tu me entendeu, quero obra de arte"**. O filme é a ferramenta; a meta é o jogador parar no meio da missão só para olhar.

**Em uma frase:** luz e lente de filme, cor **viva** de São Paulo. Nem cinza de série, nem saturado de brinquedo.

## 1. Primeiro a luz (vale 70%)
Prova em `prontos/cinema/prova-rua.jpg`: o mesmo tratamento que deixou a Quitanda linda quase não muda a nossa rua. **Filtro não salva cena mal iluminada.** Todo quadro precisa de:
1. **Uma luz principal com motivo**: vitrine, poste, farol, letreiro. De lado ou por trás, nunca da câmera.
2. **Quente contra frio.** Loja e poste velho em 2.700 a 3.200 K; céu, sombra e farol novo em 5.500 a 7.500 K. Nunca a rua inteira da mesma cor.
3. **Contorno**: carro e gente se separam do fundo por um fio de luz. Carro preto em rua preta é erro.
4. **Três planos**: algo escuro perto, o assunto, e fundo com luzes miúdas. O fim da rua **nunca é vazio**.
5. **Ar que aparece**: névoa fina de chuva em volta do poste e do farol, cone suave. Neblina geral que apaga o preto, não.
6. **O chão devolve a luz**: letreiro e lanterna esticados no asfalto. A lanterna acesa **pinta de vermelho** o chão atrás do carro; hoje não pinta.
7. **Céu de cidade**: base alaranjada baixa, subindo para azul escuro, nuvem com textura. Cinza chapado, nunca.

8. **Um detalhe que alguém fez com amor** em cada lugar: a casinha de palito, o gato no banquinho, a amarelinha no chão. É isso que separa obra de arte de cenário bem feito.

## 2. A lente
| Onde | Lente | Fundo |
|---|---|---|
| Jogando a pé | 28 a 32 mm (75 a 65°) | nítido; desfoque leve só além de 40 m |
| Dirigindo | 28 mm, abre até 24 com a velocidade | nítido, borrão de movimento fraco |
| Conversa e cena | 50 a 85 mm | desfocado, bolinha redonda |
| Mixa e detalhe | 60 a 100 mm | bem desfocado |
Câmera com peso: chega atrasada, assenta, respira. Nunca gira em volta do próprio centro como drone.

## 3. A cor
`prontos/cinema/LUT_filme_noite.png` e `LUT_filme_dia.png`, 256×16, feitas por nós (`cor.py`). Importar como *Color LUT*, sem mip, sem compressão, *sRGB desligado*. *Color Grading LUT Intensity* **0,7**. Sombra levemente azul, luz levemente quente, laranja gritante contido, vermelho de lanterna continua vermelho.
Pós-processo, ponto de partida: *Bloom* padrão 0,5 a 0,7 (o de convolução é caro); *Film Grain* 0,15; *Vignette* 0,25; aberração cromática **zero**; sujeira na lente **zero**; *Motion Blur* 0,25. O jogador desliga grão, borrão e vinheta nas opções.
**Exposição:** travada numa faixa estreita, para o preto continuar preto. Alvo do chão em `NOITE.md`.

## 4. O que não se sacrifica
- Jogar vem antes: o jogador sempre vê o próprio carro, a saída e quem vem para cima.
- 60 quadros na RTX 2060 com a imagem a 60% ou mais. Luz com sombra só nas principais do quadro; o resto sem sombra ou de mentira.
- Barra preta só em cena, nunca jogando.

## 5. A prova do pôster
Pare o jogo em cinco lugares sorteados. Em quantos o quadro serviria de capa sem mexer em nada? Hoje, talvez um. **Alvo: três de cinco.** A régua são o estúdio dos rostos e `prontos/rua/foto-do-meio-da-rua.jpg`.
Nada de copiar quadro, cor registrada ou cena de filme, série ou outro jogo: a gente copia o **capricho**.
