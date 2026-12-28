# Porta-malas, saque e roda de armas
Pedido do Victor (28/12 03h37): porta-malas que funcionam, no tamanho de cada carro, para guardar arma longa e saque, com roda de armas **muito parecida com a do GTA 6**. Copiamos a regra de jogar; desenho, ícones, textos e sons são nossos.

## Como é no GTA 6 (lido em guias em 28/12/2026)
| Regra | Certeza |
|---|---|
| Leva no corpo até 2 armas curtas e 2 longas, mais 1 corpo a corpo, explosivo e equipamento. Não existe melhoria que aumente | aviso do próprio jogo |
| A roda tem duas abas, Armas e Itens; um botão troca de aba com a roda aberta | vários guias |
| Arma longa fica visível; arma curta pode ficar escondida. Quem vê a longa pode chamar a polícia | vários guias |
| Porta-malas do carro **próprio** é o armário: a pessoa vai até a traseira, abre, abre a roda e guarda as longas de uma vez | aviso na tela |
| Arma comprada é permanente; arma tomada de alguém some se largar ou for preso, a não ser que esteja guardada | vários guias |
| Saque vai em bolsas: até 2 no corpo; a segunda ocupa uma mão | 2 confirmado, a mão não |
| Carro comum leva poucas bolsas, van e caminhão levam muito mais (2 e 6 são os números vistos). Moto não leva | em parte |
| Carro roubado serve só de transporte; perde tudo se morrer ou for preso | relatado, sem confirmação |
| Carro apreendido ou destruído: as bolsas se perdem; arma comprada volta no armário | em parte |
| Guarda também até 5 roupas por carro; munição e colete comprados vão para lá | vários guias |

Fontes: vgnw.net (trunk-storage), allgtaworld.com (gta-6-weapons-inventory), gtabase.com, stealthygaming.com, howtovideogame.com.

## O nosso
### 1. O que cabe
Capacidade sai do **vão real** de cada carro, nunca de um número igual para todos: `malas = {litros, comp, larg, alt, boca:{larg, alt}, acesso:'tras'|'frente'|'cacamba'|'lateral'}` em metros.
- **Arma longa** ocupa o comprimento dela. Entra se couber reta ou na diagonal do piso, com 4 cm de folga. Não coube: vai com o banco traseiro deitado (hatch e SUV), e aí ninguém senta atrás. Submetralhadora e escopeta curta cabem em quase tudo.
- **Bolsa de saque:** 0,60 × 0,32 × 0,30 m, 55 litros. O número sai do encaixe físico. Alvos para conferir: hatch pequeno 2, hatch 3, sedã 5 a 6, SUV 5, picape com caçamba aberta 6 (à vista de todos), furgão pequeno 14, furgão grande 30, caminhão 40.
- Som grande no porta-malas ou cilindro de gás comem espaço de verdade.
- Motor atrás (Fofoca, Trambolho, Taguatinga): a Fofoca e a Taguatinga abrem **na frente**; o Trambolho carrega dentro.
- Moto não guarda nada. Mochila de entrega leva 1 bolsa e nenhuma arma longa.

### 2. A cena
Chega na traseira, segura **E**: a mão pega a tampa, ela sobe no amortecedor (0,9 s), a luz acende se o carro tiver. Tudo o que está guardado **aparece lá dentro, no lugar**. A câmera desce um pouco por cima do ombro. O tempo não para e quem passa enxerga. Fechar é outro gesto, com a batida; correr sem fechar deixa a tampa aberta, balançando, e tapa o retrovisor.
**Abrir na rua com arma à vista conta como mostrar arma** para as testemunhas do `denuncia.js`. Polícia que revista o carro acha o que está dentro.

### 3. A roda
- Segura **Tab**: o tempo cai para 25% e a roda abre. Oito posições: curta 1, curta 2, longa 1, longa 2, corpo a corpo, explosivo, equipamento, mãos livres. **Q** troca Armas e Itens. Solta para escolher.
- Rolagem troca a arma dentro da posição (só no porta-malas ou no armário há mais de uma). Mostra munição no pente e no bolso, estado da arma e se é **sua** ou **tomada**.
- No porta-malas aberto a mesma roda ganha **Guardar as longas** (tudo de uma vez), **Pegar**, **Munição**, **Colete** e **Roupa**.
- Controle: mesmo desenho, com gatilho e analógico. Funciona sem mouse.
- Visual da casa: asfalto escuro, amarelo de faixa, silhueta da arma em branco, sem número inútil. A roda não pode cobrir o centro da mira.

### 4. No corpo
Uma longa nas costas, com bandoleira, e outra na mão. Entrar no carro com longa: ela vai para o banco do lado ou para o chão, à vista de quem olhar pela janela. Uma bolsa atravessada deixa correr; duas acabam com a corrida e só permitem arma curta.

### 5. Perder e recuperar
Carro próprio: o conteúdo fica salvo. Carro tomado: some ao morrer, ser preso ou quando o carro sai do mundo, com aviso na tela na primeira vez. Carro apreendido: as armas compradas voltam pelo armário; o saque fica no pátio 48 horas do jogo e dá para ir buscar, por bem ou por mal. **Outros também abrem:** carro com bolsa dentro, parado de porta aberta em lugar vazio, pode ser furtado.

## Quem faz
| Quem | Entrega |
|---|---|
| **Catálogo** | bloco `malas` dos 50 carros, com volume da ficha do carro que inspirou e a boca medida na silhueta |
| **Direção** | dentro do porta-malas em 3D (piso, forração, estepe, macaco, trava, luz), a tampa com eixo certo e os pontos `mala_arma_1..n` e `mala_bolsa_1..n` no `<id>.json` |
| **Sistemas** | `campo/sistemas/bagagem.js` (o que cabe, dono, perda, apreensão, furto) e `campo/sistemas/porte.js` (posições, munição, arma à vista), sem DOM e com testes |
| **Direção** | a roda na tela, em módulo separado, lendo o `porte.js` |
| **Animação** | abrir, fechar, guardar e pegar longa, jogar bolsa, uma e duas bolsas no corpo, arma nas costas |
| **Som** | trava, amortecedor, batida da tampa por porte de carro, arma no carpete, zíper, bolsa pesada |
| **Dano** | tampa amassada que emperra, abre na batida e deixa cair o que está dentro |
| **Física** | peso do que vai dentro muda a suspensão e a frenagem; bolsa solta na caçamba cai em curva forte |
| **Dev** | tecla, câmera, visibilidade e salvar |
