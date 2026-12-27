# Dano de veículo: peças independentes e lataria que amassa de verdade (27/12/2026, 14:52)

Pedido do Victor depois de jogar a v41: a colisão precisa melhorar muito; cada parte do carro solta e independente, reagindo com física ao amassado, como nos jogos da Rockstar (o motor deles se chama RAGE; o Euphoria cuidava só dos corpos das pessoas). Os números são partida para calibrar no laboratório.

## 1. O carro em peças
Cada modelo é separado no Blender (por roteiro: por material e por malha solta, com nome padronizado) em:
carroceria, capô, tampa do porta-malas, portas (2 ou 4), para-choque dianteiro e traseiro, para-lamas, retrovisores, faróis e lanternas, para-brisa, vidro traseiro e vidros laterais, quatro rodas, escapamento, placa, radiador e bloco do motor (simples, por dentro).

| Peça | Como prende | Massa de partida |
|---|---|---|
| Porta | duas dobradiças e um trinco | 25 kg |
| Capô | duas dobradiças atrás e um trinco na frente | 15 kg |
| Tampa do porta-malas | duas dobradiças e um trinco | 12 kg |
| Para-choque | quatro presilhas que quebram uma a uma | 5 kg |
| Retrovisor | uma presilha fraca | 1 kg |
| Roda | a suspensão; solta com pancada lateral forte | 18 kg |
| Farol e lanterna | presos à carroceria; lente quebra | 1 kg |
| Escapamento | dois suportes | 8 kg |

- Trinco e presilha têm limite de impulso. Partida: trinco do capô abre com batida frontal acima de 25 km/h de diferença de velocidade; dobradiças do capô rompem acima de 50; para-choque perde presilha a partir de 12 km/h e cai inteiro acima de 35; retrovisor cai com qualquer raspão acima de 15; roda solta acima de 60 de lado.
- Peça com presilha quebrada de um lado fica pendurada e arrasta, com faísca e som; solta de vez, vira corpo com peso, rola, pode ser atropelada e pode atingir gente.
- Porta destrancada abre com a batida e balança; porta amassada emperra (não dá para entrar ou sair por ela).

## 2. Lataria que amassa
- Em cada contato a física dá o ponto, a direção e o impulso. Energia absorvida = metade da massa efetiva vezes o quadrado da diferença de velocidade.
- Os vértices num raio que cresce com a raiz cúbica da energia são empurrados na direção do impulso, com queda suave para a borda.
- Mapa de rigidez por região: frente e traseira moles (zona de deformação, 1,0), para-lamas 0,7, portas 0,5, teto 0,3, colunas e célula dos ocupantes 0,15. Abaixo de uns 8 km/h o para-choque volta (sem marca permanente).
- Profundidade máxima por região; amassados se somam; normais recalculadas para a luz mostrar a dobra.
- A forma de colisão acompanha: o casco do carro é refeito quando o amassado passa de 10 cm, para o carro amassado bater como amassado.
- Referência de escala: batida frontal a 50 km/h num carro pequeno encurta a frente em cerca de meio metro.

## 3. Dano que muda o carro
- Roda empurrada pelo para-lama: trava ou fica torta e o carro puxa para um lado.
- Radiador atingido: vaza, o motor esquenta e perde força, sai vapor.
- Motor atingido: falha, fumaça, apaga.
- Tanque atingido: vaza combustível, rastro no chão.
- Farol e lanterna quebrados apagam; pneu fura e o carro anda no aro.
- Suspensão quebrada: o canto afunda.

## 4. Pintura e vidro
- Raspão (deslizamento ao longo da lataria): risco que tira a tinta até o fundo e depois até a chapa; tinta do outro carro fica transferida.
- Amassado fundo: tinta trinca e lasca nas dobras.
- Vidros conforme a tabela de materiais (seção 10 de `interacao-celular-armas.md`).

## 5. Custo
- Deformação completa para até 6 carros perto do jogador; os demais trocam para versões amassadas prontas.
- Limite de vértices deformáveis por carro; peças soltas somem depois de um tempo ou quando o guincho passa.

## 6. Etapas, cada uma visível no jogo
1. Peças separadas com dobradiça e trinco: capô que abre na batida, para-choque que cai, porta que abre, retrovisor que voa.
2. Lataria que amassa com o mapa de rigidez, no lugar do afundado de um ponto só.
3. Dano que muda o carro (roda, radiador, motor, pneu).
4. Vidros, faróis, pintura riscada.
5. Custo e versões prontas para os carros de longe.

## 7. Testes com número esperado
Parede a 30, 50 e 80 km/h; batida traseira; batida lateral em cruzamento; raspão em mureta; capotagem. Para cada um: quanto a frente encurtou, que peças soltaram, se o carro ainda anda e como, e uma sequência de fotos de perto.
