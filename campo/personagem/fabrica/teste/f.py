import json,subprocess,sys,os
from PIL import Image
A=os.path.dirname(os.path.abspath(__file__)); TMP='/home/claude/tmp/'
def ficha(**k):
    S=dict(semente=7,sexo=1,idade=35,altura=1.63,peso=0,musc=0,af=.35,eu=.48,**{'as':.17},id=[.5,-.4,.7,.3,-.6,.2,.5,-.3],f={},asm=.5,cabelo=dict(corte='careca'),pele=dict(tom=.40),olho=dict(iris=1)); S.update(k); return S
def fotos(L,saida='a.png',col=None,larg=None,ss=1):
    L=[(S,dict(o,w=o.get('w',900)*ss,h=o.get('h',1100)*ss)) for S,o in L]
    q=[dict(S=S,o=o,saida=f'{TMP}q{i}.png') for i,(S,o) in enumerate(L)]; json.dump(q,open(TMP+'q.json','w')); r=subprocess.run(['node',A+'/foto.mjs',TMP+'q.json'],capture_output=True,text=True); print('\n'.join(l for l in (r.stdout[-3500:]+r.stderr[-1500:]).split('\n') if 'stall' not in l))
    I=[Image.open(x['saida']).convert('RGB') for x in q]; I=[i.resize((i.width//ss,i.height//ss),Image.LANCZOS) for i in I] if ss>1 else I; c=col or len(I); W=max(i.width for i in I);H=max(i.height for i in I); o=Image.new('RGB',(W*c,H*((len(I)+c-1)//c)))
    for i,im in enumerate(I): o.paste(im,(i%c*W,i//c*H))
    if larg and o.width>larg: o=o.resize((larg,o.height*larg//o.width),Image.LANCZOS)
    o.save(TMP+saida)
