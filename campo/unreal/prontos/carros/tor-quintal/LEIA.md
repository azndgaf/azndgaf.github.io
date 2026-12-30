# Tor Quintal, o carro da Dirce
Metros, origem no chão, no meio dos eixos, igual ao `exporta/carros/tor-quintal-l0.glb` e às medidas do `guiar/`. Fotos: `fotos-regua.jpg` (a 40 cm, ao lado da Quitanda) , `fotos-carro.jpg`, `fotos-vida.jpg` e `fotos-radio.jpg`, todas do Blender. **Não vi na Unreal nem medi na RTX 2060.**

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
- **Miúdos:** `difusor_lamina_*` em X, 20 graus para cada lado (`difusor_aba_N` acompanha a lâmina do meio do mesmo difusor), `clima_*`, `luz_botao`, `alerta`, `haste_*`, `quebra_sol_*`, `porta_*_manivela`, `porta_*_macaneta`, `ventoinha`, `retrovisor_interno`.

## Materiais
Treze grupos `M_tq_*`: cor, normal (padrão glTF) e ORM. 4K, menos `vidros`, `banco_d` `banco_t` e `radio`, em 2K. Peças da porta e tudo que é par usam a mesma pele, espelhada. `miudo_brilho` acende os marcadores; `radio_brilho`, as letras do rádio. `vidros` é translúcido, com a poeira na opacidade.
**Poeira e risco estão pintados.** Para trocar a cor do carro, refaça com `VERM` em `ferramenta/tintas_fora.py`.

## O rádio
Toca-fita Zabumba, digital, dos anos 90, de luz verde (escolha da Marca, visor `cristal`). A fita do marido continua dentro, com a letra dele. Tudo é filho do nó `radio`; medidas, tempos e poses em `radio/radio.json`.
- **Tela:** `radio_tela`, malha separada, UV 0 a 1, 1024 × 200, material `M_tq_radio_tela`. Fica 2 mm atrás do vidro (`radio_vidro`, `M_tq_radio_vidro`). A 107,8 é só textura parada: o PC troca pela tela viva da Marca. **Emissão: 0,42 de dia, 0,16 de noite**; ajuste na Unreal.
- **Mexe** (eixo do glTF): `radio_volume` e `radio_grave` giram em Y; `radio_busca` é gangorra; `radio_1` a `radio_6`, `radio_ejeta`, `radio_lado`, `radio_faixa` e `radio_mudo` afundam 1,2 mm em Y; `radio_fita` sai em Y; `radio_porta_fita` fecha em X.
- **Na batida**, pela maior força que o carro já levou. **O som nunca para.**

| dv | O que acontece |
|---|---|
| 15 | a tela soluça uma vez e volta |
| 35 | falha, o vidro trinca, mancha preta e linha morta; soluça de novo nos buracos da rua |
| 55 | o aparelho pula 2 cm para fora, a fita salta, o botão de volume cai nas moedas (vira objeto solto), falha por 3 s e apaga |

A falha é `T_tq_radio_falha.png`, oito quadros empilhados. No morto, zere também a emissão de `M_tq_radio`.

## O que é preso e o que voa na batida
- **Voam:** `caixa_vestido` com `fita_caixa`, `alfineteiro`, `carretel`, `fita_metrica`, `moeda_*`, `bala_*`, `nota_fiscal`, `nota_posto_*`, `flanela`, `polvilho`, `termica`, `trava_volante` (1,5 kg, machuca), `boina`; do porta-luvas aberto, `manual`, `caixa_oculos`, `lata_botoes`; na mala, `maleta` (9 kg), `caixa_retalhos` com `retalhos`, `triangulo`.
- **Presos:** `desenho` e `bilhete` (colados), `bola_croche` (balança no cordão).

**Roda na batida:** nas formas fortes de frente o bico empina e a roda sobe junto (uns 30 cm em `poste_65`). No jogo quem manda na altura é a suspensão: se a roda ficar no chão, zere a forma nela e baixe o bico pelo corpo do veículo.

## A dona
Dirce, costureira. O rasgo do banco está remendado com a linha verde do carretel. No sábado às 18h ela entrega o vestido da Ana Paula, que está na caixa atrás. O neto Caio desenhou a casa. A máquina Rouxinol e os retalhos vão na mala. Escreveram "me lava" no vidro. Come polvilho com café da térmica no banco do lado. A trava de volante no chão do passageiro é o medo dela. A boina no tampão era do marido. O rasgo é o que ela promete consertar.

**Gasto:** volante liso e escuro onde a mão descansa; ventosa do celular marcada no painel; furo do calcanhar no tapete; cotovelo no pano da porta; adesivo arrancado no canto do para-brisa; dedo de criança no vidro de trás, só contra a luz.

## Conferido
O rádio não cruza nada. Em `poste_65` ele anda com o painel, com até 3,8 mm de folga na borda. A versão leve não tem tela nem botões. Falha, cliques e luz no queixo não foram vistos em movimento.
`atravessa.py`: roda, pedal, difusor, carretel e fita não cruzam mais nada em volta. **Sobra encosto escondido**, até 1 cm: forro da porta na coluna, trilho do banco no carpete, chicote e mangueira no motor. Não testei porta e capô no meio do caminho.
**Refazer:** `telas_radio.py` e `radio_estados.py` para o rádio; `ferramenta/`, `pinta.py tudo3 <grupo>:4096`, depois `glb.py`, `batida.py`, `leve.py`.
