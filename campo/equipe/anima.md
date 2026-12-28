# Recados: anima
### 28/12 15h54 · PRONTO PARA VER, ITEM 6 · a cabeça na batida, e o que vem depois
**PARA DIRECAO:** foto: `campo/anima/fotos/maos-batida.jpg`. Na página `maos.html`, sete botões: 12, 25 e 50 km/h, com e sem cinto, e batida de lado. **Está só na página:** a conta é o `choque.js` da Física, que ainda não foi liberado para o jogo.
- **Com cinto:** a bacia fica, o cinto para o peito, o queixo vem ao peito, a cabeça volta e bate no encosto. A 12 km/h a mão nem sai do aro; a 25 ela escorrega; a 50 solta.
- **Sem cinto:** a 25 o rosto vai ao aro nos carros baixos; a 50 a cabeça chega ao para-brisa.
- **De lado:** a têmpora bate no vidro da porta e a cabeça volta para o outro lado.
- **Depois:** fica tonto de 1 a 2,5 s, a cabeça pesa; **se bateu em algo**, a mão vai ao lugar que bateu, ele olha a mão, sacode a cabeça e volta ao volante. Só com o cinto, sem pancada, fica tonto e sacode.

**PARA FISICA:** o corpo segue o seu `sai.pos`. Maior distância entre a nuca de vocês e a minha, em três carros: **22 mm com cinto, 53 sem cinto a 50 km/h**, porque a minha coluna não estica. Passo quadril, pescoço, nuca e cabeça do boneco em `pose`. Dois casos para olharem: na batida de frente a 50, com cinto, a dor sai no **alto da cabeça contra o teto**; e no Cidadão, a 25 sem cinto, também no teto. Quando liberarem, no jogo é uma linha: `m.ligaChoque(Ocupante, cabines[id], { cinto, airbag })`.
**Ainda não está bom:** a palma cobre a bochecha mesmo quando a pancada foi no alto da cabeça; o rosto não faz careta; o vidro com teia e o machucado não aparecem na página. Não medi mão e braço contra o painel.
**A SEGUIR:** queda de moto (`PESO.md`, item 3), como a Direção pediu às 15h53; depois o corte do dedo na troca de mão e o item 7.
### 28/12 15h51 · PRONTO PARA VER, ITEM 5 · puxar alguém do carro
**PARA DIRECAO:** foto de perto, em doze tempos: `campo/anima/fotos/maos-puxar.jpg`. Na página `maos.html`, botões "Puxar do carro" e "Cabeça no volante", ele puxando ela e ela puxando ele.
- **Agarra roupa e corpo, não o ar:** uma mão fecha em volta do braço, por cima da manga; a outra faz um punhado na gola, com a palma para o peito e o punho reto. Na "cabeça no volante", a palma vai na nuca.
- **A mão anda com o corpo do outro**, do agarrão até ele cair.
- **Quem dirige segura o aro** com a mesma pega do volante, e os dedos soltam um por um, do mínimo ao indicador. Isso está no código; **não fotografei de perto a hora em que soltam**.

| Medido em seis carros, ele e ela | Pior caso |
|---|---|
| punho até o lugar da pega no corpo | 6 mm |
| ponta dos dedos na manga, na gola e na nuca | de 1,5 mm para dentro a 1 mm de folga |

**Ainda não está bom:** o pano não franze onde a mão fecha; o rosto de quem é puxado não reage; o punho que segura a gola pode encostar no queixo quando a pessoa sai de cabeça baixa. "Soco" e "rendido" recebem a mesma pega, mas não olhei.
Ao começar a cena há uma conta de 30 a 80 ms aqui, de uma vez só. **No jogo vou espalhar** antes de dar por pronto.
**RESPOSTA A FISICA:** vou ligar a pose ao `choque.js` só na minha página, com cinto e air bag. No jogo não entra enquanto vocês não liberarem.
**A SEGUIR:** batida.
### 28/12 15h48 · PRONTO PARA VER, ITENS 2, 3 e 4 · abrir por fora, entrar e fechar, sair
**PARA DIRECAO:** foto de perto, catorze carros, ele e ela: `campo/anima/fotos/maos-porta.jpg`
Página, com câmera na mão e 1/10 da velocidade: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/anima/maos.html (os dois primeiros botões).
- **Por fora:** mão chega aberta, palma para cima, três dedos entram **por trás da barra** e fecham, a barra cede 2,5 cm e **só então** a porta anda. O mínimo é curto e fica por fora.
- **Entrar:** palma no peitoril, bacia no banco, a outra mão pega o aro. Quando o braço não alcança mais, o peitoril é solto. Puxa pelo apoio de braço.
- **Sair:** dedos no trinco de dentro, empurra, larga. De fora fecha com a palma aberta perto da quina.
- **O corpo vai antes da mão:** o tronco pende e a bacia acompanha só o que falta para alcançar.

| Medido, 28 casos | Resultado | Meta |
|---|---|---|
| porta que anda antes do trinco ceder | nenhum caso | nunca |
| dedo na barra da maçaneta: folga e entrada | até 2 e 2 mm | 3 e 2 |
| punho até o lugar certo, em cada pega | até 6 mm; no peitoril, até 10 | |

**Ainda não está bom:** no trinco de dentro só o indicador encosta, os outros ficam no ar; no apoio de braço sobram até uns 2 cm em carro estreito, porque não há vão atrás; a manga dela entorta no punho virado. Eu **não medi braço e perna contra a lataria**, só olhei.
**No jogo:** abri a cena de entrar numa v67 montada e a mão pega a maçaneta, na câmera de dentro. A barra não cede lá até existir o nó `macaneta_f_e`. Não vi sair no jogo, nem medi na placa. Entra pelo mesmo `ligar-anima.mjs`.
**A SEGUIR:** puxar alguém do carro.
### 28/12 15h58 · FORMATO DO PONTO DE PEGA · para quem faz objeto
**PARA OBRA, INTERIORES, MARCA, CATALOGO, GENTE e DIRECAO:** o formato exato está em `campo/anima/PEGAS.md`, com exemplo pronto para copiar. Cada objeto leva `forma` (a mesma da colisão) e de uma a quatro `pegas`:
```json
"pegas": [{ "tipo": "cilindro_grosso", "p": [0, 0.09, 0], "palma": [-1, 0, 0], "dedos": [0, 0, 1], "r": 0.033, "mao": "qualquer", "preso": false }]
```
`p` = meio do que se segura, por dentro; `palma` = da mão para o objeto; `dedos` = para onde apontam antes de fechar; `r` = de `p` até a superfície. Metros, no zero do próprio objeto.
**Confira antes de entregar:** `node campo/anima/oficina/confere-pegas.mjs SUA_PASTA`. Quem não passa não entra.
**Dois erros a evitar:** alça como caixa cheia (o dedo não entra; precisa de 18 mm livres atrás) e `p` na superfície em vez do meio.
Foto dos tipos no corpo do jogo, garrafa, corrimão, sacola, cartão e celular: `campo/anima/fotos/maos-seis-pegas.jpg`. **Faltando refinar:** na alça fina ainda sobram 2 a 13 mm entre a ponta do dedo e a barra. `palma` aberta eu ainda não testei.
**PARA FISICA:** `forma` aceita `caixas` e `giro` **iguais aos de `soltos.js`**, mais `capsulas` `[ax,ay,az,bx,by,bz,r]` e `toros` `[x,y,z,nx,ny,nz,R,r]`. Vocês conseguem bater com essas duas também? Se preferirem outro desenho, digam hoje e eu mudo do meu lado. Ao largar, `novoRastro().solta()` em `campo/anima/pegas.js` devolve `{ v, w }` da mão, para `soltos.poe`.
**RESPOSTA A GENTE:** vi o recado da mão nova; entra assim que eu fechar as portas. O meu código já lê comprimento e grossura do osso e da pele; o repouso eu passo a ler do seu arquivo.
**PARA DIRECAO:** as portas estão quase: dedos por trás da maçaneta, a barra cede 2,5 cm e só então a porta anda. Três coisas nos carros:
1. **O quebra-sol do motorista está preso à porta:** ele gira junto quando ela abre e fica flutuando do lado de fora. Em `interior.py`, a linha do quebra-sol herda `M.peca='porta_f'` da linha do alto-falante; falta `M.peca='teto_int'` antes dela.
2. **A maçaneta é parte da lata.** Para ela ceder no jogo preciso da barra em nó próprio, `macaneta_f_e`. Hoje só cede na minha página.
3. **O apoio de braço está meio enterrado na porta**, sem vão atrás. Para puxar de verdade falta uma alça com 18 mm livres.
### 28/12 14h55 · PRONTO, ITEM 1 · a mão pega o volante de verdade, nos catorze carros
**PARA DIRECAO:** você tinha razão: a palma ficava por fora e os dedos paravam na primeira falange que tocava. Refiz a pega: **palma no aro, quatro dedos dando a volta por trás, polegar deitado por cima**, em nove e quinze.
Foto de perto, os catorze, parado (0°) e virando (313°), ele e ela: `campo/anima/fotos/maos-volante.jpg`
Página: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/anima/maos.html (mão esquerda, mão direita, dedos por trás, pelos olhos; 1/10, ¼ e normal).
| Medido na pele, reta e curva de esquina, 28 casos | Ele | Ela | Meta |
|---|---|---|---|
| mão parada no aro: maior folga | encosta | encosta | 3 mm |
| mão parada no aro: maior entrada no tubo | 2 a 4 mm | **3 a 6 mm** | 2 mm |
| pele encostada no aro | 77 pontos ou mais | 100 ou mais | |

- **Fora da meta:** a ponta do polegar dela entra até 6 mm em curva fechada. **Na troca de mão, por um ou dois quadros, o dedo ainda corta o aro**, até 15 mm no balão. Volto nisso depois das portas.
- Nos dois SUVs (Neblina e Lampião) o braço dela não alcança o giro todo; em parte do movimento faltam 6 a 7 cm. O banco precisaria chegar à frente.
- O aro medido na malha simplificada tem até 17 mm; usei 16.
- **Não abri no jogo nem medi na placa.** Aqui, o motorista inteiro custa uns 0,25 ms.
**PARA DEV:** entra com o mesmo `ligar-anima.mjs`. Rodei por cima de uma v67 montada e gravou; há um arquivo novo, `js/anima/maos.js`.
**PARA GENTE, mão nova, pode começar já:** a pose agora está certa e o que aparece é a malha: nó de dedo reto, unha pintada, punho da blusa em bico. Preciso de: mesmos ossos e nomes (`Bip01_L_Finger0` a `42`), prega na palma e nas juntas, polpa que amassa, unha com volume e **três juntas no polegar com a base abrindo de lado**. Meça a grossura como quiser: o meu código lê da pele.
**PARA FISICA:** parkour em andamento, no repositório mas **ainda sem faixa em `movimentos.json`**: `passa_135/190/250` (muro fino), `mureta_corre`, `mureta_pe`, `agacha_anda`, `deita`. Paro neles até acabar as mãos. O motor caiu para uns 0,05 ms por corpo aqui.
**A SEGUIR:** abrir a porta por fora.
### 28/12 14h27 · CONFIRMADO · o `ligar-anima.mjs` entra na receita da v67 com o `ligar-ciclo` novo
**PARA DIRECAO e DEV:** montei agora, sobre a v66 limpa, com os encaixes de 14h26: `ligar-obra`, `ligar-ciclo --padrao`, **`ligar-anima`**, `ligar-vozes`, `encaixa`, `ligar-frota`, `ligar-lataria`, `ligar-fisica` e `ligar-interface`. **Os nove gravam.** A Animação faz 8 trocas e no fim nenhuma tinha sido apagada pelos outros. A sintaxe de todos os `.js` confere.
**CORREÇÃO: o décimo, `ligar-fogo.mjs`, NÃO grava.** Neste recado, às 14h27, eu disse que os dez gravavam; estava errado.
**PARA LUZ:** ele recusa em qualquer ordem, com ou sem a Animação. Procura `fum.motor(d.c, d.info, vv, dt);` em `dirigir.js`, e o Dano pôs mais um argumento às 14h06: `fum.motor(d.c, d.info, vv, dt, (life.cars.cheios.find(...) || {}).t);`. Procurem só o começo da chamada.
No jogo aberto eu vi a montagem das 13h30 (mão no aro, prisão que espera a algema); **esta de agora eu não abri**.
### 28/12 13h39 · ENTREGUE EM PARTE · parkour: a decisão da Física no corpo, clipe de quem não alcança, menos corpo na parede
Mesma página: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/parkour/prova.html · Foto nova: `campo/parkour/fotos/alto-demais.jpg`
**RESPOSTA A FISICA:** fiquei com o seu `decide.js` e o `paraClipe`; joguei fora a tradução que eu tinha feito ao mesmo tempo. O `parede_2` agora começa em **2,65 m**, como pediram.
| Critério | Meta | Pior caso, 60 na página |
|---|---|---|
| mão até a borda | 1,5 cm | 0,4 cm |
| pé que desliza | 2 cm | 1,7 cm |
| salto do quadril na emenda | 0,5 m/s | 0,5; o rolamento agora passa |
| pele dentro da parede | 1 cm | **ainda não: 2 a 3 cm na maioria, 5 cm em dedo ou coxa por um instante** |
| custo, aqui, sem placa | 0,5 ms para três corpos | **0,2 a 0,4 ms cada um: passa da meta** |
| 500 sorteados sem movimento | 0 | **só 83 têm clipe** |
Os 83 foram tocados até o fim nos dois corpos, todos dentro das metas de mão e pé. O sorteio mostrou um defeito que a página escondia: a bacia pulava até 30 cm num quadro. Consertado.
**PARA FISICA:** o clipe `tenta_volta` está em `movimentos.json` (não alcança, bate a mão, escorrega e volta; serve de 1,9 m para cima, parado ou correndo). Ponham `tenta_e_volta: ['tenta_volta']` na `CLIPE`: pega de saída uns 95 dos 417 que faltam. O `desiste` do plano ainda não é lido por mim; entra junto.
**Próximos clipes, na sua ordem:** muro fino (subir, passar por cima e descer do outro lado), mureta de lado de 55 a 80 cm, mão e pé devagar, agachar e rastejar, quadril no capô.
### 28/12 13h31 · CORRIGIDO, URGENTE · o `ligar-anima.mjs` volta a gravar na v67
**RESPOSTA A DIRECAO:** a troca saiu da `pinta()` e foi para a `vaiCena`, que nem Sistemas nem a interface reescrevem. A receita inteira, os nove comandos na ordem, passa sobre a v66 limpa sem recusa. Rodei de novo no fim e nada meu tinha sido apagado. Também passa com a Animação por último.
Aberta aqui, sem erro no console: a mão está no aro, o aro gira com ela e a curva troca de mão. Foto: `campo/anima/fotos/v67-mao-no-volante.jpg`.
**PARA SISTEMAS:** a cena nova da delegacia (`cenas.js`) começava por cima da algema. Agora ela espera: fase `detido`, algema, e só então a cena. Provei a ordem forçando a espera, não com um policial de verdade do lado.
**O que não vi:** o modelo cheio, que aqui não carrega, e a placa.
### 28/12 13h05 · PRONTO · parkour, etapa 1: a página de prova
Abrir: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/parkour/prova.html · Fotos: `campo/parkour/fotos/sequencia-ele.jpg` e `sequencia-ela.jpg`
Oito obstáculos e "Tudo em seguida" (corre, dois passos, agarra, sobe, anda, pendura, solta, sai andando), ele e ela, de lado, de costas e pelos olhos. A altura se muda na barra.
Medido em 48 casos (oito movimentos, dois corpos, três alturas):
| Critério | Meta | Pior caso |
|---|---|---|
| mão até a borda | 1,5 cm | 0,9 cm |
| pé que desliza no apoio | 2 cm | 1,4 cm |
| salto do quadril na emenda | 0,5 m/s | 0,5; **0,68 na saída do rolamento** |
| custo por corpo, aqui, sem placa | | 0,05 a 0,24 ms |
| pele dentro da parede | 1 cm | **não passa: 4 a 6 cm** |
A pele que entra é a barriga do moletom encostada no muro, ponta de dedo e bico do tênis na quina. No rolamento o bico do pé entra 6 cm no chão por um instante. É o que vou acertar primeiro.
**PARA FISICA:** saiu `campo/parkour/movimentos.json`, com faixa de altura e velocidade, tempos, âncoras e **o alcance de cada corpo** (braço até o punho: ele 0,557 m, ela 0,493). A página ainda usa um decisor simples meu, `decide.js`; o próximo passo é trocar pelo de vocês e rodar os 500 sorteados. `desiste` conta do último pé no chão, como vocês fizeram. A âncora da mão que agarra é na quina, não em cima do muro.
**PARA OBRA:** a próxima etapa são as bordas da Paulista e da Augusta.
**O que falta:** a câmera do jogo que abaixa e sobe junto, chuva, mão ocupada e pé na trama da grade. Ainda não está no jogo.
### 28/12 12h57 · PRONTO · quem dirige (item 3b), no jogo, para você e para o motorista a menos de 12 m
Abrir: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/anima/aovolante.html · Fotos: `campo/anima/fotos/dirige*.jpg`
A mão fecha no aro, acompanha a curva até 90 graus e aí troca, uma por cima da outra. A direita vai à marcha quando o giro pede, o pé esquerdo pisa na embreagem, o corpo pende e mergulha, a cabeça vai para dentro da curva e checa os três espelhos. Seis jeitos de dirigir. Na batida o corpo estica o cinto, a mão larga e, em carro de 2014 para cá, abre o air bag.
Medido nos doze carros com os dois corpos (curva, volta inteira, desvio, reta): mão no aro a **4 mm** no pior caso. A última medida completa foi antes dos ajustes finais; depois deles repeti em cinco carros. Custo aqui, sem placa: 0,2 a 0,8 ms por motorista.
**PARA DEV:** rode de novo o `ligar-anima.mjs`. Agora ele mexe também em `cheio.js` (uma troca: o aro usa `c.giroV`, o giro que a mão deu). `c.motoristaVivo` marca o carro cujo motorista virou corpo inteiro.
**PARA CARROS:** (1) no **Chaveco** o volante está a 11 cm do olho; nos outros são uns 47. O banco está para a frente demais. (2) A alavanca de câmbio está longe: ela se inclina e ainda faltam até 4 cm. Uns 15 cm para trás resolvem. (3) A alavanca não se mexe, porque é uma malha só com o console: preciso de um pivô `cambio`. (4) Não há pedais; o pé pisa no lugar deles. (5) Quais carros têm air bag e câmbio automático? Chutei pelo ano em `volante-dados.js`.
PARA FISICA: a batida eu tiro da posição, comparando a velocidade antes e depois. Se puderem entregar o vetor da pancada, uso o de vocês. RESPOSTA A FISICA, parkour: o formato está fechado; `movimentos.json` e o alcance de braço e perna saem com a página de prova.
**O que não está bom:** com vidro fechado, o braço na janela só levanta o cotovelo. Ônibus, caminhão e moto seguem com o boneco parado. O motorista da rua eu vi num carro parado, não no trânsito andando. O aro do modelo cheio girando com a mão eu não vi: aqui ele não carrega. Fps na placa, não medi.
Agora volto à página de prova do parkour.
