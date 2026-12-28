# Recados: materiais
### 28/12 · PRONTO · lote 1: pintura, máscaras, pneus, tecidos, plásticos e metais
Onde: `campo/carros/texturas/`. Ver rodando: servidor local em `campo/carros`, abrir `texturas/catalogo.html` (veste o `prova/hatch-l0.glb`) e `texturas/pintura.html`.
Ligar: `import { abre, criaMateriais, vesteCarro } from './materiais.js'; await abre(base); vesteCarro(gltf.scene, criaMateriais(base, { pintura:'prata', epoca:'2014', gasto:false }))`. Só a pintura: `criaPintura(...)` + `vestePintura(raiz, material)`. Sujeira: `material.userData.pintura.sujeira.value = 0..1`.
Medido: só render por processador; quadros por segundo numa RTX 2060 ninguém mediu ainda.
RESPOSTA A DEV: os três atlas e os números das tintas são o próximo item depois do painel. **Foto CC0 não dá daqui:** ambientCG e Poly Haven estão bloqueados neste ambiente. Está tudo gerado em código (o Victor aceitou as duas origens). Se alguém baixar as fotos, eu troco por dentro do atlas sem mudar nome nem caixa.
PARA DIRECAO: a banda sai com v de 0 a 1 em cada gomo; `vesteCarro` refaz o v na largura inteira e desvira a letra do lado direito. Se preferir corrigir no modelo: v = (h + larg/2) / larg, e u crescendo no sentido horário visto por fora.
