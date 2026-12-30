# Logos das rádios
## Prontos, em `finais/`
**Tabaxixe**, **Zero a Cem** e **Matadouro 666**. Cada um tem:
- `-4k.jpg`: peça cheia, 3840 x 2560
- `-uma-cor.svg` e `.png`: adesivo, carimbo, silk
- `-40px.svg`, `-40px.png` e `-80px.png`: a do painel, redesenhada, branca em fundo transparente para o visor pintar
- `-provas.jpg`: visor à noite, para-choque, camiseta e lambe-lambe

Semelhança com logo de verdade: `SEMELHANCA.md`.

## Novos, do Diretor de marcas: esperando a Direção, em `finais/`
| Logo | De onde nasce |
|---|---|
| **Paredão** (rádio) | A palavra é a parede. PARE em cima, no agudo; DÃO embaixo, no grave. Cada miolo de letra é um alto-falante |
| **Acréscimos** (Boato FM) | Adesivo de rádio de 1971. A palavra não cabe no oval, e o rabo segue até acabar a tinta, como o fôlego do Seu Gino |
| **Bola na Pista** (Teto Baixo) | O O está vazio: a bola do Kauê ainda não chegou. São oito atrasos no ar, um para cada segundo, e ela cai em cima da PISTA. Rosa e tinta do Teto Baixo |

Os mesmos arquivos dos outros: `-4k.jpg`, `-uma-cor`, `-40px`, `-80px` e `-provas.jpg`. Nenhuma fonte. Refazer: `python3 programas.py paredao 2.4 saida.jpg`, `python3 programas.py pequeno`, `python3 programas.py provas`.
**Paredão em 96,0** é só para a prova: a frequência é da Direção.

## Esperando a escolha, em `rascunhos/`
Abra `*-tres.jpg`; os dez estão em `*-os-dez.jpg`.

| Rádio | Rascunho | De onde nasce |
|---|---|---|
| **Lovezinhos** | 1 | Letra inflada; o O é o coração que pisca |
| | 5 | Chaveiro: o coração e o nome em conta de plástico |
| | **7** | O nome é o sorriso. O coração é um olho, o outro pisca |
| **Agulha Cega** | **1** | A pálpebra fechada no meio do selo; o furo do disco cai como lágrima |
| | 9 | A linha sai da agulha e escreve o nome |
| | 10 | O disco risca: a palavra pula três vezes |
| **Última Antena** | 1 | As duas palavras têm o T no mesmo lugar: um T só, que sobe até a luz |
| | **2** | As hastes vão embora para cima e para baixo; a luz é o acento do Ú |
| | 4 | Metal que não decidiu parar: uma letra escorre na outra |

Em negrito, o que eu escolheria.

---
## Primeira entrega, em rascunho
Abra `rascunhos/*-tres.jpg`. O número é o mesmo da folha `*-os-dez.jpg`.

| Rádio | Rascunho | De onde nasce |
|---|---|---|
| **Tabaxixe** | **1** | Letra que engorda para baixo, onde está o grave. O X respira, a fumaça sai da perna dele |
| | 4 | TABA em cima de XIXE, tijolo de capa de fita |
| | 7 | Letra ligada de pincel gordo, com rabo |
| **Zero a Cem** | 1 | Cresce e deita do Z ao M, com borracha no chão |
| | 2 | Letra ligada de camiseta de aerógrafo |
| | **4** | O nome é o ponteiro subindo: o M estica até o talo |
| **Matadouro 666** | **1** | O nome é a testa do boi, o M e o O viram chifre, o 666 é o focinho |
| | 2 | O nome e o avesso dele, fino, um em cima do outro. O traço grosso é o que lê |
| | 3 | Trilho de câmara fria: cada letra num gancho |

Em negrito, o que eu escolheria. **Nenhuma fonte foi usada**, nem nos números: cada letra é ponto marcado em `gera/`. Matéria feita por conta própria, sem gerador de imagem, custo zero.

Refazer, de dentro de `gera/`: `python3 peca.py matadouro 2.4 saida.jpg` (4K), `python3 pequeno.py` (uma cor e 40 px), `python3 prova.py`, `python3 materia2.py`, `python3 folha.py tabaxixe saida.jpg`, `python3 tres_tabaxixe.py`, `python3 prancha.py`. Precisa de numpy, scipy, Pillow, shapely e skia-python.
