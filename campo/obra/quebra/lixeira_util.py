import bpy,numpy as np
def junta(os_,nome):
    for o in os_:
        if not o.data.uv_layers: o.data.uv_layers.new(name='metros')
    [q.select_set(False) for q in list(bpy.context.selected_objects)]; [o.select_set(True) for o in os_]; bpy.context.view_layer.objects.active=os_[0]; len(os_)>1 and bpy.ops.object.join(); o=bpy.context.view_layer.objects.active; o.name=o.data.name=nome; return o
def veste_em(o,M,gr,forma,K=5,chao=True,p1=None,maxd=.9):   # põe a forma como morph e a máscara de dobra na 2a UV (U) e no atributo dob
    me=o.data; v=np.zeros(len(me.vertices)*3); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); q,dob=M.veste(v,gr,p1,K)
    if chao: q[:,2]=np.maximum(q[:,2],np.minimum(v[:,2],.001))
    if not me.shape_keys: o.shape_key_add(name='Basis')
    k=o.shape_key_add(name=forma); k.data.foreach_set('co',q.ravel()); k.value=0; d=np.clip(dob/maxd,0,1).astype('f4')
    if 'dob' in me.attributes: a=np.zeros(len(d),'f4'); me.attributes['dob'].data.foreach_get('value',a); d=np.maximum(a,d)
    else: me.attributes.new('dob','FLOAT','POINT')
    me.attributes['dob'].data.foreach_set('value',d); u2=me.uv_layers.get('dano') or me.uv_layers.new(name='dano'); L=np.zeros(len(me.loops),'i4'); me.loops.foreach_get('vertex_index',L); u=np.zeros((len(L),2)); u[:,0]=d[L]; u2.data.foreach_set('uv',u.ravel()); return q,dob
