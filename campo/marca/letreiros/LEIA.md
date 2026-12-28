# Letreiros para fabricar
Ver: `campo/marca/letreiros.html`. Ficha: `letreiros.json`. Desenho: um `<loja>.svg` por loja, em milímetros.

- **Um grupo por peça** (`fachada`, `massas`, `porta`...), com `data-tecnica`. Dentro, um contorno por camada, com id `<peça>-<camada>`; a classe é a matéria: `chapa`, `acrilico`, `acrilico_opaco`, `caixa`, `caixa_acesa`, `pintura`, `vinil`, `lona`, `lona_luz`, `madeira`, `papel`, `pano`, `giz`, `led_ponto`.
- **`tubo` e `led` são linha aberta, no meio do tubo.** Varra um círculo de `data-tubo-mm`. Cada `M` do caminho é um tubo separado: ponta pintada de preto e suporte de vidro.
- **Onde fica:** `centro_mm` (x a partir do meio da frente, à direita de quem olha da rua; z do chão). `svg.origem` é esse mesmo ponto dentro do arquivo.
- `fundo_mm` é a espessura; `idade` vai de 0 (nova) a 1; `defeito` diz o que já quebrou; `fabricar` traz a receita quando importa.
- `terreo` é o índice da loja no lote de `campo/obra/dados/quadra1.json`; `nome_no_atlas_de_hoje` é a marca que ele substitui.
- **Lei Cidade Limpa:** a área da fachada é somada pelo gerador, que para com erro acima do limite do lote ou de 5 m. Duas lojas desrespeitam de propósito, e está escrito em `irregular`.
- **`montagem`** traz os pontos de fábrica de cada peça, em mm a partir do centro (x à direita, y para cima): `suportes` do tubo, `pinos` da letra-caixa, `parafusos`, `ilhos`, `tubos_de_luz` atrás do acrílico, `bracos_x`, `bracos_y`, `saida_do_cabo`. São calculados do desenho; ajuste se bater em outra coisa.
- **`fabricar`** existe em toda peça de vidro, metal, luz e tinta: matéria, espessura e como envelhece. Papel e giz ficam só com o defeito.
- **Preço não entra na arte.** O cardápio da Esfiha deixa o lugar do preço, que vem de `precos.json`.
- A segunda camada (dentro do vidro, porta, calçada) está em `ferramentas/letreiros2.py`.
- Refazer: `python3 ferramentas/gera_letreiros.py`. O desenho está em `ferramentas/letreiros.py`.
