# Marcas leves: uma por folha, força regulável

Foto: `../../fotos/marcas-leves.jpg`. Linha de cima: força padrão. Linha de baixo: 1,0, só para ver o que há na folha.

| Folha | O que é | Forca padrão | Teto |
|---|---|---|---|
| `sarda_leve_frente.png` | sarda no dorso do nariz e na maçã, sem repetir | **0,25** | 0,45 |
| `sol_nariz_frente.png` | rosado de sol no nariz, um sopro na maçã | **0,25** | 0,40 |
| `cicatriz_pequena_cor/_normal/_sem_pelo.png` | risco de 1,1 cm, sem ponto; carimbo de 2 x 1 cm | **0,50** | 0,80 |
| `pinta.png` | pinta de 1,7 mm; carimbo de 0,5 x 0,5 cm | **0,60** | 1 |

- `cor final = lerp(pele, folha.rgb, folha.a x Forca)`. Na normal da cicatriz (OpenGL: *Flip Green Channel*), multiplique XY por Forca.
- As duas `_frente` assentam com a mesma conta de posição do `../LEIA.md`.
- `_sem_pelo` (branco = tem pelo) abre a falha na sobrancelha e **não** depende da Forca.
- **Ele:** cicatriz + sol. **Ela:** sarda **ou** pinta (na maçã ou perto da boca). Nada além disso.

**Não testei na Unreal.** Feito por conta, sem foto de ninguém.
