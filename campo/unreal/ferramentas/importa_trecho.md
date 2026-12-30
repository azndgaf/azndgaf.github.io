# Importador de trecho
Lê o `rua.json` (ou o `encaixe.json`) de `prontos/<trecho>/` e monta tudo no mapa aberto. **Nunca rodou na Unreal de verdade.** A lógica passa em 51 testes com uma Unreal de mentira e os arquivos de verdade.

## No PC (Output Log, em `Cmd`)
| Quero | Digite |
|---|---|
| Montar | `py "D:/.../campo/unreal/ferramentas/importa_trecho.py" rua rua-hotel` |
| Desfazer um, ou tudo | `py "D:/.../importa_trecho.py" desfaz rua-hotel` · `desfaz tudo` |
| Trocar pela versão do arquivo o que foi montado à mão | `py "D:/.../importa_trecho.py" novo rua` |

**Primeira vez:** trabalhe numa **cópia do mapa**. Ele não salva o mapa; salva só o que importou, em `/Game/Trechos`.

**Os trechos 1 e 2 já estão montados à mão.** Ele reconhece cada peça pelo nome e pelo lugar, põe etiqueta e **não mexe**, então o seu ajuste de cor fica. O `desfaz` também não apaga peça feita à mão.

## Quem entrega um trecho, antes de publicar
`python campo/unreal/ferramentas/importa_trecho.py confere rua-cantina` (sem Unreal e sem instalar nada). Diz textura que falta, malha que não existe, número que não bate e o que não está encostado no chão.

## O que ele faz
- **Só importa arquivo que mudou.** Rodar de novo põe no lugar o que saiu do lugar e tira o que saiu do json. Não mexe em força de luz nem em textura que você já cortou.
- **Esconde a peça velha pelo nome e pelo lugar.** `peca_024`, `026`, `028`, `faixas` e `recortes_000` existem em dois quarteirões; só pelo nome, sumiria a errada.
- **Os `vizinho_*` entram sozinhos** quando a peça que substituem sai, com o material da peça velha. Não trazem textura repetida.
- **Assenta** pela malha do arquivo: desce até 3 cm, sobe até 1 cm. Passou disso, não mexe e avisa.
- **`ajustes.json`** guarda o que você decidir: força de luz, material do projeto, tamanho de textura, Blueprint no lugar de arquivo. Vale em toda importação.
- **Para um ator ficar onde você pôs,** dê a ele a etiqueta (*Tag*) `CH_trava`.

## Só o PC pode confirmar (marque aqui)
1. [ ] **Relevo:** com *Flip Green* ligado, a pedrinha parece saltar, não afundar, com luz de lado? O importador da Unreal pode já inverter sozinho. Se afundar, me avise: é uma linha.
2. [ ] **Nomes da API na 5.9.** Conferi parte deles na documentação da 5.8. Se um mudou, sai no fim, em `A API RECUSOU`, e o resto segue.
3. [ ] **Cor de vértice** multiplicando a textura no material importado. Se a parede sair cinza ou o gato branco, ligue o material do projeto em `ajustes.json`.
4. [ ] **Material molhado, água, anel de pingo e pano com luz atravessando:** o importador põe o material simples do glTF. Os seus entram por `ajustes.json`.
5. [ ] **Física:** jogando 1 minuto, nenhum solto treme, pula ou afunda antes de alguém bater.
6. [ ] **Colisão do chão:** a linha `colisão da Unreal em ...` mostra onde a colisão foge mais de 5 mm da malha visível.
7. [ ] **Luzes:** entram sem recorte de sombra e com alcance de 8 m, que é palpite. Olhe a placa.
8. [ ] **Tempo e memória** de importar no `D:`.
9. [ ] **Ctrl+Z** depois de montar. O caminho seguro é o `desfaz`.

## O que não faz
Niagara, água correndo, porta que abre, tecido, e coisa de várias peças com física: a Magrela e o orelhão entram parados, a não ser que haja Blueprint em `substitutos`. O `loja.json` das lojas também ainda não é lido.

Testes: `python campo/unreal/ferramentas/testes/importa_trecho.py` (uns 80 s).
