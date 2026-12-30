"junta os tres finalistas de cada radio numa prancha, com o numero do rascunho"
import os; from traco import *; from PIL import Image
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','rascunhos')
for n,ids,cor_n in (('tabaxixe',(1,4,7),'#1d1420'),('zeroacem',(1,2,4),'#c8341c'),('matadouro',(1,2,3),'#c8341c'),('lovezinhos',(1,5,7),'#ffffff'),('agulhacega',(1,9,10),'#c4a45e'),('ultimaantena',(1,2,4),'#ff3b30')):
    ims=[Image.open(f'{R}/{n}-{i:02d}.jpg') for i in ids]; ims=[m.resize((1400,m.height*1400//m.width),Image.LANCZOS) for m in ims]
    P=Image.new('RGB',(1400,sum(m.height for m in ims)+20),'#ffffff'); y=0
    for m,i in zip(ims,ids):
        F=Folha(120,120,None); F.poe(mv(num(i,5),30,28,1.3),cor_n); P.paste(m,(0,y)); s=Image.fromarray(F.np()); P.paste(s,(0,y),s); y+=m.height+10
    P.save(f'{R}/{n}-tres.jpg',quality=92)
