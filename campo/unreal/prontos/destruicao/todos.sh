cd /tmp/feixe
./feixe carro.bin c_frente_15.bin 0 -4.2 parede -2.10 0 0 .13 2.2e-5 2>&1 | tail -1 | sed "s/^/frente_15: /" &
./feixe carro.bin c_frente_30.bin 0 -8.3 parede -2.10 0 0 .13 2.2e-5 2>&1 | tail -1 | sed "s/^/frente_30: /" &
wait
./feixe carro.bin c_frente_56.bin 0 -15.6 parede -2.10 0 0 .13 2.2e-5 2>&1 | tail -1 | sed "s/^/frente_56: /" &
./feixe carro.bin c_quina_e_25.bin 0 -6.9 parede -2.10 0.15 1 .14 2.2e-5 2>&1 | tail -1 | sed "s/^/quina_e_25: /" &
wait
./feixe carro.bin c_quina_e_45.bin 0 -12.5 parede -2.10 0.15 1 .14 2.2e-5 2>&1 | tail -1 | sed "s/^/quina_e_45: /" &
./feixe carro.bin c_poste_e_45.bin 0 -12.5 poste 0.5 -2.26 .14 .14 2.2e-5 2>&1 | tail -1 | sed "s/^/poste_e_45: /" &
wait
./feixe carro.bin c_tras_e_40.bin 0 0 tras 1.86 11.1 0.6 .14 2.2e-5 2>&1 | tail -1 | sed "s/^/tras_e_40: /" &
./feixe carro.bin c_porta_e_30.bin 0 0 lado 0.9 -8.3 0.05 .14 2.2e-5 2>&1 | tail -1 | sed "s/^/porta_e_30: /" &
wait
./feixe carro.bin c_porta_e_50.bin 0 0 lado 0.9 -13.9 0.05 .14 2.2e-5 2>&1 | tail -1 | sed "s/^/porta_e_50: /" &
./feixe carro.bin c_paralama_e_40.bin 0 0 lado 0.9 -11.1 -1.30 .14 2.2e-5 2>&1 | tail -1 | sed "s/^/paralama_e_40: /" &
wait
./feixe carro.bin c_roda_tras_e_40.bin 0 0 lado 0.9 -11.1 1.25 .14 2.2e-5 2>&1 | tail -1 | sed "s/^/roda_tras_e_40: /" &
./feixe carro.bin c_quina_d_25.bin 0 -6.9 parede -2.10 -0.15 -1 .14 2.2e-5 2>&1 | tail -1 | sed "s/^/quina_d_25: /" &
wait
./feixe carro.bin c_quina_d_45.bin 0 -12.5 parede -2.10 -0.15 -1 .14 2.2e-5 2>&1 | tail -1 | sed "s/^/quina_d_45: /" &
./feixe carro.bin c_poste_d_45.bin 0 -12.5 poste -0.5 -2.26 .14 .14 2.2e-5 2>&1 | tail -1 | sed "s/^/poste_d_45: /" &
wait
./feixe carro.bin c_tras_d_40.bin 0 0 tras 1.86 11.1 -0.6 .14 2.2e-5 2>&1 | tail -1 | sed "s/^/tras_d_40: /" &
./feixe carro.bin c_porta_d_30.bin 0 0 lado -0.9 8.3 0.05 .14 2.2e-5 2>&1 | tail -1 | sed "s/^/porta_d_30: /" &
wait
./feixe carro.bin c_porta_d_50.bin 0 0 lado -0.9 13.9 0.05 .14 2.2e-5 2>&1 | tail -1 | sed "s/^/porta_d_50: /" &
./feixe carro.bin c_paralama_d_40.bin 0 0 lado -0.9 11.1 -1.30 .14 2.2e-5 2>&1 | tail -1 | sed "s/^/paralama_d_40: /" &
wait
./feixe carro.bin c_roda_tras_d_40.bin 0 0 lado -0.9 11.1 1.25 .14 2.2e-5 2>&1 | tail -1 | sed "s/^/roda_tras_d_40: /" &
./feixe carro.bin c_poste_25.bin 0 -6.9 poste 0.0 -2.28 .14 .13 2.2e-5 2>&1 | tail -1 | sed "s/^/poste_25: /" &
wait
./feixe carro.bin c_poste_45.bin 0 -12.5 poste 0.0 -2.28 .14 .13 2.2e-5 2>&1 | tail -1 | sed "s/^/poste_45: /" &
./feixe carro.bin c_poste_65.bin 0 -18 poste 0.0 -2.28 .14 .13 2.2e-5 2>&1 | tail -1 | sed "s/^/poste_65: /" &
wait
./feixe carro.bin c_tras_25.bin 0 0 tras 1.86 6.9 0 .14 2.2e-5 2>&1 | tail -1 | sed "s/^/tras_25: /" &
./feixe carro.bin c_tras_50.bin 0 0 tras 1.86 13.9 0 .14 2.2e-5 2>&1 | tail -1 | sed "s/^/tras_50: /" &
wait
./feixe carro.bin c_capotou.bin 0 0 teto 1.60 5.5 0.10 .16 2.2e-5 2>&1 | tail -1 | sed "s/^/capotou: /" &
wait
