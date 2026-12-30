# Cabelo dos escolhidos: DELA 3 e DELE 1, seco e úmido

Fotos em `fotos/` (a primeira de cada tira está no ângulo de `os-dois-escolhidos.jpg`).

| Arquivo | O que é |
|---|---|
| `ombro_seco.abc`, `ombro_umido.abc` | **Ela.** Quase preto, no ombro, onda solta, franja de lado cobrindo a testa em diagonal, raiz cheia, camadas e fio solto. 44 mil fios |
| `meio_seco.abc`, `meio_umido.abc` | **Ele.** Risca quase no meio, mecha caindo na testa e na têmpora, lado para trás por cima da orelha, pontas viradas, nuca comprida. Castanho. 47 mil fios |

Seco e úmido usam as mesmas guias: troque um pelo outro na chuva.

## Pôr na cabeça (mudou às 22h: medida nova, com o osso do olho)
Os quatro foram refeitos sobre `campo/gente/cranio_DELE_1.json` e `cranio_DELA_3.json` e gravados **no espaço da malha do MetaHuman**, em cm.
1. Reimporte com rotação 0 e **escala 1. Não use mais 1,137 e 1,114, nem empurre à mão.** Posição 0,0,0, a mesma origem da malha da cabeça. Se sair virado para trás, gire 180 no Z: o json não diz o sinal da frente e eu supus +Y.
2. Faça o *Groom Binding* na malha que você mediu.

| | tamanho contra a minha base | raiz fora do couro medido (metade / 95% dos fios) |
|---|---|---|
| Ela | 0,97 largura, 0,97 altura, 0,97 fundo | 0,5 mm / 1,8 mm |
| Ele | 1,06 largura, 1,00 altura, 1,05 fundo | 0,5 mm / 1,9 mm |

A altura e o lugar do olho agora são os medidos no osso. Se a linha do cabelo ficar alta ou baixa na testa, me diga quantos milímetros. As fotos são da minha base, antes desse ajuste. O teste contra a roupa também foi feito nela: confira gola e ombro.

## Material
| | melanina | vermelho | rugosidade seco / úmido |
|---|---|---|---|
| Ela | 0,95 | 0,25 | 0,30 / 0,17 |
| Ele | 0,72 | 0,45 | 0,34 / 0,20 |

Escureça o couro debaixo do cabelo uns 50%, senão a risca aparece branca. No úmido, cor 20% mais escura.

**Ainda não:** nada testado na Unreal, nem o custo na placa. Couro do Human Base Meshes 1.4.1 (CC0).
