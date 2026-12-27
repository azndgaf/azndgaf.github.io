# Voz do jogador, diálogos em três etapas, celular, denúncia e armas (27/12/2026)

## 1. Voz do nosso personagem
- Uma voz principal, brasileira, de qualidade alta e pouco usada. Buscar na biblioteca do ElevenLabs pela API: português do Brasil, categoria profissional (clone de alta qualidade), ordenar pelo menor uso (caracteres gerados no ano e número de pessoas que adicionaram), descartar as mais populares. Separar 10 candidatas (5 de homem, 5 de mulher) e gravar a mesma fala de teste em cada uma na `vozes.html`, com o número de usos ao lado, para o Victor escolher de ouvido.
- Gerar no melhor modelo e na maior taxa que o plano permite; guardar em Opus de 96 kbit/s.
- Prazo: o crédito acaba em 4/1/2027 e não renova. TODAS as falas do jogador precisam estar escritas e gravadas antes disso; depois não dá para gravar fala nova na mesma voz sem pagar. Fazer o orçamento de letras antes de gravar (seção 6).
- Som "vindo de nós": a fala do jogador não tem posição no espaço (centro, sem atenuação por distância), gravação seca e próxima, um pouco mais de grave; em terceira pessoa, sai do personagem mas sempre perto. Depois de 250 a 400 ms vem a resposta, essa sim posicionada na pessoa.
- A boca dos dois mexe; legenda "Você:" e "Homem:" ou "Mulher:".

## 2. Diálogo em até três etapas
Atos do jogador: **C** conversar, **I** insultar, **A** apaziguar, **S** desculpar-se, **D** despedir.

| Depois de | Opções na etapa seguinte |
|---|---|
| (início) | C, I |
| C | C, I, D |
| I | I, A, S, D |
| C, C | D, I, C (a pessoa encerra com simpatia) |
| C, I | S, I, D |
| I, A | D, C, I |
| I, S | D, C |
| I, I | I, A (mais difícil), D |

Exemplos pedidos: C-C-D, I-A-D, I-I-I, C-I-S, C-C-I.

- Cada pessoa tem humor de -2 (hostil) a +2 (caloroso), que começa pela personalidade (paciência, simpatia, coragem) e pela situação (com pressa, na chuva, trabalhando) e muda a cada ato. A resposta sai do par (ato, humor).
- Desfechos: despedida cordial (a pessoa lembra de você e pode cumprimentar depois); vai embora sem responder; responde atravessado; devolve o insulto; empurra (física do esbarrão); briga (só adulto que não seja idoso, raro, pela coragem); foge; chama a polícia se foi ameaçada ou depois de três insultos, com chance baixa.
- Apaziguar funciona conforme a paciência da pessoa e quantos insultos vieram antes. Desculpar-se depois de um insulto sobe o humor em um ponto, não zera.
- Falas CURTAS: jogador até 8 palavras, resposta até 12. Nenhuma repete enquanto houver inédita.
- Assunto do "conversar" pela situação: tempo, hora, lugar, o que a pessoa está fazendo (esperando ônibus, vendendo, no intervalo, passeando).
- Opções aparecem por 4 s com as teclas 1, 2 e 3; sem escolha, a conversa termina sozinha.
- Limites: insulto é xingamento comum de rua, nunca sobre cor, origem, sexo, orientação, religião, deficiência ou condição social. Criança só tem conversar e nunca entra em briga; idoso não briga.

## 3. Gente ao telefone
- Monólogos de 40 a 80 palavras, com pausas de 1 a 3 s para o outro lado da linha, de quem fala de trabalho, família, entrega, reunião, cobrança, combinado de almoço. Empresas e nomes inventados.
- Celular na orelha ou fone, gestos de quem fala, boca mexendo; volume cai com a distância; quem passa ouve um trecho, não o começo sempre.
- 40 monólogos para começar, divididos entre as vozes aprovadas, combinando com o perfil da pessoa (vestuario.json).

## 4. Celular do jogador
- Uma tecla puxa o aparelho (animação de tirar do bolso). Em primeira pessoa o celular aparece na mão; em terceira, o personagem olha para ele. O jogo não pausa; andando com o celular na mão o passo fica mais lento e a chance de furto do aparelho sobe (dado real da avenida).
- Aparelho genérico, sem marca, com tela desenhada em tempo real. Interface própria, na identidade do menu.
- Aplicativos da primeira versão: corrida por aplicativo (marca fictícia, a mesma dos carros com letreiro no para-brisa), 190 Polícia, 192 SAMU, 193 Bombeiros, mapa.
- **Corrida:** escolhe o destino no mapa, vê preço e espera; um carro de aplicativo que já está no trânsito é designado e vem dirigindo até você; mostra modelo, cor e placa genérica; você entra atrás; viagem em tempo real com opção de pular.
- **190:** escolhe o tipo de ocorrência; atendente responde em uma frase; viatura sai da base mais próxima (há uma base comunitária em x -11, lado ímpar) e o tempo de chegada depende da distância e do trânsito. Se você está procurado, ligar revela onde você está.
- **192:** para pessoa ferida por perto; ambulância chega, socorristas atendem e levam.
- **193:** incêndio, batida com gente presa, árvore caída.
- O celular pode cair num esbarrão forte e pode ser roubado.

## 5. Denúncia de crime, refinada
1. O crime acontece. Testemunha é quem tem linha de visão, dentro do alcance de vista dela (luz, distância, óculos) e está prestando atenção.
2. Cada testemunha decide pela personalidade: ignora, filma, grita, liga para o 190, ou corre até um policial que ela mesma esteja vendo.
3. A ligação dura de 10 a 20 s. Nesse tempo dá para impedir (derrubar ou tomar o celular), o que é outro crime.
4. A denúncia leva uma descrição com qualidade de 0 a 1, conforme distância, luz e tempo que a testemunha viu: sexo, altura, cores da roupa, veículo, cor e parte da placa.
5. A polícia procura numa área e por um tempo que dependem dessa qualidade, e reconhece por semelhança com a descrição. Trocar de roupa ou de veículo reduz a semelhança.
6. Na tela: aviso discreto de "denúncia em andamento", testemunha marcada no minimapa enquanto liga, estrelas pelo tipo de crime.
7. Câmera de rua em poste aumenta a qualidade da descrição dentro do cone dela.

## 6. Orçamento de letras do ElevenLabs (crédito visto na v35: 82.212)
| Bloco | Conta | Letras |
|---|---|---|
| Falas do jogador | 180 falas × 35 | 6.300 |
| Respostas das pessoas | 240 falas × 2 vozes × 40 | 19.200 |
| Monólogos ao telefone | 40 × 350 | 14.000 |
| Atendentes 190, 192, 193 e motorista de aplicativo | 60 × 45 | 2.700 |
| Comerciante de armas e porteiro | 40 × 45 | 1.800 |
| Sobra para as frases curtas do recado CE | | cerca de 38.000 |
Conferir o crédito real antes e avisar se não couber.

## 7. Armas
- O personagem começa sem nenhuma.
- Primeira versão: mãos; objeto improvisado (garrafa, barra); revólver calibre 38; pistola 9 mm; espingarda calibre 12 depois. Nomes genéricos, sem marca de fabricante.
- Candidatos com licença de só crédito no Sketchfab (conferir licença, tirar marca e gravação): "Revolver .38" (marcosgon, 3.527 faces), ".38 Snub Nose Revolver" (Ashe52, 3.237), "Low Poly .38 Detective Revolver" (samanthacford, 2.044); espingarda de repetição de TastyTony (1.444 faces) e tris09 (4.391). Pistola: procurar de novo, a minha busca não trouxe resultado.
- Comportamento: recuo, munição contada, recarga, barulho com raio que gera pânico e ligações para o 190, estrelas sobem depressa.
- Alvos e violência: ver a seção 9 (atualizada em 27/12 às 14:50, substitui o limite antigo de "pouco sangue").
- Dinheiro: falta definir com o Victor como o personagem ganha dinheiro; por ora, carteira inicial fixa.

## 8. Comerciante de armas
- Primeiro ponto: um predinho inventado na Rua Augusta, no trecho que desce para o centro. Endereço e fachada inventados, sem copiar imóvel real nem comércio real.
- Prédio antigo de três andares sem elevador: porta de ferro com olho mágico, corredor estreito, escada de degraus gastos com corrimão, patamar com lâmpada pendurada.
- Sala no segundo andar com cara de muquifo: reboco manchado e descascando, fiação aparente, lâmpada nua, piso de taco solto, colchão no chão, cadeiras de plástico, mesa de fórmica, ventilador, TV ligada, geladeira velha, cortina improvisada, janela com grade e vidro sujo por onde entram feixes de luz com poeira (volumétrico), cachecol e pôster do time inventado.
- Materiais e objetos: Poly Haven e ambientCG (domínio público) para reboco, concreto manchado, madeira velha, tecido, móveis; o resto por roteiro de Blender.
- O comerciante: postura e atitude de quem manda no lugar, corrente, relógio, boné ou cabeça raspada, tatuagem no braço. Rosto e tom de pele sorteados do elenco geral, como todo mundo. Roupa: camisa de um time INVENTADO (listras pretas e brancas; clube e torcida com nome e escudo nossos) ou polo da marca fictícia **Lagosta**, com uma lagostinha bordada no peito (desenho nosso).
- Tem falas próprias; não vende se você o insultou, se há polícia por perto ou se você chegou com três estrelas ou mais. Um ajudante na porta decide se você sobe.
- Outros pontos depois, espalhados por tipos diferentes de bairro (fundo de bar no centro, oficina em bairro de classe média, galpão em área industrial, viela na periferia), sempre em endereço inventado.

## 9. Alvos e nível de violência (pedido do Victor, 27/12 às 14:50)
- **Alvos:** todo adulto, todo veículo, todo objeto e toda estrutura do mundo pode ser atingido, inclusive idosos, policiais, motoristas, o comerciante e o próprio jogador. **Única exceção: criança.** Criança continua no mundo e reage (corre, chora, é puxada ou carregada pelo adulto que a acompanha, some da área de perigo), mas não recebe dano, não cai ferida e a mira não trava nela. É a mesma regra dos jogos grandes do gênero.
- **Nível de violência escolhido pelo jogador**, nas opções, com aviso de conteúdo para maiores de 18 na primeira vez:

| Nível | O que se vê |
|---|---|
| 0 Sem sangue | impacto, reação e queda, nada de sangue |
| 1 Leve | o de hoje: machucado comum, pouco sangue |
| 2 Moderado | ferida no ponto atingido, roupa manchada, respingo pequeno, poça pequena |
| 3 Realista | ferida conforme a arma e o lugar do corpo, sangramento em volume plausível, poça que cresce devagar, hematoma, a pessoa manca ou segura o ferimento; nada de jato de cinema |
| 4 Exagerado | muito sangue: jatos, respingo em parede, carro e roupa de quem está perto, poças grandes, rastro |

- **Técnica:** sangue como decalque projetado em corpo, roupa, chão, parede e lataria; partículas no impacto; a poça usa o mapa de altura do asfalto e escorre para as depressões como a água da chuva; a chuva lava com o tempo; pegada e marca de pneu depois de passar por cima; quantidade e duração limitadas por nível para caber no orçamento.
- **Ferida no corpo:** camada de textura por região do avatar, ligada ao ponto e à força do impacto da física.
- **Mutilação (membro separado):** não entra nesta etapa; exige refazer os modelos em partes. Fica como decisão futura.
- Padrão ao instalar: nível 2. O nível vale para sangue e ferida; o comportamento das pessoas (pânico, fuga, denúncia, socorro) é o mesmo em todos.

## 10. Cenário um pouco destrutível e marca de bala por superfície (pedido do Victor, 27/12 às 14:50)
Cada superfície do mundo ganha uma etiqueta de material. O tiro consulta a etiqueta e escolhe marca, partícula, som e se atravessa ou ricocheteia.

| Material | Marca | Efeito |
|---|---|---|
| Concreto e granito | cratera de 2 a 4 cm com lasca | nuvem de pó cinza, fragmentos; ricochete em ângulo raso (menos de 15 graus) |
| Reboco | cratera rasa e maior, tijolo aparecendo no fundo | pó claro, pedaços caem |
| Pastilha e azulejo | peças soltas em volta do furo | cacos caindo |
| Vidro comum | furo com trincas em raio e em anel | no segundo ou terceiro tiro o pano quebra e cai em cacos |
| Vidro temperado (vitrine, janela lateral de carro) | o pano inteiro se desfaz em grãos | chuva de grãos, vão aberto |
| Vidro laminado (para-brisa) | furo com teia de trincas, não cai | fica opaco onde trincou |
| Chapa de aço (lataria) | furo com borda afundada e anel de tinta lascada | faísca; atravessa e sai do outro lado |
| Aço grosso (poste, gradil) | mossa com tinta lascada | faísca, ricochete |
| Madeira e tronco | furo com farpas; casca arrancada | lascas |
| Asfalto | cova pequena | pó escuro, ricochete |
| Plástico (cone, lixeira) | furo limpo | o objeto se mexe com o impacto |
| Água e poça | nada | respingo |

- Marcas como decalques com relevo próprio, em fila de até 200 (as mais antigas somem primeiro); molham e brilham na chuva como o resto da superfície.
- **Destruição em três degraus:** (1) marcas, em tudo; (2) objetos que quebram: vidros, lixeira, cone, placa, mesa e guarda-sol de ambulante, vidro de ponto de ônibus, paraciclo, partes de banca; poste e semáforo entortam ou caem com batida de carro forte; árvore solta folhas e galhos finos; (3) pedaços pré-cortados em quinas de prédio, colunas, muretas e canteiros, que lascam e soltam entulho, sem derrubar prédio.
- Peças do degrau 3 cortadas antes, no Blender, por fratura em células; no jogo só trocam de inteiras para quebradas e viram corpos físicos.
- Entulho e cacos têm peso, podem ser chutados e somem depois de um tempo ou quando a limpeza passa. A cidade conserta com o tempo (item já pedido: obras que reconstroem).
- Carro em batida forte também quebra o que está no degrau 2.

## 11. Voz escolhida e pensamentos do personagem (27/12, 15:32)
- Voz do personagem principal: **Lax Whisper**, da biblioteca do ElevenLabs, nas falas e nos pensamentos (decisão do Victor; substitui a escolha anterior, MarcusAlemao, que volta ao elenco dos pedestres).
- Pensamentos: falas curtas na cabeça do personagem, na mesma voz, com reverb leve (cauda curta, uns 15% de efeito, um pouco mais abafado), sem posição no espaço, legenda em itálico. Disparados pela situação: chuva, fome, polícia por perto, batida, alguém conhecido, lugar novo. Nunca repetem enquanto houver inédito; no máximo um a cada 40 s.
- Orçamento: umas 60 falas de pensamento, cerca de 2.400 letras.
