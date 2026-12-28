# folha.png (atlas de recorte da Obra, camada 2) para o alvo.py. uso: python3 folha-obra.py PASTA
import sys,os
from PIL import Image
T=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../obra/tex/');A=Image.new('RGBA',(2048,2048),(255,255,255,255));L=lambda n,s:Image.open(T+n).resize(s)
def poe(cor,alfa,s,x,v): c=L(cor,s).convert('RGB').convert('RGBA');c.putalpha(L(alfa,s).convert('RGB').split()[0] if alfa else Image.new('L',s,255));A.paste(c,(x,2048-v-s[1]))
poe('folhas_cor.webp','folhas_alfa.webp',(1024,1024),0,1024);poe('placas.webp',None,(1024,1024),1024,1024);poe('cartazes.webp',None,(2048,720),0,304);poe('miudos_cor.webp','miudos_alfa.webp',(2048,256),0,48);A.save(sys.argv[1]+'/folha.png')
