# Cabelo dos escolhidos: DELA 3 e DELE 1, seco e úmido

Fotos em `fotos/` (a primeira de cada tira está no ângulo de `os-dois-escolhidos.jpg`).

| Arquivo | O que é |
|---|---|
| `ombro_seco.abc`, `ombro_umido.abc` | **Ela.** Quase preto, no ombro, onda solta, franja de lado cobrindo a testa em diagonal, raiz cheia, camadas e fio solto. 44 mil fios |
| `meio_seco.abc`, `meio_umido.abc` | **Ele.** Risca quase no meio, mecha caindo na testa e na têmpora, lado para trás por cima da orelha, pontas viradas, nuca comprida. Castanho. 47 mil fios |

Seco e úmido usam as mesmas guias: troque um pelo outro na chuva.

## Pôr na cabeça (mudou às 21h30: já vem na medida)
Os quatro foram refeitos sobre `campo/gente/cranio_Ele.json` e `cranio_Ela.json` e gravados **no espaço da malha do MetaHuman**, em cm.
1. Reimporte com rotação 0 e **escala 1. Não use mais a conta de escala.** Posição 0,0,0, a mesma origem da malha da cabeça. Se sair virado para trás, gire 180 no Z: o json não diz o sinal da frente e eu supus +Y.
2. Faça o *Groom Binding* na malha que você mediu.

| | tamanho contra a minha base | raiz fora do couro medido (metade / 95% dos fios) |
|---|---|---|
| Ela | 1,00 largura, 1,01 altura, 0,97 fundo | 0,5 mm / 2,0 mm |
| Ele | 1,09 largura, 1,09 altura, 1,06 fundo | 0,6 mm / 2,5 mm |

O medidor chutava a altura do olho; corrigi pelo perfil do rosto. Se a linha do cabelo ficar alta ou baixa na testa, me diga quantos milímetros. As fotos são da minha base, antes desse ajuste. O teste contra a roupa também foi feito nela: confira gola e ombro.

## Material
| | melanina | vermelho | rugosidade seco / úmido |
|---|---|---|---|
| Ela | 0,95 | 0,25 | 0,30 / 0,17 |
| Ele | 0,72 | 0,45 | 0,34 / 0,20 |

Escureça o couro debaixo do cabelo uns 50%, senão a risca aparece branca. No úmido, cor 20% mais escura.

**Ainda não:** nada testado na Unreal, nem o custo na placa. Couro do Human Base Meshes 1.4.1 (CC0).
