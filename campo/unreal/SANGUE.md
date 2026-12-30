# Sangue e ferida na Unreal: como tem de se comportar

> **30/12, 14h14, Victor:** quer "muito sangue, mutilação". Entra no **nível 5**, só em corpo adulto, com as regras de `CINCO-MINUTOS.md`. A linha "nada de corpo aberto como espetáculo" continua valendo: curto, pesado e só quando a física pede.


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

## 8. O caco na mão (mecânica do Victor, 29/12, 0h06)
**Onde nasce o caco:** vitrine temperada vira cubinho e não corta assim. Caco comprido vem de **vidro comum**: garrafa, espelho, janela velha, porta de armário, moldura. Na quitanda, as garrafas da prateleira. Cada pedaço quebrado que cai no chão pode ser o que se pega.

1. **Pega:** F no caco. A mão fecha e **já aparece o corte**, com um fio de sangue entre os dedos. Serve de faca.
2. **Cada golpe machuca os dois.** O caco lasca, a mão abre mais, o cabo escorrega.
3. **No terceiro golpe ele larga.** O caco cai e quebra. Ele olha a mão, **limpa no peito**, e a camiseta fica suja **exatamente no caminho da mão**, com a marca dos quatro dedos.
4. **Continua sangrando.** Limpou, por uns 5 s parece melhor; o sangue volta a brotar, junta na palma, escorre pelo dedo e pinga.

### Quanto sangue ele perde (100% = cheio)
| Golpes com o caco | Perda total | Em quanto tempo, sem cuidar |
|---|---|---|
| 1 | 10% | 60 s |
| 2 | 25% | 90 s |
| 3 | **40%** | 120 s |

O valor é o total daquele corte, **contando o que perde depois de largar**. Correr e bater aceleram; segurar a mão fechada ou enrolar um pano para; curativo resolve; hospital zera.
| Sangue | O que muda |
|---|---|
| 90% | nada no corpo; a mão pinga |
| 75% | respiração curta, vigor máximo cai um quarto |
| 60% | pele mais pálida, passo irregular, som abafado nas bordas, mira balança |
| abaixo de 40% | cambaleia e pode apagar. O caco sozinho nunca chega aqui |

### A mão cortada muda a arma
- **Normal:** segura com a mão boa dele (a direita) e a esquerda apoia, empunhadura de duas mãos.
- **Direita cortada:** a arma vai para a **esquerda, com uma mão só**. Mais recuo, mira mais aberta, recarga lenta, prendendo a arma embaixo do braço. A direita fica fechada junto do corpo, pingando.
- **Esquerda cortada:** atira só com a direita, sem apoio.
- **As duas:** segura com as duas, escorregando; o cabo fica vermelho.
- Volante, porta, guidão, celular e dinheiro também passam para a mão boa. **Tudo o que a ruim toca fica marcado.**

## 9. O sangue é líquido
- **Um volume só:** o que sai do corte é o que aparece no chão. Sem mancha de graça.
- **Mapa de sangue no corpo:** o corte é uma fonte. O líquido desce pela pele no sentido da gravidade **daquela pose**, para na dobra, pinga na ponta mais baixa.
- **Contato transfere:** mão no peito, na porta, na parede, na arma, no rosto. Sai de quem tem, entra em quem encosta, na forma do toque e na direção do movimento. Cada toque leva menos.
- **No chão:** gota redonda parado, comprida andando, poça se ele fica. Sola pisa e carrega. Na chuva, escorre rosado até a guia.
- **Molhado brilha,** com reflexo do letreiro dentro. Seca da borda para o centro.

## 10. Andar no vidro
Cada cubinho pisado estala separado, com volume pelo peso e pela pressa; o monte cede e se espalha. Sola fica com caquinho que raspa por mais seis passos. Cair em cima dá cortes finos. Quem está por perto **ouve**.

## 11. "Gore bonito": a direção
Bonito é **luz, peso e consequência**, não quantidade.
1. **Contraluz:** a gota se vê contra o poste ou o letreiro. É a foto.
2. **Pouco e certo:** três gotas no lugar exato assustam mais que um balde.
3. **Demora:** meio segundo de silêncio entre o corte e o primeiro fio.
4. **Fica:** a camiseta suja aparece na próxima cena, e a pessoa do balcão repara.
5. **Câmera não chafurda:** mostra a mão, o rosto, o chão. Nada de corpo aberto.
6. Respeita os cinco níveis de violência. No 1, o caco só tira vida, sem sangue.

## 12. Primeira prova, sozinha, antes de entrar no jogo
**A cena do caco:** noite, luz do letreiro, ele pega o caco, três golpes num saco pendurado, larga, limpa no peito, a mão volta a pingar na poça. Quinze segundos. Se essa cena ficar linda, o sistema inteiro está certo.
