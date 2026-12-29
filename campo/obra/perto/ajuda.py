# O que mais de uma peça usa além de base.py: recorte em curva, letra pintada, descascado, UV sem partir a malha
from base import *
from compacta import compacta
sua=lambda t:max(0,min(1,t))**2*(3-2*max(0,min(1,t)))
def corta(vs,fs,f):
    F=[f(*p) for p in vs]; nv=list(vs); nf=[]; me={}
    def m(i,j):
        k=(min(i,j),max(i,j))
        if k not in me: t=F[i]/(F[i]-F[j]); me[k]=len(nv); nv.append(tuple(a+(b-a)*t for a,b in zip(vs[i],vs[j])))
        return me[k]
    for q in fs:
        o=[]
        for i,j in zip(q,q[1:]+q[:1]):
            if F[i]>=0: o.append(i)
            if (F[i]>=0)!=(F[j]>=0): o.append(m(i,j))
        if len(o)>2: nf.append(tuple(o))
    return nv,nf
def grade(l,h,nx,ny):
    p=[((i/nx-.5)*l,(j/ny-.5)*h) for i in range(nx+1) for j in range(ny+1)]; g=lambda i,j:i*(ny+1)+j; return p,[t for i in range(nx) for j in range(ny) for t in((g(i,j),g(i+1,j),g(i+1,j+1)),(g(i,j),g(i+1,j+1),g(i,j+1)))]
def pinta(tx,c,tam,m,P,larg=9,gasto=.5,s=3,passo=.012,off=0):
    bpy.ops.object.text_add(); o=bpy.context.object; o.data.body=tx; o.data.size=tam; o.data.align_x='CENTER'; o.data.align_y='CENTER'; o.data.resolution_u=6; o.data.offset=off; bpy.context.view_layer.update(); lg=o.dimensions.x; bpy.ops.object.convert(target='MESH'); o=bpy.context.object; k=min(1,larg/max(lg,1e-6)); bm=bmesh.new(); bm.from_mesh(o.data)
    for ex in(0,1):
        a=[v.co[ex] for v in bm.verts]; z=min(a)
        while z<max(a): bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(z,0,0) if ex==0 else (0,z,0),plane_no=(1,0,0) if ex==0 else (0,1,0)); z+=passo/k
    bmesh.ops.triangulate(bm,faces=bm.faces[:]); bm.verts.index_update(); tv=[(v.co.x*k+c[0],v.co.y*k+c[1]) for v in bm.verts]; tf=[tuple(v.index for v in t.verts) for t in bm.faces]; bm.free(); bpy.data.objects.remove(o); q=.16/max(passo,.004)
    tv,tf=corta(tv,tf,lambda u,w:gasto+.72*noise.noise(V((u*q*1.6,w*q*1.6,s)))+.42*noise.noise(V((u*q*6,w*q*6,s)))); obj('letra',[P(u,w) for u,w in tv],tf,m)
def descasca(P,c,l,h,s,claro,ferr):
    nx,ny=[max(6,min(30,int(q/.0045))) for q in(l,h)]; f0=lambda u,w:.50-math.hypot(u/l,w/h)*1.35+.42*noise.noise(V((u*24,w*24,s)))+.24*noise.noise(V((u*70,w*70,s)))+.10*noise.noise(V((u*210,w*210,s))); p,f=grade(l,h,nx,ny)
    for m,k,e in((claro,0,.0004),(ferr,.10,.0008)):
        a,b=corta(p,f,lambda u,w:f0(u,w)-k); b and obj('lasca',[P(c[0]+u,c[1]+w,e) for u,w in a],b,m)
def uv_leve(o):
    me=o.data; ul=me.uv_layers[0].data
    N=[max(range(3),key=lambda i:abs(v.normal[i])) for v in me.vertices]; C=[tuple(v.co) for v in me.vertices]; u=[]
    for l in me.loops: k=l.vertex_index; i,j=[(1,2),(0,2),(0,1)][N[k]]; u+=[C[k][i],C[k][j]]
    ul.foreach_set('uv',u)
