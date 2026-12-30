# Mãos do dia a dia: as da primeira volta
**Prontas:** porta da loja, porta da geladeira, tomate, limão e garrafa, dele e dela. **Faltam:** volante, câmbio, chave, celular, guidão e carta.
Feito e provado **fora da Unreal**, na pele inteira da mão contra a peça de verdade. Mão de prova: malha MakeHuman (CC0) com os mesmos 20 ossos da mão do MetaHuman, 19,0 e 17,4 cm. **Não é a mão do MetaHuman:** essa eu não tenho aqui.
Fotos: `pega-*.jpg` (dois lados, a 30 cm), `tempo-*.jpg` (chegar, perto, encosta, aperta, larga).

## Ler
- Centímetros, eixos da Unreal, **no espaço da própria malha** (`arquivo` e `malha` em cada pega). 30 quadros por segundo. Mão direita.
- `tempos`: `encosta`, `aperta`, `firme`, `solta`, `fim`. Entre `firme` e `solta` a mão não muda: segure ali o quanto quiser.
- `canais`: `mao_p` é o osso `hand_r`. `mao_dedos`, `mao_palma`, `mao_polegar`: três direções presas à mão (do punho ao nó do médio; para fora da palma; para o lado do polegar).
- `ossos[nome]`: seis números por quadro, para onde o osso aponta e para onde olha a polpa, **nas três direções da mão**.
- `toca`: onde cada parte encosta e quanto amassa, com a mão firme.

## Ligar por IK
1. **Meça uma vez, na pose de referência:** as três direções da mão e, em cada osso do dedo, para onde ele aponta e para onde olha a polpa. Guarde a diferença até o eixo do osso. Nada de ângulo de Euler.
2. **Braço:** *Two Bone IK* até `mao_p`, *pole vector* em `cotovelo`. Alvo no espaço da peça: a porta gira e a mão vai junto.
3. **Dedos:** gire cada osso para bater com `ossos`. É só giro, nunca posição.
4. **Acerte na mão de verdade:** IK curto da ponta de cada dedo até `toca`, com até 1 cm de correção.
5. **O corpo:** `ombro` diz onde estava o ombro direito. Pare o jogador ali, com folga de 5 cm.
- **Porta e geladeira:** gire a porta só depois de `firme`. **Fruta e garrafa:** em `firme`, prenda a peça na mão.

## Medido, na malha inteira, quadro a quadro
| Pega | Polpa amassa, ele / ela | Resto da mão entra, ele / ela | Punho dobra com a mão firme |
|---|---|---|---|
| porta da loja | 1,6 / 1,6 mm | 0,9 / 0,5 mm | 21° / 1° |
| geladeira | 2,6 / 2,5 mm | **2,7** / 0,9 mm | 4° / 18° |
| tomate | 0,7 / 0,7 mm | 0,4 / 0,5 mm | 7° / 6° |
| limão | 0,8 / 0,8 mm | 0,4 / 0,4 mm | 2° / 1° |
| garrafa | 0,6 / 0,7 mm | 0,3 / 0,4 mm | 1° / 19° |
- Lendo só o JSON, a junta volta ao lugar com 0,13 mm de erro.

## O que não está bom
- **Geladeira dele:** ao entrar e ao sair do vão, um dedo raspa até 2,7 mm. O vão do puxador é de 2,5 cm e o dedo dele tem 2,2. Com 3,5 cm de vão isso some.
- **O puxador da porta da loja tem seis lados;** na mão, de perto, aparece. E **não há puxador do lado de dentro** da loja.
- **Dedo contra dedo** medi por cápsula, não na pele. O dedo mínimo fica no ar na fruta, como em gente.
- A polpa achatada das fotos é da figura. Na Unreal a peça entra na polpa o tanto da tabela.

`fonte/`: `mao.py` (mão), `pega.py` (resolve), `quatro.py` (pegas), `tempo.py` (caminho), `grava.py` (JSON e releitura), `folha.py`, `filme.py`, `foto.py`.
