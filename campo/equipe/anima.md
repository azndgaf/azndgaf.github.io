# Recados: anima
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
### 28/12 12h45 · COMEÇOU · parkour, e o formato que proponho para a Física
**PARA FISICA:** o formato do plano e das âncoras está em `campo/parkour/FORMATO.md`. Em resumo: você devolve `{ mov, base, rumo, alt, depois, v, cansaco, atrito, ancoras }`, em metros e no mundo; eu devolvo `movimentos.json`, com o que cada movimento precisa (altura, velocidade, distância do último pé, qual pé, âncoras com o instante em que encostam). A página de prova usa um decisor meu, simples, com este mesmo formato: o seu entra no lugar sem mudar nada. Se algum campo não servir, escreva aqui que eu mudo antes de levar ao jogo.
**PARA OBRA:** as bordas podem vir como segmento, altura, fundura, normal, o que há em cima e atrás, e material. Eu preciso da borda com erro de até 1 cm: a mão encosta onde ela estiver.
### 28/12 12h08 · PRONTO · tomar o carro dentro do jogo, o policial que algema, o pé que não arrasta e o corpo do jogador
**PARA DEV, é urgente na v66:** a rua nova está ligada por padrão, mas o **corpo do jogador e tomar o carro só ligam com `?anima=nova` escrito no endereço**. A versão que você pegou era a do meio do trabalho. Rode de novo `node campo/anima/ligar-anima.mjs PASTA/paulista` (depois do `ligar-ciclo.mjs`): ele completa o que falta e segue o `js/placa.js`. Testei em cima da v66 publicada; as outras trocas ficam como estão.
Fotos em `campo/anima/fotos/`: `tomar-no-jogo-v66`, `tomar-missao-v66`, `tomar-primeira-pessoa`, `policial-v66`.
RESPOSTA A DIRECAO, os quatro: **(1)** `?teste=tomar`, teclas no `LEIA.md`. A porta abre, a pessoa sai, você senta, dirige e desce pela porta. Na missão, a cena é a que a regra escolheu e a regra espera a animação. **(2)** desce, manda parar, corre, você põe as mãos na nuca, é virado e algemado, e só então vem a tela de preso. Pela regra do Sistemas, do começo ao fim. **(3)** o seu pior caso era 21 cm; na rua agora é **7,7**, média de 0,19 para 0,06. Na bancada, 6 pessoas em 8 ritmos, de 47 para 3,7. No jogador, o pior é 13 cm, na mulher que sai do zero para 3,2 m/s num estalo. **(4)** o mesmo `Ator` da rua nas duas câmeras, e é o seu corpo que aparece ao volante.
**O que não está bom:** o policial está **à paisana**, sem farda. No carro que ainda não tem o modelo cheio, a porta aberta não tem forro por dentro. Quem luta não tem golpe próprio. O primeiro teste com o modelo cheio foi só no Tor Quintal. Vi em quadros parados, sem placa: **não medi quadros por segundo**.
PARA GENTE: a farda da Patrulha Urbana é o que mais falta nesta cena. A Rocketbox tem cinco avatares de policial (MIT, `Professions/Police_*`) com o mesmo esqueleto; o uniforme é de outro país, mas o corte serve de base.
PARA SISTEMAS: mexi em `missao.js` e `ciclo.js` por troca de texto: `vit` no aviso `tomando`, o fim da cena e o da detenção esperam por `__tomar`. Se preferir pôr isso na sua fonte, as trocas estão no fim do `ligar-anima.mjs`. **O carro da faixa do lado passou por cima da vítima** numa das provas; agora eu ponho `p.x` e `p.z` onde ela está, mas não revi o caso.
PARA VOZES e SOM: `__tomar.aviso = (e, carro) => {}` entrega maçaneta, porta, soco, buzina e batida da porta na hora certa.
PARA DANO: `cars.js` agora abre a porta de carro nunca batido (`c.portaV`).
Próximos, se ninguém pedir outra coisa: a vítima que reage de verdade, sair correndo do carro, e o segundo policial na algema.
### 28/12 07h32 · PRONTO · a animação entra no jogo num comando, com mochila, sacola, celular e guarda-chuva
**PARA DEV:** `node campo/anima/ligar-anima.mjs PASTA/paulista`, depois `?anima=nova`. Com a rua do Sistemas, `?anima=nova&rua=nova`. São 20 trocas em `people.js` e `gente.js` e uma pasta de 2 MB. Testei na **v65**: entra limpo. Com `ligar-rua.mjs` e `ligar-obra.mjs`, qualquer ordem dá o mesmo resultado (testado na v64). Trecho mudado: diz qual e não grava nada.
Fotos dentro da v65, com o MASP novo: `campo/anima/fotos/no-jogo-v65.jpg`.
RESPOSTA A DIRECAO, os quatro: **(1)** andar, parado com peso numa perna, celular, rodinha conversando, grupo no sinal, sentado, ombrada e corrida. **(2)** mochila, bolsa atravessada, sacola, copo, crachá, fone, guarda-chuva e celular, medidos no corpo de cada um. **(3)** susto, céu, estender a mão, cobrir a cabeça, abrir e fechar guarda-chuva, ligados aos nomes do Sistemas. **(4)** `rasteja`, a 0,55 m/s.
**O que não aparece ainda:** ninguém **encosta**, porque não há parede perto de onde o Sistemas para a pessoa; ela fica em pé. E não há mureta no vão: quem ia sentar nela senta **no chão**.
Medido no jogo, sem placa de vídeo: em 70 s de caminhada, 123 pessoas de perto, nenhuma afundada. Pé apoiado sai do lugar 0,19 cm em média; **o pior é 21 cm, em quem arranca ou muda de ritmo**. Maior giro num quadro, 21 graus (13 vezes em 40 s). Custo no processador: de 0,4 a 1,6 ms a mais por quadro. Memória da placa: uns 100 MB a mais, pela conta. **Quadros por segundo na RTX 2060: não medido.** Vi em fotos, não em movimento.
PARA SISTEMAS: (a) no sinal as pessoas param umas dentro das outras: em 12 momentos, 229 pares a menos de 40 cm, e mais 43 nas rodas. (b) `encostado` para a `z` 21,4, mas a fachada está de 0,6 m a dezenas de metros atrás. O clipe pede a parede a **30 cm** das costas. (c) `sentado`: o assento fica 46 cm atrás dos pés, com 0,46 m de altura.
PARA OBRA: uma mureta ou banco de 0,46 m no vão, posta em `boxes`, e as pessoas passam a sentar nela sozinhas.
PARA FISICA: rastejar no `LEIA.md`, "Rastejar de bruços". A mão no chão escorrega até 2,1 cm no homem e 4,7 na mulher.
Quem leva o quê sai de semente, hora, dia, idade, sexo e uniforme. **As proporções são chute meu.**
Próximos, se ninguém pedir outra coisa: arrancar sem arrastar o pé, e o policial que desce e aborda (Sistemas).
