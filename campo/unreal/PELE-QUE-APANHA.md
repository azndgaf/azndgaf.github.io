# A pele que apanha: osso embaixo, estrago por fora e por dentro
Victor, 31/12, 00h35: "fazer a pele do boneco toda *bruisable*, destrutível", "pras pancadas fazerem sentido com osso", "dependendo ter danos internos".
**É a regra-mãe.** `FERIDAS.md` diz o que cada golpe faz; `prontos/feridas-rosto/LEIA.md` diz como o corte se parece; **esta página junta tudo no corpo inteiro.** Números do jogo, não de medicina.
**Quem faz:** o PC, em cima do ELE 2. **Ferida nunca mais é desenho em lugar marcado:** qualquer ponto da pele pode ficar vermelho, inchar, roxear, ralar, abrir e sangrar.

## 1. Dois mapas
**O que cada pessoa É** (assado uma vez por corpo, 512 x 512, no UV do MetaHuman, corpo e rosto):
| Canal | O que diz | De onde vem |
|---|---|---|
| R **carne** | milímetros entre a pele e o osso (1 = 60) | distância da pele até `gelatina/src/ossos.js` esticado no corpo dele; gordura e músculo somam |
| G **quina** | o osso ali é aresta ou é chapa | curvatura do osso |
| B **sangra** | quanto vaso tem | `irriga()`, no `gelatina/src/rosto.js`, para o corpo todo |
| A **moleza** | quanto balança | `moleza()`, no `gelatina/src/corpo.js` |

Referência de carne em cima do osso: canela 3, ponte do nariz 2, supercílio 4, testa 4, dorso da mão 3, joelho 4, clavícula 4, costela 10 a 25, maçã 8, queixo 7, bochecha 18, antebraço 12, coxa 60, barriga sem osso.

**O que ACONTECEU com ela** (pintado durante o jogo; 1024 rosto, 1024 corpo; só existe em quem apanhou e está a menos de 15 m):
| Canal | Guarda | Some em |
|---|---|---|
| R **pancada** | vermelho que vira roxo com a idade | dias do jogo |
| G **corte** | profundidade, como na parte 6 do LEIA | cicatriz fica |
| B **sangue** | espessura molhada, escorre pela gravidade da pose | seca, lava, chuva leva |
| A **ralado** | pele arrastada | dias |

Oito megas por pessoa ferida. **No máximo 6 pessoas ao mesmo tempo;** as mais longes guardam só uma lista de golpes e repintam quando chegam perto.

## 2. Um golpe, uma conta
Entrada, tudo da física: ponto, direção, força `F`, tamanho e dureza do que bateu. Lê **carne** e **quina** naquele ponto:
```
aperto = F * dureza / area                     // punho 8 cm2 (dois nós), cotovelo 3, cabeça 12, taco 6, quina 1, chão 60
raso   = exp(-carne/8)                         // osso perto: 1; osso longe: 0
abre   += aperto * raso * (0.3 + quina)        // contra a resistência da pessoa: LEIA, parte 1
roxo   += aperto * (0.35 + 0.65*(1-raso))      // carne fofa roxeia larga; osso raso roxeia pequeno e escuro
incha  += roxo onde a pele é solta             // olho, boca, bochecha; canela faz galo duro
dentro  = F * (1 - raso) * (sem osso ? 1 : 0.4)  // o que passa para os órgãos
```
- **O pincel tem a forma de quem bateu:** punho deixa dois ou três nós; anel deixa a marca dele; sola, taco e quina também.
- **O roxo escorre para baixo com as horas:** pancada na testa amanhece no olho.
- **Prova de que faz sentido:** o mesmo soco na canela, na coxa, na testa e na bochecha tem de dar quatro coisas diferentes, sem ninguém escrever isso.

## 3. Por dentro
Os órgãos e ossos já existem em `gelatina/src/orgaos.js` e `ossos.js`. Cada um tem vida própria, **nunca mostrada na tela**. O jogador vê no corpo:
| Onde | Por fora | O que muda na pessoa |
|---|---|---|
| **Costela** trincada | roxo pequeno do lado | respira curto, protege com o cotovelo, soco dele perde força, geme ao correr |
| **Pulmão** machucado | quase nada | cansa rápido, chia, tosse com sangue |
| **Fígado** (lado direito) | nada na hora | 0,5 s depois **dobra e trava**, sem ar; passa em segundos ou derruba |
| **Boca do estômago** | nada | perde o ar, pode vomitar |
| **Baço, rim, barriga** com sangramento | **parece bem**; barriga endurece, roxo tarde | minutos depois: pálido, suado, tonto, cai. É o perigo que não se vê |
| **Cabeça** | galo ou nada | demora a responder, olho não acompanha, equilíbrio ruim, esquece, vomita; pode piorar depois |
| **Mão** de quem bate | nó inchado | testa dura quebra mão mole: soco e gatilho pioram |
| **Osso de perna e braço** | incha, entorta se quebrar | manca, não segura arma, cai |

- **Tempo é o que assusta.** Fora aparece logo; dentro demora. Quem ganhou a briga pode cair na esquina seguinte.
- **Quem olha percebe:** amigo comenta, médico descobre, polícia pergunta.
- **Tratar é ir ao hospital, à farmácia ou descansar.** Nada de ensinar cura de verdade nem mostrar receita. Kit mágico não existe.
- O protagonista tem tudo isso também: visão, som, respiração e mão tremendo contam no lugar de uma barra.

## 4. Limites
Só adulto. Nível de violência do menu manda em corte e sangue; **roxo, mancar e cair ficam em todos os níveis**. Nada de tortura nem de corpo aberto como espetáculo.

## 5. Ordem para o PC (um passo por vez, cada um com foto do jogo)
1. **Entregue o soco com machucado como está.** Não pare o que já está bonito para refazer.
2. Assar **carne e quina** no ELE 2. Foto dele pintado pelo mapa: vermelho onde o osso é raso, azul onde é fofo. Dá para ver na hora se está certo.
3. Trocar o vermelho e o roxo do soco pelo pincel, só no rosto. As folhas do rosto viram **forma do corte**; onde ele nasce passa a ser o ponto do golpe.
4. Peito, barriga e braço (sem camisa) com a mesma conta.
5. Costela, fígado e cabeça mexendo no jeito dele: três, só esses, para provar.
6. ELE 3 e o próprio jogador. Lâmina e bala entram por último, na mesma textura.

**Meta:** 55 quadros com dois feridos na tela, e no máximo 40 MB a mais na placa, que já está em 5,1 de 6 GB.
