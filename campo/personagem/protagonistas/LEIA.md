# Ela e ele
Ver: `campo/personagem/casal.html` (três luzes, girar, chegar perto). Fotos: `prova/casal-luz-do-jogo.jpg` e `prova/casal-de-perto.jpg`.

```js
import { criaProtagonista } from './protagonista.js';  import { Atuacao } from './ator.js';
const ela = await criaProtagonista('ela', { jogo: { lit, U, ENVU, LAMP, LEDG }, chuva, suor, tempo });   // jogo: tudo do shared.js; os outros são { value }
cena.add(ela);  ela.position.y = 1.545;                                    // a origem é o meio dos olhos, em metros
const ator = new Atuacao(ela);  ator.toca('ouvindo');                      // repouso, ouvindo, desconfiando, riso, cansado
ator.passo(dt);  ela.userData.sombra.passo(renderer, U.sunDir.value, centroDaCabeca);       // a cada quadro, antes de desenhar
```
- Partes: `cabeca` (com as duas lâminas de pálpebra), `camisa`, `olho`, `umido` (carúncula, lágrima, dentes, gengiva, língua e fundo da boca; `_BOCA` diz o que gira com o queixo), `cabelo`, `pelo` (sobrancelha, cílio, barba). Seis chamadas, mais cinco no mapa de sombra de perto.
- `<nome>_expr.bin`: 12 expressões, somadas no vértice. Pesos em `userData.vida.uExpr`, na ordem de `EXPR` em `ator.js`. Piscada em `uPis`, olhar em `uOlhar`, cabeça em `uCab`, respiração em `uResp`.
- `fio.js`: cabelo e pelo com a luz feita por vértice.
- Triângulos: ela 160 mil, ele 191 mil. Texturas: cor e relevo de 4096, `_pele` de 1024 e a folha de fios de 2048, comum aos dois.
- Precisa de MSAA 4x: o cabelo usa alpha-to-coverage.
- Custo: `await __casal.mede()` no console de `casal.html?prova`.
- **Importe o `luz.js` com a mesma versão que o `shared.js` usa**, senão a noite fica sem poste (veja o começo de `casal.html`).
- A pele usa `pele-17h03.js`, cópia de Materiais: a versão de 19h12 derruba a RTX 2060.
- A sombra de contato da Luz precisa ficar desligada a menos de 1,6 m (veja `casal.html`).
- Ainda **sem osso**: é cabeça e ombro. Sem níveis de distância.

Refazer, em `escultura/`: `rosto.py` (escultura) → `assa.py` (texturas) → `monta.py` (cabelo, olho, camiseta, GLB) → `../../letreiros/ferramentas/assa_pele.py`. Menos de dois minutos por pessoa.

# Mãos (versão 0, com osso, sem textura)
`ela_maos.glb` e `ele_maos.glb`: antebraço e mão, esquerda e direita, 14 mil triângulos cada. Ver: `maos.html`.
- Ossos: `Bip01 L Forearm > Hand > Finger0, 01, 02` (polegar) e `Finger1..4` com `11, 12`, `21, 22`... Os mesmos nomes do Biped; direita com `R`.
- Eixos: X ao longo do osso, Y para a palma, Z dobra. **Giro positivo em Z fecha**, nas duas mãos, inclusive o polegar.
- O repouso é a mão aberta da escultura, não o da Rocketbox. O comprimento dos ossos também muda: o nó do dedo está onde ele fica de verdade (na Rocketbox ele cai uns 2 cm para a ponta).
- `criaMaos(nome).capsulas[osso] = { comprimento, raio, polpa }`, em metros. `polpa` é a distância do osso até a pele do lado da palma.
- `mao.js` tem `poeMao(m, 'L', 'punho', k)` e seis poses de prova.
