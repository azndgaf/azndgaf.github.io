"""Confere carros.json e montadoras.json. Uso: python3 valida.py"""
import json,os,re
P=os.path.dirname(os.path.abspath(__file__)); C=json.load(open(P+'/carros.json')); M=json.load(open(P+'/montadoras.json')); E=[]
ids={m['id'] for m in M}; vistos=set()
for c in C:
    e=lambda ok,t:None if ok else E.append(c['id']+': '+t)
    m=c['medidas_mm']; s=c['silhueta']; X=lambda k:s[k]['x']; Z=lambda k:s[k]['z']; cauda=-(m['entre_eixos']+m['balanco_tras'])
    e(c['id'] not in vistos,'id repetido'); vistos.add(c['id']); e(c['montadora'] in ids,'montadora')
    e(m['balanco_diant']+m['entre_eixos']+m['balanco_tras']==m['comprimento'],'soma do comprimento')
    e(X('ponta_capo')<=m['balanco_diant'],'capô passa da frente'); e(X('base_vidro_tras')>=cauda,'vidro passa da traseira')
    e(X('base_parabrisa')>=X('topo_parabrisa')>X('topo_vidro_tras'),'ordem do teto'); e(Z('teto_mais_alto')<=m['altura'],'teto')
    for k in ('farol','lanterna'):
        q=c['frente' if k=='farol' else 'traseira'][k]['limites_mm']; e(0<=q['y_dentro']<q['y_fora']<=m['largura']/2 and q['z_baixo']<q['z_alto'],k)
    e(len(c['o_que_muda'])>=5,'menos de 5 mudanças'); e(all(re.search(r'\d',q['no_jogo']) for q in c['o_que_muda']),'mudança sem medida')
    e(all(re.fullmatch('#[0-9A-F]{6}',q['hex']) for q in c['cores']),'cor'); e(1<=c['raridade']<=5,'raridade')
for c in C:
    b=c.get('malas'); m=c['medidas_mm']; e=lambda ok,t:None if ok else E.append(c['id']+': malas, '+t)
    if not b: E.append(c['id']+': sem malas'); continue
    z0,z1=sorted(b['z']); L=m['comprimento']/1000; fim=-(m['entre_eixos']/2+m['balanco_tras'])/1000; e(fim<=z0<z1<=fim+L,'fora do carro'); e(abs(z1-z0-b['comp'])<.01,'comprimento'); e(b['larg_min']<=b['larg']<m['largura']/1000-.05,'largura'); e(b['piso_z']>.15 and b['piso_z']+b['alt']<m['altura']/1000,'altura')
    e(b['bolsas']==len(b['encaixe_bolsa'])==len(b['giro_bolsa']),'número de bolsas'); cx=[]
    for (x,y,z),g in zip(b['encaixe_bolsa'],b['giro_bolsa']):
        w,f=(.32,.60) if g else (.60,.32); cx.append((x-w/2,x+w/2,y,y+.30,z-f/2,z+f/2)); e(abs(x)+w/2<=b['larg']/2+.006 and z0-.012<=z-f/2 and z+f/2<=z1+.012,'bolsa atravessa a parede')
    e(not any(all(p[2*k]<q[2*k+1]-.006 and q[2*k]<p[2*k+1]-.006 for k in range(3)) for i,p in enumerate(cx) for q in cx[:i]),'bolsas se cruzam')
print(len(C),'carros,',len(M),'montadoras, soma do trânsito',round(sum(c['peso_no_transito'] for c in C),3)); print('\n'.join(E) or 'tudo certo')
