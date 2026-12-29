# as 25 batidas, duas por vez.  CARRO=48x python3 todos.py [so estas...]
import json,subprocess,sys,os; from concurrent.futures import ThreadPoolExecutor
A=os.path.dirname(os.path.abspath(__file__)); W=os.environ.get('FEIXE','/tmp/feixe')+'/'+os.environ.get('CARRO','48x'); C=json.load(open(W+'/casos.json')); F=W+'/../feixe'
def um(n):
    r=subprocess.run([F,W+'/carro.bin',f'{W}/c_{n}.bin']+C[n].split()+['2.2e-5']+([W+'/cai.txt','.30'] if n.endswith('teto') else []),capture_output=True,text=True).stderr; open(f'{W}/c_{n}.txt','w').write(r); return n
with ThreadPoolExecutor(os.cpu_count()) as e:
    for n in e.map(um,sys.argv[1:] or C): print(n,open(f'{W}/c_{n}.txt').read().strip().split('\n')[-1],flush=True)
