# Luz do jogo
| Arquivo | Faz |
|---|---|
| `luz.js` | porta de entrada: o jogo só fala com ele |
| `ceu.js`, `astro.js` | ar, sol, lua, estrelas, nuvens e a sombra delas |
| `sombra.js` | sombra do sol em 4 mapas parados e 1 do que anda |
| `rebatida.js` | sondas de luz indireta; oclusão, contato e reflexo de tela |
| `noite.js` | postes, vitrines, faróis e giroflex em grade |
| `cor.js` | exposição, curva, realce, grão, raios de sol |
| `mapa.js`, `base.js` | mapa de alturas da cidade; qualidades e relógio da placa |
| `ligar.mjs` | liga tudo no jogo | 
| `teste/estabilidade.mjs` | reprova a versão se a luz bugar |
| `ver.html` | o jogo com controle de hora, clima e qualidade |

## Ligar (dev)
```bash
node campo/luz/ligar.mjs paulista --ver     # só confere se os trechos existem
node campo/luz/ligar.mjs paulista           # copia para paulista/js/luz/ e faz 43 trocas em 7 arquivos
node campo/luz/teste/estabilidade.mjs --dir=. --npm=pasta/node_modules --q=med --rapido   # cerca de 10 min em 2 núcleos sem placa
```
Se a versão mudou um trecho, o script diz qual e **não grava nada**. Rode uma vez só por cópia. `shadow.js` deixa de ser usado.

**Contrato:** materiais novos recebem luz usando o `LAMP` do `shared.js` (nomes antigos valem) e estas funções: `sunShadow(ponto, normal)`, `ambiente(ponto, normal)` e `lampLight(ponto, normal)`. Custa 4 leitores de textura; o limite do WebGL2 é 16 por material.
- Malha que anda: `userData.part = 'carros'` ou `'pedestres'`, ou `userData.vivo = true`. Shader próprio no vértice precisa de `userData.matSombra`.
- Luz que anda: ponha em `luz.vivas` a cada quadro (`farol(...)`, `giroflex(x, y, z, t)`).
- Mudou a cidade (bloco novo): `luz.assa()`.
- Teleporte ou troca seca de hora: `luz.agora()`.
- Área coberta hoje: x de -360 a 960, z de -160 a 80 (`area` no construtor). Fora dela há sol, céu e sombra, mas sem poste nem sonda.

## O que é aproximação
**Traçado de raio pela placa de vídeo não existe no navegador** (nem WebGL2 nem WebGPU dão acesso). O que há aqui:
- **Sondas:** raios de verdade, mas traçados na CPU, aos poucos, contra um mapa de alturas de 1 m. Não conhecem cor de parede nem objeto pequeno; o segundo rebatimento em diante é estimado.
- **Oclusão, contato e reflexo de tela:** só enxergam o que está na imagem. Nada vem do quadro anterior, por isso não há fantasma.
- **Asfalto molhado:** continua sendo o espelho plano do dev, que é melhor que reflexo de tela.
- **Nuvens:** volume de verdade, desenhado no domo do céu, um pedaço por quadro. Não dá para voar por dentro.
- **Parede da luz de poste:** decidida na altura do peito (3 m), em 64 direções. Marquise deixa passar.
- **Lua:** aparece no lugar e na fase certos, mas não ilumina a rua: o clarão da cidade é muito mais forte.
