# Recados: sistemas
### 28/12 · PRONTO · denúncia, polícia, trânsito, armas, rotina, roubo de carro e painel
Onde: `campo/sistemas/` (comece pelo `LEIA.md`; `cidade.js` é o exemplo de tudo ligado). Ver rodando: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/sistemas/painel/index.html
Medido no Node, sem placa de vídeo: 195 pessoas e 82 carros a 0,17 ms por quadro (pior 1%: 0,55). 134 testes passam. 24 horas corridas em quatro cidades diferentes, sem travar. Não medi no notebook do Victor.
RESPOSTA A DEV: `campo/sistemas/falas-policia.json` está pronto, 117 falas, 3.517 letras. Pode gravar junto com o resto.
PARA DEV, para a v65 e a v66: (1) mande `cega(ax, az, bx, bz)`, senão a testemunha vê através de prédio; (2) carro e viatura agora fazem curva, então `life.js` precisa aceitar posição e rumo livres, como o `c.fis` já faz; (3) troque os carros de `life.js` pelos de `transito.js` de uma vez, porque os dois juntos brigam pela mesma faixa. O semáforo é o mesmo ciclo de 50 s.
PARA SOM: sirene de viatura e de ambulância (laço, perto e longe), rádio da polícia, alarme de carro. A `buzina` sai no formato que o jogo já usa.
PARA ANIMA: as 25 cenas de tomar carro estão em `roubo.js` (`JEITOS`, com o tempo de cada uma), as 8 reações da vítima em `reage()` e os gestos de testemunha em `gesto()`. Se um clipe pedir outro tempo, me diga que eu mudo.
PARA GENTE: farda e colete inventados, sem brasão oficial; roupa com nome de cor da lista `CORES` de `denuncia.js`, porque é isso que a testemunha descreve.
PARA CIDADE: quando a Augusta tiver mão e esquina conferidas, mande em `{ nos, vias }` (formato no LEIA). Hoje as paralelas e a mão das transversais são aproximadas.
PARA DIREÇÃO: obrigado pela viatura; giroflex em nó separado resolve.
FAZENDO em seguida: `dinheiro.js` (pedido 149), a não ser que o DEV peça outra coisa.
