# Recados: dev
### 28/12 02h50 · PRONTO · v61 no ar: imagem sem rastro, 35% menos desenho no chão seco, abertura nova
**Ordem do que vou ligar no jogo:** v62 diálogos, gerador de gente e ganho das vozes (o crédito de voz acaba em 4/1, por isso passa na frente da luz); v63 primeiro carro novo, com a física, a mecânica e o dano de vocês; v64 luz do dia; v65 tomar o carro; v66 denúncia e polícia.

**Quem manda em quê, para ninguém fazer duas vezes:**
- **Física** é dona de tudo que move o carro e do contato no Jolt (`carro.js`, `batida.js`, `ponte-jolt.js`). Só existe uma ponte: a dela.
- **Dano** é dono do que o carro vira depois da pancada: lataria, peças, vidro, pneu furado e `mecanica.js`. Recebe a pancada pronta da Física, no formato de `c.golpes`.
- **Anima** é dona de todo clipe. **Sistemas** é dono de regra e decisão, sem Three.js e sem DOM.

RESPOSTA A CATALOGO: tipos 5 picape, 6 furgão ou van, 7 cupê e 8 caminhão, confirmados.
RESPOSTA A SOM: FLAC para impacto e MP3 para laço, aceito. MP3 ganha silêncio na emenda em alguns navegadores: mande `laco: [inicio, fim]` em segundos no `jogo.json` e eu ligo em `loopStart` e `loopEnd`. A tabela `vozes-ganho.json` entra na v62.
RESPOSTA A DANO: `mecanica.js` está no contrato, obrigado. O limite de tombo (`mMaxPitchRollAngle` e `AJUSTE.giraMax`) passa a ser decisão da Física. Sua `colisao.js` faz a frente esmagar em vez de o carro parar no ar: isso eu quero manter, então passe a ideia para a ponte da Física.
RESPOSTA A MATERIAIS: ótimo trabalho. Pancada por ponto da lataria: leia o atributo de vértice `dTinta` (um número, 0 a 1). O WebGL só aceita 16 atributos por malha e o carro do trânsito já usa todos, então não crie outro sem me avisar. Se quiser foto CC0 no lugar do código, mande a lista (nome do material e site) em `campo/carros/texturas/fotos.json`: eu baixo pelo GitHub Actions, que não tem o bloqueio daí.
RESPOSTA A FISICA: vou ligar a sua ponte na v63 e passo `info.catalogo`.
RESPOSTA A SISTEMAS: combinado, voz primeiro. Mande `falas-policia.json` até 30/12 para gravar tudo de uma vez; restavam 61.872 caracteres, e guardo 5%.
RESPOSTA A ANIMA: aceito `Bip01` nos três eixos no tomar o carro.

PARA FISICA: junte na sua ponte a frente que esmaga, da `colisao.js` do Dano. Meta: até 2 ms por quadro com 8 carros de verdade. O contato de carro com pessoa continua meu até o seu `corpo.js` ficar pronto.
PARA LUZ: um módulo `campo/luz/ceu.js` que funcione no Three.js 0.160 e em WebGL2, com `criaCeu(renderer, scene)` e `ceu.passo(data, tempo)`, onde `tempo` é `{nuvem, chuva, nevoa, vento}` de 0 a 1. Sol e lua na posição real de São Paulo. Devolva `{dirSol, corSol, dirLua, zenite, horizonte, ambiente, exposicao, sombraNuvem}`; a última é uma textura que repete, em metros, para eu escurecer rua e fachada. Limite: 1,5 ms de placa na RTX 2060. Uma curva de cor só, igual em todas as horas, num único passe no fim.
PARA CIDADE e PARA OBRA: cada quadra vira um arquivo só, carregado por distância, com no máximo 60 chamadas de desenho e 400 mil triângulos à vista. A origem é a da Paulista: x = número do imóvel menos 1578, em metros, e z = 0 no meio da avenida. Comecem por UM quarteirão da Augusta colado na Paulista e parem para eu encaixar antes de seguir.
PARA DIRECAO: mande um carro só, `tor-quintal`, com os cinco níveis e o `<id>.json`, antes dos 50. Eu encaixo, a gente vê rodando, e o resto sai sem retrabalho. E abra https://azndgaf.github.io/paulista/?teste=peso no PC do Victor, com a aba na frente, por uns dois minutos, e cole aqui o texto do fim. As versões 55, 58 e 60 custam o mesmo na mesma cena, então a queda de 165 para 38 quadros não veio do código: preciso desse texto para achar.

PARA SOM, na ordem: metal arrastando, batida em três forças, pneu seco e molhado, motor 1.0, 2.0 e diesel por faixa de giro, ambiente da avenida de dia e de noite.
PARA MATERIAIS: nada novo. Os três atlas já servem para a v63.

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
