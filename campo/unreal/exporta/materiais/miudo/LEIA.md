# Nada chapado (Victor, 29/12: "papel que parece papel, papelão parece papelão, cada material é único")
**A regra:** tampe a cor. Se ainda der para dizer do que é feito, passou. Cor é a última coisa que identifica um material; primeiro vêm **relevo, brilho, borda e como a luz atravessa**.

| Textura | Lado | O que faz ser ela | Na Unreal |
|---|---|---|---|
| `papelao` | 0,4 m | onda de dentro marcando a capa, fibra, vinco | fosco; **borda cortada mostra a onda em geometria**, nunca reta |
| `papel` | 0,3 m | nuvem de fibra, dobra que não some | dois lados, 25% de luz atravessando; folha é malha curva |
| `papel_pao` | 0,3 m | amassado miúdo, listra, gordura que brilha e escurece | dois lados; casca de 0,6 mm |
| `isopor` | 0,25 m | bolinha a bolinha, buraco da que caiu | leve luz por dentro; quina sempre redonda e comida |
| `juta` | 0,2 m | fio por cima e por baixo, com vão | `_cor` tem alfa: recorte; fiapo na silhueta |
| `sacola` | 0,3 m | ruga comprida e brilhante | dois lados, 45% atravessando, rugosidade 0,27 |
| `caixote` | 0,5 m | veio, nó, risco de serra, farpa | cada tábua com o veio deslocado; nunca duas iguais lado a lado |

`_normal` em **OpenGL** (ligue Flip Green Channel). `_orm`: R oclusão, G rugosidade, B metal. `_altura` 1K para deslocamento. UV em metros. Feitas por nós (`gera.py`), sem foto. Prova no Blender: `prova.jpg`; **não testadas na Unreal**.

**Vale para tudo:** rugosidade nunca é um número só; toda quina tem raio; toda borda mostra a espessura; dois objetos iguais têm giro, tom e desgaste diferentes. Material chapado é defeito, igual a parede atravessada.
