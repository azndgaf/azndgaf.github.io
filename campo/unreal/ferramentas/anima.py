# Junta corpo com pele e clipes num GLB so, para a Unreal importar como Skeletal Mesh + Animation Sequence
import json,struct,sys
P='/home/claude/azndgaf.github.io/paulista/assets/pessoas/'; C='/home/claude/campo-repo/campo/anima/clipes/'; S='/home/claude/campo-repo/campo/unreal/exporta/anima/'
def abre(f):
    b=open(f,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); r=b[20+n:]; m=struct.unpack('<I',r[:4])[0]; return j,bytearray(r[8:8+m])
def fecha(j,b,f):
    j['buffers']=[{'byteLength':len(b)}]; t=json.dumps(j,separators=(',',':'),ensure_ascii=False).encode(); t+=b' '*(-len(t)%4); b=bytes(b)+b'\0'*(-len(b)%4); open(f,'wb').write(struct.pack('<4sII',b'glTF',2,28+len(t)+len(b))+struct.pack('<I4s',len(t),b'JSON')+t+struct.pack('<I4s',len(b),b'BIN\0')+b)
def junta(corpo,pedidos,sai):
    j,b=abre(P+corpo); no={n.get('name'):i for i,n in enumerate(j['nodes'])}; j['animations']=[]
    for m in j.get('materials',[]): m.pop('normalTexture',None); m['pbrMetallicRoughness']={'baseColorFactor':[.45,.43,.40,1],'metallicFactor':0,'roughnessFactor':.8}; m['alphaMode']='OPAQUE'; m.pop('emissiveTexture',None); m.pop('occlusionTexture',None)
    for k in('images','textures','samplers','extensionsUsed','extensionsRequired'): j.pop(k,None)
    for arq,clipes in pedidos:
        a,ab=abre(C+arq); mapa={}
        def ac(i):
            if i in mapa: return mapa[i]
            x=dict(a['accessors'][i]); v=a['bufferViews'][x['bufferView']]; assert not v.get('byteStride') and 'sparse' not in x; tam={5126:4,5123:2,5122:2,5121:1,5120:1}[x['componentType']]*{'SCALAR':1,'VEC3':3,'VEC4':4}[x['type']]*x['count']; o=v.get('byteOffset',0)+x.get('byteOffset',0)
            while len(b)%4: b.append(0)
            j['bufferViews'].append({'buffer':0,'byteOffset':len(b),'byteLength':tam}); b.extend(ab[o:o+tam]); x['bufferView']=len(j['bufferViews'])-1; x.pop('byteOffset',None); j['accessors'].append(x); mapa[i]=len(j['accessors'])-1; return mapa[i]
        for an in a['animations']:
            if an['name'] not in clipes: continue
            ch=[];sm=[];fora=set()
            for c in an['channels']:
                n=a['nodes'][c['target']['node']].get('name')
                if n not in no: fora.add(n); continue
                s=an['samplers'][c['sampler']]; sm.append({**s,'input':ac(s['input']),'output':ac(s['output'])}); ch.append({'sampler':len(sm)-1,'target':{'node':no[n],'path':c['target']['path']}})
            j['animations'].append({'name':clipes[an['name']],'channels':ch,'samplers':sm}); print(sai,clipes[an['name']],len(ch),'canais, fora',fora)
    fecha(j,b,S+sai)
R={'ladrao_entrar':'carro_entrar','ladrao_sair':'carro_sair','ladrao_ao_volante':'carro_ao_volante'}
if __name__=='__main__':
    junta('Business_Male_01.glb',[('roubo-m.glb',R)],'carro-m.glb'); junta('Business_Female_01.glb',[('roubo-f.glb',R)],'carro-f.glb')
