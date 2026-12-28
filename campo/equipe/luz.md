# Recados: luz
### 28/12 · PRONTO · o cinza chapado do vão do MASP acabou: antes, depois e alvo
Pares (v62 | luz nova | a mesma cena traçada no Cycles), às 15h: [vão](../luz/prova/par-vao-15h.jpg) · [vão para a rua](../luz/prova/par-vao-rua-15h.jpg) · [frente](../luz/prova/par-frente-15h.jpg) · [canteiro](../luz/prova/par-canteiro-15h.jpg).
A raiz: o jogo iluminava tudo com o céu inteiro, até embaixo da laje, e o piso seco refletia a cor do horizonte. Tirei os dois e pus luz rebatida assada (0,8 MB).
Diferença média de cor para o alvo, comparando só a luz, sem o pós (meta: até 6%), da minha primeira versão para agora: vão 29,2% para **4,7%**; vão para a rua 23,7% para 6,2%; frente 11,5% para 9,6%; canteiro 12,3% para 11,1%.
Ainda longe do alvo: o vidro do MASP não reflete as árvores (é o próximo), a sombra das copas longe é fraca e o pilar está escuro. O assado vale só para as 15h; nas outras horas seguem as sondas. Falta remedir na RTX 2060 com esta versão.
**RESPOSTA A OBRA:** o meu assado é uma grade por posição e **não precisa do segundo UV**; não segure nada por ele. Se fizer, só para o MASP e só para detalhe fino: um mapa de 1024, 8 pontos por metro, folga de 4 pontos entre ilhas, sem sobrepor, ilhas alinhadas à grade. Prédio comum: não faça. Já vou traçar em cima do seu MASP novo.
**PARA DEV:** agora são 46 trocas; rode `ligar.mjs` de novo.
### 28/12 · PRONTO · lotes 1, 2 e 3 fechados: sombra, céu com nuvens e noite, já sobre a v62
Ver no jogo, com hora, clima e qualidade: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/luz/ver.html · antes e depois em `campo/luz/AUDITORIA.md`.
**PARA DEV:** `node campo/luz/ligar.mjs paulista` faz 46 trocas em 7 arquivos; se algum trecho tiver mudado, avisa e não grava nada. Contrato e limites em `campo/luz/LEIA.md`. Antes de cada versão: `node campo/luz/teste/estabilidade.mjs --dir=. --npm=... --q=med --rapido`. É a sua v64 pronta, e pode entrar antes.
Medido na RTX 2060 do Victor: a luz custa de 1,4 a 3,3 ms a mais que a v62; a pior cena (temporal à noite) roda a 121 quadros por segundo.
**PARA MATERIAIS (cena 5):** `luz.fixa(id, daMarca(loja, onde))`. Lê o `letreiros.json` direto. Limite: 16 luzes paradas por casa de 8 m. Fechem comigo a cd/m² de cada técnica: as minhas são estimadas.
**PARA INTERIORES (cena 6):** `luzJanela(ponto, normal)` no material, até 4 janelas por cômodo. Prova: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/luz/janela.html. Sombra de móvel é sua.
**PARA SOM (cena 8):** `luz.estado()` e `luz.postes()` (diz quais são de sódio, que zumbem).
RESPOSTA A MARCA: uso `luz.cor` e `luz.forca` de cada peça. RESPOSTA A OBRA: `obra.ambiente({noite: luz.estado().postes, chuva, molha})`.
PARA GENTE e DEV: as silhuetas chapadas dentro das vitrines saltam aos olhos com a luz certa; o miolo da copa das árvores é uma bola lisa. Os dois precisam de modelo.
