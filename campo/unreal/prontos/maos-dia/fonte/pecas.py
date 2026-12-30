"""As peças de verdade: malha para a distância, e o que a foto carrega."""
import numpy as np,trimesh,os
P='/home/claude/repo/campo/unreal/'
def cena(f,nomes):
    s=trimesh.load(P+f,process=False); V=[];F=[];n=0
    for nd in s.graph.nodes_geometry:
        _,g=s.graph[nd]
        if any(g==x or g.startswith(x+'_') and g[len(x)+1:].isdigit() for x in nomes):
            m=s.geometry[g].copy(); m.merge_vertices(merge_tex=True,merge_norm=True); V.append(m.vertices);F.append(m.faces+n);n+=len(m.vertices)
    assert V,(f,nomes); return np.concatenate(V),np.concatenate(F)
def roda(V,eixo=1,n=64):
    """casca de fora de um corpo redondo (garrafa oca vira sólida)"""
    y=V[:,1]; r=np.hypot(V[:,0],V[:,2]); ys=np.unique(np.round(y,4)); a=[(yy,r[abs(y-yy)<2e-4].max()) for yy in ys]; b=[a[0]]
    for yy,rr in a[1:]:
        if rr>b[-1][1]*.35: b.append((yy,rr))
    t=np.linspace(0,2*np.pi,n,endpoint=False); W=[[rr*np.cos(q),yy,rr*np.sin(q)] for yy,rr in b for q in t]; F=[]
    for i in range(len(b)-1):
        for j in range(n): k=(j+1)%n; p,q,u,v=i*n+j,i*n+k,(i+1)*n+j,(i+1)*n+k; F+=[[p,u,q],[q,u,v]]
    W+= [[0,b[0][0],0],[0,b[-1][0],0]]; c=len(W)-2
    for j in range(n): k=(j+1)%n; F+=[[c,j,k],[c+1,(len(b)-1)*n+k,(len(b)-1)*n+j]]
    return np.array(W),np.array(F)
Q='prontos/quitanda/'
PECA={
 'porta_da_loja':dict(gltf='exporta/loja/quitanda/fachada.gltf',nos=['porta_rua','vidro_porta'],toca=lambda V:(V[:,0]<-.0740),caixa=([-.24,.94,.80],[.05,1.28,1.08])),
 'geladeira':dict(gltf=Q+'mexem.gltf',nos=['porta_geladeira_1','vidro_porta_geladeira_1'],toca=lambda V:(V[:,2]>.0349)&(V[:,0]>.59),caixa=([.46,.60,-.04],[.74,.92,.20])),
 'tomate':dict(gltf=Q+'solto_fruta_1.gltf',nos=['Q_tomate_0'],caixa=([-.06]*3,[.06]*3)),
 'limao':dict(gltf=Q+'solto_fruta_1.gltf',nos=['Q_limao_0'],caixa=([-.05]*3,[.05]*3)),
 'garrafa':dict(gltf='prontos/soltos/garrafa_600.glb',nos=['garrafa_600'],caixa=([-.07,-.16,-.07],[.07,.16,.07]),redonda=True),
}
def malha(n):
    p=PECA[n]; V,F=cena(p['gltf'],p['nos'])
    return roda(V) if p.get('redonda') else (V,F)
if __name__=='__main__':
    import igl
    for n in PECA:
        V,F=malha(n); print(n,len(V),V.min(0).round(4),V.max(0).round(4),'volume',round(trimesh.Trimesh(V,F,process=False).volume*1e6,1),'cm3')
