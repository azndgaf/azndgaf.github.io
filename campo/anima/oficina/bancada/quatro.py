import sys
from PIL import Image
n=int(sys.argv[1]);im=[Image.open(f'tmp/p{i}.png').convert('RGB') for i in range(n)];w,h=im[0].size;c=2 if w>600 else 4
o=Image.new('RGB',(w*c,h*((n+c-1)//c)))
for i,x in enumerate(im):o.paste(x,((i%c)*w,(i//c)*h))
o.thumbnail((1900,1900));o.save('tmp/m.jpg',quality=88)
