# Sangue e ferida na Unreal: como tem de se comportar

Base para Dano e para o montador. Números de partida, para calibrar olhando; **não é texto médico**. Complementa `campo/dano-pessoas.md` (pancada, queda e lesão). Respeita os cinco níveis de violência: no 1 não há sangue; no 5, tudo abaixo.
**Criança nunca é alvo nem se fere.** Nada de corpo aberto como espetáculo: o choque vem do realismo, não do exagero.

## 1. Só aparece quando a física pede
| O que houve | O que se vê |
|---|---|
| Soco, tombo leve | nenhum respingo. Vermelhão na hora; roxo só minutos depois. Nariz ou boca podem pingar |
| Arrastar no asfalto | ralado: pontinhos de sangue e sujeira, brilho úmido, quase sem escorrer |
| Corte de vidro ou lâmina | linha fina que demora meio segundo para encher e escorre pela pele, seguindo a gravidade |
| Pancada forte na cabeça | o couro cabeludo sangra muito: molha o cabelo e desce pelo rosto |
| Tiro | entrada pequena; mancha que cresce na roupa. Respingo fino e curto, para o lado da saída |
| Atropelamento | raspões e manchas nos pontos de contato, marca na lataria onde o corpo bateu |

## 2. A gota
- Mais grossa que a água: cai em gota de uns 4 mm, faz fio quando escorre e para antes.
- **Mancha pelo ângulo:** caiu reto, redonda, de 10 a 20 mm; caiu inclinada, vira elipse com rabinho para o lado do movimento (largura dividida pelo comprimento = seno do ângulo). Em chão áspero a borda fica espinhada; em piso liso, lisa.
- Respingo de impacto: gotas de 1 a 3 mm, em leque, até 1 ou 2 m. Quem anda pingando deixa rastro espaçado pelo passo.
- Parede: a gota grande escorre e afina. Tecido: bebe, abre e perde o brilho; a poça só aparece quando ele encharca.

## 3. Cor e brilho com o tempo
| Idade | Cor (linear) | Rugosidade |
|---|---|---|
| fresco | 0,22 / 0,006 / 0,006, com brilho de líquido | 0,05 |
| 3 min | borda seca e mais escura, centro molhado | 0,05 no meio, 0,45 na borda |
| 20 min | 0,07 / 0,008 / 0,006 | 0,40 |
| horas | marrom escuro, 0,03 / 0,010 / 0,006, com craquelado na poça | 0,70 |

Camada fina é vermelha; camada grossa é quase preta. **Sangue vermelho vivo e uniforme é o que dá cara de jogo velho.**

## 4. Com chuva
Dilui de fora para dentro, fica rosado, escorre no caimento da rua até a guia e some em um a três minutos. Embaixo de marquise, fica.

## 5. Na pessoa
- Mancha pintada numa textura do próprio corpo, no ponto do contato, com escorrido pela gravidade **daquela pose**. Roupa e pele têm máscaras separadas.
- Reação antes do sangue: a mão vai ao ferimento, o rosto fecha, o passo manca, a respiração muda. Pele perde cor aos poucos em ferimento grave.
- Sangue passa: mão suja marca porta, volante e roupa; sola deixa três ou quatro pegadas que vão sumindo.

## 6. Como montar
Decalque de projeção para chão, parede e carro (até 64 vivos, os mais velhos somem primeiro); Niagara na placa para a gota, com colisão e uma mancha por gota que bate; poça que cresce por ruído com altura; textura de 1K por pessoa ferida, só para quem está a menos de 15 m. **Orçamento: 1 ms com três feridos na tela.**

## 7. Teste
Uma parede branca, um chão de asfalto e um de azulejo, seco e chovendo: gota reta, gota a 45 graus, corte no braço, ralado, poça com 0, 3 e 20 minutos. Foto de cada.
