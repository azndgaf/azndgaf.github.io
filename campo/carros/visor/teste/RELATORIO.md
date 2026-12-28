# Batidas de teste

14 de 14 passaram. Gerado por `teste/batidas.mjs`, com a física do jogo (`jogo/veiculo.js`) por baixo. Nas fotos de "depois", muro e outro carro são escondidos quando tampam a vista.

## 01 · Poste a 30: passou
Esperado: frente cede de 30 a 50 cm, capô abre, radiador fura, motor vivo.

| Antes | Depois |
|---|---|
| ![](img/01-poste-30-antes.jpg) | ![](img/01-poste-30-depois.jpg) |

- Pancadas: poste 30 km/h 38 cm
- Caiu: emblema_f, calota_f_d. Pendurado ou aberto: capo, farol_d, grade, parachoque_f, placa_f
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: inteiros. Luzes quebradas: farol_d
- Saúde 0.22, motor 0.8, radiador 0, puxa 0°, pneus 1 / 1 / 1 / 1, suspensão 1 / 1 / 1 / 1

## 02 · Muro a 60: passou
Esperado: frente cede de 45 a 75 cm, faróis quebram, motor perde bastante.

| Antes | Depois |
|---|---|
| ![](img/02-muro-60-antes.jpg) | ![](img/02-muro-60-depois.jpg) |

- Pancadas: parede 60 km/h 62 cm
- Caiu: emblema_f, grade, placa_f, calota_f_d, calota_f_e. Pendurado ou aberto: capo, farol_d, farol_e, parachoque_f, paralama_d, paralama_e, retrovisor_d, retrovisor_e
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: inteiros. Luzes quebradas: farol_e, farol_d
- Saúde 0.22, motor 0.34, radiador 0, puxa 4.63°, pneus 0.8 / 0 / 1 / 1, suspensão 0.79 / 0.66 / 1 / 1

## 03 · Muro a 15: passou
Esperado: marca leve, nada cai, mecânica intacta.

| Antes | Depois |
|---|---|
| ![](img/03-muro-15-antes.jpg) | ![](img/03-muro-15-depois.jpg) |

- Pancadas: parede 15 km/h 8 cm
- Caiu: nada. Pendurado ou aberto: nada
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: inteiros. Luzes quebradas: nenhuma
- Saúde 1, motor 1, radiador 1, puxa 0°, pneus 1 / 1 / 1 / 1, suspensão 1 / 1 / 1 / 1

## 04 · Meia frente a 55: passou
Esperado: um lado cede mais que o outro.

| Antes | Depois |
|---|---|
| ![](img/04-descentrada-55-antes.jpg) | ![](img/04-descentrada-55-depois.jpg) |

- Pancadas: caixa 55 km/h 56 cm
- Caiu: emblema_f, farol_e, grade, parachoque_f, placa_f, calota_f_e. Pendurado ou aberto: capo, paralama_e, retrovisor_e
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: inteiros. Luzes quebradas: farol_e
- Saúde 0.22, motor 0.46, radiador 0, puxa -2.11°, pneus 0.84 / 1 / 1 / 1, suspensão 0.72 / 1 / 1 / 1

## 05 · Lateral no cruzamento: passou
Esperado: porta amassa, vidro estoura, motor intacto.

| Antes | Depois |
|---|---|
| ![](img/05-lateral-50-antes.jpg) | ![](img/05-lateral-50-depois.jpg) |

- Pancadas: carro 25 km/h 20 cm
- Caiu: retrovisor_d, calota_f_d, calota_t_d. Pendurado ou aberto: nada
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: vidro_l0_d estilhaçado, vidro_l1_d estilhaçado. Luzes quebradas: nenhuma
- Saúde 1, motor 1, radiador 1, puxa 0°, pneus 1 / 1 / 1 / 1, suspensão 1 / 1 / 1 / 1

## 06 · Esquina na roda: passou
Esperado: roda entorta e o carro puxa.

| Antes | Depois |
|---|---|
| ![](img/06-roda-dianteira-40-antes.jpg) | ![](img/06-roda-dianteira-40-depois.jpg) |

- Pancadas: carro 20 km/h 15 cm
- Caiu: retrovisor_d, calota_f_d. Pendurado ou aberto: nada
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: inteiros. Luzes quebradas: farol_d
- Saúde 1, motor 1, radiador 1, puxa 2.07°, pneus 1 / 0.84 / 1 / 1, suspensão 1 / 0.69 / 1 / 1

## 07 · Traseira a 45: passou
Esperado: lanternas quebram, para-choque solta, tampa emperra, motor intacto.

| Antes | Depois |
|---|---|
| ![](img/07-traseira-45-antes.jpg) | ![](img/07-traseira-45-depois.jpg) |

- Pancadas: carro 22 km/h 18 cm
- Caiu: calota_t_d, calota_t_e. Pendurado ou aberto: parachoque_t, placa_t
- Tampa do porta-malas: presa, emperrada 100%
- Vidros: vidro_t estilhaçado. Luzes quebradas: lanterna_e, lanterna_d
- Saúde 1, motor 1, radiador 1, puxa 0°, pneus 1 / 1 / 1 / 1, suspensão 1 / 1 / 1 / 1

## 08 · Poste de lado a 32: passou
Esperado: poste entra na lateral, motor intacto.

| Antes | Depois |
|---|---|
| ![](img/08-poste-lateral-32-antes.jpg) | ![](img/08-poste-lateral-32-depois.jpg) |

- Pancadas: poste 29 km/h 35 cm; poste 12 km/h 9 cm
- Caiu: retrovisor_d, calota_f_d. Pendurado ou aberto: nada
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: parabrisa trincado, vidro_l0_d estilhaçado, vidro_l1_d estilhaçado. Luzes quebradas: nenhuma
- Saúde 1, motor 1, radiador 1, puxa 0°, pneus 1 / 1 / 1 / 1, suspensão 1 / 1 / 1 / 1

## 09 · Capotamento: passou
Esperado: teto amassa, vidros estouram, termina parado.

| Antes | Depois |
|---|---|
| ![](img/09-capotamento-antes.jpg) | ![](img/09-capotamento-depois.jpg) |

- Pancadas: chao 17 km/h 20 cm; chao 10 km/h 7 cm; chao 25 km/h 19 cm; chao 32 km/h 34 cm; chao 18 km/h 16 cm; chao 28 km/h 28 cm
- Caiu: emblema_f, grade, retrovisor_d, retrovisor_e, calota_f_d, calota_f_e, calota_t_d. Pendurado ou aberto: capo, farol_d, farol_e, parachoque_f, parachoque_t, placa_f
- Tampa do porta-malas: presa, emperrada 72%
- Vidros: parabrisa estilhaçado, vidro_l0_e estilhaçado, vidro_l1_e estilhaçado, vidro_l2_d estilhaçado, vidro_l2_e estilhaçado, vidro_l3_d estilhaçado, vidro_l3_e estilhaçado, vidro_t estilhaçado. Luzes quebradas: lanterna_d, farol_e, farol_d
- Saúde 0.22, motor 0.68, radiador 0, puxa 3.63°, pneus 1 / 0 / 1 / 0.18, suspensão 0.89 / 0.55 / 1 / 0.53

## 10 · Atropelo a 45: passou
Esperado: marca rasa, carro segue andando.

| Antes | Depois |
|---|---|
| ![](img/10-atropelo-45-antes.jpg) | ![](img/10-atropelo-45-depois.jpg) |

- Pancadas: corpo 45 km/h 9 cm; corpo 13 km/h 7 cm
- Caiu: nada. Pendurado ou aberto: nada
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: inteiros. Luzes quebradas: farol_d
- Saúde 1, motor 1, radiador 1, puxa 0°, pneus 1 / 1 / 1 / 1, suspensão 1 / 1 / 1 / 1

## 11 · Raspada na guia: passou
Esperado: roda sofre, lataria não.

| Antes | Depois |
|---|---|
| ![](img/11-guia-38-antes.jpg) | ![](img/11-guia-38-depois.jpg) |

- Pancadas: nenhuma na lataria
- Caiu: calota_f_d. Pendurado ou aberto: nada
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: inteiros. Luzes quebradas: nenhuma
- Saúde 1, motor 1, radiador 1, puxa 2.53°, pneus 0.59 / 0 / 0.79 / 0.7, suspensão 0.86 / 0.64 / 0.81 / 0.84

## 12 · Raspada na mureta: passou
Esperado: tinta riscada no lado inteiro, quase sem amassado.

| Antes | Depois |
|---|---|
| ![](img/12-mureta-50-antes.jpg) | ![](img/12-mureta-50-depois.jpg) |

- Pancadas: caixa 11 km/h 6 cm
- Caiu: nada. Pendurado ou aberto: nada
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: inteiros. Luzes quebradas: nenhuma
- Saúde 1, motor 1, radiador 1, puxa 1.32°, pneus 1 / 0.85 / 1 / 1, suspensão 1 / 0.85 / 1 / 1

## 14 · Traseira a 75, mala cheia: passou
Esperado: o trinco estoura, a tampa abre e pelo menos um volume cai na rua.

| Antes | Depois |
|---|---|
| ![](img/14-mala-cheia-75-antes.jpg) | ![](img/14-mala-cheia-75-depois.jpg) |

- Pancadas: carro 37 km/h 37 cm
- Caiu: emblema_t, placa_t, calota_t_d, calota_t_e. Pendurado ou aberto: lanterna_d, lanterna_e, parachoque_t, tampa
- Tampa do porta-malas: aberta, emperrada 0%; caiu na rua: bolsa1, bolsa2, estojo
- Vidros: vidro_l3_d estilhaçado, vidro_l3_e estilhaçado, vidro_t estilhaçado. Luzes quebradas: lanterna_e, lanterna_d
- Saúde 1, motor 1, radiador 1, puxa 0°, pneus 1 / 1 / 0.75 / 0.81, suspensão 1 / 1 / 0.09 / 0.78

## 13 · Três seguidas: passou
Esperado: três batidas somam: frente e lado estragados ao mesmo tempo.

| Antes | Depois |
|---|---|
| ![](img/13-tres-seguidas-antes.jpg) | ![](img/13-tres-seguidas-depois.jpg) |

- Pancadas: poste 32 km/h 42 cm; carro 29 km/h 24 cm; carro 29 km/h 24 cm
- Caiu: emblema_f, grade, placa_f, retrovisor_e, calota_f_d, calota_f_e. Pendurado ou aberto: capo, farol_d, farol_e, parachoque_f
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: vidro_l0_e estilhaçado, vidro_l1_e estilhaçado, vidro_l2_e estilhaçado. Luzes quebradas: farol_e, farol_d
- Saúde 0.22, motor 0.62, radiador 0, puxa 0.21°, pneus 1 / 1 / 1 / 1, suspensão 0.9 / 0.91 / 1 / 1

## Permanência: passou
Depois de uma segunda batida, do outro lado, o máximo que um ponto da frente voltou foi 0.0 mm. Salvar e refazer o carro deu diferença máxima de 0.0 mm e a mesma lista de peças.
