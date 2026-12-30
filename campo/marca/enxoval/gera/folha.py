import sys,glob,math
from PIL import Image
fs=sys.argv[3:];ims=[Image.open(f).convert('RGB') for f in fs];H=int(sys.argv[2]);W=2000;x=y=0;rows=[]
o=Image.new('RGB',(W,4000),'#777')
for im in ims:
    k=H/im.height;im=im.resize((max(1,int(im.width*k)),H),Image.LANCZOS)
    if x+im.width>W: x=0;y+=H+10
    o.paste(im,(x,y));x+=im.width+10
o.crop((0,0,W,y+H)).save(sys.argv[1])
