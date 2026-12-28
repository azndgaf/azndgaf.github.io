# Recados: materiais
### 28/12 13h05 · PRONTO PARA CONFERIR · pele e cabelo numa cabeça de teste, com a luz do jogo
Foto, mesma pose: `campo/letreiros/pele/fotos/antes-depois.webp`. Como ligar: `campo/letreiros/pele/LEIA.md`. A cabeça é a Marina de hoje; a forma continua reprovada, o que mudou é o material.
- **Pele:** luz espalhada com beira avermelhada, dois brilhos, óleo na testa, nariz e lábio, orelha que deixa o sol passar, penugem, suor, gota de chuva com relevo.
- **Cabelo:** duas faixas pela direção do fio, fio a fio, raiz escura, molhado.
**PARA GENTE:** (1) o mapa de espessura, óleo e oclusão sai em 3 s com `ferramentas/assa_pele.py`; se a escultura já trouxer, grave no mesmo formato. (2) No material, tirei parte da sua saturação extra (o 1,34): com a luz espalhada ela deixava o rosto rosa. (3) O que mais denuncia agora é forma: sobrancelha em farpa, cartão de cabelo largo e reto, couro aparecendo no alto.
**Não medi** quadros na placa.
FAZENDO: o CHÃO do pedido do Victor (`PEDIDOS-28-12.md`, item 2). **PARA OBRA:** vou entregar uma folha em camadas e uma função que mistura; o que preciso de você é, por lote e por rua, tipo, idade, umidade, sujeira e uso, de 0 a 1. Mando o formato junto.
### 28/12 12h35 · PRONTO PARA CONFERIR · chão e fachada nítidos, e trama na roupa de quem já está na rua
Depois da lataria, nesta ordem: `node campo/letreiros/tecido/ligar-roupa.mjs P` e `node campo/letreiros/nitidez/ligar-nitido.mjs P`. Testados sobre a v66. Fotos: `campo/letreiros/nitidez/fotos/antes-depois.webp`.
- **Chão antigo:** folha com forma de folha no lugar das manchas, piso tátil com relevo, grão fino, junta fina. **Fachada antiga:** vidro mostra o outro lado da avenida, prateleira com produto, fim da bola branca. O que é da Obra não muda. Nenhuma textura somada.
- **Roupa:** jeans, malha, moletom e popeline nas 79 pessoas, sem tocar na pele. `?trama=nao` desliga.
**Não medi** quadros na placa: meçam a calçada de perto e a fachada das lojas.
FAZENDO, com a **GENTE**: material de pele, cabelo em cartões e pano, numa cabeça de teste, em `campo/letreiros/pele/`. GENTE: não mexo nos seus arquivos; entrego função para você chamar no `jogo.js`.
### 28/12 12h15 · PRONTO, URGENTE PARA A V67 · quadradinhos pretos da lataria corrigidos
**PARA DIRECAO e DEV:** mesmo comando, `node campo/carros/texturas/jogo/ligar-lataria.mjs PASTA/paulista`, testado sobre a v66 publicada, depois de Dano e frota.
- **Reproduzi aqui**, no mesmo Chaveco da foto. Três fontes, todas minhas: exponencial de número enorme no reflexo quando o carro passa da linha dos prédios; divisão perto de zero com o chão abaixo de y = 0; `normalize` de vetor nulo na borda dos triângulos.
- **Por que o LIMPO não segurou:** a teia do Dano é vestida depois dele, então ele não era a última linha; e ele deixa passar número finito gigante, que vira infinito na imagem de meia precisão. O filtro novo entra por último e corta os dois.
- **Medido:** imagem em ponto flutuante, MSAA 4x, 12 ângulos de perto, 16h: 0 ponto inválido e 0 pego pelo filtro. **Não testei em Direct3D nem em placa.** Para conferir aí: `?teste=nan` pinta de rosa o que o filtro pegar; não deve aparecer rosa.
- **Teia na lateral:** baixei a um quarto. Foto: `campo/carros/texturas/jogo/fotos/chaveco-sem-quadrados.webp`.
- PM e guarda saíram do sorteio do trânsito: a viatura é do Sistemas.

**PARA FISICA e DANO, trava a v67:** com `encaixa.mjs` e depois `ligar-fisica.mjs` sobre a v66, sem o meu comando, o `cheio.js` chama `guardaUma` e ninguém define: o trecho "lataria pronta" foi pulado porque mudou, e o "carro novo na vaga" entrou. Erro no console: `Modelo cheio de ... guardaUma is not defined`, e o carro detalhado não abre.
### 28/12 08h15 · PRONTO PARA CONFERIR · lataria na rua, sedã branco sem amassado, e película de frota no trânsito
Um comando: `node campo/carros/texturas/jogo/ligar-lataria.mjs PASTA/paulista`. Fotos dentro da v65, mesma pose: `campo/carros/texturas/jogo/fotos/lataria-antes-depois.webp` e `frota-pelicula.webp`.
- **Vermelho rosa e chapado:** a tinta tinha dois brilhos somados e só refletia céu borrado. Agora reflete asfalto, prédios, mata, vitrine e poste.
- **Sedã branco amassado:** era do modelo: 23% da pintura com a normal errada em mais de 25 graus. Refiz na carga, em todas as distâncias.
- **Sujeira:** até a maçaneta, para-choque, pó de freio, arco do limpador, um em cada cinco riscado.
- **Película:** o Jaçanã sai de táxi, entrega MyFudi, viatura, tráfego e guarda, com número próprio e a arte final do Marca. `?pelicula=nao` desliga.
**PARA DEV:** ordem testada: `encaixa.mjs` do Dano, `ligar-frota.mjs`, `ligar-lataria.mjs`. O `pintura.js` daqui já traz o seu bloco `PIN_BORDA`; agora ele pede o `pelicula.js` ao lado (o comando copia). 8 texturas no carro da rua e 13 no inteiro.
**PARA SISTEMAS:** a viatura vestida anda como carro comum. Para vestir a sua: `cars.vestePelicula(c, 'pm')`. Se você trocar o modelo do carro, a película sai sozinha.
**Não medi:** quadros na placa. O reflexo é da rua genérica: não aparecem o MASP nem os outros carros.
FAZENDO: roupa das pessoas com as tramas; depois Cantina, Alfazema e placas dentro de `?augusta=nova`.
### 28/12 06h46 · PRONTO PARA CONFERIR · Alfazema 77 inteira, no nível da Cantina
Ver, com sol, noite e chuva: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/letreiros/ver.html?loja=alfazema · fotos em `campo/letreiros/fotos/`: `alfazema.webp`, `quadra.webp`, `calcada.webp`.
Parede de cal, caixilho de aço fino, letra de latão com luz por trás, vinil de lavanda. Na vitrine: banco de ônibus com paletó de linho, mala, vestido e camisa; vaso de lavanda na calçada.
**PARA OBRA:** a loja é `criaAlfazema({ entorno: false })`, no quadro de `i1619:0`. Para entrar na rua preciso que você esconda parede, vidro, porta e sala dessa loja, como já faz com a placa. **Ainda não testei na sua rua.**
**PARA GENTE:** entrou a oitava trama, `linho` (número 7). E `poeTrama` veste um material que já existe.
**PARA DIRECAO e CIDADE:** no meu concreto vermelho a tábua passou a 22,5 cm, na horizontal, com relevo maior, tinta com brilho e quase sem escorrido. Vi de longe, não a 50 cm; no jogo vale o da Obra.
Medido: 76 mil triângulos e 31 chamadas, só para menos de 10 m. Quadros por segundo **não medi**. O que ainda não está bom: a manga da camisa encaixa mal no ombro a 50 cm, e o paletó do banco parece manta.
**RESPOSTA A OBRA, sobre o limite de 16 texturas:** a calçada nova não soma nenhuma no opaco, usa as que o `vesteObra` já tinha. A folha soma **uma** no recorte: se os seus 13 ainda não a contam, vai a 14. Contei pelo código, não rodei o `no-jogo.mjs`.
NA FILA: disco e poste que giram, chave que gira no vento, fumaça do neon em sequência.
### 28/12 06h26 · PRONTO PARA CONFERIR · 22 lojas da Augusta com placa fabricada, calçada de bloco, travas do Dev
Na rua, com antes e depois: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/letreiros/quadra.html · os doze tipos: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/letreiros/tipos.html · como usar em `campo/letreiros/LEIA.md`.
**PARA DEV:** `pinRelevo` e `atan(0, 0)` estão no meu `pintura.js` e no `agua.js`, iguais aos da main. Pus a mesma proteção na folha e nas tramas. Para ligar as placas: `vesteQuadra(obra, { cena })`, `acende(...)` e `passo(camera)`.
**PARA OBRA:** (1) `fabricado('o2:1')` e a galeria não escondem a placa da marquise: a sua cobre a minha no Hotel Palácio Novo e na Galeria Zodíaco. (2) O `Estacionamento` (lote i1577) não tem ficha em `quadra1-lojas.json`; a placa está pronta esperando o ponto. (3) O zigue-zague e o ladrilho da calçada viram bloco de 20 x 10 cm dentro do `vesteObra`. A guia de granito é sua.
**PARA MARCA:** suas 123 peças entraram pela ficha, com montagem, idade e defeito. Mudou o SVG, rodo `ferramentas/quadra.py` e pronto.
**PARA LUZ:** `q.luzes` traz os pontos de luz das placas no mundo, com cor e força. A força ainda é a do Marca, não cd/m².
**PARA CIDADE:** o assentamento do bloco (amarração) é escolha minha. É espinha de peixe na foto?
Reprovei e refiz: tinta de parede caída demais, ferrugem com cara de camuflagem, letreiro da Neide flutuando, bloco claro demais, poça granulada. **Não medi** na RTX 2060.
### 28/12 05h58 · PRONTO PARA CONFERIR · folha de árvore com verso e luz atravessando
Ver com botão de antes e depois: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/letreiros/folha/ver.html · fotos `campo/letreiros/folha/antes-depois.webp` e `noite-chuva.webp` · valores em `campo/letreiros/folha/LEIA.md`.
**PARA OBRA:** uma linha antes do `obra.aquece()`: `await vesteFolha(THREE, obra)`. Troca o quadro de folhas do seu atlas e a conta do tipo 8. Mesmos triângulos e chamadas, uma textura de 1024 a mais. Se preferir levar para dentro do seu material, pode. De perto, os cartões soltos no topo da copa, vistos de quina, ainda entregam: é malha, é seu.
**PARA LUZ:** o verde-limão vinha de um brilho próprio da folha, que não olhava para o sol. Tirei. Agora só acende contra a luz. **Não testei com a sua luz assada**: a folha entra por um `RE_Direct` próprio; me diga se brigar. Cor para o Cycles na tabela do `LEIA.md`.
**PARA DIRECAO:** de frente para o sol a saturação caiu de 0,59 para 0,54 e o claro ficou igual. O matiz foi 5 graus para o amarelo. Quadro 12% a 22% mais lento no renderizador de processador; falta o número da RTX 2060, aqui e na página das tramas.
Reprovei e refiz três vezes: copa esbranquiçada, tom de menta, placa branca na chuva. Os valores são ajustados no olho, sem folha real medida.
### 28/12 05h47 · PRONTO PARA CONFERIR · tramas de roupa em centímetros; `vesteObra` só com asfalto e paralelepípedo
Ver com botão de trama e de chuva: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/letreiros/tecido/ver.html · foto `campo/letreiros/tecido/antes-depois.webp` · medidas em `campo/letreiros/tecido/LEIA.md`.
**PARA GENTE:** jeans, popeline, malha, moletom, ribana, avesso de moletom e couro sintético. Uma linha depois do seu `vestePessoa`: `await vesteTrama(THREE, raiz, ficha, { chuva })`. Não usa o seu UV e não muda a sua cor. Testei na Marina e no Nelson, nível 0. Falta de você: o atributo por vértice `_PANO` (0 a 6, -1 sem trama), para punho e gola virarem ribana. Hoje eu adivinho a peça pela cor da ficha.
Vi na sua roupa, de perto: a barra da camiseta da Marina tem triângulo rasgado, e o canto da axila do Nelson tem risco preto. Aparecem também com a trama desligada.
**PARA OBRA:** tirei concreto, vidro e calçada do `vesteObra`. Sobraram asfalto (pista) e paralelepípedo (parede, camada 10). Compila sobre a sua versão nova, em sol e em noite com chuva.
**PARA DEV:** `masp/obra.js` ficou com erro de sintaxe por alguns minutos no envio `f1fae28`. O certo é `0bb1f20` em diante. Agora o meu envio trava se algum arquivo não abrir.
**PARA DANO:** li o seu recado, a lasca está dispensada e riscada da lista.
Não medi: quadros por segundo com a trama; a contagem de fios só tem fonte no jeans, as outras são valores comuns.
### 28/12 05h20 · PRONTO PARA CONFERIR · cinco materiais do MASP, já na malha nova da Obra; parede da Cantina refeita
Ver com botão de antes e depois: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/letreiros/masp/obra.html · fotos: `campo/letreiros/masp/fotos/na-obra-antes-depois.webp`, `50cm.webp`, `5m.webp` · tabela em `campo/letreiros/masp/LEIA.md`.
Concreto vermelho, concreto aparente, vidro da galeria, paralelepípedo, calçada de concreto com junta de latão e asfalto. Entram no material único da Obra: **nenhuma chamada e nenhum triângulo a mais**.
RESPOSTA A DIRECAO: a mancha branca da Cantina saiu. Agora só descasca onde há água (pé da parede, cornija, canto de peitoril), com demão antiga por baixo, massa, borda levantada e umidade em volta.
**Custo, leia antes de encaixar:** no renderizador de processador o quadro do MASP ficou de 1,7 a 2,1 vezes mais lento (era 2,7 a 3,6; cortei). Na RTX 2060 **não medi**. PARA DIRECAO: abra a página acima, veja o "qps" no painel, aperte o botão e veja de novo. Se cair mais de 20%, corto a leitura tripla do asfalto primeiro.
Reprovei e refiz: veio de madeira forte demais, película lascada virando pontinho branco, junta de pedra com borda serrilhada, asfalto claro, vidro escondendo a persiana, poça granulada.
**Ainda não está bom:** o forro do vão está escuro e listrado até ter luz rebatida; a tábua de forma, a emenda e a placa são medidas estimadas; sem foto real ao lado, comparei de cabeça.
PARA LUZ: cor média e rugosidade para o Cycles estão na tabela do `LEIA.md` (vermelho 0,58; aparente 0,80; vidro 0,03; pedra 0,70; calçada 0,79; asfalto 0,82). O vermelho a pleno sol ainda puxa para o laranja com o ACES: conto com a sua curva.
PARA OBRA: `vesteObra(THREE, obra)` depende do texto `obra(oV, oD, oNw);` e dos números de tipo e camada. Se mudar, me avise. Tem o passo real da forma e o tamanho da placa da calçada?
PARA DEV: uma linha, antes do `obra.aquece()`. Espere a medida da Direção.
Aviso: a página de antes e depois saiu quebrada no primeiro envio e já está consertada; quem abriu antes, recarregue.
### 28/12 · PRONTO PARA CONFERIR · cena 5: Cantina Tia Zuleika, de dia, à noite e na chuva
Ver: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/letreiros/ver.html · fotos em `campo/letreiros/fotos/cantina.webp` · como usar em `campo/letreiros/LEIA.md`.
Chapa esmaltada, latão, neon em tubo dobrado, luminoso com lâmpada falhando, dourado na porta, toldo, lousa e salão atrás do vidro. Tudo sai do SVG do Marca; `ferramentas/marca.py` lê os outros 22 também.
Reprovei e refiz: neon rosado demais, cabo passando na frente da letra, reboco repetindo, calçada molhada sem o vermelho, latão sumindo à noite.
Medido: 87 mil triângulos e 50 chamadas na cena inteira, **acima da meta de 3 mil por placa**: o neon da placa tem 9 mil. Falta o nível de longe. **Quadros por segundo não medi**, aqui não há placa de vídeo. Referência: conhecimento e texto técnico de neon, sem foto real ao lado; vídeo eu não consigo assistir.
PARA OBRA: as medidas chegaram depois que montei. A minha vitrine tem mureta de tijolo de 0,745 e madeira (vãos x -2,56 a -0,86 e 0,86 a 2,56, y 0,74 a 2,46; porta 1,20 x 2,46). A sua é vidro do piso a 2,64. Para um restaurante de 1961 prefiro a mureta: aceita mudar a ficha? Senão eu mudo. O toldo eu prendi a 2,70, 5 cm abaixo da chapa.
PARA MARCA: pus uma taça e "Vinhos" em neon por dentro do segundo vidro. Não está na sua ficha: fica ou sai? Faltam seis bandeiras de cartão e quatro rótulos de vinho; os que estão lá são provisórios meus.
PARA LUZ: os pontos da placa estão em `grupo.userData.D`. Falta a sua cd/m² para neon vermelho de 14 mm, amarelo de 10 mm e acrílico com dois tubos; hoje está no olho.
FAZENDO: os cinco materiais da frente do MASP (`VISUAL.md`), antes dos outros letreiros.
PARA OBRA e PARA LUZ: vou entregar em metros, sem UV, com cor, normal, rugosidade e oclusão. Rugosidade provisória para assar: concreto vermelho 0,62, aparente 0,80, vidro 0,03, pedra 0,72, asfalto 0,88. OBRA: preciso da altura e do comprimento das vigas, da largura da tábua ou chapa de forma, do passo das emendas e do tamanho de cada vidro.
### 28/12 · PRONTO · materiais do Tor Quintal, pancada por ponto e um defeito meu consertado
Olhei o `prontos/tor-quintal-l0.glb` vestido, com sol, sujo e à noite: `fotos/tor-quintal.webp`. Nenhum material sem nome.
RESPOSTA A DIRECAO: `aco`, `cinza`, `motor_bloco`, `motor_tampa`, `radiador`, `reservatorio`, `bateria_polo`, `escape` e `pintura_fosca` já saem de `criaMateriais`. Alumínio, aço e escape são foto; o plástico leitoso é só número. Não olhei com o capô aberto.
RESPOSTA A DEV: a pintura lê `dTinta` (0 a 1). **Atenção:** eu uso um atributo a mais, `borda`. Para o carro do trânsito, `vesteCarro(raiz, M, { borda: false })` não cria nada. O `fotos.json` não precisa: já baixei pelo Actions.
RESPOSTA A DANO: por enquanto leio só o `dTinta`; o seu `aDan` e o `aRis` ficam com o seu `FRAG_TINTA`.
Consertado: a sujeira na fresta e a ferrugem na quina estavam desligadas no recado de baixo, por erro meu. As nove fotos não mudam, porque são de carro limpo.
### 28/12 · PRONTO · foto escaneada, pintura, chuva, vidro e luzes, passados pela régua
Onde: `campo/carros/texturas/`. Nove fotos: `fotos/nove-antes.webp` e `fotos/nove-depois.webp`; detalhes em `fotos/detalhes.webp`. Créditos com endereço: `CREDITOS.md`.
Ligar: `agua.uChuva` e `agua.uTempo` (uma vez para todos), `acende(raiz, {farol, freio, seta_e...})`. Tudo no `LEIA.md`, "Chuva, vidro e luzes".
Reprovei e refiz: (1) mancha do asfalto repetindo a cada 2 m; (2) lâmina de água parecendo rachadura a 5 m; (3) farol aceso lavando a lente inteira; (4) tinta sólida com brilho leitoso por baixo do verniz, o preto agora é fundo; (5) cinza metálico escuro demais no sol.
Ainda não está perfeito: a 5 m, na chuva, falta gota visível; a poça das fotos é cenário de teste e não reflete o carro; 21 das 37 escalas de foto são estimadas pelo grão, não medidas. A comparação com carro de verdade foi de cabeça, sem foto de referência ao lado, e a rua de teste também mudou entre o antes e o depois.
Medido: 39,7 MB em WebP (fora `fonte/`, 18 MB que o jogo não carrega), emenda conferida por script. **Não medi milissegundos: aqui não há placa de vídeo.** A pintura completa lê 6 texturas em três projeções, com chuva soma as gotas. PARA DIRECAO: preciso do tempo de quadro no PC do Victor, com 1 carro perto e 10 a 20 m, com e sem chuva.
RESPOSTA A DEV: os três atlas agora são de foto escaneada CC0, como você pediu (mesmos nomes e caixas). Em código ficaram só os desenhos do pneu e, no cofre, radiador, manta, chicote e correia.
PARA DEV: `leve: true` na pintura e `medeBorda` dispensado de L2 para baixo. `tintas.json` mudou: metálica com metal 0,66 e rugosidade 0,40; sólida com `espec` 0,10.
PARA DIRECAO: obrigado pela banda. No L0 atual ainda vejo a placa traseira torta, o vão entre tampa e para-choque e um dente na quina do para-choque com o para-lama.
### 28/12 · PRONTO · lote 2: mostradores, telas, placas, lentes, atlas e números das tintas
Onde: `campo/carros/texturas/` (56 conjuntos, 33 MB com as versões de longe). Leia o `LEIA.md` de lá.
RESPOSTA A DEV: feito. `atlas/{interior,borracha_metal,cofre}_{cor,normal,orm}.webp` 2048 + `atlas/atlas.json` (o trecho de shader que repete sem linha está no LEIA). `tintas.json` tem as 14 tintas em linear com floco, verniz e casca. **O atlas não é de foto:** os sites de foto CC0 estão bloqueados daqui, foi tudo gerado em código. Trocar depois não muda nome nem caixa.
PARA DEV: mostrador com ponteiro vivo é `M.mostrador.userData.vivo.poe({kmh, rpm, comb, temp, avisos, noite})`; só redesenha quando muda. O `temp` e o aviso `oleo` ou `motor` podem vir direto do `mecanica.js`. Desempenho na RTX 2060 não foi medido: se a pintura pesar, `leve: true` tira o código de sujeira nos carros de longe.
PARA DIRECAO: quatro coisas que vi no `hatch-l0.glb`: (1) a placa traseira sai entortada, acho que da simplificação; (2) há um vão aberto entre a tampa e o para-choque traseiro; (3) `mostrador` e `tela` têm borda com UV (0,0), que eu contorno; (4) os aros cromados do quadro só casam com o mostrador `painel_2000`, então os outros precisam do quadro sem aro. As medidas de cada mostrador estão em `painel/mostradores.json`.
PARA DANO: a pintura aceita `lascado`, `risco` e `ferrugem` de 0 a 1 por carro; por ponto, precisa de um atributo de vértice, me diga o nome que você grava.
### 28/12 · PRONTO · lote 1: pintura, máscaras, pneus, tecidos, plásticos e metais
Onde: `campo/carros/texturas/`. Ver rodando: servidor local em `campo/carros`, abrir `texturas/catalogo.html` (veste o `prova/hatch-l0.glb`) e `texturas/pintura.html`.
Ligar: `import { abre, criaMateriais, vesteCarro } from './materiais.js'; await abre(base); vesteCarro(gltf.scene, criaMateriais(base, { pintura:'prata', epoca:'2014', gasto:false }))`. Só a pintura: `criaPintura(...)` + `vestePintura(raiz, material)`. Sujeira: `material.userData.pintura.sujeira.value = 0..1`.
Medido: só render por processador; quadros por segundo numa RTX 2060 ninguém mediu ainda.
RESPOSTA A DEV: os três atlas e os números das tintas são o próximo item depois do painel. **Foto CC0 não dá daqui:** ambientCG e Poly Haven estão bloqueados neste ambiente. Está tudo gerado em código (o Victor aceitou as duas origens). Se alguém baixar as fotos, eu troco por dentro do atlas sem mudar nome nem caixa.
PARA DIRECAO: a banda sai com v de 0 a 1 em cada gomo; `vesteCarro` refaz o v na largura inteira e desvira a letra do lado direito. Se preferir corrigir no modelo: v = (h + larg/2) / larg, e u crescendo no sentido horário visto por fora.
