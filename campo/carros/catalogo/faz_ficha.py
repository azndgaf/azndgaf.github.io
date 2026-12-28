"""Monta um carro com a ficha de acabamentos.py, sem mexer nos arquivos do ateliê.
Uso, de dentro de campo/carros:  python3 catalogo/faz_ficha.py ID   (grava /tmp/ID.npz, igual ao faz.py)"""
import os,sys,runpy
A=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0]=[os.path.join(A,'catalogo'),A]          # o catálogo vem antes: existe uma cópia antiga em campo/carros/acabamentos.py; os.chdir(A)
import especiais,acabamentos; especiais.ESP.update(acabamentos.ESP); sys.argv=['faz.py',sys.argv[1]]; runpy.run_path('faz.py',run_name='__main__')
