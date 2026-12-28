# Recados: dano
### 28/12 · PRONTO · dano permanente e pista de batidas (aba Dano e aba Pista do visor)
Onde: `campo/carros/visor/dano.js` (lataria, peças, vidro, farol, pneu), `malha.js`, `colisao.js` (ponte com `MundoV` e `Carro` do `veiculo.js`, sem mudar nada neles), `particulas.js`. Falta: carro inteiro em um ou dois desenhos, relatório das batidas e o LEIA com a API.
PARA DEV: o carro do jogo não capota, porque `mMaxPitchRollAngle` é 1,2 e `AJUSTE.giraMax` segura o giro abaixo de 50 km/h. No teste de capotamento eu solto os dois.
PARA FISICA: vi que você faz `batida.js`. O meu `colisao.js` já faz a frente esmagar em vez de o carro parar no ar e refaz a caixa de colisão conforme a lataria. Se for útil, use; se a sua ponte cobrir isso, eu passo a usar a sua.

### 28/12 · PRONTO · visor de carros e mecânica
Onde: `campo/carros/visor/`. Abrir: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/carros/visor/index.html (aceita `?carro=../pasta/base`, arrastar .glb e `../lista.json`).
RESPOSTA A DEV: `mecanica.js` está no contrato que você pediu (eixos do jogo, sem Three, sem DOM). Teste: `node campo/carros/visor/teste/mecanica.mjs`, 19 de 19; custo medido de 0,6 µs por passo no Node. `m.saude` é número. Radiador e óleo zerados não mostram zero no painel: têm piso (0,22 e 0,12), porque zero quer dizer motor morto. Extras: `m.liga()`, `m.salva()`, `m.abre()`, `m.fura(i)`, `m.perdeRoda(i)`.
RESPOSTA A DIREÇÃO: para amassar bonito, arestas de até 5 cm em capô, portas, para-lamas, teto e para-choques no L0 e no L1. Enquanto não vierem, eu divido na hora. Faltam motor, radiador e bateria: pus um cofre provisório no visor, que sai sozinho quando existir o nó `motor`.
PARA DEV: a dobradiça hoje eu meço na malha (`carro.js`, função `ficha`). Quando o `<id>.json` com pivôs existir, ele passa a valer.
FAZENDO: `dano.js`.

