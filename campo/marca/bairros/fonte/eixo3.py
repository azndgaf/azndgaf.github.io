# Paulista e Faria Lima, 31/12: segunda volta de desenho e letra
import random
# PAULISTA: a letra I é a antena. A torre sobe primeiro, o nome sai de tras dela, e a avenida corre embaixo
def torre(X,base,topo,w0,w1):
    n=17; H=base-topo; s=''; ys=[base-H*(1-(1-i/n)**1.16) for i in range(n+1)]; lar=lambda y:w1+(w0-w1)*((y-topo)/H)**1.25
    for i in range(n):
        a,b=ys[i],ys[i+1]; la,lb=lar(a),lar(b); c='#e2343c' if (i//2)%2 else '#f7f3ea'; e=1.7 if i<6 else 1.35
        s+=f'<g class="sg"><path d="M{X-la:.1f} {a:.1f}L{X-lb:.1f} {b:.1f}M{X+la:.1f} {a:.1f}L{X+lb:.1f} {b:.1f}" stroke="{c}" stroke-width="{e+.9:.1f}" stroke-linecap="square"/><path d="M{X-la:.1f} {a:.1f}L{X+lb:.1f} {b:.1f}M{X+la:.1f} {a:.1f}L{X-lb:.1f} {b:.1f}M{X-la:.1f} {a:.1f}H{X+la:.1f}" stroke="{c}" stroke-width="{e*.72:.2f}"/>'
        if i in(8,12): s+=f'<path d="M{X-la-4:.1f} {a:.1f}H{X+la+4:.1f}" stroke="#f7f3ea" stroke-width="2"/><path d="M{X-la-3:.1f} {a:.1f}v-5M{X+la+3:.1f} {a:.1f}v-5" stroke="#f7f3ea" stroke-width="1.6"/>'
        if i==10: s+=f'<ellipse cx="{X-la-4.5:.1f}" cy="{a-3:.1f}" rx="2" ry="4.200" fill="#f7f3ea"/><ellipse cx="{X+la+4.5:.1f}" cy="{a-3:.1f}" rx="2" ry="4.200" fill="#f7f3ea"/>'
        s+='</g>'
    return s+f'<path class="sg" d="M{X} {topo+1}V{topo-17}" stroke="#f7f3ea" stroke-width="2" stroke-linecap="round"/>'
def paulista():
    X,B,T=325,190,32; F='font-family="Antonio" font-weight="600" font-size="96" fill="#f7f3ea" letter-spacing="3"'
    s=''.join(f'<path class="on" d="M{X-r*.78:.1f} {T-17-r*.62:.1f}A{r} {r} 0 0 0 {X-r*.78:.1f} {T-17+r*.62:.1f}M{X+r*.78:.1f} {T-17-r*.62:.1f}A{r} {r} 0 0 1 {X+r*.78:.1f} {T-17+r*.62:.1f}" fill="none" stroke="#ff4a3d" stroke-width="{2.2-i*.35:.2f}" stroke-linecap="round"/>' for i,r in enumerate((13,23,33)))
    s+=f'<clipPath id="pe"><rect x="60" y="90" width="{X-17-60}" height="120"/></clipPath><clipPath id="pd"><rect x="{X+17}" y="90" width="220" height="120"/></clipPath><g clip-path="url(#pe)"><text class="ne1" x="{X-15.5}" y="{B}" text-anchor="end" {F}>PAUL</text></g><g clip-path="url(#pd)"><text class="ne2" x="{X+19}" y="{B}" {F}>STA</text></g>'
    s+=f'<g fill="none">{torre(X,B,T,11.5,1.6)}</g><circle class="hl2" cx="{X}" cy="{T-19}" r="15" fill="url(#luzv)"/><circle class="lz" cx="{X}" cy="{T-19}" r="3.200" fill="#ff5a4a"/>'
    # a avenida: pista fina, e os farois correndo nos dois sentidos
    s+='<clipPath id="av"><rect x="118" y="196" width="364" height="22"/></clipPath><g clip-path="url(#av)"><path class="pi" d="M126 206H474" stroke="#f7f3ea" stroke-width="1.200" opacity=".55"/>'+''.join(f'<rect class="{c}" x="0" y="{y}" width="{w}" height="2.600" rx="1.300" fill="url(#{g})"/>' for c,y,w,g in(('ca',201.4,46,'trv'),('ca',201.4,30,'trv'),('ca',201.4,60,'trv'),('cb',208.4,52,'trb'),('cb',208.4,34,'trb'),('cb',208.4,44,'trb')))+'</g>'
    return s
# FARIA LIMA: torre de vidro de verdade, cada uma com o seu topo; o pingo do i é a alta da bolsa
V=[18,26,22,36,30,46,40,58,50,70,62,84,76,98]
def predio(i,h,r):
    X=120+i*27.5; w=[19,21,18,20][i%4]; a,b=X-w/2,X+w/2; y=134-h; t=i%6
    top={0:f'M{a} 134V{y}H{b}V134Z',1:f'M{a} 134V{y+7}L{b} {y}V134Z',2:f'M{a} 134V{y+5}H{a+4}V{y}H{b}V134Z',3:f'M{a} 134V{y+8}Q{a} {y} {a+9} {y}H{b}V134Z',4:f'M{a} 134V{y}L{b} {y+8}V134Z',5:f'M{a} 134V{y+4}H{a+w*.5}V{y}H{b}V134Z'}[t]
    c=['vd1','vd2','vd3'][i%3]; s=f'<clipPath id="fp{i}"><path d="{top}"/></clipPath><path d="{top}" fill="url(#{c})"/><g clip-path="url(#fp{i})"><path d="M{b-w*.32:.1f} 0V140H{b+2}V0Z" fill="#04141d" opacity=".34"/>'
    s+=f'<path d="{"".join(f"M{a} {q}H{b}" for q in range(130,int(y),-6))}" stroke="#eaffff" stroke-width=".55" opacity=".30"/><path d="{"".join(f"M{a+w*k/4:.1f} 134V{y}" for k in(1,2,3))}" stroke="#062330" stroke-width=".6" opacity=".45"/><path d="M{a-6} {y+h*.62:.1f}L{b+4} {y+h*.18:.1f}V{y+h*.34:.1f}L{a-6} {y+h*.80:.1f}Z" fill="#fff" opacity=".20"/>'
    for q in range(130,int(y)+8,-6):
        for k in range(4):
            if r.random()<.17: s+=f'<rect class="jn" x="{a+w*k/4+.7:.1f}" y="{q-5:.1f}" width="{w/4-1.4:.1f}" height="4" fill="#ffe3a1" opacity="{r.uniform(.6,1):.2f}"/>'
    s+=f'</g><path d="{top}" fill="none" stroke="#dffaff" stroke-width=".9" opacity=".65"/>'
    if i in(7,13): s+=f'<path d="M{X+3} {y}v-9" stroke="#dffaff" stroke-width="1.100"/>'
    return f'<g class="pr"><g class="bq">{s}</g></g>'
def farialima(pl):
    r=random.Random(3); s=''.join(predio(i,h,r) for i,h in enumerate(V))+'<path class="ch0" d="M104 134.500H496" stroke="#dffaff" stroke-width="1.200" opacity=".8"/>'
    s+=f'<path class="gr" d="{pl}" fill="none" stroke="#2fe38a" stroke-width="3.200" stroke-linejoin="round" stroke-linecap="round" filter="url(#brfl)"/><g class="se"><path d="M-10 -7.500L7 0L-10 7.500L-6.500 0Z" fill="#2fe38a" stroke="#2fe38a" stroke-width="1.600" stroke-linejoin="round"/></g>'
    f=52; ls=-1.7; u=f/100; x0=300-(454.1*u+9*ls)/2; ix=x0+280*u+7*ls+13.45*u
    s+=f'<text x="{x0:.1f}" y="193" font-family="Geist" font-weight="600" font-size="{f}" letter-spacing="{ls}" fill="#f6fafb">'+''.join(f'<tspan class="q">{c}</tspan>' for c in 'faria lıma')+f'</text><path class="tz" style="transform-origin:{ix:.1f}px 159px" d="M{ix-6.6:.1f} 163L{ix:.1f} 152.500L{ix+6.6:.1f} 163Z" fill="#2fe38a" stroke="#2fe38a" stroke-width="1.500" stroke-linejoin="round"/>'
    return s
gr=lambda i,*c:f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1">'+''.join(f'<stop offset="{k/(len(c)-1)}" stop-color="{q}"/>' for k,q in enumerate(c))+'</linearGradient>'
DEF=gr('vd1','#bfe9f0','#4d93ab','#173f54')+gr('vd2','#a8d3e6','#3a7396','#14324a')+gr('vd3','#d3efe9','#5fa39f','#1d4b52')+'<radialGradient id="luzv"><stop offset="0" stop-color="#ff5a4a" stop-opacity=".8"/><stop offset="1" stop-color="#ff5a4a" stop-opacity="0"/></radialGradient><linearGradient id="trv"><stop offset="0" stop-color="#ff3b30"/><stop offset="1" stop-color="#ff3b30" stop-opacity="0"/></linearGradient><linearGradient id="trb"><stop offset="0" stop-color="#fff3cf" stop-opacity="0"/><stop offset="1" stop-color="#fffbe9"/></linearGradient><filter id="brfl" x="-10%" y="-30%" width="120%" height="160%"><feGaussianBlur stdDeviation="3.2" result="a"/><feMerge><feMergeNode in="a"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
