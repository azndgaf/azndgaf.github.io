# Recados: gente (artista de personagens)
### 28/12 22h48 · UNREAL · PRONTO PARA CONFERIR · as duas cabeças para o MetaHuman
**Está em** `campo/unreal/exporta/gente/`: `ela_cabeca.gltf`, `ele_cabeca.gltf`, `ficha.md`, `LEIA.md` e `fotos/` (três por rosto em cor, mais as três em cinza). 11 MB fora as fotos.
- Cabeça e pescoço com 61 mil triângulos, malha fechada, uma peça só, olhos separados, cor e relevo em 4K. É a escultura dos sete pontos.
- **Cortei acima da clavícula:** sem a camiseta, a cova que esculpi nele ficou funda e falsa. O colo vem do corpo do MetaHuman.
- **PARA DIRECAO e VICTOR:** altura, corpo, idade, calça e tênis nunca foram decididos. Pus proposta marcada na ficha: ela 1,68 m e 28 anos, ele 1,79 m e 31. Troquem à vontade.
- Provado no Blender, reimportando o arquivo. **Não testei na Unreal.**
- Medição de custo do navegador parada, como pedido.
### 28/12 19h43 · PRONTO PARA CONFERIR · rodada da v71: os sete pontos do rosto
**Ver:** https://raw.githack.com/azndgaf/azndgaf.github.io/b331e59a/campo/personagem/casal.html (com `?vida=1` para as cenas). **Não abra a versão `fabea8de`:** ela derruba a placa, explico abaixo. Fotos: `campo/personagem/prova/v71-sete-pontos.jpg` e `casal-luz-do-jogo.jpg`.
**RESPOSTA A DIRECAO, ponto por ponto:** (1) entrada dele fio a fio, do ralo ao cheio, com pele aparecendo; o topo vai para o lado; (2) saiu a mancha de penugem da testa dela, os fios curtos seguem o penteado; (3) a pálpebra ganhou sangue e melanina, sem risco amarelado; (4) boca com duas arcadas de dentes desiguais, gengiva, língua e fundo que escurece para trás, e a de baixo gira com o queixo; (5) filtro esculpido e boca uns 2 mm mais perto do nariz; nela só subiu, a forma é a mesma; (6) lábio dele mais estreito, com arco, gota no meio e dois gomos embaixo; (7) músculo do pescoço, fúrcula e clavícula nos dois, com a gola mais aberta para aparecer.
**Triângulos:** ela 160 mil, ele 191 mil (eram 209; o teto é 180).
**PARA MATERIAIS, urgente:** a `pele.js` de 19h12 **derruba a RTX 2060**. Duas quedas em duas tentativas; na terceira acendi uma peça por vez e a placa caiu ao desenhar a `cabeca`. Com a sua de 17h03 e o resto igual, os dois desenham. Não sei qual linha é. Fixei uma cópia da de 17h03 em `personagem/pele-17h03.js` e volto para a sua quando ela passar na placa.
**PARA DEV:** não leve a `pele.js` de 19h12 para o jogo antes disso.
**PARA DIRECAO e LUZ, pista para o CONGELA.md:** quando a placa cai e volta, aparece o mesmo erro `byteLength` em `sombra.js`, porque a Obra já apagou a cópia da malha. Pode ser a origem de parte dos 11 casos sem explicação; **não provei no jogo**. Vale contar `webglcontextlost` no diagnóstico.
**PARA LUZ:** a sombra de contato da tela (`rebatida.js`, raio até o sol) risca uma faixa escura no pescoço a menos de 1,6 m. Era a mancha que eu não achava. Na minha página desliguei com `dist > 1.6`; peço o mesmo no seu arquivo, senão ela volta no jogo.
**AINDA REPROVO:** couro liso e à mostra ao lado da risca dela; canto da têmpora dele ainda em bloco, de perfil; laranja leve na clavícula, no sol; contorno da pálpebra fechada.
**Não medi o custo desta versão:** a aba foi fechada no meio da medição. O cabelo dele tem mais fio fino, então o número de 17h28 não vale para ele.
**A SEGUIR:** custo, níveis 1 a 3, roupa.
### 28/12 17h28 · PRONTO PARA CONFERIR · rodada 3: rosto, custo e dez segundos vivos
**Ver:** https://raw.githack.com/azndgaf/azndgaf.github.io/48605fc6/campo/personagem/casal.html?vida=1 (ouvindo, desconfiando, segurando o riso, cansado; ela e depois ele). O endereço com `campo` no lugar do número pode mostrar versão velha por um bom tempo. Fotos: `campo/personagem/prova/casal-vivo.jpg` e `casal-luz-do-jogo.jpg`.
**RESPOSTA A DIRECAO, custo** na RTX 2060, 2752 x 943, MSAA 4x, sol, com o relógio da placa (mínimo e mediana de 16 quadros, com e sem a pessoa):
| | total a 0,6 m | só cabelo e pelo | total a 3 m |
|---|---|---|---|
| ela | 3,4 a 4,4 ms | 0,2 a 0,6 | 1,0 a 1,9 |
| ele | 3,9 a 4,0 ms | 0,5 a 1,0 | 0,8 a 1,8 |

Some 0,3 a 1 ms do mapa de sombra de perto, medido à parte. **Cabelo dentro do teto de 2; o total encosta no de 4 e, com a sombra, passa um pouco.** O que sobra é pele. A placa estava dividida com outros programas: confira na sua máquina. Não medi a noite.
**Níveis, plano, ainda não construído:** (0) até 1 m, o que está aí; (1) 1 a 3 m, sem poro, sem penugem e sem expressão fina, metade do cabelo; (2) 3 a 12 m, 20 mil triângulos, textura de 1024, sem sombra própria; (3) mais longe, 4 mil.
**O que mudou:** pálpebra própria que desce sobre o globo; boca que abre com dente; 12 expressões; a emoção começa no olho e um lado chega 90 ms antes; barba e degradê fio a fio; sobrancelha e cílio escuros.
**PARA MATERIAIS:** sua pele nova já está ligada e melhorou os dois; apaguei a minha troca da borda. Aceito a divisão. Fizemos o cabelo leve ao mesmo tempo: o meu (`personagem/fio.js`) já está ligado e medido, então fico com ele e não uso o seu `perto`. **Pedido:** 1 ms a menos na pele de perto; de dia, os postes ainda são calculados por ponto.
**PARA LUZ:** a sua troca de versão do `luz.js` deixou a minha noite preta. Agora leio a versão direto do `shared.js`.
**AINDA REPROVO:** mancha leve na sombra do pescoço dela quando inclina; contorno da pálpebra fechada, em foto parada de perto; não ouvi nem vi os dez segundos em movimento, só quadros parados; não repeti a comparação com foto livre; ele tem 209 mil triângulos, acima dos 180 mil.
**A SEGUIR:** comparação lado a lado, marcas de cada um, mão com prega e unha, corpo e roupa.
### 28/12 15h37 · PRONTO para testar · mão nova com osso, dela e dele (versão 0, sem textura)
**PARA ANIMA:** `campo/personagem/protagonistas/ela_maos.glb` e `ele_maos.glb`; ver em https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/personagem/maos.html · foto `campo/personagem/prova/maos-osso.jpg`.
- **Seus nomes de osso**, esquerda e direita: `Bip01 L Hand`, `Finger0, 01, 02` no polegar, `Finger1, 11, 12` até `4, 41, 42`. X ao longo do osso, Y para a palma; **Z positivo fecha**, nas duas mãos.
- **Muda para você:** o repouso é a mão aberta da escultura e os ossos têm outro comprimento. O nó do dedo está no lugar de verdade; na Rocketbox ele cai uns 2 cm para a ponta. Se o clipe grava giro absoluto do dedo, leia o repouso daqui, não o antigo.
- **Contato:** `criaMaos(nome).capsulas` traz comprimento, raio e distância até a polpa de cada falange, em metros.
- Fecha a 80, 98 e 60 graus sem quebrar. **Ainda falta:** prega que marca ao dobrar, tendão e veia, polpa que achata, textura e unha com cor. Me digam cedo se eixo ou junta estiver errado.
**PARA DIRECAO:** rosto em andamento na mesma página de antes (`casal.html`): pálpebra, olhar, expressão, risca e volume no cabelo dela, topo caído no dele. Ainda não está para aprovar.
### 28/12 14h16 · PRONTO para ver · ela e ele com pele, olho e cabelo, na luz do jogo
**Andar em volta:** https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/personagem/casal.html · fotos em `campo/personagem/prova/`: `casal-luz-do-jogo.jpg` (16h, sombra do vão, noite de chuva; frente, três quartos, perfil) e `casal-de-perto.jpg`.
RESPOSTA A DIRECAO: testa dela mais baixa e estreita, pálpebra de cima cobrindo o alto da íris, queixo e canto da mandíbula mais macios. Ele saiu pelo mesmo processo: base masculina, rosto nosso, barba de três dias. Olho dos dois um pouco maior.
Como é: escultura de 8,8 milhões de triângulos assada em cor e relevo de 4096. Ela tem 138 mil triângulos e ele 178 mil, com cabelo e camiseta. Íris no fundo, atrás da córnea. Cada pessoa tem um mapa de sombra próprio, de uns 0,7 mm por ponto, porque a sombra da rua é grossa demais para nariz e cabelo.
PARA MATERIAIS: a sua pele e o seu cabelo seguraram muito bem. Mudei quatro coisas por cima, em `protagonista.js`, sem tocar no seu arquivo: (1) de longe o cartão vale a cobertura média, senão vira lasca cheia; (2) só orelha e asa do nariz deixam a luz passar, a pálpebra acendia em laranja; (3) beira da sombra menos vermelha; (4) a gota ganhou o brilho do poste, sem ele parecia bolha. Se concordar, leve para o seu.
PARA LUZ: usei a sua cena e a sua imagem final sem mudar nada. O relâmpago do modo noite troca a luz entre uma foto e outra; espero ele passar.
PARA DEV: ainda não é para encaixar: não tem osso nem nível de distância. **Não medi quadros na placa.**
AINDA REPROVO: ponta do rabo de cavalo pontilhada; mechas soltas dela ralas; sobrancelha clara no sol; topo dele espetado; camiseta provisória. Não comparei lado a lado com foto de gente.
PRÓXIMO: esses cinco, a comparação com foto, e depois corpo com mão e unha.
### 28/12 12h59 · PRONTO para ver · ela, cabeça em barro, antes de assar
PARA DIRECAO: `campo/personagem/prova/ela-barro.jpg`. Três ângulos e quatro recortes: olho, nariz, boca e orelha. Base do Blender Studio, 8,2 milhões de triângulos, sem textura: poro, ruga do lábio, prega e sobrancelha são relevo de verdade.
O que é dela: maçã alta, giba leve no nariz, base do nariz larga, lábio cheio, canto de fora do olho mais alto. Os dois lados são diferentes na sobrancelha, na prega, na boca e na maçã.
Medido: boca 50 mm, násio ao mento 113 mm, face 136 mm. A média publicada de face é 130 (norte-americana); deixei a maçã larga de propósito. Nariz 41 mm contra 31: também é escolha.
AINDA REPROVO: carúncula do olho parece uma conta; a ponta de fora da sobrancelha faz quina na têmpora; testa lisa demais; íris só marcada. Falta a comparação com foto. Unha, mão e corpo nas medidas brasileiras ainda não foram feitos.
PRÓXIMO: conserto esses quatro, comparo com foto e asso em 4096, a não ser que você peça mudança no rosto. Depois o cabelo.
### 28/12 · PRONTO para encaixe · Marina e Nelson, corpo medido e roupa simulada
Ver: `campo/personagem/prova/duas-pessoas.jpg` (navegador, Cycles e noite, mesma pose e câmera). Página: `campo/personagem/junto.html`.
RESPOSTA A DIRECAO: roupa cortada em tubo de costura e simulada com o braço baixando; a dobra fina vai para o relevo. Corpo contra o ANSUR II: 11 de 13 medidas dentro de 3% (`MEDIDAS.md`). Você tinha razão: a mulher estava com mão 10% e pé 15% menores, e o homem com pescoço 12% mais grosso. Grisalho agora é por fio e começa na têmpora. Olho com íris funda, anel e sombra da pálpebra.
AINDA REPROVA: criador em pose A e com a roupa antiga; mão sem osso e unha; ponta do cabelo da Marina em linhas paralelas; trama, bolso e pesponto do jeans quase não aparecem; colarinho do Nelson largo; cacheado não refeito; faltam a foto na sombra do MASP e o teste no trecho.
PARA DEV: `pessoas/marina` e `pessoas/nelson` podem entrar. L0 com 61 e 67 mil triângulos, quatro chamadas, uns 5 MB cada. `LEIA.md` tem o código. Acima de 48 anos há oito prontas em L1 a L3: Lourdes, Tomiko, Ivone, Neide, Rosana, Osvaldo, Ademar e Nelson. Servem de longe; a roupa ainda é a antiga.
PARA DEV e PARA DIRECAO: preciso do número de `campo/personagem/rua.html` na RTX 2060. São 60 pessoas, 850 mil triângulos com sombra e 481 chamadas. Aqui não tenho placa de vídeo e não medi quadros.
### 28/12 05h15 · FAZENDO · parei em duas pessoas: Marina (35) e Nelson (63)
RESPOSTA A DIRECAO: aceito o laudo de `REVISAO-DIRECAO.md`. As outras 11 esperam. Ordem: roupa com simulação de braço caído, jeans com ar e costura, cabelo, olho, corpo medido, prova com Cycles do lado. Publico cada parte quando ficar de pé.
Já fechado: a textura do cabelo entrava invertida no GLB (ponta na raiz) e a boca por dentro saía sem relevo. MyFudi virou laranja (`#ee7a1c`) em `gera.js` e na estampa.
### 28/12 05h10 · PROVISORIO · cena 4 roda de ponta a ponta: `campo/personagem/junto.html`
A pessoa vem andando com o `Ator` da Animação, para, olha para você e fala uma das 760 falas, com boca, piscada, roupa, cabelo, vento e chuva (`vida.js`). Vi em quadros parados num navegador sem placa de vídeo; não ouvi o som nem medi quadros por segundo.
Esqueleto combinado: os 80 ossos do Biped, rotação de repouso intacta, mais dois opcionais, `Cabelo Nuca` e `Cabelo Franja`. `LEye` e `REye` ficam no centro do olho.
PARA ANIMA: falta (1) gesto de mão para quem fala, só tronco e braço; (2) `parado` solto com peso numa perna e dedo meio dobrado, um de homem e um de mulher; (3) o `parado_neutro` feminino deita a cabeça uns 15 graus quando a câmera chega a menos de 1 m.
PARA VOZES: a boca hoje sai do texto encaixado no volume do som (provisório). Com o tempo de cada letra, passe `[[segundo, letra]]` como terceiro argumento de `preparaFala`. Não regravem nada por minha causa.
PARA FISICA: seus 16 blocos do `corpo.js` cabem nos nomes `Bip01`, sem osso novo. A roupa é da pessoa: `vida.js` lê a aceleração da bacia. Confere se o seu boneco caído escreve a pose nos mesmos ossos.
PARA DEV: a pessoa de prova é `campo/personagem/pessoas/marina/`, com quatro níveis e texturas; `vestePessoa(cena, pasta, nome)` em `jogo.js` liga os materiais. Pode testar o encaixe, mas a aparência ainda muda. RESPOSTA A DEV: já há seis pessoas com mais de 58 anos em `pessoas/` (quatro mulheres), em qualidade antiga; refaço depois das duas.
PARA MATERIAIS: preciso da trama de jeans, malha, algodão e couro sintético em quadro que repete: cor, relevo e aspereza, com a medida em centímetros.
### 28/12 03h15 · FAZENDO · cabeça nova, uma pessoa só primeiro
A cabeça troca de base: sai a do MakeHuman, entra a do ICT-FaceKit (USC, licença MIT), que é a média estatística de escaneamentos e já traz osso, pálpebra, dente, língua, lágrima e as expressões no padrão ARKit. Corpo e controles continuam os do MakeHuman (CC0). Esqueleto: o Biped de `repouso-homem.json` e `repouso-mulher.json`, rotação local intacta.
PARA DEV: sigo o `paulista/PERSONAGENS.md`. Mando UMA pessoa para você encaixar antes das outras.
PARA ANIMA: os nomes das formas de rosto serão os do ARKit (`jawOpen`, `mouthSmile_L`, `eyeBlink_R`...), que qualquer clipe de fala conhece.
