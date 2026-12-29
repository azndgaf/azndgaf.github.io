// Encaixe da interface no jogo (paulista/). Entra por campo/marca/ligar-interface.mjs; o main.js só chama UI.*. Aqui não há regra: o estado vem de main.js e da regra do Sistemas.
import { criaInterface, reais, h } from './interface.js?v=72'; import { CREDITOS } from './creditos.js?v=72';
const Q = new URLSearchParams(location.search), STILL = !!window.__STILL__, $ = (i) => document.getElementById(i), ARTE = (n) => new URL(`../../assets/abertura/arte-${n}.webp`, import.meta.url).href;
const lim = (v, a, b) => Math.max(a, Math.min(b, v)), le = (k, d) => { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch (e) { return d; } }, grava = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); return true; } catch (e) { return false; } };
const DIAS = ['Domingo', 'Segunda', 'Terça', 'Quarta', 'Quinta', 'Sexta', 'Sábado'], MES = ['jan', 'fev', 'mar', 'abr', 'mai', 'jun', 'jul', 'ago', 'set', 'out', 'nov', 'dez'], hm = (v) => { const m = Math.floor(v * 60 + .01) % 1440; return `${Math.floor(m / 60)}h${String(m % 60).padStart(2, '0')}`; }, quando = (t) => { const d = new Date(t); return `${d.getDate()} ${MES[d.getMonth()]}, ${d.getHours()}h${String(d.getMinutes()).padStart(2, '0')}`; };
const CHAVE = 'crime-hediondo-jogos', N_VAGAS = 6, TEXTOS = ['Trocar de roupa ou de carro muda o que a testemunha descreveu. Faça isso longe dos olhos dela.', 'Perderam você de vista? Fique longe do círculo no mapa até a busca esfriar.', 'Aperte Tab para ver de novo o objetivo, o dinheiro e o mapa.', 'Quem vê o crime pode ligar para a polícia. Menos gente em volta, menos ligação.'];

let ui = null, J = null, raiz = null, pausa = false, carregando = !STILL, noMenu = false, foto = null, dicas = {}, D = { lugar: ['', ''], leg: 0 }, soltouDeProposito = false, tMapa = 0, tAuto = 0, onde = '', msg = null, cVista = '';
const OP = { legendaTam: 5, legendaFundo: 0, escala: 5, aparece: 0, mapa: 0, alerta: 0, movimento: 0, volume: 8, ...le('crime-hediondo-opcoes', {}) };

const pronta = STILL ? Promise.resolve(null) : (async () => {
  raiz = document.createElement('div'); raiz.id = 'ih-raiz'; document.body.append(raiz); const mapa = await (await fetch(new URL('mapa.json', import.meta.url))).json().catch(() => null), u = await criaInterface({ raiz, mapa });
  if ($('err').style.display === 'block'){ raiz.remove(); document.body.classList.remove('ih-on'); return null; }      // sem WebGL: fica a tela de entrada, com o aviso
  ui = u; window.__ui = u; if (matchMedia('(prefers-reduced-motion:reduce)').matches) OP.movimento = 1; document.body.classList.add('ih-on'); aplica(); if (!noMenu && carregando) cargaTela();
  new MutationObserver(() => document.body.classList.toggle('ih-tela', !!u.tela)).observe(u.el, { attributes: true, attributeFilter: ['class'] }); return u; })().catch((e) => { console.error('Interface:', e); document.body.classList.remove('ih-on'); return null; });
// se o jogo cair na carga, volta a tela que mostra o erro
addEventListener('error', () => { if ($('err')?.style.display === 'block'){ document.body.classList.remove('ih-on'); raiz?.remove(); ui = null; } });

function aplica(){ ui?.opcoes({ escala: .75 + OP.escala * .05, legenda: .7 + OP.legendaTam * .06, fundoLegenda: !!OP.legendaFundo, calmo: !!OP.movimento, alerta: OP.alerta ? 'laranja' : 'vermelho', aparece: ['quando', 'sempre', 'nada'][OP.aparece] }); J?.volume?.(OP.volume / 10); }

// ---------- carga
const arte = ['elevado', 'metro', 'boteco', 'feirante'][Math.floor(Date.now() / 6e4) % 4], firme = () => !!window.__jogavel && !$('vela') && window.__placaOk !== false;      // e a fila da placa zerada (js/naotrava.js)
function cargaTela(){ document.documentElement.style.setProperty('--arte', `url("${ARTE(arte)}")`); ui.carga({ arte: ARTE(arte), titulo: 'Avenida Paulista', texto: TEXTOS[Math.floor(Date.now() / 6e4) % TEXTOS.length] }); }
// o véu do MASP sai depois do resto: a barra guarda o último quinto para ele
let pCarga = 0; const vigia = STILL ? 0 : setInterval(() => { if (!ui) return; const p = lim((window.__cargaTotal || 0) * .8 + ($('vela') ? 0 : .2 * (window.__jogavel ? .3 + .7 * (window.__ensaio || 0) : 0)), 0, 1); pCarga = Math.max(pCarga, p); if (ui.tela === 'carga' && carregando){ ui.progresso(pCarga); const b = ui.el.querySelector('.t-carga .b'); if (b){ let f = b.querySelector('.falta'); if (!f){ f = document.createElement('p'); f.className = 'falta'; f.style.cssText = 'opacity:.72;font-size:calc(var(--u)*18)'; f.setAttribute('role', 'status'); b.append(f); } const x = (window.__falta ? window.__falta() : 'Carregando') + '.'; if (f.textContent !== x) f.textContent = x; } }
  if (J && firme()){ clearInterval(vigia); carregando = false; if (J.dentro() && ui.tela === 'carga') comeca(); } }, 200);
function comeca(){ ui.fecha(); pausa = false; const f = depoisDaCarga, g = !f && Q.has('jogo') && jogos()[+Q.get('jogo')]; depoisDaCarga = null; if (f) f(); else if (g) abreJogo(g); }
let depoisDaCarga = null;
function entra(f){ noMenu = false; depoisDaCarga = f || null; J.entra(); if (firme()) comeca(); else cargaTela(); }

// ---------- jogos gravados
const jogos = () => { const l = le(CHAVE, []); return Array.from({ length: N_VAGAS }, (_, i) => l[i] || null); }, temJogo = () => jogos().filter(Boolean).sort((a, b) => b.t - a.t)[0];
const porQueNao = () => J.dirigindo() ? 'Desça do carro para salvar.' : J.voando() ? 'Pouse o drone para salvar.' : (J.policia()?.nivel || 0) ? 'Com a polícia atrás de você não dá para salvar.' : J.missao() && !['procura', 'padaria', 'fim'].includes(J.missao().ciclo.fase) ? 'Termine o que está fazendo para salvar.' : '';
function retrato(){ const p = J.pose(), M = J.missao(), r = J.relogio(), c = M && M.ciclo.conta; return { t: Date.now(), v: window.__VERSAO__, nome: D.lugar[0] || 'Avenida Paulista', p, h: r.h, dia: r.dia, modo: r.modo, quem: J.quem(), missao: M ? JSON.parse(JSON.stringify(M.ciclo.salva())) : null, vivo: c ? c.vivo : null, conta: c ? c.conta : null, foto }; }
function salva(i){ const l = jogos(); l[i] = retrato(); if (grava(CHAVE, l)) return true; for (const x of l) if (x && x !== l[i]) x.foto = null; return grava(CHAVE, l); }      // sem espaço no navegador, as fotos velhas saem antes do jogo
const vagas = () => jogos().map((j, i) => j ? { auto: !i, nome: j.nome, quando: quando(j.t), foto: j.foto, linhas: [['Hora no jogo', `${DIAS[j.dia] || ''}, ${hm(j.h)}`], ...(j.vivo === null || j.vivo === undefined ? [['Modo', 'Passeio livre']] : [['No bolso', reais(j.vivo)], ['Na conta', reais(j.conta || 0)]])] } : { auto: !i, vazio: true });
// em placa fraca o jogo sobe sem a rua viva, e a missão precisa dela: a página reabre com ela ligada
function recomeca(i){ const u = new URL(location.href); for (const k of ['jogo', 'x', 'y', 'z', 'yaw', 'pitch', 'hora', 'modo']) u.searchParams.delete(k); u.searchParams.set('missao', '1'); u.searchParams.set('entrar', '1'); if (i !== undefined) u.searchParams.set('jogo', i); else { u.searchParams.set('modo', 'sol'); u.searchParams.set('hora', '18:18'); } location.href = u; }
async function abreJogo(j){ if (j.missao && !J.temRua()){ recomeca(jogos().findIndex((x) => x && x.t === j.t)); return; } ui.el.querySelector('.grana')._v = undefined; J.troca(j.quem); if (j.missao){ const M = await J.abreMissao(); if (!M) return; volta(M.ciclo, j.missao); } else J.fechaMissao(); J.poe(j.p, j); ui.lugar(j.nome); }
// o ciclo do Sistemas só volta a um ponto salvo pelo caminho da morte. Enquanto não houver ciclo.abre(), passo por ele num instante, sem tela
function volta(C, d){ if (C.abre){ C.abre(d); return; } for (let i = 0; i < 40 && ['viagem', 'detido', 'hospital', 'morto'].includes(C.fase); i++) C.passo(.25, {}); if (C.fase === 'desmanche') C.faz('larga'); if (C.fase === 'fim') C.faz('de_novo'); Object.assign(C.salva(), JSON.parse(JSON.stringify(d))); C.jogador.saude.morto = true; C.passo(0, {}); for (let i = 0; i < 40 && C.fase === 'morto'; i++) C.passo(.25, {}); C.avisos(); }

// ---------- menus
const FORA = () => [...(temJogo() ? [['Continuar', temJogo().nome, `${quando(temJogo().t)}.${temJogo().vivo != null ? ` ${reais(temJogo().vivo)} no bolso.` : ''}`, () => { const j = temJogo(); entra(() => abreJogo(j)); }]] : []), ['Novo jogo', 'O primeiro serviço', 'Em teste. O que está gravado continua guardado.', () => !J.temRua() ? recomeca() : entra(async () => { const M = await J.abreMissao(); if (M) ui.cartao({ titulo: 'O primeiro serviço', texto: `Avenida Paulista, ${DIAS[J.relogio().dia].toLowerCase()}, ${hm(J.relogio().h)}` }); })], ['Passear', 'A cidade, sem missão', 'Andar, dirigir e conversar com quem passa.', () => entra()], ['Carregar', 'Carregar', `${jogos().filter(Boolean).length} de ${N_VAGAS} espaços usados.`, () => telaJogos('carregar', menuFora)]];
const COMUNS = (volta) => [['Personagem', J.quem() === 'jogadora' ? 'Ela' : 'Ele', 'Quem você é na rua.', () => telaQuem(volta)], ['Opções', 'Opções', 'Imagem, tela, som e legenda.', () => telaOpcoes(volta)], ['Créditos', 'Créditos', 'Quem fez e o que foi usado.', () => ui.creditos({ grupos: CREDITOS, voltar: volta })]];
function monta(l, i, voltar){ ui.menu({ itens: l.map(([nome, titulo, texto, f]) => ({ nome, titulo, texto, f })), i: Math.max(0, i), ao: (x) => { ultimo = x.nome; x.f(); }, voltar }); }
let ultimo = '', tAbriu = 0;
function menuFora(){ noMenu = true; pausa = false; const l = [...FORA(), ...COMUNS(menuFora)]; monta(l, l.findIndex((x) => x[0] === ultimo), () => 0); ui.el.querySelector('.t-menu .pe').lastChild.remove(); }
function menuPausa(){ if (!ui || !J?.dentro() || carregando || noMenu) return; const nao = porQueNao(); if (!pausa){ pausa = true; tAbriu = performance.now(); ultimo = ''; J.solta(); J.som(false); querFoto = true; } const l = [['Continuar', D.lugar[0], `${DIAS[J.relogio().dia]}, ${hm(J.relogio().h)}.`, despausa], ['Salvar', 'Salvar', nao || 'Grava o lugar, a hora e o dinheiro. O carro fica na rua.', () => telaJogos('salvar', menuPausa)], ['Carregar', 'Carregar', 'O que não foi gravado se perde.', () => telaJogos('carregar', menuPausa)], ...COMUNS(menuPausa), ['Sair', 'Voltar ao começo', 'O que não foi gravado se perde.', () => { location.href = location.pathname + '?abertura=0'; }]]; monta(l, l.findIndex((x) => x[0] === ultimo), despausa); }
function despausa(){ ui.fecha(); pausa = false; J.som(true); J.prende(); }
function telaJogos(modo, voltar, i = modo === 'salvar' ? 1 : 0){ ui.jogos({ modo, i, vagas: vagas(), aviso: modo === 'salvar' ? porQueNao() : '', voltar, ao: (v, n) => { if (modo === 'salvar'){ if (salva(n)) telaJogos(modo, voltar, n); const z = ui.el.querySelector('.t-jogos .diz'); z.textContent = jogos()[n] ? 'Gravado.' : 'O navegador não deixou gravar.'; return; } const j = jogos()[n]; if (noMenu) entra(() => abreJogo(j)); else { J.tiraDoCarro(); abreJogo(j).then(despausa); } }, apaga: (v, n) => { const l = jogos(); l[n] = null; grava(CHAVE, l); telaJogos(modo, voltar, n); } }); }
function telaQuem(voltar){ const R = (n) => new URL(`personagem/${n}.webp`, import.meta.url).href; ui.personagem({ i: J.quem() === 'jogadora' ? 1 : 0, voltar, ao: (p) => { J.troca(p.id); voltar(); }, quem: [{ id: 'jogador', nome: 'Ele', retrato: R('ele'), texto: 'Voz de homem nas conversas e nos pensamentos.' }, { id: 'jogadora', nome: 'Ela', retrato: R('ela'), texto: 'Voz de mulher nas conversas e nos pensamentos.' }] }); }
function telaOpcoes(voltar){ const o = (nome, k, ops, texto) => ({ nome, texto, ops, i: OP[k], f: (l) => { OP[k] = l.i; } }), n = (nome, k, texto) => ({ nome, texto, v: OP[k], f: (l) => { OP[k] = l.v; } }), j = (nome, k, ops, texto) => ({ nome, texto, ops, i: J.ajuste(k), f: (l) => J.ajuste(k, l.i) });
  ui.ajustes({ voltar, ao: (l) => { l.f(l); grava('crime-hediondo-opcoes', OP); aplica(); }, grupos: [
    { nome: 'Imagem', linhas: [j('Qualidade', 'qualidade', ['Automática', 'Baixa', 'Média', 'Ultra'], 'Automática baixa ou sobe sozinha, conforme a sua placa de vídeo aguenta.'), j('Borrão ao girar', 'borrao', ['Sem borrão', '15%'], 'Um rastro leve quando a câmera gira.'), j('Câmera a pé', 'camPe', ['Primeira pessoa', 'Perto', 'Longe'], 'A tecla V também troca.'), j('Câmera no carro', 'camCarro', ['Atrás, longe', 'No banco', 'Atrás, perto'], 'A tecla V também troca.')] },
    { nome: 'Tela', linhas: [n('Tamanho da interface', 'escala', 'Aumenta tudo na tela de uma vez.'), o('O que aparece', 'aparece', ['Só quando precisa', 'Sempre', 'Nada'], 'Só quando precisa: cada peça surge quando muda e some em seguida. Tab mostra tudo de novo.'), o('Mapa', 'mapa', ['Gira com você', 'Parado', 'Escondido'], 'Girar com você ou ficar parado, com a avenida deitada.'), o('Cor de alerta', 'alerta', ['Vermelho e verde', 'Laranja e azul'], 'Para quem confunde vermelho com verde.'), o('Movimento', 'movimento', ['Normal', 'Reduzido'], 'Reduzido: sem luz piscando e sem peça deslizando.')] },
    { nome: 'Som e legenda', linhas: [n('Volume', 'volume', 'Tudo de uma vez: rua, carros e vozes.'), j('Legenda', 'legenda', ['Desligada', 'Ligada'], 'O que as pessoas dizem, escrito embaixo. A tecla K também troca.'), n('Tamanho da legenda', 'legendaTam', ''), o('Fundo da legenda', 'legendaFundo', ['Sombra', 'Escuro'], 'O fundo escuro ajuda em cena muito clara.')] }] }); }

// ---------- teclas: a tela aberta engole tudo; na rua, Tab mostra de novo o que sumiu. Nas telas da missão, o número escolhe a linha
const DA_MISSAO = new Set(['nego']);
function tecla(e){ if (!ui || !J) return; if (e.code === 'Escape' && performance.now() - tAbriu < 250){ e.preventDefault(); e.stopImmediatePropagation(); return; } if (e.target && /^(SELECT|INPUT|TEXTAREA)$/.test(e.target.tagName)) return; if (ui.tela === 'cartao') { if (/Enter|Escape|Space/.test(e.code)){ ui.fecha(); e.preventDefault(); e.stopImmediatePropagation(); } return; }
  if (ui.tela){ if (DA_MISSAO.has(ui.tela) && /^(Digit|Numpad)[1-9]$/.test(e.code)){ if (!e.repeat && msg) msg.escolhe(+e.code.slice(-1) - 1); e.preventDefault(); e.stopImmediatePropagation(); return; } if (DA_MISSAO.has(ui.tela) && e.code === 'Escape' && !e.repeat){ menuPausa(); } else ui.aoTeclar(e); if (!e.ctrlKey && !e.metaKey && !/^F\d/.test(e.key)) { e.preventDefault(); e.stopImmediatePropagation(); } return; }
  if (e.code === 'Tab' && J.dentro()){ ui.lembra(); e.preventDefault(); e.stopImmediatePropagation(); } else if (e.code === 'Escape' && !e.repeat && !J.conversando()){ menuPausa(); e.stopImmediatePropagation(); } }

let querFoto = false;
const NIVEL = (p) => p && p.nivel ? p : null;
export const UI = {
  quieto: false,      // true: a troca de clima feita pelo menu não vira aviso na tela
  get pausa(){ return pausa; }, get ui(){ return ui; }, get legendaVisivel(){ return !!ui && ui.el.querySelector('.leg').classList.contains('on'); }, pronta,
  // rolagem de créditos do fim do jogo. acabou() roda uma vez, no fim ou quando o jogador pula; sem ela, volta ao menu
  fim(acabou){ if (!ui || !J) return; pausa = true; J.solta(); J.livraMouse(); ui.rolagem({ grupos: CREDITOS, acabou: () => { ui.fecha(); if (acabou){ pausa = false; acabou(); } else menuFora(); } }); },
  // main.js entrega aqui o que a interface lê e o que ela pode mandar
  async liga(jogo){ J = jogo; addEventListener('keydown', tecla, true); if (!(await pronta)) return; aplica(); J.foco();
    raiz.addEventListener('click', (e) => { const s = e.target.closest?.('.dica>span'); if (s) J.acao(s.querySelector('kbd').textContent); });
    window.__abre?.terminou?.then(() => { if (!J.dentro()) menuFora(); }); addEventListener('pagehide', () => { if (J.dentro() && !noMenu && !carregando && !porQueNao()) salva(0); }); },
  // quando o jogador é solto do mouse (Esc no navegador), abre a pausa. M solta de propósito
  soltouMouse(){ if (soltouDeProposito){ soltouDeProposito = false; return; } if (ui && !ui.tela && document.hasFocus()) menuPausa(); }, vaiSoltar(){ soltouDeProposito = true; },
  lugar(n, s){ D.lugar = [n, s]; if (ui && J?.dentro() && !carregando) ui.lugar(n, s); },
  legenda(q){ if (ui) ui.legenda(q); },
  // DICA (a mensagem de celular): o html dela só tem texto e <kbd>
  recado(d){ if (!ui) return false; const p = [...new DOMParser().parseFromString(d.html, 'text/html').body.childNodes].map((x) => x.nodeName === 'KBD' ? h('kbd', '', x.textContent) : x.textContent); ui.aviso({ app: 'recado', titulo: d.de, texto: p, dura: d.seg || 9 }); return true; }, tiraRecado(){ if (ui) ui.tira(ui.el.querySelector('.zap')); },
  dicas(gente, carro){ dicas.gente = gente; dicas.carro = carro; },
  carro(c){ if (ui) ui.carro(c); }, objetivo(o){ if (ui) ui.objetivo(o); },
  // a missão do Sistemas (js/rua/missao.js) chama a cada quadro no lugar das telas dela
  missao(m){ msg = m; },
  // depois de desenhar cada quadro
  quadro(cv, dt){ if (!ui || !J) return; if (querFoto){ querFoto = false; try { const c = document.createElement('canvas'), g = c.getContext('2d'), k = Math.max(480 / cv.width, 270 / cv.height), w = cv.width * k, a = cv.height * k; c.width = 480; c.height = 270; g.drawImage(cv, (480 - w) / 2, (270 - a) / 2, w, a); foto = c.toDataURL('image/webp', .72); if (!porQueNao()) salva(0); } catch (e) { /* sem foto */ } }
    if (!J.dentro() || carregando || pausa || noMenu) return; missaoTela(dt); if (ui.tela) return;
    if ((tMapa -= dt) <= 0){ tMapa = 1 / 16; const p = J.pose(), pol = NIVEL(J.policia()), M = msg && msg.C, o = M && M.objetivo(), alvo = o && o.alvo; if (OP.mapa < 2) ui.mapa({ x: p.x, z: p.z, rumo: Math.atan2(-Math.cos(p.yaw), -Math.sin(p.yaw)), raio: J.dirigindo() ? 240 : 150, norteFixo: OP.mapa === 1, sempre: !!(J.dirigindo() || pol || alvo) || undefined, alvo: alvo || null, busca: pol && !pol.visto && pol.raio ? { x: pol.x, z: pol.z, raio: pol.raio } : null, pontos: [...PONTOS, ...(pol ? J.viaturas().map((v, i) => ({ x: v.x, z: v.z, cor: (performance.now() / 400 + i & 1) ? '#ff3b36' : '#4b97ff', prende: true })) : [])] }); else ui.mapa(null);
      if (!(J.dirigindo() || pol || alvo) && !tirouMapa){ tirouMapa = true; ui.mostra(ui.el.querySelector('.mapa'), 8); } else if (J.dirigindo() || pol || alvo) tirouMapa = false;
      ui.procurado(pol); const s = J.saude(); if (s) ui.vida(s); }
    const l = []; if (!J.conversando()){ if (dicas.gente) l.push(['E', 'Falar']); if (msg) l.push(...msgDicas()); else if (dicas.carro) l.push(['F', 'Entrar no carro']); } const k = l.join('|'); if (k !== cVista || l.length){ cVista = k; ui.dica(...l); }
    if ((tAuto += dt) > 120){ tAuto = 0; if (!porQueNao()) salva(0); } }
};
let tirouMapa = false; const PONTOS = [];
fetch(new URL('mapa.json', import.meta.url)).then((r) => r.json()).then((m) => PONTOS.push(...(m.pontos || []))).catch(() => 0);
addEventListener('pointerdown', () => { const a = window.__dbgAC; if (a && a.state === 'suspended' && !pausa) a.resume(); });

// ---------- a missão: objetivo, dinheiro e as telas de cada fase
const msgDicas = () => ['tomando'].includes(msg.C.fase) ? [] : msg.ops().slice(0, 3).map((x, i) => [i ? String(i + 1) : 'F', x.id === 'toma' && x.alvo && x.alvo.nome !== 'Carro' ? `Tomar: ${x.alvo.nome}, ${x.alvo.ano}` : x.nome]).filter((x) => x[1]);
let faseT = '', tFase = 0, marcaN = '', avisoAntes = '';
const pulaEspera = () => { for (let i = 0; i < 40 && ['viagem', 'detido', 'hospital', 'morto'].includes(msg.C.fase); i++) msg.C.passo(.25, {}); };
function missaoTela(dt){ if (!msg) return; const { C, conta } = msg, f = C.fase, e = reais; if (!ui.tela) ui.dinheiro(conta.vivo);
  if (f !== faseT){ const era = faseT; faseT = f; tFase = 0; marcaN = ''; if (['viagem', 'detido', 'hospital', 'morto', 'desmanche', 'balcao', 'fim'].includes(era) && ui.tela && ui.tela !== 'cartao') ui.fecha(); const d = C.detido, r = J.relogio();
    if (['viagem', 'detido', 'hospital', 'morto', 'desmanche', 'balcao', 'fim'].includes(f)) J.livraMouse();
    if (f === 'viagem') ui.carga({ arte: ARTE('elevado'), titulo: 'Zona industrial da Mooca', texto: '35 minutos depois.' });
    if (f === 'detido' && d) ui.preso({ ao: pulaEspera, linhas: [['Detido', `${d.horas} horas`], ['Multa', d.multa ? e(d.multa) : 'Sem multa'], ...(d.levou ? [['Dinheiro vivo apreendido', e(d.levou)]] : []), ['Armas', 'Recolhidas'], ['Carro', 'Devolvido ao dono']] });
    if (f === 'hospital' && d) ui.hospital({ ao: pulaEspera, nome: 'Sem documento', entrada: hm(r.h), saida: hm((r.h + d.horas) % 24), texto: d.como === 'hospital' ? 'Pronto-socorro público, sem custo. Uma ambulância trouxe você.' : `Pronto-socorro público, sob guarda. Depois, a delegacia. ${d.multa ? 'Multa de ' + e(d.multa) + '.' : ''}` });
    if (f === 'morto') ui.morreu({ ao: pulaEspera, texto: 'A história volta ao último ponto salvo.' });
    if (f === 'fim'){ const q = C.resumo || {}; ui.fim({ ao: () => msg.escolhe(0), titulo: 'Serviço feito', texto: `O primeiro serviço, ${Math.max(1, Math.round((q.tempo || 0) / 60))} min`, linhas: [['Vendidos', String(q.vendas ?? 0)], ['Recebido', e(q.ganho || 0)], ['Na padaria', '− ' + e(q.gastou || 0)], ['No bolso', e(conta.vivo), true]] }); }
    if (['metro', 'comprou', 'solto'].length && era && f === 'padaria' && !porQueNao()) salva(0); }
  tFase += dt; if (f === 'viagem') ui.progresso(tFase / 4);
  if (f === 'desmanche' || f === 'balcao'){ const B = C.balcao, l = msg.ops(), av = msg.aviso(), t = f === 'balcao' && B ? (B.linhas.length ? '' : 'O que vai ser?') : av && !av.startsWith('Zona') ? av : l.some((x) => x.id === 'limpa') ? 'O carro tem rastreador. Quem compra não quer ele assim.' : l.some((x) => x.id === 'vende') ? 'Cada um paga um preço.' : 'Está tudo fechado.', k = l.map((x) => x.id + x.nome + (x.ok === false)).join() + '|' + t + '|' + (B ? B.total + ',' + B.linhas.length : ''); if (k !== marcaN || ui.tela !== 'nego'){ marcaN = k; ui.negocio({ arte: f === 'desmanche' ? ARTE('elevado') : null, titulo: f === 'balcao' ? 'Panificadora Flor da Augusta' : 'Desmanche', texto: t, linhas: f === 'balcao' && B && B.linhas.length ? [...B.linhas.map((x) => [x.nome, x.preco !== undefined ? e(x.preco) : '']), ['Total', e(B.total), true]] : null, acoes: l.map((x) => ({ nome: x.nome, nota: x.nota || '' })), ao: msg.escolhe }); } return; }
  if (ui.tela) return; const o = C.objetivo(), n = o.alvo ? o.alvo.nome || (f === 'padaria' ? 'Flor da Augusta' : f === 'a_pe' ? 'Seu carro' : 'Saída da avenida') : '', p = J.pose(); ui.objetivo(f === 'tomando' ? null : { texto: o.texto, alvo: n ? { nome: n } : undefined, metros: o.alvo ? Math.hypot(o.alvo.x - p.x, o.alvo.z - p.z) : undefined });
  const av = msg.aviso(); if (av !== avisoAntes){ avisoAntes = av; if (av && !J.falando()) ui.legenda({ texto: av }); } }
