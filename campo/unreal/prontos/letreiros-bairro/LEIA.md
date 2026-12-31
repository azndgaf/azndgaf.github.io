# Letreiro "chegou no bairro" na Unreal (Direção, 31/12, 12h35)
Ideia e desenho em `marca/bairros/`. O Victor aprova ali; aqui é só levar para o jogo. **Nada disto foi aberto na Unreal ainda.**

| Arquivo | O que é |
|---|---|
| `zonas-8m.png` + `zonas.json` | que letreiro toca em cada lugar do mapa: um número por pixel de 8 m. 0 = nada (mar, serra, ilhota); 1 a 22 = bairro. Faria Lima, Augusta e Brás são faixas dentro dos vizinhos |
| `../../cpp/Bairro.h` | **quando** toca. Prova em `cpp/prova/bairro.cpp`, 0 falhas |
| `teste-paulista-60fps.zip` | só para testar o caminho: 276 imagens de 1024 x 470 com fundo transparente, 60 por segundo. **Não é a versão final** |

## A regra (já dentro do `Bairro.h`)
- Menu, "Nome do bairro ao chegar": **Só na primeira vez** (padrão), **Sempre**, **Nunca**.
- Conta como entrada depois de 40 m para dentro ou 6 s parado. Raspar na divisa não dispara.
- Em perseguição, tiro, cena ou menu, espera; toca 4 s depois que acalma. Se nesse tempo ele já saiu do bairro, desiste.
- `Sempre`: a primeira visita toca inteira, as outras na versão curta, e o mesmo bairro espera 3 minutos.
- `Descobertos` (um número só) vai no arquivo salvo e acende o bairro no mapa.

## Como a imagem chega
A página não roda na Unreal. Cada letreiro vira **vídeo Bink com transparência**: o plugin já vem com a Unreal (ligue em Plugins, "Bink"), e o conversor é o `Engine/Binaries/ThirdParty/Bink/Bink2ForUnreal.exe`. Usuários relatam que ele guarda a transparência; **confirme com o arquivo de teste antes de qualquer coisa**.
1. Converta o teste, com o canal alfa ligado. Ponha em `Content/Movies/Bairros/`.
2. Widget no alto, no centro: **27% da largura da tela, no máximo 430 px em 1080p**, 4,6% abaixo da borda. O desenho ocupa 80% da largura do vídeo.
3. Toca uma vez, segura o último quadro até completar 5,5 s, e sai em 0,65 s: sobe 8 px, desfoca de leve e some. A saída é do widget, não do vídeo.
4. Versão curta: entra no segundo 70% do vídeo com 0,25 s de transparência e sai 1,5 s depois.
5. Confira: borda sem franja escura (alfa reto ou multiplicado, os dois lados iguais), cor igual à da página, e **zero engasgo ao carregar dirigindo a 120 por hora**. Carregue o bairro vizinho quando faltar 150 m para a divisa.
Se o Bink não segurar a transparência: folha de quadros em textura, um bairro na memória por vez.

## Falta
- Passada do Designer de Interiores e o ok do Victor em cada um. **Só depois a Direção grava os 22 de uma vez** (`marca/bairros/fonte/grava.py`, uns 2 minutos cada).
- O som de cada um. Mooca com `Tatuapé` separado, se o Victor quiser.
