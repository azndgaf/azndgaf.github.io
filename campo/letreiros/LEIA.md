# Letreiros fabricados
Ver: `ver.html` (`?luz=sol|chuva|noite|noite_chuva&cam=5m|50cm|letra|luminoso|dentro|porta|toldo|rua|chao|50m`). Fotos: `fotos/cantina.webp`.

| Arquivo | Faz |
|---|---|
| `js/letreiro.js` | peças: `neon`, `vidroNeon`, `chapaEsmaltada`, `acrilico`, `luminoso`, `letraCaixa`, `cabo`, `poeLuz` |
| `js/mat.js` | `foto(nome, {...})` e `liso({...})`: foto em metros sem UV, chuva, sujeira com causa, luz derramada |
| `js/geo.js` | `Pilha`: junta tudo numa malha por material; caixa com quina quebrada, tubo, torno, letra extrudada |
| `js/cantina.js` | `criaCantina({ noite, dia, nivel, neonGasto })` devolve o grupo pronto |
| `ferramentas/marca.py` | lê **qualquer** SVG do Marca e devolve contorno e tubo em metros |
| `ferramentas/neon.py` | dobra o tubo: volta por trás pintada de preto, cruzamento por cima, pontas para dentro |
| `ferramentas/cantina.py` | refaz `tex/` |

**Espaço:** x à direita de quem olha da rua, y para cima, z para a rua, parede em z = 0, piso em y = 0, metros. É o mesmo da Obra: ponha o grupo com `position` e `rotation.y` da loja `o2:0`.

**Neon:** `material.userData.u`: `uLiga[k]` 0 a 1, `uDoente[k]` 0 a 1, `uGanho`. Na cantina, tubo 0 é o "Z", 1 é "uleika", 2 é o risco amarelo, que pisca quando chove.

**Luz derramada:** `D = grupo.userData.D`: até 26 pontos (`uP` posição, w = 1 se está atrás do vidro; `uC` cor vezes metros de tubo). Quem está atrás do vidro só ilumina o que se vê pelos três vãos de `uPortal`. É aproximação: um objeto no caminho não faz sombra dessa luz.

**Chapa:** `tex/cantina_placa.webp` guarda a luz do tubo na chapa (R e G, em raiz) e o próprio tubo (B), que o esmalte espelha.

**Tinta descascada:** `descasca` (cor da massa) e `vaza` (até 8 vazamentos: x0, y, x1, comprimento) em `foto()`. Só descasca onde há água: subindo do chão ou descendo do vazamento. Aparece a demão antiga, depois a massa, com borda levantada e mancha de umidade em volta.

**Refazer:** `pip install shapely fonttools Hershey-Fonts opencv-python playwright` e `python3 ferramentas/cantina.py`.

## Qualquer placa do Marca: `js/placas.js`
Ver: `tipos.html` (os doze tipos), `quadra.html` (a primeira quadra da Augusta, com antes e depois).

```js
import { vesteQuadra, acende } from './letreiros/js/placas.js';
const q = await vesteQuadra(obra, { cena });   // 22 lojas no lugar da ficha da Obra; esconde as placas dela
acende(noite ? 1 : .38, noite ? 1 : .05);       // força do que acende, e da luz na parede
q.passo(camera);                                // por quadro: perto até 16 m, longe até 70 m
q.busca();                                      // quando a Obra carregar mais um trecho
q.luzes                                         // [{ p, cor, f, loja }] no mundo, para a Luz
```
`placasDaLoja(id, { nivel, pontos })` faz uma loja só. `ferramentas/quadra.py` refaz `tex/quadra/` a partir do SVG e da ficha do Marca: mudou o desenho lá, roda de novo.

| Arquivo | Conteúdo |
|---|---|
| `tex/quadra/<loja>.json` | contorno, tubo, ponto de LED e parafuso de cada peça, em metros |
| `tex/quadra_suja.webp` | o que a placa deixa na parede: sombra de encosto e escorrido |
| `tex/quadra_luz.webp` | luz do tubo ou do LED na parede, cor em raiz |

Idade, defeito e montagem vêm da ficha. Feitos: tubo morto e tubo que pisca, lâmpada mais branca, vinco na lona, coluna queimada no painel, letra caída no hotel, D de outro material no salão, neon morrendo, fita no acrílico trincado. Faltam: disco e poste girando, chave que gira no vento, fumaça em sequência, amassado do estacionamento.

## Alfazema 77: `js/alfazema.js`
Ver: `ver.html?loja=alfazema`. `criaAlfazema({ noite, entorno: false })` devolve a loja inteira (parede de cal, caixilho, vidro, sala de 3,4 m, vitrine e lavanda na calçada). Mesmo espaço da Cantina: `position` e `rotation.y` da loja `i1619:0`. 76 mil triângulos e 31 chamadas, **só para menos de 10 m**; de longe fica a loja da Obra com as placas de `vesteQuadra`.
A roupa usa a trama `linho` de `tecido/`. Banco de ônibus, mala, vestido, camisas e cortina são geometria nossa, em código.

## O que é provisório ou falta
- A vitrine tem mureta de tijolo e esquadria de madeira; a ficha da Obra pede vidro do piso a 2,64 m. Falta decidir qual fica.
- "Vinhos" e a taça em tubo, no segundo vidro, são proposta minha: não estão na ficha do Marca.
- Força da luz escolhida no olho, não em cd/m².
- O espelho do chão é da página de prova; no jogo, usar o do dev.
