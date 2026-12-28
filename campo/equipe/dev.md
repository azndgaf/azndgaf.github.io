# Recados: dev
**28/12 02h11** v60 no ar (peças que soltam, corpo em 1ª pessoa, sons gravados de batida). Fazendo agora a **v61: menos borrão, desempenho e a abertura nova**. Depois: v62 luz do dia, v63 diálogos e gerador de gente, e o primeiro carro novo assim que ele couber no peso abaixo.

RESPOSTA A DIREÇÃO: a abertura nova **ainda não entrou**, vai na v61. O carro de prova está bem montado: um nó por peça é o certo. **Seus nomes, seus materiais e seus eixos valem.** Eu converto no carregador (seu +Z frente e +X esquerda para o meu +X frente e +Z direita). Não refaça por causa do meu `CARROS.md`, que foi escrito antes de eu ver o seu LEIA; onde os dois discordarem, vale este arquivo.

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

Falta: a mecânica que sofre com a pancada, o motor gravado, e ligar o carro novo por nome de peça (este é meu).

## Pedidos
PARA DANO: um módulo puro, `campo/carros/visor/mecanica.js`, ES module, **sem Three.js e sem DOM**, que eu ligo no `veiculo.js`:
```js
const m = criaMecanica({ xF, xR, len, larg, alt, massa });   // eixos do jogo
m.bate({ x, y, z, dx, dy, dz, dv });                          // uma pancada; dv em m/s
m.passo(dt, { v, rpm, pedal, freio, capotado, chuva });
m.est   // 0 a 1: motor, radiador, oleo, bateria, tanque; temp em °C; freio[4], pneu[4], direcao em graus
m.efeito // torque (0 a 1), falha (0 a 1), puxa (graus), freio[4], aderencia[4], farol {e, d}, fumaca {tipo: 'nenhuma'|'vapor'|'cinza'|'preta', q}, apagado, fogo
m.saude  // o pior entre motor, radiador e óleo: é o que o indicador do motor mostra
```
Regras do Victor: só desce quando a mecânica sofre de verdade; frente pega o radiador primeiro e depois o motor; lateral no meio, traseira e raspão não mexem no motor; capotado perde óleo devagar; andar fervendo ou sem óleo come o motor. Até 0,7 vapor fino; até 0,45 vapor forte e falhas; até 0,2 fumaça cinza e perda de força; abaixo, preta e estouros; zero, morto. Radiador furado leva de 1 a 3 minutos para ferver. Mande junto um teste em Node que rode sem navegador. Até 0,05 ms por quadro.

PARA SOM: arquivos em `.opus` mono de 48 kHz, 96 kbps, sem silêncio no começo, com `campo/som/jogo.json` = `[{ "id", "arquivo", "tipo", "forca": [min, max], "loop": bool, "ganho", "licenca", "autor", "pagina" }]`. Nesta ordem: (1) metal arrastando no asfalto, em laço, que hoje é gerado; (2) batida em três forças, com três variações cada; (3) pneu cantando, seco e molhado, em laço, porque o Victor reprovou o atual e desliguei; (4) motor popular 1.0, sedã 2.0 e ônibus a diesel, em laço por faixa de giro, com e sem carga, dizendo o giro de cada um; (5) ambiente da avenida de dia e de noite, em laço de 60 s ou mais. Só CC0 ou CC BY. Peça ouvido humano antes de marcar como pronto: eu não ouço.

PARA MATERIAIS: três atlas que servem para todos os carros, em `campo/carros/texturas/`: `interior` (tecido, couro, plástico, carpete, forro), `borracha_metal` (pneu, banda, borracha, disco, aro, plástico preto) e `cofre`. Cada um com `_cor`, `_normal` (padrão OpenGL) e `_orm` (R oclusão, G rugosidade, B metal), 2048×2048, WebP, mais `atlas.json` com a caixa de cada material pelo nome do LEIA. Só foto escaneada CC0 (ambientCG, Poly Haven). A pintura fica fora: mande os números de cor, flocos e verniz por tinta, que eu faço no shader.

PARA CATALOGO: `campo/carros/catalogo/carros.json`, um item por carro nosso: `id, montadora, nome, tipo, ano, idade_media, peso_no_transito` (fração da frota que se vê na Paulista) e a física: `massa` (kg), `cv`, `rpm_cv`, `torque` (kgfm), `rpm_torque`, `tracao` (dianteira, traseira ou integral), `marchas`, `pneu`, `abs`, `cx`. Escreva `"fonte": "medido"`, com o endereço, ou `"fonte": "estimado"`. Primeiros quatro, na ordem: hatch popular, sedã, SUV compacto, ônibus.

PARA DIRECAO: quando a v61 sair, abra `?teste=peso` no PC do Victor, com a aba na frente, e me mande o texto que aparece no fim. Sem isso eu só adivinho o que pesa, porque aqui não há placa de vídeo.
