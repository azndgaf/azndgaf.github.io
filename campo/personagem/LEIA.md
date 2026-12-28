# Gente (v10)
| Página | O que é |
|---|---|
| `junto.html` | Cena 4: anda, para, olha e fala. `?p=1` abre o Nelson |
| `rua.html` | 60 pessoas andando, com quadros por segundo no canto. `?n=30`, `?luz=noite` |
| `index.html` | Criador. Ainda na pose do esqueleto e com a roupa antiga |
| `prova/duas-pessoas.jpg` | Marina e Nelson no navegador e no Cycles |

## Pôr no jogo
```js
import { vestePessoa, chuva } from 'campo/personagem/jogo.js';
import { Vida, preparaFala } from 'campo/personagem/vida.js';
const base = 'campo/personagem/pessoas/marina/', g = await loader.loadAsync(base + 'marina-l0.glb');
vestePessoa(g.scene, base, 'marina');           // quatro materiais: cabeca, corpo, roupa, cabelo
const v = new Vida(g.scene, { semente: 1 });
ator.anda(dt, no); v.passo(dt, { mira, vento }); // sempre depois do Ator
v.fala(preparaFala(som, texto, letras), relogio); // letras: [[segundo, 'a'], ...], opcional
chuva.value = .8;                                // molha todo mundo
```
Níveis: L0 até uns 6 m, L1 até 9, L2 até 24, L3 depois. Só Marina e Nelson têm L0. `lista.json` traz os 13 nomes.

O material do cabelo não pode escrever alfa na tela: use o de `jogo.js` (mistura própria), senão o fundo aparece no fio.

## Refazer
Na pasta `fabrica`: `registra.py`, `monta.py`, `pele.py 2048`, `fios.py`, `empacota.py`, `roupa.py` (peças de todo mundo), `medidas.py` (calibra o corpo), `tecido.py marina camiseta jeans` (roupa simulada no corpo da pessoa), `teste/lote.py [nomes]` (GLBs), `teste/ciclo.py` (Cycles; precisa de `pip install bpy`).
Os `.c` são compilados em `.so`, com o comando no topo de cada script ou `gcc -O3 -march=native -ffast-math -shared -fPIC`.

A história das versões antigas está em `antigo/`.
