# Roupa básica dos dois: calça, blusa e tênis

Para o corpo parar de parecer teste. **A roupa de verdade nasce do croqui**, em `campo/gente/moda/`.
Fotos: `fotos/os-dois.jpg`, `fotos/de-perto.jpg`, `fotos/em-movimento.jpg`. São do Blender, no corpo de medida da Gente. **Nada foi testado na Unreal.**

| | peça | triângulos | textura |
|---|---|---|---|
| Ele | `ele_calca` jeans reto, `ele_camiseta` malha grossa mescla, `ele_tenis` cru e gasto | 5.963, 5.249, 14.604 (o par) | 2048, cor, ORM e relevo |
| Ela | `ela_calca` brim preto de cintura média, `ela_regata` canelada solta, `ela_tenis` branco com linha azul | 5.685, 3.009, 14.584 (o par) | 2048, cor, ORM e relevo |

## Para o PC, nesta ordem
1. **Não prenda o GLB direto no esqueleto do MetaHuman.** Os ossos têm os nomes certos, mas sem giro próprio e na pose do corpo de medida: a peça torceria. Use `veste_mh.py`:
   ```
   import sys; sys.path.append(r'<esta pasta>'); import veste_mh
   veste_mh.na_unreal('/Game/<corpo dele>', 'ele', '/Game/Moda/Basica')
   veste_mh.na_unreal('/Game/<corpo dela>', 'ela', '/Game/Moda/Basica')
   ```
   Ele lê a pose de repouso do seu corpo, leva a peça até ela, copia o peso da pele do próprio corpo e grava `SK_...` no esqueleto dele. A primeira metade eu testei fora da Unreal. **A segunda (`na_unreal`) está escrita de cabeça sobre a 5.9:** se um nome de função mudou, me mande o erro.
2. **Ligue como peça filha do corpo**, copiando a pose dele (Leader Pose).
3. **Suba o personagem 2,2 cm (ele) e 2,1 cm (ela).** É a altura da sola: a malha foi feita com a planta do pé no zero.
4. **Pele a esconder embaixo** (senão fura; `ficha.json` tem os números):
   - **Os dois:** pé inteiro, canela, coxa, bacia, barriga e costas.
   - **Ele:** também peito, ombro e o braço do ombro até 76% do caminho do cotovelo. Ficam pescoço, colo da gola e o resto do braço.
   - **Ela:** o tronco até embaixo do busto. Ombro, colo, axila e braço inteiro ficam.
5. **Material:** duas faces. Canal R do ORM é oclusão, G aspereza, B metal. Relevo no padrão do glTF (verde para cima): se vier invertido, vire o verde. O fio do pano é `tex/jeans_fio_normal.png` e `tex/malha_fio_normal.png`, repetido pelo segundo UV (uma volta a cada 2 cm), força 0,3; some depois de 2 m.
6. **Vermelho no vértice** diz quanto o pano pode balançar: 0 preso, 1 solto. Só a barra.

## Medidas
- **Ela já está no busto novo:** volta 84, abaixo do busto 72,8. A projeção caiu de 6,1 para 3,5 cm; as costas não mudaram. A regata tem 90 de volta, 6 de folga: cai do busto e franze no quadril.
- **Ele:** camiseta por cima do cós, calça com a barra a 3 cm do chão, quebrando no tênis.
- **Tênis:** modelo da Rua de Baixo. A linha do ônibus desce do cano e corre rente à sola, com três paradas; calcanhar vermelho; sola caramelo de 2,2 cm no calcanhar; cadarço, língua, gola acolchoada e vinco onde o pé dobra.

## Provado e não provado
- **Dez poses** (andar, correr, sentar, agachar, subir degrau e as outras): com a pele de baixo escondida, sobram de 0 a 13 vértices de roupa tocando pele à vista por pose, os piores nela com a mão na cintura.
- **Corpo diferente:** `leva()` foi testado com a perna e o tornozelo fora do lugar e a sola ficou plana no chão.
- **Reprovo eu mesma:** sentado e agachado, a barra da camiseta dele amassa em bico no meio das pernas; correndo, aparece o calcanhar do tênis e a calça não balança; o avesso da barra é da cor do direito; o cadarço pesa um terço do tênis em triângulos, então peça nível de detalhe a partir de 3 m.
- **Direito:** forma, molde e textura nossos. O fio do pano vem de `campo/letreiros/tecido`. Custo zero.
