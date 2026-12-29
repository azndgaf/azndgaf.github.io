# Objetos de pegar e mapa de botões
127 objetos da demo, medidos nas malhas de `campo/unreal/exporta`. **Nada foi aberto na Unreal.** Prova das mãos: `prova.jpg` (vermelho = direita, azul = esquerda, verde = qualquer uma).

| Arquivo | Para quê |
|---|---|
| `objetos.json` | tudo: massa, tamanho, mãos, pegas, material, quebra, arremesso, dor, de onde veio cada massa. O bloco `unreal` já vem em cm e (X, Z, Y), como no `loja.json` |
| `objetos.csv` | o mesmo, sem as pegas, para importar como DataTable. Coluna `Name` é a chave; -1 quer dizer "não quebra" |
| `botoes.json` | 19 ações do Enhanced Input, 4 contextos, zona morta, curvas e efeitos do DualSense |
| `ferramenta/` | `mede.mjs`, `gera.py`, `confere.py`. Mudou uma malha? Rode os três; não edite o JSON à mão |

## Como usar
- **Massa:** ponha `massa_kg` no corpo, não deixe a Unreal calcular pelo volume. Até 25 kg `pega`, 25 a 40 `arrasta`, acima `empurra`.
- **Pega:** formato do `campo/anima/PEGAS.md`. `p` é o meio do que se segura, `palma` é para onde a palma olha, `r` vai de `p` até a casca. Zero da própria malha. **Nas peças de carro**, o zero é `zero_no_carro_m`, o pivô do `.json` do carro.
- **Arremesso cheio** está em `v_ms`; no carregado pela metade, multiplique. `cd` e `area_m2` são o ar da curva da mira.
- **Quebra:** na pancada, `E = ½ m v²` contra coisa dura. Passou de `energia_J`, acontece o `modo`; em chapa, `amassa_J` já marca. `queda_m` é a altura de queda que dá essa energia.
- **Dor:** `I = m x v x (0,4 + 0,6 x dureza)`. Abaixo de 0,8 nada; até 4,5 incomoda; até 18 dói e interrompe; acima derruba. Na cabeça sobe um degrau se `dureza` ≥ 0,3, e dois se for ≥ 0,6 com 40 J ou mais. O JSON traz o resultado no arremesso cheio. **Criança: sempre zero, e a mira não trava nela.**

## O que falta para pegar de verdade
- **Fundido no cômodo da Quitanda** (`sem_malha: true`): maçã, laranja, limão, mamão, melancia, abacaxi, alface, caixotes, balança, caixa com monitor, maquininha, baleiro e vaso. Precisam virar objeto. O mesmo vale para lata, copo e papel da lixeira e para o maço de jornal da banca.
- **Fruta em monte:** `P_tomate_kg` são 7 tomates numa malha só. Para pegar um, separe. E o "1 kg" pesa menos: 0,82 de tomate, 0,77 de batata, 0,64 de alho.
- **Sem modelo nenhum:** garrafa de vidro, long neck, tijolo, teclado, cadeira, saco de lixo, botijão. Os números já estão aqui.
- **A maçã do modelo é pequena:** 7 cm e 127 g, contra os 180 g do `PEGAR.md`.
- **Som:** nenhum dos 12 materiais é fruta, barro ou tijolo. Marquei o mais perto (`saco` e `garrafa`).

## De onde vêm os números
- **Massa:** rótulo do produto; volume da malha x densidade; tabela da Física (carro desmontado pela NHTSA); ou estimada. O campo `massa_origem` diz qual, objeto por objeto.
- **Estimados por mim:** quanto cada coisa aguenta de queda, quanto cede, dureza, densidade das frutas, tempo de levantar, degraus de dor abaixo de 40 J e efeitos do gatilho.
- **Com fonte (li o resumo da busca, não o texto inteiro):** ovo quebra com 32 a 44 N ([1](https://scielo.org.za/pdf/sajas/v49n3/07.pdf), [2](https://aseestant.ceon.rs/index.php/jpea/article/download/32280/19038)); 40 J de objeto sem ponta já machucam sério ([3](https://britanniapandi.com/wp-content/uploads/2024/12/PREVENTING-SERIOUS-INJURIES-FROM-DROPPED-OBJECTS-IN-THE-MARITIME-INDUSTRY.pdf)).

## Conferido
`confere.py`: 20 testes certos. Os dez arremessos do `PEGAR.md` batem (até 3 km/h e 3 m, com ar simulado); as duas mãos alcançam; na mercadoria da Quitanda a mão fica a no máximo 1,4 mm da casca; nenhum botão faz duas coisas ao mesmo tempo. **Na rua e nos carros, a mão foi vista na prancha, não medida.**
