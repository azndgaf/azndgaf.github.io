# Fatia 1: montar tudo com um comando
Da cama até a esquina, na Unreal 5.9. Importa, veste, põe no lugar, liga porta, portão, escada e luz, e no fim escreve o que faltou.
**Ainda não rodou na Unreal de verdade.** Passou com os arquivos reais numa Unreal de mentira. O lugar de cada peça eu conferi num navegador: `montar_fatia1.jpg` é como deve ficar, sem a luz da Unreal.

## PC: passo a passo
1. `git pull`. Salve o mapa aberto: com mudança não salva, o script para e não mexe em nada.
2. No Output Log, em **Cmd**: `py "D:/.../campo/unreal/montar_fatia1.py"`
3. Espere. A primeira vez importa 51 arquivos e 252 texturas e compila 21 materiais. Se cair ou você cancelar, rode de novo: continua de onde parou.
4. Leia `campo/unreal/FATIA1-FALTOU.md`. **Mande esse arquivo para o repositório**, mesmo que não falte nada.
5. **Alt+P.** Ele começa em pé ao lado da cama. **F** abre porta, portão, geladeira e forno, e acende a luz. **1, 2, 3** trocam entre noite de chuva, sol depois da chuva e manhã.

Fica no mapa novo `/Game/Fatia1/Fatia1`. A Esquina e os outros mapas não são tocados.

## Outros comandos (depois do nome do arquivo)
| | |
|---|---|
| `luz 1`, `luz 2`, `luz 3` | troca a luz no editor, para foto |
| `versao depois`, `versao antes` | a casa depois ou antes de ela chegar |
| `gama 1.0` ou `gama 2.2` | se a parede pintada sair lavada ou escura demais |
| `jogar` | liga o F de novo: **ao reabrir o editor ele vem desligado** |
| `sempre`, `nunca` | liga o F sozinho toda vez que o projeto abre |
| `desfaz` | tira tudo do mapa, sem apagar o que foi importado |

## Se algo sair errado
- **Peça fora do lugar:** não arraste. Diga qual é; o erro é do script.
- **Quer segurar um ajuste seu:** ponha a etiqueta `CH_trava` no ator. Força e cor de luz que você mudar já ficam.
- **O personagem não é o do jogo:** o script escolhe o modo de jogo do projeto e diz qual usou. Para trocar, `modo_de_jogo` em `ESCOLHAS`, no topo do arquivo.

## Para quem entrega peça
- Arquivo novo numa das pastas da fatia entra sozinho na próxima rodada. Antes de publicar: `python campo/unreal/montar_fatia1.py confere` (2 segundos, sem Unreal).
- A interação é a de `fatia1/interacao.py` (Sistemas). Aqui entra só o que depende da montagem: corpo de 30 cm, porta aberta que não prende, vidro da lâmpada que apaga, ventilador e as três luzes no Play.
- Prova: `python campo/unreal/ferramentas/testes/fatia1_montagem.py`.
