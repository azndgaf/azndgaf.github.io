# Matéria do rádio, primeiro o do Tor Quintal
Medidas, arte e marca (Maritaca) são da **Marca**, em `campo/marca/radios/tor-quintal/`. A forma do aparelho é do **Dano**: aqui está a matéria para vestir por cima. Fotos em `fotos/`, a 20 e a 70 cm, de frente e a 40 graus. Provado no Blender, numa frente de prova. **Não montei no carro, não abri na Unreal, não medi na RTX.**

| Arquivo | O que é |
|---|---|
| `visor_camadas.gltf` | três folhas em metros: `luz` a 3,6 mm, `cristal` a 2,4 mm, `acrilico` na frente, levemente abaulado. Zero no canto de cima à esquerda **da frente inteira**, frente em +Z |
| `M_visor_ligado`, `ligando`, `sem_memoria` | 2048 x 400. R = segmento aceso, G = segmento apagado. Tirado do `visor.js` da Marca, sem a sombra pintada: agora a sombra é do vão |
| `M_visor_luz` | luz desigual: duas lâmpadas embaixo, a da esquerda mais forte, canto de cima à direita fraco |
| `M_visor_uso` | R = duas digitais, G = risco, B = pó no canto |
| `visor.hlsl` | tudo isso numa folha só, com o vão por deslocamento. **É o que vai no jogo** |
| `T_tq_frente_*` 2048 x 1024 | frente de 178 x 50 mm, UV de 0 a 1. O normal traz tecla, fresta e moldura |
| `M_tq_frente` | R = quanto do grão de molde aparece, G = onde o dedo gastou, B = pó |
| `T_molde_normal` 1K, PNG | grão de plástico injetado, a cada 20 mm. Some com força 0,62 x `M_tq_frente.R`. **Serve a qualquer plástico preto de carro** |
| `volume.gltf`, `T_tq_volume_*` | disco serrilhado de 22 mm, pivô no centro, gira no Z. Risco verde ainda se lê |

## O que conta a história
- A tecla **3** perdeu o número: é a Sem Pressa. As setas de sintonia e o ejetar estão comendo. As outras quase não têm uso.
- Risco de chave de fenda nas duas laterais: alguém já tirou o aparelho. Unha em volta do volume.
- A fita do marido está dentro, com a etiqueta **em branco**: o que está escrito é de Interiores.

## Ligar
- **Aceso:** `Forca` 2,4 de dia e 0,95 de noite, com a exposição da prova. Ponha uma luz retangular de 118 x 23 mm, sem sombra, cor (0,17; 1,0; 0,52), fraca: é a do queixo.
- **Apagado:** `Ligado` 0. O desenho continua lá, em cinza-verde, mais visível de lado.
- **Roubado:** `M_visor_sem_memoria` com `Pisca` a 1 Hz, 60% do tempo aceso.
- **Outra estação:** `ferramenta/camadas.py` tira as camadas de qualquer modelo de cristal; troque `sempressa` pelo nome.
- **Dano:** se modelar tecla por tecla, use a mesma UV e tire a tecla do normal. A folga do buraco é 0,5 mm.

## Licença
Arte e marca do aparelho: Marca, nossas. Matéria: gerada em código. O que se lê no visor usa a fonte Chakra Petch, OFL, pela arte da Marca.
