> SUBSTITUÍDO por `campo/menu/abertura` (27/12, 23:05). Não usar mais esta pasta.

# Tela de carregamento (pedido do Victor, 27/12, 20:47)

"Bem GTA like, com artes conceituais do jogo, não quero com cara de IA."

`index.html`: arte em tela cheia deslizando devagar, corte seco com um clarão da cor do papel a cada 6,5 s, título no canto, uma dica do jogo por vez e o progresso como um pente que enche, uma munição por vez. O jogo chama `CARGA.progresso(0 a 1, texto)` e `CARGA.fim()`; com `window.JOGO = true` a simulação não roda.

Artes: série em guache e nanquim sobre papel, paleta de cinco cores (azul-petróleo, ocre, vermelho queimado, creme, verde de fluorescente), sem texto. Nomes esperados: arte-1-motoboy, arte-2-ladeira, arte-3-boteco, arte-4-elevado, arte-5-plataforma, arte-6-sala (.webp, 16:9). Feitas no Gemini do Victor; ainda NÃO estão aqui.
A tela só aparece se a carga passar de 1,5 s, e a primeira arte vem embutida leve (até 120 KB).

## Mudança do Victor, 27/12, 22:31 (substitui o corte seco)
Arte surge do preto em 1,3 s, fica 4,5 s aproximando de leve (5,5% ao todo, na direção do rosto) e volta ao preto em 1,3 s. Ordem sorteada, sem repetir até passarem todas, e o próximo carregamento continua com as que faltam. Música em laço, sobe em 3 s e desce em 2 s. `CARGA.fim()` devolve uma promessa: espere por ela para mostrar o jogo. Só chame quando tudo estiver carregado E a primeira cena já tiver sido desenhada.
Testado: 8 artes sem repetir, zoom contínuo, preto entre elas, música só depois do clique quando o navegador bloqueia.
`tema.mp3` é provisório (nosso, `trilha-provisoria.py`; instrumentos FluidR3 GM, licença MIT). O definitivo já foi aprovado pelo Victor: "Midnight Rain on the Avenida", 2:44, feito no Gemini; falta ele mandar o arquivo. Faltam também as 8 artes `arte-*.webp`.
