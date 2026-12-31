# Soco, reação e saque da V9 (Movimento, 31/12)
Três arquivos para o PC: `soco.json`, `reacao.json`, `sacar.json`. Cada um explica os próprios eixos no campo `leia`. Provas em `fotos/`, contas em `fonte/`. **Nada foi visto na Unreal, nem em movimento: só quadros parados.** Tempo, força e queda são meus ou de conta minha; nada copiado de lutador ou jogo.

## O soco
| | Jab (esquerda) | Direto (direita) |
|---|---|---|
| Encosta em | 0,160 s | 0,233 s |
| Acertou, volta à guarda em | 0,52 s | 0,67 s |
| Errou | 0,53 s | 0,75 s |
| **Aberto** se errou | de 0,19 a 0,40 s | de 0,26 a 0,61 s |
| Punho no pico | 6,4 m/s | 6,0 m/s |
| Massa atrás do punho | 1,9 kg | 2,9 kg |
| Empurrão no queixo | 11 N·s | 14 N·s |

- **A ordem é o soco.** No direto, a velocidade chega ao pico no quadril aos 97 ms, no tronco aos 148, no ombro aos 193 e na mão aos 226. Tudo junto vira robô.
- **O direto não é mais rápido, é mais pesado.** O que muda é o corpo que vai atrás.
- **A palma vira no fim.** O punho sai com o polegar para cima e chega com a palma para baixo; o cotovelo só abre depois da metade.
- **Acertou:** a mão freia em uns 20 ms, empurra de 4 a 6 cm junto com a cabeça e volta. O cotovelo ainda está dobrado: nunca encosta esticado.
- **Errou:** estica quase tudo (sobram 19 graus de cotovelo, para não estalar), o peso passa e a volta demora.
- **A outra mão segue o rosto,** não o ombro. Por isso não balança com o giro.
- **Câmera:** no máximo 2 graus no jab e 6 no direto. Mais que isso enjoa.

## Quem leva
- **É empurrão no ponto certo, e a física vira a cabeça.** Fiz a conta com tronco, pescoço e cabeça com peso: no queixo, o queixo entra primeiro e só depois a cabeça vai para trás. Se o seu fizer isso, está certo.
- **Quem viu o soco sofre bem menos:** pescoço duro, giro um quarto menor no direto ao queixo.
- **No corpo a pancada quase não move o tronco.** O que se vê é o músculo fechando depois: 0,1 s na boca do estômago, 0,4 s no fígado.
- **Quem cai sai do giro da cabeça,** não da força. Os limites são para regular jogando.

## Sacar e guardar
- **Sacar: 1,02 s** até a mira. **Guardar: 2 s,** com parada e olhada para baixo: não é o sacar ao contrário.
- **A arma só aparece na tela perto de 0,60 s.** Antes disso o jogador precisa de som de pano, da cabeça baixando 5 graus e do ombro. Sem isso parece atraso do botão.
- A mão esquerda entra pelo lado e fica sempre a mais de 11 cm da linha do cano.
- O indicador fica deitado na arma o tempo todo; o gatilho só depois da mira.

## Parece gente ou mola?
**De lado, gente.** Osso não estica em nenhum quadro e o cotovelo não pula. **Do olho, o soco convence.** Dúvidas para você, jogando:
1. O jab pode parecer curto na tela. Primeiro teste chegar mais perto; não estique o braço.
2. No sacar, o punho esquerdo dobra 45 graus por um instante, 2 a mais que o nosso limite.
3. O direto na bochecha joga a cabeça longe (46 graus para o lado). Se ficar de desenho animado, baixe o impulso para 80%.

## PC: por onde começar
Só o **jab no queixo**, `errou` no ar e depois contra a cabeça com `depois_do_contato`. Grave 5 segundos na velocidade normal e 5 a um quarto. Só depois o direto. **Meça o braço do ELE 2:** usei 296 e 281 mm; se for outro, mude no topo de `fonte/comum.py` e rode `soco.py`, `reacao.py` e `sacar.py`, nessa ordem.
