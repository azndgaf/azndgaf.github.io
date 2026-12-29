# Canto da Quitanda, no Blender
Tudo é modelado por fórmula, sem baixar modelo nem textura. Quina nenhuma é viva. As letras dos cartazes são OFL, do Google Fonts: Caveat Brush, Gochi Hand e Reenie Beanie (ponha os `.ttf` em `/tmp/c`).

1. `python3 papel.py`: cartazes, caderno, calendário, mostrador, retrato.
2. `python3 canto.py fisica`: solta as frutas nos caixotes e grava onde pararam (`/tmp/c/frutas.json`; a cópia da foto está em `frutas.json`).
3. `python3 canto.py foto SAIDA.png 1500 130 [barro] [laranja|azulejo|balcao|uva|saco|reboco]`
4. `python3 acaba.py ENTRA SAI`: brilho, borda mais escura e grão, como numa foto.

`base.py` tem as ferramentas de modelar, `frutas.py` as frutas (variam por peça).

**Para a Unreal ainda falta:** os materiais são nós do Blender e precisam ser assados em textura; a contagem precisa descer.
