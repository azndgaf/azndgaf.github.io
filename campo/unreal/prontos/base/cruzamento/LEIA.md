# Base: cruzamento da Augusta com a Paulista
**x 524 a 626, z -98 a 24.** Passo 1 da `ESTEIRA.md`: dá para andar e dirigir. **Não é foto de entrega.** `foto.jpg` é do Blender, com estes arquivos mais o `exporta/obra`. **Não abri na Unreal.**

Metros, Y para cima, origem (570, 0, 20), a mesma de `exporta/obra`. As texturas são as de lá, por caminho relativo: **não mova a pasta**. A cor da parede está na cor de vértice.

| Arquivo | O que é | Como entra |
|---|---|---|
| `chao` | pista, guia, rampa, calçada, canteiro com ciclovia, faixa tátil | Nanite, colisão complexa |
| `pintura` | faixas de pedestre, retenção, divisão, ônibus, ciclovia no cruzamento; 6 mm acima | sem colisão |
| `predios` | as duas esquinas dos Jardins e quatro vizinhos | Nanite |
| `salas` | o cômodo atrás de cada vidro: piso, teto, parede, cortina, balcão | Nanite |
| `vidro` | vidro escuro. `_baixo` até 16 m, `_alto` acima | translúcido, sem Nanite |
| `rua` | poste, semáforo, relógio, banca, árvore, lixeira, placa, totem, tapume | Nanite, menos `M_recorte_*` |
| `longe`, `longe_vidro` | 15 prédios do fundo, simples | Nanite; o vidro, translúcido |
| `colisao` | uma caixa por prédio e por peça, nome `UCX_` | só colisão, invisível |
| `bloco.json` | posição de cada peça, caixas e luzes, já na origem dos glTF | dados |

## Some e entra
- **Não some nada** de `exporta/obra`. As duas esquinas do lado do centro, `p1712` e `i1693`, já estão no `40_predios`.
- **Entram todos os arquivos daqui.** O chão encosta no `40_chao` em z = 24.
- **Mudou desde a primeira versão, reimporte tudo:** o `longe` ficou menor, porque a Paulista até x 200 já tem os blocos dela, e entrou o prédio `b2181`.
- **`tapume_*` some** quando a avenida abrir para a Consolação, depois de x 626.
- **Peça melhor já existe** em `exporta/rua` para `poste`, `semaforo`, `banca`, `lixeira` e `arvore`. Troque pela posição em `bloco.json`, em `pecas`. Antes meçam: a árvore é a mais cara.

## Medida
- **Cota do GeoSampa:** o eixo da Paulista fica **55 cm acima** da Augusta em z 24; depois a rua cai para os Jardins. A avenida entorta 0,85 grau e o eixo dela aqui passa em z -3,2, não em zero.
- **Prova** (`campo/cidade/dados/base-prova.txt`): 37 rotas de carro e a pé na malha exportada, daqui até x 200. **Zero buraco, maior degrau 6,1 mm**, na borda de tampa de ferro. Mais 51 mil pontos de chão varridos fora dos prédios, nenhum vazio.
- **723 mil triângulos**, 181 mil deles no fundo.

## O que falta, e de quem é
- **Materiais:** remendo, poça, sarjeta e desgaste da faixa. Aqui a pista é lisa, sem o caimento fino da sarjeta.
- **Escada do metrô:** só há o totem. O buraco da escada não foi feito.
- **Semáforo:** os três focos vêm acesos; quem liga a fase é a Unreal.
- **Posição no olho, não medida:** semáforo, relógio, banca, lixeira e placa. Árvore, poste de luz, guia e faixas da Paulista são do mapa.

## Licença
Guia, calçada, árvore, poste e cota: GeoSampa / Prefeitura de São Paulo, **CC BY-SA 4.0**. Contorno e altura dos prédios: © colaboradores do OpenStreetMap, **ODbL 1.0**. Fachada, loja e cor: nossas. Texturas: `exporta/obra/CREDITOS.md`. Não usei o `campo/paulista.json`, que veio do Street View.
