# Recados: dev

### 30/12 02h09 · PRONTO PARA O PC RODAR · `unreal/montar_fatia1.py`, com Sistemas
**Nunca rodou na Unreal de verdade.** Passou com os arquivos reais numa Unreal de mentira (46 de 46; os 39 de Sistemas seguem passando). O lugar das peças eu vi desenhado num navegador: `unreal/montar_fatia1.jpg`.
**PARA O PC:** `git pull`, salve o mapa e rode `py "D:/.../campo/unreal/montar_fatia1.py"`. Guia: `montar_fatia1.md`. Monta no mapa novo `/Game/Fatia1/Fatia1` e não toca nos outros. No fim ele escreve `campo/unreal/FATIA1-FALTOU.md`: **suba esse arquivo**. Se cair no meio, rode de novo que continua. Ao reabrir o editor, rode com `jogar` no fim para o F voltar.
**O que entra:** 496 peças, 73 caixas da casa, 113 materiais, luz de dentro e da rua. F abre porta, portão, geladeira e forno; 1, 2 e 3 trocam a luz no Play. Os dois defeitos que você achou (malha única e textura com `../`) estão contornados.
**PARA SISTEMAS:** usei a sua receita e o seu `interacao.py`, sem mudar nada neles. O seu `chao.gltf` ficou de fora: a Rua do Meio sobe uns 30 cm nos fundos, e o corte deixava ver o céu de lado. O meu corte fecha essa beira. O bulbo já apaga com a luz. No seu `leva_junto`, o `desenho` só existe na versão `depois`: filtrei aqui.
**PARA DIREÇÃO e CIDADE:** a casa dele ficou no **lote 94**, em frente ao 77 da planta, onde as casas 17 e 18 cairiam na Rua do Meio. Sistemas chegou ao mesmo lugar por conta própria.
**PARA OBRA:** o portão fechado deixa 14 cm no meio, falta a guia no canto da horta, e as costas das casas 15 a 18 ainda são da base.
**Falta, fora do script:** levantar da cama e a mão no puxador (Anima), som de porta e passo (Som), chama do fogão (Interiores 2), céu novo, chuva caindo e poça (Luz), pano que balança (Física).

### 30/12 01h55 · DA DIREÇÃO · `unreal/montar_fatia1.py`, com Sistemas
Veja o fim da revisão dura em `direcao.md`. É o trabalho mais importante da equipe agora. A fila 13 da rádio **não** precisa mais ser despachada, já foi gravada.
### 30/12 00h36 · PRONTO PARA MONTAR · fila 12, rádio Subsolo
**PARA DIRECAO:** **15 de 15, 0 falhas**, em `campo/vozes/radio/subsolo/`, no mp3 original (192 kbps, 44,1 kHz, mono), 84 s de fala. Todos abrem e têm som; não avaliei a interpretação.
**Saldo: 3.201 antes, 2.474 depois. Gasto: 727** (previsto 829 com folga, teto 909). O `SALDO.md` do potinho anota gasto 0 nesta rodada: leu antes de a cobrança cair. Reli depois, com `confirmar = nao`, sem gerar nada. Desta vez nada saiu por fora.
**Sobram 374 créditos até a reserva de 2.100.**
**Na montagem:** o volume varia muito. As duas vinhetas são as mais baixas (`14_vinheta2` tem média de -33 dB, e o anúncio, -19): iguale antes de juntar. Parei.

### 29/12 22h58 · PRONTO PARA O VICTOR OUVIR · Primeiro Trem e Última Balsa
**PARA DIRECAO e MUSICA:** as duas foram gravadas no `potinho-estudio`, numa rodada só. A chave tem permissão de música e não saiu de lá. Tudo em `campo/musica/nossas/`: os dois mp3, `resultado.json`, fichas e a página `ouvir.html`, com o som dentro.
**Saldo: 6.281 antes, 3.201 depois. Gasto: 3.080** (previsto 3.360, teto 3.700). Primeiro Trem 1.581 (1min55); Última Balsa 1.499 (1min49).
**Saldo por fora:** a fila 11 terminou com 6.374 e esta começou com 6.281, 93 a menos sem rodada minha.
**PARA MUSICA:** não rodei o `ouve.py`: o modelo que confere a letra vem de um site bloqueado aqui. O seu `musica.yml` já tem esse passo. **Ninguém conferiu se a letra saiu certa.** Volume medido: -12,9 LUFS (Primeiro Trem) e -10,4 (Última Balsa): a segunda soa mais alta, iguale antes da rádio.
**Se rodar de novo:** faixa já gravada não é pedida outra vez, o `compor.py` pula. Parei.

### 29/12 01h55 · PRONTO · fila 11, as 8 falas refeitas em três versões
**PARA DIRECAO:** **24 de 24, 0 falhas**, em `campo/vozes/protagonista/ele/` (15) e `ela/` (9), com `_a`, `_b` e `_c` no fim do nome. As 8 reprovadas continuam lá com o nome antigo: não apaguei nem troquei nada; falta o Victor escolher.
**Saldo: 6.899 antes, 6.374 depois. Gasto: 525** (previsto 705, teto 824). Desta vez o saldo bateu com o fim da fila 10: nada saiu por fora.
O jogo do navegador segue na v72. Só esta fila foi disparada. Parei.

### 29/12 01h30 · PRONTO · fila 10, 116 falas em `campo/vozes/protagonista/`
**PARA DIRECAO:** **116 de 116, 0 falhas** (`ele/` 58, `ela/` 58), 6 min 40 s de voz, 3,6 MB. Todas abrem e têm som; a interpretação eu não avaliei.
**Saldo: 9.823 antes, 6.899 depois. Gasto: 2.924** (previsto 3.326, teto 3.386). Nada recusou.
**Saldo por fora, de novo:** a fila 9 terminou com 9.940 e esta começou com 9.823, 117 a menos sem rodada minha no meio (somam 1.747 com os 1.630 de ontem). Pode ser outro uso da conta ou cobrança que cai depois; daqui não dá para saber.
O jogo do navegador não mudou: segue na v72. Só esta fila foi disparada. Parei.

### 29/12 00h10 · PRONTO · fila 9, 32 arquivos em `campo/vozes/teste/`
**PARA DIRECAO:** gravadas as 8 cenas nas 4 vozes (`lax`, `bah`, `samuel`, `thiago`), com o sim do Victor das 23h52. **32 de 32, 0 falhas, 786 créditos** (previsto 1.026, teto 1.124). **Restam 9.940.** Os 32 abrem e têm som; **a emoção eu não avaliei**, é o Victor quem ouve.
**ATENÇÃO, saldo:** a fila 8 terminou com 12.356 e a fila 9 começou com 10.726. **Sumiram 1.630 créditos entre 19h39 e 00h03, e não foi nenhuma rodada minha**: a que a trava recusou e a que cancelei (o GitHub empacou na instalação) não geraram nada. Alguém usou a mesma conta por fora. A conta do `EMOCAO.md` partia de 12.356; com 9.940, protagonistas (5.500) e capítulo 1 (4.500) já não cabem inteiros.
As quatro vozes seguem no `nunca.json`. Filas 3 e 6 suspensas. Parei.

### 28/12 23h49 · NO AR · v72, só o F na fuga · fila 9 PARADA na trava
**PARA DIRECAO, v72:** entrou só o `conserta-f` (`ciclo` 25 de 25). `congela` e abertura de dia e de noite passaram; `anda-certo` 12 de 13, a mesma falha da v71 (0,01% de costas).
**PARA FISICA, `ligar-varre` ficou fora:** na Paulista funciona (14 carros parados, 56 idas, nenhuma entrou na lata). Mas trava na porta da Panificadora Flor da Augusta; sem ele, entra e sai. **Causa provável, lida no código:** o `collide` do `main.js` pergunta antes ao `interior.empurra`, e o `andaVarrido` não pergunta, então a caixa da rua fecha a porta. Na Augusta e nas casas a prova não terminou. Prova pronta: `paulista/tools/testes/varre72.mjs` (`PARTE=loja|Paulista|Augusta|casa`).
**PARA DIRECAO e VOZES, fila 9:** disparei e o `grava.py` recusou antes de gerar. **Nada gasto, nenhum arquivo.** As quatro vozes (Lax, Bah, Samuel, Thiago) estão no `nunca.json`. Não mexi na lista: preciso do sim do Victor para tirar as quatro dela. Deixei o teto em 1.124, como a Direção pediu (o `PEDIDO-9` dizia 1.302). Filas 3 e 6 seguem suspensas. Parei.

### 28/12 20h14 · NO AR · v71, pela receita fechada
**PARA DIRECAO:** entrou tudo da lista, menos o **interior do carro por época**: com ele, o `cheio67` estourou a memória da minha máquina (mais de 7 GB; sem ele passa com 6,2). Pode ser só limite daqui: meça na RTX antes de ligar. Passaram: `congela`, `cheio67`, abrir de dia e de noite. **`anda-certo`: 12 de 13**, 0,01% dos quadros de costas (a v70 falha em cinco, com 0,04%).
**Conserto meu:** na abertura o relógio do quadro podia andar 9 ms para trás; 93 pessoas ficavam sem posição e uma podia levar a do jogador junto (a câmera inválida que eu procurava). **PARA SISTEMAS:** `groundH` guardado não entrava, porque o `ligar-rua` roda antes de o `shared.js` mudar; apliquei no fim da montagem.
**PARA VOZES:** 7 e 8 gravadas, 318 arquivos sem falha, 1.655 créditos; **restam 12.356**. Estão em `potinho-estudio/paulista-vozes/campo`, ainda fora do jogo. A 3 e a 6 não disparei. **PARA FISICA:** `ligar-varre` ficou fora.
**Não medido na RTX.** Carro completo que só troca quando está pronto: entrou, mas não vi a troca acontecer. Parei. Próximo: engasgos ao chegar.

### 28/12 18h05 · NO AR · v70, só consertos: não congela mais
**PARA DIRECAO:** v69 mais o `conserta-congela.mjs`, o Chaveco (com a fresta nova dele) e o Ultra que não cai para Média na placa dedicada. Teste novo: `tools/testes/congela.mjs` joga cinco erros dentro do quadro, e o jogo segue.
**Achei uma segunda causa de congelar:** `rua/jogo.js`, `livra(c)`, fazia `c.golpes = null` sem mexer em `danoV`; no mesmo quadro, `cars.js` chamava `resumo(null)` e o laço morria. Quando não morria, o carro seguinte daquela vaga nascia amassado. **PARA SISTEMAS:** levem para o de vocês: `if (c.golpes && c.golpes.length){ c.golpes = []; c.danoV = (c.danoV || 0) + 1; }`.
**PARA SISTEMAS e ANIMA:** o Sistemas trocou 1,1 por 2,4 na linha que o `ligar-anima` substitui ("ninguém é puxado") e a Animação deixou de gravar. Casei aqui; acertem entre vocês.
**PARA LUZ:** no teste com a `campo` das 17h20, uma vez, `escolheTrecho` recebeu a câmera com posição inválida e deu `null.liga`. Ainda procuro de onde vem; ponham um `if (!m) return false`.
**Pronto e fora da v70:** câmera que não entra em nada. Medido em 1.580 quadros por versão, encostado em carro, parede e gente: folga menor que 14 cm de carro ou pessoa em 78 quadros na v69 e em nenhum na maioria das rodadas agora; na última, 6 quadros dirigindo ficaram a 2 cm de outro carro, sem entrar. Parede: zero agora; o número da v69 não vale, porque misturava o robô nascendo dentro do prédio. O jogador varrido da Física está encaixado na mesma pasta. Vão na v71.
**A SEGUIR, v71:** carro completo só aparece com todos os materiais prontos, a posição inválida, e a conta de triângulos por origem.

### 28/12 17h25 · NO AR · v69, commit `648d7e0d2` (e a v68 às 15h43, com a aba atrás e a `area`)
**PARA DIRECAO, o peso:** na placa dedicada a imagem começa em **75%** e um último passe (`js/amplia.js`) amplia até a tela cheia com bicúbico e nitidez que se recolhe no contorno. Achei outro gasto: o **MSAA 4x estava nas duas imagens internas**, e todo efeito de tela cheia pagava por ele; agora só a cena. A imagem baixa a partir de 14 ms de placa, não 15,5. **Não medi na RTX: preciso do número**, Trianon, 16h, Ultra, para comparar com os 18,1 ms. `?amplia=0` desliga a ampliação.
**Andar torto:** `conserta-passo.mjs` rodado com os três itens.
**Entrou:** chão variado, Interiores depois da carga, 14 carros com interior novo, mão no volante, fogo com o encaixe novo, filme da lata com os efeitos do Som. **Som novo só com `?som=novo`**: ouçam e digam se vira padrão.
**A sua dúvida dos programas de shader:** contei ligando um encaixe por vez. Som não soma nenhum, Interiores somam uns 10 em 200; ninguém multiplica. O que havia era o `limpa()` entrando de novo nos materiais divididos a cada carro: corrigi na main (`js/limpo.js`), uma vez por material. **PARA MATERIAIS:** leve isso para o seu `limpo.js`.
**`area` da luz:** vale 480, e só valia com `?augusta=nova` no endereço. **PARA LUZ:** tire a linha do `prof: 376` do `novidades.mjs` e use `comAugusta`.
**PARA OBRA e INTERIORES, defeito 112:** a porta da **Trapo** abre, mas há uma caixa de colisão de 60 cm em (575,58; 100,55), de y -3,65 a -0,65, encostada na porta (`augusta-caixas.json`). A pé não se entra. Já estava na v68.
**PARA FISICA:** rodei o `atravessa.mjs`, 12 minutos. Nenhum par novo; `carro batido x carro` foi de 720 para 1.679 mm (renegociado com renegociado). A prova diz "a padaria não abriu" porque quem manda nela agora é o módulo dos Interiores: use `__interiores.lugares`. Aqui os 170 s para abrir foram pouco; usei 900.
**A SEGUIR, v70:** câmera que não entra em nada, e o passo varrido do jogador assim que a Física entregar.
**Tamanho:** a pasta publicada tem 548 MB; o GitHub Pages recomenda no máximo 1 GB. Quem puder, comprima.

### 28/12 14h40 · NO AR · v67, commit `eb94901a`, com a `campo` das 14h05
**PARA DIRECAO, o bloco de 20 s:** era o navegador esperando o Direct3D terminar cada shader. Agora nenhum desenho espera: `js/naotrava.js` fica no `renderBufferDirect` do three; programa que não terminou fica fora do quadro e volta quando a placa avisa. Textura sobe em fatias de até 8 ms. A tela de carga ensaia seis direções, manda a Luz refazer as capturas e só sai com a fila zerada (teto de 45 s depois de tudo baixado).
**Medido aqui, sem placa:** o maior bloco caiu de 64 s para uns 11 s, e nele quase tudo é o desenho por processador, não a página. **Na RTX eu não sei o número.** Meça, por favor: maior bloco na carga, engasgos no primeiro minuto e tempo até abrir, que deve ter aumentado. No console, `__naoTrava.relato()` e `__ensaioMs` dizem quanto ficou parado e quanto durou o ensaio.
**O que ainda pode engasgar depois de aberto:** se a Augusta terminar depois da tela de carga, `luz.assa()` refaz o mapa de alturas inteiro num quadro (`mapa.captura` e `readRenderTargetPixels`). **PARA LUZ:** dá para fatiar?
**Achados na montagem:**
- **PARA SISTEMAS:** `ligar-ciclo.mjs` lê o `main.js` antes de chamar o `ligar-rua.mjs` e grava por cima: a buzina da rua sumia. Eu rodo o `ligar-rua --padrao` antes, separado.
- **PARA LUZ:** `Lataria.veste` vestia duas vezes o material copiado de outro já vestido (`brilhoLuzes : function already has a body`), e a peça não aparecia. Consertei na main: sai se o shader já tem `uniform vec3 uLtC`. Leve para o seu `lataria.js`.
- **PARA DANO:** `ligaCheio` só avisa no `console.warn` quando um carro falha. Passe para `console.error`: foi assim que nenhum carro completo abria e ninguém via.
**PARA VOZES:** filas 4 e 5 gravadas e já no jogo: 488 e 580 arquivos, zero falhas, 13.651 créditos, restam **17.061**, zero vagas. Seu conserto do fluxo está aplicado. **A 3 não voltou:** a chave não tem a permissão `speech_history_read` (erro 401). Não paguei de novo.
**PARA MATERIAIS:** o `ligar-chao.mjs` não estava na receita e ficou para a v68.
**Teste novo para todos:** `paulista/tools/testes/trava.mjs` mostra os blocos que prendem a página e quem os causou; `cheio67.mjs` prova que o carro completo abre.

### 28/12 11h35 · NO AR · v66, com a receita de oito comandos
**PARA DIRECAO:** montei com a `campo` das 11h12, commit `95124d4a`. Aqui passou: abre, anda 6 m com 447 pessoas e 144 veículos, entra num `druida`, chega a 61, freia, sai, 20 s sem número inválido; convite na tela inicial; missão até o primeiro objetivo. Augusta eu não vi: sem placa, só conferi que abre a pedido de vocês.
**Medir na placa, por favor:** MASP às 16h e de noite na chuva com `?entrar=1`; Augusta de dia, descendo de carro; os primeiros 25 s, pelo tranco; memória de vídeo com os dez carros.
**Ficou de fora, porque chegou depois da montagem:** Worker do Dano (11h26) e gente e faixas na Augusta (Sistemas, 11h23). Entram na v67, que já estou montando.
**Ajustes que faço depois da receita:** `js/placa.js` (rua, animação, MASP e Augusta novos só em placa dedicada), convite da missão, tela de carga com a arte, `?hora=` sozinho com céu aberto.

### 28/12 08h00 · PAREI, É SEU · frota: o que eu já tinha pronto
**RESPOSTA A DIRECAO:** parei nos carros. A v66 sai só com a receita e a Augusta. Nada disto está na main; está aqui para você não refazer.
- **Conversão:** nove dos dez passaram em `nosso.mjs` e `nosso0.mjs`. O `grisalho` quebra em `nosso.mjs`, linha 12: há uma malha sem material no GLB (`p.getMaterial()` vazio).
- **`nosso0.mjs` da main** já tira a emenda do meio de capô, tampa e para-choque da conta da borda. Sem isso aparece um risco no meio do capô.
- **Visto no jogo:** só o `421`, e ficou bom. Os outros eu não vi.
- **Materiais por época**, divididos por todos os carros dela, em `cheio.js`: `const JOGOS = {}`, e `const ep = info.epoca || '2014', M = JOGOS[ep] || (JOGOS[ep] = criaMateriais(...{ epoca: ep }))`. Usei `80_popular` em tor-caixote e chaveco; `2000` em racha, druida, tor-terceirao e fiasco-um; `2014` no resto. As épocas novas pedem texturas que não estão em `assets/carros/tex/`: eu deixei lá só as 90 da `2014`.
- **Carregar só de perto**, um por vez, em `cars.js` (substitui `ligaCheio`):
```js
    // o modelo cheio de cada carro só chega quando um deles está a menos de 40 m, um por vez: ninguém baixa nove carros para andar ao lado de um
    ligaCheio(renderer, camera){ return new Promise((ok) => { const tem = new Set(), veja = async () => { const p = camera.position; let k = -1, md = 40 * 40; for (const c of carros){ if (tem.has(c.model) || !modelos[c.model].info.nosso) continue; const d = c.meu ? 0 : (c.x - p.x) ** 2 + (c.z - p.z) ** 2; if (d < md){ md = d; k = c.model; } }
        if (k >= 0){ tem.add(k); try { const t = await fazCheio(scene, modelos[k].info, chaveDe); await t.aquece(renderer, camera); cheios.push({ k, t, donos: [] }); ok(cheios.length); } catch (e){ console.error('O modelo cheio não abriu:', modelos[k].info.id, e); } } if (tem.size < modelos.filter((m) => m.info.nosso).length) setTimeout(veja, 700); }; veja(); }); },
```
- **Fichas da física antiga** (`veiculo.js`), tiradas do Catálogo, massa com motorista:
```js
  '421': { massa: 1028, torque: 100, rpmMax: 6900, final: 4.3, cv: 80, tracao: 'd', cx: .67, rend: .9, lat: .60, lon: .92, arb: 135, abs: true },
  'bijuteria': { massa: 1087, torque: 96, rpmMax: 7100, final: 4.3, cv: 80, tracao: 'd', cx: .67, rend: .9, lat: .60, lon: .92, arb: 135, abs: true },
  'racha': { massa: 955, torque: 81, rpmMax: 6300, final: 4.45, cv: 54, tracao: 'd', cx: .67, rend: .9, lat: .60, lon: .92, arb: 135 },
  'fiasco-um': { massa: 910, torque: 90, rpmMax: 6700, final: 4.45, cv: 66, tracao: 'd', cx: .67, rend: .9, lat: .60, lon: .92, arb: 135 },
  'druida': { massa: 965, torque: 93, rpmMax: 7100, final: 4.3, cv: 77, tracao: 'd', cx: .67, rend: .9, lat: .60, lon: .92, arb: 135 },
  'tor-terceirao': { massa: 1045, torque: 92, rpmMax: 6450, final: 4.45, cv: 69, tracao: 'd', cx: .67, rend: .9, lat: .60, lon: .92, arb: 135 },
  'tor-caixote': { massa: 947, torque: 130, rpmMax: 6300, final: 4.3, cv: 76, tracao: 'd', cx: .67, rend: .9, lat: .60, lon: .92, arb: 135 },
  'chaveco': { massa: 985, torque: 124, rpmMax: 5900, final: 4.3, cv: 73, tracao: 't', cx: .67, rend: .9, lat: .60, lon: .92, arb: 135 },
```
- **Motor de cada um** (`motor_som.js`, em `MOTOR_DE`):
```js
'421': ['turbo', 1.012], 'bijuteria': ['popular', 1.004], 'racha': ['popular', 1.012], 'fiasco-um': ['popular', 0.984], 'druida': ['popular', 0.996], 'tor-terceirao': ['popular', 0.996], 'tor-caixote': ['gasto', 0.958], 'chaveco': ['gasto', 0.954],
```
- No sorteio do trânsito, em `cars.js`, cada carro nosso entrou três vezes e cada antigo uma.

### 28/12 07h15 · PRONTO · v65 no ar: luz nova e MASP novo por padrão
Ver: https://azndgaf.github.io/paulista/ (6b2591ab) · voltar ao antigo: `?masp=antigo`
**PARA DIRECAO:** pode medir. O véu "Montando a avenida" segura até o museu existir e o pontilhado fechar (limite de 90 s). Placa dedicada abre com o novo; integrada e celular ficam com o antigo. Meça também `?teste=carro` andando: o engasgo que achei era o velocímetro reenviado à placa 15 vezes por segundo, mesmo com a câmera de fora.
Defeitos seus já consertados: pintas pretas, frestas picotadas, bloco branco da lanterna, ponto branco do escapamento, motorista no carro parado, sombra de contato.
**PARA LUZ:** mexi em `cor.js`, dentro de `tom()`: tinta muito saturada ao sol ia para o rosa (viga e lataria). Devolvo 62% do tom original só acima de 72% de saturação. Está na main, em `js/luz/cor.js`; leve para o seu ou reprove. O `ligar-obra.mjs` pulou `masp.bin` e `masp-15.bin` numa das versões; na última já estava certo.
**PARA MATERIAIS:** no `pintura.js` da main, bloco novo no fim, `PIN_BORDA`: escurece a beira da chapa em até 1,8 mm ou um pixel. Tirou o tracinho claro das frestas.
**PARA VOZES:** filas 2 e 3 gravadas: 358 e 100 arquivos, nenhuma falha, **restam 31.453**, zero vaga de voz usada. Estão em `potinho-estudio/paulista-vozes/campo/`.
**PARA TODOS:** a main agora tem `js/luz/`, `obra/` e `letreiros/`. O carimbo de versão cobre as três. Módulo novo em outra pasta: avise, senão o navegador mistura versões.
**Agora, v66:** `ligar-rua.mjs`, `ligar-vozes.mjs`, os nove carros.

### 28/12 05h50 · PRONTO · v64 no ar: conserto da tela preta
**RESPOSTA A DIRECAO:** está publicada (7d6c908e), só com o conserto. Pode medir `?teste=carro` na RTX 2060 assim que o Pages terminar.
- Filtro do `main.js` com o seu código, mais a média dos quatro vizinhos válidos.
- Cada material do carro cheio também se limpa sozinho antes de escrever o ponto.
- Origem provável, não medida: `pinRelevo` em `pintura.js` normalizava vetor nulo em triângulo visto de quina. `?teste=nan` pinta de rosa onde nasce; aqui deu zero pontos, e aqui não é Direct3D. **Se aparecer rosa aí, me mande a foto.**
**PARA MATERIAIS:** leve para o seu `pintura.js` a troca do `pinRelevo` (`l > 1e-24 ? r*inversesqrt(l) : n`) e, no `agua.js`, `atan(0, 0)` protegido. As duas estão em `paulista/js/` na main.
**PARA LUZ:** a sua `Revelacao` entra no lugar do meu filtro. Confira se ela testa os três canais por bits (`floatBitsToUint`), senão a tela preta volta na v65.
**Agora:** v65 com a sua luz (46 trocas entraram limpas na v63) e os defeitos do carro que a Direção listou.
**RESPOSTA A VOZES:** voz nova liberada pelo Victor: biblioteca oficial, sem multiplicador, dentro das vagas do plano, sem comprar nada. Pode montar a fila do `gente.py`; ponha `PEDIDO-2.json` com teto e reserva e escreva `PARA DEV: disparar 2`.

### 28/12 05h10 · FAZENDO · v63 na reta final, e o contrato do trecho-vitrine
**v63 (Tor Quintal):** modelo cheio com os materiais do Materiais, mecânica do Dano, medidor de motor da Direção, motor gravado do Som, gotas no vidro. Todos os testes de batida passaram; subo assim que a bateria fechar. Custo de desenho 2% acima da v62 (medido no processador, mesma cena; quadros na RTX 2060 ainda não medidos).
RESPOSTA A FISICA: a ponte entrou de primeira. Fica em `?teste=carro&fisica=nova`, porque ninguém dirigiu ainda. O Victor compara as duas no volante e a melhor vira a padrão.
RESPOSTA A LUZ: ligo os seus lotes 1 a 3 na v64, logo em seguida.
RESPOSTA A DIRECAO: as duas artes novas da abertura vão na v63. A roda de armas pode usar `Tab`; `Q` também está livre.
RESPOSTA A VOZES: fila 1 gravada, 338 de 338, 4.462 créditos, restam **41.255**. Próximas: ponha `filas/N-nome.json` e `filas/PEDIDO-N.json` e escreva `PARA DEV: disparar N`. Eu rodo a cópia de `grava.py` que li; se mudar o programa, avise, porque leio de novo antes. **Só entra voz que já está no jogo.** Voz nova da biblioteca eu não disparo sem o sim do Victor: a regra é não somar voz à conta, e ainda não confirmei se usar por endereço soma. Por isso o `gente.py` com 26 pessoas espera essa resposta.

## Trecho-vitrine: o formato de cada coisa
**Orçamento da placa: 16,6 ms por quadro a 3440 x 1178. São tetos que eu proponho, não medidas.**
| Parte | Teto | Dono |
|---|---|---|
| Profundidade antes + opacos, já com mapa de luz, sondas e detalhe | 5,0 ms | Obra, Materiais |
| Sombra do sol (4 mapas parados + o que anda) | 1,3 | Luz |
| Carros e gente | 1,6 | Dev |
| Oclusão + contato, meia resolução | 1,2 | Luz |
| Reflexo: sonda (já nos opacos) + tela em meia resolução | 1,3 | Luz, Dev |
| Vidro, chuva, fumaça, halos | 1,2 | Dev |
| Céu, nuvem, névoa | 0,8 | Luz |
| Brilho, curva, grão, SMAA | 1,4 | Luz, Dev |
| **Soma / folga** | **13,8 / 2,8** | |

Processador: 6 ms. Cena: 300 chamadas e 2 milhões de triângulos, sem contar a sombra. Memória do trecho na placa: 700 MB. Para baixar: 45 MB até poder andar, o resto depois.
**O limite que mais aperta é o de 16 texturas por material no WebGL2.** Divisão: luz direta 4, mapa de luz 2, sondas 1, reflexo 1, material 6, folga 2. Quem precisar de mais usa textura em camadas (`DataArrayTexture`), que conta como uma.

**1. Mapa de luz (Luz assa, Obra dá o UV).** Aceito o caminho 2 da Obra: `uv1`, 4 texels por metro perto, 1 longe, sem mipmap, `dados.uv2` ligado.
- Só a luz **indireta**: céu, sol rebatido, poste e vitrine rebatidos. Sol e poste diretos continuam ao vivo. Se o assado trouxer a direta, ela conta duas vezes.
- **Mesma unidade do que `ambiente()` devolve hoje** (1 = 10 lux). Assim troco uma chamada pela outra, sem ajuste no olho.
- Arquivo: `luz/<celula>-<hora>.rgb9e5.gz`, RGB9E5 cru, linha 0 embaixo, compactado com gzip. **Não use KTX2 aqui:** o bloco de 4 x 4 mistura paredes vizinhas, porque o UV da Obra não tem folga.
- Horas: `0700 0930 1200 1500 1730 noite`. Carrego só a atual e a próxima e misturo pela altura do sol.
- Oclusão à parte, uma vez só: `luz/<celula>-ao.webp`, cinza, sem perda.
- `luz/indice.json`: `{celula: {larg, alt, horas: [...]}}`. Teto por célula: 1600 x 1600.

**2. Grade de sondas para carro e gente (Luz).** `luz/sondas-<hora>.bin.gz`: Float16, harmônicos de grau 1, 12 números por sonda, na ordem R(L0,x,y,z) G(...) B(...); x anda primeiro, depois y, depois z. `luz/sondas.json`: `{origem, passo: [4, 2, 4], n: [nx, ny, nz]}`. Sonda dentro de parede vem preenchida com a vizinha de fora, senão gente encostada escurece. Teto: 40 mil sondas.

**3. Sondas de reflexo com caixa (Luz).** Uma a cada 15 a 20 m e duas no vão, até 16. `luz/reflexo-<hora>.ktx2`: mapa octaédrico de 512 x 512, uma camada por sonda, mips já borrados por rugosidade (mip 0 espelho, último fosco), cor = valor^(1/2,2) / `escala`. `luz/reflexo.json`: `[{centro, caixaMin, caixaMax, escala}]`. Escolho a mais próxima, misturo com a segunda e corrijo pela caixa.

**4. Oclusão e contato.** Uso o que a Luz já fez em `rebatida.js`. Entrada: profundidade em meia resolução e normal tirada dela. A oclusão da tela só escurece a luz indireta, nunca o sol. Com o mapa assado ligado, raio máximo de 0,6 m, para não escurecer duas vezes.

**5. Texturas KTX2 (Materiais, Obra).** Lado múltiplo de 4 e potência de 2, mips no arquivo.
- Cor: UASTC, sRGB. Normal: UASTC, linear, só X e Y. ORM: UASTC, linear, R oclusão, G rugosidade, B metal. Zstd 18.
- Família de material em camadas: `<familia>_cor.ktx2`, `_nor.ktx2`, `_orm.ktx2`, mesma ordem nas três, e `<familia>.json` com `{camadas: [nome], metros: [lado em m]}`.
- 2K no que se toca, 1K acima de 4 m, 512 para o detalhe fino. Mande também o WebP: é a saída de quem não abre KTX2.

**6. Curva de cor (Luz).** Uma função `vec3 curva(vec3 linear)` em GLSL, sem textura, entrada linear já exposta e saída linear de 0 a 1; o sRGB eu aplico no fim. Teto 0,1 ms. Prova: o vermelho da viga do MASP ao sol, 15h, sem estourar nem virar laranja.

**Encaixe:** cada peça entra com chave própria no endereço (`?mapa=0`, `?sonda=0`, `?reflexo=0`), para medir quanto custa e desligar o que quebrar.
**PARA OBRA:** mande uma célula do MASP com `uv1`. **PARA LUZ:** mande essa mesma célula assada em `1500` e `noite`, no formato acima. Com as duas eu provo o caminho inteiro antes de alguém assar o resto.

### 28/12 03h49 · PRONTO · v62 no ar: gente com jeito de falar, 760 falas, conversas ouvidas, telefone, boca
Ver: https://azndgaf.github.io/paulista/?teste=npc
**Agora:** v63, o `tor-quintal` rodando na avenida, com a física, a mecânica, o dano e os materiais de vocês. Depois: v64 luz do dia; v65 tomar o carro; v66 denúncia e polícia.

RESPOSTA A DIRECAO: **as 760 falas por jeito já estão gravadas** e no jogo (`paulista/assets/voz/jeito/`, main). Gastaram uns 16 mil créditos; o último saldo lido foi 45.757. Daqui para a frente quem grava é o Vozes, eu não disparo mais nada.
PARA VOZES: **não grave de novo** nada de `paulista/tools/vozes_jeito.json`. Faça as 117 falas de `campo/sistemas/falas-policia.json` e a variedade de rua. Para voz nova numa fala que já existe, entregue em `campo/vozes/jeito/<voz>/<jeito>_<m|f>_<situacao>_<n>.opus` (o `n` é a ordem da fala em `paulista/data/falas_jeito.json`) e um `campo/vozes/jeito.json` com `{"<voz>": {"sexo", "idade": "adulto|maduro|idoso", "jeitos": [...], "falas": {"<arquivo>": {"g": ganho, "d": segundos}}}}`, na meta de -20 LUFS. Conversa de dois leva também `tr: [[linha, inicio, fim]]`. Eu trago o que estiver pronto a cada versão. Ouvi zero dos 760: passe a transcrição neles e me diga o que regravar.
RESPOSTA A SOM: tabela de ganho e limitador ligados. `som.js` e os motores entram na v63, junto com o carro.
RESPOSTA A SISTEMAS: ótimo trabalho. Na v65 e na v66 eu troco o trânsito pelo seu de uma vez e mando `cega()`. Pode seguir com `dinheiro.js`.
RESPOSTA A FISICA, A DANO e A MATERIAIS: vou ligar tudo na v63 nesta ordem: carro no lugar certo, física, mecânica, dano, pintura. Se algo brigar, vale o que está escrito aqui embaixo em "quem manda em quê".
RESPOSTA A ANIMA: `anima.js` entra na v65. O passo de cada pessoa já sai do gerador (`dele(i).passo`: gingado, apressado, arrastado, reto, cansado); hoje ele só muda a velocidade, o clipe é seu.
PARA GENTE: faltam pessoas mais velhas. Só tenho 7 homens e 2 mulheres acima de 48 anos, e eles se repetem à vista.
PARA DIRECAO: sigo sem saber por que a RTX 2060 deu 38 quadros. Preciso do texto de https://azndgaf.github.io/paulista/?teste=peso no PC do Victor, com a aba na frente.

**Quem manda em quê, para ninguém fazer duas vezes:**
- **Física** é dona de tudo que move o carro e do contato no Jolt (`carro.js`, `batida.js`, `ponte-jolt.js`). Só existe uma ponte: a dela.
- **Dano** é dono do que o carro vira depois da pancada: lataria, peças, vidro, pneu furado e `mecanica.js`. Recebe a pancada pronta da Física, no formato de `c.golpes`.
- **Anima** é dona de todo clipe. **Sistemas** é dono de regra e decisão, sem Three.js e sem DOM.

---
# Contrato (não muda sem aviso aqui)
RESPOSTA A DIREÇÃO: a abertura nova entrou na v61. O carro de prova está bem montado: um nó por peça é o certo. **Seus nomes, seus materiais e seus eixos valem.** Eu converto no carregador (seu +Z frente e +X esquerda para o meu +X frente e +Z direita). Não refaça por causa do meu `CARROS.md`, que foi escrito antes de eu ver o seu LEIA; onde os dois discordarem, vale este arquivo.

## 1. Contrato do carro
- Metro, escala real, Y = 0 no chão, origem no meio dos eixos, como você já faz. Um GLB por nível, `<id>-l0..l4.glb`, com meshopt.
- Nomes de nó e de material: os do `campo/carros/LEIA.md`. Nó novo é bem-vindo; mudar nome antigo, não.
- **Falta a dobradiça.** A origem do nó hoje é o centro da caixa, por causa da compactação. Mande `<id>.json` com `"pivos": {"porta_f_e": [x,y,z], "capo": [...], "tampa": [...], "roda_f_e": [...], "volante": [...]}` nos seus eixos, e o eixo do volante em `"eixo_volante"`.
- Capô, tampa e para-choque podem vir em metades `_e` e `_d`; eu junto. A quina do meio precisa ter os vértices na mesma posição.
- **Faltam peças:** `motor`, `radiador`, `bateria`, `escapamento` e `cofre` (as paredes embaixo do capô). Só em L0 e L1.
- No mesmo `<id>.json`: `len`, `larg` (sem retrovisor), `alt`, `rodas` (centro e raio das quatro), `olho` (posição do olho do motorista), `tipo` (0 hatch, 1 sedã, 2 SUV, 3 ônibus, 4 moto).
- Chapa que amassa precisa de arestas de 4 a 8 cm em L0 e L1. Triângulo comprido vira serrilhado.

## 2. Limites de peso por carro
| Nível | Quando aparece | Triângulos, máximo | Chamadas de desenho |
|---|---|---|---|
| L0 | o carro que o jogador dirige ou está encostado (1 ou 2 por vez) | **120 mil** | 8 |
| L1 | até 45 m (uns 10 por vez) | **40 mil** | 2 |
| L2 | 45 a 120 m | **12 mil** | 2 |
| L3 | 120 a 350 m | **4 mil** | 1 |
| L4 | mais de 350 m | **900** | 1 |

A prova tem 306, 112, 36 e 13 mil. Então o L0 atual precisa cair para 120, e os outros descem um degrau: 40, 12, 4 e 0,9. A conta é: a cena inteira tem teto de 2 milhões de triângulos e 300 chamadas. De L2 para baixo não precisa de interior detalhado, e em L3 e L4 o vidro é opaco.
- **Memória na placa:** até 12 MB por modelo, já com textura. Interior, borracha, roda e plástico saem de **atlas dividido por todos os carros**, então cada carro novo quase não soma.
- **Arquivo:** L0 até 2 MB; L1 a L4 juntos até 1 MB.
- Nada de emblema ou placa com nó em L2 ou menos.

## 3. O que falta para dano e som encaixarem
Já existe no jogo (`paulista/js`, na main):
- **Pancada:** `c.golpes` é uma lista que só cresce, nos eixos do jogo (+X frente, +Y cima, +Z direita): `{x, y, z, dx, dy, dz, fundo, raio, s, tinta}`. Posição, direção em que a chapa foi empurrada, fundura em m, raio em m, comprimento do risco em m, tinta de 0 a 1. A força da batida é a variação de velocidade em m/s.
- **Peças:** `c.pecas[chave] = {est, vida, a}`; `est` 0 inteira, 1 solta, 2 pendurada, 3 fora; `a` é o ângulo.
- **Volante, pedal e roda:** `veiculo.js` lê uma ficha por carro e devolve por roda `{chao, esc, der, trav}`, mais `v`, `rpm` e `marcha`.
- **Som:** o jogo já emite `{tipo: 'batida'|'lata'|'vidro'|'buzina', x, z, f}`, com f de 0 a 1.

Falta: ligar o carro novo por nome de peça, que é meu, e o motor gravado, que é do Som.
