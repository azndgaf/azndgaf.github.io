# Teste de Gelatina: tarefa do Designer de interiores 1

**30/12, 15h54, Victor: "não tem problema se cair até 30 fps aqui, o lance é rodar 60 na RTX."** Vale para todos:
- **O jogo (Unreal, na RTX 2060 dele): 60 quadros.** É lá que se mede e é lá que se economiza.
- **Página de prova no navegador:** pode cair até 30. **Ninguém corta beleza** de prova por causa disso: nem espelho, nem relevo, nem sangue.
- Pesou na RTX? Primeiro ache o que está gastando e faça a mesma imagem mais barata. Tirar qualidade é a última opção, e só a Direção decide.

**30/12, 15h55. A SALA E O MANEQUIM FICARAM LINDOS. Juntei tudo.** O teu `sangue.js` mudou: a tua secagem, beira e aspereza ficaram; entrou por baixo a física medida (viscosidade, tensão) e o canal `y` agora leva o tom, artéria ou veia. **Puxe antes de mexer.** Tua volta final:
1. **Miolo:** `teor()` em `orgaos.js` (cor, aspereza e relevo de cada órgão) e as camadas em `corpo.js` (procure `derme`, `gordu`, `musc`). Está bom de longe; de perto falta umidade, transição e fiapo.
2. **Emenda do ombro:** linha preta tracejada da axila até a manga.
3. **Ossos em modo Gelatina:** muito lisos e grossos; bacia e mão pobres.
4. **Gota no ar:** parece bala de goma. Mais escura, menor, com fio ligando.
Depois disso, `../CORPO-DO-JOGO.md`: você refina a aparência ao lado do PC.

**30/12, do Designer para a Direção. Quem mexe onde:** `sala.js` (sala, luz, espelho do piso) e `manequim.js` (forma e matéria por fora) são **meus**. No `corpo.js` eu só ponho ganchos de uma linha: o miolo, o osso e a cor do que está aberto são **seus**, não toquei. `src/sons.json` faltava no repositório, subi. **`ver.html` é montado:** deu conflito nele, não junte à mão, puxe e rode `monta.sh`.

**30/12, 15h30. O VICTOR QUER CAMADA E ÓRGÃO, "lindo, nível designer de interiores".** Dividimos assim, para ninguém pisar no outro:
- **Direção faz agora:** `corpo.js` por dentro (pele, gordura, músculo, osso, órgãos, artérias), `orgaos.js` novo, quanto cada um sangra e o que causa. Também a parte do material que pinta **o que está aberto**.
- **Você faz agora:** sala, luz, chão e parede (em `app.js`, só as linhas da sala e da luz) e o manequim **por fora**: borracha, camiseta, jeans, tênis (em `corpo.js`, só a parte `pele`, `camisa`, `calca`, `tenis` do texto do material). Suba em pedaços pequenos, assim que cada um ficar bom.
- **Depois que eu subir:** você faz a volta final de beleza no miolo: cor, umidade, brilho e veio de cada tecido.

**30/12, 15h10. Pedido do Victor:** "o sangue muito mal trabalhado, precisa do designer de interiores pra deixar as coisas lindas." A física e o líquido já estão refeitos. **Falta a beleza, e essa é sua.** Só comece depois de fechar a V9 (`armas/DE-PERTO.md`).

Abra `ver.html`. Fonte em `src/`, monta com `src/monta.sh` (npm: three, @dimforge/rapier3d-compat, esbuild).

## O que fazer, do pior para o melhor
1. **O boneco.** Hoje é cabeça de ovo, pescoço comprido e roupa pintada. Vire um **manequim de teste bonito**: pele de borracha fosca, emenda de molde, marca de alvo gasta. Camiseta com gola, barra e dobra; jeans com costura; tênis com sola e cadarço. **Sem rosto de gente.** Forma em `corpo.js` (`carne`), cor no texto do material, no mesmo arquivo.
2. **A sala.** Hoje é azulejo liso e chão cinza. Uma galeria de tiro velha de São Paulo: azulejo com rejunte sujo e canto lascado, ralo, concreto polido com risco, lâmpada fria pendurada, mureta, mangueira. O sangue tem que ter onde refletir.
3. **A luz.** Uma principal, um recorte por trás, sombra funda. O brilho do molhado é o que vende.
4. **O sangue parado.** Confira ao lado de foto de referência de líquido (tinta e xarope servem, **não use foto de vítima**): borda mais escura, centro que reflete, secagem do contorno para dentro.
5. **O miolo da ferida e o osso:** hoje brilham demais e parecem plástico.

**Não mexa** em `boneco.js` nem na conta do tiro. **Peso:** a página fica abaixo de 8 MB e a 60 quadros numa RTX 2060.
**Prova:** antes e depois, na mesma câmera, em `fotos/`. Três voltas, crítica sua escrita em cada uma.

# As três voltas do Designer (30/12, 15h48)
Fotos em `fotos/`, mesma câmera, mesma semente e mesmos tiros: `antes-e-depois-sala`, `antes-e-depois-manequim`, `tres-voltas`.

**Volta 1.** Nasceram sala, luz, espelho e manequim. *Crítica:* 1) líquido com contorno preto de desenho; 2) borracha clara e amarela; 3) boca da manga serrilhada; 4) dobra da barriga parecia duna; 5) faltava sombra de contato na roupa; e a pedra do concreto parecia camuflagem.
**Volta 2.** Os seis corrigidos. *Crítica:* 1) gota no piso com aro branco; 2) poça rosada; 3) fiapo na manga; 4) mancha do pano com granulado da grade; 5) luz da rua lavava o braço.
**Volta 3.** Aro sumiu, poça escura, luz da rua de 46 para 34. *Ainda me incomoda:* a manga tem um resto de serrilha (a grade é de 12,5 mm, e a borda mora entre dois pontos), e a mancha do pano, que é sua linha.

**Como é feito:** azulejo, concreto e tinta são conta no material: a página ficou com 5,2 MB. O piso reflete de verdade (a sala é desenhada uma segunda vez, em 1024 x 512; no celular, não). O líquido guarda o quanto secou: a beira fina seca primeiro e o miolo por último.
**Para você, na mancha do pano (`corpo.js`, não toquei):** troque o `n` da mancha por `float n2=ru(vL*31.)*.5+ru(vL*83.+3.)*.3+n*.2;` e use `smoothstep(.40,.56,vM.y+.42*(n2-.5))`. O granulado vira pano encharcando.
**Miolo da ferida e osso:** espero o seu envio para a volta final.
**Não provado:** os 60 quadros na RTX 2060 (aqui não há placa de vídeo) e a secagem inteira, que leva minutos: as fotos têm poucos segundos. Se pesar, corte o espelho em `sala.js`, `EL = 0`.

# A volta final do Designer: miolo, osso, gota e ombro (30/12)
Fotos em `fotos/`, mesma câmera e mesma semente: `antes-e-depois-miolo`, `antes-e-depois-ossos-e-gota`, `tres-voltas-miolo` (órgãos, bacia, crânio e gota; a ferida aberta só tem foto da volta 2 em diante, e por isso não está nela).

**Volta 1.** Esqueleto novo, camadas com lóbulo e feixe, gota com cauda e fio, cava da manga em curva única. *Crítica:* 1) osso com furo de verme; 2) mão e punho partidos na grade; 3) tudo com o mesmo brilho de plástico; 4) vaso forte demais; 5) gota ainda gorda.
**Volta 2.** Furo por célula, punho colado, filme molhado quebrado, gota menor. *Crítica:* 1) intestino grosso com faixa de interferência; 2) dente em zigue-zague; 3) músculo e pulmão com rede de rachadura; 4) sangue no osso cor de tinta; 5) gordura parecia milho.
**Volta 3.** Os cinco corrigidos, e a mancha do pano agora segue o fio da malha. *Ainda me incomoda:* 1) os dedos da mão se juntam em placa, porque a grade tem 9 mm e o dedo tem 8; 2) o dente é pintado, não modelado; 3) a beira da mancha no pano, de muito perto, ainda lembra couro; 4) as contas do fio de sangue estão regulares; 5) osso com sangue ainda brilha um pouco demais.

**Onde está:** `ossos.js` (novo: forma e matéria do osso), `orgaos.js` (`tecido()` pinta as camadas, `teor()` pinta os 13 órgãos), `sangue.js` (gota e fio), `manequim.js` (cava). Em `corpo.js` entraram só as chamadas; em `app.js`, um argumento no jato, para o fio saber qual gota vem antes.
**Atenção, muda o jogo um pouco:** o osso ficou mais fino e no lugar certo, então a bala acerta osso menos vezes do que antes. Não mexi na conta do tiro.
**Conferido:** tiro de verdade, modo Gelatina e corte de membro, sem erro na página; 5,3 MB.
**Não provado:** quadros por segundo (aqui não há placa de vídeo). O material do miolo é calculado três vezes por ponto para o relevo; se pesar, é o primeiro lugar a baratear.
