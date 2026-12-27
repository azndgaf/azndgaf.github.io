// Térreos reais da avenida, lote por lote, do levantamento do testador no local (recados BR e BT), com os x ajustados aos contornos do OpenStreetMap.
// x é o do jogo (número menos 1578); lado 1 = par (MASP), -1 = ímpar (parque). As medidas vieram de estimativa visual: erro de alguns metros.
// tipo do térreo: lojas (fileira de lojas, o padrão), lobby (vidro recuado, sem loja), cego (muro, portão ou tapume), classica (base de pedra com
// aberturas altas e escuras), pilotis (térreo aberto), departamento (uma loja só em toda a frente), tapume (obra).
// Marcas continuam fictícias; nada aqui copia a identidade de empresa real.
export const QUADRAS = [
  { x0: -320, x1: -287, lado: 1, tipo: 'lobby', frente: 25, extras: ['portico'], nota: 'torre de vidro escuro atrás de pórtico de concreto de 8 m, jardim; sem loja' },
  { x0: -287, x1: -244, lado: 1, tipo: 'lobby', frente: 23, nota: 'duas torres de vidro bronze, praça; sem loja' },
  { x0: -233, x1: -160, lado: 1, tipo: 'lobby', frente: 22, nota: 'caixa de vidro preto sobre faixa terracota a 7 m; uma agência de banco de 20 m; entrada com treliça de madeira' },
  { x0: -142, x1: -102, lado: 1, tipo: 'classica', frente: 26, nota: 'torre de granito bege-rosado, base clássica de aberturas altas; sem loja' },
  { x0: -99, x1: -78, lado: 1, tipo: 'lobby', frente: 20, nota: 'prédio baixo de pedra bege com agência de banco e rampa de garagem' },
  { x0: 53, x1: 97, lado: 1, tipo: 'tapume', frente: 23, nota: 'esquina com quiosque antigo; prédio em obra com tapume azul' },
  { x0: 97, x1: 125, lado: 1, tipo: 'classica', frente: 22, nota: 'torre branca de janelas quadradas e torre creme sobre colunata; sem loja' },
  { x0: 139, x1: 188, lado: 1, tipo: 'classica', frente: 26, nota: 'embasamento de granito marrom de 4 andares, pilares de pedra, agência de banco' },
  { x0: 218, x1: 249, lado: 1, tipo: 'pilotis', frente: 37, nota: 'torre de vidro azul com grelha de concreto sobre pilotis de pé-direito duplo, praça' },
  { x0: 273, x1: 307, lado: 1, tipo: 'lobby', frente: 34, nota: 'cortina de vidro azul-esverdeado, palmeiras-imperiais e cerca viva' },
  { x0: -298, x1: -284, lado: -1, tipo: 'cego', frente: 25, nota: 'prédio baixo cego bege com portão de enrolar e tapume' },
  { x0: -282, x1: -245, lado: -1, tipo: 'pilotis', frente: 23, nota: 'FIESP: pirâmide de metal escuro perfurado, térreo aberto e recuado' },
  { x0: -245, x1: -204, lado: -1, tipo: 'lobby', frente: 25, nota: 'pavilhão baixo e torre de vidro marrom; quiosque de teto vermelho na calçada' },
  { x0: -174, x1: -140, lado: -1, tipo: 'lojas', frente: 27, extras: ['telao', 'letreiro_topo'], nota: 'loja preta de dois níveis com telão de LED; prédio preto com letreiro no topo' },
  { x0: -140, x1: -114, lado: -1, tipo: 'lojas', frente: 30, nota: 'loja com o andar de cima inteiro como placa; agência de banco de fachada branca; papelaria' },
  { x0: -114, x1: -87, lado: -1, tipo: 'lojas', frente: 26, extras: ['arcada'], nota: 'arcada de quatro arcos de concreto creme, 6 m de altura e 6 m de vão, lojas de comida no fundo' },
  { x0: -88, x1: -60, lado: -1, tipo: 'lojas', frente: 25, extras: ['marquise_marrom'], nota: 'torre de vidro bronze sobre embasamento com marquise marrom a 6 m, 4 m de balanço' },
  { x0: 133, x1: 182, lado: -1, tipo: 'departamento', frente: 22, marca: 12, extras: ['marquise_marca'], nota: 'loja de departamento de moda em dois andares, marquise contínua a 4,5 m, nome nas duas pontas' },
  { x0: 191, x1: 223, lado: -1, tipo: 'classica', frente: 22, nota: 'torre estreita clara e torre clássica bege' },
  { x0: 226, x1: 248, lado: -1, tipo: 'lojas', frente: 22, nota: 'casarão histórico branco de 2 andares, hoje lanchonete (pendente: ainda é um prédio comum no jogo)' },
];
export const TIPO_COD = { lojas: 0, lobby: 1, cego: 2, classica: 3, pilotis: 4, departamento: 5, tapume: 6 };
