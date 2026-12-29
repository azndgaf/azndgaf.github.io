# Gente: as duas cabeças para o MetaHuman

**Arquivos:** `ela_cabeca.gltf` e `ele_cabeca.gltf`, cada um com `.bin` e quatro imagens. `ficha.md` diz o que escolher no MetaHuman. `fotos/` tem frente, três quartos e perfil, em cor e em cinza.

**O que vem em cada um:** três malhas soltas, já no lugar: `*_cabeca` (cabeça e pescoço, 61 mil triângulos, fechada, uma peça só), `*_olho_E` e `*_olho_D` (E é o esquerdo da pessoa). Sem cabelo, cílio nem roupa. Boca fechada, olho aberto, olhar para a frente.

**Medida:** metros, Y para cima, rosto virado para +Z, **origem no meio dos olhos**. Tamanho real.

| Imagem | O que é |
|---|---|
| `*_pele_cor.jpg` 4096 | cor final, com sobrancelha, raiz do cabelo e barba dele pintadas |
| `*_pele_normal.jpg` 4096 | poro, ruga e lábio, **OpenGL** (verde para cima) |
| `*_pele_orm.jpg` 2048 | verde rugosidade, azul metal (zero); o vermelho está vazio |
| `*_olho_cor.jpg` 2048 | íris e esclera |

## Montar
1. Importe o `.gltf` e confira a escala: a cabeça dela tem 21 cm do queixo ao topo, a dele 22,5.
2. Junte cabeça e olhos numa malha só, **mantendo os materiais**: o rastreio precisa ver a íris.
3. *Mesh to MetaHuman*: quadro de frente, câmera de lente longa (uns 20 graus), luz lisa e sem sombra dura. Marque olhos, sobrancelha, boca e o vinco do nariz.
4. Compare com `fotos/` antes de vestir cabelo. Se o rosto voltar "de catálogo", suba a fidelidade à malha: o que não pode sumir está em `ficha.md`.

## Avisos
- O corte passa **acima da clavícula**, de propósito: a cova dela estava funda demais. O colo vem do corpo do MetaHuman.
- A raiz do cabelo pintada parece touca sem os fios. É esperado; use a cor da ficha no cabelo.
- A cor serve de alvo para a pele do MetaHuman; as folhas não encaixam direto nele, porque o UV é outro.
- Provado no Blender 5.3, reimportando estes arquivos. **Não testei na Unreal.**

Licença: base Human Base Meshes 1.4.1 (Blender Studio, CC0); escultura e pintura nossas. Ninguém real. Refazer: `campo/unreal/ferramentas/gente/`.
