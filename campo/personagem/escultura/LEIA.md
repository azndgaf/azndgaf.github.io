# Escultura dos protagonistas
Preparo: `pip install bpy scipy trimesh embreex opencv-python-headless`
```
gcc -O3 -march=native -ffast-math -shared -fPIC ruido.c  -o /home/claude/tmp/ruido.so -lm
gcc -O3 -march=native -ffast-math -shared -fPIC raster.c -o /home/claude/tmp/raster.so -lm
python3 extrai.py female; python3 extrai.py male        # tira a base do .blend
python3 fios.py                                          # folha de fios
python3 rosto.py ela 2   # escultura: marcos, volumes, prega, lábio, poro (8,8 milhões de triângulos; 0 e 1 são rascunho)
python3 assa.py ela      # malha leve de 62 mil e folhas de 4096
python3 monta.py ela     # cabelo, sobrancelha, cílio, barba, olho, camiseta, GLB
python3 argila.py ela saida.png frente tres perfil       # foto em barro no Cycles
```
`zonas.py`: linha do cabelo, sobrancelha, lábio e barba, usados pela cor e pelo cabelo. `forma.py` e `malha.py` são da base antiga.

Para refazer `_pele.webp`, monte antes com `SEMPALP=1 python3 monta.py ela`, rode `assa_pele.py` e monte de novo sem a variável: a lâmina da pálpebra repete o UV da pele e sujaria a folha.
