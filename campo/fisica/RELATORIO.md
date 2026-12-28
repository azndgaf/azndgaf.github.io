# Relatório de física: simulado ao lado do real

28/12/2026. Tudo aqui saiu de `node testes/relatorio.mjs` e das baterias de teste. **É simulação em Node: ninguém dirigiu ainda.**
Três palavras usadas abaixo: **ajustado** = o número real foi usado para calibrar, então bater não prova nada; **previsto** = o número real não foi usado; **sem fonte** = estimativa minha.

## 1. Carro

### Previsto: freada em outras velocidades
Só a freada de 80 km/h entrou na calibração. As de 60 e 120 são previsão do modelo.
| Carro do jogo | Referência real | 60 a 0 (m) sim. / real | 80 a 0 (m) sim. / real | 120 a 0 (m) sim. / real |
|---|---|---|---|---|
| `420` | HB20 1.0 2016 no 80; Gol 1.0 2016 no 60 e no 120 | 16,8 / 16,3 | 28,4 / 28,4 (ajustado) | 62,8 / 66,2 |
| `eletrico-prova` | BYD Dolphin | 14,6 / 14,3 | 25,6 / 25,5 (ajustado) | 56,4 / 58,4 |
| `vicinal` | Fiat Strada 1.3 2021 | sem dado | 24,2 / 24,1 (ajustado) | 51,4 / 56,4 |
| `fofoca` | VW Fusca (parente próximo) | sem dado | 29,1 / 29,1 (ajustado) | sem dado |
| `turmalina` | Opala 4.1 1976 | sem dado | 28,4 / 27,35 (ajustado em parte) | sem dado |

A 120 km/h o simulador para de 3% a 9% antes do real. Falta o freio perder força ao esquentar.

### Previsto: curva
| Medida | Simulado | Real |
|---|---|---|
| Aderência lateral, popular antigo (`minuano`) | 0,72 g | 0,79 g (Ford Fiesta de primeira geração) |
| Inclinação a 0,5 g, mesmo carro | 3,5 graus | 3,9 graus (Fiesta) |
| SUV compacto (`travessa`) | 0,81 g | sem dado do mesmo tipo; utilitários grandes dos anos 90 e 2000 ficam entre 0,65 e 0,73 g na lista da Car and Driver |

**Não achei aderência lateral medida de nenhum carro brasileiro do catálogo.** As revistas daqui não publicam. Os outros valores da coluna "g" da tabela grande não têm com o que comparar.

### Ajustado: 0 a 100 e velocidade máxima dos 50 carros
"Cru" é o 0 a 100 antes de calibrar. "Força" é o multiplicador que fez bater: junta perda na transmissão, motor que rende mais ou menos que a ficha e jeito do teste. Perto de 0,90 é o esperado; longe disso, desconfie da ficha.
| Carro | Classe | 0-100 ficha | 0-100 cru | 0-100 simulado | Máx. ficha | Máx. simulada | 80-0 pé fundo (m) | Lateral (g) | Inclina (graus/g) | Força | Ficha |
|---|---|---|---|---|---|---|---|---|---|---|---|
| tor-caixote | antigo | 13,0 | 13,6 | 13,0 | 155 | 155 | 33,0 | 0,75 | 7,1 | 0,96 | medido |
| tor-bolota | antigo | 17,8 | 21,5 | 17,9 | 148 | 148 | 33,1 | 0,76 | 7,1 | 1,07 | estimado |
| tor-terceirao | popular | 14,6 | 16,3 | 14,6 | 160 | 160 | 33,1 | 0,76 | 6,5 | 1,00 | medido |
| tor-quintal | popular | 13,4 | 15,1 | 13,4 | 166 | 166 | 32,2 | 0,78 | 6,7 | 1,01 | medido |
| fiasco-um | popular | 15,4 | 16,3 | 15,5 | 151 | 151 | 32,0 | 0,78 | 6,3 | 0,97 | estimado |
| pareo | popular | 15,6 | 17,6 | 15,7 | 155 | 155 | 32,1 | 0,79 | 6,6 | 1,02 | estimado |
| racha | antigo | 18,0 | 20,3 | 18,0 | 150 | 150 | 33,2 | 0,75 | 7,1 | 1,00 | medido |
| druida | popular | 14,2 | 13,9 | 14,3 | 158 | 158 | 32,0 | 0,78 | 6,5 | 0,93 | estimado |
| balada | popular | 18,2 | 18,4 | 18,3 | 150 | 150 | 32,1 | 0,78 | 6,8 | 0,92 | medido |
| cade | antigo | 15,4 | 17,2 | 15,4 | 154 | 154 | 33,1 | 0,75 | 7,2 | 1,01 | medido |
| raposao | popular | 15,0 | 17,3 | 15,0 | 157 | 157 | 32,2 | 0,77 | 6,5 | 1,03 | estimado |
| bijuteria | popular | 13,3 | 14,9 | 13,3 | 167 | 167 | 28,1 | 0,82 | 6,8 | 1,01 | estimado |
| 421 | popular | 14,9 | 14,0 | 14,9 | 160 | 160 | 28,4 | 0,80 | 6,6 | 0,86 | medido |
| chinelo | popular | 11,5 | 12,9 | 11,5 | 174 | 174 | 32,2 | 0,77 | 6,6 | 1,02 | medido |
| fofoca | motorAtras | 23,0 | 23,7 | 23,0 | 126 | 126 | 29,1 | 0,83 | 7,7 | 0,91 | estimado |
| trambolho | furgao | 40,4 | 25,9 | 40,4 | 112 | 112 | 32,5 | 0,78 | 7,6 | 0,70 | medido |
| taguatinga | motorAtras | 22,0 | 18,8 | 21,8 | 138 | 138 | 32,8 | 0,75 | 8,2 | 0,77 | medido |
| chaveco | tracaoTras | 14,1 | 14,4 | 14,2 | 151 | 151 | 32,6 | 0,77 | 6,8 | 0,94 | medido |
| taruma | seda | 10,5 | 11,5 | 10,5 | 170 | 172 | 32,9 | 0,75 | 5,7 | 1,06 | medido |
| recruta | antigo | 11,5 | 11,7 | 11,5 | 180 | 180 | 33,2 | 0,77 | 7,1 | 0,92 | medido |
| turmalina | tracaoTras | 15,5 | 16,0 | 15,5 | 165 | 165 | 28,4 | 0,91 | 7,4 | 0,92 | estimado |
| minuano | antigo | 13,8 | 14,1 | 13,8 | 160 | 160 | 33,6 | 0,72 | 6,9 | 0,93 | estimado |
| bate-volta | seda | 11,0 | 11,8 | 11,0 | 168 | 168 | 33,0 | 0,75 | 5,5 | 1,00 | estimado |
| vice-rei | seda | 13,9 | 14,7 | 14,0 | 156 | 156 | 33,0 | 0,75 | 5,6 | 0,97 | medido |
| santinho | seda | 11,9 | 13,1 | 12,0 | 171 | 171 | 33,0 | 0,75 | 5,6 | 1,12 | medido |
| 171 | antigo | 18,7 | 18,9 | 18,6 | 140 | 140 | 33,7 | 0,73 | 6,6 | 0,90 | estimado |
| vicinal | picape | 11,2 | 12,8 | 11,2 | 168 | 168 | 24,2 | 0,97 | 7,2 | 1,02 | medido |
| bocha | moderno | 9,5 | 11,3 | 9,5 | 200 | 200 | 27,3 | 0,82 | 5,3 | 1,06 | estimado |
| quilo | suv | 11,7 | 11,0 | 11,7 | 184 | 184 | 27,4 | 0,82 | 6,8 | 0,84 | estimado |
| travessa | suv | 10,0 | 10,6 | 10,0 | 192 | 192 | 27,9 | 0,81 | 6,8 | 0,95 | estimado |
| largo | moderno | 11,5 | 12,8 | 11,5 | 172 | 172 | 27,8 | 0,81 | 5,3 | 1,02 | medido |
| boto | eletrico | 14,9 | 14,6 | 14,9 | 130 | 132 | 28,0 | 0,83 | 4,5 | 0,91 | estimado |
| grisalho | moderno | 10,9 | 10,1 | 10,9 | 180 | 180 | 28,2 | 0,82 | 5,6 | 0,85 | medido |
| cidadao | moderno | 10,9 | 8,3 | 10,9 | 195 | 195 | 28,6 | 0,83 | 5,6 | 0,69 | estimado |
| bussola | suv | 9,0 | 8,8 | 9,0 | 206 | 207 | 27,6 | 0,81 | 7,0 | 0,88 | estimado |
| renegociado | suv | 11,1 | 10,9 | 11,1 | 182 | 182 | 29,5 | 0,80 | 6,8 | 0,88 | estimado |
| treta | suv | 11,5 | 11,5 | 11,5 | 180 | 180 | 27,9 | 0,81 | 6,7 | 0,90 | estimado |
| cruzado | suv | 11,5 | 10,7 | 11,5 | 170 | 170 | 28,3 | 0,79 | 6,5 | 0,84 | estimado |
| garrote | picape | 10,6 | 9,5 | 10,6 | 202 | 201 | 27,7 | 0,83 | 7,4 | 0,80 | estimado |
| agroluxo | picape | 10,7 | 9,4 | 10,7 | 175 | 175 | 27,6 | 0,82 | 7,5 | 0,81 | medido |
| merreca | moderno | 13,2 | 14,2 | 13,2 | 156 | 156 | 28,2 | 0,80 | 4,8 | 0,99 | estimado |
| garoa | suv | 10,0 | 10,1 | 10,0 | 189 | 189 | 27,8 | 0,81 | 6,8 | 0,91 | estimado |
| trocado | furgao | 13,7 | 15,6 | 13,7 | 160 | 160 | 27,7 | 0,83 | 7,2 | 1,01 | medido |
| maratona | furgao | 17,0 | 16,5 | 16,9 | 155 | 155 | 26,9 | 0,83 | 8,5 | 0,86 | estimado |
| chalana | picape | 10,9 | 11,8 | 10,9 | 171 | 171 | 27,6 | 0,83 | 7,3 | 0,98 | estimado |
| carreto | furgao | 32,0 | 24,3 | 32,6 | 115 | 115 | 27,0 | 0,66 | 10,7 | 0,78 | estimado |
| recreio | furgao | 16,0 | 17,6 | 16,0 | 150 | 150 | 27,0 | 0,80 | 8,5 | 0,97 | estimado |
| espigao | esportivo | 4,9 | 6,1 | 5,4 | 249 | 249 | 27,4 | 0,91 | 4,3 | 1,12 | medido |
| 48x | esportivo | 6,5 | 7,6 | 6,7 | 250 | 250 | 25,3 | 0,91 | 4,5 | 1,12 | medido |
| turmalina-seis-bocas | tracaoTras | 7,2 | 8,2 | 7,9 | 205 | 216 | 33,0 | 0,74 | 7,5 | 1,12 | estimado |
| eletrico-prova | eletrico | 12,3 | 13,2 | 12,3 | 150 | 150 | 25,6 | 0,92 | 4,7 | 0,94 | estimado |

- Fora da curva: `espigao` faz 5,4 s e a ficha diz 4,9; `turmalina-seis-bocas` faz 7,9 contra 7,2. A potência declarada não basta para o tempo declarado.
- `trambolho` precisou de força 0,70: 40,4 s é lento demais para 58 cv. Vale o catálogo conferir.
- `cx`, giro e quase todo torque são estimativa do catálogo. Relações de marcha, molas, amortecedores, barras, centro de massa e distribuição de peso são **estimativa minha por classe**.

### Pisos (carro `420` com ABS, `tor-quintal` sem ABS)
| Piso | 60-0 com ABS (m) | 60-0 sem ABS (m) | 100-0 com ABS (m) | Lateral (g) |
|---|---|---|---|---|
| asfalto seco | 16,8 | 18,3 | 43,9 | 0,81 |
| asfalto molhado | 22,6 | 28,0 | 63,8 | 0,58 |
| lâmina de 3 mm | 24,6 | 31,2 | 89,0 | 0,51 |
| lâmina de 6 mm | 29,4 | 36,4 | 324,6 | 0,42 |
| paralelepípedo seco | 20,4 | 23,3 | 56,4 | 0,62 |
| paralelepípedo molhado | 30,9 | 39,9 | 84,7 | 0,42 |
| faixa pintada molhada | 34,1 | 45,9 | 93,9 | 0,38 |
| terra | 22,1 | 23,4 | 60,2 | 0,56 |
| areia | 30,3 | 31,7 | 82,1 | 0,37 |

Com fonte: asfalto seco e molhado e terra seguem a tabela de coeficientes (seco 0,80 a 0,90 no pico e 0,75 deslizando; molhado 0,50 a 0,70 e 0,45 a 0,60; terra 0,68 e 0,65), multiplicada pela classe do pneu. A aquaplanagem usa a fórmula de Horne (6,35 × raiz da pressão em kPa, em km/h: 91 km/h a 205 kPa). **Sem fonte:** paralelepípedo, faixa pintada, calçada, grama e areia.

### Freio de ré
| Carro | 40 a 0 de frente (m) | 40 a 0 de ré (m) | Roda travada de ré |
|---|---|---|---|
| `tor-quintal`, sem ABS | 8,3 | 10,4 | 1,4 s |
| `420`, com ABS | 7,7 | 9,4 | 0 s |
| `travessa`, com ABS | 7,5 | 9,4 | 0 s |

De ré demora mais porque o freio é mais forte na frente, e de ré o peso vai para trás. O ABS compara a roda com o chão no sentido em que o carro anda. Sem medida real para comparar.

### Guia de 15 cm (metas de `dirigibilidade-e-motos.md`: menos de 6 graus, menos de 0,3 s no ar, menos de 8 cm)
| Carro | Situação | Arfagem (graus) | Roda no ar (s) | Sobe além da guia (cm) |
|---|---|---|---|---|
| `tor-quintal` | 20 km/h de frente | **6,2** | **0,37** | 6,8 |
| `tor-quintal` | 30 km/h a 45 graus | 4,3 | 0,05 | 0,6 |
| `420` | 20 km/h de frente | 6,0 | **0,40** | 7,7 |
| `fofoca` | 20 km/h de frente | **9,6** | **0,72** | 6,0 |
| `travessa` | 20 km/h de frente | 5,3 | 0,13 | 1,4 |

Em negrito, fora da meta. De frente a 20 km/h os populares ainda levantam uma roda um pouco mais do que o pedido; o motor atrás, com a frente leve, bem mais.

### Freio de mão e deriva
Hatch a 50 km/h, 0,8 s de freio de mão: gira 74 graus (meta 80 a 120), não capota, alinha em 0,6 s (meta 1,5). Deriva sustentada a 60 km/h (meta 3 s): **só o `turmalina-seis-bocas` no molhado chega, 3,1 s**; no seco faz 1,6 s, o `48x` 1,2 s. Popular não tem força para isso, e o piloto do teste é um programa simples: na mão pode dar mais.

## 2. Batida
| Contra parede rígida | Amassado simulado (m) | Ensaios reais: mediana (faixa de 5% a 95%) |
|---|---|---|
| popular a 33 km/h | 0,30 | 0,31 (0,24 a 0,42) |
| popular a 48 | 0,49 | 0,50 (0,39 a 0,68) |
| popular a 56 | 0,59 | 0,60 (0,47 a 0,83) |
| SUV a 56 | 0,61 | 0,63 (0,50 a 0,87) |

- **Ajustado:** a rigidez da frente saiu dessa mesma curva de ensaios. O que é resultado do modelo: o pico de 27 a 31 g e a duração de 80 a 90 ms, que não foram ajustados.
- Restituição: 0,36 a 3 km/h, 0,23 a 8, 0,13 a 20, 0,09 a 56. Na literatura: de 0,03 a 0,2 em parede, conforme a velocidade, e perto de 0,1 acima de 24 km/h entre carros. A curva entre esses pontos é minha.
- Frente com frente a 50 km/h cada, SUV contra Uno: variação de 45 e 65 km/h, na razão das massas. Erro de quantidade de movimento: 0,2%. A chapa gasta 92% da energia perdida; o resto é atrito e pneu.
- Poste rígido no meio da frente: 0,68 m a 40 km/h, 1,07 a 60, 1,19 a 80. **Sem fonte.** O de 60 me parece fundo demais.
- Rigidez da lateral e da traseira: proporção das categorias do programa CRASH3, **de memória**.
- Não atravessa: muro de 20 cm até 250 km/h e poste de 16 cm até 200 km/h, em todas as combinações testadas.

## 3. Moto
| Moto do jogo | Medida | Simulado | Real |
|---|---|---|---|
| Shinobi 400 | 0 a 60 mph | 5,5 s | 4,15 a 4,63 s (Ninja 400) |
| Shinobi 400 | 60 mph a 0 | 43,8 m | 41,0 m |
| Shinobi 400 | máxima | 187 km/h | 190 km/h |
| scooter com motor de PCX 125 | 0 a 60 / 80 / 100 km/h | 5,7 / 10,5 / 23,5 s | 5,2 / 9,4 / 17,2 s |
| scooter com motor de PCX 125 | máxima | 103 km/h | 111 km/h |

- Todas arrancam um pouco menos que o real. Pup 100, Street 160 e Burguês 125 estão **sem fonte confiável**: a única ficha de desempenho que achei da CG 160 parece gerada automaticamente e se contradiz, então não usei.
- Em curva parada no equilíbrio, a tangente da inclinação bate com velocidade × giro ÷ g com erro menor que 3%. O guidão vai de 1,6 a 1,9 grau para fora antes de a moto deitar.
- Comando aleatório de teclado por 20 minutos, no seco: a Burguês cai a cada 6 minutos, a Street a cada 73 s, a Shinobi a cada 28 s. É teste cruel, mas a Shinobi merece afinação com gente pilotando.
- Subir guia de 15 cm a 20 km/h empina de 20 a 25 graus: seco demais, falta afinar.

## 4. Corpo
### Previsto: distância de lançamento, carro freando no toque
Nada aqui foi ajustado.
| Velocidade (km/h) | Hatch simulado (m) | Real ou simulador de perícia (m) |
|---|---|---|
| 30 | 7,2 | 7,56 (PC-Crash) |
| 32,2 | 7,0 | 7,9 (ensaio) |
| 40 | 12,3 | 11,85 (PC-Crash) |
| 48,3 | 16,8 | 13,4, 17,4 e 20,7 (três ensaios) |
| 50 | 16,7 | 16,87 (PC-Crash) |
| 60 | 20,5 | 23,2 (PC-Crash) |
| 70 | 30,5 | 34,25 (PC-Crash) |

O resultado muda até uns 15% com detalhe pequeno (posição do pé, instante do toque), como na vida. Sobe a 2,4 m no hatch a 55 km/h, 1,8 m no SUV e fica em 1,0 m no ônibus, que joga para a frente.

### Previsto: até onde a pessoa se inclina e ainda se salva com um passo
| Direção | Simulado (graus) | Medido em adultos jovens (graus) |
|---|---|---|
| para a frente | 24,5 | 30,9 ± 3,1 |
| para trás | 15 | 16,4 ± 3,1 |
| de lado | 17 | 23,1 ± 5,2 e 20,8 ± 3,8 |

Tempos de reação, de passo e tamanho máximo do passo vêm desse mesmo estudo (6 pessoas); o ângulo é resultado. O nosso é um pouco menos ágil que gente jovem.

- Empurrão no peito: aguenta 125 N·s de trás para a frente, 105 para trás, 85 de lado. **Sem fonte direta.**
- Cabeça na queda, média de 11: 3,8 m/s de frente e de lado contra 4,5 de um corpo desacordado; de costas, 4,9 contra 5,2. De costas o reflexo ajuda pouco.
- Juntas: passam no máximo uns 13 graus do limite, por instantes, no impacto. Meta do `fisica-musculos.md`: 5. **Não atingida.**
- Lesão de 0 a 1 é escala de jogo, não medida médica.
- Criança: 20 situações com carro e ônibus de 10 a 120 km/h. Sempre em pé, sempre zero.

## 5. Desempenho
Tempo de processador por quadro a 60 qps, num Xeon de 2,6 GHz, uma linha só. **Não medi no PC do Victor.** Física não usa a placa de vídeo, então a RTX 2060 não entra na conta.
| Cena | Médio (ms) | 95% dos quadros até (ms) |
|---|---|---|
| 40 carros espalhados, 60 pessoas de pé | 2,6 a 3,0 | 4,4 a 6,0 |
| idem, 8 bonecos caindo | 3,3 a 3,6 | 4,4 a 5,1 |
| engarrafamento em volta do jogador (30 carros completos), 60 pessoas, 8 bonecos | 3,9 a 4,5 | 4,6 a 6,2 |
| idem, 20 bonecos | 5,2 a 5,8 | 6,5 a 7,1 |

- Duas rodadas; o pior quadro isolado chegou a 14 ms, no aquecimento. Não inclui o Jolt, o desenho nem a lógica do trânsito. O quadro inteiro tem 16,7 ms.
- Níveis: 240 Hz até 35 m, 120 Hz até 90 m, modelo de uma linha depois. Na troca, em 15 situações, o maior desvio num quadro foi 0,4 cm e 0,16 grau.

## Fontes
Freada, arrancada e curva
- HB20, Fox e Up: https://www.car.blog.br/2015/09/novo-hyundai-hb20-2016-desempenho.html (a página não diz quem mediu a freada)
- Gol 1.0 2016, teste da Quatro Rodas: https://exame.com/casual/novo-gol-e-jogada-de-craque-ou-lance-perdido/
- Strada 2021: https://novoguscar.blogspot.com/2020/07/lancamento-fiat-strada-2021.html (cita a Quatro Rodas)
- Dolphin e Dolphin Mini: https://www.dailymotion.com/video/xa5k404 (só li a descrição do vídeo)
- Fusca: http://vw85.blogspot.com/2013/12/descricao-tecnicas-fuscas-1200-1300.html (só li o trecho da busca; não diz qual motor)
- Opala, Quatro Rodas de março de 1976: https://museumcar.blogspot.com/2011/09/opala.html
- Fiesta, 0,79 g e 3,9 graus: https://www.researchgate.net/publication/358198903 (só o trecho da busca)
- Lista da Car and Driver: http://ksl-web.stanford.edu/people/kpfleger/auto/handling.html (só o trecho da busca)
- 0 a 100 e máxima: `campo/carros/catalogo/FONTES.md`

Pneu e piso
- Coeficientes: https://hpwizard.com/tire-friction-coefficient.html
- Pacejka, *Tyre and Vehicle Dynamics*; Milliken, *Race Car Vehicle Dynamics*; Gillespie, *Fundamentals of Vehicle Dynamics*: usei a forma das equações, **de memória, sem abrir os livros agora**. Horne: do mesmo jeito.

Batida
- 10.876 ensaios, amassado por velocidade e massa: https://engrxiv.org/preprint/download/7697/12575/10872
- Rigidez e restituição em parede: https://jsheld.com/uploads/Vehicle-Frontal-Crush-Stiffness-Coefficients-Trends.pdf
- Restituição cai com a velocidade: https://saemobilus.sae.org/content/931842 e https://saemobilus.sae.org/papers/determination-mechanisms-motor-vehicle-structural-restitution-crash-test-data-1999-01-0097

Moto
- Ninja 400: https://motorcyclistonline.com/story/buyers-guide/2021-kawasaki-ninja-400 , https://motostatz.com/?p=369 , https://www.slashgear.com/1911763/kawasaki-ninja-400-how-fast-top-speed-acceleration-times/
- PCX 125: https://en.wikipedia.org/wiki/Honda_PCX
- Cossalter, Sharp: forma do modelo, de memória.

Corpo
- Lançamento de pedestre, ensaios e PC-Crash: https://arxiv.org/vc/arxiv/papers/0803/0803.2402v1.pdf
- Inclinação máxima, reação e passo: https://media.isbweb.org/images/conf/2005/abstracts/0430.pdf
- SIMBICON: https://www.cs.ubc.ca/~van/papers/2007-siggraph-simbicon.pdf ; Zordan e Hodgins: https://www.ri.cmu.edu/publications/motion-capture-driven-simulations-that-hit-and-react (li só os resumos; deles vieram as ideias, não os números)
- Massas das peças: as de `js/boneco.js`. Método do boneco: Müller e outros, 2020 (XPBD em corpos rígidos), de memória.

## Carga, objetos soltos, portas e corpo vivo (28/12)
| O quê | Simulado | Real | Fonte |
|---|---|---|---|
| Tor Quintal com 36 kg na mala | traseira desce 1,4 cm; 0 a 100 de 13,5 para 13,9 s | sem medida publicada achada | |
| Tor Quintal com 261 kg | desce 5,3 cm; 0 a 100 em 16,4 s; 80 a 0 de 32 para 36 m | carregado freia em mais espaço; o número por carro não achei | Federal Register, 17/07/2001, ensaios de Aberdeen |
| Garrafa cheia caindo em piso duro | 25 cm: 0% quebra; 55 cm: 40%; 1,2 m: 100% | garrafa de 250 ml cheia quebra entre 45 e 56 cm no concreto | patente US 9.169.042 |
| Porta-malas de hatch abrindo | 0,75 a 0,9 s, com a mão até 24 graus | 0,9 s é o pedido da Direção, não medida | `porta-malas-e-roda.md` |
| Giro de osso na troca animação e física | até 12,2 graus; 18,9 no atropelamento | teto do contrato: 15 | `DUPLAS.md` |
| Pé apoiado na troca | até 2,2 cm | teto do contrato: 3 | `DUPLAS.md` |
| Oito corpos caindo | 1,55 ms por quadro (Xeon de 2,6 GHz) | teto do contrato: 1,5 | `DUPLAS.md` |

**Aproximações novas.** Massas, atritos e torques de porta são estimados. A energia que quebra vidro foi ajustada para a queda da patente; em pancada com apoio macio a literatura mede 30 a 40 J (Bolliger, 2009), e o modelo só trata isso por um fator de maciez. Contato de objeto é por pontos: aresta contra aresta passa. Carga mais para um lado inclina o carro, mas não muda o centro de massa lateral na curva. Teto que amassa usa resistência estimada. Acima de 90 objetos mexendo o cálculo fica mais grosso para caber no tempo: o carro na loja pede uns 2 a 5 ms por quadro durante um segundo.
**Ajuste perdido:** `turmalina-seis-bocas` faz 7,9 s e a ficha estimada diz 6,3; com aquela potência e aquele peso não dá.


## Cabelo e roupa (`testes/pano.mjs`, malhas da Marina e do Nelson)

Estes números são do simulador. **Não achei medida real de mecha cacheada nem de camisa solta no corpo para pôr ao lado**: o ponto em que o cabelo deita 45 graus (6,2 m/s), a mola do tecido e a gramatura (180 g/m² seca, 420 molhada) são estimativas.

| O quê | Resultado |
|---|---|
| Ponta do cabelo a 10, 20, 40 e 60 km/h | 1,6; 5,1; 10,6; 13,1 cm em média |
| Barra da camisa a 10, 20, 40 e 60 km/h, pico | 3,2; 4,0; 5,2; 5,6 cm (Marina), 4,0; 7,7; 10,1; 10,8 (Nelson) |
| Virar a cabeça 75 graus em 0,35 s | fica 6,5 cm para trás, assenta em 1,9 s |
| Fios dentro do ombro ao virar | 0,4%, contra 9,6% com o cabelo rígido |
| Fios dentro do ombro, vento de 43 km/h pelas costas | 2,7% |
| Molhado, mesmo vento | ponta 3,1 cm contra 9,4 seco |
| Custo por pessoa, processador deste computador de teste | 20 a 40 µs a Marina, 7 a 14 o Nelson (teto pedido: 300) |

Fraco: o custo na placa de vídeo não foi medido; a normal não gira com a mecha, então o brilho do cabelo fica o do repouso; a 30 e a 144 quadros até 2 mechas podem cair de lados diferentes do ombro.

## Boneco contra objetos (`testes/encosta.mjs`)

| Situação | Resultado no simulador |
|---|---|
| Cai contra balcão fixo | pior instante 11 cm (a mão, por 3 quadros de 1/120 s), 0 no fim |
| Cai de costas na cadeira de 2,4 kg | cadeira sai 1,7 m; pior instante 11 cm, 0 no fim |
| Jogada numa gôndola cheia de 38 kg | móvel tomba, 28 de 28 produtos no chão, 0,3 cm no fim |
| Gôndola tomba sobre quem está no chão | fica apoiada no corpo e quieta |
| Um corpo cai em cima do outro | troncos não se misturam, 1,8 cm de deriva em 2 s |
| Quatro corpos em quatro gôndolas cheias | 0,7 a 1,3 ms por passo de 1/120 s conforme a máquina, contra 0,5 sem objetos |

Sem medida real para comparar. Os valores são de coerência: não atravessar, não saltar, assentar.

## Pátio, Terrão e Pirita (`testes/jeitos.mjs`)

| | 0 a 100 (ficha) | máxima (ficha) | 80 a 0 | 40 a 80 em 3ª | inclina por g | sai de frente | responde ao volante |
|---|---|---|---|---|---|---|---|
| tor-quintal | 13,4 (13,4) | 166 (166) | 32,2 m | 6,7 s | 6,7° | 3,5°/g | 142 ms |
| tor-caixote | 13,0 (13,0) | 155 (155) | 33,1 m | 5,0 s | 6,8° | 4,6°/g | 167 ms |
| tor-terceirao | 14,6 (14,6) | 160 (160) | 33,2 m | 7,2 s | 7,4° | 3,9°/g | 150 ms |
| druida | 14,2 (14,2) | 158 (158) | 32,1 m | 6,7 s | 6,1° | 2,8°/g | 133 ms |

Só 0 a 100 e máxima foram acertados contra a ficha do Catálogo. **Suspensão, direção, freio e torque em baixa são ESTIMADOS.**
Medidas soltas que achei: Gol 1600 refrigerado a ar, 80 a 0 em 34,1 m (supercarros-carrosesportivos2013.blogspot.com, sobre a Quatro Rodas); Celta 1.0 2011, 40 a 80 em 3ª em 7,9 s e 60 a 100 em 4ª em 13,1 s (car.blog.br). O nosso Pirita faz 6,7 e 10,8: **retoma melhor do que o real**, porque as marchas dele são calculadas, não medidas.
O Terrão macio, que aderna e é fraco em baixa, segue relato de dono do 16V 2001 (autoentusiastasclassic.com.br), não medida.

## MASP novo (`testes/masp.mjs`)
O chão do jogo e o da Obra diferiam em cerca de 90 m² (rampas e esquinas); agora são iguais fora da quina da guia. 90 carros ao acaso: nenhum enroscado. 6.000 pontos a pé: nenhum prende nem treme. Entre dois balizadores do vão sobram 2,09 m: carro popular **passa**.

## Levantar debaixo de móvel (`testes/encosta.mjs`)

| Em cima da pessoa | O que faz | De pé em |
|---|---|---|
| nada | levanta | 2,0 s |
| cadeira | empurra | 2,8 s |
| mesa de 11 kg | empurra | 2,7 s (idosa 3,4) |
| gôndola de 38 kg tombada | empurra | 3,6 s |
| tampo fixo a 75 cm | rasteja 0,7 m | 3,5 s |
| tampo fixo, fechado de três lados | rasteja 1,3 m pela saída | 4,8 s |
| SUV parado | rasteja para fora | 10,3 s |

Força do empurrão (260 N) e velocidade de rastejar (0,55 m/s) são ESTIMADAS. O rastejar é força no corpo todo com braço e perna do boneco mexendo; **falta clipe da Animação**.

## Racha, 421, Bijuteria, Chaveco, Um e Jaçanã (`testes/jeitos.mjs`)
0 a 100 e máxima batem com a ficha do catálogo. Suspensão, direção, freio e curva de torque são ESTIMADOS pelo tipo do carro.

| Carro | 0 a 100 / máxima | 80 a 0 | 40 a 80 em 3ª |
|---|---|---|---|
| 421 | 14,9 s / 160 | 28,5 m | 7,3 s |
| Bijuteria | 13,3 / 167 | 28,7 | 6,6 |
| Chaveco | 14,2 / 151 | 32,1 | 5,8 |
| Um | 15,4 / 151 | 32,1 | 6,8 |
| Racha | 18,0 / 150 | 33,1 | 7,9 |
| Jaçanã | 10,9 / 180 | 28,0 | 4,7 |

- **Chaveco, 2ª marcha, pé no fundo em curva a 32 km/h:** seco sai 5 graus; molhado, 59; molhado com pé leve, 3. Com a ajuda do teclado, 44. O Tor Quintal, de tração dianteira, fica em 4. Toque curto no acelerador a 40 ou 60 km/h desliza até 11 graus e volta em cerca de 1 s.
- **Retomada:** o Chaveco faz 40 a 100 em 4ª em 12,2 s; o Chevette publicado, cerca de 17,8 (neonseguros.com.br). O nosso retoma melhor que o real. Não achei teste de pista aproveitável de HB20, Onix, Corsa e Mille.
- **Guia de 15 cm a 20 km/h:** o curso curto fazia o Um pular 12 cm e o 421 e a Pirita, 9. Corrigido: os dez passam com menos de 8,5.
- **Jaçanã:** o câmbio do híbrido é imitado por marchas com troca quase sem pausa. Não há motor elétrico separado.

## Moto de entrega (`testes/entrega.mjs`)
Trilha 160 com ficha **de memória, sem fonte de pista**. 0 a 60 km/h em 5,3 s vazia e 5,6 s com baú de 14 kg. Curva a 60 km/h: 35 graus. Corredor de 1,46 m entre 18 carros a 27 km/h, entrando até 20 cm fora do meio: nenhum toque. Fechada a 47 km/h: a moto para, o piloto passa dela. Custo com 40 carros em volta: 0,18 ms por quadro aqui.
Falta: subir guia a 20 km/h ainda empina de 19 a 25 graus, acima do que parece natural.

## Ladeira da Augusta, dentro do jogo
Três pontos (z 70, 110 e 150), subindo, descendo e atravessado. Freio de mão por 8 s: a física nova não anda; a de sempre anda até 0,6 cm, e 4 cm atravessada. Saída na subida: nenhuma volta para trás; em 4 s, 18 a 21 m na nova e 15 a 16 na de sempre.

## Parkour: atrito e alcance (`testes/parkour.mjs`)
| Sola de borracha em | Seco | Molhado | Fonte |
|---|---|---|---|
| concreto áspero | 0,65 | 0,60 | NIST, Sigler, J. Res. 40, 1948, salto de borracha |
| argamassa gasta | 0,64 | 0,28 | idem |
| tijolo de piso | 0,68 | 0,38 | idem |
| ladrilho | 0,69 | 0,28 | idem |
| metal | 0,80 | 0,50 | por baixo do Exército dos EUA, ADA280794: 0,7 a 1,1 seco e 0,5 a 0,9 molhado, em aço e alumínio novos |
| reboco, lataria, vidro, telha, madeira, pedra, grade | | | ESTIMADO |

- O tênis vale 1,16 vez o salto de borracha; os outros calçados e a pega da mão são ESTIMADOS. O texto do NIST veio de leitura automática: dois valores de madeira ficaram duvidosos e não usei.
- Um passo na parede pede 0,68. É conta minha sobre a curva do quadril de Lawson (2015): entra a 3,1 m/s, sai a 1,5, em 0,37 s. Reboco seco tem 0,77; molhado, 0,49: escorrega. Concreto áspero molhado tem 0,70: pega. O segundo passo é ESTIMADO.
- 500 obstáculos sorteados das caixas de colisão da v66: nenhuma mão no vazio, ninguém termina dentro de algo. 310 são prédio alto demais. O jogo não guarda material nas caixas: tudo foi testado como reboco.
- Quadril: maior mudança num quadro de 0,78 m/s, no pé batendo no chão depois de cair da parede. Os movimentos que dão certo ficam perto de 0,55. O limite do projeto é 0,5.
- Cabelo e roupa no movimento de parkour: ponta do cabelo da Marina sobe até 24,6 cm no passo na parede e 7,8 na descida; barra até 3,8 cm; sobra de 0 a 15 mm depois de 1,3 s. **Falha aberta:** 30 e 144 quadros por segundo divergem em três mechas, desde o cabelo novo das 11h02.

## Peça quebrada ao dirigir (`testes/sintomas.mjs`)
Chaveco, asfalto seco. Carro inteiro anda igual ao de antes, sem 1 mm de diferença em 6 s.
- carro inteiro igual: 0.0e+0 m de diferença em 6 s
- puxa de lado: 10.3 m fora da linha em 4 s a 50 km/h, sem mexer no volante
- perde força: 0 a 60 em 5.5 s inteiro, 10.1 s com 55% da força
- cilindro morto só dá soluço (a força quem tira é o Dano): 5.6 s sem o torque do Dano
- soluço no ritmo do giro: força de 62% a 112%, banco treme 0.42 m/s² a 33 Hz
- freio de um lado só puxa: 18.6 m inteiro; 29.5 m e 7.0 m de lado sem a dianteira direita
- freio fraco: 33.3 m
- sem motor o pedal endurece: 42% da ajuda depois de várias pisadas
- perdeu marcha: não passa da 2ª, 67 km/h
- marcha que não entra: 3ª arranha (9x), usou 1, 2, 4; 65 km/h em 30 s
- roda torta sacode: carga na roda balança 927 N contra 10; volante treme 6.9° a 10 Hz
- folga na direção: volante a 10% e o carro segue reto
- mola quebrada arria o canto: 3.9 cm mais baixo

Tamanho dos sintomas (aro torto por grau, folga, vácuo do freio, limiares do câmbio): **estimado**, não achei medida. Cilindro que morre uma vez a cada duas voltas do motor é da mecânica do quatro tempos.

## Chãos (`testes/cidade.mjs`)
Freada do Chaveco de 50 km/h, piloto que dosa, em metros; pé com tênis.

| Chão | seco | molhado | pé seco | pé molhado | origem |
|---|---|---|---|---|---|
| asfalto_novo | 14.6 | 21.0 | 0.84 | 0.70 | derivado |
| asfalto_velho | 15.1 | 19.7 | 0.84 | 0.72 | derivado |
| asfalto_remendo | 15.1 | 20.8 | 0.81 | 0.67 | estimado |
| asfalto_recape | 14.6 | 20.5 | 0.81 | 0.70 | estimado |
| asfalto_jacare | 15.9 | 21.0 | 0.81 | 0.67 | estimado |
| concreto_onibus | 14.9 | 19.4 | 0.79 | 0.70 | derivado |
| faixa_pintada | 16.4 | 31.5 | 0.72 | 0.39 | estimado |
| tampa_ferro | 20.9 | 51.8 | 0.67 | 0.35 | estimado |
| mosaico | 19.1 | 34.2 | 0.70 | 0.37 | estimado |
| ladrilho_paulista | 17.3 | 30.0 | 0.77 | 0.46 | estimado |
| cimento_liso | 16.6 | 30.1 | 0.74 | 0.42 | derivado |
| intertravado | 17.1 | 22.9 | 0.79 | 0.63 | estimado |
| placa_concreto | 16.7 | 23.7 | 0.77 | 0.60 | derivado |
| granito | 18.2 | 42.0 | 0.67 | 0.28 | estimado |
| caco_ceramica | 19.0 | 42.0 | 0.70 | 0.30 | estimado |
| miracema | 17.8 | 26.0 | 0.79 | 0.56 | estimado |
| tatil | 18.5 | 30.1 | 0.77 | 0.49 | estimado |
| cimento_cru | 16.3 | 22.2 | 0.81 | 0.67 | estimado |
| paralelepipedo | 18.3 | 28.0 | 0.72 | 0.46 | medido |
| terra_batida | 19.1 | 26.4 | 0.67 | 0.44 | derivado |
| grama_pisada | 22.2 | 39.6 | 0.63 | 0.37 | derivado |
| piso_posto | 16.0 | 28.1 | 0.72 | 0.42 | estimado |
| piso_garagem | 17.4 | 38.1 | 0.70 | 0.30 | estimado |
| piso_feira | 15.5 | 25.1 | 0.70 | 0.39 | estimado |

Medido: paralelepípedo seco, pico de 0,53 a 0,85 a uns 40 km/h (BASt F117, https://opus4.hbz-nrw.de/opus45-bast/files/1820/F117_25.pdf); uso 0,75. **A maior parte da tabela é estimativa** encaixada entre os poucos valores medidos; óleo, folha e lixo também.

## Corpo do motorista
Ressonâncias: tronco de lado perto de 1 Hz e corpo todo na vertical perto de 5,5 Hz (Wu, Southampton, https://eprints.soton.ac.uk/447187/1/Jun_Wu_PhD_Dynamics_Group_20200615.pdf); rolagem de 0,7 a 1,5 Hz (Lin 2020, https://doaj.org/article/6d0cd261d69a42aa8fef0e545355f24a). Uso 1,05 e 5,0 Hz. **Estimado:** quantos graus o corpo pende por g (11 de lado, 8,5 à frente), as mãos, o olhar e a relação de direção 16:1. O cinto trava com 0,45 g, valor da norma UN R16 que não reabri. Na batida é uma mola com limite, para desenhar, não serve para lesão.

## Ar atrás do carro e fogo
Esteira: velocidade cai com a distância elevada a -2/3 (Howell 2011, https://saemobilus.sae.org/content/2011-01-0178). O tamanho sai do arrasto do carro: a conta devolve CdA 0,72 a 2, 10 e 30 m. A 50 km/h: 6,7 m/s a 0,5 m, 2,4 a 5 m e 1,4 a 20 m. Num ensaio de túnel em escala, com carros em fila, a queda foi de 40%, 20% e 10% a 3,1, 9,3 e 15,5 alturas (PolyU, https://theses.lib.polyu.edu.hk/bitstream/200/7213/1/b26526682.pdf); a minha dá perto de 20%, 14% e 11%: **fraca de perto, certa de longe**. A bolha colada na traseira, o giro e o `rasgo` são estimados. Chama (Heskestad), pluma (McCaffrey) e teto (Alpert) são fórmulas de engenharia de incêndio que escrevi sem reabrir os artigos: 5 MW dão 5,1 m de chama, dentro dos 4 a 5 m do pedido por pouco. Não é simulação de fluido: carro não faz sombra de vento em outro.

## Grade, escada de marinheiro e o que há em cima do muro (`testes/parkour.mjs`)
348 subidas (grade de 1,7 a 4,5 m, escada de 2,7 a 5,5 m, gente de 1,55, 1,75 e 1,92 m, com e sem fôlego): sempre dois apoios ou mais durante a subida, perna até 1,06 m da bacia à sola e braço até 1,25 m da bacia à mão, para quem tem 1,75 m. Grade de 2,6 m leva 7,3 s; escada de 6 m, 10,1 s. Esses dois limites de alcance também são estimados. A primeira versão publicada (49088b17) esticava a perna até 1,41 m na travessia da grade e não passava no próprio teste. **Tempo por lance (0,45 s na escada, 0,55 s na grade), fôlego e lesão de cada perigo são estimados**: não procurei medida. O choque solta a mão e a pessoa cai do lado de fora.

## Moto devagar (`testes/moto.mjs`)
Antes, de 7 a 16 km/h, D virava para a esquerda (a 11 km/h, 3,1 rad para o lado errado em 2 s). Agora 1.480 casos de 4 a 58 km/h, cinco motos, seco e molhado, passo de 1/120 e de 0,032 s: nenhum errado. Na passagem dos 20 km/h o giro muda 0,026 rad/s fora do que vinha mudando, e a inclinação 1,4 grau. Abaixo de 20 é a conta da bicicleta, não a do pneu: **aproximação**. A velocidade da passagem é escolha minha. De 23 km/h para cima o contraesterço desvia de 3 a 4 graus antes de entrar na curva.

## Parkour com os corpos e os clipes da Animação (`testes/sorteados.mjs`)
O alcance sai do ombro, do braço e de 55% da mão de cada corpo; o dela é 5,5% menor que o dele. Resultado dos 500: 178 com clipe, mão até 0,4 cm da borda e pé até 1,9 cm, medidos no corpo animado da página, sem placa. A desaceleração antes do obstáculo (3,6 m/s²) é estimada.

## Motor por carro (`testes/motor.mjs --todos`)
Batida de frente em cheio contra muro, pé no fundo. Vida até 600 s; "chega" é a velocidade alcançada em 45 s.
```
    carro                 lata frente mec. vidro |  30: radiador vida | 50: motor chega vida | 80: motor chega vida
    171                  1.11 0.96  0.84 0.85 | 0.65   600 s | 0.46   66  134 s | 0.00    0    0 s
    421                  0.99 0.99  0.98 1.00 | 0.71   600 s | 0.65  100  181 s | 0.07   24   64 s
    tor-caixote          0.90 0.90  0.92 0.85 | 0.61   600 s | 0.59   64  172 s | 0.00    0    0 s
    tor-bolota           0.92 0.92  0.88 1.00 | 0.62   600 s | 0.56   63  164 s | 0.00    0    0 s
    tor-terceirao        0.93 0.93  0.90 1.00 | 0.64   600 s | 0.61  100  172 s | 0.00    0    0 s
    tor-quintal          0.95 0.95  0.96 1.00 | 0.67   600 s | 0.61  102  179 s | 0.00    4    6 s
    fiasco-um            0.92 0.92  0.93 1.00 | 0.63   600 s | 0.48   65  148 s | 0.00    0    0 s
    pareo                0.95 0.95  0.93 1.00 | 0.66   600 s | 0.59   66  172 s | 0.00    0    0 s
    racha                0.90 0.90  0.87 1.00 | 0.59   600 s | 0.52   64  154 s | 0.00    0    0 s
    druida               0.94 0.94  0.95 1.00 | 0.66   600 s | 0.58   66  171 s | 0.00    0    0 s
    balada               0.98 0.98  0.93 1.00 | 0.69   600 s | 0.61   93  174 s | 0.02    5   21 s
    cade                 0.90 0.90  0.89 1.00 | 0.60   600 s | 0.43   64  135 s | 0.00    0    0 s
    raposao              1.00 1.00  0.95 1.00 | 0.72   600 s | 0.62   99  180 s | 0.04   21   46 s
    bijuteria            1.00 1.00  0.98 1.00 | 0.72   600 s | 0.67  103  184 s | 0.10   30   70 s
    chinelo              0.96 0.96  1.05 1.00 | 0.70   600 s | 0.63  114  188 s | 0.05   34   64 s
    fofoca               1.15 1.00  0.90 0.85 | 1.00   600 s | 1.00   96  600 s | 1.00   92  600 s
    trambolho            1.02 1.02  1.03 0.92 | 1.00   600 s | 1.00  111  600 s | 1.00   88  600 s
    taguatinga           1.18 1.02  0.99 0.85 | 1.00   600 s | 1.00  100  600 s | 1.00   94  600 s
    chaveco              0.91 0.91  0.92 0.85 | 0.62   600 s | 0.51   65  157 s | 0.00    0    0 s
    taruma               0.96 0.96  0.92 0.85 | 0.67   600 s | 0.66  128  178 s | 0.04   38   53 s
    recruta              0.92 0.92  0.94 1.00 | 0.64   600 s | 0.59   74  174 s | 0.00    0    0 s
    turmalina            1.01 1.01  0.92 0.85 | 0.72   600 s | 0.70  139  191 s | 0.12   33   71 s
    minuano              1.18 1.03  0.92 0.85 | 0.74   600 s | 0.71  140  186 s | 0.14   38   74 s
    bate-volta           0.93 0.93  0.92 0.85 | 0.64   600 s | 0.62  118  175 s | 0.00    0    0 s
    vice-rei             0.97 0.97  0.92 0.85 | 0.68   600 s | 0.68  107  183 s | 0.07   30   60 s
    santinho             0.96 0.96  0.92 0.85 | 0.67   600 s | 0.68  151  183 s | 0.06   39   59 s
    vicinal              1.20 1.20  1.05 1.05 | 0.86   600 s | 0.82  151  215 s | 0.36   67  132 s
    bocha                1.04 1.01  0.96 1.05 | 0.73   600 s | 0.68  172  187 s | 0.10   35   71 s
    quilo                1.08 1.05  0.98 1.05 | 0.76   600 s | 0.71  161  192 s | 0.16    6   86 s
    travessa             1.11 1.08  0.97 1.05 | 0.78   600 s | 0.72  168  193 s | 0.19   34   91 s
    largo                1.03 1.00  1.05 1.05 | 0.73   600 s | 0.68  152  191 s | 0.13   14   83 s
    grisalho             1.08 1.05  1.15 1.05 | 0.79   600 s | 0.82  161  217 s | 0.32   74  132 s
    cidadao              1.07 1.04  1.11 1.05 | 0.77   600 s | 0.78  168  207 s | 0.27   64  118 s
    bussola              1.18 1.14  0.96 1.05 | 0.82   600 s | 0.83  180  201 s | 0.32   77  117 s
    renegociado          1.11 1.08  1.12 1.05 | 0.80   600 s | 0.76  160  207 s | 0.26   50  118 s
    treta                1.12 1.08  0.97 1.05 | 0.78   600 s | 0.76  159  193 s | 0.23   50  101 s
    cruzado              1.10 1.07  1.06 1.05 | 0.79   600 s | 0.77  152  200 s | 0.25   58  111 s
    garrote              1.33 1.33  0.97 1.05 | 0.91   600 s | 0.97  175  235 s | 0.54   77  167 s
    agroluxo             1.66 1.66  1.85 1.05 | 0.99   600 s | 1.00  163  600 s | 0.87  158  324 s
    merreca              0.97 0.94  1.04 1.05 | 0.68   600 s | 0.51   66  168 s | 0.00    0    0 s
    garoa                1.10 1.07  0.97 1.05 | 0.77   600 s | 0.75  167  196 s | 0.22   49   99 s
    trocado              1.08 1.05  1.05 0.97 | 0.77   600 s | 0.71  113  196 s | 0.18   42   92 s
    maratona             1.61 1.61  1.81 0.97 | 0.99   600 s | 1.00  138  600 s | 0.85  134  306 s
    chalana              1.10 1.10  1.12 1.05 | 0.81   600 s | 0.77  155  211 s | 0.28   49  123 s
    carreto              2.02 2.02  1.84 0.97 | 1.00   600 s | 1.00  106  600 s | 1.00  106  414 s
    recreio              1.34 1.30  1.62 0.97 | 0.93   600 s | 0.90  137  389 s | 0.57   69  230 s
    espigao              1.07 0.99  0.69 1.00 | 0.64   600 s | 0.62  224  152 s | 0.00    0    0 s
    48x                  1.08 0.99  0.77 1.00 | 0.67   600 s | 0.56   81  152 s | 0.00    0    0 s
    turmalina-seis-bocas 1.23 0.99  0.65 0.85 | 0.63   600 s | 0.60  186  146 s | 0.00    0    0 s
    lotado               2.18 2.12  1.01 1.05 | 1.00   600 s | 1.00   80  600 s | 1.00   80  248 s
    lotacao              1.81 1.75  1.02 1.05 | 1.00   600 s | 1.00   94  600 s | 1.00   92  240 s
certo  30 km/h: os 48 de motor na frente andam 10 min com o pé no fundo: todos
certo  e quase todos com o radiador pingando: todos, fora os de mais de 1.600 kg
certo  50 km/h: dirigem mal por mais de 100 s: todos
certo  80 km/h: os 19 populares acabam: todos em menos de 100 s
certo  80 km/h: picape de chassi ainda anda: agroluxo 324 s, 158 km/h
tudo certo
```
As notas são contas com massa, ano, chassi, altura do solo, motor e idade. **São escolha de jogo**: não há medida de fábrica por trás. Elétricos ficaram de fora do teste.

## Volante: carga, chuva e 24 chãos (`testes/volante.mjs`)
```
    chão                 treme°   Hz  desvio° banco  juntas | curva: N·m seco, molhado  leve seco, molhado
    asfalto_novo          0.14     7    0.0   0.01     0    |   7.84   5.87     0.00   0.00
    asfalto_velho         0.24     9    0.0   0.02     0    |   7.73   6.30     0.00   0.00
    asfalto_remendo       0.42     6    2.8   0.04     8    |   7.72   5.93     0.00   0.00
    asfalto_recape        0.20     3    0.0   0.02     4    |   7.83   6.06     0.00   0.00
    asfalto_jacare        0.32    20    4.0   0.14     0    |   7.52   5.81     0.00   0.00
    concreto_onibus       0.22     2    0.0   0.01     7    |   7.78   6.33     0.00   0.00
    faixa_pintada         0.20     7    0.0   0.02     0    |   7.23   3.26     0.00   0.18
    tampa_ferro           0.16    24    0.0   0.08     0    |   5.74   1.85     0.00   0.90
    mosaico               0.23    24    2.7   0.19     0    |   6.46   2.82     0.00   0.72
    ladrilho_paulista     0.17    24    0.1   0.10     0    |   7.05   3.40     0.00   0.08
    cimento_liso          0.24     7    0.0   0.02    14    |   7.21   3.38     0.00   0.09
    intertravado          0.21    24    1.6   0.15     0    |   7.18   4.87     0.00   0.00
    placa_concreto        0.24    18    0.5   0.06    36    |   7.30   4.40     0.00   0.00
    granito               0.15    12    0.0   0.01     0    |   6.69   2.33     0.00   0.86
    caco_ceramica         0.14    24    0.0   0.06     0    |   6.46   2.33     0.00   0.86
    miracema              0.25    24    3.2   0.13     0    |   6.92   4.14     0.00   0.00
    tatil                 0.26    24    4.0   0.16     0    |   6.78   3.37     0.00   0.10
    cimento_cru           0.37    14    1.9   0.05     0    |   7.32   5.20     0.00   0.00
    paralelepipedo        0.31    24    6.3   0.18     0    |   6.72   3.86     0.00   0.00
    terra_batida          0.53    12    6.6   0.10     0    |   6.52   3.48     0.00   0.40
    grama_pisada          0.56    10    7.0   0.22     0    |   4.28   2.15     0.23   0.69
    piso_posto            0.20     3    0.0   0.01    11    |   7.36   3.83     0.00   0.00
    piso_garagem          0.14     4    0.0   0.01     0    |   6.82   2.66     0.00   0.82
    piso_feira            0.24     9    0.0   0.02     0    |   7.55   4.57     0.00   0.00
certo  os 24 chãos se distinguem no volante: nenhum par igual
certo  paralelepípedo treme bem mais que asfalto novo: 0.31° contra 0.14°, volante anda 6.3°
certo  chuva: o volante fica leve antes: na mesma curva a 60 km/h: 8.00 N·m seco, 4.39 molhado; leve 0.00 e 0.93
certo  poça funda a 95 km/h: o carro boia e o volante solta: leve 0.98 contra 0.00
certo  180 kg atrás do eixo: frente leve, volante mais mole: frente com 89% do peso (vazio 98%), 8.71 para 6.15 N·m
certo  três pessoas no banco de trás: na mesma curva o carro fica 0.6 m fora da linha do vazio em 4 s
certo  carga de um lado só: 120 kg na direita: o carro anda 1.0° torto e quase não puxa (1 cm em 4 s)
certo  frear com um lado na grama puxa o volante: puxão 0.27, desvia 0.22 m
certo  sem direção hidráulica pesa mais: Chaveco 7.83 N·m, 421 3.09
tudo certo
```
O momento sai da força de lado do pneu vezes o braço (trilha) que encolhe até sumir no limite de aderência, que é o que faz o volante ficar leve. **Estimado:** comprimento da trilha, relação 16:1, ajuda da direção hidráulica, tamanho do tremor e das juntas. O ritmo do tremor é velocidade dividida pela onda do chão, com teto de 24 Hz.

## Erro antigo no diferencial, corrigido em 28/12
Em marcha baixa, a resistência da roda (rolagem, freio, pneu murcho) entrava multiplicada por até uns seis, porque a conta das duas rodas juntas com o motor somava em vez de repartir. No carro inteiro a calibração escondia; com dois pneus murchos ele não passava dos 15 a 35 km/h. Consertado em `carro.js` e **os 52 carros foram recalibrados**: o rendimento mudou até 5,7% (421: 0,847 para 0,799) e 0 a 100 e máxima continuam batendo com a ficha. A freada do 48x foi de 25,2 para 24,7 m a 80 km/h; o teste pedia mais de 25, limite de popular, e agora aceita 23,5 para esportivo.

## Peças soltas e materiais (28/12)
| O quê | Simulado | Referência | Fonte |
|---|---|---|---|
| porta da frente, sedã médio | 29,5 kg | 29,5 kg (58,99 o par) | EDAG/NHTSA 2013, Accord 2011 |
| capô | 17,9 kg | 17,89 kg | a mesma |
| moto carenada escorregando de 80 km/h | 68 m | 56 a 86 m | SAE 970963 |
| temperado, bola de 227 g de 2 m e de 3,05 m | aguenta | tem de aguentar | ECE R43 e ANSI Z26.1, pela NHTSA |
| 360 arremessos de peça contra 20 coisas firmes | 0 travessia; 95% até 18 mm, pior 48 | 0 e 15 mm | meta do CONTATO.md, **15 mm não atingida** |
| 40 peças juntas | 1,2 ms em média, 5,7 no pior | 1 ms | meta do PESO.md, **não atingida no pior momento** |

Estimado: energia para marcar, amassar e quebrar (menos a do vidro temperado), rigidez e quique. O jogo de rodas do Accord (93,9 kg) foi dividido por cinco, supondo o estepe junto.

## Carro contra moto (28/12)
| O quê | Simulado | Referência | Fonte |
|---|---|---|---|
| quantidade de movimento antes e depois, sem o chão | até 0,12% | 5% | meta do PESO.md |
| piloto solto a 36, 58 e 87 km/h, até parar | 8,2 · 19,5 · 47,6 m | 7 a 12 · 19 a 28 · 43 a 59 m | fórmula de Searle, atrito 0,62, mais a queda da altura do banco |
| 200 batidas sorteadas | 0 travessia, 0 preso, 0 inválido | 0 | meta do PESO.md |

Estimado: 1.500 N por toque para o guidão ceder, formato do tanque, atrito da roupa no banco (0,30). A moto entra até 24 cm sob o carro por um instante em 1 de 200. O braço que segura o guidão não entra na conta.

## Batida por dentro (28/12)
| O quê | Simulado | Referência | Fonte |
|---|---|---|---|
| torque do pescoço à frente e atrás, parado | 35 e 24 N·m (entrada) | 26 e 17,5 ft·lb | Mertz e Patrick 1971, SAE 710855 |
| 780 batidas de 15 a 90 km/h, 13 carros, cinco direções | 0 inválidas; osso estica até 0,03 mm | 0 | conta própria |
| acordado, depois da pancada | volta a até 3,5 cm da posição | | critério nosso |
| custo | 0,35 ms por corpo por quadro, só durante a batida | | medido aqui, sem placa |

Estimado: rigidez do aro, do vidro e do painel, força para se endireitar, folga do cinto (2,5 cm).

## Porta de carro e puxão (28/12)
| O quê | Simulado | Referência | Fonte |
|---|---|---|---|
| maçaneta | solta o trinco a 24 N mais a mola | 24 N com limitador, 13 sem | patente US 10385602 |
| puxar parado | 400 N homem, 244 mulher | os mesmos (entrada) | Das, medida isométrica |
| fechar sem ficar no primeiro dente | 0,85 m/s na ponta | | estimado |
| folha contra 1.846 vizinhos sorteados que a seguram | 0 mm de entrada, para a até 3,9 mm | 15 mm | meta do CONTATO.md |

Estimado: borracha (150 N na fechadura), ar preso, curso da maçaneta, força da mão no aro (235 N homem, 155 mulher) e a parte de cada dedo.
