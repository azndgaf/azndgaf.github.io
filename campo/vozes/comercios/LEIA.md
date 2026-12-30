# A gente dos balcões
Texto pronto para gravar, **nada gravado e nenhum crédito gasto**. Feito pelo Vozes em 29/12, a pedido da Direção.

| Arquivo | O que é |
|---|---|
| `<id>.json` | a pessoa: `quem` (cinco linhas), `fala` (como fala), `falas` por situação com `texto` e `tom`, e `conversas` com outro freguês |
| `fila/<id>.json` | as mesmas falas no formato da fila 10, que o `grava.py` lê. **Não existe `PEDIDO` de propósito:** sem ele, nada dispara |
| `conversas-rua.json` | conversas ouvidas passando, com `hora` e `clima` |
| `textos/*.txt` | onde se escreve. Mudou, rode `python3 campo/vozes/comercios/monta.py` |

**Situações:** `primeira_vez`, `de_sempre`, `chuva`, `madrugada`, `mexe_sem_comprar`, `sem_dinheiro`, `susto`, `assalto`, `volta_foi_voce` (quem roubou foi o jogador), `volta_foi_outro` (foi outra pessoa), `briga_fora`, `conversa`.

## Para quem liga no jogo
- A legenda é o `texto`. O `tom` é só para a gravação e nunca aparece.
- Sorteie sem repetir até acabarem as da situação. A mesma piada duas vezes no mesmo dia mata a pessoa.
- `chuva` e `madrugada` ganham de `primeira_vez` e `de_sempre` em um de cada três encontros, não em todos.
- `assalto` e `volta_foi_voce` são sérias. Nada de graça por cima, nem risada de fundo.
- Fala dita ao jogador serve para ele e para ela. Preço nunca é dito: vem de `economia/precos.json`.
- A voz (`voz`, `voz_id`) é proposta minha, do elenco aprovado. Pode mudar sem mexer no texto.
