# Gente: peças para vestir os MetaHumans

O rosto nasce no MetaHuman (`campo/gente/ELES.md`, `campo/unreal/exporta/gente/ficha.md`). Aqui está o que vai **por cima** dele. Tudo foi conferido num manequim **sem rosto**, em luz lisa: veja `fotos/`.

| Pasta | O que é |
|---|---|
| `mede-rosto.py` | quatro contas de proporção numa captura de tela, e aviso de rostos parentes |
| `pele/` | poro, sol, cicatriz, espinha, sarda, olheira, lábio seco: folhas soltas, com `LEIA.md` próprio |
| `roupa/ele_jaqueta.glb` | cotelê gasto no cotovelo, no punho, na barra e na gola, com graxa no punho |
| `roupa/ela_camiseta.glb` | gola aberta, viés de 1,1 cm com pesponto duplo, manga curta, bainha dupla, etiqueta, cintura leve |
| `roupa/ela_jaqueta.glb` | jeans curta, ombro no lugar, gola menor, punho dobrado mostrando o avesso |
| `roupa/*_corpo_de_medida.glb` | o corpo, sem cabeça, em que cada roupa foi costurada |

## Roupa
GLB em metros, Y alto, mesma origem, braços abertos. Deixe as texturas na mesma pasta. A cor da jaqueta usa o **segundo UV**; o relevo do tecido usa o primeiro e repete a cada 10 cm. `*_gasto_sujo.png`: vermelho = gasto, verde = sujeira, para ligar chuva ou mais uso. Material de dois lados.
Para vestir no MetaHuman, faça o *Outfit* redimensionável com o `corpo_de_medida` como corpo de origem.

## Conferido
`fonte/confere_roupa.py`: raio de fora para dentro em volta do corpo e cruzamento de faces: **zero** nos dois. A minha conta antiga dizia zero e deixava passar uma prega da camiseta nas costas; a de raio pegou, e consertei.

## Ainda não
- **Nada passou pela Unreal:** eixo e custo do groom, redimensionar a roupa e a projeção das folhas são por conta e documentação.
- A roupa vem parada, sem osso. A mão machucada com graxa e o cabelo dele amassado de capacete (`ELES.md`) não estavam neste pedido.

Base do corpo: Human Base Meshes 1.4.1 (Blender Studio, CC0). O resto foi feito aqui, sem foto de ninguém. `fonte/` tem os programas como rodaram, com os caminhos da minha máquina.
