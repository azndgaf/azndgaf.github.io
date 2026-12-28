# Escultura dos protagonistas
1. `gcc -O3 -march=native -ffast-math -shared -fPIC ruido.c -o /home/claude/tmp/ruido.so -lm`
2. `python3 extrai.py female` tira a cabeça e o corpo de `base/base-realista.blend`
3. `python3 ela.py 2` esculpe: marcos do rosto, volumes, prega, lábio, poro (8,2 milhões de triângulos; 0 e 1 são rascunhos)
4. `python3 argila.py ela saida.png frente tres perfil olho nariz boca orelha` fotografa em barro no Cycles

Precisa de `pip install bpy scipy`. `forma.py` e `malha.py` são da base antiga, só servem de régua.
