import sys; from PIL import Image,ImageDraw
s,c,*L=sys.argv[1:]; c=int(c); I=[Image.open(f'/tmp/pq/f/{n}.jpg') for n in L]; w,h=I[0].size; F=Image.new('RGB',(w*c,h*-(-len(I)//c)))
for k,(i,n) in enumerate(zip(I,L)): ImageDraw.Draw(i).text((8,8),n,fill='white',font_size=18); F.paste(i,(k%c*w,k//c*h))
F.save(s,quality=88)
