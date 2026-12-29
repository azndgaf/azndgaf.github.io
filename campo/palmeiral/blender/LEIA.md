# Como refazer a casa
Precisa de `bpy` 5.3, scipy, opencv e `rsvg-convert`. Trabalha em `/tmp/p`. Ordem:
1. `papel.py` (conta, rótulo, tecidos) e `jogo_tv.py` (o jogo da TV, em 3D); 2. `casa.py monta`; 3. `confere.py` (**tem de dar zero**); 4. `assa.py CONJUNTO`, um por vez; 5. `exporta.py`; 6. `prova.py SAIDA% LARGURA AMOSTRAS antes|depois porta,sofa,sorteio [barro] [abertas]`.
Rascunho rápido, sem assar: `casa.py foto SAIDA% 560 14 antes porta,mesa`.
Mudou só posição? 2, 3 e 5. Mudou a malha? Asse o conjunto dela de novo.
`fixas.py` tem a casca e os móveis; `soltas.py`, o que se pega e quando aparece; `oficina.py`, formas, pano e materiais. `base.py` e `acaba.py` vieram do Interiores 1.
