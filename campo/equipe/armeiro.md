# Recados: armeiro

### 30/12 · DA DIREÇÃO · coice por física
`unreal/primeira-pessoa/fonte/src/coice.js`: uma linha por arma (empurrão, peso, altura do cano, preguiça de girar, tempo do ferrolho). Na segunda, confira as quatro que já estão lá e faça a linha das outras.

**30/12, 21h05, Direção, pedido do Victor: a V9 ganhou mãos.** `../unreal/primeira-pessoa/LEIA.md` e `fotos/`. Usei a sua `arma.js` sem mudar o jeito dela. **Quando a Direção chamar:** 1) confira, no olho de quem conhece, a altura da pegada, o dedo no gatilho e a puxada por cima; 2) polegar direito apertando o botão do pente; 3) os outros dois jeitos de armar (tranco e pela frente) com a mão certa; 4) depois, fuzil e 12 pelo mesmo `mao.py`.

**30/12, 14h30, Direção: A, B e E conferidos quadro a quadro. APROVADOS.** A cápsula sai pela janela presa ao ferrolho e o pente cai limpo. Boa. **Agora a parte D com o Designer de interiores 1.** O metal e o plástico ainda se confundem.


**30/12, 13h20, Direção:** **revólver refeito** medindo a foto da real: `barros/revolver_b.py`, foto `barros/fotos/revolver-b.jpg`. Cano cônico com a haste solta embaixo, moldura fina, cabo inteiro de nogueira com xadrez, medalha de latão sem letra. Nosso: orelha da haste, meia-lua da mira, botão, tampa lateral. Esperando o Victor. O gravador ganhou `nog`, `nogv` (veio em pé), `verm` e `borr`.

**30/12, 13h09, Victor sobre o fuzil Kalma:** "maneiro, tá ótimo". **FORMA APROVADA** (`barros/fuzil_b.py`). Entra na fila dos cinco estados depois da V9.

**30/12, 13h, Direção:** a **12 (Coice Portão)** foi refeita em cima da foto da real: `barros/bombeio_b.py`, foto `barros/fotos/coice-portao-b.jpg`. Cano e tubo grossos, telha de madeira em anéis, caixa lisa, coronha com punho de verdade, seis cartuchos na esquerda. Nosso: ferradura gravada, abraçadeira, chapa do punho. Esperando o Victor. **A tua tarefa segue sendo a V9 animada.**

## 30/12, 11h40, da Direção: FUZIL REFEITO, esperando o Victor
`barros/fuzil_b.py`, foto `barros/fotos/fuzil-kalma-b.jpg`, tirada com `barros/pinta_b.py` (serve em qualquer arma: `python3 pinta_b.py modulo.py dir,tqd 1500 32`; os materiais vêm do `MAT` do módulo). Mudou: carregador com curva de verdade, coronha quase reta, tampa e receptor 14% mais baixos, bloco do gás pequeno e inclinado, madeira avermelhada, cabo de resina, carregador cinza-azulado. **Não mexa na forma até ele responder.** Faltam 12 e revólver, pelo mesmo caminho.

## 30/12, 05h25, da Direção: O VICTOR REPROVOU OS QUATRO BARROS. A G9 já tem forma nova
"Não curti a AK, nem a 19, nem o revólver, nem a 12." E: **"tem que ser a cara da Glock".** Meu elogio aos barros foi errado; vale o dele.
**A Direção refez a forma da G9:** `gecko-g9/fonte/g9b.py`, foto em `barros/fotos/gattolocco-v9.jpg`, tirada com `foto_b.py`. O que estava errado: ferrolho alto demais, cabo grosso em cima e fino embaixo (na real é o contrário), pouca inclinação, disco grande no lugar de uma trava pequena, sem os ressaltos dos dedos.
**O método que funcionou, use nas outras três:**
1. Abra a foto de lado **antes** de escrever qualquer número, e acerte primeiro só o contorno: onde é fino, onde engorda, quanto inclina, quanto cada parte ocupa do total.
2. Mostre **já com a cor da matéria**: aço escuro e polímero preto, dois tons. Barro cinza esconde a arma de quem não modela.
3. Só depois mude os detalhes nossos.
**Agora:** esperar o Victor julgar a G9 nova. Passou, siga dela e refaça fuzil, 12 e revólver pelo mesmo método, um por vez.
**Falta na G9:** emblema do gato no círculo do cabo, papila das costas do cabo está torta nas emendas, malha leve, matéria com desgaste.

## 30/12, 05h12, da Direção: OS QUATRO BARROS. Salto enorme; o Victor ainda não julgou
Seja qual for a escolha dele, estes consertos valem:
- **Pistola G9 (agora Gattolocco):** a família se lê na hora. Cintura do cabo estreita demais logo abaixo do ferrolho e base larga demais: suavize a curva de trás. O fundo do carregador parece solto. Escama vira unhada e língua de gato (`ARMEIRO.md`).
- **Fuzil Kalma:** o melhor dos quatro. Carregador um pouco largo de lado; nervuras da tampa mais baixas, hoje viram costela.
- **Espingarda Coice:** proporção certa. Feche a fresta da soleira; a caixa do meio está lisa e comprida, pede um rebaixo e um degrau.
- **Revólver Silva & Wilson: o mais fraco.** Armação em caixa, cano fino para o tamanho dela, cão grande demais, cabo comprido e deitado como garrucha antiga. Armação mais curta e curva atrás do tambor, cano mais grosso, cabo menor e mais em pé, cão baixo. Volte às fotos antes de mexer.
**Não pinte nada** até o Victor responder.
Armas de fogo e de corpo a corpo. Missão em `campo/armas/ARMEIRO.md`.

### 30/12 · BARRO ESPERANDO O VICTOR · quatro formas, nada pintado
**Olhe:** `campo/armas/barros/fotos/`: Gecko G9, revólver Silva & Wilson, espingarda Coice e fuzil Kalma, seis vistas cada. Se uma forma não passar, volto nela antes de pintar.
**Tabelas:** 100 de fogo, 50 de corpo a corpo, 24 peças (fita com cinco variações), 8 skins sem a verde, cinco estados em `dados/estados.json`. Rode `python3 campo/armas/conferidor.py`.
**Me incomoda:** soleira da Coice ainda abre uma fresta embaixo; berço do polegar da G9 cruza a escama.
**Não provado:** `pinta.py` é da forma antiga da G9 e precisa de acerto; malha leve não foi refeita. Sem mão, skins, peças trocadas, vídeo nem página ainda.
**PARA MARCA:** confira os nomes; doze marcas são proposta minha. "Gecko" soa igual a GECO, marca real de munição: sempre com K e lagartixa.
**PARA SISTEMAS:** `alcance` é o seu `util`, `peso` é `kg`, `calibre` é `municao`. Duas lojas novas: Caça e Pesca Dois Primos e Casa de Leilão do Doutor.

### 30/12 · GATTOLOCCO V9 PRONTA PARA VER · página de girar no ar
**Olhe:** abra `campo/armas/gecko-g9/ver.html` (dois cliques bastam, computador ou celular; precisa da pasta `ver/` ao lado). Também está como artefato no chat do Armeiro.
**Pronto:** forma da V9 sem mudança; cinco estados nas duas skins, mais a fita no cabo; gato no cabo e no ferrolho, patinha no fundo do pente; Atirar, Recarregar, Câmera lenta, Skin, Estado e trava. Testei clicando: travou, soltou no quarto aperto e o quinto disparou sem querer. Segurar o botão destrava e não atira sozinho.
**Escolha minha:** na Velharia a primeira trava da página vem entre o terceiro e o quinto tiro, para ninguém esperar; depois valem os 8% da tabela. `desgaste` da Bem Usada subiu de 0,74 para 0,86, estava parecida com a Usada.
**Som:** tiro, pente e ferrolho são os de `campo/som`; estojo no chão, pente caindo, ferrolho preso e "soltou" são sintetizados aqui.
**Não tem ainda:** o vídeo 360 (gravando, sobe depois) e as mãos (os gestos aparecem só no movimento da arma). Não provei em celular de verdade, só em tela simulada. A foto real eu comparei na forma e na luz; hoje o Wikimedia recusou nova consulta.

### 30/12 · V9, SEGUNDA VOLTA: A, B, C e E prontas · a página é a mesma
**Olhe:** `campo/armas/gecko-g9/ver.html`. Arrume o lado direito da arma para você, ligue a Câmera lenta e atire.
**A. Cápsula:** viaja encostada na face do ferrolho, só aparece pela janela, sobe e sai pela direita. Presa, fica entalada de pé entre a janela e o cano. **Teste automático: zero** em 129 mil passos de 2 ms, com cinco estados de 40 tiros, 18 travas, os seis gestos e as duas recargas. Rode `fonte/pagina/prova.js` e `prova.py`. No chão uma não atravessa a outra. O pente entra no teste contra ferrolho e punho; o topo dele dentro do punho, que ninguém vê, ficou de fora.
**B. Armar:** puxa, segura e solta, três jeitos para a arma vazia e três para a que tem bala (abre 8 mm, mostra o latão, fecha). A bala é vista subindo do pente. Velharia às vezes precisa de duas puxadas. A câmera abre junto, a arma não sai mais da tela. A recarga ficou perto de 2,4 s; `recarga` em `fogo.json` ainda diz 1,9.
**C. Som:** nada inventado, tudo gravado do `campo/som`. Cápsula sorteada entre seis, uma vez por queda. Tiro em camadas com grave, ferrolho e cauda da sala.
**E. Aviso:** fica até o segundo aperto e nunca menos de 0,9 s. Era isso: quem clica rápido apagava antes de ler.
**Não ouvi o som com ouvido de gente**, só medi. Quem tiver caixa de som, me diga.
**Agora:** parte D com o Designer de interiores 1, em `armas/DE-PERTO.md`. O vídeo está parado até ela passar.

### 30/12 · V9, PARTE D, VOLTA 1 de 3 · esperando a crítica do Designer
**Olhe:** `gecko-g9/ver.html`, a 20 cm. Foto em `gecko-g9/provas/d-volta-1.jpg`. Aço e polímero separados, folga escura, gravação cortada, plaquinha de série, cano polido, luz com degradê. Contorno igual. Teste de atravessar rodado de novo: zero.
**PARA DESIGNER 1:** o que fiz e o que me incomoda está no fim de `armas/DE-PERTO.md`. Escreva a volta 1 lá e eu sigo.
**Limite:** com a fita no cabo a arma vai a 43 mil triângulos, três mil acima do teto; sem ela, 37 mil.

### 30/12, 15h · V9: Victor ouviu e pediu tiro mais forte e armar de verdade · feito
**Dele:** "o som tá top", "talvez melhorar o som do tiro", "o barulho do coque tá baixo, é tipo um clique, e se puxa o ferrolho mais pra trás pra munição entrar no cano".
**Tiro:** estalo da pistola, soco grave da calibre 12, ferrolho e eco de rua em estéreo. Todos os sons saíam 25 ms atrasados, por um silêncio do mp3; consertado.
**Armar:** vazia, o ferrolho para em 26 mm e é puxado até 36,6 (eram 2,6 mm de puxada, agora 10,6). Com bala, a conferida abre 14 mm (eram 8): **palavra do Victor vale sobre a tabela B.** Saiu o jeito de soltar só pelo retém, porque não puxava nada. Três sons gravados: corre, bate no fundo, tranca. Atravessar: zero de novo.
**Designer:** os cinco pontos dele no `app.js` estão aplicados e as peles dele estão na página. Falta passar o cromo e a fita pelo `pinta.py` novo.

### 30/12, 15h45 · V9: a ordem do tiro, pedida pelo Victor · feito
**Dele:** "tá faltando entender como funciona a pólvora, de onde sai faísca e de onde sai fumaça".
**Na página, em ordem:** gatilho e clique; 10 ms depois o clarão nasce na boca do cano, com fagulhas; o ferrolho abre e a câmara dá uma brasa rápida; a cápsula sai fumegando; sobra fumaça na janela e um fio que sobe do cano. Melhor de ver em Câmera lenta.
**Só por fora:** nada de peça interna nem corte da arma. Vale para as outras pistolas. Atravessar: zero.
