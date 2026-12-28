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
| Raios da liga | `tor-terceirao` | raio liso | a 50 cm os raios da roda aparecem ondulados | em `roda`, tipo liga: `relevo` com passo .0065 não acompanha a borda de 6 mm. Passo .003 na borda do raio |
| Barra dourada | `bijuteria` | 14 mm só entre as lanternas | nada | o mesmo `frisos_t` e o mesmo `dourado` |
| Calota de argolas | `bijuteria`, `421` | seis argolas de 80 mm; cinco luas | recortes em trapézio | `calota` aceitar `furo='argola'` ou `'lua'` |

## Defeitos de base, com conserto testado

| Arquivo | Defeito | Conserto |
|---|---|---|
| `cofre.py` | a parede interna do para-lama entra no farol; a 50 cm aparece uma chapa pintada atravessando o copo, em todo hatch, inclusive no `tor-quintal` pronto | `cofre-farol.diff` |
| `interior.py` | as chapas da banheira atravessam a roda em carro estreito | `banheira.diff` |
| `projeto.py` | a roda não lê a bitola da ficha | `bitolas.md` |

Aplicar, da raiz do repositório: `git apply campo/carros/catalogo/pedidos/banheira.diff campo/carros/catalogo/pedidos/cofre-farol.diff`
