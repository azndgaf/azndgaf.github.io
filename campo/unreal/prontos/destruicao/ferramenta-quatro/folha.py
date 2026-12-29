import sys,glob,os; from PIL import Image,ImageDraw
p,sai,c=sys.argv[1],sys.argv[2],int(sys.argv[3]); A=sys.argv[4:] and [a for s in sys.argv[4:] for a in sorted(glob.glob(f'{p}/*{s}*.png'))] or sorted(glob.glob(p+'/*.png')); I=[Image.open(a).convert('RGB') for a in A]; w,h=I[0].size; F=Image.new('RGB',(w*c,h*-(-len(I)//c)))
for k,(i,a) in enumerate(zip(I,A)): ImageDraw.Draw(i).text((8,8),os.path.basename(a)[:-4],fill='white',font_size=20); F.paste(i,(k%c*w,k//c*h))
F.save(sai,quality=88)
