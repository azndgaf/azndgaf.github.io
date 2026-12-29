# Mãos e corpo 2: chão, peso, pistola, trombada
**Leia primeiro `../maos/LEIA.md`**: eixos, peito, pegas e ordem de ligar são os mesmos. Aqui só o que é novo. **Feito e provado fora da Unreal**, num boneco nosso. Tudo escrito ou simulado por nós, sem captura de ninguém.
- `maos-corpo-2.json`: 24 movimentos. `maos-corpo-espelhado.json`: 42, os da `maos` e estes, com a esquerda no lugar da direita (a Magrela fica de fora).
- Fotos: `prova-pegar`, `prova-andar`, `prova-pistola`, `prova-trombada`, `prova-espelhado`, tiradas lendo o JSON; `prova-de-perto` e `prova-trombada-ate-o-chao`, tiradas da fonte.

## Pegar do chão: `pegar_do_chao_` garrafa_600, saco, caixote_banca, botijao
- O objeto precisa estar em `no_chao` (`p` é o centro da pega). Se estiver noutro lugar, ande até lá: não estique o braço.
- Antes de `sai_do_chao` (segundos) o objeto **não se mexe**. Depois ele segue `objeto_*`, no peito. `mao_chega` e `dedos_fecham` servem para o som.
- Interrompeu antes de `sai_do_chao`: volte de trás para a frente. Depois: solte com física.

## Andar: `andar_` sem_nada, com_saco, com_caixote_banca, com_botijao
| | m/s | m por volta |
|---|---|---|
| nada | 1,32 | 1,373 |
| saco, 4 kg | 1,18 | 1,263 |
| caixote, 12 kg | 0,98 | 1,019 |
| botijão, 28 kg | 0,50 | 0,550 |

Avance a volta por **metros andados ÷ metros por volta**, não pelo relógio: é isso que prende o pé no chão. 0 = calcanhar direito toca. O ator anda; o pé, no ator, vai para trás. **O saco pendura por física**: use daqui só a mão.

## Pistola: `pistola_` (duas mãos) e `pistola_uma_`: baixa, sobe, mira, tiro
- Pega nova: `pegas.pistola`. `indicador` diz qual dobra usar: `dobra_dedo_fora` (reto, por fora da guarda) ou `dobra_no_gatilho`. Troque em 0,08 s quando o jogador for atirar. A arma longa de `maos` ganhou as duas também.
- A mira aponta para a frente, na altura do olho direito; para cima e para baixo, gire o peito e a arma vai junto. A pistola é uma caixa nossa: refaça a pega na de verdade.

## Trombada: `trombada_15_` e `trombada_40_`, `de_lado` e `de_frente`
Simulação de um corpo de 75 kg contra a frente **medida** do Tor Quintal (1.040 kg). O susto e o braço na frente são escritos à mão.
1. `susto_lado` ou `susto_frente` começa 0,46 s antes do toque. Sem tempo de ver o carro, pule direto para `carro_encosta_em`.
2. Do toque até `solta_em`, siga a curva, com o carro em `para_choque_no_toque` + `anda` na direção `vai_para`. Aqui o corpo passa de 90°: para quadril, cabeça e pés use **`_frente` e `_cima`**, não os ângulos.
3. Em `solta_em` ligue o corpo solto e dê a cada osso `velocidades_ao_soltar` (`v` m/s, `w` rad/s, nos eixos do ator, já com a velocidade toda; `v = w × r` pela fórmula comum, como na Unreal). São 0,10 s a 40 e 0,45 s a 15.
4. No arquivo espelhado, y de `v` já está trocado, e x e z de `w` também.
- **Confira:** a 40, a cabeça chega ao vidro 0,13 a 0,15 s depois do toque e o corpo para a 11 m; a 15, a cabeça não bate e ele para a 2 m. Em outra velocidade, use a mais próxima e multiplique `v` e `w`.
- Do outro lado, use a espelhada. De costas não há. **Só adulto.**

## O que ainda não está perfeito, com número
- **Batida, até soltar:** o antebraço afunda 41 mm no capô a 15 de lado; a canela, 50 mm no para-choque a 40 de frente, por um instante. Os outros dois casos, até 21 mm. Pé 6 mm curto, sola até 13 mm no chão.
- **Encosto:** mão no caixote e na alça do saco, 6 mm ao chegar; antebraço no caixote, 5 mm.
- **Pulso:** 73° na garrafa do chão, 71° no saco, 69° ao subir a pistola. É perto do limite.
- **Andar sem nada:** a perna fica 5 mm curta no toque do calcanhar.
- **Ela**, escalada: ao pegar o caixote faltam 23 mm na mão (deite mais o tronco); no resto, até 8 mm. Não conferi o contato de cada dedo dela.
- **Não feito:** recarregar, guardar no coldre, largar no chão, ser atropelado de costas.

`fonte/`: poses (`curvas2.js`), simulação (`trombada.py toque.json saida.json`, com `pip install mujoco`) e a junção (`trombada.js`). Usa também a `fonte` da `maos`.
