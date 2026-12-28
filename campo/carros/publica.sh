#!/bin/bash
# publica.sh id... : exporta, recalcula o encaixe do teto e copia para prontos/
cd /home/claude/atelie; R=/home/claude/campo-repo/campo/carros/prontos
for i in "$@"; do python3 entrega.py $i 2>&1 | grep -c NIVEL; python3 - $i <<'P'
import sys,json,numpy as np
i=sys.argv[1]; D=np.load(f'/tmp/{i}.npz'); p=D['p'].astype(str); k0=np.char.startswith(p,'teto_')&~np.char.startswith(p,'teto_int'); t=D['v'][np.unique(D['f'][k0])]; x=float((t[:,0].min()+t[:,0].max())/2)+.12; o={}
for n,dx in (('giroflex',.05),('luminoso_taxi',0.)): q=(np.abs(t[:,0]-x-dx)<.06)&(np.abs(t[:,1])<.10); o[n]=[0,round(float(t[q,2].max())-.001,4),round(x+dx,4)]
d=json.load(open(f'saida/{i}.json')); d['encaixe_teto']=o; json.dump(d,open(f'saida/{i}.json','w'),ensure_ascii=False,indent=1)
P
cp saida/$i-l?.glb saida/$i.json $R/; convert /tmp/$i-fq.png /tmp/$i-tq.png +append -quality 86 $R/fotos/$i.jpg; done
