# O que falta no ateliê para fechar as fichas

Os três primeiros são os pedidos pela direção em 28/12. Onde diz "nome sugerido", o nome é só proposta.

| Peça | Carro | O que a ficha pede | O que sai hoje | O que o ateliê precisa ganhar |
|---|---|---|---|---|
| **Barra dourada** | `druida` | friso de 14 mm na tampa, acima da placa | nada: não há material dourado, e `laminas` arredonda 12 mm e apaga peça de 14 mm | material `dourado` (cor 0,83 / 0,62 / 0,24, metálico 1, aspereza 0,18) e `frisos_t=[dict(z,y,alt,mat)]` (nome sugerido), varredura fina que acompanha a tampa. Materiais precisa criar o `dourado` |
| **Grade assimétrica** | `fiasco-um` | fendas mais curtas só do lado esquerdo | quatro fendas iguais | `frente` monta meia grade e `M.espelha()` copia. Precisa de `rasgos_f=[polígono (y,z)]` (nome sugerido), recortado **depois** do espelho, com fundo preto a 20 mm |
| **Moldura preta do vidro** | `fiasco-um` | faixa preta de 60 mm em volta do vidro de trás | borracha de 4 mm | `moldura_vigia=.060` (nome sugerido): em `constroi`, trocar o `.004` do `vg.buffer` e usar `plastico`; a tampa já desconta a mesma faixa |
| Furos na grade | `racha` | três furos de 24, 18 e 12 mm à esquerda do emblema | fenda curta de 40 cm atrás do emblema | o mesmo `rasgos_f`, aceitando círculo |
| Maçaneta redonda | `racha` | concha redonda de 95 mm, sem alça reta | concha quase redonda com alça reta | `macaneta(tipo='concha')`: só o buraco e uma aba em arco |
| Vinco na tampa | `tor-terceirao` | V raso na tampa | tampa lisa | `vincos_tampa`, e `painel` da tampa aceitar `linhas` |
| Lua acesa | `421` | arco de 200 graus, 9 mm, em volta do copo do farol | farol sem o arco | `arco_led=dict(ang,z,raio,ini,fim,larg)` em `farol`, com material `led` próprio |
| Barra dourada | `bijuteria` | 14 mm só entre as lanternas | nada | o mesmo `frisos_t` e o mesmo `dourado` |
| Calota de argolas | `bijuteria`, `421` | seis argolas de 80 mm; cinco luas | recortes em trapézio | `calota` aceitar `furo='argola'` ou `'lua'` |

## Consertos de base

Os de 28/12 de manhã já estão na branch. Em `atelie.diff` fica sempre só o que ainda falta aplicar: `git apply campo/carros/catalogo/pedidos/atelie.diff`. Hoje é uma mudança em `entrega.py`: a dobradiça da tampa da picape é embaixo.

## Peças de SUV e picape: `aventura`, em `hatch.py`

Desligadas por padrão; nada muda nos carros prontos.
- `c['abas']`: moldura preta das rodas (redonda ou em trapézio) e faixa de baixo, cortadas em cada emenda. A parte da porta abre com a porta.
- `c['chapas']`: chapa rente de qualquer contorno na ponta do carro: protetor prata, régua, filete, neblina. Também resolve a **barra dourada** do `druida` e da `bijuteria`; só falta o material `dourado`.
- `c['rack']`: barra de teto, simples ou dupla.
- `c['passo_tampa']`: malha mais fina na tampa traseira.
- `c['moldura_pb']`: moldura preta parafusada em volta do para-brisa.
- As chapas aceitam `furos` e também o lado do carro (`ch='l'`, pontos em x e z): é assim que o `renegociado` tem as quatro janelas da grade e o triângulo da coluna. Os "três furos na grade" do `racha` já podem sair daqui.
