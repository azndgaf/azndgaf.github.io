# Rádios: três logos e oito visores
Comece por `tres-logos.jpg` e abra `visores.html` (funciona sem internet). Risco dos nomes em `NOMES.md`.

## Logos, em `vetor/`
| Rádio | De onde nasce |
|---|---|
| **Subsolo** | A rua é a laje; o nome fica pendurado embaixo. O S engorda para baixo, onde está o grave. O segundo S cai fora do lugar, como a batida que atrasa. |
| **Zero a Cem** | O zero é a marca que o carro deixou girando no asfalto. A palavra ganha tamanho e inclinação do Z ao M, e a borracha embaixo engrossa junto. |
| **Última Antena** | Uma escada vista de baixo faz o A. Só tem degrau da metade para cima, porque a Noa nunca explica como subiu. No fim, a luz vermelha, que também é o pingo do i. |

Cada um tem `simbolo`, `simbolo-pequeno` (menos detalhe, para até uns 40 px), `nome`, `junto`, `uma-cor-preto` e `cartaz` A2. Letra em contorno.

## Visores
| Modelo | Época | Medida |
|---|---|---|
| ponteiro | fita, anos 80 | 1024 × 200 |
| cristal | toca-fita digital, anos 90 | 1024 × 200 |
| pontos, bala, túnel | Japão, 2001 a 2003 | 1024 × 200 |
| central | multimídia sem marca, 2009 | 1024 × 546 |
| fabrica | multimídia de fábrica, 2014 em diante | 1024 × 546 |
| cartaz | tela atual, na cor da estação | 1024 × 546 |

**PARA CARROS:** mesma medida de `carros/texturas/tela/radio_2000` e `multimidia_2014`. Parado: `telas/*.webp`. Vivo: `gera/visor.js`, `desenha(ctx, modelo, cor, estacao, t)`. São oito cores; `cartaz` não usa cor de luz. O espectro é encenado, não ouve a música. Não mexi nos seus arquivos.

**Frequências são proposta:** 87,6, 100,0 e 107,8, e as dos botões. Terminam em número par, que as FMs brasileiras não usam, para não cair em cima de rádio real. A 101,7 do visor de hoje é de uma rádio de verdade em São Paulo: vale trocar.

**Não provado:** nada foi visto dentro de um carro, no jogo ou na Unreal. O japonês é curto (graves, no ar, velocidade máxima, transmissão da madrugada, volume, a seguir) e ninguém que lê conferiu.

Fontes OFL. DotGothic16 está em `gera/`. Refazer: `entrega.py`, `pagina.py`, `foto.py exporta`.
