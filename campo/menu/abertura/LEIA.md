# Abertura e carregamento de Cr1me Hed1ondo

Substitui a tela de carregamento do jogo. É a versão final aprovada para entrar; `campo/menu/carregamento` fica aposentada.

## O que toca, em ordem
1. **0 a 14,4 s**: tela preta, "Escrito por Victor Asen" pixado letra por letra, ao vivo (Three.js, só essa parte).
2. **14,4 a 25,4 s**: `filme.mp4` (1920 x 1080, 24 quadros, 11 s). Sirene, corrida, latinha em câmera lenta com os créditos no rótulo, chão. A troca é invisível: a câmera ao vivo é a mesma do filme.
3. **25,4 s**: a batida da música entra e começam as **artes**, em ordem sorteada e sem repetir, até o jogo estar pronto.
4. **Título**: `titulo.mp4` (8,5 s) e, por cima, "São Paulo" pixado. Só toca depois de `pronto()`.

## Como usar
```js
window.JOGO = 1;                       // antes do script: desliga a demonstração
ABERTURA.toca().then(entraNoMenu);     // chame dentro de um clique, por causa do som; a promessa termina depois do título
ABERTURA.progresso(0.42);              // de 0 a 1, acende as balas
ABERTURA.pronto();                     // SÓ quando tudo carregou E a primeira cena já foi desenhada uma vez
ABERTURA.pula();                       // Esc, Enter ou o botão
```
- O jogo carrega por trás, desde o começo. Nada de esperar a abertura acabar para começar a baixar.
- Se o jogo ficar pronto antes de 25,4 s, a abertura termina, passa ao menos uma arte e vai ao título. Na segunda visita ofereça "Pular" desde o início (já há botão).
- Enquanto a abertura roda, **não desenhe a cena do jogo a 60 quadros**: desenhe uma vez para aquecer os shaders e pare, senão o filme engasga.
- Os vídeos são mudos; todo o som sai do Web Audio e o vídeo segue o relógio do áudio.
- Depois do título, pare o `tema.mp3` com queda de 2 s ou deixe seguir no menu (a música é do Victor).

## Arquivos
`index.html` é gerado por `gera.py`. Fontes: Big Shoulders Display, Barlow, Barlow Condensed e Pixo Reto SP (OFL). Texturas do título: Concrete Floor 02 e Asphalt 02 (Poly Haven, CC0). Os filmes nascem em `campo/filme` e `campo/titulo`. As artes foram geradas para o projeto; marcas são inventadas.
Ponha as fontes Pixo Reto SP e Barlow Condensed no `CREDITOS.md`, com a licença OFL.

## Versão 28/12 02h (final do título com cortes)
- `titulo.mp4` novo: 9 s, 1920×1080, 24 qps, com cortes de câmera. Tempos no próprio `index.html` (TIRO, BATE, PIXA0/1, FIMT).
- Som gravado de verdade: `fx-abertura.flac` e `fx-titulo.flac` (substituem os efeitos sintetizados; a sirene continua ao vivo).
- Arte nova `arte-boteco.webp`. Fade no final.
- Créditos (todos CC0): Free Firearm Sound Library, BigSoundBank, Freesound (lista em `campo/som/fonte/FREESOUND.txt`).
