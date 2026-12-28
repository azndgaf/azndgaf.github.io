import numpy as np,base64,json
from collections import defaultdict
out=[]
def comp(P,I):
    # solda por posicao e separa ilhas
    k=np.round(P/.002).astype(int); _,inv=np.unique(k,axis=0,return_inverse=True); inv=inv.ravel(); n=inv.max()+1; pai=list(range(n))
    def a(x):
        while pai[x]!=x: pai[x]=pai[pai[x]]; x=pai[x]
        return x
    for t in I:
        x,y,z=(a(inv[i]) for i in t); pai[y]=x; pai[a(z)]=a(x)
    return np.array([a(i) for i in inv])
for nome,tipo in [('camiseta-12', 'camiseta'), ('camiseta-16', 'camiseta'), ('moletom-3', 'moletom'), ('moletom-8', 'moletom'), ('jeans-11', 'calca'), ('jeans-3', 'calca')]:
    d=np.load(f'largada-{nome}.npz');P,U,I=d['P'],d['U'],d['I']; c=comp(P,I); vals,q=np.unique(c,return_counts=True); big=vals[q.argmax()]; print(nome,sorted(q)[::-1][:4],end=' ')
    I=I[c[I[:,0]]==big]; us=np.unique(I); m=-np.ones(len(P),int); m[us]=range(len(us)); I=m[I]; P=P[us]; U=U[us]
    # fiapo da barra: triângulo com dois lados soltos sai, até acabar
    for volta in range(9):
        k=np.round(P/.005).astype(int); _,w=np.unique(k,axis=0,return_inverse=True); w=w.ravel(); T=w[I]; ok=(T[:,0]!=T[:,1])&(T[:,1]!=T[:,2])&(T[:,0]!=T[:,2]); I=I[ok]; T=T[ok]; E=defaultdict(int)
        for t in T:
            for a_,b_ in ((0,1),(1,2),(2,0)): E[tuple(sorted((t[a_],t[b_])))]+=1
        solto=np.array([sum(E[tuple(sorted((t[a_],t[b_])))]==1 for a_,b_ in ((0,1),(1,2),(2,0))) for t in T]); area=np.linalg.norm(np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]),axis=1); fora=(solto>=2)
        if not fora.any(): break
        I=I[~fora]
    c2=comp(P,I); u2,q2=np.unique(c2[I[:,0]],return_counts=True); I=I[c2[I[:,0]]==u2[q2.argmax()]]; us=np.unique(I); m=-np.ones(len(P),int); m[us]=range(len(us)); I=m[I]; P=P[us]; U=U[us]
    P[:,1]-=P[:,1].min(); P[:,1]=P[:,1]*(.8 if tipo!='calca' else 1)+.003; P[:,[0,2]]-=(P[:,[0,2]].max(0)+P[:,[0,2]].min(0))/2
    # normal lisa por posicao soldada
    k=np.round(P/.004).astype(int); _,inv=np.unique(k,axis=0,return_inverse=True); inv=inv.ravel(); fn=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]); N=np.zeros((inv.max()+1,3))
    for j in range(3): np.add.at(N,inv[I[:,j]],fn)
    N=N[inv]; N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
    print(len(P),len(I),P.max(0).round(2)); b=lambda a:base64.b64encode(a.tobytes()).decode()
    out.append(dict(tipo=tipo,p=b(np.round(P*16000).astype('<i2')),n=b(np.round(N*127).astype('i1')),i=b(I.astype('<u2'))))
js="// Roupa largada no chão: as peças do guarda-roupa da Gente (provador/caio) soltas em queda livre no Blender, com ferramentas/larga.py. Posição em 1/16000 de metro\n"+"const L = "+json.dumps(out)+";\nconst abre = (s, A) => { const b = atob(s), u = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); return new A(u.buffer); };\nexport const LARGADAS = L.map((q) => ({ tipo: q.tipo, p: abre(q.p, Int16Array), n: abre(q.n, Int8Array), i: abre(q.i, Uint16Array) }));\n// k: tamanho; a peça entra no material que estiver escolhido, dos dois lados\nexport function larga(m, q, y0 = () => 0, k = 1){ for (const e of [1, -1]){ const b = m.v; for (let j = 0; j < q.p.length; j += 3){ const x = q.p[j] / 16000 * k, y = q.p[j + 1] / 16000, z = q.p[j + 2] / 16000 * k; m.vert(x, y0(x, z) + y - (e < 0 ? .0012 : 0), z, q.n[j] * e, q.n[j + 1] * e, q.n[j + 2] * e, x + y * .6, z + y * .6); } for (let j = 0; j < q.i.length; j += 3) m.tri(b + q.i[j], b + q.i[j + 1], b + q.i[j + 2]); } }\n"
open('/home/claude/azndgaf.github.io/campo/interiores/js/largadas.js','w').write(js); print(len(js)//1024,'KB')
