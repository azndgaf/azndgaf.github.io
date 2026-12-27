# Gente ao longe: ninguém flutua, menos pessoas

Queixa do Victor (27/12, 20:42): "até renderizarem próximas de mim as pessoas vêm flutuando, isso não pode acontecer; não importa a distância, a pessoa deve ter um caminhar natural; diminua a quantidade de NPCs para carregar melhor".

## Causa, lida no código da v53
`js/people.js`: só **8** pessoas por quadro têm esqueleto (`MAXPELE = 8`), e só até 34 m (`PERTO`). Todas as outras, mesmo a 10 m, são uma foto parada do avatar que desliza; o "passo" é subir e descer 3,5 cm e espelhar a imagem. É isso que parece flutuar.

## O que fazer
1. **Caminhada gravada em textura** (vertex animation texture): para cada avatar, uma versão leve de 1.200 a 1.800 triângulos com o ciclo de andar, andar depressa, correr, parado e falando ao celular assados em textura, animada no shader, desenhada por instância. Sem esqueleto na CPU.
2. **Degraus**: até 12 m, avatar completo com esqueleto (até 16 pessoas); de 12 a 120 m, versão leve animada; de 120 a 300 m, a mesma com 300 a 500 triângulos ou figura de 8 quadros do ciclo em 8 direções. Nunca uma foto parada em quem anda.
3. **Pé no chão**: a fase do ciclo vem dos metros andados divididos pelo comprimento do passo daquela pessoa, não do relógio. Parou, a perna para. Mesma fase nos dois degraus na hora da troca, com troca pontilhada de 0,3 s.
4. **Menos gente**: máximo de 900 para **300** no trecho em volta do jogador, e no máximo 160 na frente da câmera; o resto da vida vem das concentrações de `vida-na-rua.md`.
5. Quem entra na rua entra andando de uma porta, esquina ou estação, nunca surge na calçada.

## Critério de pronto
- Escorregão do pé de apoio menor que 3 cm por passo, medido em 20 pessoas a 8, 30, 80 e 150 m.
- Vídeo de 10 s de uma pessoa vindo de 200 m até 3 m: nenhum quadro com a perna parada enquanto o corpo anda, nenhuma troca visível.
- Triângulos e chamadas iguais ou menores que os da v53. Carga menor.
- Página `?teste=gente&dist=80`.
