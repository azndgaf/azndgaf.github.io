# Tor Quintal, o carro da Dirce
Metros, origem no chão, no meio dos eixos, igual ao `exporta/carros/tor-quintal-l0.glb` e às medidas do `guiar/`. Fotos: `fotos-regua.jpg` (a 40 cm, ao lado da Quitanda) e `fotos-carro.jpg` e `fotos-vida.jpg`, todas do Blender. **Não vi na Unreal nem medi na RTX 2060.**

| Arquivo | O que é |
|---|---|
| `tor-quintal.gltf` + `.bin` + texturas | o carro do jogador, 348 mil triângulos, tudo que abre |
| `tor-quintal-batidas.gltf` + `.bin` | o mesmo carro com as **26 batidas** em *morph targets* (77 MB). Mesmos nomes e mesma regra do `prontos/destruicao/LEIA.md`. Use no lugar do primeiro quando o carro puder bater |
| `tor-quintal-leve.glb` | para os parados: 45 mil triângulos, 9 MB, sem motor nem miudeza |

## O que mexe (o pivô já está no lugar)
Ângulos em graus. "Eixo" é o local da peça no glTF.
- **Abrem:** `porta_f_e` e `porta_t_e` em Y até -64 e -60; as da direita, positivo. `capo` em X, -62. `tampa` em X, -75. `tampao_eixo` em X, até -52, junto com a tampa. `porta_luvas_tampa` em X, -60.
- **Rodas:** `roda_f_e` `_d`, `roda_t_e` `_d` giram em Y, com disco e tambor juntos. `freio_f_*` é a pinça: esterça com a roda, mas não gira.
- **Dirigir:** `volante` em Y; `ponteiro_velocidade` em Y, 1,5 grau por km/h; pedais em X; `cambio_haste` e `cambio_pomo`; `freio_mao` em X.
- **Miúdos:** `difusor_lamina_*` em X, 20 graus para cada lado (`difusor_aba_N` acompanha a lâmina do meio do mesmo difusor), `clima_*`, `radio_volume`, `luz_botao`, `alerta`, `haste_*`, `quebra_sol_*`, `porta_*_manivela`, `porta_*_macaneta`, `ventoinha`, `retrovisor_interno`.

## Materiais
Doze grupos `M_tq_*`: cor, normal (padrão glTF) e ORM. 4K, menos `vidros`, `banco_d` e `banco_t`, em 2K. Peças da porta e tudo que é par usam a mesma pele, espelhada. `miudo_brilho` acende rádio e marcadores. `vidros` é translúcido, com a poeira na opacidade.
**Poeira e risco estão pintados.** Para trocar a cor do carro, refaça com `VERM` em `ferramenta/tintas_fora.py`.

## O que é preso e o que voa na batida
- **Voam:** `caixa_vestido` com `fita_caixa`, `alfineteiro`, `carretel`, `fita_metrica`, `moeda_*`, `bala_*`, `nota_fiscal`, `nota_posto_*`, `flanela`, `polvilho`, `termica`, `trava_volante` (1,5 kg, machuca), `boina`; do porta-luvas aberto, `manual`, `caixa_oculos`, `lata_botoes`; na mala, `maleta` (9 kg), `caixa_retalhos` com `retalhos`, `triangulo`.
- **Presos:** `desenho` e `bilhete` (colados), `bola_croche` (balança no cordão).

**Roda na batida:** nas formas fortes de frente o bico empina e a roda sobe junto (uns 30 cm em `poste_65`). No jogo quem manda na altura é a suspensão: se a roda ficar no chão, zere a forma nela e baixe o bico pelo corpo do veículo.

## A dona
Dirce, costureira. O rasgo do banco está remendado com a linha verde do carretel. No sábado às 18h ela entrega o vestido da Ana Paula, que está na caixa atrás. O neto Caio desenhou a casa. A máquina Rouxinol e os retalhos vão na mala. Escreveram "me lava" no vidro. Come polvilho com café da térmica no banco do lado. A trava de volante no chão do passageiro é o medo dela. A boina no tampão era do marido. O rasgo é o que ela promete consertar.

**Gasto:** volante liso e escuro onde a mão descansa; ventosa do celular marcada no painel; furo do calcanhar no tapete; cotovelo no pano da porta; adesivo arrancado no canto do para-brisa; dedo de criança no vidro de trás, só contra a luz.

## Conferido
`atravessa.py`: roda, pedal, difusor, carretel e fita não cruzam mais nada em volta. **Sobra encosto escondido**, até 1 cm: forro da porta na coluna, trilho do banco no carpete, chicote e mangueira no motor. Não testei porta e capô no meio do caminho.
**Refazer:** `ferramenta/`, `pinta.py tudo3 <grupo>:4096`, depois `glb.py`, `batida.py`, `leve.py`.
