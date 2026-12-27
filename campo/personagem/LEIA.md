# Protótipo da criação de personagem (27/12, 20:50)

Abrir `index.html` por um servidor (usa three r160 do jsdelivr). Arrastar uma parte do rosto muda a forma na hora; a roda do mouse muda o tamanho; arrastar o fundo gira.

- **Origem**: malha base e formas do repositório `makehumancommunity/makehuman`, que declara os materiais em CC0 (`LICENSE.ASSETS.md`). Nada de pele, cabelo ou roupa deles: as cópias que achei traziam AGPL. Pele, olhos, cílios, sobrancelha, cabelo, barba e roupa são calculados aqui, nossos.
- `extrai.py`: recorta o busto (5.471 vértices), monta a matriz de subdivisão de Catmull-Clark (21.767 vértices, 43 mil triângulos), junta 80 controles de rosto (cada um para mais e para menos) e as formas de sexo, idade, origem, peso e músculo, calcula a sombra de contato e grava `rosto-dados.js` (4 MB, comprime bem).
- `rosto.js`: soma as formas e subdivide na CPU em cerca de 4,5 ms (medido aqui), pele com poros, linhas, sardas, pintas, olheira, corado, brilho e fio de barba no shader; fios de cabelo e barba por instância presos à pele por coordenadas baricêntricas.
- Estado inteiro em `PJ.S` (um JSON pequeno): é o que o jogo salva.

## Falta para virar o personagem do jogo
Corpo inteiro com esqueleto (a mesma malha tem o corpo todo), dentes e boca que abre para falar, roupa por peça com tecido, cabelo mais leve para andar na rua (assar em cartões), cabelo longo respeitando os ombros, sombra do cabelo na testa.
