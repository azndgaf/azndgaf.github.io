import cv2,json,numpy as np;from revela import exr,tom
O='cy/';H=0
from PIL import Image,ImageDraw,ImageFont;F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20)
for k in ['vao','vao-rua','frente','canteiro']:
    e=json.load(open(O+k+'-est.json'));al=(tom(exr(O+k+'-alvo.exr'),e['exp'],e['tom'])*255).astype(np.uint8)
    im=Image.new('RGB',(960*3+16,580),(18,18,20));d=ImageDraw.Draw(im)
    for i,(t,a) in enumerate((('ANTES: jogo v62',Image.open(O+k+'-antes.jpg')),('DEPOIS: jogo com a luz nova',Image.open(O+k+'-depois.jpg')),('ALVO: a mesma cena traçada no Cycles',Image.fromarray(al)))): im.paste(a,(i*968,40));d.text((i*968+10,8),t,font=F,fill=(235,235,235))
    im.save('/home/claude/campo/campo/luz/prova/par-%s-15h.jpg'%k,quality=86)
