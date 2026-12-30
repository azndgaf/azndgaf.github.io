from PIL import Image
import glob,sys
W=1500;f=sys.argv[2:];c=Image.new('RGB',(W,4000),'#6f7f86');x=y=0;rh=0
for p in f:
    i=Image.open(p).convert('RGBA');s=min(740/i.width,260/i.height);i=i.resize((int(i.width*s),int(i.height*s)))
    if x+i.width>W: x=0;y+=rh+8;rh=0
    c.paste(i,(x,y),i);x+=i.width+10;rh=max(rh,i.height)
c.crop((0,0,W,y+rh)).save(sys.argv[1])
