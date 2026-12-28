# Abertura ao vivo
Roda dentro do jogo, na resolução da tela, com a luz, os carros e a gente do jogo. Prancha: `planos/prancha.jpg`.

**Ligar:** `node campo/marca/ligar-abertura.mjs PASTA/paulista`, depois do `ligar-interface`. Aparece em `?abertura=nova`; `--padrao` liga para toda placa dedicada. Placa integrada e celular ficam com o vídeo de hoje. `?versao=chuva`, `seca` ou `fimdetarde` escolhe a versão; sem isso, sorteia, e nunca repete a última.

| s do tema | Plano | Câmera: um movimento só | O que acontece |
|---|---|---|---|
| 0 a 6,4 | Neblina | desce | Paulista de madrugada |
| 6,4 a 11,9 | Barreira | anda de lado, rente ao chão | **Asen Studios** se escreve no concreto |
| 11,9 a 17,05 | Padaria | chega perto | **São Paulo** se escreve na porta de aço; três batidas antes do corte, a porta sobe |
| 17,05 a 25,35 | A lata | filme da Direção, de 2,65 s em diante | os créditos ficam só no rótulo |
| 25,35 a 29,3 | Augusta | segue o Lampião, que abre distância | a música entra |
| 29,3 a 33,2 | Volante | presa no carro, chega um palmo | giroflex no espelho |
| 33,2 a 37,2 | Vultos | acompanha de lado | dois passam o muro da casa `e16`, Rua Jatobá-Mirim |
| 37,2 a 45 | Título | chega devagar | silêncio; as balas caem de pé |

Os cortes caem na batida (76 por minuto, medida por conta), menos o de 17,05, que é a queda da lata. Cada corte tem três quadros pretos, para sombra, reflexo e exposição assentarem sem aparecer.

## Onde mexer
- `cinema/planos.js`: tempos, lugar, lente, foco, hora e clima de cada plano e das três versões. `chave` escurece ou clareia um plano.
- `cinema/som.js`: a lista `ROTEIRO` diz arquivo, instante e volume. É do Som. Arquivos em `cinema/sons/`, copiados de `campo/som`.
- `cinema/pecas.js`: pixo que se escreve, barreira, porta, vapor, letras e balas. `cinema/cinema.js`: carga, ensaio, relógio, Pular e a volta ao menu.
- `pixo/`, gerador `ferramentas/abertura/pixo.py`. Alfabeto desenhado aqui; `-tempo.webp` guarda quando a tinta chega em cada ponto.
- `estudio/`: rascunhos de teste, com caminhos da minha máquina.

## O que ela devolve ao jogo
Hora, clima, câmera, trânsito, foco e o Lampião voltam ao que eram, no fim ou no Pular. Se a abertura não abrir, o jogo segue para o menu.
