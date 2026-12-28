"""Lê o desenho do Marca (campo/marca/letreiros/<loja>.svg + letreiros.json) e devolve peça por peça em metros, com a origem no centro da peça e y para cima."""
import os, re, json, numpy as np
from shapely.geometry import Polygon
from shapely import affinity
import neon as N
AQUI=os.path.dirname(os.path.abspath(__file__)); M=os.path.join(AQUI,'..','..','marca','letreiros')
def fichas(): return {l['id']:l for l in json.load(open(os.path.join(M,'letreiros.json')))['lojas']}
def _sub(d): return [np.array([[float(v) for v in p.split()] for p in re.split('[LZ]',t.strip()) if p.strip()]) for t in d.split('M') if t.strip()]
def camadas(loja):
    s=open(os.path.join(M,loja+'.svg')).read(); o={}
    for m in re.finditer(r'<path ([^>]*)>',s): a=m[1]; o[re.search(r' id="([^"]*)"',' '+a)[1]]=(_sub(re.search(r' d="([^"]*)"',a)[1]),float((re.search(r'data-tubo-mm="([\d.]*)"',a) or [0,0])[1]))
    return o
def area(subs,org,tol=.0003):
    """par e ímpar -> polígono"""
    P=Polygon()
    for a in subs:
        if len(a)>2: q=Polygon(np.c_[(a[:,0]-org[0])/1e3,(org[1]-a[:,1])/1e3]).buffer(0); P=P.symmetric_difference(q)
    return P.simplify(tol)
def linhas(subs,org,emenda=.025,sig=.006):
    """trechos soltos -> linhas na ordem de quem dobra: emenda ponta com ponta e segue da esquerda para a direita"""
    L=[np.c_[(a[:,0]-org[0])/1e3,(org[1]-a[:,1])/1e3] for a in subs if len(a)>1]; fe=lambda a:np.linalg.norm(a[0]-a[-1])<.006 and len(a)>8
    anel=[a for a in L if fe(a)]; L=[a for a in L if not fe(a)]; mudou=True
    while mudou:
        mudou=False; best=None
        for i in range(len(L)):
            for j in range(len(L)):
                if i==j: continue
                for ri in (0,1):
                    for rj in (0,1):
                        a=L[i][::-1] if ri else L[i]; b=L[j][::-1] if rj else L[j]; d=np.linalg.norm(a[-1]-b[0])
                        if d<emenda:
                            u=a[-1]-a[-min(4,len(a))]; v=b[min(3,len(b)-1)]-b[0]; c=float(u@v/(np.linalg.norm(u)*np.linalg.norm(v)+1e-9))
                            if c>-.2 and (best is None or c-d*20>best[0]): best=(c-d*20,i,j,a,b)
        if best: _,i,j,a,b=best; L=[l for k,l in enumerate(L) if k not in(i,j)]+[np.vstack([a,b])]; mudou=True
    L=[a if a[0,0]<=a[-1,0] else a[::-1] for a in L]; L+=[a[:-2] for a in anel]; L.sort(key=lambda a:a[:,0].min()*.6+a[:,0].mean()*.4)
    return [N.macio(a,sig) for a in L]
