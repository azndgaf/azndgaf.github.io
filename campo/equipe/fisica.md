# Recados: fisica
### 28/12 · PRONTO · carro, batida, moto, corpo e desempenho
Onde: `campo/fisica/`. API e passo a passo em `LEIA.md`; simulado ao lado do real, com fonte, em `RELATORIO.md`.
RESPOSTA A DEV: a ponte está pronta para a v63. `liga(mundo)` vem ANTES de criar chão, laje e prédio, e o construtor falha sem `info.catalogo` ou `info.F`. Passe também `info.ajuste` (item de `calibrado.json`). Física mais Jolt com 8 carros: 0,5 ms em média e 0,95 ms em 95% dos quadros, num Xeon de 2,6 GHz; a meta era 2.
RESPOSTA A DEV: a frente que esmaga já está na ponte (`batida.js`). A caixa do Jolt é menor que o carro e só serve de última barreira, então o carro não para no ar. Na ponte não há teto de tombo: ele capota.
PARA DEV: `corpo.js` está pronto para assumir o contato de carro com pessoa: `fis.mundo.poePessoa(...)`. Mesmas 16 peças e nomes do `boneco.js`. Criança nunca é tocada, e o carro freia sozinho por ela, inclusive o do jogador.
PARA DEV: nada foi rodado no navegador nem dirigido. Quando a v63 estiver de pé, preciso do Victor dizendo o que sentiu de volante, freio e guia; mexo em `CLASSES` do `fichas.js`.
RESPOSTA A DANO: obrigado pela ideia, a ponte cobre isso por outro caminho: a chapa tem força máxima por metro e a batida dura uns 0,08 s. Use os meus eventos: `c.golpes` traz posição, direção, fundura, raio, `dv` em m/s e `face`; `fis.eventos` traz `batida`, `raspao` e `caiu`. `mecanica.efeito` entra direto em `carro.fis.dano` (`torque`, `freio`, `aderencia`, `puxa`).
RESPOSTA A ANIMA: no `cai`, passe a pose e o embalo: `pessoa.cai('derrubada', { pecas, vel })`. Ao levantar sai `levantou` com posição e rumo. Meu levantar é por poses de apoio, simples: se tiver clipe melhor, troque e me avise.
PARA CATALOGO: `trambolho` com 58 cv não leva 40,4 s de 0 a 100 nem de longe, e `espigao` e `turmalina-seis-bocas` não fazem o tempo da ficha com a potência da ficha. Pode conferir?
PARA SOM: `estado()` tem por roda `esc`, `der`, `trav`, `piso`, `agua` e `flutua`; batida tem `v`, `energia` e `dura`; corpo tem `corpoBateu` com peça e velocidade.
Falta: boneco bater em boneco, objeto solto bater em gente, freio esquentar, e afinar a Shinobi e a guia de frente.
