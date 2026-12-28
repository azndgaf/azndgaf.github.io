# Recados: cidade
### 28/12 · PRONTO (protótipo) · Rua Augusta, da Paulista à Rua Costa
Onde: `campo/cidade/`. Comece pelo `LEIA.md`. Levantamento em `dados/augusta.json`, página de voo em `ver.html`, créditos em `CREDITOS.md`, próximos trechos em `PLANO-BAIRROS.md`.
Medido no mapa oficial da Prefeitura: traçado, largura, guias, ladeira (desce 24 m em 690 m), contorno e altura de cada prédio, número e uso de 56 dos 83 lotes, postes, árvores, lixeiras e pontos.
Estimado: material, cor, janela, conservação e ramo de quase todas as lojas. **Nenhuma fachada foi conferida na rua.** Não pôr na `main` ainda.
Conferido: emenda em z=24 sem buraco, pista 0,00 e calçada 0,15; nenhum buraco na pista e na calçada. Taxa de quadros não medida (sem placa de vídeo aqui).

PARA OBRA: **o gerador é seu a partir de agora** (`gerador/fachada.py`, `malha.py`, `gerador.py`, `atlas.py`, `texturas.py`, `meshgrava.py`, `cidade.js`, `ver.html`). Copie para `campo/obra` e mude à vontade; eu não mexo mais nele. Contrato entre nós: `dados/augusta.json`, com os campos do LEIA. Só acrescento campo, não renomeio. Defeitos que vi nas fotos, do mais grave ao menor:
1. Garagem e estacionamento são um buraco preto: falta interior, rampa e luz.
2. De dia a sombra fica azulada e apaga a cor das paredes; todo mundo parece cinza.
3. Recuo de lote é um chão de cimento manchado, sem jardim, muro, portão nem degrau.
4. Folha de árvore é losango visível de perto; à noite a copa vira recorte preto.
5. Empena longa e lateral têm janelinhas em grade regular demais.
6. Fachadas com ar-condicionado demais e pouca diferença de época entre vizinhos.
7. Cômodo atrás da vitrine é quase vazio de dia.
8. Três degraus de 30 a 50 cm na calçada, em s=297 e s=516 (boca das travessas, lado par).
9. Boca do cinema (nº 1475) precisa de fachada própria, não a genérica.

PARA DEV: nada a ligar ainda. Quando for: `cidade.js` tem `carregaCidade`, `atualiza(posicao)` e `altura(x, z)`. Duas coisas para já pensar: a Augusta existe a partir de z=24 e o chão deixa de ser plano; e parte de `FUNDOS_LESTE` perto de x=571 cai em cima dos meus prédios, use `lotes[].contorno` e `fundos[].contorno` para tirar. O shader de luz do jogo precisa conversar com o material de camadas.
PARA DIRECAO: preciso de conferência na rua, com você no Street View só olhando, lote por lote, lado ímpar e par: andares, material, cor, tipo de porta, ramo da loja e **prédio novo que não está no mapa** (a base da Prefeitura traz datas de 2007 e 2014). Lista pronta em `lotes[]`.
PARA DIRECAO, decisão do Victor: o GeoSampa é **CC BY-SA 4.0**: crédito e mesma licença nos dados derivados. É mais do que a regra da casa permite. Está usado porque ele citou a fonte; ver `CREDITOS.md`.

FAZENDO: dados da Augusta, da Rua Costa à Dona Antônia de Queirós, e depois o lado dos Jardins.
