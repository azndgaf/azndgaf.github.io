# Residencial Palm Lame, a fileira da casa dele, trecho 2: casas 13 e 18, e a esquina
Mesma origem de `prontos/palmeiral-frente`. A **13** é a última casa da ponta (lote 76), no lugar da vizinha ocre; a **18** é o lote 81. Vem também o canto de terra até a guia da Rua do Meio. Normal em **OpenGL**. Tudo **seco**. Fotos do Blender, só com arquivo exportado. **Não abri na Unreal.**

| Casa | Quem mora | O que conta |
|---|---|---|
| **13** | dona Zulmira, aqui desde a entrega das chaves | a única com a cara original: cal, barra anil, veneziana, cobogó, vermelhão; oratório com vela acesa; pote e caixa dos gatos da rua |
| **a esquina** | horta dela, que é de todo mundo | pneu pintado com couve, cebolinha e tomate no tutor de meia, bananeira, cabeceira de cama virou porteira; na empena, o letreiro da entrega do conjunto que a cal não cobriu |
| **18** | casal de feirantes, banca de banana | quintal coberto de fibra verde, cacho pendurado, balança, cartela "só hoje (todo dia)", barraca desmontada, avental com nódoa no varal |

## Como entra
- **Somem:** na `palmeiral-frente`, `vizinha_esquerda`, `vidro_vizinhos` e `telhado` (o `telhado_14` daqui entra no lugar); na `palmeiral-fileira`, `vizinhanca`.
- **Base Color vezes Vertex Color** em todos os `M_pf_*`, **menos** `M_pf_avental_*` (o vermelho é o quanto está preso).
- `fibra.gltf` e `vidros.gltf`: translúcidos, sem Nanite. `M_pf_folhaj` e `M_pf_folha`: *Two Sided Foliage*.
- `encaixe.json`: cinco luzes, dois tecidos e três esconderijos.

**Falta:** colisão simples, as costas das casas, o lado direito da 18 (a fileira segue) e a bananeira balançar.

Tudo modelado e pintado por nós; letras OFL; base do concreto CC0, de `exporta/materiais`. Refazer: `campo/obra/palmeiral/fileira/` (`monta2.py`, `exporta2.py`).
