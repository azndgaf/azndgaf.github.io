# Ipê, roxo, amarelo e branco (30/12)
Dois portes: `adulto` (9,6 m) e `novo` (5,6 m). Tronco reto, forquilha alta, pouco ramo; floresce **sem folha nenhuma**. Metros, +Y cima, zero no pé do tronco.

| Arquivo | À vista | Usar |
|---|---|---|
| `ipe-<porte>-l0.gltf` | adulto em flor ~700 mil triângulos, em folha ~180 mil | até 18 m, com Nanite |
| `-l1` | adulto 11 a 16 mil | 18 a 60 m |
| `-l2` | 64 | longe |
| `ipe-tapetes.gltf` | 2 cada | tapete de 1 m para espalhar: roxo, amarelo, branco, folha |
| `ipe-flor-caida.gltf` | 960 cada | a flor que fica a um palmo do olho: nova, meia, murcha |

**Roupa:** mostre `madeira` e **uma** só: `folhas_verao`, `folhas_outono` ou `flor`. `vagens` por algumas semanas depois da flor.
**Cor da flor:** no `-l0` e na flor caída, é a textura `T_ipe_flor_<roxo|amarelo|branco>_cor.jpg` no material `M_flor_roxo`. No `-l1` e no `-l2`, um nó por cor.
**Quando:** roxo em junho e julho; amarelo em agosto e setembro; branco em setembro e outubro. Dura de 4 dias a 2 semanas. Sugestão: 15% das flores no chão por dia de jogo.

**Materiais:** `M_folha` com recorte 0,4, dois lados, **Two Sided Foliage**, com `T_ipe_folha_luz.jpg` na cor que atravessa. `M_flor` também de dois lados, com a própria cor atravessando (0,4). Ligar à mão: o glTF não leva. Relevo OpenGL: inverta o verde.
**Vento** na UV 1 e na UV 2, igual à sibipiruna: verga, fase, tremor, sombra da copa.

**Conferido no Blender, pelos próprios `.gltf`:** três cores, folha contra o sol, três níveis em fila, flor no chão a 20 cm. **Não vi na Unreal**, não medi custo, não animei o vento.
**Fraco:** a flor da copa tem 40 triângulos e quebra em quina a menos de 50 cm; ali use a caída. Galho cruza galho em alguns pontos da copa; não medi. Não tem calçada levantada própria.

**Fonte:** `../fonte/ipe_folhas.py`, `casca.py` (com `ARV_PRE=T_ipe_ ARV_SAIDA=/tmp/ipe/`), `ipe.py longe`, `ipe.py junta`, `prova.py`. Tudo nosso, nada baixado. Folha de 5 a 7 folíolos: Embrapa, Espécies Arbóreas Brasileiras, vol. 1, ipê-amarelo. Épocas: `ESTACOES.md`.
