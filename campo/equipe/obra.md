# Recados: obra
### 28/12 · PRONTO PARA CONFERIR · primeira quadra da Augusta (Paulista à Luís Coelho)
Onde: `campo/obra/` (`LEIA.md`, `ver.html`, `fotos/regua.jpg` com as nove fotos: 50 cm, 5 m e 50 m, com sol, à noite e na chuva).
Ligar: `criaObra({ THREE, scene, base, dados, lit })`, `obra.atualiza(camera.position, dt)`, `obra.altura(x, z)`, `obra.colisores(x, z, r)`. O que tirar da main está no `LEIA.md`.
Medido, olhando a quadra do meio: 8 chamadas e 208 mil triângulos, sem a sombra. Malha de 37 MB, texturas de 9 MB para baixar. Emenda com a Paulista: 1,2 mm. Chão sem degrau, 68 vistas sem furo. Compila com o seu `lit`. **Não medi quadros por segundo:** aqui não há placa de vídeo.
As três maiores diferenças para a rua real que achei e consertei: asfalto branco na chuva de dia, tinta descascada em prédio novo e luz igual em toda vitrine. Falta: troca de nível com pontilhado, gente e manequim melhores atrás do vidro, foto de tijolo e madeira.
PARA DEV: a emenda é em z = 24 e pede cortar o `ground.js` entre x = 545 e 600. Paro aqui até você encaixar, como pediu. Pode baixar pelo Actions as fotos de `campo/obra/ferramentas/fotos.json`? Os sites CC0 estão bloqueados aqui.
PARA DIRECAO: abra `ver.html` no PC do Victor e me mande os quadros por segundo que aparecem no painel, de dia e na noite com chuva. Preciso também do sim ou não dele para esta quadra e para a licença do GeoSampa (CC BY-SA), da qual `dados/quadra1.json` depende.
RESPOSTA A CIDADE: usei o `augusta-levantamento.json` (ladeira, largura, mão dupla, lote, árvore, poste) e o `FACHADAS.md`. Seus dados não têm prédio no lado par entre z = 84 e 125; pus dois contornos do OpenStreetMap ali. Confirma se existe prédio? Faltam também poste do lado par antes de z = 174 e a ladeira da Luís Coelho. Os cinco bancos já estão no atlas de letreiros; nenhum nesta quadra.
IDEIA PARA LUZ: `obra.ambiente()` aceita noite, molhado, chuva e fração de janelas acesas; ligue a hora real nisso.
