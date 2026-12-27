# Dirigibilidade, suspensão na guia e motos pilotáveis

Pedido do Victor em 27/12/2026, 16:00, dirigindo a v44: "carro pulando demais, precisa de uma resposta melhor da suspensão e das rodas em relação às calçadas, melhor dirigibilidade e possibilidade de pilotar motos, com pilotagem única, física e direção de moto realista a depender do tipo de moto; implementar mais umas 3: a Pop 100, a Burgman e a Kawasaki Ninja, tudo com nome mock."

Números de ficha abaixo são aproximados, de memória: conferir na ficha do fabricante antes de fixar.

## 1. Carro pulando na guia (defeito, vem primeiro)

O que vi no notebook: subindo a calçada a 20–27 km/h o painel G marca "rodas no chão 1/4" e o carro quica; molas chegam a −12 cm.

Causas prováveis (conferir):
- a guia é um degrau reto de caixa; a roda testada por raio encontra a quina e recebe um impulso vertical de uma vez;
- curso e amortecimento de suspensão curtos para um degrau de 15 cm.

O que fazer:
1. **Teste de roda por cilindro**, não por raio (`VehicleCollisionTesterCastCylinder` do Jolt), para a roda "rolar" sobre a quina.
2. **Guia com chanfro na física**: 15 cm de altura com rampa de 45° nos 5 cm de cima (a guia real é arredondada); rebaixos de garagem e de faixa de pedestre como rampa de 1:8.
3. **Suspensão**: curso total 16–18 cm no carro de passeio, 20–22 cm em SUV e picape; frequência 1,2–1,5 Hz; amortecimento 0,5 a 0,6 do crítico, mais firme na volta que na compressão; batente progressivo nos últimos 2 cm.
4. **Barra estabilizadora** nos dois eixos (`VehicleAntiRollBar`).
5. Limite de impulso vertical por roda por passo, para a quina nunca lançar o carro.
6. **Critério de pronto** (teste automático): subir guia de 15 cm de frente a 20 km/h e a 45° a 30 km/h com: arfagem menor que 6°, nenhuma roda fora do chão por mais de 0,3 s, centro de massa sem subir mais de 8 cm além da guia, carro estável em menos de 1 s. Acima de 50 km/h pode voar: aí é dano de suspensão (dano-veiculos.md).

## 2. Dirigibilidade do carro

- Direção sensível à velocidade: ângulo máximo de 35° parado caindo para perto de 8° a 100 km/h; velocidade de giro do volante limitada; retorno ao centro sozinho.
- Curva de aderência do pneu (longitudinal e lateral) com pico e queda, por tipo de pneu e por piso (seco 1,0; molhado 0,7; poça 0,45; faixa pintada molhada 0,5; paralelepípedo molhado 0,55).
- Transferência de peso visível: mergulha no freio, levanta na arrancada, rola na curva.
- Freio com distribuição 65/35 e antitravamento nos modelos que têm; freio de mão só atrás.
- Motor com curva de torque por ficha e câmbio que troca na rotação certa, com tranco leve.
- Tração dianteira na maioria da frota: sai de frente no limite; picape vazia sai de traseira no molhado.
- **Carro entalado**: no meu teste o carro ficou preso no canteiro central (x −50, z −2,5), sem andar para frente nem de ré. Precisa de saída: ré sempre com força suficiente e, em último caso, tecla para recolocar o carro na pista.

## 3. Motos pilotáveis

Base: `MotorcycleController` do Jolt (controle de inclinação com mola e amortecedor). F sobe e desce. O piloto aparece no banco com pose por tipo e capacete conforme `fisica-rodas-agua.md`.

Pilotagem comum:
- abaixo de ~15 km/h a moto vira pelo guidão e precisa do pé no chão parada; acima disso vira **inclinando** (contraesterço: o guidão vai um instante para o lado oposto);
- A e D pedem inclinação, não ângulo de guidão; a inclinação possível depende da velocidade e do raio;
- W acelera; S freia os dois freios (70% na frente); Espaço freia só atrás (trava e derrapa);
- freada forte na frente em curva ou no molhado: a frente fecha e a moto cai por baixo (lowside); retomar aderência de repente com a moto atravessada: joga o piloto por cima (highside), mais raro;
- queda: piloto vira o boneco físico; moto desliza de lado com faísca e risca o asfalto; capacete segue a regra de 92% afivelado;
- corredor: a moto passa entre as filas de carro; espelho pode bater.

Três tipos, três pilotagens:

| Moto real | Tipo | Motor e câmbio | Peso | Rodas | Como pilota |
|---|---|---|---|---|---|
| Honda Pop 100 | cub popular | ~97 cm³, ~6 cv, 4 marchas sem manete de embreagem | ~87 kg | aro 17 e 14, finas | leve, ágil, pouco freio (tambor), balança em buraco, máxima perto de 85 km/h, inclina até ~35° |
| Suzuki Burgman 125 | scooter | ~125 cm³, ~9 cv, automático contínuo (sem marcha) | ~110 kg | aro 12 e 10, pequenas | arrancada suave e sem tranco, muito sensível a buraco e guia, pés à frente, raspa a carenagem a ~32°, máxima perto de 95 km/h |
| Kawasaki Ninja 400 | esportiva | ~399 cm³, ~48 cv, 6 marchas | ~168 kg | aro 17, largas | acelera forte, empina em primeira com o acelerador todo, levanta a traseira em freada forte, inclina até ~48°, máxima perto de 190 km/h, piloto deitado |

A moto que já existe no jogo (street 160) fica como quarta pilotagem, no meio do caminho.

Nomes de marca fictícia (o Victor pode trocar):
- Honda já é **Fuji** (monte Fuji prateado): **Fuji Pup 100**
- Suzuki: **Sazuki Burguês 125**
- Kawasaki: **Kawabunga Shinobi 400**

Modelos 3D: procurar CC BY ou CC0 (ainda não procurei); o que não houver, modelar no Blender do repositório. Som por modelo conforme `som.md` (monocilíndrico pequeno, scooter com chiado de correia, bicilíndrico de giro alto).

Página de teste: `?teste=moto&modelo=pup|burgues|shinobi`, com slalom de cones e uma guia.

## 4. Freio de mão e drift (pedido do Victor, 27/12, 16:42)

O freio de mão já existe (Espaço; torque só atrás em `veiculo.js:76`), mas não vira drift: não há curva própria de aderência do pneu no código, então a traseira trava e o carro só para.

- **Curva lateral por pneu**: pico perto de 8 graus de deriva, caindo para 75% do pico a 25 graus e 65% a 45 graus. Traseira com o freio de mão puxado: 45% da aderência lateral, voltando ao normal em 0,35 s ao soltar.
- **Entrar**: Espaço com volante virado acima de 35 km/h, transferência de peso (soltar o acelerador no meio da curva) ou potência nos carros de tração traseira.
- **Segurar**: o volante busca sozinho até 60% do contraesterço necessário e o jogador faz o resto; o acelerador controla o ângulo. Tração dianteira gira e se alinha ao acelerar; tração traseira sustenta.
- **Sair**: ao soltar, a traseira retoma sem chicotear (amortecimento do giro crescente abaixo de 10 graus).
- **Efeitos**: marca de pneu no asfalto conforme a deriva e a carga da roda, fumaça no seco, leque de água no molhado, som que sobe com a deriva, câmera que acompanha a direção do movimento.
- Freio de mão parado segura o carro na ladeira.
- **Critério** (pista seca, HB20): a 50 km/h, volante no batente e Espaço por 0,8 s giram o carro entre 80 e 120 graus sem capotar; a 60 km/h dá para manter de 15 a 35 graus de deriva por 3 s num carro de tração traseira; soltando tudo, alinha em menos de 1,5 s. Curva normal a 40 km/h sem Espaço não escapa no seco.
- Página: `?teste=drift`, pátio vazio com cones e leitura do ângulo de deriva.

## 5. Cada carro com a sua mão (pedido do Victor, 27/12, 20:25)

Hoje a ficha em `veiculo.js` já separa massa, torque, rotação, relação final, cv e ABS; suspensão, direção, freio, câmbio e pneu são iguais para todos. Passar para a ficha de cada modelo. Valores abaixo são ponto de partida, aproximados e de memória: conferir na ficha do fabricante, anotar a fonte.

| Modelo | 0 a 100 | Máxima | 60 a 0 (seco) | Peso na frente | Direção | Suspensão | Caráter |
|---|---|---|---|---|---|---|---|
| Uno | 15 s | 150 | 20 m, sem ABS | 61% | rápida e pesada, sem assistência | mole, rola muito | leve, pula, sai de frente, traseira solta ao tirar o pé |
| HB20 | 14 s | 165 | 18 m | 62% | leve | firme | ágil, previsível |
| Voyage | 11 s | 180 | 20 m, sem ABS | 62% | pesada | média, dura atrás | trava roda, bom de reta |
| Civic | 9,5 s | 195 | 17,5 m | 60% | precisa | firme, baixa | gira alto, o melhor de curva |
| Logan | 11,5 s | 175 | 18,5 m | 61% | lenta | mole, alta | balança, aguenta buraco |
| Creta | 11,5 s | 175 | 18 m | 60% | leve | alta, firme | sobe guia fácil, rola |
| Corolla Cross | 9,8 s | 190 | 17,5 m | 58% | leve | alta, macia | silencioso, câmbio contínuo sem tranco |
| Ônibus | 35 s | 90 | 28 m, freio a ar com atraso de 0,3 s | 35% | muito lenta | mole | pesado, balança para os lados |
| Micro-ônibus | 25 s | 100 | 26 m | 38% | lenta | dura | pula atrás vazio |

Por unidade, variação sorteada de até 4% em potência, freio e alinhamento (um carro velho puxa de leve para um lado).
**Critério**: `tools/testes/fisica` mede 0 a 100, máxima, 60 a 0 e deriva máxima no slalom; cada modelo a no máximo 8% da ficha, e nenhum par de modelos com as quatro medidas iguais dentro de 3%.

## 6. Interiores

Um interior por modelo, com o desenho do painel daquele carro (sem logo): instrumentos que funcionam (rotação, velocidade, combustível, luzes de seta e freio de mão), volante na proporção certa e girando com as mãos do personagem, alavanca de câmbio que se move, pedais, bancos com tecido e costura, forro das portas, retrovisores com imagem de verdade (reflexo em baixa resolução, um por vez), luz de teto, objetos que mudam por carro (terço, cheirinho, capa de banco, garrafa, celular no suporte). À noite, painel aceso. Primeiro HB20 e Uno, depois os outros.
