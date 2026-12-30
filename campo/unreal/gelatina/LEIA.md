# Bala de verdade, corte de verdade, câmera da bala (Victor, 30/12, 14h17)

## Versão 11 (30/12, noite): peso e batida medidos
Corpo de 76 kg com o peso certo em cada parte, atrito de pano no chão, soco pela velocidade da luva, tiro que não arremessa. Tabela do antes e depois em `../FERIDAS.md`.

## Versões 9 e 10 (30/12, 18h45): lâminas, batida, ralado e atropelamento
A regra toda está em `../FERIDAS.md`. Arquivos novos: `src/laminas.js` (facão, faca, estilete, vidro, punhal, na mão), `src/contato.js` (batida e arrasto), carrinho de teste em `src/sala.js`.
Provado aqui: antebraço decepado com 103 J, sobrando 43; tronco e cabeça seguram o facão; atropelado a 30 por hora voa, rala mão, cotovelo e rosto e deixa rastro. **Não medido:** fluidez na máquina do Victor.

## Versão 8 (30/12, 18h15): o primeiro soco em primeira pessoa (`src/soco.js`)
**Sangue da versão 7: o Victor aprovou ("achei o sangue top"). É o padrão do jogo.**
1. **Golpe:** sai da guarda, recua um tico, acelera, encosta e volta. Jab de esquerda, direto de direita. Clique no lado da cabeça vira cruzado. A outra mão protege o queixo.
2. **Peso:** no contato o tempo quase para por 4 a 6 centésimos, a câmera avança e a imagem treme pouco. O pescoço amolece por meio segundo e a cabeça gira para onde o soco mandou.
3. **Rosto:** afunda onde pegou e treme mais embaixo do que em cima. Fica vermelho na hora, incha, escurece com o tempo. Repetir no mesmo osso abre corte, que escorre e suja a luva.
4. **Corpo:** soco na barriga dobra e deixa sem ar. Nocaute quando a vida acaba, ou por sorte em golpe forte com pouca vida.
5. **Clique rápido** fica guardado por 0,4 s, para o combo sair.
**Falta:** ele se defender e bater de volta, som próprio de luva, gancho por baixo e esquiva.

## Versão 7 (30/12, noite): o sangue na parede. O Victor viu: "escorre e fica mais largo, geralmente é o contrário". Estava certo
**O erro:** a mancha inteira andava e se espalhava para os lados. Na parede de verdade os lados grudam e só a ponta de baixo avança.
1. **Escorrido novo** (`src/escorridos.js`): cabeça cheia na frente, rastro mais fino atrás. Cada pedaço de rastro gasta sangue da cabeça, então ela afina, anda aos trancos e para com um pinguinho na ponta. Dois que se encontram viram um; quem passa em trilha molhada vai mais longe.
2. **Gota pequena nunca escorre.** Só desce onde juntou bastante.
3. **Gota na parede é mancha chata**, não bolinha de vidro. As que se encostam viram uma mancha só. Muito mais pontinho fino do que gota média; miolo carregado.
4. **Buraco na parede** não tem gota boiando em cima.
**Para a Unreal:** a regra é a mesma (cabeça que gasta volume, rastro fino que fica). Nunca espalhar a mancha para os lados na parede. No chão continua a poça.
**Falta:** escorrer em volta de quina e rejunte, e o mesmo escorrido na pele e na roupa. Fluidez na máquina do Victor não foi medida nesta versão.

## Versão 6 (30/12, 17h40): o corpo aprendeu com os vídeos
Veja `../VIDEOS-VISTOS.md`. Quem leva na perna inclina, olha para a ferida, põe a mão nela e abre o outro braço para equilibrar. Segura o ferimento por 9 a 21 s, não 3. Perdendo sangue, fica tonto e balança antes de cair. Quem cai de costas ainda vivo senta primeiro.

## Versão 5 (30/12, 17h): o esqueleto. O Victor achou "meio estranho", e estava
**O que estava errado:** a cintura girava como parafuso, a perna abria demais quando caía, todos ficavam na mesma pose com os dois joelhos dobrados, e quem levava tiro na perna continuava pisando nela.
1. **Junta com alcance de gente** (`LIMS`, em graus): lombar gira 9 e dobra 55; quem gira é o peito (35) e o pescoço (75); joelho 0 a 135, nunca para trás; cotovelo 0 a 145; tornozelo 48 para baixo e 18 para cima. **Valores médios de adulto, para jogo.**
2. **Peso numa perna só:** a de apoio estica, a outra descansa, o quadril inclina e a coluna compensa. Troca de lado a cada 4 a 11 segundos. Cada um tem a sua postura.
3. **Perna ferida não recebe peso:** ela dobra, o pé sai do chão e o corpo vai para a outra. Feridas as duas, cai.
4. **Quem cai vivo tenta se aparar:** braço para a frente ou para trás, conforme o lado, e o queixo protege a cabeça. Quem morreu na hora não apara nada.
5. **Ombro mais largo** (`manequim.js`, aviso ao Designer): deltoide e trapézio; antes o pescoço parecia comprido.
**Na Unreal:** os mesmos limites no Physics Asset. Lá existe clavícula, que falta aqui: o ombro sobe junto quando o braço sobe. **Falta:** dedos que fecham e abrem, e a clavícula.

**30/12, 16h25: QUARTA VERSÃO. Victor:** "melhorou muito, mas o splash nas paredes tá bizonho; refinar as camadas, o dano."
- **O defeito:** poucas gotas, grandes, todas escorrendo em faixa. **O conserto** (`src/pintas.js`): até 2.600 gotinhas por tiro, com arrasto do ar, queda e leque. Cada uma cai no lugar calculado, na hora certa (vale na câmera lenta), redonda se bateu de frente e esticada se bateu de lado, e seca pelo tamanho. Só a gota pesada entra no líquido e escorre, em fio fino. Outro corpo no caminho tapa a parede e fica sujo.
- **Parede com o dobro de nitidez** (1,3 mm por ponto), calculada só onde há líquido.
- **Miolo:** esqueleto, órgãos e gota com fio, do Designer; por cima, a ferida fresca fica encharcada, sem gordura amarela limpa. Pedacinho de tecido e de osso sai com a bala.
- **Na Unreal:** Niagara para a gota no ar; decalque instanciado para a pinta; Render Target só para a gota pesada.

**30/12, 15h55: TERCEIRA VERSÃO. O Victor pediu:** "todas as camadas que um humano tem, todos os órgãos, onde tem mais sangue tem mais sangue; física real; certas armas têm impacto; o que acontece na parede; como é a cápsula de cada calibre; o sangue tem que ser líquido, com a exata viscosidade do sangue; estude bem a cor e a textura."
- **Camadas:** pele, gordura (grossa na barriga, fina no braço), músculo com fibra, osso com miolo poroso. A cor sai da fundura do buraco, não de textura colada.
- **13 tecidos** (`src/orgaos.js`, tabela única): cérebro, coração, pulmão, fígado, estômago, baço, rim, intestino grosso e fino, bexiga, traqueia, artéria, veia. Cada um tem forma, cor por dentro e por fora, quanto sangra, tom do sangue e reação (falta de ar, dobrar de dor, perna que apaga com a coluna, queda em segundos com o coração). **São regras do jogo, não medicina.**
- **Sangue com número de laboratório:** densidade 1055 kg/m³, viscosidade 4,8 mPa.s em fluxo rápido, tensão superficial 60 mN/m (Laan e outros, material suplementar). Na parede vale a conta do filme fino, velocidade = densidade x gravidade x espessura² / (3 x viscosidade). No chão, a poça para na espessura em que a tensão segura a borda. A tensão enche o que é côncavo e segura a ponta.
- **Cor:** verde e azul somem em centésimos de milímetro, o vermelho atravessa mais. Fino é vermelho, fundo é quase preto. Artéria mais viva, veia mais escura, e o tom viaja junto com o líquido. Secando, vai para o marrom, primeiro na beira (feito pelo Designer).
- **Armas** (`ARMAS` em `src/app.js`): empurrão, furo, cratera, caco, poeira e cápsula de cada uma. A doze só solta o cartucho ao puxar a telha; o revólver guarda e despeja os seis.
- **Parede** (`src/impacto.js`): mapa de fundura em milímetros. Esmalte lasca, aparece a massa, depois o tijolo.
- **Membro cai** quando o osso parte e metade da carne some, ou quando a fatia toda fica fina.

**30/12, 15h: SEGUNDA VERSÃO. O Victor disse da primeira:** "os bonecos tão duros não, achei paia, eles precisam ter reação ao impacto; achei o sangue muito mal trabalhado; precisa do designer de interiores pra deixar as coisas lindas."
- **Corpo com juntas e músculo** (`src/boneco.js`, motor Rapier, Apache 2.0): 14 ossos, cada junta com limite e força. Fica de pé porque os músculos seguram, não porque está pregado. O tiro empurra o osso atingido, o tronco gira para o lado do impacto, um pé sai para buscar o peso, a mão livre vai ao ferimento. Osso quebrado perde a força. Sem força, cai mole, cada vez de um jeito.
- **Membro por um fio se rompe:** a fatia que perdeu dois terços não segura o peso. Toco sangra em pulso e a pessoa enfraquece até cair.
- **Sangue líquido** (`src/sangue.js`): chão e parede são campos de altura em milímetros. A gota entra com o volume que tem, o excesso anda, a poça cresce e junta, a parede escorre. Cor pela espessura: fina é clara, funda é quase preta. Mais névoa, fios em fila, roupa que encharca em volta do furo e filete que desce pela pele.
- **Na Unreal:** Physical Animation e Physics Control no esqueleto; o campo de altura vira Render Target no chão e na parede perto do corpo; a roupa encharca por máscara na textura da pessoa.

**Pedido:** "o gore perfeito mesmo. Física de desmembramento a depender da arma e de como o tiro acerta. Que dê pra cortar um braço ou uma cabeça atirando uma bala do lado da outra; vários balins de uma 12 causam um spread maior. Estudos de gelatina balística. Munição é projétil real que sai da arma, atinge o alvo e causa dano. Bullet cam configurável: sempre, só no último inimigo, chance aleatória ou desligada. E a câmera lenta que mostra o cara tomando o tiro."

**Prova jogável: `ver.html`** (navegador, sem instalar). Fonte em `src/`. Os números são do jogo, não de arma real.

## As cinco ideias, já provadas aqui
1. **A bala existe.** Sai do cano, viaja, perde força a cada milímetro de carne e mais no osso, desvia, sai do outro lado e pode acertar quem está atrás.
2. **O corpo é matéria, não vida.** Uma grade guarda carne e osso. Cada tiro **remove** o que estava no caminho.
3. **Ninguém manda cortar.** Depois do tiro o programa pergunta: o que ainda está ligado? O que perdeu a ligação cai, com o peso que tem. Por isso três tiros lado a lado derrubam o braço e três espalhados não.
4. **Dois vãos.** O estudo de gelatina mostra um vão grande que abre e fecha em milésimos, e um menor que fica. O grande só aparece na câmera lenta e balança o corpo; o que fica é o buraco.
5. **A 12 são nove balas.** De perto entram juntas e abrem um buraco só; de longe, nove furos. Não há regra de "dano por distância": sai da conta.

## Para a Unreal
| No navegador | Na Unreal 5.9 |
|---|---|
| Bala andando em passos de 6 mm dentro do corpo | projétil próprio em C++ ou Blueprint: varredura por quadro fora do corpo, passo fino dentro |
| Grade de 12,5 mm no corpo inteiro | **grade por membro, presa ao osso do esqueleto** (cabeça, tronco, braço, antebraço, coxa, perna), de 10 mm, só acordada quando a pessoa leva tiro |
| Malha refeita no pedaço atingido | malha dinâmica para o miolo da ferida; a pele do personagem é escondida por máscara no buraco |
| Procura do que está ligado | igual, por membro. Cortou: solta o osso, ativa a física e veste a tampa com o miolo da grade |
| Corpo de 14 ossos com músculo | corpo com músculo: cede no lugar do tiro, a mão vai ao ferimento, tenta ficar de pé, cai do seu jeito |

**Orçamento:** 2 ms no quadro do tiro, zero nos outros; até 4 pessoas com grade acordada, as mais antigas viram malha parada.

## Câmeras (menu)
- **Da bala:** Sempre, Só no último, Às vezes, Desligada. "Último" é o último inimigo de pé, e só se o tiro for derrubar.
- **Lenta na queda:** Ligada ou Desligada. Recua, gira devagar em volta de quem cai, volta ao normal em meio segundo. Clicar pula.
- A câmera escolhe o lado sem parede nem corpo na frente.

## Ainda falta aqui
Reação de gente (é boneco duro), roupa que rasga como pano, pele descolando do osso, osso que lasca, respingo com névoa fina. **Fonte da gelatina:** Carr, Stevenson e Mahoney, 2018, revisão sobre gelatina em balística de ferimento (PMC6208714).
