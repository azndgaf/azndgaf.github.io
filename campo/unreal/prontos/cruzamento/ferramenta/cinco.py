# Cinco lugares sorteados pelo programa, a 60 cm do chão, secos e molhados; depois monta o mosaico. python3 cinco.py [semente]
import sys,os,subprocess,math; from planta import *; import cv2
sem=int(sys.argv[1]) if len(sys.argv)>1 else 20261229; r=np.random.default_rng(sem); L=[]
from calcada import hpiso,borda_; from cena import cota
while len(L)<5:
    x,z,a=r.uniform(-44,54),r.uniform(-46,3),r.uniform(0,2*math.pi); u,v=x+.62*math.cos(a),z+.62*math.sin(a); q=lambda x,z:float((hpiso if borda_(np.array([x]),np.array([z]))[0]>.15 else cota)(np.array([x]),np.array([z])).ravel()[0])
    L.append((f'{u:.2f},{q(u,v)+.60:.3f},{v:.2f}',f'{x:.2f},{q(x,z)+.02:.3f},{z:.2f}'))
print(L); N=[]
for i,(de,pa) in enumerate(L):
    for luz in('dia','chuva'): n=f'/tmp/c5_{i}_{luz}.jpg'; N.append(n); subprocess.run([sys.executable,'-W','ignore','prova.py',luz,n,de,pa,'24'],env={**os.environ,'AM':'24','RES':'720x600'},stdout=open('/tmp/c5.log','w'),stderr=subprocess.STDOUT)
im=[cv2.imread(n) for n in N]; cv2.imwrite(AQ+'/../fotos/foto-de-perto.jpg',np.vstack([np.hstack(im[0::2]),np.hstack(im[1::2])]),[cv2.IMWRITE_JPEG_QUALITY,88]); print('feito')
