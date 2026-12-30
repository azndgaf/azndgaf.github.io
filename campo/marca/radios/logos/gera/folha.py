import sys, importlib; from traco import *
from PIL import Image
def folha(nome,saida,cols=2):
    M=importlib.import_module(nome); cw,ch=900,430; n=len(M.TODOS); R=(n+cols-1)//cols
    F=Folha(cw*cols,ch*R,'#efece4')
    for i,f in enumerate(M.TODOS):
        x,y=i%cols*cw,i//cols*ch; L=encaixa(f(),x+70,y+40,cw-130,ch-80)
        for g in L: F.poe(g,'#17150f')
        F.poe(mv(num(i+1,4.5),x+22,y+22,.7),'#c8341c')
    Image.fromarray(F.np()).convert('RGB').save(saida,quality=90)
if __name__=='__main__': folha(*sys.argv[1:3])
