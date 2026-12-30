# A luz da cidade, em qualquer hora e qualquer tempo
Victor, 29/12, 20h32: "acho que você ainda pode estudar mais sobre iluminação, em todas as condições climáticas e horas do dia. O negócio tem que ser LINDO mesmo."
**Alvo:** `prontos/luz/dez-luzes.jpg`: a mesma rua, a mesma câmera, dez luzes. Números em `prontos/luz/horas.json` e `sol-por-hora.csv`. Provado no Blender com os nossos arquivos, **não na Unreal**.

## Dez leis
1. **O sol é o de São Paulo.** Em dezembro ele nasce de frente para a Quitanda, por cima dos prédios do outro lado, passa quase a pino e some às 19h. Em junho, de manhã, entra pelo lado do centro e sobe a Augusta inteira até a Paulista, raspando as fachadas e rasgando cada textura. Ninguém gira o sol no olho: usa a tabela.
2. **A rua é um corredor.** Prédio alto dos dois lados: o chão só pega sol umas horas por dia. Sombra azul embaixo e topo dourado em cima **é** o fim de tarde daqui.
3. **A lâmpada não muda; quem muda é o olho.** Poste, letreiro e vitrine têm a mesma força o dia inteiro. De dia somem porque o sol é milhares de vezes mais forte. Muda só a exposição, na faixa `ev100` de cada luz.
4. **Hora azul é a mais bonita da cidade,** e dura uns 15 minutos: céu e lâmpada empatam. O relógio do jogo **anda mais devagar** nela e no amanhecer.
5. **Depois da chuva é a segunda.** Chão espelho, ar lavado, sol baixo entrando por baixo da nuvem. Todo temporal do jogo termina nela, se for de dia.
6. **Nublado não é cinza chapado.** Luz de cima, sombra só embaixo das coisas, cor de tinta mais viva que no sol. É a melhor luz para ver pele e fachada.
7. **Temporal escurece antes de molhar.** Três minutos antes: vento, céu de chumbo com uma fresta clara no horizonte, letreiro acendendo. Só depois cai.
8. **Garoa é ar, não gota.** Halo pequeno em cada lâmpada, fundo sumindo a 80 m, preto ainda preto perto da câmera.
9. **Seco e molhado são materiais diferentes.** Molhado escurece asfalto, reboco e tijolo e dá brilho; azulejo, vidro e lata quase não mudam. Seca de cima para baixo e do meio da faixa para a sarjeta, em uns 20 minutos do jogo; a poça é a última.
10. **Nada pisca.** Toda passagem é uma rampa: clima em 3 a 5 minutos, poste acende em 1,5 s, um por um, com alguns atrasados.

## Na Unreal, em ordem
| | O que | Como |
|---|---|---|
| 1 | Céu | *Sky Atmosphere* com a *Directional Light* em lux e o pitch e yaw da tabela; *Sky Light* em tempo real, atualizando em fatias |
| 2 | Nuvem | **casca com textura em movimento**, com lado claro e lado escuro pela direção do sol. *Volumetric Cloud* só se a medida deixar (até 1 ms) |
| 3 | Exposição | manual por faixa: mínimo e máximo em `ev100`, passagem de 1,5 s. Dentro de loja, volume próprio |
| 4 | Molhado | um número só, de 0 a 1, num *Material Parameter Collection*: escurece quem absorve, baixa a rugosidade, liga poça e anel |
| 5 | Névoa | *Exponential Height Fog* com `nevoa_densidade`; volumétrica só à noite, na garoa e no temporal |
| 6 | Sombra do sol | *Virtual Shadow Maps*; o sol anda em passos de 0,1 grau, para a sombra não ferver |
| 7 | Guardar | uma linha por luz numa *Data Table*, e uma mistura entre duas linhas. Teclas de teste de 1 a 0 para o Victor passear pelas dez |

**Orçamento:** céu, nuvem e névoa em até 2 ms somados. **De dia a RTX folga** (poucas lâmpadas com sombra); a conta apertada é a da noite de chuva, que já temos.
**Texturas:** as da rua vieram pintadas molhadas. Até chegarem as secas, seque no material: cor vezes 2 e rugosidade mínima 0,75 no chão. Daqui em diante **toda textura nova vem seca**.

## Prova
As dez, na câmera da folha, com a hora escrita embaixo, e um vídeo curto do dia inteiro passando em 60 segundos. Régua: `ferramentas/regua.py`. Se alguma das dez não servir de capa, ela não está pronta.

**De onde vêm os números:** lux do céu e do sol pela tabela de luz do dia da Wikipédia; contraste entre sol e sombra e a ordem "exposição primeiro, luz depois" pelo artigo de iluminação do 80 Level; posição do sol calculada por nós (fórmula da NOAA). Cores das nuvens, força da névoa e faixas de exposição são escolha nossa.
