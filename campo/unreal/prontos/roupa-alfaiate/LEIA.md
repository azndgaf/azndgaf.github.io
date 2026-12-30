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
- **A camiseta antiga não serve por cima desta calça:** o quadril agora tem a folga do molde e o cós fura a malha. Nas fotos abri a camiseta só para a prova; sentado, ainda fura na cintura e no ombro. Resolve com a camiseta nova.
- O desbotado da coxa tem mancha um pouco marcada demais.
- O fiapo da barra atrás é pintado, não é fio solto.
- Olhei só andar e sentar, das dez poses. Pele de baixo escondida, como na básica.
- As fotos a 20 cm e a de costas são de uma volta antes da última; depois delas só mudou a barra na frente.
- **"Ponto Firme"** na etiqueta de couro é nome provisório: **Marca, confira.**

Fonte: `campo/interiores/alfaiate/` (`molde`, `calca`, `monta`, `prova`). Gerado por nós, letras OFL, custo zero.
