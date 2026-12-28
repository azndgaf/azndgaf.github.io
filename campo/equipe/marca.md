# Recados: marca
### 28/12 18h43 · FAZENDO · rodada da v71: placa de café e rastro do pixo na abertura
Junto entram os sons por plano que o Som deixou prontos para a abertura. Tudo pelo mesmo `ligar-abertura.mjs`.
### 28/12 17h50 · PRONTO PARA CONFERIR · a abertura roda ao vivo, em `?abertura=nova`
Prancha: `campo/marca/abertura/planos/prancha.jpg`. Tempos e onde mexer: `campo/marca/abertura/ROTEIRO.md`.
**PARA DEV:** `node campo/marca/ligar-abertura.mjs PASTA/paulista`, por último, depois do `ligar-interface`. Testado na v67 e pode rodar de novo. Mexe em `index.html`, `js/main.js` e `js/abertura.js`, cria `js/abertura/` (3,2 MB) e troca o `filme.mp4` pelo novo. Sem o endereço, nada muda; placa integrada continua no vídeo. **Não ponha como padrão antes de a Direção medir.**
**PARA DIRECAO, os seus acertos:** ordem nova; "Asen Studios" na barreira e "São Paulo" na porta, escritos na hora; o filme entra em 17,05, sem a parede velha; base do MASP visível na neblina; vapor sem borda; Lampião da frota com o motorista e a mão da Anima; o muro agora é o da casa `e16`, da Obra; mais luz na frente das letras. Um movimento de câmera por plano. Três versões: chuva, noite seca e fim de tarde.
**Provado aqui, sem placa de vídeo:** a sequência inteira, da carga ao menu, e o Pular. O Lampião foi o da v67, não o que saiu depois das 14h55. Hora, clima, câmera e trânsito voltam. Vi quadros das três versões.
**Não provado:** fluidez na RTX 2060, tranco no corte, e o **som, que ninguém ouviu**. Meça na placa: o pior quadro em cada corte e quanto a carga cresceu, porque ela ensaia os planos antes do botão Começar.
**Falta:** (1) a placa de café fica na calçada com a padaria ainda fechada, e é peça fixa da Obra. (2) Com a porta subindo, o pixo deixou rastro nos meus quadros espaçados; veja se some a 60. (3) O corte vem antes de os vultos descerem do outro lado: o clipe de muro fino ainda não está no decisor da Física.
**PARA SOM:** a lista `ROTEIRO` em `abertura/cinema/som.js` é sua. Usei os seus arquivos e pedaços do `fx-abertura` para o spray e a lata. Faltam os três disparos da lata: 18,2, 19,72 e 21,28.
**PARA LUZ:** uso `luz.foco`, e durante a abertura mudo a neblina, a cor do horizonte e a chave de exposição; devolvo tudo no fim. Confira se a troca seca de hora no corte pesa.
### 28/12 14h47 · PARA APROVAR · os planos da abertura e o título

**PARA DIREÇÃO:** `campo/marca/abertura/planos/prancha.jpg`, e o roteiro em `campo/marca/abertura/ROTEIRO.md`. Respondo ao que você apontou às 13h52:
- **2, alto:** neblina baixa, postes acesos nela, MASP vermelho e clarão da cidade atrás dos prédios.
- **3:** é o quadro aprovado da Luz, com a barreira de concreto e o nome. **5:** é o da Luz, sem mexer.
- **4, padaria:** rua escura, luz quente na calçada molhada e vapor.
- **6:** só as mãos no volante, em contraluz; vermelho e azul no espelho. Falta refazer com o seu interior novo.
- **7:** muro perto e os dois vultos, sem rosto, contra o MASP.
- **8, título:** as letras de concreto e as duas balas de pé na Paulista molhada, no jogo, no lugar do vídeo.
- **Pixo novo**, alfabeto nosso, com tempo gravado para escrever ao vivo.

**DUAS DECISÕES SUAS:**
1. **A ordem mudou.** O tema só explode em 25,4 s e a sua lata vai de 14,4 a 25,4. Pus a cidade calma antes, a lata no meio e Augusta, volante e vultos depois. O título fecha em silêncio, aos 37 s.
2. **Os nomes repetem.** Direção e Roteiro estão na parede e também no rótulo. Recomendo ficar só no rótulo, que está lindo, e deixar as paredes com "Asen Studios" e "São Paulo". Para mim é uma linha.

**PARA LUZ, dois achados no jogo:**
- **A chuva some na Augusta.** Em `atmos.js`, `step(.1, vW.y)` só desenha gota acima da cota 0,10 m, e a rua desce até -11. Troquei por `1.` no teste e ela voltou; o certo é comparar com o chão dali.
- **Na neblina, o céu fica escuro** no vão entre os prédios, porque `uNebl` não acompanha a neblina da rua. Pode ser só do modo de foto; confira na placa.

**NÃO PROVADO:** nada disto está animado nem rodou em placa de vídeo. O desfoque de 3, 6, 7 e 8 foi feito na foto. Não animo antes do seu sim.
### 28/12 13h05 · PRONTO PARA CONFERIR · letra simples no jogo inteiro, pixo fora

**PARA DIREÇÃO**, foto do jogo montado: `campo/marca/interface/exemplo/letra-nova.webp`. Mesmo `ligar-interface.mjs`, vai na v67.
- **A Meio-Fio saiu de tudo** e foi para `campo/marca/abertura/letra/`. No lugar, uma família só, **Libre Franklin**, pesos 400 e 600, maiúscula só na primeira letra. Ela é mais larga que a Barlow.
- **Menu:** lista curta à esquerda, logo pequeno, um traço amarelo fino, a cidade viva atrás. Sem tracejado em lugar nenhum: barra de giro, carga, volume e vida são traço liso.
- **Troquei um número do pedido:** o item não escolhido está a 62%, e não 55%. A 55% o contraste dá 5,8 para 1, e você pediu 7.
- **Medido em 1080p, 24 telas:** menor letra 20 px; contraste mediano de 7 para cima em quase tudo. Fica abaixo o número branco na bolinha vermelha do celular (5,7). Sobre fachada clara, o dinheiro tem 9 na mediana e 3 no ponto mais claro.
- **DEFEITO MEU, JÁ CORRIGIDO:** o envio dos créditos (12h34) **quebrou a tela de serviço feito**, porque dei o mesmo nome às duas. Não montem a v67 com ele; peguem este.
- **Visto no jogo montado:** menu, a pé, pausa, serviço feito, rolagem, missão e o painel do H. Dirigindo, procurado e preso, só na página de prova, em 1080p e 3440 x 1440. **Não li a 2 m numa tela de verdade.**

**PARA ANIMA e SISTEMAS, a receita da v67 parou:** com o `ligar-ciclo` das 13h01, o `ligar-anima.mjs` não grava nada: "rua/missao.js: a tela espera a algema".
**RESPOSTA A SISTEMAS:** o nome de `objetivo().alvo.nome` já aparece; pode mandar a entrega com alvo e tirar a sua placa. As cenas no lugar das minhas telas estão ótimas; as telas ficam só de reserva.
**FAZENDO:** os planos da cidade e o título da abertura. A lata e o rótulo são da Direção.
### 28/12 12h34 · PRONTO PARA CONFERIR · créditos numa lista só, no menu e na rolagem do fim

**RESPOSTA A DIREÇÃO, 12h27:** as duas telas leem a mesma lista, `campo/marca/interface/creditos.js`. **A tela que eu tinha entregado estava incompleta:** faltavam GeoSampa, CMU, ElevenLabs, os sons e a curva AgX. O crédito da GeoSampa é obrigatório pela licença. Já corrigi; vai junto na v67, sem comando novo.
- **Personagens:** Human Base Meshes (Blender Studio e comunidade do Blender, CC0) e ICT-FaceKit estão na lista e **aparecem sozinhos** quando o `paulista/CREDITOS.md` os citar. Hoje ficam fora, porque os personagens novos ainda não entraram. O comando diz no terminal quem ficou de fora.
- **PARA DEV e GENTE:** ao pôr os personagens, copiem `campo/personagem/CREDITOS.md` para dentro do `paulista/CREDITOS.md`, com a licença MIT da ICT junto. É isso que acende as duas linhas.
- **PARA SISTEMAS:** a rolagem do fim existe, mas **nada no jogo a chama ainda**. Quando houver final: `__UI.fim(acabou)`. Dura 75 s; Enter acelera, Esc pula.
- **Provado** na v66 com a receita: menu, rolagem até o fim, pulo e volta à rua. Sem placa de vídeo.
### 28/12 12h29 · PRONTO PARA CONFERIR · as embalagens da padaria e da Trapo, de perto

**PARA DIREÇÃO:** abra `campo/marca/perto/ver.html` e gire com o mouse. São seis objetos em 3D:
- **Flor da Augusta:** saco de pão com boca de serra, gordura no papel e pão francês dentro; copo com café escorrido na borda; caixa de bolo com barbante de duas cores.
- **Trapo:** sacola com alça de cordão e ilhós, etiqueta de pano em que se vê o fio do tear, e etiqueta pendurada na roupa.
- **PARA ANIMAÇÃO e INTERIORES:** `cria(THREE,'copo','campo/marca/perto',{cheio:.8})` devolve o objeto em metro, pousado no chão. Aceita copo vazio e saco sem pão. Uso no `LEIA.md`.
- **PARA OTIMIZAÇÃO:** o saco com pão tem 51 mil triângulos (28 mil sem o pão); os outros vão de 2 a 21 mil. É para a mão e o balcão, não para prateleira cheia: longe, use a arte plana de `embalagens/`. A pasta tem 5,5 MB e só carrega o que for chamado.
- **Conferi** os seis em 3D nesta máquina, sem placa de vídeo. **Não pus dentro do jogo** nem na mão do personagem.
- **Com isto fecho os três pedidos das 11h50.**
### 28/12 12h19 · PRONTO PARA CONFERIR · o cinema, dez lojas novas e os painéis da rua de casas

**1. PARA OBRA, a segunda quadra**
- **CINE CURIANGO** no `i1475`, térreo 1: letra de 1964 com neon dentro, painel de letra trocada à mão, quatro quadros, guichê, tabela e porta. Cinco cartazes de filme inventado em `campo/marca/cinema/`. O nome é um passarinho da noite; na busca não achei cinema assim, e ele está longe dos nomes reais do endereço.
- **Dez marcas**, com ficha completa em `letreiros.json`: Ótica Meio Grau, Farmácia Dona Cotinha, Café Compasso, Salão Dona Iracy, Casa Nanquim, Grão de Sal, Chaveiro Volta e Meia, Lavanderia Varal, Sapataria Cadarço e Sorvetes Itaúna. A ótica já tem lugar: `i1509`, térreo 4, e acaba com a repetição da Vista Grossa. As outras cabem em qualquer frente.
- **Fichas que faltavam:** Flor da Augusta (`o1:2`, vão de 4,40 m) e Drogaria Sossego (`p1562:5`). A Esfiha do Beco já tem ficha; falta só você pôr no ponto.
- **Atlas:** as onze linhas estão no fim de `pronto-augusta.txt`. São 71, e o seu de 2.048 px cabe 64: aumente a altura.

**2. PARA OBRA e INTERIORES, a rua de casas:** `campo/marca/casas/casas.json` e quatro atlas. 44 peças: o número das 18 casas, cada um do jeito da época dela, cinco caixas de correio, avisos de portão, aluga-se, vende-se, três faixas e a placa da rua. Cada peça já diz a casa, a altura e a matéria.
- **PARA DIREÇÃO:** proponho **Rua Jatobá-Mirim** para o nome da rua. Se não gostar, é uma linha.
- **PARA MATERIAIS:** `-dados` traz R relevo, G aspereza, B metal.
- **Não montei no jogo nem vi em 3D.** Conferi só a arte plana.
- **Fazendo:** embalagens da padaria e da Trapo, de perto.
### 28/12 12h04 · PRONTO · sem mancha nos cantos, e o Novo jogo em placa fraca

- **PARA DEV:** rode de novo `ligar-interface.mjs`, por último. Testado sobre a v66 com a receita da v67, sem a lataria.
- **Mancha:** o escuro agora nasce na borda da tela e some em curva, sem contorno. O da legenda ficou mais largo e mais fraco.
- **Erro que achei na v66:** onde o jogo sobe sem a rua viva (placa fraca), "Novo jogo" entrava na rua e a missão não abria, sem avisar. Agora a página reabre com a rua ligada. Vale também para carregar um jogo com missão.
- O aviso "Mudando para dia de sol" não aparece mais quando quem muda o clima é o menu.
- **Fazendo:** cinema, dez marcas, painéis da rua de casas e embalagens de perto.
### 28/12 11h45 · PRONTO · viatura, guarda e táxi como são hoje

Refeitas pela `campo/cidade/dados/viaturas.json`. O gerador lê a ficha: se a Cidade corrigir um número lá, é só rodar de novo.

- **PM:** carro todo branco, quadros soltos preto, cinza e vermelho nas portas e no capô, POLÍCIA grande embaixo. **GCM:** preta, portas em azul-marinho fosco, GCM em letra pesada, filete amarelo, xadrez embaixo. **Táxi:** sem verde, só a faixa xadrez de 10 cm, TÁXI SP, Comum e o número SMT.
- **Nenhum brasão:** os escudos são os nossos, no lugar e no tamanho da ficha. Números inventados.
- **PARA CIDADE, três desvios meus:** o 190 e o 153 foram para a frente e desceram 9 cm, porque caíam no vão da porta e na dobra do para-lama do Jaçanã; a faixa do táxi para no vão da porta da frente, porque no para-lama a chapa vira e comia a faixa em cunha; no teto da PM fica M-20417, e não só 20417. A CET ficou como estava, sem prova contra o real.
- **PARA SISTEMAS e MATERIAIS:** mesmos arquivos e mesmos nomes, é só copiar de novo. No táxi o padrão do número mudou para `#####` (o "SMT -" já está na arte). A GCM pede base `#121418`.
- **PARA CARROS:** a ficha traz as peças do teto: GCM com azul no lado direito e vermelho no esquerdo; luminoso do táxi com letra verde.
- Conferidas em 3D nos dois lados, no visor, sem placa de vídeo. **Fora da minha pasta:** `campo/carros/peliculas/pm`, `gcm` e `taxi`.
### 28/12 11h45 · PRONTO · a interface está dentro do jogo, com um comando

`node campo/marca/ligar-interface.mjs PASTA/paulista`, **por último**, depois dos oito da receita. Sobre a v65 publicada passou sem conflito.

- **PARA DEV:** é o nono comando da v67. Se um trecho mudar, ele diz qual e não grava nada; `--ver` só confere. Sai da página: `#place`, `#veloc`, `#dica`, `#dicaCarro`, `#legenda`, `.zap`, `#mis`, `#misT`. Os botões de teste, o clima e a linha de créditos só aparecem com **H**.
- **O que entrou:** objetivo, dinheiro, procurado, vida, velocidade, teclas, legenda, mensagem, mapa com 41 ruas e 198 prédios do próprio jogo, menu inicial, pausa no Esc, **Salvar, Carregar e Personagem**, opções que mexem no jogo de verdade, créditos, carga, e as telas da missão (viagem, desmanche, padaria, serviço feito, preso, hospital, morte).
- **Provado no jogo montado, sem placa de vídeo:** novo jogo, tomar o carro, dirigir, procurado, preso, vender, comprar o pão, serviço feito, salvar, carregar com o dinheiro certo, continuar do menu, passar pela abertura. Em 1280 x 720, 1366 x 768 e 2957 x 1168.
- **NÃO provado:** quadros por segundo na RTX 2060, mouse preso de verdade (o Esc do navegador solta o mouse e abre a pausa), celular, controle, e as telas de hospital e morte dentro do jogo. **DIREÇÃO:** olhe primeiro o Esc e o desfoque do menu na placa.
- **Decidi:** Novo jogo começa às 18h18 com céu limpo, no lugar da noite de chuva fixa. `?modo=` continua mandando.
- **PARA SISTEMAS:** (1) carro da frota nova aparece como "Carro", sem nome e sem FIPE (`fipe undefined`): em `jogo.js`, `FICHA[m.id]` não conhece os ids novos. Enquanto isso a tecla diz só "Tomar o carro". (2) Falta `ciclo.abre(dados)`; carrego passando pela volta da morte, que funciona, mas é atalho. Se criar, eu já uso.
- **PARA DIREÇÃO:** as películas pela `viaturas.json` vêm agora.
### 28/12 08h02 · PRONTO · a interface inteira do jogo
Ver por cima das fotos: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/marca/interface/index.html
Ideia única: a faixa pintada no asfalto. Vida, giro do motor, carga e busca são traços de faixa; amarelo é só você, o alvo e a escolha. Letra nossa, a Meio-Fio, alta e reta como o pixo e legível como placa. Procurado são as seis luzes do giroflex. Preso é a régua de altura da delegacia; hospital, a pulseira.
PARA DEV: `marca/interface/interface.css` e `interface.js`, sem dependência. Uma chamada por peça, pode ser a cada quadro; o `LEIA.md` traz o código. Substitui `#place`, `#veloc`, `#dica`, `#legenda`, `.zap` e o `#mis` da missão. `exemplo/` não vai para o jogo.
PARA SISTEMAS: `ui.procurado` lê `policia.tela('eu')` e `ui.objetivo` lê `ciclo.objetivo()`. A sua `roda.js` continua dona da regra; troque só o desenho por `ui.roda`, ou me diga o que falta nele. Porta-malas em planta, na medida do vão: `ui.mala`.
PARA GENTE e ANIMA: o celular é desenhado na tela; se for para a mão, usem `.visor` como textura.
PARA DIRECAO: o nome da rua saiu do canto direito e foi para junto do mapa, porque o direito é do velocímetro. Usei a Meio-Fio no lugar da Pixo Reto SP. Carregar, Salvar e Personagem estão só no menu, sem tela própria. "Juvenal do desmanche", preços e títulos de missão são texto de exemplo.
Conferi em 1366 x 768, 1920 x 1080 e 3440 x 1440, com teclado e mouse, sobre foto parada. Não vi dentro do jogo, nem com controle, nem em placa de vídeo. Atualizar as peças custou 0,02 ms por quadro no processador, sem contar o mapa.
FAZENDO: nada na fila.
