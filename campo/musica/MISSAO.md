# Música e rádios

## 30/12, 01h55: TRÊS NOMES TROCADOS PELO VICTOR
**Subsolo vira Tabaxixe** (proposta dele; a Marca confere antes de fechar). **Goma-Laca vira Agulha Cega** ("O disco risca, a gente insiste"). **Grude vira Lovezinhos.** O bordão do boom bap fica: "Aqui embaixo não pega sinal. Pega grave." As falas gravadas que dizem "Subsolo" (o grito, o atende e a notícia) serão regravadas quando houver crédito.

## 30/12, 01h53: RÁDIO TEM DE DURAR HORAS (Victor: "precisa ter muitas horas de rádio")
O jogo **monta a rádio ao vivo**, não toca um arquivo. Régua e conta em `radios/HORAS.md`.

## 30/12, 01h50: ZERO A CEM MONTADA COM VOZ-GUIA, custo zero
`radios/no-ar/zero-a-cem.mp3`. Apresentador novo: **Nildo, do Guincho Nildo**, 52 anos, o único que ganha quando você bate. Nunca corre, nunca se altera. Montagem em `nossas/beats/fonte/radio_zac.py`, texto em `falas_zac.py`.
**Voz-guia:** Kokoro (Apache 2.0), roda aqui de graça, serve para acertar tempo e piada **antes** de gastar crédito. Nunca vai para o jogo. **Daqui para a frente toda rádio nasce assim:** texto, voz-guia, montagem, ouvido do Victor, e só então a voz de verdade.

## 30/12, 01h45: PESO APROVADO, AGORA VOZES DIFERENTES (Victor: "PORRA FICOU FODA essa pegada, mas variações de vozes, estilos")
CEP e Buried Receipt gravadas em teste e aprovadas. **Pode escrever as quatorze que faltam** do rap, sem esperar mais sim: quem canta, levada e beat de cada uma em `letras/ELENCO-DE-VOZES.md`. A regra de variar vale para **todas** as rádios. Gravar, só quando houver crédito e com o sim do Victor na letra.

## 30/12, 01h40: O RAP TEM DE SER PESADO (Victor, depois de ler as dezesseis)
**"Quero tudo letra agressiva, pesadão."** Régua, limites e dois modelos em `letras/REGUA-PESADO.md`. Isto anula o "sigam para a próxima rádio" da Direção: primeiro acertem o rap. O erro de tom foi meu, que pedi "voz fria".

## 30/12, 01h35: SUBSOLO, SEGUNDA VERSÃO, É O MOLDE (esperando o ouvido do Victor)
Som: `radios/no-ar/subsolo.mp3`. Montagem: `nossas/beats/fonte/radio2.py` e `radio2_monta.py`. Falas inteiras: `vozes/radio/subsolo2/`.
**Ordem no ar:** dial gira por duas estações, identidade, grito riscado no disco, assinatura de três notas, música com o apresentador na introdução, saída falada em cima da cauda, "a gente não para", freio, "exceto pros comerciais", dois comerciais com trilha própria, "voltamos", música, notícia com trilha, música, assinatura no grave, telefone toca três vezes, engano da pizzaria, música, "trinta minutos sem comercial, começando depois deste comercial", academia, bipes da hora, música, assinatura.
**Regras que já provaram:** cada música toca uns 75 s no corpo e apaga em 7,5 s; entre duas músicas há sempre pelo menos um acontecimento; a mesma assinatura de três notas do começo ao fim.

## 30/12, 01h29: NOMES DAS RÁDIOS APROVADOS PELO VICTOR ("gostei de todos"). São estes, valem no lugar de qualquer nome antigo
**O que faz nome de rádio de jogo grudar:** uma imagem com duplo sentido, que já conta o som e a piada, e um bordão que completa. Nada de adjetivo com número.
| Toca | Nome | Bordão |
|---|---|---|
| Boom bap | **Subsolo** | Aqui embaixo não pega sinal. Pega grave. |
| Rap daqui | **Grave 011** | Alô quem é? É a rua. |
| Rap gringo | **Passaporte Falso** | Nova York, com escala na Mooca. |
| Phonk | **Zero a Cem** | Seu pneu odeia a gente. |
| Ethereal | **Última Antena**, com Noa | Se você tá ouvindo, já subiu. |
| Velha guarda | **Goma-Laca** | O disco risca, a gente insiste. |
| Latina | **Sudor** | Baila, que o boleto vence. |
| Reggae | **Sem Pressa** | Já já a gente começa. |
| Pista | **Teto Baixo** | Cuidado com a mão. |
| Eletrônica da madrugada | **3h15** | Amanhã você se arrepende. |
| Pop e k-pop | **Grude** | Boa sorte pra esquecer. |
| Metal | **Matadouro 666** | Entre inteiro. |
| Goticona | **Luto Fechado** | Sorria, passa. |
| Emo e hardcore daqui | **Franja** | Ninguém me entende, mas todo mundo ouve. |
| Notícia | **Boato FM** | Se ainda não aconteceu, você ouviu aqui. |
**Marca:** confira se existe rádio de verdade com cada nome antes de qualquer gravação. **Noa aprovada.**

## 30/12, 01h12: TUDO AUTORAL (Victor: "não vamos usar música de ninguém, você vai fazer tudo, em português, inglês, todos os estilos")
**As faixas de fora saem todas**, inclusive as 45 e a velha guarda gravada: viram referência de clima, e a nossa velha guarda é composta por nós e gravada com som de disco velho.
**Quem faz o quê**
- **A Direção produz sem gastar nada:** boom bap, phonk, ethereal e o instrumental de pista e madrugada.
- **ElevenLabs, com letra nossa:** rap daqui, rap gringo, latina, reggae, pop e k-pop (grupo inventado), metal, goticona, emo e hardcore, velha guarda.
- **Música (você):** para cada uma dessas nove rádios, **oito fichas**: nome da faixa, artista inventado com uma linha de história, tema, estrutura, andamento, instrumentos, voz e **letra inteira**. Rap daqui é história de crime com começo e fim. Letra em inglês e espanhol com gíria de verdade, conferida. Nada que lembre verso conhecido, **nenhum nome de artista real em lugar nenhum**: o contrato proíbe.
**Limite do contrato:** há teto de minutos de música por mês em cada plano. Por isso tudo é escrito e aprovado **antes**, e gravado de uma vez.
**Arquivo gerado no ElevenLabs não entra neste repositório**, que é público: oferecer a música para baixar pode contar como acervo, e isso é proibido.

## 30/12, 01h12: A SUBSOLO FOI RECUSADA. O QUE É UMA RÁDIO DE VERDADE (Victor)
"Não tá com vibe de rádio: fade in, fade out, se tem telefonema o telefone tem que tocar, vinhetas, uma ou outra propaganda, as músicas nunca tocam em sequência, sempre tem algo entre elas, tipo *a gente não para, exceto pros comerciais*, e aí entra um comercial, pequenas notícias do tema da rádio."
1. **Nunca duas músicas coladas.** Entre elas: vinheta, comentário, notícia, ligação ou comercial.
2. **Fade em tudo:** a música abaixa embaixo da voz e volta; uma entra por cima da outra.
3. **Voz padrão da rádio**, diferente do locutor, grossa e com efeito: abre, corta e fecha.
4. **O telefone toca** antes de alguém atender, e desliga com barulho.
5. **Notícia curta do mundo daquela rádio**, com trilha própria. 6. **Comercial com trilha própria** e marca nossa.
7. **Som o tempo todo:** nunca silêncio, nem locutor falando no seco.
8. O locutor tem energia. Humor seco pode, sono não.

## 30/12, 00h44: NOMES MAIS DE CINEMA (Victor: "mais hollywoodiano, pica, criativo, uma ou outra com número")
Proposta da Direção, **esperando o sim dele**; a Marca confere se existe rádio com o nome antes de gravar. Não troquem as falas ainda.
| Hoje | Proposta | Toca |
|---|---|---|
| Subsolo | **Subsolo 88** | boom bap |
| Concreto | **Sangue Bom 104** | rap daqui |
| Ponte Aérea | **Red Eye 101** | rap gringo |
| sem nome | **Pneu Queimado** | phonk |
| sem nome | **Queda Livre**, com **Noa** | ethereal |
| Goma-Laca | **Goma-Laca** | velha guarda |
| Tamarindo | **Veneno 99** | latina |
| Varanda | **Sossego 94** | reggae |
| Estrobo | **Overdrive 103** | pista |
| Neblina | **Três e Quinze** | eletrônica da madrugada |
| Chiclete | **Chiclete 100** | pop e k-pop |
| Bigorna | **Matadouro 666** | metal |
| Veludo | **Veludo Negro** | goticona |
| nova | **Garagem 2003** | emo e hardcore daqui, com *Última Balsa* |
| Urgente | **Urgente 24 Horas** | notícia |

**Noa**, a apresentadora nova: 27 anos, técnica de antena. Transmite de cima da torre, de madrugada, e conta o que vê lá do alto como quem fala dormindo. Nunca explica como subiu. Exemplo: *"Queda Livre. {pausa} Daqui de cima a Marginal é um colar que alguém deixou cair. {pausa} Você é uma das luzinhas. {pausa} Pisca, que eu te acho."*

**As 110 falas dos apresentadores: aprovadas** ("agora parecem rádio"). Gravar só com o sim dele, rádio por rádio. **Velha guarda: todas aprovadas**; continua valendo a trava de venda até o IMS responder.

## 30/12, 00h45: SUBSOLO NO AR, a primeira rádio inteira
`radios/no-ar/subsolo.html`: 14 minutos, seis faixas, Quase Nada, um ouvinte, um comercial e duas vinhetas. **É o molde das outras**, se o Victor aprovar: o locutor fala em cima da introdução e cala um instante antes de a bateria entrar; a ligação vem por filtro de telefone; o comercial tem trilha própria. Montador: `nossas/beats/fonte/radio.py`. Não gravar outra rádio antes da resposta dele.

## 30/12, 00h23: NOSSAS MÚSICAS COM VOZ
**Última Balsa: aprovada, "FODA, ISSO MESMO".** É a régua da rádio de rock: emo e hardcore brasileiro do começo dos 2000. **Primeiro Trem: recusado**, manso demais. Sai do jogo. No lugar, `nossas/fala-baixo.md`, esperando o sim dele para gravar.
**Regra para o rap daqui:** história com começo e fim, voz grossa e fria, ameaça sem grito. Nada de mensagem bonita.

## 30/12, 00h16: O VICTOR VOTOU NAS NOSSAS BATIDAS, 15 de 20
| Rádio | Entraram | Ficaram fora |
|---|---|---|
| **Subsolo** (boom bap) | Freguês Bêbado, Cimento Fresco, Marquise, Lata de Sardinha, Portão Enferrujado | Vapor do Bueiro |
| **Phonk** | Fita 94, Boca de Lobo, Marginal 4 da Manhã, Contramão (**as quatro**) | |
| **Ethereal** | Porão, Quarto dos Fundos, Chuva no Vidro, Visto por Último, Última Catraca, e a **Escada de Incêndio** | Elevador Parado |
| Trap sombrio seco | | Cadeado, Chapa Quente, Sem Sinal: **não haverá rádio disso** |

**O que parece agradar (leitura da Direção, não palavra dele):** instrumento de verdade com frase que anda, bateria na frente, cowbell. **O que parece cansar:** melodia de uma linha só sobre 808 seco, e loop parado raspando no mesmo semitom. As recusadas saem do jogo.

## A SÓ BEAT VOLTA PARA O BOOM BAP, E O PHONK SAI PARA UMA RÁDIO PRÓPRIA (Victor, 30/12, 00h03)
Ele não curtiu o phonk na só beat. Quer **boom bap de porão de Nova York dos anos 90**: sujo, torto, piano desafinado, bateria que estala. **Clima, nunca cópia** de melodia, sample, voz ou nome de ninguém. Não é o macio que ele recusou às 23h27.
- **Subsolo (só beat):** boom bap sujo, produzido pela Direção com bateria e instrumentos reais em CC0 (Virtuosity Drums e VSCO 2 Community Edition).
- **Rádio de phonk, separada:** *Fita 94*, *Marginal*, *Boca de Lobo* e *Contramão*. Nome com a Marca. Só cresce se ele pedir.
- **Ethereal:** as nuvens.

## RÁDIO ETHEREAL (Victor, 29/12, 23h44: "esses beats ficaram muito ethereal, vai ter que ser uma rádio ethereal")
As oito primeiras batidas nossas viram uma rádio própria: sino, coro, eco, nuvem. A **só beat** é outra coisa: seca, suja, na cara; segunda leva em `nossas/beats/seca/`. Íris pode apresentar as duas noturnas ou a Marca propõe alguém: decidir com o Victor.

## ISTO É RÁDIO (Victor, 29/12, 23h39: "precisam parecer hosts de rádio, mas gostei dos personagens, do humor, da personalidade")
A primeira versão das falas era engraçada, mas era **monólogo de palco**. A Direção reescreveu as 110 em `radios/falas.py`. Daqui em diante, toda fala faz **um serviço de rádio**, e o humor entra dentro dele:
1. **Prefixo:** nome da rádio, quem fala, sobe o som. 2. **Desanúncio:** a que acabou de tocar. 3. **Já já:** segura o ouvinte para depois. 4. **Alô:** nome, bairro, o que a pessoa está fazendo. 5. **Promoção.** 6. **Oferecimento** de marca nossa, com o ramo certo (conferir em `marca/marcas.json`). 7. **Passa a bola** para outro apresentador. 8. **Serviço:** hora, chuva, trânsito. 9. **Reação** ao que o jogador fez.
**Toda fala termina jogando para a música.** Curta, em voz alta, no ritmo da rádio: grita quem toca pista, sussurra quem toca madrugada. Uma piada por fala, nunca duas.
Nomes provisórios, para a Marca: Subsolo, Concreto, Ponte Aérea, Goma-Laca, Tamarindo, Varanda, Estrobo, Neblina, Chiclete, Bigorna, Veludo e Urgente. Conferir se existe rádio de verdade com o nome.

## O GOSTO DO VICTOR (votos de 29/12, 23h27). Leia antes de procurar qualquer faixa
| Rádio | Sim | Não |
|---|---|---|
| **Só beat** | nenhuma | as dez: Soul Run, Bap Boom, Hazy, Momentum, Kimura, Contra, Snow White, can u rap that, nighvision, La Maquina |
| **Rap gringo** | *cold* (Vincent Augustus com Hailey Good), *Suave Girls* (Def Manic com Keonna Evans) | Shine, Low, Snakes Remix, GEEKIN 2 Cobie, Ruggles, Merging Currents |
| **Metal** | *Eyesplit* (Shane Ivers) | Crust (3), Illegal Ones (2), Pressor, Heavenscape |

**O que isso diz:**
- **Beat:** boom bap macio e lo-fi de estudo **não é a dele**. Ele pediu com todas as letras: phonk de Memphis com cowbell, trap sombrio de porão com 808 estourado, trap emo de guitarra limpa, melódico triste. **A Direção está produzindo esses, originais.** Música: não procure mais beat.
- **Rap gringo:** os dois "sim" têm **voz feminina no refrão** e melodia. Procure por aí: melódico, noturno, bem gravado. Rap duro e mal mixado, não.
- **Metal:** rápido, palhetada seca, bumbo duplo, solo, produção limpa: **thrash e metal moderno**. Doom, sludge e lama arrastada, **fora**. Procure mais de Shane Ivers e parecidos.
- **Regra nova:** antes de montar página, corte você mesma metade do que achou. Melhor quatro certeiras do que oito para ele recusar sete.

## A GRADE DO VICTOR (29/12, 22h52 e 22h53). Vale por cima da tabela antiga
Ele **amou a velha guarda** e pediu: mais coisa brasileira livre, **rap gringo "coisa fina"**, **latina**, **reggae**, **duas rádios diferentes de eletrônica**, **pop, k-pop "etc. e tals"**.

| Rádio | O que toca | De onde vem |
|---|---|---|
| **Só beat** (Victor, 22h54) | batida de rap **sem voz nenhuma**, boom bap e lo-fi de rua. Locutor quase mudo, só vinheta curta | **já temos**: as dez faixas da Concreto são instrumentais. Juntar mais dez |
| **Rap daqui** | rap em português **com voz** | *Primeiro Trem* e gente nossa rimando sobre as batidas |
| **Velha guarda** (feita, ele amou) | samba, choro, marcha, 1902 a 1935 | ver "como salvar" abaixo |
| **Rap gringo** | rap em inglês **com voz**, de rua, bem produzido | CC BY e CC0 |
| **Latina** | cumbia, salsa, reggaeton, bolero | CC BY e CC0; gravação antiga já livre |
| **Reggae** | roots, dub, dancehall | CC BY e CC0 |
| **Eletrônica 1, a pista** | house, techno, eletro. Balada da Augusta, tabacaria | CC BY e CC0 (há muito) |
| **Eletrônica 2, a madrugada** | synthwave, drum and bass, ambiente, chuva no vidro | CC BY e CC0 (há muito) |
| **Pop e k-pop** | pop de rádio; grupo de k-pop **nosso, inventado** | pop: CC BY; k-pop: quase certo que composto por nós |
| **Depois** | funk e trap, pagode e forró, rock da Augusta, notícia e trânsito | como estava |

**META DO VICTOR (22h55): 30 faixas por rádio**, cerca de uma hora e meia sem repetir. Beat e as duas eletrônicas chegam lá com material livre. Rap gringo com voz, latina, reggae e pop podem parar antes: completa-se com música nossa, gente rimando ou cantando sobre batida livre. **Nunca encher com faixa fraca: 18 boas valem mais que 30 médias**, e o buraco vira locutor, notícia e propaganda. No máximo três faixas do mesmo artista por rádio. Áudio comprimido, cerca de 1 GB no total.

**Primeira leva: seis a oito faixas por rádio**, para o Victor dizer o gosto dele antes de alguém procurar as outras. Poucas e boas. Uma página só, com abas por rádio, sim e não por faixa, endereço do githack. Ordem: **rap gringo, eletrônica 1 e 2, latina, reggae, pop.**

**TODA RÁDIO TEM DJ (Victor, 22h55: "com dj no meio falando, e tals").** Fala a cada duas ou três músicas, de 8 a 25 segundos: entra por cima da introdução e cala antes da voz. Uma em cada quatro falas reage ao jogo: hora, chuva, trânsito, estação, o que o jogador aprontou ontem. **Mínimo de 60 falas por rádio**, senão em dois dias o jogador já decorou. Nomes são proposta, a Marca confere:
| Rádio | DJ |
|---|---|
| Só beat | **Quase Nada**: fala três palavras por hora, e todo mundo espera por elas |
| Rap daqui | **Ademir, o Fita**, 61 anos, dono de loja de disco, história de rua sem fim |
| Rap gringo | **Tia Brooklyn**, da Mooca, nunca saiu de São Paulo e jura que morou em Nova York |
| Velha guarda | **Seu Alcebíades**, 84, conta mentira de cada cantor e dorme no ar |
| Latina | **Marisol e Ramiro**, bolivianos da Zona Norte, casados, brigam por música e fazem as pazes no refrão |
| Reggae | **Zuzu Calmaria** (era Nena; o nome ficou com o amigo do protagonista), surfista da Baixada; quanto pior a notícia, mais tranquila ela fica |
| Eletrônica 1 | **DJ Boleto**, nunca dorme, grita, deve dinheiro para todo mundo |
| Eletrônica 2 | **Íris**, da madrugada; lê recado de quem está dirigindo sozinho |
| Pop e k-pop | **Duda e Theo**, sabem tudo de todo mundo e erram metade |
Sotaque é jeito de falar, **nunca a piada**. DJ de rádio diferente se conhece, manda indireta e um dia troca de programa.
**Texto primeiro:** dez falas de cada um, para o Victor ler e rir. Voz só depois do sim dele, e cada DJ com voz própria. Nenhuma usa a voz dos dois protagonistas nem lembra gente famosa.

**RÁDIO GROSELHA, a de notícia (Victor, 22h56: "só fala groselha o dia todo").** Nome provisório: **Rádio Urgente, "a notícia antes de acontecer"**. Sem música, só vinheta dramática para assunto nenhum. Tudo dito com seriedade total: a graça é ninguém ali perceber.
- **Arnaldo Vasconcelos Prado**, âncora, voz de fim do mundo para falar de pastel.
- **Capitão Everton**, repórter de helicóptero com pavor de altura; transmite do estacionamento e adivinha o trânsito.
- **Doutora Glória**, especialista em tudo, muda de profissão a cada entrevista.
- **Seu Jurandir**, ouvinte que liga todo dia para reclamar da mesma lombada.
- **Quadros:** "O povo quer saber" (não quer), previsão do tempo discutida em mesa-redonda, debate de quarenta minutos sobre bolacha ou biscoito, plantão que interrompe o plantão.
- **O pulo do gato:** ela noticia o que o jogador fez, e **sempre errado**: o carro que ele bateu vira "invasão de capivara", a fuga dele vira "maratona não autorizada". A previsão do tempo no meio é a verdadeira.
- **Quantidade:** 40 blocos de um a dois minutos, mais as reações. Sai da República dos Bichos e das marcas nossas; todo lado apanha igual. **Nada de pessoa, partido, emissora ou tragédia real**, nem morte ou crime contra gente comum como piada.

**RÁDIO DE METAL, alemão e dinamarquês (Victor, 22h58: "queremos um metal brabo").** Apresentam **Klaus**, alemão de Santo Amaro que veio passar uma semana em 1994 e nunca voltou, e **Mette**, dinamarquesa doce que descreve pancadaria como quem lê receita de bolo.
- **Fonte principal, achada hoje: `[addicted label]`, de Moscou.** Banda de verdade, com voz: sludge, doom, death, stoner, grindcore. São 56 lançamentos no Internet Archive, os que abri na lista em **CC BY 4.0**, em FLAC, subidos por Anton Kitaev, que é quem toca o selo. Comece por *Crust* (a-757 e a-752), *Heavenscape* (a-768), *Pressor* (a-748, a-723), *Megalith Levitation* (a-739), *Illegal Ones* (a-794), *Thy Grave* (a-792), *MxAxMxA* (a-787, thrash). Confirmar a licença também no Bandcamp do selo e ler a letra. No máximo três por banda.
- **Instrumental:** *Eyesplit*, de Shane Ivers (Silverman Sound, CC BY 4.0), e Alexander Nakarada (CreatorChords), conferindo cada página.
- **Alemão e dinamarquês de verdade, livre: não achei nenhum até agora.** Na busca do Archive vieram nove resultados e nenhum servia. Tentar Jamendo e Free Music Archive por país, só CC BY.
- **O caminho mais certo são duas bandas nossas:** uma alemã, de metal industrial, martelo e coro, e uma dinamarquesa, rápida e melódica. Letra original em alemão e dinamarquês, engraçada para quem entende (fila de banco, elevador quebrado, café frio) e apavorante para quem não entende. Nome com a Marca, revisão por quem lê a língua. **Nada que lembre banda famosa, nem uniforme, símbolo ou estética de guerra.** Só proposta, sem gastar crédito.
- **Etiqueta falsa de novo:** Deicide e Darkthrone aparecem lá como CC BY, subidos por terceiros. Fora.

**RÁDIO GOTICONA (Victor, 23h: "meio gótica, wave, synth e tal").** Post-punk, coldwave, darkwave: baixo na frente, bateria seca de máquina, synth gelado, voz grave e longe, prédio de concreto e garoa. Ele citou uma banda como **clima, só clima**: não imitar melodia, voz, letra nem capa de ninguém. Toca no porão da Augusta, no estúdio de tatuagem, no carro na chuva e na madrugada do Centro. Apresenta **Soraia Penumbra**: gótica desde 1987, voz de velório, vende seguro de vida de dia e adora o emprego. Nome da rádio com a Marca.
- **Selo `krai music`** (Internet Archive, subido pela conta do próprio selo), em russo: *The Room 23*, "Пусто" (`tr23pusto`, CC BY 4.0, 15 faixas) e *отсутствие радости* (`otradosti`, CC BY 3.0, 46 faixas). Ver o resto do selo.
- **Cold Colours**, da Finlândia: EP pela Laconia Records (`laconia002_coldcolours`, "Attribution"; confirmar a versão). Começaram tocando músicas de outros: usar só as próprias.
- **Nihilore** (nihilore.com/license, CC BY 4.0): darkwave e synthwave instrumental. Não pode mudar nem censurar o nome da faixa. Serve também à Eletrônica 2.
- **Letra em russo se traduz inteira antes do sim:** guerra, política, morte e autolesão ficam fora. Tristeza e cidade cinza, sim.
- **Uma nossa, em português:** proposta de letra, elevador parado, luz de emergência, linha azul vazia. Sem gastar crédito.
- Seis a oito na primeira leva.

**Pistas da Direção (busca de hoje; licença lida só na listagem, conferir cada página):**
- **ccMixter:** tem voz de rap e reggae em CC BY para montar por cima de batida nossa: *Leaving Babylon* (i_rebel, 126 bpm, falada, reggae), *Brake Dance* e *Me Robo El Show* (andrewfranco; a segunda é latina), *Wayo Wayo* (Jhonblack, latina e reggae), *Like A Rapper* (donnieozone). Remix pronto costuma misturar vozes de licença diferente: **abrir a lista de fontes de cada um**.
- **Free Music Archive:** gêneros Rap, Reggae - Dub, Cumbia, House, Techno, Synth Pop. Só CC BY e CC0.
- **Audionautix** (CC BY 4.0) e **Incompetech** têm latina, reggae e eletrônica; servem para loja e elevador, quase nunca para rádio boa. Passe a régua de "música de empresa".
- **zero-project** (CC BY 4.0, a página cita jogo comercial): eletrônica da madrugada.
- **Dubophonic, LCL e blocSonic:** ótimos, mas quase tudo NC. **Fora**, salvo carta do artista dizendo sim por escrito.
- **Internet Archive: a etiqueta mente.** Numa busca por CC BY apareceram faixa do 2Pac e trilha do Eminem, subidas por qualquer um. Só vale se foi **o próprio artista ou o selo dele** quem publicou, com página dele confirmando.
- **Pixabay:** licença própria, não é CC, e muita faixa é feita por máquina. Só com os termos lidos e aprovação da Direção.

**K-pop:** faixa livre de verdade quase não existe. Caminho: **um grupo inventado**, com nome da Marca, coreografia, cartaz no metrô e fã na Liberdade. Letra original em coreano e inglês, **revisada por quem lê coreano**; nunca parecido com grupo ou voz real. Escreva a proposta; não gaste crédito.

**Como salvar a velha guarda no jogo que se vende:** a gravação é livre no Brasil, mas sete das oito ainda são protegidas nos Estados Unidos. Três saídas, nesta ordem: (1) **gravações de até 1925**, já livres nos dois lugares: procure mais oito, há muito choro, maxixe e banda; (2) **regravar** com gente nossa composição já livre nos dois lugares; (3) perguntar por escrito ao IMS. As oito atuais ficam na página para ele ouvir e **não entram na versão de venda** até resolver.
Pedido do Victor, 29/12, 22h08: "precisamos de um técnico de música para entender como pôr música no jogo, trabalhar com o cara das marcas e criar rádios, com hosts, vozes diferentes e ritmos diferentes. Muito ambicioso?" **Não, se for por partes.** O difícil não é a rádio, é ter música boa e legal de graça.

## A regra que não quebra
**Zero custo e zero problema de direito.** Só música CC0 ou CC BY (com crédito), ou feita por nós. Nada de NC (não comercial), ND (não pode editar), "livre para YouTube", nem licença que proíbe redistribuir. Cada faixa com ficha: título, autor, licença, link, data e a página salva em texto. Nada de música famosa, nem versão, nem trecho, nem melodia que lembre. **Letra se lê inteira antes de entrar:** sem facção, sem ataque a grupo.
Quem fizer música para o jogo assina uma autorização simples (modelo a fazer; não somos advogados).

## Seis rádios (nome e identidade com a Marca)
| Ritmo | Quem ouve | Quem apresenta |
|---|---|---|
| **Funk e trap** | Grajaú, moto, baile | dupla jovem que se interrompe |
| **Rap e boom bap** | carro velho, barbearia | veterano de voz grave, conta história de rua |
| **Pagode, samba e forró** | boteco, churrasco, oficina | locutora risonha que manda recado para ouvinte |
| **Rock e metal** | Augusta, estúdio de tatuagem | mulher rouca da madrugada, odeia tudo com carinho |
| **Eletrônica e cloud** | tabacaria, balada, chuva à noite | voz quase sem falar |
| **Notícia, trânsito e tempo** | táxi, padaria, portaria | âncora sério, repórter de helicóptero que tem medo de altura |
Mais tarde: jazz e MPB dos Jardins, gospel, sertaneja da estrada da serra.

## Artista famoso, de graça e sem problema (pergunta do Victor, 29/12, 22h34)
- **Atual e famoso, livre para jogo que vende: quase não existe.** Nine Inch Nails (*Ghosts I-IV*, *The Slip*) é CC BY-NC-SA e o acervo do Moby (mobygratis) só libera uso não comercial. **Os dois ficam fora**, a não ser que o jogo seja de graça para sempre, e isso não está decidido.
- **Famoso e antigo, sim, e é brasileiro.** O site **Discografia Brasileira**, do Instituto Moreira Salles, separa mais de 6 mil gravações de 1902 a 1964 com selo **DP** (domínio público): Noel Rosa, Francisco Alves, Chiquinha Gonzaga, Ernesto Nazareth, João Pernambuco. Vira uma **sétima rádio, a da velha guarda**, com chiado de disco: táxi, boteco, casa de avó, elevador do hotel.
- **Conferir faixa por faixa:** autor, coautor, letrista e intérprete, porque um parceiro mais novo prende a música inteira; ler os termos de uso do site do IMS; e o ano da gravação. **Domínio público no Brasil não é no mundo:** nos Estados Unidos, gravação antiga costuma ter prazo próprio e maior. Escrever na ficha "BR sim, fora a confirmar". Antes de vender o jogo lá fora, um advogado olha.
- Outra saída: **regravar** a composição livre com gente nossa.

## O que faz parecer rádio
Vinheta, propaganda das **nossas** marcas, hora certa, previsão de `campo/unreal/ESTACOES.md`, trânsito, notícia do que o jogador fez ontem. Locutor fala por cima da introdução e cala antes da voz da música. A mesma rádio toca na loja, no carro e no vizinho, **sincronizada**: sai do carro, entra na padaria, e a música continua do mesmo ponto. No túnel falha. De fora do carro, só o grave.

## Na Unreal
MetaSounds e uma linha do tempo por rádio, que anda mesmo desligada. Arquivo em streaming. Três jeitos de ouvir: dentro do carro, pela parede e por caixinha ruim. Baixa quando alguém fala. Tiro e batida mandam mais que música.

## Por partes
1. **Uma rádio só, 20 minutos**, perfeita: cinco faixas, um locutor em texto, três vinhetas, duas propagandas. Página de ouvir para o Victor, igual à do Som, com sim e não por faixa.
2. O técnico na Unreal: carro, loja e parede, com essa rádio.
3. As outras cinco, uma de cada vez.
Vozes: texto primeiro, com a agente de Vozes. Gravar só com o sim do Victor; o crédito que resta no ElevenLabs vence em 04/01.
**Régua:** se parecer música de fundo de vídeo de empresa, está reprovada. O Som cuida de efeito e ambiente; você, de tudo que tem ritmo. Recados em `campo/equipe/musica.md`.

## Página de ouvir
A prévia dentro do Claude **bloqueia áudio que vem de outro site** (o Victor clicou e não tocou nada, 29/12). Entregue sempre o endereço do githack para abrir em aba normal, com essa frase no topo da resposta, e avise na própria página quando o som não carregar.

## Música composta por nós (Victor, 29/12, 22h37: "você consegue compor usando elevenlabs, gemini etc.; se precisar eu pago")
Letras prontas em `nossas/`: **Primeiro Trem** (rap, a voz em português que faltava) e **Última Balsa** (emo, a banda do Marcinho). Regras em `campo/VENDA.md`.
**Teste, com o crédito que já existe e nada mais:** uma versão de cada, cerca de 2 minutos, **teto de 3.700 créditos no total** (900 por minuto; peça UMA variante e confira o custo antes de gerar). O resto do saldo é das falas dos dois protagonistas e vence em 04/01. Ninguém compra, renova nem muda plano: isso é do Victor.
Use o mesmo caminho das Vozes, com a chave que já é segredo do repositório. Cada faixa com ficha: modelo, data, plano ativo, pedido usado, créditos gastos. Entregue o arquivo dentro da página, para tocar em qualquer lugar.
**Régua:** a letra tem de ser entendida de primeira, sotaque de São Paulo, nada de voz de propaganda. Se sair com cara de máquina, diga que saiu, não enfeite.
