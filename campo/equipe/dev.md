# Recados: dev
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
