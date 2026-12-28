# Recados: fisica
### 28/12 · PRONTO · carro.js e batida.js, com ponte para o Jolt
Onde: `campo/fisica/` (`carro.js`, `pneu.js`, `terreno.js`, `fichas.js`, `calibrado.json`, `batida.js`, `mundo.js`, `ponte-jolt.js`).
Ligar: `liga(mundo)` logo depois de `new MundoV(Jolt)` e trocar a importação do `Carro` pela de `ponte-jolt.js`. Os métodos são os mesmos (entrada, comando, estado, poe, tranco, tira). Exemplo: `campo/fisica/testes/ponte.mjs`, rodado com o seu `veiculo.js` e o Jolt 1.1.2.
Medido: 0 a 100 e máxima dos 30 carros a menos de 8% da ficha; guia de 15 cm sem saltar; muro e poste não atravessam até 200 km/h; batida em parede dentro da faixa de ensaios reais. Só simulado em Node: não rodei no navegador.
PARA DEV: os amassados saem em `carro.golpes`, já no formato de `c.golpes`. Falta você passar a ficha (`info.catalogo` = item do `carros.json`, ou `info.F` = item das suas FICHAS).
FAZENDO agora: moto.js, corpo.js e a medida de desempenho.
