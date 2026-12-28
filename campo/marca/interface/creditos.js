// A lista única de créditos: o menu e a rolagem do fim leem daqui.
// Linha: [o quê, quem, condição, prova]. A prova é um trecho que precisa existir no CREDITOS.md do jogo: o ligar-interface.mjs só leva
// a linha que tem prova, para a tela não agradecer por algo que ainda não entrou, e avisa quais ficaram de fora. Sem prova = sempre.
export const TODOS = [
  { nome: 'Asen Studios', linhas: [['Criação, roteiro e direção', 'Victor Asen'], ['Produção', 'Asen Studios'], ['Tema de abertura', 'Midnight Rain on the Avenida', 'Victor Asen, feito com o Gemini', 'Midnight Rain']] },
  { nome: 'Personagens', linhas: [
    ['Corpo e cabeça', 'Human Base Meshes', 'Blender Studio e comunidade do Blender, CC0', 'Human Base Meshes'],
    ['Rosto e expressões', 'ICT-FaceKit', '© 2020 USC Institute for Creative Technologies, licença MIT', 'ICT-FaceKit'],
    ['Pessoas e movimentos', 'Microsoft Rocketbox', '© 2020 Microsoft, licença MIT', 'Rocketbox'],
    ['Captura de movimento', 'CMU Graphics Lab', 'Motion Capture Database, mocap.cs.cmu.edu, com verba da NSF EIA-0196217', 'mocap.cs.cmu.edu'],
    ['Vozes', 'ElevenLabs', 'Vozes sintéticas, textos nossos', 'ElevenLabs']] },
  { nome: 'Cidade', linhas: [
    ['Ruas, pontos e plantas dos prédios', 'OpenStreetMap', '© colaboradores do OpenStreetMap, licença ODbL', 'OpenStreetMap'],
    ['Lotes, alturas, ladeiras e árvores', 'GeoSampa', 'Prefeitura de São Paulo, CC BY-SA 4.0. Dados adaptados, na mesma licença', 'GeoSampa'],
    ['Tempo ao vivo', 'Open-Meteo', 'Open-Meteo.com, CC BY 4.0', 'Open-Meteo'],
    ['Texturas e céus', 'Poly Haven e ambientCG', 'CC0', 'Poly Haven'],
    ['Marcas e lojas', 'Inventadas', 'Qualquer semelhança é coincidência']] },
  { nome: 'Veículos', linhas: [
    ['Carros da rua', 'subishi, rifdanzz, Nieve5677, lael.eugenio, tiunov.se, Milan_reVel1', 'CC BY 4.0, alterados e sem emblemas. Parte pela biblioteca pedrosoandre/carros', 'pedrosoandre/carros'],
    ['Ônibus e moto', 'QCY, Red Fox / nokillnando, andersonfo', 'CC BY 4.0, alterados', 'nokillnando'],
    ['Física do carro', 'Jolt Physics', 'Jorrit Rouwe, licença MIT', 'Jolt Physics']] },
  { nome: 'Som', linhas: [['Gravações', 'Joseph Sardin, escortmarius, AndrewAlexander, squareal, magnuswaker, qubodup, snardin42, dslrguide, vestibule-door', 'BigSoundBank e Freesound, CC0', 'BigSoundBank'], ['Armas', 'Free Firearm Sound Library', 'CC0', 'Free Firearm Sound Library']] },
  { nome: 'Dinheiro', linhas: [['Busto da Garoa, nas cédulas', 'Mary Harrsch', 'Fotografia, CC BY 2.0, alterada', 'Harrsch'], ['Piranha, na nota de 100', 'Allie_Caulfield', 'Fotografia, CC BY 2.0, alterada', 'Allie_Caulfield']] },
  { nome: 'Imagem e letra', linhas: [
    ['Motor de imagem', 'Three.js', 'Licença MIT', 'three.js'],
    ['Curva de cinema', 'AgX', 'Troy Sobotka; aproximação de Benjamin Wrensch, licença MIT', 'Wrensch'],
    ['Letra dos títulos', 'Meio-Fio', 'Asen Studios, licença SIL OFL'],
    ['Letra dos textos', 'Barlow', 'Jeremy Tribby, licença SIL OFL'],
    ['Letra da marca', 'Big Shoulders', 'Patric King, licença SIL OFL'],
    ['Lista completa', 'CREDITOS.md e LICENCAS.md', 'Na página do jogo, cada arquivo com autor, endereço e licença']] }];
export const emUso = (texto) => { const fora = [], t = texto.toLowerCase(); return { grupos: TODOS.map((g) => ({ nome: g.nome, linhas: g.linhas.filter((l) => !l[3] || t.includes(l[3].toLowerCase()) || !fora.push(l[1])).map((l) => l.slice(0, 3)) })).filter((g) => g.linhas.length), fora }; };
export const CREDITOS = emUso(TODOS.flatMap((g) => g.linhas.map((l) => l[3] || '')).join('\n')).grupos;
