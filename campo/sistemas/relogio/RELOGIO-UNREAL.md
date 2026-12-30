# O relógio do dia e do clima na Unreal
Passo 10 da `VOLTA-1.md`. Regra em `relogio.js`, pelas leis de `campo/unreal/LUZ-24H.md`. **Testado só fora da Unreal.** As dez luzes de `horas.json` voltam iguais, e nada salta entre elas.

## Números
| O quê | Valor |
|---|---|
| Uma hora do jogo | 2 min de verdade; o dia inteiro dá uns 52 |
| Hora azul (sol de -6° a -1°) e amanhecer | relógio a 40% |
| Mudança de clima | 3 a 5 min de verdade, sorteado por dia; **50 s só na volta 1** |
| Poste | liga com o céu abaixo de 1.500 lux, apaga acima de 2.500; atraso de 0 a 40 s por poste, rampa de 1,5 s |
| Chão | molha em 30 s no temporal; garoa para em 0,75; seca em 20 a 60 min do jogo |
| **Chuva só para ao ar livre** | 6 s seguidos sem teto. O dia corre também dentro da loja |
| **O sol espera por ele** | com a chuva segurada, o sol não desce de 12° (até 1h15 do jogo). Na rua, espera 110 s e alcança a hora aos poucos |
| Chão no sol depois da chuva | quase não seca até o sol abrir inteiro |
| Volta 1 | 29/12, 17h15, temporal; chuva sai às 17h37; noite uns 6 min depois do começo |

Atrasos e chance de chuva são **estimados**. Guarde a hora do relógio e a hora do sol em duas variáveis.

## Passo a passo
1. **`DT_Luz`**: importe `luz-tabela.csv` como *Data Table*, com a estrutura `S_Luz` (Clima em Name, o resto em Float). São 23 alturas de sol para cada um dos 5 climas.
2. **`MPC_Clima`** (*Material Parameter Collection*): `Molhado`, `Chuva`, `Nuvem`, `LuzAcesa`. Se `Hora.LuzAcesa` já existe, use a que existe.
3. **`BP_Relogio`**, um só no mapa. Variáveis: Hora, DiaDoAno, ClimaAtual, Pesos (*Map* de Name para Float), Molhado, SegurandoChuva, TempoFora, Roteiro.
4. **Sol:** ligue o plugin *Sun Position Calculator*: latitude -23,557, longitude -46,66, fuso -3. O resultado é azimute do norte; **yaw = azimute - 135, pitch = -altura**. Arredonde os dois para 0,1°, para a sombra não ferver. Confira com `sol-por-hora.csv`.
5. **Função `LuzDoClima`** (clima, altura): ache as duas linhas em volta da altura. Lux: misture o logaritmo. Kelvin: misture 1/K. O resto: *Lerp*. Se um dos dois lux for zero, *Lerp* simples.
6. **`Tick`**: anda a hora; sobe o peso do clima atual e desce os outros (`DeltaSeconds / Rampa`), divide pela soma; chama a função para cada peso acima de zero e mistura do mesmo jeito. **O sol, entre climas, é *Lerp* simples.**
7. **Aplica:** *Directional Light* (lux, temperatura, rotação); *Sky Light* em tempo real; *Exponential Height Fog* (`Nevoa`); *Post Process* com exposição mínima e máxima em `EvMin` e `EvMax`; nuvem, molhado e chuva no `MPC_Clima`; Niagara da chuva pelo valor de `Chuva`. **Abaixo de 0° desligue a sombra do sol.**
8. **Ao ar livre:** a cada 0,25 s, *Line Trace* de 40 m para cima da cabeça. Bateu em algo: tem teto. O toldo conta como teto.
9. **Postes:** cada um guarda um atraso sorteado pela posição. O relógio só avisa (*Event Dispatcher*): `PostesAcendem`, `PostesApagam`, `LetreirosAcendem`, `VemChuva`, `ParouDeChover`.
10. **Lâmpada não muda de força** com a hora (lei 3). Muda só a exposição.
11. **Teclas de 1 a 0:** travam a luz da linha em `horas.json`, sem mistura. Tire antes de publicar.

## Só o PC pode confirmar
- [ ] `CeuLux` é a luz do céu no chão. Se a *Sky Light* captura a *Sky Atmosphere*, ela já traz a dela: acerte **um** multiplicador na `manha` e use nas dez.
- [ ] As dez, na câmera da folha, ao lado de `dez-luzes.jpg`.
- [ ] A volta 1: saindo da loja, a chuva para à vista do jogador, e o sol entra com o chão molhado.
- [ ] Um dia em 60 s de vídeo: nenhum pisca, a sombra não ferve.
- [ ] Céu, nuvem e névoa em até 2 ms.
