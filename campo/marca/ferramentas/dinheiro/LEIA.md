# Como refazer o dinheiro
1. Pasta de trabalho fora do repositório, com estes arquivos e as fotos de `campo/marca/fonte/`. O original grande fica só na memória; nada acima de 1.024 px entra aqui.
2. `masc.py` e `masc_caramelo_garoa.py` recortam os bichos e o busto. `cena.sh <nome> 48` desenha o habitat (`npm i three` em `t3/`).
3. `LETRAS=<repo>/campo/marca/letras python3 faz.py 200` grava a nota; `python3 sai.py 200` faz os cinco estados; `python3 moedas.py` faz as moedas; `python3 mao_sai.py` tira a mão do Nelson.
Os caminhos `/home/claude/...` em `sai.py`, `moedas.py` e `mao.py` são da máquina de origem: troque pelos seus.
