# Materiais da esquina: chão, parede e sujeira
Texturas repetíveis em escala real. A mistura, o molhado e os números estão em `RECEITA.md`. As provas estão em `fotos/` (`rua_` e `alto_` ainda mostram a trinca antiga). De perto, pneu, porta e fruta: pasta `detalhe/`.

| Material | Cobre | Tamanho | Relevo (preto ao branco da altura) |
|---|---|---|---|
| `T_asfalto_velho` | 4,0 m | 4096 | 6,3 mm |
| `T_brita_detalhe` (pedras de 5 a 12 mm) | **1,0 m** | 2048 | 4,5 mm |
| `T_calcada_geo` (ladrilho de 20 cm) | 3,2 m | 4096 | 4,3 mm |
| `T_cimento_gasto` (quadro de 1,2 m) | 3,6 m | 4096 | 7,1 mm |
| `T_reboco` | 3,0 m | 2048 | 5,3 mm |
| `T_pastilha` (2,5 cm) | 1,2 m | 2048 | 1,7 mm |
| `T_granito` (placa de 60 cm) | 1,8 m | 2048 | 1,9 mm |
| `T_concreto` (tábua de 15 cm, em pé) | 2,4 m | 2048 | 5,6 mm |
| `T_remendo_a`, `T_remendo_b` (decalque) | 2,0 m | 1024 | 8,2 e 8,6 mm |
| `T_trinca_piche` (decalque, vala funda, emenda na horizontal, com altura) | 4,0 m | 2048 | 11,6 mm |

| Máscara (cinza) | Cobre | Como fica em pé |
|---|---|---|
| `M_escorrido` | 2 x 3 m | topo da imagem = peitoril |
| `M_rodape` | 4 x 1 m | base da imagem = chão |
| `M_oleo` | 1,2 m | tanto faz |
| `M_poca` | 12 m | mapa de fundura, repete |
| `M_variacao` | ver receita | três ruídos: R grande, G médio, B miúdo |

## Ao importar
- `_cor`: sRGB **ligado**. Todo o resto: sRGB **desligado**.
- `_normal`: **OpenGL** (verde para cima). Na Unreal, marque **Flip Green Channel**. Compressão Normalmap.
- `_orm`: R oclusão, G rugosidade, B metal (sempre 0). Compressão Masks.
- `_altura`: cinza, 2K, meio = 0,5. Compressão Grayscale ou Masks.
- Na placa de 6 GB, limite os três de 4K a 2K (Maximum Texture Size 2048) se faltar memória. A brita de perto não depende deles.
- Parede é clara e neutra: albedo 0,72 no reboco e na pastilha, 0,60 no granito, 0,66 no concreto. A cor vem do Vertex Color, multiplicada.
- Decalque: a transparência está no alfa do `_cor.png`. Use Deferred Decal ou plano a 1 mm do chão.

## O piso do mapa de São Paulo
O desenho do mapa é obra de autora (Mirthes Bernardes, anos 60), e a regra é só arquivo livre. O `T_calcada_geo` é um ladrilho geométrico preto e branco **nosso**, com a mesma peça de 20 cm e o mesmo desgaste. Se o Victor quiser o desenho original, a decisão e a licença são dele.

## Origem
Desenho, relevo, brita e máscaras: feitos aqui, em código (`gera.py`). Grão de foto, tudo CC0: ambientCG Asphalt031; Poly Haven Gravel Concrete 03 e Painted Plaster Wall (Amal Kumar); Concrete Wall 008 (Charlotte Baglioni, Dario Barresi).
Refazer uma: `python3 gera.py ../../../letreiros/fonte PASTA/paulista/assets/tex . asfalto_velho`. Refazer uma foto: `python3 prova.py seco fotos/rua_seco.jpg` (Blender como módulo, `pip install bpy`).
