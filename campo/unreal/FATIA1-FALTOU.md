# Fatia 1: o que faltou
Escrito pelo `montar_fatia1.py` em 30/12 03h18. **509 de 509 peças no lugar**, em 7 min. (lendo os arquivos 0 s, formas 199 s, texturas 86 s, materiais 101 s, no lugar 4 s, luz 0 s, porta, portão e jogador 1 s, salvando 27 s)

## Deu errado nesta montagem (0)
- nada

## A Unreal recusou (0): mande para o Dev
- nada

## Entrou, mas confira
- F1_pm_frente_luz_aceso_porta entrou com o nome palmeiral_frente__luz
- F1_pm_frente_porta_porta_por_fora entrou com o nome palmeiral_frente__porta
- F1_pm_frente_roupa_roupa entrou com o nome palmeiral_frente__roupa
- F1_pm_fileira_luz_aceso entrou com o nome palmeiral_fileira__luz
- F1_pm_fileira_plantas_plantas entrou com o nome palmeiral_fileira__plantas
- F1_pm_fileira_vidros_vidros entrou com o nome palmeiral_fileira__vidros
- F1_pm_fileira_2_fibra_telha_fibra entrou com o nome palmeiral_fileira_2__fibra
- F1_pm_fileira_2_luz_aceso_2 entrou com o nome palmeiral_fileira_2__luz
- F1_pm_fileira_2_plantas_plantas_2 entrou com o nome palmeiral_fileira_2__plantas
- F1_pm_fileira_2_vidros_vidros_2 entrou com o nome palmeiral_fileira_2__vidros

## Ainda não foi entregue ou não entra por este script
- **Direção, Cidade:** a casa dele está no lote 94, em frente ao 77 da planta: no 77 as casas 17 e 18 caem na Rua do Meio
- **Obra, Cidade:** a Rua do Meio da base sobe uns 30 cm nos fundos e o canto da horta é plano: fechei o degrau com uma parede de asfalto, falta a guia. O canto avança uns 40 cm no asfalto; o portão fechado deixa 14 cm de vão no meio; costas das casas 15 a 18 são da base
- **Luz:** o céu novo (prontos/luz/ceu) não entra por aqui: por enquanto é o céu padrão da Unreal com os seus números de sol, névoa, molhado e exposição. À noite não há nuvem nem chuva caindo
- **Luz:** poça e anel de pingo: o molhado escurece e dá brilho, mas não junta água
- **Anima:** acordar e levantar da cama, e a mão no puxador: ele começa em pé ao lado do colchão
- **Som:** porta, portão, interruptor e passos: nada toca
- **Interiores 2, Sistemas:** fogão: o forno abre, a boca não acende (falta a chama e o botão). O F é Python e só vale no editor
- **Física:** os panos entram parados: cortina, toalha, rede, avental, cobertor
- **Cidade:** do lado de lá da rua e depois da 18 é base: não pode aparecer em foto
- **PC:** personagem e roupa: usa o jogador que o projeto já tem

## Só o olho confirma
- Parede pintada escura demais ou lavada: rode com `gama 1.0` ou `gama 2.2`.
- Tudo preto ou estourado: a exposição está em EV100; confira se Extend default luminance range está ligado no projeto.
- Relevo: pedrinha e reboco saltam, não afundam.
- Quadros e memória nas três luzes, com a casa e a rua juntas.
