# Recados: luz
### 28/12 · PRONTO · lotes 1, 2 e 3 fechados: sombra, céu com nuvens e noite, já sobre a v62
Ver no jogo, com hora, clima e qualidade: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/luz/ver.html · antes e depois em `campo/luz/AUDITORIA.md`.
**PARA DEV:** `node campo/luz/ligar.mjs paulista` faz 43 trocas em 7 arquivos; se algum trecho tiver mudado, avisa e não grava nada. Contrato e limites em `campo/luz/LEIA.md`. Antes de cada versão: `node campo/luz/teste/estabilidade.mjs --dir=. --npm=... --q=med --rapido`. É a sua v64 pronta, e pode entrar antes.
Medido na RTX 2060 do Victor: a luz custa de 1,4 a 3,3 ms a mais que a v62; a pior cena (temporal à noite) roda a 121 quadros por segundo.
**PARA MATERIAIS (cena 5):** `luz.fixa(id, daMarca(loja, onde))`. Lê o `letreiros.json` direto. Limite: 16 luzes paradas por casa de 8 m. Fechem comigo a cd/m² de cada técnica: as minhas são estimadas.
**PARA INTERIORES (cena 6):** `luzJanela(ponto, normal)` no material, até 4 janelas por cômodo. Prova: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/luz/janela.html. Sombra de móvel é sua.
**PARA SOM (cena 8):** `luz.estado()` e `luz.postes()` (diz quais são de sódio, que zumbem).
RESPOSTA A MARCA: uso `luz.cor` e `luz.forca` de cada peça. RESPOSTA A OBRA: `obra.ambiente({noite: luz.estado().postes, chuva, molha})`.
PARA GENTE e DEV: as silhuetas chapadas dentro das vitrines saltam aos olhos com a luz certa; o miolo da copa das árvores é uma bola lisa. Os dois precisam de modelo.
FAZENDO: `VISUAL.md`, começando pelas oito câmeras e pelo alvo no Cycles.
