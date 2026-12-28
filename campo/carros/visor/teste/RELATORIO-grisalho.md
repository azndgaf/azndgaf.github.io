# Batidas de teste: grisalho

14 de 14 passaram. Gerado por `teste/batidas.mjs`, com a física do jogo (`jogo/veiculo.js`) por baixo. Nas fotos de "depois", muro e outro carro são escondidos quando tampam a vista.

## 01 · Poste a 30: passou
Esperado: frente cede de 30 a 50 cm, capô abre, radiador fura, motor vivo.

| Antes | Depois |
|---|---|
| ![](img/grisalho/01-poste-30-antes.jpg) | ![](img/grisalho/01-poste-30-depois.jpg) |

- Pancadas: poste 30 km/h 38 cm
- Caiu: emblema_f. Pendurado ou aberto: capo, farol_d, grade, placa_f
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: inteiros. Luzes quebradas: farol_d
- Saúde 0.56, motor 1, radiador 0.37, puxa 0°, pneus 1 / 1 / 1 / 1, suspensão 1 / 1 / 1 / 1

## 02 · Muro a 60: passou
Esperado: frente cede de 45 a 75 cm, faróis quebram, motor perde bastante (carro de frente nova: radiador acaba e o motor perde um pouco).

| Antes | Depois |
|---|---|
| ![](img/grisalho/02-muro-60-antes.jpg) | ![](img/grisalho/02-muro-60-depois.jpg) |

- Pancadas: parede 60 km/h 62 cm
- Caiu: emblema_f, grade, placa_f. Pendurado ou aberto: capo, farol_d, farol_e, parachoque_f, paralama_d, paralama_e, retrovisor_e
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: inteiros. Luzes quebradas: farol_e, farol_d
- Saúde 0.32, motor 0.8, radiador 0.03, puxa 1.39°, pneus 1 / 0.63 / 1 / 1, suspensão 0.85 / 0.79 / 1 / 1

## 03 · Muro a 15: passou
Esperado: marca leve, nada cai, mecânica intacta.

| Antes | Depois |
|---|---|
| ![](img/grisalho/03-muro-15-antes.jpg) | ![](img/grisalho/03-muro-15-depois.jpg) |

- Pancadas: parede 15 km/h 8 cm
- Caiu: nada. Pendurado ou aberto: nada
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: inteiros. Luzes quebradas: nenhuma
- Saúde 1, motor 1, radiador 1, puxa 0°, pneus 1 / 1 / 1 / 1, suspensão 1 / 1 / 1 / 1

## 04 · Meia frente a 55: passou
Esperado: um lado cede mais que o outro.

| Antes | Depois |
|---|---|
| ![](img/grisalho/04-descentrada-55-antes.jpg) | ![](img/grisalho/04-descentrada-55-depois.jpg) |

- Pancadas: caixa 55 km/h 56 cm
- Caiu: emblema_f, farol_e, grade, parachoque_f, placa_f. Pendurado ou aberto: capo, paralama_e
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: inteiros. Luzes quebradas: farol_e
- Saúde 0.39, motor 1, radiador 0.13, puxa -0.41°, pneus 1 / 1 / 1 / 1, suspensão 0.89 / 1 / 1 / 1

## 05 · Lateral no cruzamento: passou
Esperado: porta amassa, vidro estoura, motor intacto.

| Antes | Depois |
|---|---|
| ![](img/grisalho/05-lateral-50-antes.jpg) | ![](img/grisalho/05-lateral-50-depois.jpg) |

- Pancadas: carro 25 km/h 20 cm
- Caiu: retrovisor_d. Pendurado ou aberto: nada
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: vidro_l1_d estilhaçado. Luzes quebradas: nenhuma
- Saúde 1, motor 1, radiador 1, puxa 0°, pneus 1 / 1 / 1 / 1, suspensão 1 / 1 / 1 / 1

## 06 · Esquina na roda: passou
Esperado: roda entorta e o carro puxa.

| Antes | Depois |
|---|---|
| ![](img/grisalho/06-roda-dianteira-40-antes.jpg) | ![](img/grisalho/06-roda-dianteira-40-depois.jpg) |

- Pancadas: carro 20 km/h 15 cm
- Caiu: retrovisor_d. Pendurado ou aberto: nada
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: inteiros. Luzes quebradas: farol_d
- Saúde 1, motor 1, radiador 1, puxa 0.83°, pneus 1 / 1 / 1 / 1, suspensão 1 / 0.87 / 1 / 1

## 07 · Traseira a 45: passou
Esperado: lanternas quebram, para-choque solta, tampa emperra, motor intacto.

| Antes | Depois |
|---|---|
| ![](img/grisalho/07-traseira-45-antes.jpg) | ![](img/grisalho/07-traseira-45-depois.jpg) |

- Pancadas: carro 22 km/h 18 cm
- Caiu: nada. Pendurado ou aberto: parachoque_t, placa_t
- Tampa do porta-malas: presa, emperrada 100%
- Vidros: inteiros. Luzes quebradas: lanterna_e, lanterna_d
- Saúde 1, motor 1, radiador 1, puxa 0°, pneus 1 / 1 / 1 / 1, suspensão 1 / 1 / 1 / 1

## 08 · Poste de lado a 32: passou
Esperado: poste entra na lateral, motor intacto.

| Antes | Depois |
|---|---|
| ![](img/grisalho/08-poste-lateral-32-antes.jpg) | ![](img/grisalho/08-poste-lateral-32-depois.jpg) |

- Pancadas: poste 29 km/h 35 cm
- Caiu: retrovisor_d. Pendurado ou aberto: nada
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: parabrisa trincado, vidro_l0_d estilhaçado. Luzes quebradas: nenhuma
- Saúde 1, motor 1, radiador 1, puxa 0°, pneus 1 / 1 / 1 / 1, suspensão 1 / 1 / 1 / 1

## 09 · Capotamento: passou
Esperado: teto amassa, vidros estouram, termina parado.

| Antes | Depois |
|---|---|
| ![](img/grisalho/09-capotamento-antes.jpg) | ![](img/grisalho/09-capotamento-depois.jpg) |

- Pancadas: chao 13 km/h 11 cm; chao 23 km/h 19 cm; chao 10 km/h 0 cm; chao 23 km/h 14 cm; chao 32 km/h 4 cm; chao 15 km/h 13 cm; chao 10 km/h 0 cm
- Caiu: retrovisor_d, retrovisor_e. Pendurado ou aberto: parachoque_f
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: parabrisa trincado, vidro_l0_d estilhaçado, vidro_l0_e estilhaçado, vidro_l1_d estilhaçado, vidro_l1_e estilhaçado, vidro_l2_e estilhaçado, vidro_t estilhaçado. Luzes quebradas: lanterna_e, farol_e
- Saúde 0.98, motor 1, radiador 0.98, puxa -0.78°, pneus 1 / 1 / 1 / 1, suspensão 0.9 / 1 / 1 / 1

## 10 · Atropelo a 45: passou
Esperado: marca rasa, carro segue andando.

| Antes | Depois |
|---|---|
| ![](img/grisalho/10-atropelo-45-antes.jpg) | ![](img/grisalho/10-atropelo-45-depois.jpg) |

- Pancadas: corpo 45 km/h 9 cm
- Caiu: nada. Pendurado ou aberto: nada
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: inteiros. Luzes quebradas: farol_d
- Saúde 1, motor 1, radiador 1, puxa 0°, pneus 1 / 1 / 1 / 1, suspensão 1 / 1 / 1 / 1

## 11 · Raspada na guia: passou
Esperado: roda sofre, lataria não.

| Antes | Depois |
|---|---|
| ![](img/grisalho/11-guia-38-antes.jpg) | ![](img/grisalho/11-guia-38-depois.jpg) |

- Pancadas: nenhuma na lataria
- Caiu: nada. Pendurado ou aberto: nada
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: inteiros. Luzes quebradas: nenhuma
- Saúde 1, motor 1, radiador 1, puxa 1.7°, pneus 1 / 0.64 / 1 / 1, suspensão 1 / 0.73 / 0.84 / 0.83

## 12 · Raspada na mureta: passou
Esperado: tinta riscada no lado inteiro, quase sem amassado.

| Antes | Depois |
|---|---|
| ![](img/grisalho/12-mureta-50-antes.jpg) | ![](img/grisalho/12-mureta-50-depois.jpg) |

- Pancadas: caixa 10 km/h 5 cm
- Caiu: nada. Pendurado ou aberto: nada
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: inteiros. Luzes quebradas: nenhuma
- Saúde 1, motor 1, radiador 1, puxa 0°, pneus 1 / 1 / 1 / 1, suspensão 1 / 1 / 1 / 1

## 14 · Traseira a 75, mala cheia: passou
Esperado: o trinco estoura, a tampa abre e pelo menos um volume cai na rua.

| Antes | Depois |
|---|---|
| ![](img/grisalho/14-mala-cheia-75-antes.jpg) | ![](img/grisalho/14-mala-cheia-75-depois.jpg) |

- Pancadas: carro 37 km/h 37 cm
- Caiu: emblema_t, placa_t. Pendurado ou aberto: lanterna_d, lanterna_e, parachoque_t, tampa
- Tampa do porta-malas: aberta, emperrada 0%; caiu na rua: bolsa1, bolsa2, estojo
- Vidros: vidro_t estilhaçado. Luzes quebradas: lanterna_e, lanterna_d
- Saúde 1, motor 1, radiador 1, puxa 0°, pneus 1 / 1 / 1 / 1, suspensão 1 / 1 / 1 / 1

## 13 · Três seguidas: passou
Esperado: três batidas somam: frente e lado estragados ao mesmo tempo.

| Antes | Depois |
|---|---|
| ![](img/grisalho/13-tres-seguidas-antes.jpg) | ![](img/grisalho/13-tres-seguidas-depois.jpg) |

- Pancadas: poste 32 km/h 42 cm; carro 29 km/h 24 cm; carro 29 km/h 24 cm
- Caiu: emblema_f, grade, placa_f, retrovisor_e. Pendurado ou aberto: capo, farol_d, farol_e, parachoque_f, paralama_e, retrovisor_d
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: vidro_l0_e estilhaçado, vidro_l1_e estilhaçado. Luzes quebradas: farol_e, farol_d
- Saúde 0.39, motor 0.61, radiador 0.13, puxa 0.3°, pneus 1 / 1 / 1 / 1, suspensão 0.97 / 0.8 / 1 / 1

## Permanência: passou
Depois de uma segunda batida, do outro lado, o máximo que um ponto da frente voltou foi 0.2 mm. Salvar e refazer o carro deu diferença máxima de 1.2 mm e a mesma lista de peças.
