# Ipê, roxo, amarelo e branco (30/12, segunda versão)
Refeito a pedido da Direção: tronco torto que bifurca aos poucos, em alturas diferentes; copa irregular, falha de um lado, com um galho que sobra; cacho cheio só na ponta, com céu entre um e outro. Dois portes: `adulto` (9,8 m) e `novo` (5 m). Floresce **sem folha nenhuma**. Metros, +Y cima, zero no pé do tronco.

| Arquivo | À vista | Usar |
|---|---|---|
| `ipe-<porte>-l0.gltf` | adulto em flor ~660 mil triângulos, em folha ~90 mil | até 18 m, com Nanite |
| `-l1` | adulto em flor ~22 mil | 18 a 60 m |
| `-l2` | 64 | longe |
| `ipe-tapete-perto.gltf` | dois tapetes de 1 m com flor em volume, 274 e 175 mil | só no pé da árvore onde se anda, com Nanite |
| `ipe-tapetes.gltf` | 2 cada | de 6 m para longe: foto de cima do mesmo tapete, três cores, e um de folha seca |
| `ipe-flor-caida.gltf` | 8 flores, ~1.800 cada | espalhar solta: nova, deitada, mole, dobrada, amassada, pisada, pétala, rasgada |

**Roupa:** mostre `madeira` e **uma** só: `folhas_verao`, `folhas_outono` ou `flor`. `vagens` depois da flor.
**Cor:** no `-l0`, troque `T_ipe_flor_<roxo|amarelo|branco>_cor.jpg` em `M_flor_roxo`; na flor caída, `T_ipe_caida_<cor>_cor.jpg` em `M_caida_roxo`. No `-l1` e no `-l2`, um nó por cor.
**Quando:** roxo em junho e julho; amarelo em agosto e setembro; branco em setembro e outubro. De 4 dias a 2 semanas.

**Materiais:** folha, flor e flor caída são de dois lados e deixam a luz passar (**Two Sided Foliage**): na folha, `T_ipe_folha_luz.jpg`; nas flores, a própria cor, perto de metade. Ligar à mão: o glTF não leva. Relevo OpenGL: inverta o verde.
**Vento** na UV 1 e na UV 2, igual à sibipiruna.

**Conferido no Blender, pelos próprios `.gltf`:** frente e lado, copa de perto, amarelo, verão, três níveis em fila, chão a 20 cm e a 1 m. **Não vi na Unreal**, não medi custo, não animei o vento.
**Fraco:** a flor da copa tem 40 triângulos e quebra em quina a menos de 50 cm. Só há um desenho de adulto: gire e varie a escala. No tapete de perto, uma flor pode entrar na outra; não medi.

**Fonte:** `../fonte/ipe_folhas.py`, `casca.py` (com `ARV_PRE=T_ipe_ ARV_SAIDA=/tmp/ipe/`), `ipe.py longe`, `ipe.py junta`, `prova.py`. Tudo nosso. Folha: Embrapa, Espécies Arbóreas Brasileiras, vol. 1. Épocas: `ESTACOES.md`.
