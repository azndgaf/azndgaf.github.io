# Pegar e arremessar quase tudo (Victor, 29/12, 3h29)
> "um botão que permita segurar quase qualquer objeto do mapa, contanto que faça sentido um humano carregar, com peso, e uma força de arremesso que varia, como um humano. Animação bonita. Maçã é diferente de monitor. Duas mãos, principalmente para armas. E trocar de mão."

**Entra depois da ORDEM 5.** Não monte versão feia: sem animação boa, não aparece.

## A conta
O braço tem energia quase fixa; o objeto divide essa energia com o próprio braço. Por isso coisa leve não sai muito mais rápido, e coisa pesada sai devagar.
`v = raiz( 2 × 185 / (massa + 0,62) )` em m/s. Com as duas mãos, × 0,72; acima de 15 kg, × 0,75 outra vez; teto de 24 m/s.
Confere com medida real: num estudo de arremesso (Cross, 2004), 60 vezes mais massa deu só 2,4 vezes menos velocidade; a nossa conta dá 2,44 na mesma faixa. Os 185 J são estimativa para adulto comum, sem treino.

| Objeto | kg | Mãos | Sai a | Vai até |
|---|---|---|---|---|
| maçã | 0,18 | 1 | 77 km/h | 37 m |
| lata cheia | 0,37 | 1 | 70 | 32 m |
| teclado | 0,8 | 1 | 58 | 19 m |
| garrafa cheia | 1,1 | 1 | 53 | 20 m |
| tijolo | 2,2 | 1 | 41 | 14 m |
| saco de lixo | 4 | 1 | 32 | 8 m |
| cadeira de plástico | 2,4 | 2 | 29 | 6 m |
| monitor | 4,5 | 2 | 22 | 5 m |
| caixote cheio | 12 | 2 | 14 | 2 m |
| botijão cheio | 27 | 2 | 7 | 1 m, quase só solta |

**Limites:** até 3 kg e cabe na mão: uma mão. Até 25 kg: duas. De 25 a 40: arrasta ou levanta com esforço, sem correr. Acima: só empurra. Ela e ele têm forças diferentes por corpo, não por regra: um número por personagem.

## Como parece
- **Quatro jeitos, escolhidos pelo peso e pelo tamanho:** (a) por cima do ombro, até 1,5 kg, o corpo gira e o pé da frente entra; (b) de lado, braço estendido, 1,5 a 5 kg com alça; (c) **duas mãos do peito**, volumosos; (d) **balanço de baixo com as duas**, pesados: agacha, balança uma vez, solta e dá um passo para não cair.
- **O peso aparece antes:** demora mais para levantar (0,25 s a maçã, 1,4 s o botijão), o tronco compensa para o outro lado, o passo encurta, a respiração muda.
- **Mão no lugar certo:** cada objeto tem 1 ou 2 pontos de pega; dedo fecha até encostar. Nunca flutua, nunca atravessa.
- **Segura o botão para carregar o braço** (até 0,7 s), solta e vai. Toque curto: larga ou joga de leve. **A curva da mira é a física de verdade**, com ar.
- **Girou na mão, gira no ar.** Chega e quebra, amassa ou quica pelo material (os 12 sons aprovados). A dor em quem leva é massa × velocidade: maçã incomoda, tijolo derruba. **Criança nunca é alvo:** a mira não trava, e o que chega nela perde a força.

## Mãos
- **Cada mão é livre.** Esquerda segura a sacola, direita abre a porta. Toda ação tem três versões: duas livres, só a direita, só a esquerda.
- **Arma longa é sempre com as duas**; com uma ocupada, atira mal e recarrega devagar. Pistola: duas por padrão, uma se a outra estiver cheia.
- **Trocar de mão:** um toque, 0,35 s, o objeto passa na frente do corpo e a câmera muda de ombro junto. Vale para arma, garrafa, celular, sacola.
- Pegou coisa grande com arma na mão: a arma vai para o ombro ou a cintura primeiro, à vista.

## De onde vem o movimento
Captura de verdade (Mixamo, baixada pelo Victor, **só na pasta local**, nunca no GitHub) + IK nas mãos. Sem captura, espera.
