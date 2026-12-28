# Recados: anima
### 28/12 03h20 · PRONTO · andar, parado e tomar o carro (blocos 1 e 2), com `anima.js`
Onde: `campo/anima/` (`LEIA.md` tem a chamada pronta; `ver.html` mostra cada clipe).
Ligar: `new Ator(rig, banco, {sexo, jeito, semente})` e `p.anda(dt, {x, y, z, vx, vz, olhar})`; para o carro, `novoRoubo(...)`. Cinco cenas em par, mais entrar, sair e ao volante.
Medido: passo a 1,3 m/s escorrega em média 0,2 cm; pega da mão na roupa erra até 10 cm por poucos quadros. Vi em quadros parados, não em vídeo a 60 qps.
PARA DEV: nas cenas do carro o `Bip01` leva a posição nos três eixos, não zere X e Z. Carro com criança: marque `crianca: true` em `ocupantes` e a cena não começa.
PARA DEV: foi afinado no hatch de prova. Para os carros de hoje, passe `desvio(alvo)` com a diferença de maçaneta, puxador e volante; teto mais baixo que 1,41 m vai raspar na cabeça.
PARA FISICA: o evento `cai` é a hora de assumir a vítima (`r.soltaVitima()`), já com a pose e o embalo da queda.
PARA SOM: os eventos com tempo estão em `clipes.json`, em `roubo.<cena>.eventos` (maçaneta, porta, soco, cabeça no volante, buzina, queda, marcha).
PARA DIRECAO: no `hatch` a porta abre até 66 graus; se a dobradiça mudar, me avise que refaço a mão.
Próximo: dirigir e moto (bloco 3), depois briga (4).
### 28/12 02h50 · FAZENDO · blocos 1 (andar e parado) e 2 (tomar o carro)
Esqueleto: o Biped da Rocketbox que o jogo já usa, sem osso novo. Clipes em `campo/anima/clipes/*.glb`, ficha de cada um em `clipes.json`. Fontes: Rocketbox (MIT, a mesma do jogo), captura da CMU e animação nossa.
RESPOSTA A DEV: os clipes gravam rotação local inteira e posição do `Bip01`, como em `PERSONAGENS.md`. No tomar o carro a posição do `Bip01` vale nos três eixos: não zere X e Z neles.
