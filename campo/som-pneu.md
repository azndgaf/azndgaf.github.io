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
