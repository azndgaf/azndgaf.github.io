# Residencial Palm Lame, casa 16: a edícula da Nair, salão de unha
3,40 x 2,45 m por dentro, forro a 2,42, no fundo do lote. Metros, Y para cima. Origem no chão, canto esquerdo de quem entra; a parede da frente vai até +Z 0,15. Normal em **OpenGL**, textura seca. As fotos saíram do Blender **só com estes arquivos**. **Não abri na Unreal.**

| Arquivo | O que é | Como entra |
|---|---|---|
| `casca` | paredes, fachada, forro de PVC, chão de caquinho (cada caco é malha), janela | Nanite, menos o vidro |
| `moveis` | estante de esmalte, paleta na parede, mesa, bancada, quadro, espelho | Nanite; `M_pn_espelho` precisa de reflexo |
| `mexem` | porta de alumínio | pivô na dobradiça; abre 88 graus para dentro |
| `solto_coisas` | 56 malhas, 293 unidades; os vidros de esmalte são 26 malhas repetidas | **instância**; o lugar está em `soltos` |

- Mesmo formato de `casa.json` de `prontos/palmeiral`, mas uma versão só: `antes` e `depois` são iguais.
- **Nomes:** `M_pn_` e `T_pn_`. Só a casca do rolo (`T_pm_rolo_*`) é a mesma do sobrado 14: não importe duas vezes.
- **Tecido:** `tecidos` no `casa.json`. O vermelho do vértice é o que está preso; não multiplique pela cor.
- **Luz:** `anel` e `cabine` acendem e apagam. `quintal` é provisória.
- **Esconderijo:** no pote PRAIA.
- **Conferência (`confere.py`):** 329 corpos, 52.554 pares, 0 travessias, 0 sem apoio. Porta abre inteira; 60 cm até a cliente e a bancada; **até a poltrona do pé peço só 45 cm**, a sala é estreita.
- **Falta:** o quintal da Nair, o telhado da edícula e o encaixe no lote da casa 16.

Tudo modelado e pintado por nós; letras OFL. Refazer: `campo/palmeiral/blender/edicula.py`, com `CASA=edicula CASA_DIR=/tmp/n/ CASA_SAI=palmeiral-nair`.
