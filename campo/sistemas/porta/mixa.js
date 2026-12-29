// O minijogo da mixa. ABSTRATO de propósito: um ângulo escondido e dois sinais. Não descreve, nem de longe, como uma fechadura funciona, e assim fica.
// Entra: o giro do jogador (graus, 0 a 180) e "forçar". Sai: clique (0 a 1, para o som) e vibra (0 a 1, para o controle). Mais nada.
import { criaSorte, lim } from '../base.js';

// largura: meia-largura do ponto certo, em graus. alcance: de que distância o sinal começa. erros: quantos a mixa aguenta. treino: quanto a habilidade alarga o ponto. firma: segundos parado no ponto até ele soltar. folego: segundos de uso até a mixa quebrar de cansada. auto: chance fixa e segundos do modo automático
export const PONTO = {
  1: { nome: 'comum', largura: 1.8, alcance: 46, erros: 3, auto: .38, autoSeg: 5, falso: 0, treino: .6, firma: .12, folego: 16 },
  2: { nome: 'reforçada', largura: 1.2, alcance: 36, erros: 2, auto: .33, autoSeg: 7, falso: 1, treino: .6, firma: .2, folego: 14 },
  3: { nome: 'multiponto', largura: .7, alcance: 23, erros: 1, auto: .30, autoSeg: 9, falso: 3, treino: .4, firma: .3, folego: 11 } };
export const GIRO = { passo: 1.5, calmo: 40, max: 150 };      // um clique a cada 1,5 grau; até 40 graus por segundo o sinal vem inteiro
export const MAX_MIXAS = 10, ESCORREGA = 8, FIRME = 12;      // FIRME: graus por segundo, abaixo disso conta como parado. graus que o ponto anda quando se força no lugar errado
export const criaBolso = ({ mixas = 0, habilidade = 0 } = {}) => ({ mixas: lim(mixas, 0, MAX_MIXAS), habilidade: lim(habilidade, 0, 1) });
export function guarda(bolso, n = 1){ const a = bolso.mixas; bolso.mixas = lim(a + n, 0, MAX_MIXAS); return bolso.mixas - a; }
// melhora devagar: umas 40 portas para chegar na metade
export function aprende(bolso, tranca, deu){ bolso.habilidade = lim(bolso.habilidade + (deu ? .014 + .006 * tranca : .003) * (1 - bolso.habilidade), 0, 1); }

// semente: a da porta no dia. O ponto nasce no mesmo lugar o dia todo e escorrega um pouco a cada erro: o jogador recomeça de perto, nunca do zero
export function criaMixa({ semente, tranca = 1, habilidade = 0 }){
  const T = PONTO[tranca], r = criaSorte(semente * 31 + 17), falsos = [], largura = T.largura * (1 + T.treino * habilidade); let ponto = r.entre(14, 166); for (let k = 0; k < T.falso; k++){ let a, n = 0; do a = r.entre(10, 170); while (Math.abs(a - ponto) < T.alcance * .8 && ++n < 30); falsos.push(a); }
  let ang = 90, vel = 0, erros = 0, resto = 0, chuva = 0, firme = 0, uso = 0;
  const brilho = (a) => { const d = Math.abs(a - ponto); return d <= largura ? 1 : lim(1 - (d - largura) / T.alcance, 0, 1) ** 2 * .86; };
  // ponto falso: vibra, mas o clique sai abafado. É assim que se separa um do outro
  const falso = (a) => { let m = 0; for (const f of falsos) m = Math.max(m, lim(1 - Math.abs(a - f) / 14, 0, 1) ** 2); return m; };
  const M = { tranca, get angulo(){ return ang; }, get erros(){ return erros; }, aguenta: T.erros, get cansaco(){ return lim(uso / T.folego, 0, 1); }, sinal: { clique: 0, vibra: 0, bate: false, livre: false, soltou: false, quebrou: false },
    // dt em s; quer: velocidade do giro, de -1 a 1; chuva 0 a 1 abafa o clique, não a vibração
    gira(dt, quer, c = 0){ chuva = c; vel = lim(quer, -1, 1) * GIRO.max; const a0 = ang; ang = lim(ang + vel * dt, 0, 180); const andou = Math.abs(ang - a0); resto += andou; const pressa = lim(1 - (Math.abs(vel) - GIRO.calmo) / (GIRO.max - GIRO.calmo) * .75, .25, 1), b = brilho(ang), f = falso(ang), S = M.sinal;
      S.bate = resto >= GIRO.passo; if (S.bate) resto %= GIRO.passo; S.clique = S.bate ? lim((.12 + .88 * Math.max(b, f * .35)) * pressa * (1 - .35 * chuva), 0, 1) : 0; S.vibra = lim(Math.max(b, f * .7) * pressa, 0, 1);
      // PONTO LIVRE: quase parado em cima do ponto certo. soltou toca uma vez (o som), livre fica (a vibração constante). Só o certo solta; o falso nunca
      const era = S.livre; firme = Math.abs(ang - ponto) <= largura && Math.abs(vel) <= FIRME ? firme + dt : 0; S.livre = firme >= T.firma; S.soltou = S.livre && !era; if (S.livre) S.vibra = 1;
      // a mixa cansa com o uso, a contar do primeiro giro; com o ponto livre ela descansa
      if ((uso > 0 || andou > 0) && !S.livre) uso += dt; S.quebrou = uso >= T.folego; return S; },
    // forçar: abre, avisa que entortou, ou quebra
    forca(){ if (Math.abs(ang - ponto) <= largura) return 'abriu'; ponto = lim(ponto + r.entre(-ESCORREGA, ESCORREGA), 8, 172); firme = 0; M.sinal.livre = false; return ++erros >= T.erros ? 'quebrou' : 'entortou'; },
    novaMixa(){ erros = 0; ang = 90; resto = 0; firme = 0; uso = 0; M.sinal.livre = M.sinal.quebrou = false; } };
  // só para teste: nunca vai para a tela nem para o som
  Object.defineProperty(M, 'segredo', { value: () => ({ ponto, largura, falsos }), enumerable: false });
  return M; }
