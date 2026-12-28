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
print(len(C),'carros,',len(M),'montadoras, soma do trânsito',round(sum(c['peso_no_transito'] for c in C),3)); print('\n'.join(E) or 'tudo certo')
