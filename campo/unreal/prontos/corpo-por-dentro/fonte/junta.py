# Junta as pecas do BodyParts3D nos grupos do jogo. Y para cima, metros, frente = +Z
import re,numpy as np,pickle
from le import *
sis=lambda *s:[p for p in A['parts'] if p['system'] in s]; N=lambda p:p['name'].lower()
def acha(rx,s=None,nao=None): return [p['id'] for p in (sis(*s) if s else A['parts']) if re.search(rx,N(p)) and not(nao and re.search(nao,N(p)))]
def lado(p): c=(p['bounds'][0][0]+p['bounds'][1][0])/2; return 'e' if c>0 else 'd'
G={}
sk=sis('skeletal')
def poe(k,ids): G.setdefault(k,[]).extend(i for i in ids if i not in G.get(k,[]))
for p in sk:
    n=N(p); L=lado(p); c=[(a+b)/2 for a,b in zip(*p['bounds'])]
    if re.search('levator|iliotibial|tract|fibularis|longus|brevis|tensor|membrane',n): continue
    if re.search('cartilage|hyoid',n) and not re.search('costal|rib',n): k='garganta'
    elif 'gingiva' in n: k='gengiva_'+('cima' if 'upper' in n else 'baixo')
    elif re.search('tooth|incisor|canine|molar',n): k='dentes_'+('baixo' if 'lower' in n else 'cima')
    elif 'mandible' in n: k='mandibula'
    elif re.search('disk',n): k='discos'
    elif re.search('vertebra|atlas|axis',n): k='coluna'
    elif re.search('sacrum|coccyx|hip bone|ilium',n): k='bacia'
    elif re.search('rib|costal|sternum|manubrium|xiphoid',n): k='costelas'
    elif 'clavicle' in n: k='clavicula_'+L
    elif 'scapula' in n: k='escapula_'+L
    elif 'humerus' in n: k='umero_'+L
    elif 'radius' in n: k='radio_'+L
    elif 'ulna' in n: k='ulna_'+L
    elif 'femur' in n: k='femur_'+L
    elif 'patella' in n: k='patela_'+L
    elif 'tibia' in n and 'ligament' not in n: k='tibia_'+L
    elif re.search(r'\bfibula\b',n): k='fibula_'+L
    elif c[1]>1.45: k='cranio'
    elif c[1]<.12: k='pe_'+L
    elif abs(c[0])>.12: k='mao_'+L
    else: k='sobra'
    poe(k,[p['id']])
if __name__=='__main__':
    print({k:len(v) for k,v in G.items()}); print('sobra',[P[i]['name'] for i in G.get('sobra',[])]); print('cranio',[P[i]['name'] for i in G['cranio']]); print('garganta',len(G['garganta']))
    a=np.min([p['bounds'][0] for p in A['parts']],0); b=np.max([p['bounds'][1] for p in A['parts']],0); print('corpo',a,b)
    print(acha('diaphragm|lung|lobe of|pleura|liver|hepatovenous'), [P[i]['name'] for i in acha('diaphragm|lung|pleura|lobe of')]); print([c['name'] for c in A['concepts'] if re.search('lung$|pleura|diaphragm',c['name'].lower())][:20]); print(sorted({N(p) for p in sis('muscular') if abs((p['bounds'][0][0]+p['bounds'][1][0])/2)<.02})[:60])
