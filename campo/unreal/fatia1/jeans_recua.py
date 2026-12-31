# Uma vez no editor: o jeans recua por baixo da barra da camiseta (material M_PanoFino). Recua 0 = igual a antes.
import traceback
out={}
try:
    ML,MP,E=X.MaterialEditingLibrary,X.MaterialProperty,X.EditorAssetLibrary; m=E.load_asset('/Game/Moda/Alfaiate/M_PanoFino'); out['wpo']=str(ML.get_material_property_input_node(m,MP.MP_WORLD_POSITION_OFFSET)); novo=lambda k,x,y: ML.create_material_expression(m,k,x,y)
    assert out['wpo']=='None'
    cw=novo(X.MaterialExpressionCustom,100,900); cw.set_editor_property('description','PanoRecua'); cw.set_editor_property('output_type',X.CustomMaterialOutputType.CMOT_FLOAT3); cw.set_editor_property('code','/* o jeans recua por baixo da barra da camiseta */ return -Nw*Recua*smoothstep(Barra-2.,Barra+2.,Pv.z);')
    W={}
    for n,d in (('Recua',0.),('Barra',80.)): s=novo(X.MaterialExpressionScalarParameter,-300,900+100*len(W)); s.set_editor_property('parameter_name',n); s.set_editor_property('default_value',d); W[n]=s
    W['Pv']=novo(X.MaterialExpressionPreSkinnedPosition,-300,1150); W['Nw']=novo(X.MaterialExpressionVertexNormalWS,-300,1250)
    I=[]
    for n in W: z=X.CustomInput(); z.set_editor_property('input_name',n); I.append(z)
    cw.set_editor_property('inputs',I); out['lig']=[ML.connect_material_expressions(e,'',cw,n) for n,e in W.items()]+[ML.connect_material_property(cw,'',MP.MP_WORLD_POSITION_OFFSET)]
    ML.recompile_material(m); out['s']=E.save_loaded_asset(m); await asyncio.sleep(20)
    L=open('D:/CrimeHediondo-Unreal/CrimeHediondo/Saved/Logs/CrimeHediondo.log',encoding='utf8',errors='ignore').read()[-20000:]; out['log']=[z[-300:] for z in L.splitlines() if 'rror' in z and ('hader' in z or 'aterial' in z)][:5]
except Exception: out['ERRO']=traceback.format_exc()[-900:]
