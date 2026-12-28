# Folha de árvore: frente, verso e luz atravessando

Ver, com botão de antes e depois: `folha/ver.html`. Fotos: `antes-depois.webp`, `noite-chuva.webp`.

```js
import { vesteFolha } from './letreiros/folha/folha.js';
await vesteFolha(THREE, obra);   // uma vez, antes do obra.aquece()
```

Entra no material de recorte da Obra (tipo 8, quadro de folhas do atlas). Mesmos triângulos e chamadas; uma textura a mais, de 1024. Placas, cartazes e gradil não mudam. Se o texto `obra(oV, oD, oNw);` mudar, avisa no console e não entra.

| Arquivo | Conteúdo |
|---|---|
| `folhas_cor.webp` | cor da face que aparece, com verso (16%), broto claro e folha velha |
| `folhas_alfa.webp` | recorte, quatro espécies, mesmo lugar do atlas da Obra |
| `folhas_det.webp` | R e G: inclinação da folha; B: quanto a luz atravessa (nervura e folha sobreposta passam menos) |

| Valor linear usado | R | G | B |
|---|---|---|---|
| face de cima, média do atlas | 0,050 | 0,081 | 0,025 |
| multiplicador no sombreador | 0,70 | 0,64 | 0,52 |
| verso | 0,068 | 0,105 | 0,042 |
| luz que atravessa | 0,052 | 0,092 | 0,014 |

Aspereza 0,58 em cima, 0,82 no verso, 0,50 molhada. Os valores são **estimados e ajustados no olho**; não medi folha real.

**Por que era verde-limão:** a folha tinha um brilho próprio, igual dos dois lados e sem olhar para o sol. Saiu. Agora ela acende só quando o sol está atrás, e o miolo da copa escurece pela oclusão que a Obra já calcula.

`vesteFolha(THREE, obra, { passa, tinta, inclina, brilho })` ou `.ajusta({ ... })` muda ao vivo: `passa` 0 a 2, luz que atravessa; `tinta` 0 a 1, quanto a cor de cada árvore pesa.

Refazer o atlas: `python3 ferramentas/folha.py`.

**Custo:** no renderizador de processador, sem placa de vídeo, o quadro ficou 12% mais lento embaixo da árvore e 22% mais lento com a cara na copa. Na RTX 2060 não medi. Também não testei junto com a luz assada da Luz.
