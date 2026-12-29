# Jogar tem que ser gostoso (Victor jogou às 3h de 29/12)
> "bizarro, não tem dano nos carros, não tem nada, bicicleta com uma mão só ao contrário, todo tosco. A bike tá legal, mas a pilotagem tá uma pica de ruim. Os sons então nem se fala."

**Erro da Direção:** aprovei a parte B lendo número, sem ver ninguém jogar. 13,3 s e 44 m estavam certos e o carro era ruim de guiar. **Daqui em diante nada é aprovado por número só.**

## Já, antes de qualquer outra coisa (ele voltou a jogar às 3h16)
- **Os carros não dão ré.** Segurar S: freia, e parou, **engata a ré em 0,15 s**, sem soltar a tecla. Até 30 km/h, luz branca de ré acesa, volante esterça certo para trás, câmera vira para trás se segurar por mais de 1 s. W na ré freia e sai para a frente. No Chaos: *Reverse as Brake* ligado, ré na caixa automática, e confira se a marcha não fica presa em primeira. Teste nos **cinco** carros, encostado numa parede: tem de sair de lá.
- **A batida ainda soa a panela.** Os 24 arquivos de `campo/som/arquivos/batida/` foram refeitos e o Victor **aprovou**; o que toca aí é o antigo. **Apague os importados e importe de novo** (reimportar por cima pode manter o cache). Confira pelo tamanho e pela duração. Peça caindo e lataria: use `arquivos/material/` (`chapa`, `plastico_duro`), forças 1 a 4. Se algum som de metal que tine sobrar no projeto, tire. Escreva no recado o nome exato de cada arquivo que toca numa batida a 30 km/h.

## Regra nova
0. **"A peteca não pode cair. Gráficos reais, vida real. Física boa em tudo."** (Victor, 3h34.) Consertar o jogo não é licença para piorar a imagem. Nada atravessa nada: mão, porta, banco, peça solta, roda, pé.
1. **O que está tosco não aparece.** Desligue do mapa jogável até ficar bom. Menos coisa, tudo gostoso.
2. **Antes de dizer "pronto", jogue como ele:** abra o mapa pelo caminho dele (Alt+P, EsquinaNoite), 3 minutos só com teclado e mouse, sem comando de teste. Publique uma folha com 12 quadros dessa partida, um a cada 15 s.
3. Diga o que **você** achou ruim, não só o que mediu.

## 1. Primeiro, descubra por que ele não viu dano
Você relatou que a 40 km/h amassa os dois carros. Ele jogou e não viu nada. Refaça o caminho dele e responda no recado: o dano existe **naquela sessão**, ou só no seu teste? A que velocidade uma pessoa bate de verdade numa quadra de 104 m? Suspeita da Direção: 15 a 35 km/h, sempre **abaixo** do limite de 40 que eu pedi. Limite errado, meu.

## 2. Dano que se vê
**Começa em 8 km/h e cresce sem degrau.** Vale a mudança de velocidade no choque, não o velocímetro.

| Choque | Tem que se ver a 5 metros |
|---|---|
| 5 a 8 km/h | risco, tinta do outro carro, para-choque desencaixa 1 cm |
| 8 a 15 | para-choque torto e afundado 4 a 8 cm, placa entorta, lente trinca |
| 15 a 25 | farol quebra e cai caco, capô ondula e abre uma fresta, para-lama entra 10 cm |
| 25 a 40 | frente entra 20 a 30 cm, capô dobra em V, para-choque pendurado, vapor, roda pode entortar |
| Acima de 40 | frente entra 40 a 55 cm, para-brisa em teia, motor morre, roda presa |

- **No lugar do choque**, dos quatro lados, nos **dois** carros. Poste deixa um U fundo e estreito; parede achata a frente toda; quina com quina gira o carro.
- **Como:** pronto em `exporta/carros/batido/` (leia o `LEIA.md`): o Tor Quintal com nove formas amassadas. Os outros quatro carros vêm do Dano, no mesmo formato. Até lá, neles, ponto de choque no material.
- **Guiar muda:** puxa para o lado, volante torto, farol cego de um lado, fumaça.
- Faísca no arrasto, caco no chão que fica, buzina presa uma vez em cada vinte.

## 3. Guiar
**Pronto para encaixar:** `prontos/guiar/` (Física, 3h44): todos os campos do Chaos, a ajuda de guinada, a ré e a Magrela inteira, testados em simulação. Comece pela tabela "Confira na Unreal" de lá. Os alvos abaixo continuam valendo.

Real demais no papel, mole na mão. O alvo agora é **resposta**, e a física serve a ela:

| | Agora | Passe para |
|---|---|---|
| Da tecla até o carro reagir | não medido | **menos de 90 ms**; meça |
| 0 a 60 km/h | | **4,0 s**, com o empurrão no começo |
| Aderência no molhado | 0,56 g | **0,80 g**; no seco 1,05 |
| Freada de 60 km/h, molhado | | **18 m**, nariz mergulha 3° |
| Roda vira de 0 ao máximo | | 0,18 s parado, 0,45 s a 80 km/h |
| Ângulo máximo da roda | | 36° parado, 16° a 50, 7° a 100 |
| Volta ao centro | | 0,15 s, sozinha |
| Inclina na curva | 3,7° | 5° |

- **Traseira solta de leve e volta** com a direção contrária; ajuda invisível de guinada para nunca rodar sem querer. **Espaço** puxa o freio de mão e a traseira sai na hora.
- **Freio e ré na mesma tecla**, sem pausa de marcha. Troca de marcha em 0,18 s, com tranco pequeno.
- **Encostou na guia, sobe.** Raspou na parede, escorrega; nunca gruda.
- **Câmera de fora:** 5,2 m atrás, 1,7 m de altura; olha **para dentro da curva** (até 12°); 78° de abertura parado, 92° a 80 km/h; atrasa 0,12 s; desce na freada. Mouse gira livre e ela volta sozinha em 1,5 s. **Passa pela parede sem pular.** Tremida só do asfalto e do choque.
- **Física em passo fixo de 120 Hz** com interpolação na imagem. Dirigindo, o 1% pior estava em **32 fps: isso sozinho já deixa a direção ruim.** Alvo: 1% pior acima de 50.
- Teste: um oito entre dois postes a 40 km/h, sem bater, na primeira tentativa.

## 4. A Magrela
**Desligue o F dela agora.** Ela fica bonita no descanso, até passar nisto:
- **Pedalar com o corpo inteiro por IK**, sem esperar captura: quadril no selim, mãos presas nas **duas** manoplas com o dedo fechado e a **palma para baixo, polegar para dentro** (hoje a mão está virada ao contrário), pés presos nos pedais, joelho seguindo. Tronco 20° para a frente, cabeça olha para onde vai. Câmera de fora por padrão.
- **Como anda:** quem vira a bicicleta é a inclinação. `inclinação = atan(v² / (raio × 9,8))`, até 28° no seco e 18° no molhado, com 0,2 s para deitar e levantar. Guidão quase não mexe acima de 12 km/h. Abaixo de 6, ginga de leve e o pé vai ao chão ao parar.
- 18 km/h no normal, 28 com Shift, 1,4 m/s² de arranque, roda livre na descida. Pedal gira em 60 a 90 voltas por minuto e **para quando solta a tecla**. Freio de trás derrapa.
- Empurrar a pé pode sumir: quem aperta F, monta.

## 5. Som
- **O Victor ouviu e aprovou os 12 materiais** (`campo/som/arquivos/material/` + `material.json`), 29/12, 3h19. São eles que tocam em **toda** colisão, peça por peça: capô é `chapa`, para-choque é `plastico_duro`, farol e vidro lateral `temperado`, para-brisa `laminado`, roda `ferro` e `borracha`. O corpo grave da pancada continua sendo `batida-*`, a 60%.
- **Motor: deixe o de hoje** (`motor-popular`), só trocando MP3 por WAV cortado do `banco-popular.flac`. O Victor ouviu cinco (29/12, 3h28): o de hoje é "mais ou menos", e os quatro que a Direção montou com efeito são **ruins**. **Nada de escape, admissão ou chiado sintético.** O novo só vem de gravação de verdade. Prepare a MetaSound para receber giro, carga (0 a 1) e troca de marcha.
- **MP3 em laço dá um buraco** a cada volta. Use WAV, sempre.
- **Tire os sons da bicicleta feitos em código.** Vêm gravações de verdade.
- Volume: a chuva é a cama; o motor a pé fica 8 dB acima dela, dentro do carro 12. Batida 14 acima do motor. Nada estoura.
- Passos, porta, vidro e pneu no molhado têm de existir antes de qualquer enfeite.

## Ordem
Termine só a **cor e a exposição** da noite (`NOITE.md`, o barato) e publique. Depois: **ré e som de panela**, desligar o tosco (F da Magrela), item 1, guiar, dano, Magrela, som. **Tudo o mais espera**, inclusive as partes D a G.
