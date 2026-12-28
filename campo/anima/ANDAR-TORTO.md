# Pessoas andando torto na rua (v68)

Victor, 28/12, 16h12: "tem umas pessoas caminhando mto estranho". Medido na RTX dele, 550 pessoas, avançando o tempo do jogo.

| | v68 | com o item 1 aplicado ao vivo |
|---|---|---|
| quadros andando com um pé arrastado mais de 20 cm | 40,2% | 9,9% |
| os dois pés para trás, corpo tombado | 5,28% | 0,16% |

**1. O pé trava cedo demais (principal).** `gente.js` diz que é apoio qualquer ponto a menos de 22 mm do chão. O pé que está pousando já está baixo, mas ainda vai para a frente uns 20 a 30 cm. A trava segura ali, e o corpo segue tombado. Conserto: só é apoio se também anda para trás na velocidade do corpo (folga de 30%).
**2. Na faixa o corpo é puxado.** `rua/jogo.js` deixa ir a 4 m/s (5 na ladeira) para alcançar a posição da regra, e a pessoa troca caminhada por corrida. Vinte pessoas em 8 s. Agora o limite é 25% acima do passo dela. **Não testado no jogo ainda.**
**3. De perto, "um tio rebolando" (Victor, 16h17, com foto).** É outro sistema: o `Ator` do `anima.js`. Nos jeitos `apressado`, `firme` e `compacto` o pé passa até 13 cm para o outro lado da linha do corpo, e a bacia inclina até 9 graus. O remendo põe `naLinha()` no começo de `pes()`. Medido ao vivo na RTX, gente andando entre 0,8 e 1,8 m/s:
| | antes | depois |
|---|---|---|
| quadros com as pernas cruzadas, homens | 9 a 13% | 4,7% |
| inclinação da bacia, 95% dos quadros abaixo de | 7,3 graus | 3,9 |
| balanço da bacia para o lado, homens | 2,5 a 4 cm | 2,1 cm |

**Remendo dos três:** `node campo/anima/conserta-passo.mjs <pasta paulista>`.

## Falta (Animação)
- Passe o item 3 para o seu `anima.js` do seu jeito, se tiver melhor. Meça todos os `andar_*`, homem e mulher: nenhum cruza, bacia até 5 graus.
- Braço longe do corpo e duro nos homens de colete e paletó: a mão fica em média a 25 a 28 cm do centro. Olhar o `_folga`.
- Os 10% que sobraram. Suspeito: Business_Male_02 no clipe `pressa`, com erro de 1,13 m num pé.
- O corpo que gira devagar enquanto já anda para outro lado: 7 pessoas de costas e 6 de lado em 8 s. Quem vira mais de 60 graus tem de parar, pisar e virar.
- Bolsa e pasta flutuando atrás ou à frente da mão na versão de longe.
- Teste que falha se passar de 5% de pé arrastado, 0,3% de tombado ou 0 de costas.
## Falta (Sistemas)
- Alinhar a regra com `naCalcada`: ao descer da calçada a posição pula, e é daí que nasce o puxão. Vale também para x, que não tem limite.
## Falta (Gente)
- 16 corpos para 550 pessoas: o mesmo homem careca aparece quatro vezes na mesma tela. Não repetir corpo e roupa a menos de 25 m.
