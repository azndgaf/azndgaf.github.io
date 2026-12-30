# Calça jeans dele, feita pelo molde ELE 1
19.304 triângulos, 10.348 vértices, um material, uns 100 MB de textura na placa em 4K, por conta (em 2K, uns 30). **Tudo do Blender, no corpo de medida. Não testei na Unreal nem no corpo do MetaHuman.**
Régua: vi no navegador uma foto de loja, a mesma calça antes e depois de meses de uso. Nada dela foi copiado nem está no repositório.

## Ligar
1. `ele_calca.glb` tem o mesmo nome, os mesmos ossos e o mesmo repouso da calça da `roupa-basica`: use o `veste_mh.py` de lá, apontando para esta pasta.
2. **Textura:** `ele_jeans_cor`, `_orm` (oclusão, aspereza, metal) e `_normal` no primeiro UV.
3. **O fio:** `jeans_sarja_cor` e `jeans_sarja_normal` no **segundo UV**, 2 cm por volta. Cor final = cor x sarja x 2. Some a normal da sarja com força 0,55. Tire os dois entre 1,5 e 3 m. **Sem isto, a 20 cm vira papel.** Na foto, linha, couro e metal ficam sem sarja.
4. **Forma `sentado`** (morph): aprofunda a dobra atrás do joelho e no quadril. Ligue de 0 a 1 com o joelho dobrando de 30 a 90 graus.
5. Vermelho no vértice: quanto o pano pode balançar. Só da canela para baixo.

## Medida
Cós 87,5 de volta, quadril 107, joelho 45,5, boca 43. A barra foi aberta na frente até 3 cm para passar por cima do tênis.

## O que falta ou me incomoda
- A camiseta antiga não serve por cima desta calça. Use a nova, abaixo.
- O desbotado da coxa tem mancha um pouco marcada demais.
- O fiapo da barra atrás é pintado, não é fio solto.
- Olhei só andar e sentar, das dez poses. Pele de baixo escondida, como na básica.
- As fotos a 20 cm e a de costas são de uma volta antes da última; depois delas só mudou a barra na frente.
- **"Ponto Firme"** na etiqueta de couro é nome provisório: **Marca, confira.**

Fonte: `campo/interiores/alfaiate/` (`molde`, `calca`, `monta`, `prova`). Gerado por nós, letras OFL, custo zero.

# Camiseta dele, para simular (30/12)
**Tudo do Blender e de uma simulação minha. Não testei no Chaos Cloth nem no MetaHuman.**

| Arquivo | O que é |
|---|---|
| `ele_camiseta_molde.glb` | **a que simula:** uma face, 2.452 vértices, 2.392 quadrados de uns 2,3 cm, só quatro aberturas (barra, gola, duas mangas) |
| `ele_camiseta.glb` | **a que se vê:** 24.688 triângulos, bainha dobrada de 1,5 mm, costura dupla, avesso com galoneira, gola canelada. Segue a de cima |
| `ele_camiseta.json` | bloco `tecidos`: peso, atrito, no que bate, `superficie` |

## Ligar
1. As duas têm os 26 ossos e o repouso da `roupa-basica`.
2. **Vermelho = preso** (1 no decote e na costura do ombro, 0 no resto, passagem de 3 cm). **É o contrário da calça**, onde vermelho é o que balança. Se precisar do inverso, está no verde.
3. **Não prenda a barriga nem a barra.** A folga de 2,5 cm na frente só funciona solta.
4. **Bainha mais dura que o resto:** na minha conta, 14 vezes na barra, 30 na manga, 20 na gola e 5 do peito para cima. Sem isso a manga vira na ponta e o peito faz prega.
5. **Duas matérias:** `M_ele_camiseta` (molde, 4K) e `M_ele_camiseta_acabamento` (bainha e gola, repete a cada 10 cm).
6. **O algodão:** `algodao_cor` e `algodao_normal` no **segundo UV**, 5 cm por volta, só na primeira matéria. Cor final = cor x algodão dividido por 0,216 (é o cinza 128 em luz linear). Tire entre 1,5 e 3 m.
7. **Forma `sentado`:** a dobra que saiu da simulação, para quando o tecido estiver dormindo ou longe.

## Conferido em número
Peito 118, comprimento 78. Em pé, nenhum ponto dentro do corpo ou da calça. Sentado, 45 de 13.268 pontos entram até 7 mm na calça, todos na lombar, espremidos pelo encosto de prova. Não aparece.

## O que me incomoda
- Só simulei em pé e sentado no carro. Andar, correr e vento são do PC.
- Em pé ela cai bem lisa; a dobra funda aparece quando ele se mexe.
- O encosto da prova é um bloco reto meu, não o banco do carro.

Fonte: `campo/interiores/alfaiate/` (`folha_camiseta`, `cai`, `suave`, `malha_tex`, `veste`, `foto_camiseta`, `entrega_camiseta`).
