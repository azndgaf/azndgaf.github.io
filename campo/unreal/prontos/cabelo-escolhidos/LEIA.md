# Cabelo dos escolhidos: DELA 3 e DELE 1, seco e úmido

Fotos em `fotos/` (a primeira de cada tira está no ângulo de `os-dois-escolhidos.jpg`).

| Arquivo | O que é |
|---|---|
| `ombro_seco.abc`, `ombro_umido.abc` | **Ela.** Quase preto, no ombro, onda solta, franja de lado cobrindo a testa em diagonal, raiz cheia, camadas e fio solto. 44 mil fios |
| `meio_seco.abc`, `meio_umido.abc` | **Ele.** Risca quase no meio, mecha caindo na testa e na têmpora, lado para trás por cima da orelha, pontas viradas, nuca comprida. Castanho. 47 mil fios |

Seco e úmido usam as mesmas guias: troque um pelo outro na chuva.

## Pôr na cabeça
1. Importar com rotação 0 e escala 1 (cm; x lado, y frente, z alto; origem no meio dos olhos). Grupo `cabelo` e grupo `solto` (fio fino, sem sombra se pesar).
2. **Já:** escala do groom = largura do crânio acima da orelha dividida por **13,3 (ela)** ou **15,0 (ele)**, em cm; depois *Groom Binding*.
3. **Exato:** rode `../cabelo-gente/mede_cranio.py` em DELA 3 e DELE 1 e ponha os `.json` em `campo/gente/`. Eu refaço os quatro sobre a medida. Testei com um crânio inventado, maior: a raiz ficou a 0,5 mm do couro, contra 3,3 mm sem o ajuste.

## Material
| | melanina | vermelho | rugosidade seco / úmido |
|---|---|---|---|
| Ela | 0,95 | 0,25 | 0,30 / 0,17 |
| Ele | 0,72 | 0,45 | 0,34 / 0,20 |

Escureça o couro debaixo do cabelo uns 50%, senão a risca aparece branca. No úmido, cor 20% mais escura.

**Ainda não:** nada testado na Unreal, nem o custo na placa. Couro do Human Base Meshes 1.4.1 (CC0).
