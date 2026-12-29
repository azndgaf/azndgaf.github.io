# Canto da Quitanda, no Blender
Tudo é modelado por fórmula, sem baixar modelo nem textura. Quina nenhuma é viva. As letras dos cartazes são OFL, do Google Fonts: Caveat Brush, Gochi Hand e Reenie Beanie (ponha os `.ttf` em `/tmp/c`).

1. `python3 papel.py`: cartazes, caderno, calendário, mostrador, retrato.
2. `python3 canto.py fisica`: solta as frutas nos caixotes e grava onde pararam (`/tmp/c/frutas.json`; o canto-1).
3. `python3 canto.py foto SAIDA.png 1500 130 [barro] [laranja|azulejo|balcao|uva|saco|reboco]`
4. `python3 acaba.py ENTRA SAI`: brilho, borda mais escura e grão, como numa foto.

`base.py` tem as ferramentas de modelar, `frutas.py` as frutas (variam por peça).

**Para a Unreal ainda falta:** os materiais são nós do Blender e precisam ser assados em textura; a contagem precisa descer.

# A loja inteira
Entrega em `campo/unreal/prontos/quitanda/`. Ordem, tudo em `/tmp/c`:
1. `papel.py`; 2. `solta.py ZONA` (canto, ilha_frente, ilha_fundo, esquerda, vitrine, sacos, monte; as da entrega estão em `fisica/`); 3. `loja.py monta`; 4. `confere.py conserta` (nada atravessa nada); 5. `assa.py CONJUNTO...` (um de 4K por vez: 8 GB de memória não aguentam dois); 6. `exporta.py`; 7. `prova.py SAIDA% LARGURA AMOSTRAS porta,caixa,rua,sorteio [barro]`.
Mudou só posição? Refaça 3, 4 e 6. Mudou a malha? Asse o conjunto dela de novo. `planta.py` diz onde fica cada caixote; `mais.py` tem verdura e embalagem.
