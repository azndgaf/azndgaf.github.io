# trios v62 | MASP novo com a luz | alvo. Rodar na pasta de trabalho
import os;os.environ['O']='/home/claude/trab/cm/'
import json,numpy as np;from revela import exr,tom
from PIL import Image,ImageDraw,ImageFont;F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20);O='/home/claude/trab/cm/';T=[]
for k in ['vao','vao-rua','frente','canteiro']:
    e=json.load(open(O+k+'-est.json'));al=(tom(exr(O+k+'-alvo.exr'),e['exp'],e['tom'])*255).astype(np.uint8);im=Image.new('RGB',(960*3+16,580),(18,18,20));d=ImageDraw.Draw(im)
    for i,(t,a) in enumerate((('ANTES: jogo v62',Image.open('cy/'+k+'-antes.jpg')),('DEPOIS: MASP da Obra com a luz nova, em tempo real',Image.open('m1-'+k+'.jpg')),('ALVO: a mesma cena traçada no Cycles',Image.fromarray(al)))): im.paste(a,(i*968,40));d.text((i*968+10,8),t,font=F,fill=(235,235,235))
    im.save('/home/claude/campo/campo/luz/prova/masp-%s-15h.jpg'%k,quality=86);T.append(im)
f=Image.new('RGB',(2896,2320));[f.paste(t,(0,580*i)) for i,t in enumerate(T)];f.save('f-y.jpg',quality=85)
