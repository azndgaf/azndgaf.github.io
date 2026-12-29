# A rua que quebra: poste, lixeira, placa e banca
Metros, Y para cima, rua em +Z. Veja `fotos/`, começando por `poste-1-capa.jpg` e `poste-5-oito-quadros.jpg`. **Tudo foi visto no Blender. Nada foi testado na Unreal nem medido na RTX 2060.** As fotos têm luz, chuva, faísca e fachada de cenário, que não vêm nos arquivos.

## Poste (`poste/`)
| Arquivo | O que é |
|---|---|
| `poste-pecas.glb` (1,14 milhão de triângulos, 41 MB) | o poste inteiro já partido: `toco`, `tronco`, `ponta`, 47 cacos (`caco_a` a 60 cm, `caco_b` a 3,7 m), `transformador`, `luminaria`, duas cruzetas, `caixa_telefone`, `fiacao_inteira` |
| `estados.json` | posição e giro de cada peça em `rachado`, `caido` e `caido_no_carro`; massa e centro. Inteiro = tudo em zero |
| `poste-rachado-extra.glb`, `poste-caido-extra.glb`, `poste-no-carro-extra.glb` | o que só existe naquele estado: ferro torto e fio caído, já no lugar. **Esconda `fiacao_inteira`** quando ligar um deles |
| `queda-*.json` | a queda gravada, 30 quadros por segundo, 6,5 s, com a hora em que cada fio arrebenta |
| `cabos.json` | os 26 pontos de onde saem os cabos: peça, posição, raio, barriga, tração que arrebenta, se faz clarão |

- **Encaixe:** os dois lados de cada quebra usam os mesmos pontos. Conferi 257 mil: nenhuma fresta. Os ferros passam por furos no concreto.
- **Troca:** use estas peças no lugar do `poste.glb` + `poste-alto.glb` só no poste que pode cair. Nanite ligado; colisão convexa por peça.
- **Por dentro:** `concreto_quebrado` tem brita, areia e cova de pedra (textura no GLB); o poste é oco, parede de 5 cm, 8 ferros. `concreto_poste` é a pele. As texturas repetem.
- **Como usar a queda:** `caido_no_carro` é o carro parado em -X, vindo para +X a 65 km/h, com a forma `poste_65`; centro do carro em x = -1,665. Se o carro estiver em outro lugar, solte as peças no Chaos com as massas do JSON, ou use `caido`, que cai para a rua (+Z), em chão plano.
- **Tempo da cena** (0 = batida): 0,35 s o pé solta; 0,4 a 1,4 s os fios cedem, um clarão por fio com `energia: true`; 1,5 s bate no teto, parte em dois, o transformador e a luminária soltam. **Apague o quarteirão no primeiro fio de média.**
- Rachado (menos de 65 km/h): inclina 6,5 graus, balança e para, pendurado nos fios. Use `poste_45`.

## Lixeira, placa e banca
Formas (*morph targets*) em 0, como as do carro. Anime em 0,10 s.

| Arquivo | Formas | Notas |
|---|---|---|
| `lixeira/lixeira-quebra.glb` (241 mil, 14 MB) | `amassada_c` | abraça o cano. Cada papel, lata e copo é peça solta, pivô no centro; `lixo-no-chao.json` diz onde param |
| `placa/placa-quebra.glb` (57 mil, 2,5 MB) | `dobrada_15`, `dobrada_30` | o carro vem de -X. O tubo dobra no pé e no para-choque |
| `banca/banca-quebra.glb` (475 mil, 24 MB) | `afundada_20`, `afundada_45` | batida na lateral das revistas (-X). `porta_e` sai do trilho; dez das dezenove revistas caem no chão a 45. Mesma cara da `banca.glb`; `plastico_vitrine` translúcido, sem Nanite |

- **Máscara de dobra:** U da última UV, de 0 a 1. Multiplique pelo peso da forma: acima de 0,6 a tinta da banca parte e mostra o fundo claro e a ferrugem; o plástico da lixeira clareia no vinco. Corte com ruído.
- A UV `arte` da banca é a segunda. Ligue *Recompute Normals* na importação.
- As folhas de jornal no ar são Niagara: 200 a 300, a partir da porta.

## O que é de verdade e o que é estimativa
- A queda é simulação de corpos rígidos (MuJoCo); fio é corda com peso; lata, plástico e tubo são nós e hastes que cedem de vez, a ideia do `feixe.cpp`. **Força de fio, de solda e de chapa é estimativa minha.** Acertei à mão a direção da queda e o freio depois da pancada, para o concreto não quicar.
- **Nada atravessa nada:** cruzei as malhas das peças. No fim, cacos vizinhos ainda se tocam em até 70 faces. Fio com fio não foi conferido, e pode cruzar.
- **Para DANO:** em `poste_65` as rodas da frente sobem 31 cm. Nas fotos eu baixei as rodas até o chão.

Refazer: `campo/obra/quebra/` (`texturas.py`, `pecas_poste.py`, `queda.py`, `cordas.py`, `exporta_poste.py`; `lixeira_quebra.py`, `placa_quebra.py`, `banca_quebra.py`, `exporta_resto.py`). Precisa de `bpy`, `mujoco` e `numba`, grátis. Modelos e texturas são nossos.
