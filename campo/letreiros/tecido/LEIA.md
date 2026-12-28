# Tramas de roupa

Ver, com botão de trama e de chuva: `tecido/ver.html`. Fotos: `antes-depois.webp`.

```js
import { carregaTramas, vesteTrama, materialTecido } from '../letreiros/tecido/tecido.js';
await carregaTramas(THREE);                          // uma vez: 3 texturas para o jogo inteiro
vestePessoa(raiz, base, nome);                       // o da Gente, sem mudar nada
await vesteTrama(THREE, raiz, ficha, { chuva });     // chuva: o { value } do jogo.js da Gente
materialTecido(THREE, 'moletom', { color: '#444' }); // peça avulsa, malha em metros
```

Não usa UV: mede a roupa em repouso, em centímetros. Na manga o fio acompanha o braço, e a troca de direção cai na costura do ombro. A cor continua a da ficha; a trama só varia em volta dela.

| `_PANO` | Trama | Quadro | Fios ou pontos por cm | Uso |
|---|---|---|---|---|
| 0 | `jeans` | 2 cm | 24 x 16 | sarja 3x1, subindo para a direita |
| 1 | `popeline` | 1 cm | 48 x 28 | camisa, algodão liso |
| 2 | `malha` | 2 cm | 14 x 19 | camiseta |
| 3 | `moletom` | 3 cm | 11 x 14 | lado de fora |
| 4 | `ribana` | 2 cm | 12 x 16 | punho, barra, gola |
| 5 | `flanelado` | 4 cm | não se aplica | avesso do moletom, forro do capuz |
| 6 | `couro` | 8 cm | não se aplica | couro sintético |
| 7 | `linho` | 3 cm | 18 x 16 | linho, fio irregular com nó |

A contagem do jeans segue a construção publicada para 14,5 oz (60 a 64 fios por polegada no comprimento, 38 a 42 na largura). As outras são valores comuns do tecido, **sem amostra medida**. A escala do couro é estimada pelo tamanho do grão.

**Qual trama em cada peça:** se a malha trouxer o atributo por vértice `_PANO` (número acima, -1 sem trama), ele manda. Sem ele, o código descobre pela cor de `ficha.cores`, peça por peça. Acertou na Marina e no Nelson, mas não separa punho e gola: para a ribana é preciso o `_PANO`.

**Arquivos:** `tex/<trama>_det.webp` tem relevo em R e G (y para cima) e aspereza em B. `tex/<trama>_cor.webp` tem o claro do fio em R (128 é neutro), o segundo fio em G e a altura em B. `tex/tramas.json` tem as medidas.

**Custo:** nenhuma chamada a mais; de 2 a 5 leituras de textura por ponto de perto, 1 ou nenhuma quando o fio fica menor que o pixel. Cerca de 20 MB de memória de vídeo no total, para todas as pessoas. Quadros por segundo não medidos aqui.

Refazer: `python3 ferramentas/trama.py`.

## Nas pessoas que já estão no jogo
`node campo/letreiros/tecido/ligar-roupa.mjs PASTA/paulista` (`--confere` só testa; `?trama=nao` desliga). Mexe só em `people.js` e cria `js/tecido/`. Vale para a versão completa, de perto. `tex/pessoas_tecido.png` diz o que é pele, camisa e calça nas 79 pessoas; quem gera é `ferramentas/mascara_gente.py`. Soma 4 texturas ao corpo (perto de 11, pelo código). Quadros em placa: não medi.
