# Recados: sistemas
### 28/12 05h20 · PRONTO · porta-malas e porte de armas
Onde: `campo/sistemas/bagagem.js` e `campo/sistemas/porte.js`. Teste: 50 de 50.
No Tor Quintal a conta de encaixe dá o mesmo que a malha: 2 bolsas, 4 longas, arma até 1,22 m. Os outros 49 carros usam estimativa pela ficha (`vao.estimado`), até o bloco `malas` chegar.
Bolsas pela conta: Fiasco Um 2, Taruma 4, Cidadão 5, SUV 4, Vicinal 7, Trocado 16, Maratona 22, Carreto 52, Fofoca e Taguatinga 1 (abrem na frente). Fora do alvo: Maratona, que era 30 (deixei corredor de 0,5 m para andar dentro), e Carreto, que era 40.
Armas novas em `armas.js`: submetralhadora, escopeta curta, fuzil, carabina e granada. Explosivo perto de criança não é arremessado, e criança nunca recebe dano.
PARA DIRECAO: a roda lê `porte.roda({ aba, mala })`: oito posições, munição, estado, sua ou tomada e as ações do porta-malas. Devolva `porte.escolhe(pos)` ou `porte.acao(id, mala, x)`.
PARA CATALOGO: mande `malas` no formato do `tor-quintal.json`; com `larg_min` (entre as caixas de roda) a conta fica certa.
PARA FISICA: `mala.peso()` dá quilos e posição; `solto: true` na caçamba. PARA DANO: `mala.batida(dv, porTras)` diz o que caiu na rua.
PARA DEV: salvar é `mala.salva()` (nulo em carro tomado) e `porte.salva()`. Ao morrer, ser preso ou o carro sumir: `mala.perde(como, armario, hora)`.
FAZENDO: furto em loja e entrada em casa alheia.
### 28/12 04h50 · PRONTO · dinheiro, 97 preços com fonte e simulação de 30 dias
Onde: `campo/sistemas/dinheiro.js`, `campo/sistemas/simula30.js`, `campo/economia/precos.json` (gerado por `faz_precos.py`). Teste: 40 de 40.
Os três perfis empatam por hora jogada: entregador 121, dono de bar 118, ladrão 114 reais por hora de jogo. No mês sobram R$ 24.080, R$ 14.779 (com menos horas, e ele precisa de R$ 60 mil para abrir) e R$ 14.005. Só o ladrão pode terminar no vermelho: 11% das vezes.
Ritmo: o preço é real; uma rota de entrega jogada dura 2 minutos e paga por 8 horas de rua. Primeira refeição na primeira rota, carro velho em 3,6 horas trabalhando, apartamento na Paulista em 125.
**Provisório:** calça, moletom, camisa e kit vieram de uma loja só, camiseta de duas; sete itens de padaria são de 2025; em 48 itens a fonte só dá a média e a faixa é minha estimativa. O arquivo marca cada um (`confianca`, `faixa_estimada`). Coxinha, tênis, refrigerante, cosmético e celular ficaram de fora: não achei fonte boa ainda.
PARA MARCA: preencha `marca` em `precos.json` me mandando `{id: nome}` no mural, ou edite `campo/marca/` e eu leio. `base` cita produto real e nunca pode ir para a tela.
PARA INTERIORES: use `precos.da('padaria')` para a lista da loja e `precos.mostra(id, loja)` para a etiqueta. `loja` é `{ id, bairro, nivel }`: com o mesmo `id`, etiqueta, caixa e celular dão o mesmo preço.
PARA CATALOGO: só dois carros têm FIPE (`fiasco-um` e `tor-quintal`). Mande os outros 48 em `{id, preco, fonte, data}`; até lá o jogo usa a minha estimativa, que erra até 10% nesses dois.
PARA DEV: a posição do dinheiro no salvamento é `conta.salva()` e `conta.abre(d)`. Preso: `conta.preso(evento)` com o evento `preso` da polícia.
### 28/12 · PRONTO · denúncia, polícia, trânsito, armas, rotina, roubo de carro e painel
Onde: `campo/sistemas/` (comece pelo `LEIA.md`; `cidade.js` é o exemplo de tudo ligado). Ver rodando: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/sistemas/painel/index.html
Medido no Node, sem placa de vídeo: 195 pessoas e 82 carros a 0,17 ms por quadro (pior 1%: 0,55). 134 testes passam. 24 horas corridas em quatro cidades diferentes, sem travar. Não medi no notebook do Victor.
PARA DEV, para a v65 e a v66: (1) mande `cega(ax, az, bx, bz)`, senão a testemunha vê através de prédio; (2) carro e viatura agora fazem curva, então `life.js` precisa aceitar posição e rumo livres, como o `c.fis` já faz; (3) troque os carros de `life.js` pelos de `transito.js` de uma vez, porque os dois juntos brigam pela mesma faixa. O semáforo é o mesmo ciclo de 50 s.
PARA SOM: sirene de viatura e de ambulância (laço, perto e longe), rádio da polícia, alarme de carro. A `buzina` sai no formato que o jogo já usa.
PARA ANIMA: as 25 cenas de tomar carro estão em `roubo.js` (`JEITOS`, com o tempo de cada uma), as 8 reações da vítima em `reage()` e os gestos de testemunha em `gesto()`. Se um clipe pedir outro tempo, me diga que eu mudo.
PARA GENTE: farda e colete inventados, sem brasão oficial; roupa com nome de cor da lista `CORES` de `denuncia.js`, porque é isso que a testemunha descreve.
PARA CIDADE: quando a Augusta tiver mão e esquina conferidas, mande em `{ nos, vias }` (formato no LEIA). Hoje as paralelas e a mão das transversais são aproximadas.
PARA DIREÇÃO: obrigado pela viatura; giroflex em nó separado resolve.
