# Onde fica cada peça em pé. Grava 'de_fora' e o que some da base em cruzamento.json. python3 lugares.py
import json,math,os; from planta import *
R='../../exporta/rua/'
def lista():
    from calcada import hpiso,yc,sd_cant,GREL
    y=lambda x,z:float(np.ravel(hpiso(np.array([x]),np.array([z])))[0]); g=math.degrees; O=[]
    def poe(m,arq,x,z,gi,dy=0.,dx=0.,**k): O.append(dict(malha=m,arquivo=arq,pos=[round(x,4),round(y(x,z)+dy,4),round(z,4)],giro=gi,**k))
    # frente do foco: +x 90, -x 270, +z 0, -z 180. O braço sai para a rua em todos
    for i,(x,z,gi) in enumerate(((-40.8,-9.19,270),(-12.,-8.76,270),(43.6,-7.94,270),(52.2,-37.01,90),(17.8,-37.52,90),(-32.2,-38.26,90),(9.2,1.3,0),(-3.1,-46.6,180))):
        poe('coluna_carro','pecas/coluna_carro.gltf',x,z,gi); a=math.radians(gi); f=lambda X,Z:(x+X*math.cos(a)+Z*math.sin(a),z-X*math.sin(a)+Z*math.cos(a)); b=y(x,z)
        for X,dy,Z in((0,0.,.018),(-4.45,3.40,-.028)): u,v=f(X,Z); O.append(dict(malha='foco_carro',arquivo='pecas/foco_carro.gltf',pos=[round(u,4),round(b+dy,4),round(v,4)],giro=gi,grupo='paulista' if i<6 else 'augusta'))
    for x,z,gi in((-33.6,-9.07,180),(-33.6,-38.38,0),(50.8,-7.83,180),(50.8,-37.13,0),(-7.2,-4.85,90),(9.3,-4.4,270),(-3.05,-41.0,90),(9.9,-40.3,270)):
        for m in('coluna_pedestre','foco_pedestre'): poe(m,f'pecas/{m}.gltf',x,z,(gi-90)%360,grupo='pede_paulista' if abs(x)>20 else 'pede_augusta')
    for x in(-12.,43.1): poe('poste_avenida','pecas/poste_avenida.gltf',x,eixo(x)-.0,g(-.0147))
    for x,z,gi in((18.6,-4.6,g(-.0147)),(21.2,-40.6,g(-.0147))): poe('totem','pecas/totem.gltf',x,z,gi)
    poe('grelha','pecas/grelha.gltf',GREL[0],GREL[1],g(-.0147),.003)
    for x,z,gi in((33.5,-6.35,0),(-15.4,-40.35,180)): poe('banca',R+'banca.glb',x,z,gi+g(-.0147),-.022)
    for x,z,gi in((-29.,-8.7,175),(15.2,-8.0,205),(39.,-7.6,188),(23.,-37.8,12),(-43.4,-38.8,-20)): poe('lixeira',R+'lixeira.glb',x,z,gi)
    return O
SOME=['semaforo_','poste_005','poste_006','poste_007','poste_008','banca_','lixeira_','totem_']
if __name__=='__main__':
    L=lista(); G={}
    for o in L:
        a=math.radians(o['giro'])/2; q=[0,round(math.sin(a),6),0,round(math.cos(a),6)]; p=o['pos']; k=G.setdefault(o['malha'],dict(malha=o['malha'],arquivo=o['arquivo'],unidades=[])); u=dict(pos=p,quat=q,esc=1.0,unreal=dict(pos_cm=[round(p[0]*100,2),round(p[2]*100,2),round(p[1]*100,2)],quat=[-q[0],-q[2],-q[1],q[3]])); 
        if 'grupo' in o: u['grupo']=o['grupo']
        k['unidades'].append(u)
    A=os.path.join(AQ,'..','cruzamento.json'); d=json.load(open(A)); d['de_fora']=list(G.values()); nos=[n['name'] for n in json.load(open(BASE+'/rua.gltf'))['nodes']]; d['troca']['some']['rua.gltf']=[n for n in nos if n.startswith(tuple(SOME))]; json.dump(d,open(A,'w'),ensure_ascii=False,indent=1); print(len(L),{k:len(v['unidades']) for k,v in G.items()},d['troca']['some']['rua.gltf'])
