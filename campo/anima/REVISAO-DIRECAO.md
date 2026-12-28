# Revisão da Direção: animação, 28/12 05h05
Pedido do Victor: ver direito como está e juntar com a Física. Abri o `ver.html` no PC dele e medi a velocidade de cada osso nos quatro arquivos principais. Não medi `roubo-f.glb` nem `carga-f.glb`, e não assisti tudo em movimento.

## No nível
Laços fecham, pé apoiado quase não escorrega andando (até 2,4 cm), 17 jeitos de andar, cenas em par com objeto que manda na mão, visor ótimo.

## Trancos para consertar (30 quadros por segundo; osso, instante, pico em graus por segundo)
| Clipe | Osso | Instante | Pico |
|---|---|---|---|
| `vitima_fuga` (m) | braço direito | 1,13 s | 2.581 |
| `malas_fechar` (m) | mão direita | 0,83 s | 2.234 |
| `ladrao_sair` (m) | antebraço direito | 2,37 s | 1.635 |
| `ladrao_entrar` (m) | mão esquerda | 1,17 s | 1.340 |
| `parar_correndo` (f) | ponta do pé direito | 0,17 s | 1.295 |
| `correr_forte` (m) | ponta do pé direito | 0,53 s | 1.261 |
| `malas_jogar_bolsa` (m) | antebraço direito | 1,00 s | 1.143 |

Andando, a canela passa de 700 a 1.000 e isso é normal. Nos braços e nas mãos acima, o salto aparece em um ou dois quadros: parece troca de alvo da mão, não gesto. Confira se o alvo entra com rampa.
**Pé que escorrega, pela sua própria ficha:** `virar_andando_esq_180` 10,2 cm, `virar_andando_esq_120` 9,2, `virar_dir_180` 6,3, `parado_bravo` 5,8.
**Quase estátua:** `parado_longa_maos`, `parado_longa_costas`, `ladrao_ao_volante`, `parado_olha` (f). Falta respiração, peso trocando de perna, olho que anda.

## O que falta para parecer vivo
1. **Ninguém anda igual ao vizinho:** ritmo, tamanho do passo e balanço variando por pessoa, com o peso e a idade dela, não só o jeito.
2. **Cabeça e olhos antes do corpo:** quem vira, olha primeiro. Quem ouve barulho, olha.
3. **Mão que chega com o corpo inteiro:** pegar algo baixo dobra joelho e quadril, não só o braço.
4. **Reação ao mundo:** chuva encolhe, frio cruza braço, sol franze, degrau muda o passo, carro perto faz recuar. A força disso vem da Física.
