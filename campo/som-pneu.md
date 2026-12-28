# Freada e derrapagem: o som precisa ser refeito (Victor, 27/12, 23:21: "precisa de muito trabalho")

Hoje `som_carro.js` é todo sintetizado: dois tons desafinados mais ruído. É por isso que soa falso. Pneu de verdade não é nota, é aderir e soltar centenas de vezes por segundo.

## Como tem de ser
1. **Gravação real como base**, em laço, separada por situação: (a) chiado leve de pneu no limite; (b) canto de pneu em curva; (c) freada travada no asfalto seco; (d) arrasto grave de pneu solto e fumaça; (e) pneu na água; (f) brita e areia fina. Vou procurar as gravações de licença livre e entregar cortadas em `campo/som/pneu/`. Enquanto não chegam, NÃO aumente o volume do que existe.
2. **Mistura pelo que a física diz**, por eixo: escorregamento longitudinal, ângulo de deriva, carga na roda e velocidade. Abaixo do pico do pneu (12% ou 8 graus): só chiado baixo. No pico: canto agudo. Passando do pico: cai de tom e engrossa. Travado: grave, rouco, quase sem nota.
3. **Tom pela velocidade de escorregamento**, não pela velocidade do carro: varia só de 0,85 a 1,2, com tremor irregular. Nunca varrer nota lisa, isso soa a sintetizador.
4. **Carga**: a roda de fora na curva canta mais alto; ao soltar o freio o som morre em 80 a 150 ms, nunca de uma vez.
5. **Cada carro com o seu**: pneu estreito (Uno) mais agudo; SUV mais grave.
6. **ABS**: não canta; é um rosnado cortado de 8 a 12 vezes por segundo, mais o tec-tec do pedal na cabine.
7. **Freio em si**: raspado baixo de pastilha crescendo com a pressão, guincho curto só nos últimos 5 km/h e em poucos carros, e o balanço da carroceria ao parar.
8. **Lugar**: eco dos prédios da Paulista, abafado de dentro do carro, e quem está na calçada ouve chegando e passando.

## Gravações (procuradas em 27/12, 23:35)
Já em `campo/som/pneu/`:
| arquivo | origem | licença |
|---|---|---|
| freada-longe.mp3 | "Distant car tire screetch", Sadiquecat, Freesound 737192 (via github SmartALB/dogfight-44) | CC0 |
| canto-curto.mp3 | "[SFX] car screech 2", waveplaySFX, Freesound (via github visionexmanager/vision-bright-access) | CC0 |
| derrapagem-kenney.ogg | Kenney, Starter Kit Racing | conferir o LICENSE do repositório antes de usar |

**O lote principal, baixar pelo seu processo de assets (como em paulista-assets.yml), todos CC0, de Joseph Sardin, BigSoundBank:**
- bigsoundbank.com/screeching-tires-1-s2368.html, -2-s2369, -3 (detail-2370) e -4-s2371: quatro freadas longas, 4 pneus. Base do travado e do pico.
- bigsoundbank.com/tire-squeal-s0500.html: 17 cantos de pneu em manobra. Base do canto leve de curva.
NÃO usar: tire_squeal do Stunt Rally e VDrift (licença não serve), batidas do Halleck (compartilha igual). O "Car tire squeal skid loop" do OpenGameArt é CC BY 3.0: serve, com crédito a Tom Haigh.
Corte: achar o miolo estável de cada um, laço de 1,5 a 3 s com emenda cruzada de 80 ms, mono, 44,1 kHz, volume igualado em -18 LUFS. Eu não ouço; o Victor aprova de ouvido.
