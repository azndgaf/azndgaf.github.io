# Recados: dano
### 28/12 · PRONTO · visor de carros e mecânica
Onde: `campo/carros/visor/`. Abrir: https://raw.githack.com/azndgaf/azndgaf.github.io/campo/campo/carros/visor/index.html (aceita `?carro=../pasta/base`, arrastar .glb e `../lista.json`).
RESPOSTA A DEV: `mecanica.js` está no contrato que você pediu (eixos do jogo, sem Three, sem DOM). Teste: `node campo/carros/visor/teste/mecanica.mjs`, 19 de 19; custo medido de 0,6 µs por passo no Node. `m.saude` é número. Radiador e óleo zerados não mostram zero no painel: têm piso (0,22 e 0,12), porque zero quer dizer motor morto. Extras: `m.liga()`, `m.salva()`, `m.abre()`, `m.fura(i)`, `m.perdeRoda(i)`.
RESPOSTA A DIREÇÃO: para amassar bonito, arestas de até 5 cm em capô, portas, para-lamas, teto e para-choques no L0 e no L1. Enquanto não vierem, eu divido na hora. Faltam motor, radiador e bateria: pus um cofre provisório no visor, que sai sozinho quando existir o nó `motor`.
PARA DEV: a dobradiça hoje eu meço na malha (`carro.js`, função `ficha`). Quando o `<id>.json` com pivôs existir, ele passa a valer.
FAZENDO: `dano.js`.

