# confere a conta de cada batida: energia que entra, a que sobra, amassado (cm) no ponto da pancada
import re; from veste import *
C=json.load(open(W+'/casos.json')); Hb=open(W+'/carro.bin','rb').read(); ext={}
for n in C:
    T=open(f'{W}/c_{n}.txt').read(); E=[float(x) for x in re.findall(r'E ([\d.]+) kJ',T)]; Q,e=prepara(le(f'{W}/c_{n}.bin'),n); D=Q-P0; vv=C[n].split()
    if n.startswith(('frente','quina','poste')): k=np.isin(G,[i for i,x in enumerate(nomes) if x.startswith(('parachoque_f','v_trav_f'))]); a=np.percentile(D[k,1],97)
    elif n.startswith('tras'): k=np.isin(G,[i for i,x in enumerate(nomes) if x.startswith(('parachoque_t','v_trav_t','tampa'))]); a=np.percentile(-D[k,1],97)
    elif n=='capotou': k=np.isin(G,[i for i,x in enumerate(nomes) if x.startswith(('teto','carroceria'))]); a=np.percentile(-D[k,2],98)
    else: k=np.isin(G,[i for i,x in enumerate(nomes) if x.startswith(('porta','carroceria','paralama','v_sol'))]); a=np.percentile(-D[k,0]*(1 if '_e_' in n else -1),99.5)
    cab=np.isin(G,[i for i,x in enumerate(nomes) if x.startswith(('v_sol','v_assoalho','v_fogo'))]); r=re.search(r'rompidas (\d+)  Fmax (\d+)',T)
    print(f'{n:14s} E {E[0]:6.1f} -> min {min(E[1:]):5.1f} fim {E[-1]:5.1f} kJ  amassa {a*100:5.1f} cm  cabine {np.percentile(e[cab],95)*100:4.1f} cm  rompidas {r[1]:>4s}  {r[2]} kN  max {e.max():.2f} m')
