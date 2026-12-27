# Dano a pessoas: atropelamento, soco, chute e objetos (27/12/2026, 15:10)

Pedido do Victor depois da v41 e da v42: melhorar muito o dano a pessoas e a forma como são atingidas por carros, socos e chutes; boneco articulado de verdade (hoje a pessoa cai "igual quando o carro passa por cima da grama": só deita); melhorar a colisão com objetos e tornar certos objetos destrutíveis. Complementa `fisica-musculos.md` (músculos e equilíbrio) e a seção 10 de `interacao-celular-armas.md` (cenário destrutível). Números de partida para calibrar.

## 1. Atropelamento, pelo formato da frente e pela velocidade
O que acontece com o corpo depende de onde o carro pega e de quão rápido:

| Situação | O que o corpo faz |
|---|---|
| Carro de frente baixa, até 15 km/h | empurrão: a pessoa cambaleia, apoia as mãos no capô, pode cair sentada |
| Frente baixa, 20 a 40 km/h | o para-choque pega as pernas, o corpo dobra e deita no capô, a cabeça ou o ombro bate no capô ou no para-brisa, depois escorrega ou é jogado para a frente quando o carro freia |
| Frente baixa, acima de 50 km/h | o corpo sobe, gira por cima do teto e cai atrás do carro |
| Frente alta e reta (SUV alto, van, ônibus) | pega bacia e tronco: a pessoa é jogada para a frente e pode ser passada por cima |
| De raspão | gira no eixo, perde o equilíbrio e cai de lado |
| Moto | derruba os dois: a pessoa, o piloto e a moto, cada um para um lado |
| De ré, devagar | empurra, a pessoa bate a mão na lataria e sai, ou cai se não viu |

- Tudo isso sai da física, não de animação sorteada: o carro é um corpo com forma (capô, para-brisa, teto) e a pessoa é o boneco articulado com tônus. O que muda por faixa é só o que a física naturalmente produz; a tabela serve de conferência.
- Antes do toque, quem viu o carro reage (0,35 a 0,67 s): pula para o lado, ergue os braços, vira de lado, tenta apoiar as mãos no capô.
- Roda passando por cima: o carro sente o corpo (sobe e desce na suspensão), em vez de atravessar.
- Vidro do para-brisa trinca onde a cabeça ou o ombro bate; capô amassa (liga com `dano-veiculos.md`).

## 2. Soco, chute e empurrão
- Golpe tem preparação, contato e recuperação. O contato é medido pela física: a mão ou o pé tem volume de colisão e velocidade.
- Impulso de partida: tapa 5 a 10 N·s; soco direto 15 a 25; soco forte 25 a 40; chute 40 a 80; voadora 80 a 120; empurrão com as duas mãos 30 a 60 aplicado em 0,2 s.
- Reação por região: cabeça (gira para o lado do golpe, tônus cai, pode cambalear dois ou três passos ou apagar com impulso alto); tronco (dobra, perde o ar, recua); perna (falha o apoio, ajoelha ou cai); costas (cai para a frente amparando com as mãos).
- Queda decidida pelo equilíbrio, não por sorteio: se o ponto de captura sai do alcance de um passo, cai.
- Quem apanha se defende conforme a ficha: ergue a guarda, recua, revida, foge, pede ajuda.
- Marca do golpe no corpo conforme o nível de violência escolhido (seção 9 de `interacao-celular-armas.md`). Criança não é alvo, como em tudo.

## 3. Depois da queda
- Lesão leve: levanta em 2 a 5 s, passa a mão no lugar, sai mancando ou segurando o braço.
- Lesão média: fica sentado ou de joelhos, levanta devagar com ajuda de alguém.
- Lesão forte: fica no chão; gente em volta se junta, alguém liga para o 192; a ambulância vem (quando o serviço existir).
- O boneco caído é um corpo: carro não atravessa, gente desvia ou pula, dá para arrastar.

## 4. Colisão com objetos
- Todo objeto de rua vira corpo físico com forma, massa e material: lixeira (12 kg), cone (3 kg), cavalete (8 kg), mesa e guarda-sol de ambulante, cadeira de plástico (3 kg), bicicleta (14 kg), saco de lixo, caixa, banca (fixa, com partes que soltam), poste (fixo, entorta com batida forte), paraciclo, placa, gradil.
- Pessoa que tropeça num objeto reage de verdade (cai por cima, desvia, chuta sem querer).
- Objeto arremessado ou chutado acerta gente com o impulso da sua massa e velocidade.
- Quebram: vidro, mesa de ambulante (as pernas dobram, a mercadoria espalha), guarda-sol (haste entorta), cadeira de plástico (racha), cone (amassa), lixeira (tomba e abre, o lixo espalha), cavalete, caixa de papelão, vaso, placa (dobra). Poste e semáforo: entortam ou caem só com batida de carro forte.
- Liga com a seção 10 de `interacao-celular-armas.md`.

## 5. Ordem sugerida, cada etapa visível
1. Atropelado vira boneco articulado com tônus (a entrega mínima que ele já prometeu para a v43).
2. O carro ganha forma real para o corpo (capô, para-brisa, teto) e as faixas da tabela passam a acontecer; roda sente o corpo.
3. Objetos de rua como corpos físicos, tombando e quebrando.
4. Soco, chute e empurrão com reação por região.
5. Lesão, gente em volta e socorro.

## 6. Teste
Endereço de teste com um carro vindo a 10, 30 e 60 km/h numa pessoa parada, de frente, de lado e de costas, para cada tipo de frente (hatch, SUV, ônibus), com sequência de fotos de perto; e uma fileira de objetos para bater de carro e a pé.
