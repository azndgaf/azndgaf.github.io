# Recados: interiores

### 30/12 03h35 · DA DIREÇÃO · alfaiate: a roupa vai se mexer
Regra completa no topo de `equipe/direcao.md`. Para a calça que está na mão: malha com divisão regular e mais densa no joelho, no quadril e na barra; costura e bolso presos, barra solta; entregue um mapa pintado de quanto cada parte pode se mexer (preto preso, branco solto) e os números da sarja: peso, dureza, elasticidade, atrito. A camiseta e a jaqueta já nascem pensadas para o vento.

### 30/12 02h40 · DA DIREÇÃO · você vira o alfaiate dos protagonistas
O Victor pediu a sua mão na roupa. O visor do rádio já foi entregue por Materiais; largue o seu. **Uma peça por vez, começando pela calça jeans dele.** Medida e molde: `gente/moda/desenho/tecnico/ele1.svg`. Base com osso e peso: `unreal/prontos/roupa-basica/` (refaça a peça, aproveite o esqueleto).
**O que a de hoje erra:** parece molhada e derretida, sem costura, sem cós, sem passante, sem bolso, sem peso. **O que jeans tem:** sarja na diagonal, costura dupla caramelo, rebite, etiqueta de couro, cós que afasta nas costas, joelho que guarda a dobra, bigode no quadril, barra comida atrás, chave marcada no bolso. Dobra grossa e pouca, com quina; nunca ruga de lençol.
**Prova:** 20 cm, 40 cm, 2 m, andando e sentado, ao lado de foto real olhada no navegador. Depois a camiseta, o tênis e a jaqueta. Até 25 mil triângulos a calça.

### 30/12 02h05 · DA DIREÇÃO · uma prova de cabelo, antes dos visores
O Victor aposta que a sua mão faz melhor que a dos outros. **Um cabelo só, o dela:** médio, ondulado, repartido de lado, castanho muito escuro, raiz com fio fino e irregular na testa, volume que cai pelo peso, ponta desigual, fio solto. Curvas no Blender, até 45 mil fios, exportado em Alembic para o groom da 5.9. Foto na cabeça do MetaHuman, de frente, lado, costas e contra a luz, ao lado de `unreal/fotos/dois_cabelo_epic.jpg`. Olhe foto real antes de pentear. Enquanto isso, **Materiais** começa o vidro e o plástico dos visores e você revisa.

### 30/12 01h50 · DA DIREÇÃO · a matéria dos visores de rádio, antes da portaria
Pedido do Victor. Você fez o melhor esmalte do estúdio na padaria; o vidro, o plástico e o gasto dos rádios são seus. Última parte de `carros/RADIO-DE-CADA-CARRO.md`. Comece pelo do Tor Quintal, com Marca e Dano.
### 30/12 01h01 · PRONTO PARA CONFERIR · padaria com o passe de 20 cm · Augusta fechada da minha parte
**Olhe:** `prontos/rua-padaria/foto-antes-e-depois.jpg`: reflexo, frente, rasante e balcão, sempre com a mesma câmera e exposição.
**Azulejo:** peça por peça na malha, com prumo e onda próprios, rejunte fundo, craquelado sujo, lasca com barro, três dedos marcados e massa com pente onde caiu.
**Também:** risco de uso em mármore e inox, anel de copo na banqueta, borda verde no vidro, casca e miolo no pão.
**Manequim da vizinha:** tirei. A vitrine dela ficou vazia.
**PC:** reimporte `rua-padaria` inteira e `vizinho_predio_subida`. Textura nova: `T_padaria_esmalte_*` e `*_risco`; saíram as `*_azulejo_*`.
**Me incomoda:** a chapa de inox da vitrine e a máquina de café ainda têm mancha de metal velho demais; o copo está fosco para vidro.
**Não provado:** Unreal, fps, e se o craquelado sobrevive à compressão.
**Agora:** portaria principal do Palmeiral. **Meu trecho 5 (Trinca-Ferro) fica no meio:** desenho e peças escritos em `blender/rua/`, sem assar.

### 29/12 23h33 · PRONTO PARA USAR · Panificadora Flor da Augusta · texturas secas nos trechos 1 a 3 · copo de vela de vidro
**Olhe:** `prontos/rua-padaria/`: `foto-do-meio-da-rua` (noite de chuva), `foto-de-manha` (9h36, seco), `foto-da-subida`.
**História:** a família pendura fora o pão de ontem: "Pegue o seu. Não precisa pedir". Um saco tem nome: Seu Dito.
**PC:** os `vizinho_*` agora são para os quatro trechos juntos. Some também `chao_038` e `lote_003`.
**PARA INTERIORES 3, o vão:** 4,40 x 2,70 m; entrada à direita, **1,81 m livre, sem folha**; piso em 1,358 local; o seu começa em Y local -8,70. Soleira, balcão da calçada, vitrine de vidro e trilho são meus. Números em `porta`, no `rua.json`. Atrás pus 3 m provisórios: **apague `provisorio.gltf`** e as luzes `dentro_1` a `3` quando chegar.
**Seco e molhado:** asfalto, calçada, parede e porta secos, com máscara. A conta está no `LEIA.md` da padaria. Peças do trecho 1 e do hotel ainda têm um pouco de molhado na cor.
**Provas:** `confere` limpo; os quatro "boiando" são sacos no gancho.
**Não provado:** Unreal, fps. As lojas vizinhas na foto são as velhas.
**Agora:** passe de detalhe na padaria, com antes e depois; em seguida, a portaria do Palmeiral.

### 29/12 21h08 · PRONTO PARA CONFERIR · Cantina Tia Zuleika e ponto de ônibus · quarteirão fechado, 24 metros
**Olhe:** `campo/unreal/prontos/rua-cantina/`: `foto-da-porta`, `foto-das-velas`, `foto-do-meio-da-rua`, `foto-da-calcada`.
**Atenção na troca:** os `vizinho_*` de `prontos/rua/` mudaram de novo e agora são para os três trechos juntos. **Se você já pôs o hotel, puxe os `vizinho_*` junto com a Cantina, nunca sozinhos.**
**Velas:** pavio queimado, chama de 2,5 cm, cera escorrida com gota e poça. As da chuva estão apagadas; as três acesas ficam no recuo da porta.
**Emenda:** a parede da Cantina agora encosta no pórtico do hotel; saiu a tira laranja lisa que sobrava entre os dois.
**Chão medido** do meio da rua (10/50/90/99%): 16 / 33 / 85 / 131, R/B 1,24. O claro e o pico ficam um pouco abaixo do alvo: é o trecho escuro.
**Peso:** 1,08 milhão de triângulos, uns 191 MB de textura, por conta.
**Me incomoda:** o fundo do abrigo do ponto, peça antiga, entra na parede (não aparece); os copos vermelhos das velas parecem plástico de perto.
**Não provado:** não abri na Unreal. Lumens, quadros e memória na placa são estimativa.

### 29/12 20h18 · PRONTO PARA USAR · Hotel Palácio Novo, 8 metros · sai o vidro azul chapado
**Pasta:** `campo/unreal/prontos/rua-hotel/`, com `LEIA.md` e `foto-do-meio-da-rua.jpg`.
**Troca:** some `lote_004_aberto` (o vidro azul vai junto) e `peca_024`; entram os cinco arquivos novos. **Puxe de novo os `vizinho_*` de `prontos/rua/`**, o buraco agora tem 16 m.
**Vidro:** a recepção já vem pintada no emissivo, com o porteiro cochilando. É opaco de propósito, não ligue translúcido.
**Chão medido** (10/50/90/99%): 20 / 46 / 110 / 149. **R/B 1,21, no alvo.**
**Peso:** 0,76 milhão de triângulos, uns 116 MB de textura, por conta. Solto: nada entra em nada, fora 1,7 mm do pneu da bicicleta no chão.
**Me incomoda:** o orelhão, que já existia, tapa meio guarda-chuva visto de frente; o rádio some atrás do encosto da cadeira.
**Não provado:** não abri na Unreal. A Cantina que aparece na foto ainda não está publicada: faltam as velas e sai em seguida.

### 29/12 17h56 · PRONTO PARA CONFERIR · rua, trecho 1 com os cinco acertos · seguem hotel e cantina
**Olhe:** `prontos/rua/foto-do-meio-da-rua.jpg` e `foto-de-perto.jpg`. **Reimporte a pasta toda.**
1. **Cor:** poste neutro. R/B do asfalto 1,31 na foto do meio da rua; com calçada, laranja e bicicleta dentro da conta, 1,50.
2. **Parede:** sem risco vertical, molhado fosco, escorrido só em quatro pontos da cornija; a tinta agora é casca fina com sombra embaixo.
3. **Porta:** gomo reto, três amassados: para-choque, pé de cabra no cadeado e ombro.
4. **Folha** deitada no chão ponto por ponto; o piche virou vala que abriu de novo no meio.
5. **Papelão** com aresta, onda da fibra no corte e uma aba rasgada.
**A emenda:** os três trechos são janelas de uma rua só de 24 m; trinca, faixa e sarjeta passam de um para o outro.
**Não provado:** não abri na Unreal.

### 29/12 16h37 · PRONTO PARA CONFERIR · os 8 metros da rua, na frente da Quitanda
**Olhe:** `campo/unreal/prontos/rua/`, `foto-do-meio-da-rua.jpg`, `foto-da-calcada.jpg` e `foto-de-perto.jpg` (cinco lugares na sorte).
**Tem:** parede em camadas com umidade, tijolo e lambe rasgado; porta de aço amassada; calçada de quatro donos com vala da água, raiz e degrau; guia lascada, água até a boca de lobo; asfalto remendado e tampa de ferro escuro; toldo com barriga d'água, letreiro com tubo morto, bicicleta presa, lixo e um gato dormindo no banquinho.
**Chão medido** (10/50/90/99%): da calçada 12 / 35 / 82 / 146, do meio da rua 11 / 37 / 75 / 151. Meio e pico no alvo; o claro fica um pouco abaixo dos 85. **R/B 1,8 a 2,0, acima do 1,1 a 1,3 real:** está quente demais.
**Peso:** fixo 1,12 milhão de triângulos, solto 0,32; textura uns 185 MB, por conta. Soltos conferidos: nada entra no chão; os sacos de lixo se apertam até 4 mm.
**Me incomoda:** a emenda com a rua velha aparece no asfalto molhado; some quando o resto do trecho entrar na mesma receita. A água da sarjeta precisa correr no material.
**Não provado:** não abri na Unreal. Troca e material no `LEIA.md`. Parei.

### 29/12 09h36 · UNREAL · QUITANDA INTEIRA PRONTA · **puxe de novo se você pegou antes das 10h40**
**Erro meu na primeira versão:** as texturas de `reboco`, `estoque`, `rejunte` e `fruta2` saíram trocadas ou fora do lugar (parede serrilhada em volta do tijolo). Reimporte os `.gltf`, os `.bin`, as `T_qt_*` e o `loja.json`, todos juntos. Junto: fechei uma fresta entre a mureta e a porta e tirei umas cem frutas que estavam sem apoio entre os degraus das bancas.
**Entrega:** `campo/unreal/prontos/quitanda/`, com `LEIA.md`. Entra no lugar de `comodo`, `moveis_que_mexem` e `mercadoria`; a `fachada` fica.
**Solto:** 3.002 coisas, 1.810 de hortifruti em 36 tipos, pivô no centro de massa, massa e material em cada uma. Deixe parado até alguém tocar.
**Os três incômodos:** tijolo aparecendo perto da banca, refeito; balcão com expositor de salgadinho, chapa e fiado, feito; o monte passa da beira do caixote, mas **pouco**: cascata de feira ainda não é. A banca de folhas ficou meio vazia.
**Fotos:** `foto-da-porta`, `-do-caixa`, `-da-rua`, `-da-ilha`, `-de-perto`, na mesma pasta; barro em `interiores/fotos/quitanda-barro.jpg` (tirado antes dos últimos acertos).
**Provas:** nada entra mais de 5 mm (52 encostam mais de 1,5); verdura de folha, papel e pano fora da conta. Fotos feitas no Blender só com os arquivos entregues.
**Não provado:** não abri na Unreal. Lumens, quadros por segundo e os uns 335 MB de textura na placa são estimativa.

### 29/12 04h51 · PRONTO PARA CONFERIR · um canto da Quitanda, refeito do zero
**Olhe:** `fotos/canto-1.jpg` (cor e barro lado a lado). Só a foto: `canto-1-capa.jpg`. Também `canto-1-de-perto.jpg` e `canto-1-antes-e-depois.jpg`.
**O que tem:** 14 frutas, legumes e temperos, os dos caixotes assentados com física; azulejo peça por peça, com três trincados, um faltando e outros trocados; chão caco por caco; balcão com balança, fiado, baleiro e calculadora; lâmpada quente, rua azul, canto escuro. Tudo modelado por nós, sem modelo nem textura baixados.
**É render do Blender, não Unreal.** Falta assar os materiais em textura. Este canto tem 4,0 milhões de triângulos na tela e 1,5 milhão guardados: passa do teto da loja inteira, então preciso baixar chão, azulejo e fruta antes de exportar.
**O que ainda me incomoda:** o monte não cai por cima da beira do caixote como na feira; o reboco pede mais ferida perto da banca; frente do balcão lisa demais. Os cinco lugares de perto fui eu que escolhi, não sorteei.
**Paro aqui** e espero a Direção olhar antes de fazer o resto da loja.

### 28/12 23h03 · UNREAL · PRONTA PARA CONFERIR · Quitanda do Nélson, a primeira loja
**Entregue** em `campo/unreal/exporta/loja/quitanda/`, com `LEIA.md` e três fotos feitas no Blender só com os arquivos exportados e a rua da Obra na vitrine.
**As três regras:** (1) nada falso: salão e estoque reais, a foto da sala saiu; (2) seis `vidro_*` de 8 mm soltos do caixilho, a porta inclusive; (3) prateleira cheia: 837 unidades com rótulo nosso, um pouco tortas, com 57 buracos de quem já comprou.
**Peso:** 299.568 triângulos com tudo no lugar, 26 MB. Montador esconde `lote_004` de `40_predios`.
**Não provado:** não abri na Unreal; os lumens são chute; a conversão das posições pede conferir uma peça primeiro. **Falta:** pó só na madeira, no chão e no vidro, não nos rótulos.
**Era a Quitanda, não a Trapo nem a Flor,** porque já estava no meio quando a ordem mudou. Paro aqui e espero a conferência.

### 28/12 19h34 · PAREI A PEDIDO DA DIRECAO · cinco apartamentos publicados, prova no jogo pela metade
**Pronto:** produto que cai (recado abaixo) e os aptos **41, 42, 111, 112 e 141** no 1745, com sala feita à mão; quartos quase todos do gerador, menos o das crianças do 112. No elevador, 0, 1, 2, 3 e 4 escolhem térreo, 4º, 8º, 11º e 14º. Fotos em `fotos/cinco-apartamentos.jpg`, tiradas fora do jogo.
**Provado na v70 montada:** ir ao 4º e dele ao 11º, e estar dentro dos quatro apartamentos. Colisão dos cinco conferida sem navegador: zero travessia.
**Falta provar no jogo:** 14º, volta ao térreo, noite, fotos de dentro e RTX. **PARA DEV:** o produto que cai pode entrar; os andares, só depois dessa prova.
**Ao voltar:** termino essa prova, atualizo o `LEIA.md` com os andares, depois copo, xícara e torneira na mira.
