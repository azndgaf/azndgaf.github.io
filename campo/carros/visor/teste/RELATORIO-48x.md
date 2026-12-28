# Batidas de teste: 48x

![as 14 batidas](img/bateria-48x.jpg)

14 de 14 passaram. Gerado por `teste/batidas.mjs`, com a física do jogo (`jogo/veiculo.js`) por baixo. Nas fotos de "depois", muro e outro carro são escondidos quando tampam a vista.

## 01 · Poste a 30: passou
Esperado: frente cede de 30 a 50 cm, capô abre, radiador fura, motor vivo.


- Pancadas: poste 30 km/h 38 cm
- Caiu: emblema_f. Pendurado ou aberto: capo, farol_d, grade, placa_f
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: inteiros. Luzes quebradas: farol_d
- Saúde 0.22, motor 0.75, radiador 0, puxa 0°, pneus 1 / 1 / 1 / 1, suspensão 1 / 1 / 1 / 1

## 02 · Muro a 60: passou
Esperado: frente cede de 45 a 75 cm, faróis quebram, motor perde bastante.


- Pancadas: parede 60 km/h 62 cm
- Caiu: emblema_f, grade, placa_f. Pendurado ou aberto: capo, farol_d, farol_e, parachoque_f, paralama_d, paralama_e
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: inteiros. Luzes quebradas: farol_e, farol_d
- Saúde 0.22, motor 0.29, radiador 0, puxa 5.49°, pneus 0.8 / 0 / 1 / 1, suspensão 0.79 / 0.61 / 1 / 1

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
- Caiu: emblema_f, farol_e, grade, parachoque_f, placa_f. Pendurado ou aberto: capo, paralama_e
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: inteiros. Luzes quebradas: farol_e
- Saúde 0.22, motor 0.42, radiador 0, puxa -2.62°, pneus 0.84 / 1 / 1 / 1, suspensão 0.68 / 1 / 1 / 1

## 05 · Lateral no cruzamento: passou
Esperado: porta amassa, vidro estoura, motor intacto.


- Pancadas: carro 25 km/h 20 cm
- Caiu: retrovisor_d. Pendurado ou aberto: nada
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: vidro_l0_d estilhaçado, vidro_l1_d estilhaçado. Luzes quebradas: nenhuma
- Saúde 1, motor 1, radiador 1, puxa 0°, pneus 1 / 1 / 1 / 1, suspensão 1 / 1 / 1 / 1

## 06 · Esquina na roda: passou
Esperado: roda entorta e o carro puxa.


- Pancadas: carro 20 km/h 15 cm
- Caiu: nada. Pendurado ou aberto: retrovisor_d
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: inteiros. Luzes quebradas: farol_d
- Saúde 1, motor 1, radiador 1, puxa 1.9°, pneus 1 / 0.84 / 1 / 1, suspensão 1 / 0.73 / 1 / 1

## 07 · Traseira a 45: passou
Esperado: lanternas quebram, para-choque solta, tampa emperra, motor intacto.


- Pancadas: carro 22 km/h 18 cm
- Caiu: nada. Pendurado ou aberto: parachoque_t, placa_t
- Tampa do porta-malas: presa, emperrada 100%
- Vidros: inteiros. Luzes quebradas: lanterna_e, lanterna_d
- Saúde 1, motor 1, radiador 1, puxa 0°, pneus 1 / 1 / 1 / 1, suspensão 1 / 1 / 1 / 1

## 08 · Poste de lado a 32: passou
Esperado: poste entra na lateral, motor intacto.


- Pancadas: poste 29 km/h 35 cm
- Caiu: retrovisor_d. Pendurado ou aberto: nada
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: parabrisa trincado, vidro_l0_d estilhaçado. Luzes quebradas: nenhuma
- Saúde 1, motor 1, radiador 1, puxa 0°, pneus 1 / 1 / 1 / 1, suspensão 1 / 1 / 1 / 1

## 09 · Capotamento: passou
Esperado: teto amassa, vidros estouram, termina parado.


- Pancadas: chao 15 km/h 13 cm; chao 21 km/h 19 cm; chao 28 km/h 0 cm; chao 18 km/h 15 cm
- Caiu: retrovisor_d, retrovisor_e. Pendurado ou aberto: nada
- Tampa do porta-malas: presa, emperrada 43%
- Vidros: parabrisa trincado, vidro_l0_d estilhaçado, vidro_l0_e estilhaçado, vidro_l1_d estilhaçado, vidro_l1_e estilhaçado, vidro_t estilhaçado. Luzes quebradas: nenhuma
- Saúde 0.99, motor 1, radiador 1, puxa -1.02°, pneus 0.33 / 1 / 1 / 1, suspensão 0.79 / 1 / 1 / 1

## 10 · Atropelo a 45: passou
Esperado: marca rasa, carro segue andando.


- Pancadas: corpo 45 km/h 9 cm; corpo 9 km/h 5 cm
- Caiu: nada. Pendurado ou aberto: nada
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: inteiros. Luzes quebradas: farol_d
- Saúde 1, motor 1, radiador 1, puxa 0°, pneus 1 / 1 / 1 / 1, suspensão 1 / 1 / 1 / 1

## 11 · Raspada na guia: passou
Esperado: roda sofre, lataria não.


- Pancadas: nenhuma na lataria
- Caiu: nada. Pendurado ou aberto: nada
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: inteiros. Luzes quebradas: nenhuma
- Saúde 1, motor 1, radiador 1, puxa 0.63°, pneus 1 / 0.73 / 0.79 / 0.67, suspensão 0.8 / 0.86 / 0.79 / 0.74

## 12 · Raspada na mureta: passou
Esperado: tinta riscada no lado inteiro, quase sem amassado.


- Pancadas: caixa 10 km/h 5 cm
- Caiu: nada. Pendurado ou aberto: nada
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: inteiros. Luzes quebradas: nenhuma
- Saúde 1, motor 1, radiador 1, puxa 0.18°, pneus 1 / 1 / 1 / 1, suspensão 1 / 1 / 1 / 1

## 14 · Traseira a 75, mala cheia: passou
Esperado: o trinco estoura, a tampa abre e pelo menos um volume cai na rua.


- Pancadas: carro 37 km/h 37 cm
- Caiu: emblema_t, placa_t. Pendurado ou aberto: lanterna_d, lanterna_e, parachoque_t, tampa
- Tampa do porta-malas: aberta, emperrada 0%; caiu na rua: bolsa1, bolsa2, estojo
- Vidros: inteiros. Luzes quebradas: lanterna_e, lanterna_d
- Saúde 1, motor 1, radiador 1, puxa 0°, pneus 1 / 1 / 1 / 1, suspensão 1 / 1 / 1 / 1

## 13 · Três seguidas: passou
Esperado: três batidas somam: frente e lado estragados ao mesmo tempo.


- Pancadas: poste 32 km/h 42 cm; carro 29 km/h 24 cm; carro 29 km/h 25 cm
- Caiu: emblema_f, grade, placa_f, retrovisor_e. Pendurado ou aberto: capo, farol_d, farol_e, parachoque_f
- Tampa do porta-malas: presa, emperrada 0%
- Vidros: parabrisa trincado, vidro_l0_e estilhaçado, vidro_l1_e estilhaçado. Luzes quebradas: farol_e, farol_d
- Saúde 0.22, motor 0.35, radiador 0, puxa 0.52°, pneus 1 / 0.89 / 1 / 1, suspensão 0.9 / 0.78 / 1 / 1

## Permanência: passou
Depois de uma segunda batida, do outro lado, o máximo que um ponto da frente voltou foi 0.0 mm. Salvar e refazer o carro deu diferença máxima de 0.0 mm e a mesma lista de peças.
