# Farmácia Anchieta, o enxoval
Metros, Y para cima, frente do produto para +Z, pivô no meio da peça, tudo no zero. Normal em **OpenGL**; `_orm`: R oclusão, G rugosidade, B metal. Tudo seco. As fotos saíram só destes arquivos, no Blender. **Não abri na Unreal.**

| Arquivo | O que é |
|---|---|
| `solto_farmacia.gltf` | 109 malhas: 43 embalagens, a caneta fora da caixa, sacola, 43 etiquetas de preço, 4 cartazes, 6 testeiras, 6 placas, 3 crachás, bordado do jaleco e costas da camiseta |
| `letreiro_farmacia.gltf` | letreiro 3,60 × 0,62 m, origem no meio, costas em z = 0, e a bandeira de duas faces. `M_fa_letreiro_acrilico`, `_coral` e `_agua` acendem |
| `enxoval.json` | por malha: nome, medida, massa, colisão, triângulos, `preco_id`, `primeira_volta`. Em `exemplo_gondola`, 2.348 unidades já no lugar, em três módulos de 1 m |
| `T_fa_*` | cinco folhas: quatro com cor em 4K e uma em 2K; normal e orm na metade |

- **Primeira volta:** a ordem caiu para vinte embalagens quando as 43 já estavam prontas. As vinte estão com `primeira_volta: true`; o resto pode esperar.
- **Balcão, com chave:** `ziper` e `caneta-ziper` na geladeira, com `casa-placa-geladeira` na porta.
- **Uniforme:** é estampa, não roupa. `bordado` vai no peito esquerdo do jaleco branco; `camiseta-costas`, na camiseta petróleo `#0B4F6C`. Quem veste é Gente.
- **Vidro:** só o xarope (`M_fa_frascos_vidro`), translúcido, sem Nanite.
- **Cores da casa:** petróleo `#0B4F6C`, gelo `#E8F4F2`, coral `#F0694B`, água `#A9D6DB`. Selo: um A com curativo no lugar da barra, sem cruz.

## Falta
- **Preço:** só cinco embalagens têm preço pesquisado em `precos.json`. As outras dizem "preço no balcão"; não inventei número.
- **Horário** da placa (7h às 23h, domingo 8h às 20h) e os nomes Dona Neide, Wesley e Rosângela são proposta minha. Interiores 3 pode mudar.
- **Prateleira no aperto:** em um trecho da gôndola de exemplo as peças quase se tocam. Não medi se alguma entra na outra.
- **Nomes:** procurei alguns (Tira-Zica, Cabeça Fria, Costas Quentes, Trânsito Livre, Farmácia Anchieta) e não achei igual. **Os outros não foram conferidos.** Zíper foi escolhido para não lembrar os nomes de caneta que existem. Nada disso é registro de marca.
- O móvel da foto é só cenário e não vem junto.

Letras OFL, em `campo/marca/letras/`. Refazer: `gera/` (`artes.py farmacia`, `sinal_farmacia.py`, `gera_farmacia.py`, `letreiro_farmacia.py`, `loja_prova.py`).
