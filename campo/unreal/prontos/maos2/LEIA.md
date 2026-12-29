# Mãos e corpo 2: chão, peso, pistola, trombada
**Leia primeiro `../maos/LEIA.md`**: eixos, peito, pegas e ordem de ligar são os mesmos. Aqui só o que é novo. **Feito e provado fora da Unreal**, num boneco nosso. Tudo escrito ou simulado por nós, sem captura de ninguém.
- `maos-corpo-2.json`: 24 movimentos. `maos-corpo-espelhado.json`: 42, os da `maos` e estes, com a esquerda no lugar da direita (a Magrela fica de fora).
- Fotos novas: `prova-caixote`, `prova-trombada-15`, `prova-ela`. As outras: `prova-pegar`, `prova-andar`, `prova-pistola`, `prova-trombada`, `prova-espelhado`, tiradas lendo o JSON; `prova-de-perto` e `prova-trombada-ate-o-chao`, tiradas da fonte.

## Pegar do chão: `pegar_do_chao_` garrafa_600, saco, caixote_banca, botijao
- O objeto precisa estar em `no_chao` (`p` é o centro da pega). Se estiver noutro lugar, ande até lá: não estique o braço.
- Antes de `sai_do_chao` (segundos) o objeto **não se mexe**. Depois ele segue `objeto_*`, no peito. `mao_chega` e `dedos_fecham` servem para o som.
- Interrompeu antes de `sai_do_chao`: volte de trás para a frente. Depois: solte com física.

- **Caixote:** vai encostado na barriga, cotovelo dobrado de 82 a 88 graus, tronco 6,5 para trás. `encosta_na_barriga`: em outro corpo, **não escale o x** de `objeto_p`, só y e z.
- **Braço mais curto (ela):** até `sai_do_chao`, ponha o objeto em `no_chao`, sem escala, e some à pose `braco_curto` (graus no tronco, metros no quadril), entrando até `mao_chega`. Depois misture até o lugar escalado no fim do movimento; se o braço não alcançar, suba o objeto na direção do ombro. A conta pronta está em `le()`, em `../maos/fonte/json.js`.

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
Simulação de um corpo de 75 kg contra a frente **medida** do Tor Quintal (1.040 kg). O susto e o braço na frente são escritos à mão. A 15, o que ele faz por vontade (virar, segurar, firmar o pé, apoiar a mão no chão) entra na simulação como força com limite, posta por nós.
1. `susto_lado` ou `susto_frente` começa 0,46 s antes do toque. Sem tempo de ver o carro, pule direto para `carro_encosta_em`.
2. Do toque até `solta_em`, siga a curva, com o carro em `para_choque_no_toque` + `anda` na direção `vai_para`. Aqui o corpo passa de 90°: para quadril, cabeça e pés use **`_frente` e `_cima`**, não os ângulos.
3. Em `solta_em` ligue o corpo solto e dê a cada osso `velocidades_ao_soltar` (`v` m/s, `w` rad/s, nos eixos do ator, já com a velocidade toda; `v = w × r` pela fórmula comum, como na Unreal). A 40 são 0,10 s.
   **A 15 ele não vira corpo mole:** dobra no capô, segura a chapa, um pé raspa no asfalto, escorrega de lado e senta. A curva vai até ele sentado, 1,5 s depois do toque. Isso vale com o carro freando como em `anda` (para em 1,5 m). Se o carro não frear, solte antes, em `se_o_carro_nao_frear`, que traz as velocidades daquela hora.
4. No arquivo espelhado, y de `v` já está trocado, e x e z de `w` também.
- **Confira:** a 40, a cabeça chega ao vidro 0,13 a 0,15 s depois do toque e o corpo para a 11 m; a 15, a cabeça não bate e ele para a uns 2,3 m. Em outra velocidade, use a mais próxima e multiplique `v` e `w`.
- Do outro lado, use a espelhada. De costas não há. **Só adulto.**

## O que ainda não está perfeito, com número
- **Batida:** a 15, antebraço e mão não entram mais no capô; a coxa entra 13 mm de frente e a sola 5 mm no chão. A 40, nada do corpo entra mais de 4 mm no carro até soltar, medido na malha de verdade (a canela entrava 57).
- **Encosto:** mão no caixote e na alça do saco, 6 mm ao chegar; antebraço e barriga no caixote, até 6 mm.
- **Pulso:** até 81° por um instante, na queda a 15; 73° na garrafa do chão, 71° no saco, 69° ao subir a pistola. É perto do limite.
- **Andar sem nada:** a perna fica 5 mm curta no toque do calcanhar.
- **Ela:** a mão agora chega em tudo. O número antigo, 23 mm, estava errado: o caixote dela flutuava. Com ele no chão de verdade faltavam 103 mm. Ainda entra: caixote na barriga, até 21 mm; coxa no caixote e na garrafa ao levantar, 17; dedo na sacola, 31, por instantes.
- **Não feito:** recarregar, guardar no coldre, largar no chão, ser atropelado de costas.

`fonte/`: poses (`curvas2.js`), simulação (`trombada.py toque.json saida.json`, com `pip install mujoco`) e a junção (`trombada.js`). Usa também a `fonte` da `maos`.
