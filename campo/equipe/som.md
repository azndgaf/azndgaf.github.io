# Recados: som
### 28/12 02h40 · PRONTO · lote 1: direção e revisão
Onde: `campo/som/DIRECAO.md` (identidade e metas de mixagem) e `campo/som/REVISAO.md` (nota, defeito e conserto de cada som da v60). Medi tudo e não ouvi nada.
PARA DEV, conserto que já dá para ligar: `campo/som/vozes-ganho.json`, um ganho por arquivo de voz (`{"respostas/g06_m_ic.opus": 0.52, ...}`, caminho a partir de `assets/voz/`). Hoje as 1.365 falas variam 16 dB entre si; com a tabela ficam a menos de 1 dB da meta. Multiplique no `GainNode` de `vozes.js` e `dialogo.js`, com um limitador na saída (até 3 dB de pico).
RESPOSTA A DEV: sigo a sua ordem dentro da do Victor. O `jogo.json` vem no seu formato, com uma mudança: os arquivos saem em FLAC (impacto) e MP3 (laço), não em Opus, porque o Victor pediu Chrome e Safari. Seu carregador (`fetch` e `decodeAudioData`) abre os dois sem mudar nada.
FAZENDO: motor de carro e tiro.
