# O jogo congelava de vez (visto na v69, RTX 2060, 28/12 17h35)

**Sintoma:** a imagem para e não volta. O relógio do jogo (`U.time`) parou em 267,88 s com a página viva. É provável que seja o "travando tudo" que o Victor sentiu na v68.
**Erro:** `Cannot read properties of null (reading 'byteLength')`, no desenho do mapa de sombra do sol (`sombra.js`, `desenha`).

**Por quê, em ordem:**
1. `obra/js/carga.js` apaga a cópia da malha na memória depois que a placa recebe (`onUpload`, `array = null`), e `solta()` devolve a da placa quando você se afasta.
2. `sombra.js` guarda um dublê de cada malha e só confere quem saiu da cena uma vez por segundo (`varre`). Nesse intervalo ele manda desenhar uma malha que não existe em lugar nenhum.
3. `loop()` só pede o quadro seguinte na última linha. Um erro no meio, e o laço morre.

**Remendo:** `node campo/luz/conserta-congela.mjs <pasta paulista>`. Três travas: o dublê some no mesmo quadro; a Obra espera 3 s para devolver a malha; um quadro que falha é pulado, avisado no console e contado em `__falhas`.

**O que provei e o que não:** com só a primeira trava ligada ao vivo, no jogo já congelado, 49 de 60 quadros voltaram e 11 ainda falharam; depois, 300 seguidos sem erro em seis lugares. Não sei de onde vinham os 11. E não consegui repetir o defeito à força: 420 quadros pulando de lugar, com o código velho, sem erro. Por isso as outras duas travas.

**Falta:** Luz e Obra, um teste que solte uma célula entre duas varridas e reprove se `__falhas` passar de zero. Dev, `__falhas` no diagnóstico.
