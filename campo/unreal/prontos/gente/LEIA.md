# Gente: cabelo fio a fio, roupa e pele dos dois protagonistas

**Comece pelas fotos:** `fotos/retrato-ela.jpg` e `fotos/retrato-ele.jpg` (Cycles, noite, chuva, vitrine de um lado e farol do outro, 85 mm). `fotos/arquivos-reabertos.jpg` são os arquivos desta pasta reabertos do zero sobre as cabeças de `exporta/gente`.

| Arquivo | O que é |
|---|---|
| `ela_cabelo.abc` | 43 mil fios presos em rabo baixo, 279 soltos, 3 mil curtos na borda |
| `ele_cabelo.abc`, `ele_barba.abc` | 60 mil fios em degradê, mil rebeldes; 21 mil de barba de três dias |
| `*_sobrancelha_cilio.abc`, `*_penugem.abc` | sobrancelha e cílio; penugem do rosto (só para perto) |
| `ela_roupa.glb`, `ele_roupa.glb` | casaco, camiseta, ribana, botões e cada ponto de linha, em malhas soltas (cerca de 200 mil triângulos cada) |
| `jeans`, `cotele`, `malha` | cor, normal **OpenGL**, ORM; repetem a cada 10 cm. O GLB já aponta para elas: deixe na mesma pasta |
| `poro_normal.jpg` | poro que se repete a cada 4 cm (OpenGL) |
| `*_pele_mascaras.png` | no UV das cabeças: R óleo, G luz que atravessa, B couro sob o cabelo |

## Cabelo (Groom)
Ligue os plugins *Groom* e *Alembic Groom Importer*. Importe com **rotação 0 e escala 1**: está em centímetros, x igual, y frente, z alto, origem no meio dos olhos, e deve cair em cima da cabeça importada do glTF. Se vier deitado, X = 90. Traz largura, cor, grupo e UV da raiz por fio; não traz guia: peça para a Unreal gerar. No MetaHuman, crie o *Binding* para a cabeça final e ajuste a raiz.
Material de cabelo: melanina 0,93 (ela) e 0,92 (ele), vermelho 0,5 e 0,45; rugosidade 0,30 seco e **0,20 molhado**; brilho baixo. Barba 0,93; cílio 0,98.

## Pele (perfil de *Subsurface* e segundo brilho)
| | Valor |
|---|---|
| Alcance da luz, R G B | 4,2 / 1,5 / 0,84 mm; IOR 1,42 |
| Rugosidade | a do ORM × 0,72 + 0,055, menos 0,17 × R da máscara |
| Película molhada (*clear coat*) | seca 0,10 × R; na chuva 0,06 a 0,46 em manchas; rugosidade 0,17 |
| Poro | `poro_normal` a 0,75 na pele e pela metade na película |
| Olho | córnea IOR 1,376; íris recuada; linha d'água na pálpebra de baixo; sombra da pálpebra no branco |

## Roupa
Metros, Y alto, mesma origem das cabeças. Material de dois lados. `UV1` do casaco e da camiseta: x onde a chuva molha, y onde o tecido gasta. Molhado: cor × 0,37 e rugosidade 0,5 (jeans) ou 0,62 (cotelê). A pose é parada, braços abertos: falta pele de osso, que depende do corpo do MetaHuman.

## Provado
`fonte/confere.py` reabre tudo no Blender e testa **face contra face**: casaco, camiseta, ribana e cabeça, nos dois, **zero cruzamentos** (o controle, casaco contra a própria linha, acusa 33 mil, como deve). Fio dela: nenhum trecho dentro do couro.

## Ainda não
- **Não testei na Unreal**: nem o eixo do Groom, nem o custo. Penugem e barba podem ficar só no plano fechado.
- O retrato é de estúdio (minutos por quadro), com mais fios e gotas que os arquivos do jogo: é o alvo, não uma captura do jogo.
- O colo dela aparece vazio na foto dos arquivos: a cabeça publicada acaba acima da clavícula; ele vem do corpo do MetaHuman.

Licença: base Human Base Meshes 1.4.1 (Blender Studio, CC0); cabelo, roupa, tecido e poro feitos aqui. Rostos inventados. A pasta `fonte/` guarda os programas como rodaram, com os caminhos da minha máquina.
