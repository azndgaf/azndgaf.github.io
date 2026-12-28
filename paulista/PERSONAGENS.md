# O que o jogo precisa receber de cada pessoa (resposta ao recado EC, depois da v54)

O que está marcado **medido** saiu dos arquivos do jogo; **calculado** é conta minha; o resto é decisão de formato.

## 1. Ossos e pose de repouso

- 80 ossos com os nomes do Biped: `Bip01 Pelvis`, `Bip01 Spine`, `Bip01 L Thigh` etc. A lista completa, com pai, posição no mundo, rotação local e translação local de cada um, está em `tools/pessoas/repouso-homem.json` e `tools/pessoas/repouso-mulher.json` (**medido**). Para tirar de outro arquivo: `node tools/pessoas/ossos.mjs arquivo.glb saida.json`.
- Hierarquia que costuma pegar de surpresa: as coxas (`Thigh`) são filhas de `Bip01 Spine`, não de `Pelvis`; as clavículas são filhas de `Neck`.
- Metros, Y para cima, frente em +Z, esquerda da pessoa em +X, sola em Y = 0, origem no chão entre os pés. O nó `Bip01` fica acima de `Bip01 Pelvis` e não faz parte dos 80.
- Repouso em A: braço cerca de 44 graus abaixo da horizontal, palmas para dentro, tornozelos a uns 23 cm um do outro. Homem: bacia a 0,895 m e cabeça (osso) a 1,587 m. Mulher: 0,923 m e 1,522 m.
- **O ponto que decide tudo:** as animações gravam a rotação LOCAL inteira de cada osso, não a diferença. Então a rotação local de repouso de cada osso tem de ser a do json. Mude só o comprimento (translação local) para a altura e a proporção da pessoa. O caminho é: pôr a malha do MakeHuman nesta pose em A, colocar as juntas, e só então prender a pele.
- As rotações de repouso são iguais entre os homens que conferi. Da mulher para o homem mudam no máximo 14 graus, e a diferença maior está nos dedos; por isso são dois arquivos. Não comparei os 79 bonecos.
- Das animações usamos só rotações e a altura do `Bip01`. O avanço vem do jogo: a passada é calculada pela perna de cada pessoa, então altura diferente não faz o pé escorregar.

## 2. Formato

Dois arquivos por pessoa:

**`NOME.glb`, a pessoa de perto**
- Atributos: `POSITION`, `NORMAL`, `TEXCOORD_0`, `JOINTS_0`, `WEIGHTS_0` (até 4 ossos). Cor por vértice só se for usada. Tangente não precisa.
- Materiais, nesta ordem e com estes nomes: `cabeca`, `corpo`, `roupa`, `cabelo`. O cabelo com recorte (alpha test), não transparência misturada.
- Alvos de forma só na malha da cabeça: as dez expressões do `EMO`, piscar, e boca aberta. Só posição e normal, sem os vértices que não mexem (sparse).
- Dois ossos a mais, filhos de `Bip01 Head`: `Cabelo Nuca` e `Cabelo Franja`. O jogo faz a mola.
- Pele por baixo da roupa cortada da malha, não só escondida.
- Sem compressão Draco ou meshopt: eu empacoto aqui.

**Texturas em WebP, duas por parte**
- `_cor`: cor em sRGB; no cabelo e nas peças vazadas, recorte no canal alfa.
- `_det`: relevo X no vermelho, relevo Y no verde, aspereza no azul, em linear. Três informações numa imagem só, no lugar de duas imagens.
- Cabeça 1024, corpo e roupa juntos em 1024 ou 512, cabelo 512.

**`NOME_ficha.json`**: a ficha com a semente, altura em metros, sexo, idade, jeito de andar, e as cores da roupa.

**A versão leve eu faço aqui**, a partir desse glb (`tools/pessoas/leve.mjs` e `atlas.py` já fazem isso com os 69 de hoje). Não precisa mandar os degraus de longe.

## 3. Orçamento por distância

O plano da `FABRICA.md` serve com três mudanças: teto para a versão de perto, que o plano não dizia; só um pequeno arquivo na entrada; e menos memória de textura.

| Distância | Triângulos por pessoa | Quantas ao mesmo tempo | Como anda | Textura |
|---|---|---|---|---|
| até 15 m | até 26 mil no total: cabeça 12, corpo e roupa 10, cabelo 4 | 8 | esqueleto próprio, 82 ossos, expressão | cabeça 1024, corpo 512 |
| 15 a 40 m | 6 mil | cerca de 14 | esqueleto próprio | a da versão leve |
| 40 a 120 m | 1,2 mil | cerca de 30 | caminhada assada | a da versão leve |
| além de 120 m | 400 | o resto, até 90 | caminhada assada | a da versão leve |

- Total: cerca de 340 mil triângulos (**calculado**); hoje são cerca de 70 mil (**medido**). A cena que mais uso de teste tem 1,45 milhão, então iria a 1,72, dentro do limite de 2 milhões. O notebook, com 45 pessoas e 4 em detalhe máximo, fica perto de 170 mil.
- Memória na placa por pessoa de perto: 14 MB (**calculado**: duas imagens de 1024 e duas de 512, sem compressão, com os níveis menores; WebP comprime o download, não a memória da placa). Só 8 ficam carregadas: 112 MB. Hoje cada boneco de perto custa 12,6 MB e fica na memória depois de aparecer.
- Versão leve: 1 MB de textura por pessoa. A caminhada assada dos 69 de hoje ocupa 164 MB (**calculado**), porque guarda cada vértice. Com 90 pessoas diferentes eu troco para guardar só os 22 ossos do corpo, e isso cai para menos de 10 MB.
- Download: 350 KB por pessoa está bom, mas não na entrada: 24 pessoas dariam 8,4 MB, o mesmo que o jogo inteiro baixa hoje até poder jogar. Na entrada vai só a versão leve (até 60 KB); a de perto chega depois, começando por quem está mais próximo.

## O que eu testo na primeira pessoa que chegar

Mande **uma** antes das 24. Confiro nomes e rotações dos ossos, pé no chão (menos de 3 cm de escorregão por passo), ombro e joelho dobrando, e só depois peço o resto.
