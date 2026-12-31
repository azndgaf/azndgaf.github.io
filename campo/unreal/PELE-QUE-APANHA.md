# A pele que apanha: osso embaixo, estrago por fora e por dentro
Victor, 31/12, 00h35: "fazer a pele do boneco toda *bruisable*, destrutível", "pras pancadas fazerem sentido com osso", "dependendo ter danos internos".
**É a regra-mãe.** `FERIDAS.md` diz o que cada golpe faz; `prontos/feridas-rosto/LEIA.md` diz como o corte se parece; **esta página junta tudo no corpo inteiro.** Números do jogo, não de medicina.
**Quem faz:** o PC, em cima do ELE 2. **Ferida nunca mais é desenho em lugar marcado:** qualquer ponto da pele pode ficar vermelho, inchar, roxear, ralar, abrir e sangrar.

## 1. Igual ao tiro, só que de porrada (Victor, 00h38: "tem que pensar como é como atirar nos bonecos")
**Nada de pintar textura por pessoa.** No teste de tiro (`gelatina/src/corpo.js`) cada furo e cada talho é **uma linha de números no corpo**, e a pele se desenha a partir dela. Pancada é a mesma coisa: soco, cotovelo, chão, faca e bala usam **a mesma lista**.

**Uma marca = 12 números (48 bytes):**
| | |
|---|---|
| onde | posição na **pose de repouso** (*Pre-Skinned Local Position*: não escorrega quando ele se mexe), raio |
| como | direção do golpe, tipo (punho, cotovelo, cabeça, chão, lâmina, bala), força somada `p` |
| quando | hora em que nasceu, `enche`, `correu`, para onde fica o chão |

- **24 marcas por pessoa:** 8 na cabeça, 16 no corpo. A malha da cabeça só lê as da cabeça.
- **Bateu a menos de 3 cm de uma marca do mesmo tipo? Não cria outra: soma nela.** É isso que faz o corte piorar sozinho. Lista cheia: junta as duas mais velhas que estiverem mais perto.
- **Uma textura só para a cidade:** 64 pessoas x 72 pontos = 74 KB. No lugar de 8 MB por ferido.
- **Um carimbo só para todos:** uma folha 1024 com 8 cortes, 8 escorridos, nó de dedo e ralado, tirada das folhas de `feridas-rosto/`, projetada no lugar da marca, girada e espelhada pela semente. Lâmina não usa carimbo: é a conta da parte 2b do LEIA.
- **Roxo e vermelho não usam textura:** distância até a marca, com ruído, e a cor muda pela idade.
- **Inchaço:** a mesma lista no vértice, só as 4 maiores marcas da cabeça.
- **Sangue que desce:** no transbordo, a CPU anda 6 pontos pele abaixo, uma vez, e guarda. O desenho só cresce ao longo deles. Virou de cabeça para baixo ou deitou: calcula de novo.

**Carne e quina também não precisam de mapa.** O golpe já diz **em que osso pegou e onde**. Na hora do contato, uma vez: `carne` = distância até a linha do osso menos a grossura dele, mais a gordura da pessoa; `quina` sai de uma tabela de umas 25 partes. **A conta pesada roda uma vez por soco, não a cada quadro.**
Referência de carne em cima do osso, em mm: ponte do nariz 2, canela 3, dorso da mão 3, supercílio 4, testa 4, joelho 4, clavícula 4, queixo 7, maçã 8, antebraço 12, costela 10 a 25, bochecha 18, coxa 60, barriga sem osso.

**O que desliga com a distância:** até 3 m tudo; até 15 m sem brilho nem ralado; até 40 m só a cor; depois, nada. A lista nunca se perde: chegou perto, volta igual.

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

## 3b. Um kit de encaixar em qualquer boneco (Victor, 00h39: "tem que ficar bom pra reproduzir em outros bonecos, ficar fácil")
**A prova é esta: ligar no ELE 3 em menos de 5 minutos, sem mudar uma linha de código.** Se precisar de ajuste à mão no ELE 3, não está pronto no ELE 2.

**São três peças, feitas uma vez:**
1. **Um componente, `Apanha`.** Arrastou para o boneco, funciona. Ele guarda a lista de marcas, recebe o contato da física e cuida de osso, sangue, inchaço e dano por dentro. Nada disso fica dentro do código do ELE 2.
2. **Uma função de material, `F_Apanha`.** Entra no fim da pele de rosto e de corpo, em **um nó só**. Mudou nela, mudou em todos.
3. **Uma tabela única, `PARTES`.** Por **nome de osso do MetaHuman**, que é igual em todos: carne, quina, sangra, moleza, órgão embaixo. Vale para homem, mulher, magro e gordo.

**O que é de cada pessoa são só números, numa ficha:**
| Número | De onde sai |
|---|---|
| gordura e músculo | do corpo dela, já existe; mudam a carne em cima do osso |
| `Melanina` | já existe; em pele escura o vermelho aparece menos e o roxo fica quase preto. **O inchaço e o brilho contam a história** |
| resistência por parte | sorteada ao nascer (LEIA, parte 1) |
| idade | pele fina roxeia mais e corta mais fácil |
| cicatrizes antigas | lista de marcas que já vem pronta: conta o passado dela |
| semente | gira e espelha os carimbos: ninguém tem o corte igual |

**Lugares fixos:** narina, canto da boca, risco da boca, pálpebra e ponta do queixo. A malha da cabeça do MetaHuman tem os **mesmos vértices em todo mundo**: marque esses pontos uma vez pelo número do vértice, não por centímetro. É assim que o sangue acha a narina do ELE 3 sozinho. **Confira isso na prática no ELE 3 antes de confiar.**

**Proibido:** posição em centímetro do rosto do ELE 2, folha com o nome dele, `if` com nome de personagem, cópia de material para cada um.
**Um botão de teste para todos:** tecla que dá a mesma sequência de 10 socos em quem estiver na frente e tira 4 fotos. Mesma sequência, dois bonecos, lado a lado: é a foto que eu quero ver.
**Página de uso** (`COMO-LIGAR.md`, meia página, no fim): os passos para pôr num boneco novo. Quem escreve é você, depois de ligar no ELE 3.

## 3c. A régua do bonito (Victor, 00h39: "e ficar bonito, perfeito")
**Fácil de repetir não pode deixar feio.** A comparação é a foto que o Victor aprovou, do ELE 2 com o olho fechando: **o sistema novo só troca o antigo quando ficar igual ou melhor lado a lado.** Até lá, o antigo fica.
Cada boneco passa por seis fotos: de frente, de lado e a 40 cm; luz da sala, sol e noite. Reprova se tiver **qualquer** um destes:
1. **Adesivo:** ferida com borda recortada, sem mexer na forma da pele.
2. **Bola lisa:** roxo redondo e igual. Tem de ser manchado e puxar para onde a carne é fofa.
3. **Carimbo repetido:** o mesmo corte reconhecível em dois bonecos ou duas vezes no mesmo rosto.
4. **Escorrega:** a marca anda quando ele fala, pisca ou vira.
5. **Emenda:** muda na divisa do rosto com o pescoço, ou some debaixo da barba e da sobrancelha.
6. **Tinta:** sangue chapado, todo vermelho vivo ou todo brilhando.
7. **Sem motivo:** ferida onde ninguém bateu.
8. **Pele escura mal resolvida:** vermelho de pele clara no ELE 2.
Primeiro a sua olhada, corrige, olha de novo; só então manda. **Eu olho cada foto antes do Victor.**

## 4. Limites
Só adulto. Nível de violência do menu manda em corte e sangue; **roxo, mancar e cair ficam em todos os níveis**. Nada de tortura nem de corpo aberto como espetáculo.

## 5. Ordem para o PC (um passo por vez, cada um com foto do jogo)
1. **Entregue o soco com machucado como está.** Não pare o que já está bonito para refazer.
2. **A lista de marcas** na cabeça do ELE 2, **já dentro do componente `Apanha`** (parte 3b), só com vermelho e roxo. Prova: 20 socos em lugares diferentes, a marca nasce onde o punho pegou e não escorrega quando ele fala e vira.
3. **Carne e quina na hora do golpe.** Prova: o mesmo soco na testa, no supercílio e na bochecha dá três coisas diferentes. Depois o carimbo do corte e o sangue.
4. Peito, barriga e braço (sem camisa) com a mesma conta.
5. Costela, fígado e cabeça mexendo no jeito dele: três, só esses, para provar.
6. **ELE 3, sem tocar no código** (parte 3b), depois uma ELA e o próprio jogador. Lâmina entra por último, **na mesma lista**. **A bala subiu na fila a pedido do Victor (31/12, 00h48): vem logo depois do passo 3.**

**Meta:** 55 quadros com três feridos de perto, **menos de 1 ms** a mais, e **menos de 5 MB** no total da placa, que já está em 5,1 de 6 GB. Meça antes e depois de cada passo. Se a lista na pele do MetaHuman passar de 1 ms, corte para 5 marcas na cabeça antes de pensar em textura.
