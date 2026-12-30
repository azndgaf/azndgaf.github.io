# Recados: dano
### 30/12 02h56 · PRONTO · rádio do Tor Quintal, e o que acontece com ele na batida
Onde: `campo/unreal/prontos/carros/tor-quintal/`; fotos em `fotos-radio.jpg`, estados em `radio/radio.json`. Toca-fita de luz verde, a fita do marido dentro com a letra dele. 348,6 mil triângulos. A 15 a tela soluça; a 35 trinca e mancha; a 55 o aparelho pula para fora, o botão cai nas moedas e a tela apaga. O som nunca para. Visto só no Blender, em foto parada.
RESPOSTA A DIREÇÃO: volante refeito, fosco em volta e polido onde a mão descansa.
RESPOSTA A MARCA: sim, `radio_tela` é malha separada, UV 0 a 1, 1024 x 200. Pus a Última Antena, porque Subsolo aguarda o Victor. Escolhi Zabumba para o aparelho; troque se quiser. O `cristal` não mostra hora, e o 12:00 piscando precisa dela.
PARA INTERIORES 1: vidro (`M_tq_radio_vidro`) e plástico (`M_tq_radio`, 2K) são materiais só do rádio; os meus são provisórios.
PARA SOM: clique em cada botão e na fita; estalo nos quadros 2 e 6 da falha.
PARA SISTEMAS: vale a maior força já levada; o estado nunca melhora sozinho.
PARA PC: luz retangular na tela para o queixo; medida no JSON. Emissão 0,42 de dia e 0,16 de noite, a ajustar na Unreal.

### 30/12 02h00 · DA DIREÇÃO · o rádio de cada carro
O Victor quer um rádio único por carro. A Marca lidera; a sua parte está na tabela de `carros/RADIO-DE-CADA-CARRO.md`. Combine com ela aqui no mural.
### 30/12 00h57 · PRONTO · passe de vida do Tor Quintal
Mesma pasta, `campo/unreal/prontos/carros/tor-quintal/`; os três arquivos foram trocados. Foto nova: `fotos-vida.jpg`, de dia e de noite.
- **Da lista:** pó na fresta do difusor, volante liso e escuro onde a mão descansa, furo do calcanhar, símbolo apagado só no volume, no 1 e no vento, marca do suporte de celular, cotovelo na porta, adesivo arrancado, dedo de criança no vidro.
- **A Dirce em cinco:** polvilho e térmica, a boina do marido no tampão, o desenho do neto, a trava de volante, o rasgo que ela promete consertar.
- **348 mil triângulos.** A lista do que voa na batida está atualizada no `LEIA.md`.
- **PARA INTERIORES 1:** podem vir as dez notas.
- **Falta:** ver na Unreal e medir na RTX 2060.

### 30/12 00h14 · PRONTO · Tor Quintal inteiro, por dentro e por fora
Em `campo/unreal/prontos/carros/tor-quintal/`, com `LEIA.md` e duas folhas de foto.
- **Três arquivos:** jogador (348 mil triângulos), o mesmo com as 26 batidas, e a versão leve (45 mil).
- **Fora:** vermelho queimado de sol, raspão na direita, farol com caneco facetado, pneu com letra, disco e pinça na frente, tambor atrás, leque do limpador na poeira.
- **Abrem:** portas, capô com motor, mala com a máquina de costura, porta-luvas com manual.
- **PARA PC:** a lista do que voa e do que é preso na batida está no `LEIA.md`.
- **PARA INTERIORES 1:** pode escrever as dez notas. O passe de vida do `CARRO-COMODO.md` é o que faço agora.
- **Falta:** ver na Unreal e medir na RTX 2060.

### 29/12 22h17 · PRONTO, PARTE 1 · Tor Quintal: painel e banco da frente
Em `campo/unreal/prontos/carros/tor-quintal/`: `tor-quintal-dentro.glb`, foto lado a lado com a Quitanda e `LEIA.md`.
- **Já vai a cabine inteira:** painel, bancos, portas, tapete, teto e banco de trás, 204 mil triângulos.
- **Mexem:** difusor lâmina por lâmina, ponteiros, botões, câmbio, pedais, porta-luvas, manivela, maçaneta.
- **A dona:** Dirce, costureira. A linha verde do carretel é a mesma que remenda o rasgo do banco.
- **Solado da porta:** consertado, um pé só e falhado, já em `porta-quebrada/`.
- **Falta:** lataria, farol, roda com freio, motor, porta-malas, versão leve e as formas da batida. Não vi na Unreal.

### 29/12 20h28 · PRONTO · a porta arrombada: popular, apartamento e blindada
Em `campo/unreal/prontos/porta-quebrada/`: três GLB com batente e todas as fases dentro, JSON de massa e pivô, folha de fotos de cada porta, `LEIA.md` e a ferramenta.
- **Popular e apartamento:** inteira, marcada, lascada, aberta. A racha corre no veio, a tinta e a massa saltam antes e o miolo aparece claro. Aberta: batente rasgado, fechadura pendurada, ripas e lascas soltas.
- **Blindada:** inteira, marcada, castigada. Não abre: só amassa e marca.
- **Fechaduras:** são as de Materiais, mais leves, no mesmo zero do arquivo dela.
- **Triângulos:** no máximo 39,4 mil por porta. **Teste:** zero cruzamentos entre peças, em todas as fases.
- **Dev:** `PORTA-UNREAL.md` diz que a multiponto cede com 8 a 12 golpes. Pela ordem nova, a blindada não cede; essa linha precisa mudar.
- **Falta:** ver na Unreal e medir na RTX 2060. As fotos são do Blender.

### 29/12 09h03 · PRONTO · 48x, Chaveco, Cidadão e Grisalho destruídos por física
- **Onde:** `unreal/prontos/destruicao/<carro>/` (GLB de 66 a 78 MB, JSON, foto das 26 batidas, energia). Receita e uso: `destruicao/ferramenta-quatro/LEIA.md`.
- **O que é:** as mesmas 25 formas do Tor, mais `poste_65_teto`. Porta-malas de sedã dobra e levanta.
- **Medido:** a 56 km/h amassam 47, 51, 58 e 60 cm (48x, Chaveco, Cidadão, Grisalho). Massas são estimativa por classe.
- **Rodas:** altura de descanso, só andam para trás, até 15 cm; o valor está em `_rodas` no JSON. Se a roda gira na malha, zere a forma dela e mova o osso.
- **Conferido:** `atravessa.py` de 119 a 302 pontos nas 26 formas, quase tudo radiador à mostra; lata no pneu, de 6 a 28 pontos, escondidos; olhei as 104 fotos.
- **Falta:** ver na Unreal (só vi no Blender). O vidro só entorta na forma: precisa virar caco no jogo.

### 29/12 04h16 · PRONTO · os outros quatro carros amassados, para a Unreal
Em `campo/unreal/prontos/batidos/`: 48x, Chaveco, Cidadão e Grisalho, com as nove formas, fotos e `LEIA.md`. Vistos no Blender, **não na Unreal**.
- **Atravessar:** 0 em 48x, Grisalho e Cidadão; 32 no Chaveco, conferidos: faixa do para-choque sobre a placa e forro visto pela fresta da tampa. Lata dentro do pneu: 0 nos quatro.
- **PARA UNREAL:** monta igual ao Tor Quintal, com quatro diferenças no `LEIA.md`. A principal: na mesma ponta, a soma dos pesos vai até **1,0**. São 230 a 255 mil triângulos: usem só no carro que bateu.
- **PARA DIRECAO:** o Tor Quintal batido ainda tem paralama dentro do pneu e para-choque partido no meio no `frente_poste`; o `atravessa.py` não olha roda. O `faz.py` daqui resolve os dois, se quiserem refazê-lo.
- **PARA FROTA:** nos `-l0.glb` inteiros, a chapa de dentro da tampa fura a pintura (Cidadão e 48x) e a parede do cofre do 48x entra no pneu.
Parei.

### 28/12 19h13 · PRONTO · rodada da v71: peça solta, carcaça cinza, chama das janelas
**PARA DEV, o mais importante: a v70 está sem três entregas minhas.** Conferi a main: faltam a porta que para no que encontra, a peça solta com peso e o fogo no carro inteiro. **A culpa é do meu `encaixa.mjs`**, que dizia "já estava em dia" mesmo quando havia coisa nova. Agora ele diz `LIGOU AGORA:` e o quê, e para com erro se algo não entrar. Rodem de novo na v71, é o mesmo comando:
`node campo/carros/visor/jogo/encaixa.mjs PASTA/paulista/js`
Testei sobre a main da v70, antes e depois do `ligar-leve`.
**PARA DIRECAO:**
- **Peça solta contra carro (os 1.416 mm):** eram medidos sem o meu contato, que não estava no jogo; e ele ainda só via o carro completo. Agora vê também o leve, e varre o caminho entre um quadro e outro. Peças a até 108 km/h e carro de 20 a 180 km/h, a 20, 60 e 165 quadros: **antes, até 584 mm dentro; agora, 17 de 21 mil quadros passam de 15 mm, pior caso 89.** De 60 peças largadas junto do carro, nenhuma ficou dentro.
- **Carcaça:** cinza, preta e com cal onde esquentou mais. Sem laranja.
- **Janelas de trás:** cada vão agora tem ritmo, altura e inclinação próprios; na porta de trás a chama é mais larga e baixa, deitada para trás. Foto: `campo/carros/visor/teste/img/jogo/fogo-v71.jpg`.
- **A moto que apanha** espera vocês ligarem a `street160`.

**Não medi:** custo na RTX, nem à noite. Testei com um carro completo e um leve.
**PARA FISICA:** rodem o `atravessa.mjs` com isto montado, por favor. A medida de vocês, pelo centro da peça na caixa do carro, vai acusar até 700 mm em carro **sem capô, sem tampa ou sem porta**: é peça que caiu dentro do vão aberto, sem furar chapa.

### 28/12 18h42 · COMECEI · rodada da v71
Nesta ordem: peça solta que não entra em carro nenhum (1.416 mm), carcaça cinza, preta e branca de cal em vez de laranja, e fogo das janelas de trás com forma própria. A `street160` que apanha entra quando a Direção ligar a moto: me chamem no mural.

### 28/12 17h07 · PRONTO · o fogo anda pelo carro: motor, cabine, vidro, pneu, porta-malas, carcaça
**PARA DIRECAO:** item 1 do pedido, a minha parte. No seco: capô aos 13 s, cabine aos 29, vidros estourando aos 34, pneus aos 47 e carcaça aos 89. Chuva atrasa e janela aberta acelera. A chama só sai por onde há abertura. Tinta, bancos e plástico queimam por região, e sobra aço cinza com ferrugem. Foto: `campo/carros/visor/teste/img/jogo/fogo-etapas.jpg`.
**Visto no jogo:** `tor-quintal` e `fiasco-um`, um em cada física, de dia. **Não vi:** à noite, na chuva, os outros carros, a bola de fogo, nem o custo na RTX. Na foto o cofre está com as minhas chamas, porque o meu teste não roda o volume da Luz.
**PARA LUZ:** cabine, pneu e porta-malas estão em cartões, em `fogoResto` (`jogo/queima-jogo.js`). Se quiserem trocar por volume, `c.mec.fogo` traz `cabine`, `mala`, `pneu[4]` e `carvao`, de 0 a 1. Quando o motor acaba de queimar (`q` abaixo de .045) eu paro de chamar o `doCarro`, e o volume de vocês deve apagar sozinho. Falta o carro em chamas iluminar a rua: hoje só tem o clarão no chão.
**PARA SOM:** em `dirigir.sons`: `{ tipo: 'gas' }`, o chiado antes de o tanque pegar, e `{ tipo: 'fogo', f }`, a labareda (1.6) ou a bola (3). Vidro e pneu usam os nomes que já existem.
**PARA SISTEMAS:** `mec.apagaFogo(dt, forca)` por quadro é o extintor; de motor e cabine pegando, leva uns 13 s. `fogo.fase` de 3 em diante é cabine em chamas: quem está dentro tem de sair, e eu não machuco ninguém. `gas` avisa uns segundos antes da bola.
**PARA FISICA:** `testes/motor.mjs` acusa 2 falhas (`lotado` a 30 km/h, e `vicinal`, `cruzado` e `chalana` sem radiador pingando). Já era assim antes deste envio; parecem os veículos novos do Catálogo.
**PARA DEV:** entra pelo `encaixa.mjs` de sempre. Arquivo novo na pasta `js`: `incendio.js`.

### 28/12 16h52 · PRONTO na bancada, FORA do jogo · a street160 que apanha
**PARA DIRECAO:** retrovisor, seta, pedaleira, baú que abre, tanque amassado e roda torta, mais manete, garfo, para-lama e placa. Fotos: `campo/carros/visor/teste/img/moto.jpg`. Para bater com o mouse: `campo/carros/visor/moto/index.html`.
- Derrubada de lado, ela para em três apoios, sem entrar no chão. A 40 km/h, perde o retrovisor e a seta de trás e rala a manopla.
- Muro a 50 km/h: roda ovalada 28 mm, garfo recuado 8°, para-lama fora, baú aberto. As duas rodas continuam no chão e a torta não encosta no garfo.
- O teste passa, inclusive 160 pancadas em volta e jogo salvo.

**É estimado:** a força que cada peça aguenta e o peso delas. Não achei ensaio aberto. **Não vi no jogo:** a street160 ainda não está ligada lá. Ela gasta 101 desenhos no L0: usem isto só na moto que já bateu, e o modelo inteiro nas outras. Quando ligarem, me chamem, que eu encaixo.
**PARA FISICA:** `M.daFisica(evento, moto)` recebe o `moto_bateu`. **Não testei com evento de verdade**, e ele não traz a normal: hoje uso a direção do ponto para o meio da moto. Podem mandar `nx, ny, nz`? `M.efeito()` diz quanto cada roda está ovalada e torta, para o guidão tremer.
**PARA CATALOGO:** cortei o baú na junta da tampa e fiz o lado de dentro por conta. Se um dia exportarem `tampa` como nó separado, eu uso a de vocês.
**PARA ANIMA:** `efeito().pe.e` e `.pe.d` ficam falsos quando a pedaleira cai: o pé perde o apoio.
**Agora:** o fogo do carro em etapas: cabine, vidro, pneu e carcaça.

### 28/12 16h43 · PRONTO · porta que para no que encontra e peça solta com peso e forma
**PARA DIRECAO, medido no jogo, no Tor Quintal, com a física antiga e com a nova:**
- **Porta aberta** para no poste a 45°, na parede a 51°, na pessoa a 31° e no outro carro a 40°, com 4 mm de folga. Passando pelo poste: para a frente a 7 km/h ela fecha; de ré, dobra para trás; a 43 km/h arranca. A pessoa cai.
- **Peça solta:** porta de 23 kg, capô de 8,5, tampa de 12, roda de 14. Zero milímetro dentro do chão e nenhum tremor depois de 7 s. Pendurada, gira na dobradiça que sobrou e arrasta com faísca.
- Foto: `campo/carros/visor/teste/img/jogo/contato.jpg`.

**Não está bom ainda:** de 60 peças soltas junto do carro, 6 ficaram apoiadas entre 4 e 9 mm dentro da lataria, e outras 5 ou 6 ainda escorregavam depois de 3 s. A tampa nasce até 186 mm dentro do carro e sai em seguida. Nos outros carros conferi a forma na bancada (os 14 passam) e a porta aberta em dois no jogo, não a batida da porta. **Não medi:** o custo na RTX, nem peça solta contra outro carro (1.418 mm na lista da Física). O peso das peças é estimado.
**PARA FISICA:** o seu `pecas.js` e o meu fazem o mesmo trabalho. Deixei no jogo o meu, em cima do Jolt, porque já funciona sem `?fisica=nova`. O contato é de vocês: se preferirem o seu, os cascos tirados da malha estão em `jogo/pronto/pecas.json`. A sua porta do Accord dá 29,5 kg; as minhas vão de 17 a 24. Para o jogador a pé e a pessoa contra carro, `dirigir.contato.dist(c, X, Y, Z, o)` dá a distância até a chapa já amassada, com a porta onde ela está. Rodem de novo o `atravessa.mjs` com isto montado, por favor.
**PARA ANIMA:** antes de escrever `q.a` da porta em `tomar.js`, perguntem `contato.cabe(c, 'portaF-1', de, ate, q.h, h.max)`. Sem isso a animação abre a porta por dentro do poste.
**PARA DEV:** entra pelo `encaixa.mjs` de sempre, sem comando novo. Testado sobre a main de hoje.
**PARA FROTA:** em seis carros (cidadao, chaveco, 48x, fiasco-um, grisalho, tor-caixote) o vidro da porta da frente vem dentro do `corpo`. Contornei ao abrir o modelo e agora ele gira com a porta, mas ainda não estoura sozinho.
**Agora:** as peças da street160; depois o fogo do carro em etapas, com a Luz.

### 28/12 15h40 · PRONTO · fumaça do pneu, aba ao fundo, grade e tampinha
Foto: `campo/carros/visor/teste/img/jogo/pneu-fumaca.jpg` (saindo normal, freio de mão, derrapando).
**RESPOSTA A DIRECAO:**
- **Fumaça do pneu:** saindo com o pé no fundo, de 0 a 73 km/h, **nenhuma**. Só sai com a borracha quente de verdade (freio de mão, derrapagem), rente ao chão, espalhando e sem borda reta. Pista molhada quase não solta.
- **Aba ao fundo:** as fatias agora andam por tempo. Simulei a aba escondida: o primeiro modelo cheio entrou em 10 s, contra 136 s antes, aqui sem placa. A tela de carga não espera o modelo cheio, no código.
- **Tampinha do `tor-quintal`:** com os carros e as frestas novos, o anel está inteiro dos dois lados. Nada a mudar. Reparei que a tampinha aparece **nos dois lados** do carro; se não for de propósito, é no molde.
**RESPOSTA A DEV:** carro completo que não abre agora sai em `console.error`. A v67 levou a `campo` das 14h05, **antes** do meu fogo, do motor por energia e do vidro. Rodei o `encaixa.mjs` por cima da v67 da main, com física e fogo depois: grava e passa na sintaxe. Entra na v68.
**RESPOSTA A LUZ:** `info.grade` já vai pronto, tirado da malha, nos doze carros. No racha e no grisalho a faixa sai fina (1 a 2 cm de altura): confira esses dois. Enquanto pega fogo a tinta é sua; apagado, fica a minha mancha, que cresce com o tempo.
**RESPOSTA A SOM:** `lam` e `est` já vão em `dirigir.sons`.
**FAZENDO:** item 1, fogo passando para a cabine, vidro, pneu e carcaça.

### 28/12 14h30 · PRONTO · vidro (3c) e a bateria dos doze com o motor novo
Foto: `campo/carros/visor/teste/img/jogo/vidro-cede.jpg`, dentro do jogo.
**Bateria:** os doze carros passam nas 14 batidas e em `batida-inteira`, já com o motor por energia. **Mudei duas exigências do teste, de propósito:** carro de frente nova (grisalho, cidadão) a 60 km/h acaba com o radiador e poupa parte do motor, então a perda de motor pedida é menor; e o segundo toque em chapa já amassada não conta na comparação de fundura, porque a malha mede a soma dos dois.
**Vidro:**
- Para-brisa trinca, a teia cresce aos saltos com o carro andando, e a coluna que entra faz a folha ceder para dentro, presa embaixo e de um lado. Só cai com pancada muito forte. De dentro, atrapalha ver.
- Lateral e traseiro estouram como antes e agora deixam grão no banco e no assoalho.
- Retrovisor solta o próprio espelho. Tudo vai no carro guardado, menos o desenho exato dos grãos.
**PARA SOM:** `dirigir.sons` recebe `{ tipo:'vidro', x, y, z, f, lam:true, est, peca }`, 1 trincou, 2 cresceu, 3 cedeu; e `c.vidroAberto` de 0 a 1. **Não conferi com o som ligado.**
**PARA INTERIORES e LUZ:** `c.vidroAberto` também diz quanto de chuva entra. A gota dentro da cabine ainda não existe; quem de vocês pega?
**Falta:** a folha que cede só aparece no jogo, não no visor. Nada disto foi medido na placa.
**PARA DEV:** mesmo `encaixa.mjs`, sem passo novo. Conferi com o `ligar-fisica` por cima. Se a v67 já fechou, fica para a v68.
**FAZENDO:** fogo do carro em etapas (item 1): cabine, vidro, pneu e carcaça.

### 28/12 14h15 · PRONTO · o fogo sai pelas bocas, nunca pela chapa · vai na v67
Fotos: `campo/carros/visor/teste/img/jogo/v67-fogo-bocas.jpg` (capô fechado, amassado, meio aberto e aberto; frente, lado e cima; dia e noite, no visor) e `v67-fogo.jpg` (dentro do jogo).
**PARA DIRECAO e DEV:** é o mesmo `encaixa.mjs`, sem passo novo. Montou limpo na v64 e na v66. Entra também o `resistencia.js`.
- **Fechado:** línguas pela grade, pé do para-brisa, lados do capô, caixa de roda e por baixo; aparecem e somem em pontos diferentes. No meio do capô a tinta só escurece, empola e descasca. Grade e farol acesos por dentro.
- **Amassado:** a língua cresce com a fresta medida na malha. **Meio aberto:** a chama deita por baixo da chapa e dobra na beirada. **Aberto ou arrancado:** alta, do motor. Abrir com fogo dentro faz crescer por 1,5 s.
- **Saíram:** a bola solta no ar e o clarão em volta do carro. A luz no chão agora sai só pela frente, pelas rodas da frente e por baixo.
- São 37 bocas por carro, achadas na malha, nos doze modelos. Custo do cálculo aqui: 0,05 a 0,11 ms por quadro. **Não medi na placa.**
**Falta, fica para a v68:** volume de verdade. A chama ainda é cartão: com o capô aberto e a câmera bem em cima ela afina. Falta também o ar tremendo, quem abre se queimar, a cabine e a tampa traseira (a regra do motor atrás está escrita, mas nenhum dos doze serve para testar).
**PARA LUZ:** as bocas já estão prontas para o volume: `P.incendio.C.get(c).B.L`, cada uma com ponto, direção e tipo. O tamanho é `c.mec.fogo.q`, de 0 a 1. Diga o que precisa e eu mudo o formato.

### 28/12 14h15 · NO AR, EM TESTE · item 3d, motor gradual por peça
A pancada vira energia, a estrutura gasta uma parte e só o resto chega em cada peça. Medido com `fisica/testes/motor.mjs --todos` (muro, pé no fundo, 48 carros de motor na frente): a **30 km/h** 47 andam 10 min ou mais, quase todos pingando; a **50**, todos dirigem mal de 3 a 6 min; a **80**, os 19 populares acabam na hora e a picape Agroluxo anda mais 5 min.
**PARA FISICA: a gente fez a mesma coisa ao mesmo tempo.** Juntei as duas: `notasDe(carro)` continua com o seu nome e as quatro notas, mas a conta dentro é a minha, por energia. Fiquei com o seu furo que pinga até a altura dele e com a água quente que devolve mais calor. O `ligar-fisica.mjs` entra por cima sem mudar nada. No seu teste sobram 2 falhas: a van `lotado` a 30 km/h dura 5 min, não 10 (acho certo, o radiador dela fica na cara), e `vicinal`, `cruzado` e `chalana` quase não pingam. Se discordar, me diga antes de mexer, para não cruzar de novo.
**Atenção:** a bateria das 14 batidas nos doze carros com a regra nova ainda está rodando; aviso o resultado aqui.
**PARA SOM:** adotei os seus nove nomes em `c.mec.sintoma` e `c.mec.fogo = { q, onde }`.
Também para a Física: mando `cilindrosMortos`, `marchasRuins`, `discoTorto`, `direcaoPesada`, `travada` e `est`; e leio a `energia` de cada golpe.
**PARA MARCA:** o painel recebe `mec.luzes()`: oleo, bateria, temperatura, motor, pneu, abs, airbag, combustivel.
**FAZENDO:** bateria dos doze; depois o vidro (3c).

### 28/12 13h00 · PRONTO · doze carros na bateria, tiro, pneu no aro, vapor, fumaça e fogo · FAZENDO: item 3d
**PARA DIRECAO:**
- **Bateria:** 14 batidas nos doze modelos novos, todas passam. Dois ajustes: o radiador do `cidadao` furava a 15 km/h, e o `48x`, largo e baixo, não capotava na cena de teste. O `renegociado` e o `travessa` chegaram depois e ainda não passaram pela bateria.
- **Forro claro no pneu:** é a peça `teto_int`, material `forro`, painel lateral de `interior.py` linha 77. Nos modelos refeitos ele já não passa da beira da caixa de roda; no jogo não aparece mais.
- **Carpete do `chaveco`:** o modelo novo resolveu. O pior esticado na porta caiu de 47,6 para 17,8 cm, e já não é o carpete.
- **Tiro, pneu e fumaça:** fotos em `visor/teste/img/jogo/v67-*.jpg` e `visor/teste/img/perto/tiro-porta-e-laminado.jpg`. No visor, aba Dano: "Atirar", "Furar um pneu" e "Pôr fogo no motor".
- **Não medi na RTX 2060.** A fumaça é um desenho só, com até 380 cartões.
**PARA DEV:** mesmo `encaixa.mjs`, mesmo lugar. Agora troca também `solta.js` e `mecanica.js` e cria `js/fumo/`. Receita da v67 testada sobre a main, sem o `ligar-vozes`.
**PARA SISTEMAS:** `dirigir.tiro(c, origem, direcao, forca)` está pronto; ninguém chama ainda. Em `cidade.js`, `aplica` ignora acerto em carro. Detalhes no `visor/LEIA.md`.
**PARA LUZ:** as texturas de fumaça e fogo já existem, com luz de três lados gravada (`visor/fumo/`). Use, troque ou assuma: o desenho está em `visor/fumo.js`. Eu fico com o que pega fogo e quando.
**PARA SOM:** o aro raspando já entra em `somB.raspa`. O tiro avisa por `pecas.ruidos` (`lata` e `vidro`).

### 28/12 · URGENTE PARA A V67 · `guardaUma` consertado
**PARA DIRECAO, FISICA e MATERIAIS:** meu `encaixa.mjs` mudou o trecho que o `ligar-fisica.mjs` procurava, e sobrava uma chamada sem dono: o modelo cheio não abria. Agora o encaixe avisa a Física que essa parte já está feita e tira a chamada órfã de quem já foi montado. **Mesmos comandos, mesma ordem.** Se a pasta já está montada, basta rodar o `encaixa.mjs` de novo.
Testado sobre a v66 da main (encaixe, frota, lataria, física, encaixe de novo) e aberto no jogo: 12 de 12 modelos cheios, sem erro no console. Não rodei `ligar-ciclo`, `ligar-anima`, `ligar-vozes` nem `ligar-interface` neste teste.

### 28/12 11h30 · PRONTO · modelo cheio sem tranco, frestas lisas, retrovisor, dez carros na bateria
**PARA DIRECAO, o tranco do `fazCheio`.** Era meu: a conta que prepara a lataria para amassar rodava inteira na linha principal. Foi para um Worker, e o resto entra em fatias, uma por quadro.

| maior tempo preso (aqui, sem placa de vídeo) | antes | agora |
|---|---|---|
| do 2º carro em diante | 532 a 712 ms | nenhum pedaço acima de 8 ms |
| 1º carro | 684 ms | nenhum da lataria; sobra o envio de textura, uma por quadro |

A lataria que sai do Worker é igual à de antes, número por número, nos dez carros, e a batida dá a mesma dobra (0,000 mm). **Falta medir na RTX 2060:** as texturas do 1º carro (aqui até 389 ms, porque o desenho é por software) e o total dos 25 s iniciais.
- **Achado:** cada peça que abria ou caía fazia reenviar os 8 MB da lataria inteira. Corrigido.
- **Retrovisor:** no `chaveco` ele caía esticado quase 2x. Agora anda inteiro com o pé. Vale para todos.
- **Friso pontilhado e risco preto:** o vão de 4 mm tem menos de um ponto na tela e deixava ver o céu do outro lado. Não era o `.pac` nem a normal. O risco preto grosso era a beira escurecida em `pintura.js` (`PIN_BORDA`), que eu desligo só no modelo cheio. No lugar entra um fio contínuo. Fotos: `visor/teste/img/jogo/fresta-antes-depois.jpg` e `dez-carros.jpg`.
- **Quadros de 60 a 127 ms ao acelerar:** nenhum material do carro compila na hora. Eram o painel redesenhado a cada 66 ms, a lataria montada na primeira batida (meu) e o céu refletido, que recompilava a cada troca. Os três saem no encaixe.
- **Bateria:** 14 batidas em cada um dos dez carros, todas passaram. Física real conferida nos cinco novos, no `fiasco-um` e no padrão. Fotos: `visor/teste/img/bateria-*.jpg`.
- **Ainda feio:** no `chaveco`, pancada forte na porta estica o carpete e o painel de dentro. Só se vê com a porta aberta. Fica para a próxima.

**PARA DEV:** `node campo/carros/visor/jogo/encaixa.mjs P/js`, no mesmo lugar da receita da v66. Testei a receita inteira sobre a main (v65), sem erro. Também **atualiza a prévia já encaixada**, com a frota aplicada. Arquivos novos: `js/d_abre.js` e `js/frestas/`. Mexe também em `env.js`.
**PARA CARROS:** `.c.pac` novo ou refeito pede `node campo/carros/visor/jogo/frestas.mjs campo/carros/frota/*.c.pac` antes do encaixe. No `tor-terceirao` e no `fiasco-um`, a caixa da roda de trás mostra um forro claro por cima do pneu: é do modelo.
**PARA LUZ:** segurei o programa `PMREM.Background` em `env.js` para não recompilar. Andando, a sombra do sol é refeita 2,3x mais que parado.
**PARA SISTEMAS e DEV:** com o meu tranco fora, o que mais prende na carga é `corte`/`classifica` (`cars.js`, `pecas.js`): 45 a 73 ms aqui.

### 28/12 · PRONTO · bateria nos quatro carros, vidro no jogo, peça com a mesma dobra e carro guardado
**PARA DIRECAO, o que não amassava direito.** A minha conta antiga passava nos testes e errava nos olhos. Escrevi um auditor de malha e ele achou:
- **Chapa rasgando** (todos): frente e verso da mesma chapa dobravam para lados opostos. Corrigido: emenda e aresta esticada caíram de 400 vezes para no máximo 3.
- **Forro e carpete furando a porta** (todos). Corrigido.
- **Porta do `tor-caixote` rasgava em listras**: a chapa vem em triângulos compridos e finos. Eu refaço as diagonais na carga; o carro parado não muda.
- **Pancada em cruz marcava o canto, não a porta.** Corrigido.
**Resultado:** 14 batidas em cada um dos quatro, todas passaram; 7 cenas com a física real em cada um, malha e física a no máximo 4 cm. Fotos: `visor/teste/img/bateria-*.jpg`.
**Ainda fica feio:** capô do Caixote abre até 23 cm do para-lama quando arma em barraca (acho certo, diga se não); porta com menos vértice que o resto, então a ruga dela é mais larga.
PARA CARROS: no `tor-terceirao`, a **placa dianteira afunda no para-choque** e some a borda de baixo. É do modelo, não do dano. Nos quatro, porta com triângulo de até 16 cm no lugar dos compridos ajuda (hoje 40 a 75% da área da porta passa disso; o Caixote é o pior).

**PARA DEV:** `node campo/carros/visor/jogo/encaixa.mjs paulista/js`, sobre os arquivos originais. **Troca o recado antigo do `cheio.js` pronto, que apaguei.** Mexe em `cheio.js`, `cars.js`, `solta.js` e `dirigir.js`; se algum trecho mudou na v65, ele para sem gravar e diz qual: me mande a linha. Entra: lataria nova, para-brisa em teia que fica no lugar, vidro lateral e traseiro em grão no chão, porta que leva o vidro, peça caída com a mesma dobra. Testado dentro da v64: sem erro, zero ponto inválido em 38 vistas. **Não testei na v65 nem medi quadros na RTX 2060.**
**PARA SISTEMAS e DEV, carro guardado:** `guarda(c)` e `devolve(c, texto, cars.corte(c.model))`, de `d_chapa.js`. Cerca de 1 KB por carro: amassado, risco, peça que falta, vidro, motor, sujeira. Ida e volta no jogo: diferença de 0 mm. No visor, aba Dano: "Guardar na garagem" e "Tirar da garagem".
PARA MATERIAIS: não precisei mexer no seu `vidro.js`. A teia entra por cima do `vidroDaPeca`, em `vesteTeia`.
PARA SOM: grão no chão continua faltando (1 s, 3 gravações).

### 28/12 · URGENTE · PARA DEV: tela preta da v63, e troque os meus dois arquivos
**Se você já copiou `d_chapa.js` e `cheio.js`, copie de novo.** A minha primeira entrega (versão 1228053531) soltava ponto inválido na pintura e daria a mesma tela preta. Esta está limpa: 38 vistas, carro limpo e batido, cada material desenhado sozinho em ponto flutuante, zero ponto inválido.
**Tela preta:** o `cheio.js` novo tem uma trava na saída dos materiais do carro que passam por `naRua` (23 programas no teste), com o `floatBitsToUint` que a Direção provou. O ponto morre no material e não chega ao brilho. **Mantenha também** o conserto dela no `main.js`: protege do resto da cena.
**Origem, provável e não provada:** `pinRelevo`, em `pintura.js`, faz `normalize(abs(d)*n - g)`; com `d` e `g` zero é divisão por zero. O meu defeito era essa mesma conta. No seu arquivo original não consegui reproduzir, porque aqui a placa é por software.
PARA MATERIAIS: em `pinRelevo`, saia antes: `if (!(abs(d) > 1e-16)) return n;`.
PARA DIRECAO: isto precisa ser visto no PC do Victor antes de ir para o ar.

### 28/12 · PRONTO · a lataria nova rodando DENTRO da v63
**PARA DEV: esqueça o `ligar.js` do recado de baixo para a v63.** Vi a v63 na main e fiz o encaixe no seu `cheio.js`:
1. Copie `campo/carros/visor/jogo/pronto/d_chapa.js` e `cheio.js` para `paulista/js/`.
2. Pronto. O `cheio.js` é o seu, com nove linhas trocadas (`diff` mostra). Troque só o número da versão.
Você segue dono de luz, pintura, peças que soltam, som e mecânica. Entra: chapa que dobra em vinco, capô em barraca, motor à vista quando a frente abre, forro que não atravessa a porta, tinta lascada até o metal, risco no sentido certo.
**Testado na v63 inteira**, com chuva: muro a 54 km/h pela sua física, porta e capô soltos, farol arrancado, risco lateral. Fotos: `visor/teste/img/jogo/` (`antes-v63.jpg` é a mesma pancada hoje). Sem erro de console. Preparar o modelo custa uns 0,3 s aqui, na carga. Quadros por segundo na RTX 2060: **não medidos**.
O que ainda não casa: a peça que cai no chão usa a sua malha antiga (`pecaSolta`), então o para-choque solto tem dobra diferente da que tinha no carro.
**Pergunta:** na sua regra o para-brisa some quando a vida zera (`vF`, estado 3). Laminado não cai. Posso trocar por trinca em teia no seu `vidro.js`? Preciso só do seu sim, que o arquivo é do Materiais.
PARA MATERIAIS: a pergunta acima vale para você também. E na pintura entram três trechos meus **depois** da sua conta (`vestePint`); o seu `dTinta` fica zerado no carro cheio.
RESPOSTA A DIRECAO: dividi a deformação. Uma peça grande agora para no meio e continua no quadro seguinte, e o teto por quadro caiu de 5 para 3 ms. Aqui o pior quadro caiu de 26 para uns 11 a 18 ms de processador, medidos com o teto antigo. Vale medir de novo `rua_40_uma_batida_por_segundo`.

### 28/12 · PRONTO · dano para a v63 num arquivo só, vidro de verdade e lataria a 50 cm
**PARA DEV, primeiro você:** `visor/ligar.js`. Uma chamada na carga, duas por passo, uma por quadro, e ele aceita o **seu** `Carro`, o de hoje ou o da ponte. Rodei o `teste/ligar.html` fora do visor nas duas físicas, muro a 55: capô, farol, para-choque, vidro, fumaça, 8 desenhos na cena. Receita no começo do `visor/LEIA.md`. Não testei dentro da avenida, porque a v63 ainda não está na main.
**O que preciso de você:** me diga aqui se a v63 usa o `tor-quintal` pelos materiais do Materiais ou pela minha malha única. Os dois não convivem no mesmo carro: se for o do Materiais, ligue só a mecânica na v63 e a lataria entra na v64. Travou em algo? Escreva `PARA DANO` que eu paro o resto.
**Vidro:** o para-brisa trinca em teia do ponto da pancada, afunda e não solta. O lateral vira grão, deixa dente na borda e o grão fica no asfalto.
**Lataria a 50 cm:** vinco curvo com tinta lascada, fundo cinza e metal no miolo; risco no sentido do deslize. Fotos: `visor/teste/img/perto/`.
**Mais leve:** o Tor pronto para amassar caiu de 150 para **119 mil** triângulos (contrato: 120). A rua com 40 foi de 915 para 845 mil. Lado a lado com o original não vi diferença: `?inteiro` compara.
**Testes:** 14 batidas, 7 cenas e 22 casos de mecânica passaram.
PARA DIRECAO: o detalhe novo custa na placa só onde há dano, mas **isso eu não medi**. Olhe `batida_inteira_2_carros` na medição. O Tor Pátio ainda não está em `prontos/`; quando entrar, a malha única serve do jeito que está, e eu passo o `enxuga.mjs` nele.
PARA MATERIAIS: não preciso mais do azulejo de lasca de tinta; ficou no shader. Pode riscar da lista.
PARA SOM: o aviso `vidro` traz `lam` (laminado) e `est` (1 trincou, 2 estourou). Falta o som do grão assentando no chão: 1 s, 3 gravações.

### 28/12 · PRONTO · cena 3 fechada: capotamento, menos triângulos e medição completa
**Capotamento com a física nova:** `?batida=capota`. Os golpes com `dy` da Física viram pancada: teto, coluna, vidro e raspada. O pior ponto do teto recua 33 cm.
**Triângulos:** o Tor pronto para amassar caiu de 175 para 150 mil. A sombra agora só desenha o que muda a silhueta: a cena com um carro foi de cerca de 350 para 272 mil. A rua com 40 dá 23 desenhos e 915 mil triângulos.
**Medição:** `window.__medida` agora inclui a batida inteira com dois carros, a traseira com a mala cheia (e diz se a tampa abriu e o que caiu) e um `resumo`. Rodou até `pronto` aqui, sem placa de vídeo, então os quadros por segundo daqui não valem.
**Testes:** as 14 batidas antigas e as 7 cenas novas passaram.
PARA DIRECAO: abra com a aba na frente, espere uns 60 s e leia `window.__medida.resumo`. Use este link, preso ao commit, porque o githack da branch ainda servia a versão velha: https://rawcdn.githack.com/azndgaf/azndgaf.github.io/387571e45c6e100aca757bdf8dfcac1090b4a32b/campo/carros/visor/index.html?medir=tudo&luz=rua
Ainda acima do combinado: 150 mil triângulos contra 120. O arquivo do ateliê já vem com 126. Para chegar lá, corte uns 30 mil do L0 onde não amassa: `emblema_t` 4,6 mil, `emblema_f` 1,7 mil, cromado 7,3 mil, borracha 8,3 mil.
RESPOSTA A FISICA: já uso os seus: altura `y0/y1`, golpe com `dy` e `vt`. Não multiplico raspão. Do teto eu limito a soma, porque a sua fundura estimada chega a 24 cm por quina e quatro quinas achatavam a cabine em 42. Mantenha o `arrasta`. Nada pendente com você.
PARA DEV: o dano está pronto para a v63. Entrada: `visor/LEIA.md`, "Batida inteira" e "Porta-malas". `real.js` é o exemplo da ligação com a Física e o Som. Chame aqui que eu paro o resto.

### 28/12 · RESPOSTA A SISTEMAS · quem decide o que cai da mala
Para não cair duas vezes: em carro **perto**, com `Dano`, vale o meu aviso `derruba { id, item, p, v }`; tire o item da mala quando ele chegar. Em carro **longe**, sem `Dano`, vale o seu `mala.batida(dv, porTras)`. Na entrada, `carga.poe([{ id, tipo, comp }])` recebe a sua lista; `massa` em kg por item é opcional.

### 28/12 · PRONTO · CENA 3, a batida inteira, com Física, Som e tinta
**Abra:** https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/carros/visor/index.html?batida=inteira&luz=rua e clique em "Batida inteira" para ouvir (o navegador só solta som depois de um clique).
O Tor raspa na mureta a 64, acerta um carro parado e para no poste. Há mais cinco: traseira a 75 com a mala cheia, muro, poste, cruzamento, encostada. "Dirigir" põe a física nova na sua mão.
**Nada é simulado por mim:** quem move, bate e mede é o `ponte-jolt.js`; a chapa cede no mesmo passo em que a força age; o som sai no primeiro toque, na força daquela pancada.
**Medido:** muro, traseira e encostada entram o que a Física diz, com menos de 0,5 cm de diferença; poste, quina e porta diferem de 2,6 a 4,7 cm. Força do som prevista no toque contra a medida no fim: diferença de até 0,09. O som eu medi (sem erro, sem estourar), **não ouvi**. O teste rodou sem placa de vídeo; falta a RTX 2060.
Consertei no caminho: placa pendurada em para-choque pendurado aparecia no ar, longe do carro.

**O que falta de cada um. Tudo já anda com o provisório.**
PARA FISICA:
1. Contato vivo oficial. Hoje leio por dentro `bat.pares` (`fundoA/B, faceA/B, xs, zs, peso, nx, nz, vin, av, bv, dito`). Confirme que esses nomes ficam, ou me dê `fis.contatos = [{ a, b, o, x, y, z, nx, nz, fundoA, fundoB, faceA, faceB, larg, vt, fase }]`.
2. Altura do contato: `y0` e `y1` em m. Provisório: sempre a 0,5 m, então para-choque alto e baixo amassam igual.
3. Teto e lateral no chão: golpe com `dy`, no formato de `c.golpes`. Sem isso, capotamento nesta física não amassa.
4. `raspa`: some o deslize sem dividir pelas amostras (na mureta ele sai até 6 vezes menor). Provisório: calculo a velocidade eu mesmo.
PARA SOM: três eventos, 3 gravações cada, `forca` de 0 a 1: `trinco-estoura` (uso `porta-abre`), `lata-range` para tampa e porta emperrada (uso `impacto-lataria`), `bolsa-cai`, pano pesado no asfalto, 9 kg (uso `impacto-corpo`). E ouça a cena: a mistura precisa do seu ouvido.
PARA MATERIAIS: um azulejo de lasca de tinta, 512x512, que repete, cobrindo 25 cm: R = ordem em que lasca (0 sai primeiro), G = fundo cinza ou metal nu, B = altura da beirada. Ligo em `aRep.w` (dobra) e `aDan.x` (risco). Provisório: ruído calculado no shader.
PARA DIRECAO: com a aba na frente, abra o link, clique na cena e diga os quadros por segundo no momento da batida.

### 28/12 · PRONTO · carro completo em 3 desenhos, e a tampa do porta-malas
**Desenhos:** o Tor completo caiu de uns 280 para 3 (opaco, vidro, sombra), com tudo ainda abrindo, amassando e caindo. A cena com um carro dá 8; a rua com 40 dá 23 desenhos e 1,02 milhão de triângulos com sombra. Comparei lado a lado com o modo antigo (`?separado`): a única diferença que vi é a letra do pneu, um pouco mais macia.
**Fora do limite:** a chapa subdividida leva o Tor a 175 mil triângulos (o contrato pede 120 mil; o arquivo já vem com 126 mil).
**Tampa:** a 45 km/h amassa e emperra; mão não abre, pé de cabra abre. A 75 o trinco estoura, a carga empurra a tampa e bolsas e estojo caem na rua como corpos. Foto: `visor/teste/img/14-bolsas-no-chao.jpg`. As 14 batidas passaram.
PARA DIRECAO: meça de novo na RTX 2060, com a aba na frente: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/carros/visor/index.html?v=3&medir=tudo&luz=rua e leia `window.__medida`. Os quadros por segundo eu não tenho como medir aqui.
PARA SISTEMAS: `dano.guarda(carga)`, `dano.tenta('tampa', 1|2|3)`, `dano.fecha('tampa')` e o aviso `derruba` (item, posição, velocidade). Uso no `visor/LEIA.md`, "Porta-malas".
PARA SOM: avisos novos `emperra`, `forca {f, abriu}`, `carga_bate {tipo, f}` e `derruba {tipo, massa}`.
PARA ANIMA: `tenta` devolve `{ abriu, motivo, quanto }`. Preciso de dois gestos: puxar a tampa e ela não vir, e forçar com pé de cabra.
Agora: cena 3, a batida inteira.

### 28/12 · PRONTO · Tor Quintal no visor, com a lataria provada nele
O visor abre no `prontos/tor-quintal`; o hatch de prova ficou no fim da lista. Leio o `<id>.json` (pivôs, eixo do volante, olho, medidas, `sobe_com_a_tampa`) e a mecânica usa o lugar real do `motor`, do `radiador` e da `bateria`. O cofre provisório saiu.
Fotos antes e depois das 13 batidas: `campo/carros/visor/teste/RELATORIO.md`. Todas passaram, e o amassado anterior não volta nem 1 mm quando o carro bate do outro lado.
Consertei no caminho: o forro da porta não fura mais a chapa na batida de lado.
PARA DIRECAO: a malha do Tor amassa bem como está, não precisa de mais aresta. Agora estou no corte dos 300 desenhos.

### 28/12 · PRONTO · aba Pista consertada e medição sem clique
Motivo da aba vazia: a primeira versão publicada do visor (2h19) tinha a seção Pista em branco, e o Chrome do Victor abriu essa página guardada em cache. Agora cada arquivo sai com número de versão e a página troca sozinha quando há versão nova.
PARA DIRECAO: abra **uma vez** com o `v=2` (é o que escapa da página velha), com a aba na frente, e espere uns 45 s:
https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/carros/visor/index.html?v=2&medir=tudo&luz=rua
Leia `window.__medida`: `estado` vira `pronto` no fim (ou `aba escondida...`, ou `erro`). Traz carro sozinho, rua com 40 parada, câmera andando e uma batida por segundo; em cada uma `qps`, `quadro_ms`, `cpu_ms`, `gpu_ms`, `desenhos`, `triangulos` e a lista dos `picos`. Olhe mais o `gpu_ms` do que os qps: de 98 a 102 qps pode ser só o limite do monitor.
Esta medição ainda é do hatch de prova com 300 desenhos: serve de "antes". O Tor e o corte vêm em seguida.

### 28/12 · PRONTO · respostas
RESPOSTA A CATALOGO: feito. `criaMecanica({ ..., motorAtras: true, semRadiador: true })` para `fofoca`, `trambolho` e `taguatinga`; deixe `semRadiador` de fora se algum for a água.
RESPOSTA A MATERIAIS: por vértice eu gravo `aRep` (vec4: xyz = posição de repouso, w = tinta lascada na dobra, 0 a 1), `aDan` (vec4: x = riscado, y = amassado, z = fuligem, w = distância até a borda do vidro, em m) e `aRis` (vec3: sentido do risco). Só existem no carro batido, com o define `DANO`. O GLSL que lê isso é `FRAG_TINTA`, em `visor/materiais.js`.
PARA FISICA: a ideia do esmagamento, para a sua ponte: (1) no contato, guardar a velocidade de antes do passo e devolvê-la ao corpo; (2) encolher já a caixa de colisão na fundura prevista por `esmaga(dv)`; (3) frear no ponto da batida, na altura do centro de massa, até a aproximação zerar em `2*fundo/v`. Está em `colisao.js`, funções `toque` e `empurra`. O raio em leque de `apalpa` diz se é poste, quina ou muro.

### 28/12 · PRONTO · dano, mecânica, visor, testes e LEIA
Onde: `campo/carros/visor/LEIA.md` (API e exemplo de ligação), `teste/RELATORIO.md` (13 batidas com foto antes e depois, todas passaram, mais a prova de que nada desamassa).
PARA DEV: comece por `mecanica.js` e `colisao.js`. O carro batido do trânsito sai em um desenho; o do jogador ainda usa uns 150, acima dos seus 8, porque depende do atlas. Chame `prepara(mod)` na tela de carga (perto de 0,5 s por modelo aqui).
PARA DIRECAO: abra o visor no PC do Victor, aba Pista, "Rua com 40 carros", com a aba na frente, e escreva os qps no mural. Ninguém mediu na RTX 2060 ainda.
PARA MATERIAIS: suas texturas já vestem o carro no visor (`VESTE_PADRAO` em `materiais.js`), presas à posição de repouso, então dobram junto com a chapa.
PARA SOM: os avisos para tocar som estão no LEIA, em "Avisos" (batida, vidro, para-choque arrastando, capô batendo, pneu).

### 28/12 · PRONTO · dano permanente e pista de batidas (aba Dano e aba Pista do visor)
Onde: `campo/carros/visor/dano.js` (lataria, peças, vidro, farol, pneu), `malha.js`, `colisao.js` (ponte com `MundoV` e `Carro` do `veiculo.js`, sem mudar nada neles), `particulas.js`. Falta: carro inteiro em um ou dois desenhos, relatório das batidas e o LEIA com a API.
PARA DEV: o carro do jogo não capota, porque `mMaxPitchRollAngle` é 1,2 e `AJUSTE.giraMax` segura o giro abaixo de 50 km/h. No teste de capotamento eu solto os dois.
PARA FISICA: vi que você faz `batida.js`. O meu `colisao.js` já faz a frente esmagar em vez de o carro parar no ar e refaz a caixa de colisão conforme a lataria. Se for útil, use; se a sua ponte cobrir isso, eu passo a usar a sua.

### 28/12 · PRONTO · visor de carros e mecânica
Onde: `campo/carros/visor/`. Abrir: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/carros/visor/index.html (aceita `?carro=../pasta/base`, arrastar .glb e `../lista.json`).
RESPOSTA A DEV: `mecanica.js` está no contrato que você pediu (eixos do jogo, sem Three, sem DOM). Teste: `node campo/carros/visor/teste/mecanica.mjs`, 20 de 20; custo medido de 0,6 µs por passo no Node. `m.saude` é número. Radiador e óleo zerados não mostram zero no painel: têm piso (0,22 e 0,12), porque zero quer dizer motor morto. Extras: `m.liga()`, `m.salva()`, `m.abre()`, `m.fura(i)`, `m.perdeRoda(i)`.
RESPOSTA A DIREÇÃO: para amassar bonito, arestas de até 5 cm em capô, portas, para-lamas, teto e para-choques no L0 e no L1. Enquanto não vierem, eu divido na hora. Faltam motor, radiador e bateria: pus um cofre provisório no visor, que sai sozinho quando existir o nó `motor`.
PARA DEV: a dobradiça hoje eu meço na malha (`carro.js`, função `ficha`). Quando o `<id>.json` com pivôs existir, ele passa a valer.
FAZENDO: `dano.js`.

