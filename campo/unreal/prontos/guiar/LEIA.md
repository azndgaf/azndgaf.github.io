# Guiar: Tor Quintal e Magrela, prontos para encaixar
`carro.json` e `magrela.json` têm os números; `TABELA.md`, tudo o que foi medido; `simula/`, a conta e as provas (`node simula/prova-carro.mjs`).
**Honesto:** testado numa conta nossa, refeita no jeito do Chaos, **não na Unreal**. Todos os alvos dos itens 3 e 4 bateram lá, menos o pedal a 18 km/h (58 voltas, alvo 60: é a relação da corrente). Parede, câmera e fps não foram simulados. Quem aprova é a mão do Victor.

## Carro
1. **Campos:** copie `MovementComponent`, `EngineSetup`, `TransmissionSetup`, `DifferentialSetup`, `SteeringSetup`, `RodaFrente` e `RodaTras` para os campos de mesmo nome. `CentroDeMassa_alvo_cm` é onde ele tem de **ficar**; ajuste o override até lá. Curva de esterço em km/h: se o editor pedir milhas, divida por 1,609.
2. **Chão:** o seco e o molhado moram no Material Físico (`Friction` 1,0 e 0,762), não no pneu.
3. **Tração nas quatro, 75% na frente**, é truque: só na dianteira, o molhado dá 4,6 s em vez de 4,0. O jogador não vê.
4. **Volante:** suavize por fora e entregue pronto; ponha as taxas de entrada do Chaos no máximo, senão a demora dobra. `passo = dt / tempo(km/h)`; soltou ou inverteu, `dt / 0,15`.
5. **Ajuda de guinada**, no passo da física (`Async Physics Tick`, 120 Hz). `r` = giro em rad/s, `β = atan2(vLado, |vFrente|)`, `δ` = ângulo da roda:
   - `teto = 0,98 × Friction × 1,05 × 9,8 / v`; `alvo = limita(vFrente × tan δ / (2,464 × (1 + 0,0016 × vFrente²)), ±teto)`
   - `passou = sinal(β) × max(0, |β| − 7°)`, em radianos
   - `acel = limita(9 × (alvo − r) + 14 × passou, ±9)`, vezes `limita((km/h − 8) / 12, 0, 1)`
   - **Espaço:** corta o acelerador e troca por `acel = 9 × (2,2 × volante × (1 − |β| / 50°) − r)`. Sai em 0,4 s, segura perto de 34° e volta ao soltar.
   - Aplique como torque em Z com *Accel Change*, só com roda no chão e marcha para a frente.
6. **Ré:** S abaixo de 1 m/s chama `SetTargetGear(-1, imediato)`; W na ré, `SetTargetGear(1, imediato)`.
7. **Guia e parede:** sobe 15 cm na conta se a caixa de colisão da lata ficar a **17 cm ou mais** do chão. Lata com atrito 0,1 e quique 0,05, para escorregar [estimado].
8. A mola é macia, e no ar a roda desce 18 cm. No desenho, segure em 9.

**Confira na Unreal, nesta ordem** (o que eu supus do motor): 
| Meça | Tem de dar | Se não der |
|---|---|---|
| Parado: altura do carro | roda no lugar do modelo | mude `SpringRate`; `SpringPreload` fica em 0 |
| 45 km/h, volante todo, molhado | 0,80 g | mude só `Friction` |
| 80 km/h, um toque | vira em até 50 ms de física | `CorneringStiffness`: supus 1 = 100 N/rad por roda. Metade ou o dobro ainda anda |
| Arrancada | frente empurra mais | inverta `FrontRearSplit` para 0,25 |
| Curva no limite | não perde aderência de repente | `SideSlipModifier` perto de 1; em 0,7 ele fica ruim |

## Magrela
Não é veículo do Chaos: é uma cápsula que **nunca cai sozinha**. A ordem do Blueprint são os blocos 1 a 7 de `simula/magrela.mjs`:
1. **Pedal:** `quer = limita((topo − v) × 2,5, 0, 1,4) + perdas`; `empurrão = min(quer, potência / massa / v)`. Perdas: rolagem, ar e ladeira. Soltou, roda livre.
2. **Freio:** S usa os dois; Espaço trava só o de trás.
3. **Inclinar:** `curva máx = min(tan 40° / 1,06, 9,8 × tan(limite) / v²)`; `alvo = tecla × atan(v² × curva máx / 9,8)`, limite de 28° ou 18°. Chega em 0,18 s, com a conta fechada do código, igual em qualquer fps.
4. **Virar:** `giro = 9,8 × tan(inclinação) / v`. Abaixo de 6 km/h manda o guidão; de 6 a 12 mistura. `guidão = atan(1,06 × curva)`.
5. **Traseira** abre até 25° com Espaço na curva e volta em 0,3 s.
6. **Ginga** (some a 6 km/h) e **pé no chão** abaixo de 1,8: só no desenho.
7. **Pedivela:** `rpm = v / (2π × 0,336) / 2,44 × 60`, e zero sem tecla. Pés por IK nele.

Gire a malha pelo **chão**, não pelo centro, senão o pneu escorrega de lado. A 12 km/h, deitada a 28°, o guidão chega a 26°: é geometria; a 18 são 12°, a 28 são 5°. Potência (520 e 950 W) é de jogo, acima da de gente comum.

**Fonte dos nomes:** documentação da Epic, `UChaosVehicleWheel` e `FSimpleWheelSim`. A conta por dentro é do que conheço do motor, sem o código aberto na frente.
