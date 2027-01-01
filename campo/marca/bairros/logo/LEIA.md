# LEIA ISTO PRIMEIRO: a regra seca (31/12, 16h55)
O Victor recusou o yakissoba e as lanternas grandes: **"muito exagerado, não minimalista, nem bonito, nem sutil"**. Vale para os 22:
1. **A letra faz tudo.** Fonte livre de estúdio bom, espaçada no olho. Metade dos bairros não precisa de enfeite nenhum.
2. **Face quase lisa**, uma matéria só, contorno escuro fino, sombra curta. Nada de relevo gordo, brilho de plástico nem fio de ouro.
3. **No máximo um objeto**, do tamanho de uma letra, tirado da rua de verdade.
4. **Animação de um gesto só**, curta. Nada voa, nada explode.
5. **Parado e aprovado primeiro; animar depois.**
**Correção das 16h54:** o seco demais também caiu ("tá muito pobre", "não gostei de nenhum"). O ponto certo é o da Augusta: **uma peça só, que existe na rua daquele bairro, com o nome nela, matéria de verdade, luz própria e um defeito.** Nem feira, nem só letra. Liberdade em prova: a tábua do poste é o letreiro (`placa_lib.py`).
**Liberdade, 17h40:** a tábua foi aprovada ("ok legal") e ele pediu um **dragão japonês de tatuagem** ao fundo (o primeiro saiu "medieval": focinho comprido e escama miúda; não voltar a isso). `dragao.py`. Som em `som_lib.py`, sintetizado por nós: frase curta própria em escala japonesa, taiko e rugido. **Cada bairro terá um som**, com opção própria no menu (primeira vez, sempre, nunca), separada da imagem: `unreal/cpp/Bairro.h`. Nada foi aberto na Unreal.
**Som, 17h55:** os sintetizados foram recusados ("horrível"). Agora `som_lib3.py`: o motivo clássico tocado nota por nota com amostras de instrumento, gongo e leão. Duas versões (`liberdade-tema-A/B.mp3`) esperando o ouvido dele.
Quem faz: `seco.py`. O que está em `arquivo/` e as tabelas abaixo são tentativas antigas.

---

# Logos de bairro, linguagem final em teste (31/12, 15h25)
Pedido do Victor: "tem que ficar coisa linda, e que remeta mesmo ao bairro", "não pode ficar IA like", "animação maneira que combine", "coisa de maluco". Régua dele: a Augusta, porque **tem personalidade, reflete o bairro e é bem feita**.

**A linguagem:** 1. só o nome, recortado, sem parede nem cena; 2. letra desenhada para aquele lugar; 3. feita da matéria do lugar; 4. no máximo um detalhe; 5. uns 4 s na tela; 6. a animação nasce da matéria (feltro sente a bolada, laca é cortada, ponto de luz corre). Estudamos como jogos grandes tratam seus distritos só para entender o princípio: **nenhuma letra, ideia ou desenho deles entra aqui.**

`motor.py` faz relevo, matéria e sombra; `logos.py [nome...]` sai em PNG transparente de 2480 px; `anima_mooca.py` sai em PNG quadro a quadro, transparente; `video.sh` põe um fundo só para ver.
| Bairro | Letra | Detalhe | Movimento |
|---|---|---|---|
| Mooca | feltro grená costurado à mão | capotão no O | **pronto:** letras caem, bola chutada crava |
| Liberdade | laca vermelha, fio de ouro | os postes de lá: tábua de ponta virada e lanternas em gota; papel de pedido e yakissoba (pedido do Victor, 16h27) | **pronto:** lanternas acendem, o nome sai do escuro, a pétala cai, um corte leva os dois, tudo balança, a metade escorrega (4,8 s) |
| Centro | latão de 1950 com zinabre | a pomba | acende chique, apaga, envelhece, a pomba pousa |
| Ipiranga | bronze de monumento | ele com a espada | espada sobe, o grito sacode as letras |
| Santo Amaro | painel de ônibus | uma coluna de luz morta | o nome corre, falha e trava |
| Grajaú | látex de rolinho, traço reto | o escorrido | riscado puxão a puxão, no tempo da mão |

**Para a Unreal:** o quadro da Mooca corta a bola na borda direita (1240 px); no jogo o vídeo precisa ocupar a largura da tela. Nada foi aberto na Unreal.

**Exceção aprovada por ele:** a Liberdade leva mais de um detalhe. O poste foi desenhado por nós a partir de foto de referência, que não entra no repositório.

**Liberdade, versão B (31/12, ideia do Victor), animada em `anima_lib_b.py`, 5,4 s:** lanternas pequenas acendem, a tigela vazia surge atrás do nome, o macarrão despenca e espirra com as pontas para fora, legume e shoyu voam, as pontas continuam mexendo; pétala, um corte, a metade do nome escorrega. **A versão A (caixinha) fica guardada até ele escolher.** `PAR=0` e `PAR=1` rodam metade dos quadros cada.

**Som da Liberdade, 31/12 18h:** a **melodia está aprovada** ("a melodia ta certa"), não mexer. Gongo e rugido de gerador reprovados: agora são gravação de verdade (`som_lib4.py`). Esperando ele escolher gongo 1 ou 2 e tigre ou leão. Regra que fica: som de coisa real vem de gravação livre primeiro, gerador só se não existir.

**Liberdade, 31/12 18h30:** som **aprovado: gongo 1 + tigre** ("o 1 ficou bom"). Animada em `anima_lib_d.py` (6,35 s, 60 quadros por segundo, fundo transparente, 1600x948): 9 notas = 9 letras carimbadas, gongo acende as lanternas, dragao sai de tras da tabua e agarra, boca abre em 4,1 s junto da explosao do tigre, lanterna da direita falha. Os PNGs saem com `python3 anima_lib_d.py 0 1`. Video para ver: `liberdade-animada.mp4`. **Esperando o ok do Victor no movimento** antes de virar video da Unreal.

**LIBERDADE APROVADA, 31/12 18h29** ("A M E I"; "a sincronia do beat com a apariçao das letras foi de fuder"). Final: `liberdade-transparente.webm` (60 quadros, fundo transparente) + `liberdade-som-final.wav`.

## Receita que funcionou (vale para todos)
1. Um objeto que existe na rua, com o nome nele, material de verdade, luz propria e um defeito.
2. Um protagonista vivo que faz uma coisa so (na Liberdade, o dragao).
3. **Cada letra entra numa batida do som.** Primeiro o som aprovado, depois a animacao em cima dele.
4. Som de gravacao real e livre.
5. Desenho parado primeiro, ok dele, som, ok dele, so entao anima.

**Mooca, 18h33:** placar manual de campo antigo, plaquinha no gancho, o 0 x 0 no meio do nome e a bola presa na tabua arrombada (`mooca2.py`). Sem escudo nem nome de clube. Esperando o ok do parado.

**Som da Mooca, 18h45:** ele pediu radio antigo e grito de gol, depois preferiu a ideia de so estadio ("gostei mais da sua"). **Sem radio e sem narrador.** Bumbo em 5 toques = 5 plaquinhas, apito, silencio, chute (3,02 s), madeira (3,24 s), torcida (3,30 s). `som_mooca.py`. Esperando ele escolher torcida 1 ou 2.

**Mooca animada, 18h55** (`anima_mooca2.py`, `mooca-animada.mp4`): torcida 2 escolhida. Esperando o ok.

**Liberdade reaberta, 18h51:** o dragao "ainda ta com cara de IA" (olhar de fora). Som, placa e movimento continuam aprovados; so o **desenho do dragao** vai ser refeito com pesquisa de irezumi.

**Dragao novo, 19h02 (`dragao3.py`, `liberdade-dragao-novo.jpg`), em prova:** refeito na linguagem de xilogravura do Kuniyoshi (estudo so de olho, desenho nosso). Regras: juba em massa riscada de fio fino; cabeca de tres quartos com os dois olhos; traco de pincel que engrossa e afina; escama chapada com salpico vermelho; fileira de folhas azuis por dentro das costas; barriga salmao com borda clara; bigode comprido vermelho; textura de papel.
**Feito 19h05:** cara brava, chifre grosso com galho, escama maior. Esperando o ok do Victor (e da olhada de fora). Depois do ok, trocar `dragao` por `dragao3` no `anima_lib_d.py` (mesmas funcoes; `cabeca(t,ab,mj,vj,pis)` ja aceita boca, vento e piscada) e gerar de novo com o mesmo som.
**Fila depois:** Centro, Ipiranga, Santo Amaro, Grajau; e mapear rua por rua (`cidade/PLANO-BAIRROS.md`).

**Dragao, 31/12 21h25:** olhos refeitos ("os olhos do dragao tao estranhos"): bola saltada, aro vermelho, os dois olhando para o mesmo lado (`olho()` faz os dois). Boca em rosnado, sem a bolinha vermelha, queixo fino com espinho claro. Esperando o ok; depois animar (pose parada usa `ab=-.10`).

**Liberdade animada com o dragao novo, 31/12 21h40** (`anima_lib_e.py` + `dragao3.py`; "pode animar"). Mesmo som e mesmo tempo. `liberdade-animada.mp4` para ver, `liberdade-transparente.webm` + `liberdade-som-final.wav` para a Unreal. Esperando o ok final.

**Ibirapuera, 31/12 22h20, parado em prova:** ele recusou a cerca viva ("eu tinha gostado do parquinhno todo la dentro, laguinho, patinho, baquinho... talvez o brilho do domo pudesse escrever ibirapuera"). Agora e **maquete 3D de verdade** (`ibira3d/cena.py`, Blender/Cycles, tudo modelado por nos): lago, cisne negro, pato, barco, ponte, chafariz, ipe, obelisco, marquise, base de concreto com as janelas redondas da Oca. O nome e **o reflexo do vidro** (`ibira3d/nome.py`, por cima da foto, com a mesma camera). Sem etiqueta. Esperando o ok; depois som; depois anima.
Retoque anotado: fresta escura entre a grama e a base na frente.
