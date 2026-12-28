# Batidas de teste: racha

![as 14 batidas](img/bateria-racha.jpg)

14 de 14 passaram. Gerado por `teste/batidas.mjs`, com a física do jogo (`jogo/veiculo.js`) por baixo. Nas fotos de "depois", muro e outro carro são escondidos quando tampam a vista.

## 01 · Poste a 30: passou
Esperado: frente cede de 30 a 50 cm, capô abre, radiador fura, motor vivo.


- Pancadas: poste 30 km/h 38 cm
- Caiu: emblema_f, calota_f_d. Pendurado ou aberto: capo, farol_d, grade, parachoque_f, placa_f
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: inteiros. Luzes quebradas: farol_d
- Saúde 0.22, motor 0.79, radiador 0, puxa 0°, pneus 1 / 1 / 1 / 1, suspensão 1 / 1 / 1 / 1

## 02 · Muro a 60: passou
Esperado: frente cede de 45 a 75 cm, faróis quebram, motor perde bastante.


- Pancadas: parede 60 km/h 62 cm
- Caiu: emblema_f, grade, placa_f, calota_f_d, calota_f_e. Pendurado ou aberto: capo, farol_d, farol_e, parachoque_f, paralama_d, paralama_e, retrovisor_d, retrovisor_e
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: inteiros. Luzes quebradas: farol_e, farol_d
- Saúde 0.22, motor 0.32, radiador 0, puxa 4.85°, pneus 0.8 / 0 / 1 / 1, suspensão 0.76 / 0.65 / 1 / 1

## 03 · Muro a 15: passou
Esperado: marca leve, nada cai, mecânica intacta.


- Pancadas: parede 15 km/h 8 cm
- Caiu: nada. Pendurado ou aberto: nada
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: inteiros. Luzes quebradas: nenhuma
- Saúde 1, motor 1, radiador 1, puxa 0°, pneus 1 / 1 / 1 / 1, suspensão 1 / 1 / 1 / 1

## 04 · Meia frente a 55: passou
Esperado: um lado cede mais que o outro.


- Pancadas: caixa 55 km/h 56 cm
- Caiu: emblema_f, farol_e, grade, parachoque_f, placa_f, calota_f_e. Pendurado ou aberto: capo, paralama_e, retrovisor_e
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: inteiros. Luzes quebradas: farol_e
- Saúde 0.22, motor 0.48, radiador 0, puxa -2.22°, pneus 0.84 / 1 / 1 / 1, suspensão 0.71 / 1 / 1 / 1

## 05 · Lateral no cruzamento: passou
Esperado: porta amassa, vidro estoura, motor intacto.


- Pancadas: carro 25 km/h 20 cm
- Caiu: retrovisor_d, calota_f_d. Pendurado ou aberto: nada
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: vidro_l0_d estilhaçado, vidro_l1_d estilhaçado, vidro_l2_d estilhaçado. Luzes quebradas: nenhuma
- Saúde 1, motor 1, radiador 1, puxa 0°, pneus 1 / 1 / 1 / 1, suspensão 1 / 1 / 1 / 1

## 06 · Esquina na roda: passou
Esperado: roda entorta e o carro puxa.


- Pancadas: carro 20 km/h 15 cm
- Caiu: calota_f_d. Pendurado ou aberto: retrovisor_d
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: inteiros. Luzes quebradas: farol_d
- Saúde 1, motor 1, radiador 1, puxa 1.97°, pneus 1 / 0.85 / 1 / 1, suspensão 1 / 0.71 / 1 / 1

## 07 · Traseira a 45: passou
Esperado: lanternas quebram, para-choque solta, tampa emperra, motor intacto.


- Pancadas: carro 22 km/h 18 cm
- Caiu: calota_t_d, calota_t_e. Pendurado ou aberto: parachoque_t, placa_t
- Tampa do porta-malas: presa, emperrada 100%
- Vidros: inteiros. Luzes quebradas: lanterna_e, lanterna_d
- Saúde 1, motor 1, radiador 1, puxa 0°, pneus 1 / 1 / 1 / 1, suspensão 1 / 1 / 1 / 0.97

## 08 · Poste de lado a 32: passou
Esperado: poste entra na lateral, motor intacto.


- Pancadas: poste 29 km/h 35 cm; poste 10 km/h 0 cm
- Caiu: retrovisor_d, calota_f_d. Pendurado ou aberto: nada
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: parabrisa trincado, vidro_l0_d estilhaçado, vidro_l1_d estilhaçado. Luzes quebradas: nenhuma
- Saúde 1, motor 1, radiador 1, puxa 0°, pneus 1 / 1 / 1 / 1, suspensão 1 / 1 / 1 / 1

## 09 · Capotamento: passou
Esperado: teto amassa, vidros estouram, termina parado.


- Pancadas: chao 16 km/h 20 cm; chao 22 km/h 21 cm; chao 19 km/h 17 cm; chao 21 km/h 19 cm; chao 25 km/h 18 cm; chao 16 km/h 11 cm; chao 19 km/h 10 cm; chao 10 km/h 0 cm; chao 12 km/h 3 cm; chao 16 km/h 0 cm; chao 14 km/h 11 cm
- Caiu: retrovisor_d, retrovisor_e, calota_f_d, calota_f_e, calota_t_d, calota_t_e. Pendurado ou aberto: parachoque_f
- Tampa do porta-malas: presa, emperrada 54%
- Vidros: parabrisa trincado, vidro_l0_d estilhaçado, vidro_l1_d estilhaçado, vidro_l1_e estilhaçado, vidro_l2_d estilhaçado, vidro_l2_e estilhaçado, vidro_l3_d estilhaçado, vidro_t estilhaçado. Luzes quebradas: farol_e, farol_d, lanterna_d
- Saúde 0.96, motor 1, radiador 0.96, puxa 0.9°, pneus 0 / 0.4 / 0.62 / 1, suspensão 0.53 / 0.13 / 0.78 / 0.92

## 10 · Atropelo a 45: passou
Esperado: marca rasa, carro segue andando.


- Pancadas: corpo 45 km/h 9 cm; corpo 16 km/h 9 cm
- Caiu: nada. Pendurado ou aberto: nada
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: parabrisa trincado. Luzes quebradas: farol_d
- Saúde 1, motor 1, radiador 1, puxa 0°, pneus 1 / 1 / 1 / 1, suspensão 1 / 1 / 1 / 1

## 11 · Raspada na guia: passou
Esperado: roda sofre, lataria não.


- Pancadas: nenhuma na lataria
- Caiu: calota_f_d, calota_t_d. Pendurado ou aberto: nada
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: inteiros. Luzes quebradas: nenhuma
- Saúde 1, motor 1, radiador 1, puxa 1.16°, pneus 1 / 0.78 / 1 / 0.7, suspensão 0.87 / 0.74 / 0.81 / 0.71

## 12 · Raspada na mureta: passou
Esperado: tinta riscada no lado inteiro, quase sem amassado.


- Pancadas: caixa 11 km/h 6 cm
- Caiu: calota_f_d. Pendurado ou aberto: nada
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: inteiros. Luzes quebradas: nenhuma
- Saúde 1, motor 1, radiador 1, puxa 6.19°, pneus 1 / 0 / 1 / 1, suspensão 1 / 0.26 / 1 / 1

## 14 · Traseira a 75, mala cheia: passou
Esperado: o trinco estoura, a tampa abre e pelo menos um volume cai na rua.


- Pancadas: carro 37 km/h 37 cm
- Caiu: emblema_t, placa_t, calota_t_d, calota_t_e. Pendurado ou aberto: lanterna_d, lanterna_e, parachoque_t, tampa
- Tampa do porta-malas: aberta, emperrada 0%; caiu na rua: estojo
- Vidros: vidro_l3_d estilhaçado, vidro_l3_e estilhaçado, vidro_t estilhaçado. Luzes quebradas: lanterna_e, lanterna_d
- Saúde 1, motor 1, radiador 1, puxa 0°, pneus 1 / 1 / 0.75 / 0.81, suspensão 1 / 1 / 0.1 / 0.8

## 13 · Três seguidas: passou
Esperado: três batidas somam: frente e lado estragados ao mesmo tempo.


- Pancadas: poste 32 km/h 42 cm; carro 29 km/h 24 cm; carro 29 km/h 24 cm
- Caiu: emblema_f, grade, placa_f, retrovisor_e, calota_f_d, calota_f_e. Pendurado ou aberto: capo, farol_d, farol_e, parachoque_f
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: parabrisa trincado, vidro_l0_e estilhaçado, vidro_l1_e estilhaçado, vidro_l2_e estilhaçado. Luzes quebradas: farol_e, farol_d
- Saúde 0.22, motor 0.64, radiador 0, puxa 0.17°, pneus 1 / 1 / 1 / 1, suspensão 0.9 / 0.92 / 1 / 1

## Permanência: passou
Depois de uma segunda batida, do outro lado, o máximo que um ponto da frente voltou foi 0.0 mm. Salvar e refazer o carro deu diferença máxima de 0.0 mm e a mesma lista de peças.
