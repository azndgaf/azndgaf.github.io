"""Abre o .gltf pronto dentro do carro e fotografa. python3 prova.py vista,vista largura saida"""
from monta import *
limpa(); carro(); bpy.ops.import_scene.gltf(filepath=os.path.join(AQ,'..','cidadao-interior.gltf'))
w=int(sys.argv[2]); S=cena(w,int(w*.66),int(os.environ.get('AM','28'))); fs=[]
for v in sys.argv[1].split(','): foto(S,v,*VISTAS[v],f'/tmp/cid/p_{v}.png'); fs.append(f'/tmp/cid/p_{v}.png')
junta_fotos(fs,sys.argv[3])
if len(sys.argv)>4:                                       # as peças que mexem, giradas pelo carro.json
    import json; from mathutils import Quaternion
    G=dict(p.split('=') for p in sys.argv[4].split(','))
    for p in json.load(open(os.path.join(AQ,'..','carro.json')))['pecas']:
        if p['no'] in G: e=p['eixo']; ob=next(o for o in bpy.data.objects if o.type=='MESH' and o.name.startswith(p['no']) and abs(o.location.x-p['pivo'][0])<1e-3); ob.rotation_mode='QUATERNION'; ob.rotation_quaternion=Quaternion(Vector((e[0],-e[2],e[1])),math.radians(float(G[p['no']])))
    fs=[]
    for v in ('luvas','relogios'): foto(S,v,*VISTAS[v],f'/tmp/cid/m_{v}.png'); fs.append(f'/tmp/cid/m_{v}.png')
    junta_fotos(fs,sys.argv[3])
