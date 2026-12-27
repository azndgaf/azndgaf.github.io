# Primeira pessoa com corpo, mira, mouse e rádio (27/12/2026)

## 1. Primeira pessoa de verdade
- A câmera fica nos olhos do próprio boneco (entre os olhos, uns 9 cm à frente da junta da cabeça). O corpo inteiro é desenhado; só a cabeça é escondida para a câmera de primeira pessoa e continua existindo na sombra e nos reflexos.
- Olhando para baixo vê-se peito, braços, pernas e pés; as mãos aparecem quando seguram celular, arma, volante ou guidão, por cinemática inversa. Não há "braços flutuantes" separados: é o mesmo corpo que os outros veem.
- A posição da câmera segue a cabeça animada; a rotação é a do mouse, com suavização do balanço para não enjoar. Girando além de 60 graus o tronco acompanha e depois os pés reposicionam.
- Campo de visão vertical de 70 graus (ajustável nas opções); plano próximo a 5 cm para não cortar as mãos.
- No carro: mãos no volante, painel funcionando, olhar livre para os lados e para os espelhos.

## 2. Mouse
| Controle | A pé | No veículo |
|---|---|---|
| Botão direito (segurar) | mirar: com arma, ergue até a linha de visão e fecha o campo em 15 a 25%; sem arma, levanta a guarda | olhar para trás |
| Botão esquerdo | sem arma, soco (toque: direto; segurar: golpe forte); com arma, atirar | buzina |
| Roda | troca de arma (mãos, objeto, revólver, pistola...) com indicador discreto | troca de estação de rádio |
- Mira: ponto pequeno no centro, que abre com movimento e recuo. Andar mirando é mais lento.
- Soco: a mão tem volume de colisão e o golpe vira impulso no corpo físico de quem leva. Tiro: trajetória com dispersão e recuo; a arma em primeira pessoa é o mesmo modelo do mundo, na mão do boneco.
- Fazer uma tabela única de teclas e resolver os conflitos (hoje V liga a legenda e também estava reservada para trocar de câmera).

## 3. Rádio do carro e aplicativo de música do celular
Spotify e YouTube Music não entram. A política de desenvolvedor do Spotify proíbe criar jogo com a plataforma e sincronizar as gravações com mídia visual, só toca para assinante Premium e o modo de desenvolvimento aceita até cinco usuários. O YouTube exige o tocador visível na tela, com pelo menos 200 × 200 px, e não deixa mexer na reprodução.

O que entra, de graça e sem risco:
- **Minhas músicas:** o jogador aponta uma pasta do próprio computador (o navegador pede permissão); os arquivos tocam direto dali, sem enviar nada. Vira uma estação com a ordem sorteada.
- **Estações do jogo:** música de licença livre (domínio público ou só crédito), separada por estilo, com vinhetas próprias e nomes inventados de emissora. Faixas autorais do Victor podem ter estação própria.
- **Som:** dentro do carro sai dos alto-falantes; de fora, abafado; outros carros passam com o rádio deles.
- **Aplicativo de música no celular** (marca fictícia): toca as mesmas fontes no fone, a pé.
- Nas opções: desligar a música do jogo, para quem prefere deixar o próprio tocador aberto por fora.

## 4. Login para ouvir as próprias músicas (27/12, 13:40)
O Victor quer que o jogador possa entrar com uma conta e ouvir as músicas dele. Spotify e YouTube Music continuam fora pelas regras deles; o SoundCloud exige conta paga para registrar aplicativo. Caminho gratuito e permitido a estudar: **Audius**. A documentação diz que a API é gratuita (10 pedidos por segundo, 500 mil por mês), que o catálogo pode ser usado em aplicativos ou jogos, e que há "Log in with Audius" por OAuth com PKCE para aplicativo de navegador, só com a chave pública. Exigem crédito ao artista. Sem login tocam paradas e listas públicas; com login, favoritos e listas do jogador. Conferir documentação e termos atuais antes de programar (recado DB).
