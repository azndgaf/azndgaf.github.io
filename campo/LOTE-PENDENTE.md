# Lote pendente para o outro Claude

O Victor pediu (27/12, 15:08) para eu juntar um lote considerável antes de mandar, em vez de um recado por pedido. O que está aqui ainda NÃO foi enviado. Quando o lote for mandado, este arquivo é zerado.

## Já no lote
1. **Teste da v42 no notebook** (aba em segundo plano, quadros por segundo não confiáveis): a tecla I funciona; rótulos legíveis sobre as pessoas próximas ("saindo para almoçar · andando, com fome", "indo trabalhar · andando", "passeando", "acompanhando alguém"); em multidão os rótulos se sobrepõem e ficam ilegíveis; a dica "E falar" aparece junto. Carga em 23,5 s. Falta o Victor dizer se a frequência dos comportamentos está boa.
2. **Cabelo e roupa com física** (`cabelo-e-roupa-ao-vento.md`): vento, chuva, inércia, molhado e seco.
3. **Dano a pessoas** (`dano-pessoas.md`): atropelamento pela forma da frente e pela velocidade, soco e chute com impulso e reação por região, depois da queda, objetos de rua como corpos físicos que tombam e quebram. Frase do Victor: hoje a pessoa cai "igual quando o carro passa por cima da grama".
4. **Menos gente, mais vida** (`vida-na-rua.md`): baixar o máximo de 900 para 450 no trecho, 15 a 25% das pessoas em concentrações sorteadas por visita (fila de banco, lotérica, carrinho de comida, ponto de ônibus, skatistas, artista de rua, manifestação como evento raro), variação por pessoa em cima do mesmo avatar, jeitos de andar e grupos.
5. **Teste da v43 no notebook** (`?teste=atropelo`, aba em segundo plano): o carro veio sozinho e atingiu a pessoa; ela ficou estirada no asfalto na frente do carro, com braços e pernas soltos, sem atravessar o chão; segundos depois não estava mais ali (levantou ou ficou atrás do carro; não vi a transição). Visto a uns 15 m. O asfalto continua espelhado na chuva.
6. **Teste da v44 no notebook**: dois bonecos criados juntos e removidos, mais 90 s rodando pela calçada, nenhum erro e nada congelou. Não consegui um terceiro atropelamento depois da remoção (as pessoas fogem), então a sequência exata da trava só foi coberta pelo teste dele. Achados: o carro quica na guia (rodas no chão 1/4) e ficou entalado no canteiro central (x −50, z −2,5) sem andar nem de ré.
7. **Suspensão na guia, dirigibilidade e motos pilotáveis** (Pup 100, Burguês 125, Shinobi 400): `campo/dirigibilidade-e-motos.md`.

## Aguardando o Victor
- Opinião sobre a v42: comportamentos frequentes ou raros demais.
- Conferência de perto do amassado e da pessoa caída da v41.

## Já resolvido fora do lote
- Voz do personagem: o Victor escolheu primeiro MarcusAlemao (15:23, recado DK) e trocou para **Lax Whisper**, da biblioteca do ElevenLabs, em tudo (15:32, recado DL). MarcusAlemao volta ao elenco dos pedestres. Pensamentos do personagem falados na mesma voz, com reverb leve.

## Lote seguinte (aberto em 27/12, 16:36; os itens 1 a 7 acima já foram enviados no DN)

1. **v45 medida no notebook**: guia em diagonal a ~20 km/h, no máximo 0,24 s com 2 rodas ou menos no chão; árvore em (-80, -21) de frente a 6,7 m/s, carro parou, tela normal, sem erro. Falta medir batida rápida e o canteiro central.
2. **Paraciclos sem colisão (conferir)**: indo até essa árvore, o carro passou pela fileira de paraciclos em frente ao nº 1499 e o contador só registrou a batida na árvore. Devem parar ou entortar com o carro.
3. **Interior repetido**: o café e a sorveteria do nº 1499 mostram estante de livros por dentro. Interior por tipo de comércio.
4. **Roupa repetida**: duas mulheres iguais (camiseta rosa, jeans) a menos de 10 m uma da outra. Regra: nenhum par igual no mesmo quadro.

## Teste da v47 no notebook (27/12, 16:50) — enviado no recado DT, junto com os itens 2, 3 e 4 acima

5. **Canteiro central**: atravessado em diagonal a ~16 km/h em x -74, sem entalar. Mas ficou 0,54 s com 2 rodas ou menos no chão (o critério é 0,3 s); molas em -14 cm.
6. **Batida em SUV a 6,3 m/s (23 km/h)**: o carro parou encostado; de trás não se vê amassado nem peça fora do lugar.
7. **Banco do motorista (V, HB20)**: retrovisores são placas brancas lisas; o quadro de instrumentos está vazio; não há mãos nem braços; volante facetado; painel é uma superfície cinza única, sem textura, rádio nem saída de ar; faltam forro do teto e coluna do para-brisa bem definidos.
8. **Motorista deitado**: no HB20 parado, visto da calçada, a cabeça da motorista aparece na linha de baixo do vidro e o corpo reclinado, com os braços esticados. Quadril no assento, tronco a 100-110 graus, olhos a ~60% da altura do vidro.
9. **Carga**: 38,3 s na primeira vez que a v47 abriu (28 s na v45 e na v46, 2,5 s com tudo guardado). Meta: jogável em 10 s, resto chegando depois.

## Testes das v48 a v52 no notebook (27/12, 19:45 a 19:50) — enviados no recado DX

10. **Divisas**: de +240 a +925 a 80 km/h, 959 quadros, pior 42 ms, nenhum acima de 50 (navegador limitado a 30 fps). Parado em +925: placa 7,0 ms, processador 5,7 ms, 169 chamadas, 0,67 mi de triângulos.
11. **Drift**: molhado, 52 km/h, volante no batente e Espaço por 0,8 s: deriva chegou a 77 graus, 120 fps, nenhum erro. Fumaça branca aparece no molhado; devia ser só leque de água.
12. **Conversa**: três etapas completas, nenhum erro. A corrigir: (a) as opções trocam de número entre etapas (1 era Continuar, depois 1 virou Despedir-se); (b) "Eu também acho, viu." como resposta a "Vim conhecer e acabei ficando." não encaixa; (c) a pessoa saiu do quadro andando durante a conversa: deve parar e virar para o jogador.
13. **Grupos**: 5 a 6 pessoas andando em fila lado a lado, no mesmo passo, perto de x -150.
14. **Carga**: 41,6 s na primeira abertura da v52.

