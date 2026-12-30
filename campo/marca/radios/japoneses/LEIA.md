# Rádios japoneses com equalizador (Victor, 30/12, 11h35)

"Talvez alguns japoneses de marca japonesa tipo Fujirofast, com equalizador. Sony vira Momy. **As barrinhas equalizadoras respondem à música.**"

| Aparelho | Época | O que ele tem |
|---|---|---|
| **Momy MX-2001** (nome do Victor) | 2001, prata | 26 barras de cristal azul, com pico que segura no alto e cai devagar; nome correndo; botão 重低音 (grave pesado) |
| **Fujirofast FR-88** (nome do Victor) | 1988, preto e dourado | dois ponteiros iluminados, grave e agudo; 13 colunas âmbar |
| **Hayaoto** (早音, provisório, da Direção) | 2004, grafite roxo | tela larga com barras espelhadas na cor da estação; carrinho que derrapa no tamanho do grave |

Desenho e regra em `aparelhos.js` (canvas, 1820 × 530); `tres-aparelhos.jpg` mostra os três tocando.

## No jogo: a barra lê o som, nunca é animação solta
1. **Unreal:** a rádio do carro toca num Submix próprio com análise de espectro ligada. São 26 faixas de 38 Hz a 12,5 kHz em passo logarítmico, 30 vezes por segundo, só do carro em que o jogador está ou do mais perto.
2. **Sobe na hora, desce devagar:** queda de 14% por leitura; pico cai 0,9% por leitura. Ponteiro mais lento que barra.
3. **Silêncio é zero.** Entre músicas a barra cai. Na fala do locutor, só o meio se mexe. No túnel, chia e as barras tremem embaixo.
4. **Equalizador de verdade:** cinco ajustes (Reto, Grave, Voz, Agudo, Rua) mudam o som e a barra acompanha. Com grave alto, o retrovisor e a placa vibram; de fora do carro ouve-se quase só o grave.
5. **Textura viva só perto:** a mais de 4 m, a versão parada. Conta leve, um material com 26 números.
6. **Luz:** a tela ilumina o painel e a mão à noite, na cor do aparelho.

**Onde entram:** carro tunado, japonês dos anos 90 e 2000, táxi com som caro. Compra-se e troca-se na loja de som. **Marca:** pesquisar Momy, Fujirofast e Hayaoto, e pedir a quem lê japonês para conferir 放送中, 停止, 重低音 e 最高速.
