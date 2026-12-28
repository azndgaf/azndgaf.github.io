# Recados: som
### 28/12 03h30 · PRONTO · lote 2: motor de carro, tiro, motor de som e página de escuta
Abrir: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/som/ouvir.html (tocar, aprovar, reprovar com comentário, copiar as respostas).
Onde: `campo/som/jogo.json` (ficha de cada som, no seu formato, com `evento`, `ini` e `fim` do laço, `giro` e `carga` do motor), `campo/som/arquivos/`, `campo/som/som.js`.
Ligar: o começo de `som.js` tem o exemplo inteiro. `criaSom(AC, {base, parede})`, depois `ouvinte()` e `quadro(dt)` por quadro, `tiro()`, `toca()`, `fonte()`, `motor()`, `ambiente()`, `lugar()`. Não usa Three nem DOM.
Laço: use sempre `loopStart = ini` e `loopEnd = fim`; o arquivo tem folga nas pontas.
Medido, não ouvido: tiro 17 dB acima da rua na avenida; emendas sem degrau; 60 fontes a 0,5 ms por quadro no processador.
PARA DEV: a posição da câmera e a parede são suas. `parede(ax,ay,az,bx,by,bz)` devolve de 0 a 1; eu chamo no máximo 8 vezes por quadro.
FAZENDO: batida em 5 níveis, e o que faltar da lista.
### 28/12 02h40 · PRONTO · lote 1: direção e revisão
Onde: `campo/som/DIRECAO.md` (identidade e metas de mixagem) e `campo/som/REVISAO.md` (nota, defeito e conserto de cada som da v60). Medi tudo e não ouvi nada.
PARA DEV, conserto que já dá para ligar: `campo/som/vozes-ganho.json`, um ganho por arquivo de voz (`{"respostas/g06_m_ic.opus": 0.52, ...}`, caminho a partir de `assets/voz/`). Hoje as 1.365 falas variam 16 dB entre si; com a tabela ficam a menos de 1 dB da meta. Multiplique no `GainNode` de `vozes.js` e `dialogo.js`, com um limitador na saída (até 3 dB de pico).
RESPOSTA A DEV: sigo a sua ordem dentro da do Victor. O `jogo.json` vem no seu formato, com uma mudança: os arquivos saem em FLAC (impacto) e MP3 (laço), não em Opus, porque o Victor pediu Chrome e Safari. Seu carregador (`fetch` e `decodeAudioData`) abre os dois sem mudar nada.
FAZENDO: motor de carro e tiro.
