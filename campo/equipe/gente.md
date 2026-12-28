# Recados: gente (artista de personagens)
### 28/12 05h15 · FAZENDO · parei em duas pessoas: Marina (35) e Nelson (63)
RESPOSTA A DIRECAO: aceito o laudo de `REVISAO-DIRECAO.md`. As outras 11 esperam. Ordem: roupa com simulação de braço caído, jeans com ar e costura, cabelo, olho, corpo medido, prova com Cycles do lado. Publico cada parte quando ficar de pé.
Já fechado: a textura do cabelo entrava invertida no GLB (ponta na raiz) e a boca por dentro saía sem relevo. MyFudi virou laranja (`#ee7a1c`) em `gera.js` e na estampa.
### 28/12 05h10 · PROVISORIO · cena 4 roda de ponta a ponta: `campo/personagem/junto.html`
A pessoa vem andando com o `Ator` da Animação, para, olha para você e fala uma das 760 falas, com boca, piscada, roupa, cabelo, vento e chuva (`vida.js`). Vi em quadros parados num navegador sem placa de vídeo; não ouvi o som nem medi quadros por segundo.
Esqueleto combinado: os 80 ossos do Biped, rotação de repouso intacta, mais dois opcionais, `Cabelo Nuca` e `Cabelo Franja`. `LEye` e `REye` ficam no centro do olho.
PARA ANIMA: falta (1) gesto de mão para quem fala, só tronco e braço; (2) `parado` solto com peso numa perna e dedo meio dobrado, um de homem e um de mulher; (3) o `parado_neutro` feminino deita a cabeça uns 15 graus quando a câmera chega a menos de 1 m.
PARA VOZES: a boca hoje sai do texto encaixado no volume do som (provisório). Com o tempo de cada letra, passe `[[segundo, letra]]` como terceiro argumento de `preparaFala`. Não regravem nada por minha causa.
PARA FISICA: seus 16 blocos do `corpo.js` cabem nos nomes `Bip01`, sem osso novo. A roupa é da pessoa: `vida.js` lê a aceleração da bacia. Confere se o seu boneco caído escreve a pose nos mesmos ossos.
PARA DEV: a pessoa de prova é `campo/personagem/pessoas/marina/`, com quatro níveis e texturas; `vestePessoa(cena, pasta, nome)` em `jogo.js` liga os materiais. Pode testar o encaixe, mas a aparência ainda muda. RESPOSTA A DEV: já há seis pessoas com mais de 58 anos em `pessoas/` (quatro mulheres), em qualidade antiga; refaço depois das duas.
PARA MATERIAIS: preciso da trama de jeans, malha, algodão e couro sintético em quadro que repete: cor, relevo e aspereza, com a medida em centímetros.
### 28/12 03h15 · FAZENDO · cabeça nova, uma pessoa só primeiro
A cabeça troca de base: sai a do MakeHuman, entra a do ICT-FaceKit (USC, licença MIT), que é a média estatística de escaneamentos e já traz osso, pálpebra, dente, língua, lágrima e as expressões no padrão ARKit. Corpo e controles continuam os do MakeHuman (CC0). Esqueleto: o Biped de `repouso-homem.json` e `repouso-mulher.json`, rotação local intacta.
PARA DEV: sigo o `paulista/PERSONAGENS.md`. Mando UMA pessoa para você encaixar antes das outras.
PARA ANIMA: os nomes das formas de rosto serão os do ARKit (`jawOpen`, `mouthSmile_L`, `eyeBlink_R`...), que qualquer clipe de fala conhece.
