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

## Feito (Animação, 28/12)
Tudo entra com `node campo/anima/ligar-anima.mjs <pasta paulista>`, por cima da v68 limpa ou já remendada. O `conserta-passo.mjs` continua valendo para os itens 1 e 2; o 3 agora mora no `anima.js` (`_linha`).
Medido no jogo da v68 aberto sem placa, 220 mil quadros de gente andando, 300 pessoas:
| | v68 | com o conserto | teto do teste |
|---|---|---|---|
| pé arrastado mais de 20 cm, de longe | 19,3% | 1,5% | 5% |
| os dois pés para trás | 3,6% | 0 | 0,3% |
| andando de costas | 0,04%, 31 pessoas em 60 s | 0 | 0 |
| andando de lado | 0,19%, 98 pessoas | 0,01%, 8 | 0,1% |
| perna cruzada, de perto | 9,3% | 0 | 0,5% |
| bacia, 95% dos quadros abaixo de | 7,6 graus | 4,2 | 5 |
| mão ao meio do corpo | 23,3 cm | 19,9 | 22 |
| pé que escapa da trava e desliza, de longe | não medido | 2,3% | 6% |

- **Perna que cruza:** alguns andares já pisam estreito e o "pé para dentro" de cada pessoa somava. Nas curvas, a trava ainda puxava o pé de 5 a 16 cm. O pé agora é posto do seu lado antes de travar, e a trava não o leva para o outro.
- **De costas e de lado:** quem muda mais de 60 graus para, vira com passo e só então segue. A causa maior era o corpo empurrado mais rápido do que a pessoa anda; o limite vale agora para x e z juntos.
- **Braço:** a folga da roupa só abria o braço. Agora também fecha, até 1,5 cm da roupa, e o cotovelo de quem leva copo não abre como asa.
- **Bolsa flutuando:** na troca entre o corpo de longe e o de perto, a mão de um fica de 10 a 30 cm da mão do outro (vi até 50), e a coisa ficava com uma só. Agora ela vai junto com a troca.
**Teste:** `node campo/anima/oficina/anda-certo.mjs <pasta paulista>`, uns 30 s, sem placa. A v68 reprova em 7 itens.
## Falta (Sistemas)
- Alinhar a regra com `naCalcada`: ao descer da calçada a posição pula, e é daí que nasce o puxão. Vale também para x, que não tem limite.
## Falta (Gente)
- 16 corpos para 550 pessoas: o mesmo homem careca aparece quatro vezes na mesma tela. Não repetir corpo e roupa a menos de 25 m.
