# Matéria dos letreiros (Interiores, 31/12)
Dez prontos: `mooca liberdade centro morumbi paraisopolis heliopolis diadema ipiranga interlagos baixada`. Veja `antes-e-depois.jpg` (4,2 s de animação, sobre os fundos da página).

**Como encaixar:** cada `.svg` é o **miolo** do `<svg viewBox="0 0 600 230">`, com os próprios `defs` (nomes com prefixo do bairro). Em `bairros2.py`: `D['mooca']=('Mooca',open('../materia/mooca.svg').read())`. As classes da animação são as mesmas; testei as dez em 0,7, 1,5, 2,4 e 4,2 s.
**Uma linha muda, na Diadema:** a letra virou contorno, então em `V.diadema` troque `t=$('text',R)` por `t='.nm'`.
**Camadas:** `data-nome` em cada grupo. **Fonte:** `fonte.py`; a letra sai do contorno das fontes da página, sem fonte nova. Nada de foto.
**Peso:** 36 a 149 KB cada. Usam `feTurbulence`: para a Unreal grave em quadros com o seu `grava.py`; ao vivo na tela não medi.

## Os 22, no tamanho real
| bairro | o que estava errado | estado |
|---|---|---|
| Mooca | parecia camisa de beisebol | **feito:** pintado sobre azulejo, toalha xadrez |
| Liberdade | plástico; o vermelho do japonês sumia | **feito:** ferro esmaltado, globo leitoso, papel, plaquinhas |
| Centro | dourado de degradê | **feito:** chanfro de verdade, escovado, pátina |
| Morumbi | tijolo cinza, não pedra | **feito:** canjiquinha, luz quente rasante |
| Paraisópolis | lombada de livro | **feito:** bloco, laje que avança, reboco pela metade, grade |
| Heliópolis | sol de ícone pronto | **feito:** letra de bloco e laje, pipa com vareta |
| Diadema | cromado de degradê | **feito:** chapa com carepa, ferrugem e cor de calor da solda |
| Ipiranga | recorte de papel | **feito:** bronze e pedra torneada com limo |
| Interlagos | bolinha vermelha chapada | **feito:** farol com lente e pala, borracha na tinta |
| Baixada | adesivo | **feito:** tinta comida de maresia, espuma na onda |
| Santana | asa boa, letra chapada; prata de degradê | falta: metal na letra, esmalte no escudo |
| Jardins | hera boa, folha sem nervura | falta pouco |
| Santo Amaro | bom; falta vidro riscado e ponto queimado | falta pouco |
| Faria Lima | vidro bom; a linha verde é gráfico de aplicativo | só acabamento |
| Paulista | bom; falta sujeira de chuva na torre | só acabamento |
| Pinheiros | bom, chapado de propósito | não mexer |
| Perdizes, Ibirapuera, Augusta, Brás, Capão, Grajaú | têm matéria própria | não mexer |
