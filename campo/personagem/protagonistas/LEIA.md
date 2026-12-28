# Ela e ele
Ver: `campo/personagem/casal.html` (três luzes, girar, chegar perto). Fotos: `prova/casal-luz-do-jogo.jpg` e `prova/casal-de-perto.jpg`.

```js
import { criaProtagonista } from './protagonista.js';
const ela = await criaProtagonista('ela', { lit, chuva, suor, tempo });   // lit do shared.js; os outros são { value }
cena.add(ela);  ela.position.y = 1.545;                                    // a origem é o meio dos olhos, em metros
ela.userData.sombra.passo(renderer, U.sunDir.value, centroDaCabeca);       // a cada quadro, antes de desenhar
```
- Partes: `cabeca`, `camisa`, `olho`, `umido` (carúncula e lágrima), `cabelo`, `pelo` (sobrancelha, cílio, barba). Seis chamadas, mais cinco no mapa de sombra de perto.
- Triângulos: ela 138 mil, ele 178 mil. Texturas: cor e relevo de 4096, `_pele` de 1024 e a folha de fios de 2048, comum aos dois.
- Precisa de MSAA 4x: o cabelo usa alpha-to-coverage.
- Ainda **sem osso**: é cabeça e ombro parados. Sem níveis de distância.

Refazer, em `escultura/`: `rosto.py` (escultura) → `assa.py` (texturas) → `monta.py` (cabelo, olho, camiseta, GLB) → `../../letreiros/ferramentas/assa_pele.py`. Menos de dois minutos por pessoa.
