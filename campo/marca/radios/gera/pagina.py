import base64,json,glob,re,os
from fontTools.ttLib import TTFont
from fontTools import subset
from io import BytesIO
F={'Oswald':[('oswald-400',400),('oswald-600',600)],'Caveat Brush':[('caveat-brush-400',400)],'Chakra Petch':[('chakra-petch-600',600)],'Michroma':[('michroma-400',400)],'Exo 2':[('exo-2-700-italic',700)],'Outfit':[('outfit-500',500),('outfit-700',700)],'Archivo':[('archivo-700',700)]}
js=open('visor.js').read();css='';usa=set(js)|set('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789áéíóúâêôãõçÁÉÍÓÚÂÊÔÃÕÇ.,:;!?°·/-♪')
def emb(p,fam,w):
    o=subset.Options();o.flavor='woff2';f=subset.load_font(p,o);s=subset.Subsetter(o);s.populate(unicodes=[ord(c) for c in usa]);s.subset(f);b=BytesIO();f.flavor='woff2';f.save(b);r=''
    return f'@font-face{{font-family:"{fam}";font-weight:{w};src:url(data:font/woff2;base64,{base64.b64encode(b.getvalue()).decode()})}}'
for fam,L in F.items():
    for a,w in L:
        p=f'../../letras/{a}-normal.ttf';p=p if os.path.exists(p) else f'../../letras/{a}.ttf';css+=emb(p,fam,w)
D='/tmp/f/x_fontsource-dotgothic16-6.0.1.tgz/package/files/';falta={c for c in usa if ord(c)>0x2000}|set(chr(i) for i in range(32,255))
if os.path.isdir(D):
    pr='';fs=[D+'dotgothic16-latin-400-normal.woff2',D+'dotgothic16-latin-ext-400-normal.woff2']+sorted(glob.glob(D+'dotgothic16-japanese*.woff2'))
    for p in fs:
        if not os.path.exists(p): continue
        t=TTFont(p);k=falta&{chr(c) for c in t.getBestCmap()}
        if k: falta-=k;pr+='@font-face{font-family:"DotGothic16";src:url(data:font/woff2;base64,'+base64.b64encode(open(p,'rb').read()).decode()+');unicode-range:'+','.join(f'U+{ord(c):X}' for c in sorted(k))+'}'
    open('dotgothic16.css','w').write(pr);print('sem glifo:',[c for c in falta if ord(c)>0x2000])
css+=open('dotgothic16.css').read();lg=open('logos.json').read()
open('../visores.html','w').write(open('modelo.html').read().replace('/*CSS*/',css).replace('/*LOGOS*/','const LOGOS='+lg+';').replace('/*JS*/',js))
print(os.path.getsize('../visores.html')//1024,'KB')
