# A rua, lado de lá, trecho 1: Alfazema 77
De 115 a 107 na rua (Z do jogo), em frente ao Hotel. Da parede ao eixo do asfalto, e a loja com 3,4 m de fundo. Metros, Y para cima, origem (570, 0, 20), a mesma da `obra` e de `prontos/rua`. Normal em **OpenGL** (ligue Flip Green Channel). `_orm`: R oclusão, G rugosidade, B metal. As fotos são do Blender, **só com arquivo exportado**. **Não abri na Unreal.**

**A história:** roupa de linho para quem viaja de ônibus. Na vitrine, um banco de ônibus velho com um paletó sentado nele, feito passageiro. A Bia fechou correndo para o último ônibus: a encomenda da dona Cida ficou na maçaneta, com bilhete, a ponta do lenço ficou presa na porta, e o pendente ficou aceso.

## Troca (lista em `troca`, no `rua.json`)
- **Somem:** `lote_007` (40_predios), `chao_039` (40_chao), `faixas` (40_pintura), `recortes_000` (40_rua).
- **Entram no lugar os `vizinho_*` de `prontos/rua-la/`**, que já têm o buraco **dos dois lados** da rua. Use estes, e não os de `prontos/rua/`. Se Interiores 1 publicar trecho novo, rode antes `python3 campo/obra/augusta/recorta.py`.

| Arquivo | O que é | Como entra |
|---|---|---|
| `chao` | asfalto até o eixo; ladrilho com ramo de lavanda, guia | Nanite |
| `parede` | cal, canteiro, cano, fio, câmera | Nanite |
| `loja` | sala, caixilho, roupa, banco de ônibus, mala | Nanite |
| `porta`, `vidro` | porta pivotante (pivô no pé) e vidros | vidro translúcido, sem Nanite |
| `letreiro` | latão, halo, trilho aceso, adesivo, número | emissivo, força em `extras.forca` |
| `plantas` | lavanda, mato, folha caída | dois lados |
| `solto` | sacola e lenço, já no lugar | o lenço é tecido, ver `tecidos` |

**Base Color vezes Vertex Color** nos materiais `M_pf_*`. Os `M_au1_*` já vêm molhados: não aplique a tabela do molhado por cima.
**Emenda:** a beira do asfalto segue a do Hotel; degrau máximo de 1 mm, fresta de 0,4 mm, medidos no arquivo (de x 0,4 a 6,9; dali até 8,15 ela encontra o asfalto velho). No eixo, do meu lado, há uma junta selada com piche.
**Luz:** quatro focos, pendente e halo, em `luzes`. A `rebatida` só existe porque a prova não é Lumen: comece com ela desligada.
**Esconderijo:** na mala da vitrine, debaixo do forro.

**Falta:** colisão simples, os sacos e a árvore da calçada vizinha continuam os velhos, e do lado direito a parede encosta na portaria velha.

Tudo modelado e pintado por nós; letreiro da Marca; letras OFL; base do asfalto e do cimento CC0, de `exporta/materiais`. Refazer: `campo/obra/augusta/`.
