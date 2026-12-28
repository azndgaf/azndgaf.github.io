# Pessoas andando torto na rua (v68)

Victor, 28/12, 16h12: "tem umas pessoas caminhando mto estranho". Medido na RTX dele, 550 pessoas, avançando o tempo do jogo.

| | v68 | com o item 1 aplicado ao vivo |
|---|---|---|
| quadros andando com um pé arrastado mais de 20 cm | 40,2% | 9,9% |
| os dois pés para trás, corpo tombado | 5,28% | 0,16% |

**1. O pé trava cedo demais (principal).** `gente.js` diz que é apoio qualquer ponto a menos de 22 mm do chão. O pé que está pousando já está baixo, mas ainda vai para a frente uns 20 a 30 cm. A trava segura ali, e o corpo segue tombado. Conserto: só é apoio se também anda para trás na velocidade do corpo (folga de 30%).
**2. Na faixa o corpo é puxado.** `rua/jogo.js` deixa ir a 4 m/s (5 na ladeira) para alcançar a posição da regra, e a pessoa troca caminhada por corrida. Vinte pessoas em 8 s. Agora o limite é 25% acima do passo dela. **Não testado no jogo ainda.**
**Remendo dos dois:** `node campo/anima/conserta-passo.mjs <pasta paulista>`.

## Falta (Animação)
- Os 10% que sobraram. Suspeito: Business_Male_02 no clipe `pressa`, com erro de 1,13 m num pé.
- O corpo que gira devagar enquanto já anda para outro lado: 7 pessoas de costas e 6 de lado em 8 s. Quem vira mais de 60 graus tem de parar, pisar e virar.
- Bolsa e pasta flutuando atrás ou à frente da mão na versão de longe.
- Teste que falha se passar de 5% de pé arrastado, 0,3% de tombado ou 0 de costas.
## Falta (Sistemas)
- Alinhar a regra com `naCalcada`: ao descer da calçada a posição pula, e é daí que nasce o puxão. Vale também para x, que não tem limite.
## Falta (Gente)
- 16 corpos para 550 pessoas: o mesmo homem careca aparece quatro vezes na mesma tela. Não repetir corpo e roupa a menos de 25 m.
