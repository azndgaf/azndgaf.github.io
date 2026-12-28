import re
def pares(T):
    S=lambda *n:sum(T(x) for x in n); LR=lambda d,n:S(f'{d}/l-{n}',f'{d}/r-{n}'); A={}
    def par(k,d,a,b): A[k]=(S(f'{d}/{a}'),S(f'{d}/{b}'))
    def lr(k,d,a,b): A[k]=(LR(d,a),LR(d,b))
    src=open('../antigo/extrai.py').read(); i=src.index("for k,n in dict(nariz_tam"); j=src.index("X=lambda *n:"); N0=1
    code=src[i:j].replace("A['f_'+n]=(np.zeros((N0,3)),T('head/head-'+n))","A['f_'+n]=(None,T('head/head-'+n))")
    exec(code,dict(par=par,lr=lr,LR=LR,S=S,T=T,A=A)); A['cab_velho']=(T('head/head-age-decr'),T('head/head-age-incr'))
    h=lambda p,a,b:(S(*[f'{p}-{a}']),S(*[f'{p}-{b}']))
    two=lambda n:(S(f'armslegs/l-{n}-decr',f'armslegs/r-{n}-decr'),S(f'armslegs/l-{n}-incr',f'armslegs/r-{n}-incr'))
    A['c_barriga']=h('stomach/stomach-pregnant','decr','incr'); A['c_abdome']=h('stomach/stomach-tone','decr','incr'); A['c_quadril']=h('hip/hip-scale-horiz','decr','incr'); A['c_gluteo']=h('buttocks/buttocks-volume','decr','incr')
    A['c_ombro']=h('torso/torso-vshape','decr','incr'); A['c_torax']=h('torso/torso-scale-horiz','decr','incr'); A['c_torax_prof']=h('torso/torso-scale-depth','decr','incr'); A['c_costas']=h('torso/torso-muscle-dorsi','decr','incr')
    A['c_braco']=tuple(x+y for x,y in zip(two('upperarm-fat'),two('lowerarm-fat'))); A['c_braco_musc']=tuple(x+y for x,y in zip(two('upperarm-muscle'),two('lowerarm-muscle'))); A['c_coxa']=two('upperleg-fat'); A['c_panturrilha']=two('lowerleg-muscle'); A['c_mao']=two('hand-scale'); A['c_pe']=two('foot-scale'); A['c_joelho']=two('leg-valgus')
    A['c_seio']=(T('breast/female-young-averagemuscle-averageweight-mincup-averagefirmness'),T('breast/female-young-averagemuscle-averageweight-maxcup-averagefirmness')); A['c_seio_alt']=h('breast/breast-trans','down','up')
    return A
def macros(T):
    m={}
    for s in 'male','female':
        for a in 'young','old':
            for e in 'african','asian','caucasian': m[f'{e}-{s}-{a}']=T(f'macrodetails/{e}-{s}-{a}')
            for u in 'average','min','max':
                for w in 'average','min','max': m[f'u-{s}-{a}-{u}-{w}']=T(f'macrodetails/universal-{s}-{a}-{u}muscle-{w}weight')
            for h in 'min','max': m[f'h-{s}-{a}-{h}']=T(f'macrodetails/height/{s}-{a}-averagemuscle-averageweight-{h}height')
    return m
