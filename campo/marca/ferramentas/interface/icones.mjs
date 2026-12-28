// Ícones da interface: malha de 24, cheios, canto reto, uma cor (currentColor). Desenho nosso. node icones.mjs
import { writeFileSync, mkdirSync, readFileSync, rmSync } from 'node:fs';
import { ICONES } from '../../../sistemas/tela/icones.js';
const S = new URL('../../interface/icones/', import.meta.url).pathname; mkdirSync(S, { recursive: true });
const p = (d) => `<path fill-rule="evenodd" d="${d}"/>`, c = (x, y, r) => `M${x - r} ${y}a${r} ${r} 0 1 0 ${2 * r} 0a${r} ${r} 0 1 0 ${-2 * r} 0z`, t = (d, w = 2) => `<path d="${d}" fill="none" stroke="currentColor" stroke-width="${w}" stroke-miterlimit="10"/>`;
export const I = {
  dinheiro: p('M1 6h22v12H1zM3 8v8h18V8z' + c(12, 12, 2.6)) + p('M4.5 9.500h2v2h-2zM17.500 12.500h2v2h-2z'),
  objetivo: p('M12 1.500L19.500 9 12 22.500 4.500 9z' + c(12, 9, 2.6)),
  vida: p('M9 3h6v6h6v6h-6v6H9v-6H3V9h6z'),
  colete: p('M6 2h3l1 4h4l1-4h3v6l2 3v11h-7.200v-8h-1.600v8H4V11l2-3z'),
  policia: p('M12 1.500l3 2.200h5.500v8.300c0 5-4 8.300-8.500 10.500C7.500 20.300 3.500 17 3.500 12V3.700H9zM12 7l-1.500 3.500H7l2.800 2.300-1 3.700L12 14.300l3.200 2.200-1-3.700L17 10.500h-3.500z'),
  visto: p('M12 5c5 0 8.500 3.800 10.500 7-2 3.200-5.500 7-10.500 7S3.500 15.200 1.500 12C3.500 8.800 7 5 12 5z' + c(12, 12, 4.3) + c(12, 12, 2)),
  perdido: p('M12 5c5 0 8.500 3.800 10.500 7-2 3.200-5.500 7-10.500 7S3.500 15.200 1.500 12C3.500 8.800 7 5 12 5z' + c(12, 12, 4.3)) + `<path d="M3.500 21L20.500 3" stroke="currentColor" stroke-width="2.4"/>`,
  ligando: p('M5 2h4.500l1.500 6-2.700 2c1 2.400 2.500 4 5 5.200l2.200-2.700 6 1.700V19c0 1.700-1.300 3-3 3C10 22 2 14 2 5c0-1.700 1.300-3 3-3z') + t('M14.500 2.500a8 8 0 0 1 7 7M14.500 6a4.500 4.500 0 0 1 3.500 3.500', 1.8),
  celular: p('M6 1h12v22H6zM8 4v14h8V4zM10.500 19.700h3v1.300h-3z'),
  combustivel: p('M3 2h11v20H3zM5.200 4.500V10h6.600V4.500z') + t('M14 12h2.500v6.500a1.700 1.700 0 0 0 3.400 0V8.500L16.500 5', 1.8),
  motor: p('M8 4h8v2h-3v2h4l2 3h1V9h2.500v10H20v-3h-1.500L16 20H9l-3-3H4v2.500H1.500V9H4v2.500h2L8 8h3V6H8z'),
  pneu: p(c(12, 12, 10.5) + c(12, 12, 6.5)) + p(c(12, 12, 2)) + t('M12 6v4M12 14v4M6 12h4M14 12h4', 1.6),
  farol: p('M12 5v14C5.500 19 2 15.800 2 12s3.500-7 10-7z') + t('M14.500 6.500L22 5M14.500 10.200L22.500 9.500M14.500 13.800l8 .7M14.500 17.500L22 19', 1.8),
  oficina: p('M21.500 6.200a6 6 0 0 1-8 7L6 21.200 2.800 18l8-7.500a6 6 0 0 1 7-8L14.500 6l.6 2.900 2.900.6z'),
  a_pe: p(c(13, 3.4, 2.2)) + p('M10.500 6.500h4L16 11l3.500 1.500-.8 1.900L14.500 12.600l-.7-1.800-1 4 3.200 3.200.8 5h-2.400l-.7-4-3.900-3.700L8.500 23H6l2.200-9.500.9-4L7 11v3.500H5V9.800z'),
  carro: p('M5.500 5h13l2.300 6 1.700 1.500V20H19v-2H5v2H1.500v-7.500L3.200 11zM7 7l-1.300 3.700h12.600L17 7z' + c(5.6, 14.3, 1.4) + c(18.4, 14.3, 1.4)),
  moto: t('M9.500 16.500h4.500l3-7.500h-3.500M5 10h4.500l4 3.500M17 9l2 5.500M16 6.500h-3', 2.2) + p(c(5, 16.5, 4) + c(5, 16.5, 1.8) + c(19.2, 16.5, 4) + c(19.2, 16.5, 1.8)),
  bicicleta: t('M5.500 16l4-8h6l3.200 8M9.500 8l4 8h-8M13.500 16l2.500-8L15 5h3M7.500 7h4', 1.7) + p(c(5.5, 16, 4.6) + c(5.5, 16, 3) + c(18.7, 16, 4.6) + c(18.7, 16, 3)),
  onibus: p('M4 2h16v17h-1.500v3h-3v-3h-7v3h-3v-3H4zM6 6v6.500h12V6zM8 3.300h8v1.400H8z' + c(7.3, 15.7, 1.3) + c(16.7, 15.7, 1.3)),
  metro: p('M6 2h12l2 3v12l-2.500 2 2.500 3h-2.700L15 19H9l-2.300 3H4l2.500-3L4 17V5zM6.300 6v6h4.700V6zM13 6v6h4.700V6z' + c(8, 15.3, 1.3) + c(16, 15.3, 1.3)),
  casa: p('M12 2.500l10.500 9-1.500 1.800-1.500-1.300V21h-6v-6h-3v6h-6v-9L3 13.300 1.500 11.500z'),
  loja: p('M3 3h18l1.500 6.500a3 3 0 0 1-1.500 2V21h-7v-6H9v6H3v-9.500a3 3 0 0 1-1.500-2zM11 15.500'),
  comida: p('M5 2h1.600v6h1.300V2h1.600v6h1.300V2H12v8l-2.200 2v10H7V12L5 10zM15 2c2.700 1 4 4 4 7.500V14h-1.500v8H15z'),
  cafe: p('M3 8h14v2h2.500c1.400 0 2.500 1.100 2.500 2.500v1c0 2-1.600 3.500-3.500 3.500H16.500C16 19 14.500 20 13 20H7c-2.500 0-4-1.800-4-4zM17 12v3h1.300c.9 0 1.700-.7 1.700-1.600V12zM3 21.300h14V23H3z') + t('M7 6V2M10.500 6V3M14 6V2', 1.6),
  banco: p('M12 1.500l10 5.500v2.500H2V7zM3.500 11h3v7h-3zM10.500 11h3v7h-3zM17.500 11h3v7h-3zM2 19.500h20V22H2z'),
  hospital: p('M2 2h20v20H2zM7 6v12h3v-4.500h4V18h3V6h-3v4.500h-4V6z'),
  estacionamento: p('M2 2h20v20H2zM8 5.500V18.500h3V14h2.300a4.250 4.250 0 0 0 0-8.500zM11 8h2.200a1.750 1.750 0 0 1 0 3.500H11z'),
  desmanche: p('M5.500 4H10L8.500 9.500 11 12l-1.500 6H5v2H1.500v-7.500L3.200 10zM7 6L5.700 9.700h1.700L8.300 6z' + c(5.4, 13.5, 1.3)) + p('M14 4h4.500l2.300 6 1.700 2.500V20H19v-2h-6.500l1.500-6-2.500-2.500zM16 6l-1.100 3.700h3.500L17 6z' + c(18.6, 13.500, 1.3)),
  municao: p('M8.500 9c0-3.500 1.500-6 3.500-7.500C14 3 15.500 5.500 15.500 9zM7.500 10.300h9V20h-9zM6.500 21h11v2h-11z'),
  roupa: p('M8 2.500c.7 1.500 2.200 2.500 4 2.500s3.300-1 4-2.500l6.500 4-2.300 5-2.200-1V21.500H6V10.500l-2.200 1-2.300-5z'),
  testemunha: p(c(9, 5.5, 3.5)) + p('M2 21v-5.500C2 12.500 4.300 11 9 11s7 1.500 7 4.500V21z') + t('M16 3.500a5 5 0 0 1 0 6M19 1.500a8.500 8.500 0 0 1 0 10', 1.8),
  pessoa: p(c(12, 6.3, 4.3)) + p('M3 22v-4.500C3 14 6 12.500 12 12.500s9 1.500 9 5V22z'),
  guincho: p('M1.500 13h11V6h5.500l4.500 6v6h-2.200a2.800 2.800 0 0 0-5.600 0H9a2.800 2.800 0 0 0-5.600 0H1.500zM14.500 8v4h5.200l-3-4z' + c(6.2, 18.3, 2) + c(17.5, 18.3, 2)) + t('M12 7L4 3.500V8', 1.8),
  jogador: p('M12 1.500L21 22 12 17.500 3 22z'),
  bolsa: p('M3 8h18v12H3zM7.500 8h1.800v12H7.500zM14.700 8h1.800v12h-1.800z') + t('M8 8V4.500h8V8', 2),
  salvar: p('M3 3h14.500L21 6.500V21H3zM7 5v5h9V5zM7 13.500V19h10v-5.500z'),
  camera: p('M2 6h4.500L8.500 3h7l2 3H22v14.500H2z' + c(12, 13, 4.6) + c(12, 13, 2.4)),
  ajustes: p('M3 5h9v2H3zM18 5h3v2h-3zM13 3h4v6h-4zM3 11h2v2H3zM11 11h10v2H11zM6 9h4v6H6zM3 17h11v2H3zM19.500 17H21v2h-1.500zM15 15h4v6h-4z'),
  som: p('M2 8.500h4.500L13 3v18l-6.500-5.500H2z') + t('M16 8.500a5 5 0 0 1 0 7M18.700 5.500a9 9 0 0 1 0 13', 2),
  mudo: p('M2 8.500h4.500L13 3v18l-6.500-5.500H2z') + t('M16 9l6 6M22 9l-6 6', 2),
  legenda: p('M1.500 4h21v16h-21zM4.500 14v2h7v-2zM13.500 14v2h6v-2zM4.500 10.500v2h4v-2zM10.500 10.500v2h9v-2z'),
  controle: p('M7 6h10c3.500 0 6 6 6 10 0 2-1 3-2.500 3-2 0-3-3.500-5-3.500h-7C6.500 15.500 5.500 19 3.500 19 2 19 1 18 1 16 1 12 3.500 6 7 6zM7 8.500v1.700H5.300v1.800H7v1.700h1.800V12h1.700v-1.800H8.800V8.500z' + c(17.7, 9.500, 1.1) + c(15.500, 12, 1.1)),
  relogio: p(c(12, 12, 10.5) + c(12, 12, 8.2)) + t('M12 6.500V12l4 2.500', 2),
  chuva: p('M6.500 13.500a4.500 4.500 0 0 1 .3-9A6 6 0 0 1 18 6a3.800 3.800 0 0 1 0 7.500z') + t('M8 16l-1.500 5M12.500 16L11 21M17 16l-1.500 5', 1.8),
  sol: p(c(12, 12, 4.6)) + t('M12 1.500v4M12 18.500v4M1.500 12h4M18.500 12h4M4.600 4.600l2.800 2.800M16.600 16.600l2.800 2.800M4.600 19.400l2.800-2.800M16.600 7.400l2.800-2.800', 2),
  certo: t('M3 12.500l6 6L21.500 5', 3), fecha: t('M4 4l16 16M20 4L4 20', 3), seta: p('M7 3l10 9-10 9z'),
  cadeado: p('M4 10h16v12H4zM11 14v4h2v-4z') + t('M7.500 10V7a4.500 4.500 0 0 1 9 0v3', 2.200),
  recado: p('M2 3h20v14h-9l-6 5v-5H2zM6 7v2h12V7zM6 11v2h8v-2z'),
  mapa: p('M2 5l6.500-2.500L15.500 5 22 2.500V19l-6.500 2.500L8.500 19 2 21.500zM8 5.200v12l1 .3V5.500zM15 7v12l1-.4V6.700z'),
  mouse_esq: p('M12 1.500c4 0 7 3 7 7v7c0 4-3 7-7 7s-7-3-7-7v-7c0-4 3-7 7-7zM13 3.600V10h4V8.500c0-2.600-1.600-4.500-4-4.900zM7 12v3.500c0 3 2 5 5 5s5-2 5-5V12z'),
  mouse_dir: `<g transform="matrix(-1 0 0 1 24 0)">${p('M12 1.500c4 0 7 3 7 7v7c0 4-3 7-7 7s-7-3-7-7v-7c0-4 3-7 7-7zM13 3.600V10h4V8.500c0-2.600-1.600-4.500-4-4.900zM7 12v3.500c0 3 2 5 5 5s5-2 5-5V12z')}</g>`,
  rolagem: p('M12 1.500c4 0 7 3 7 7v7c0 4-3 7-7 7s-7-3-7-7v-7c0-4 3-7 7-7zM7 8.500v7c0 3 2 5 5 5s5-2 5-5v-7c0-3-2-5-5-5s-5 2-5 5zM11 6h2v5h-2z')
};
// ícone de aplicativo: 100 x 100, canto 23, igual aos que já existem em embalagens/app-*.svg
const A = { recado: ['#1f6f5a', '#eaf6ee', 'recado'], por_onde: ['#1464a5', '#ffffff', 'mapa'], baldeacao: ['#26282d', '#f4f2ec', 'metro'], achei_vaga: ['#f4f2ec', '#1464a5', 'estacionamento'], magrela: ['#c9d642', '#1b2412', 'bicicleta'], camera: ['#8d949b', '#14181d', 'camera'], contatos: ['#e4ded0', '#3a3f45', 'pessoa'], emergencia: ['#c8242c', '#ffffff', 'vida'], ajustes: ['#3a4149', '#f4f2ec', 'ajustes'] };
rmSync(S, { recursive: true }); mkdirSync(S); let sp = '';
for (const [k, g] of Object.entries(I)){ writeFileSync(`${S}${k}.svg`, `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor">${g}</svg>\n`); sp += `<symbol id="${k}" viewBox="0 0 24 24">${g}</symbol>\n`; }
for (const [k, [f, q, i]] of Object.entries(A)) writeFileSync(`${S}app-${k}.svg`, `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" rx="23" fill="${f}"/><g transform="translate(18.8 18.8) scale(2.6)" fill="${q}" color="${q}">${I[i]}</g></svg>\n`);
for (const k of ['boobies', 'myfudi', 'rio', 'zas', 'vitrola', 'sofa']) writeFileSync(`${S}app-${k}.svg`, readFileSync(new URL(`../../embalagens/app-${k}.svg`, import.meta.url)));
// silhuetas do Sistemas, cheias, com o vazado aberto de verdade, para usar numa cor só
let n = 0; for (const [k, s] of Object.entries(ICONES)){ const F = (l, cor) => (l || []).map((x) => typeof x === 'string' ? `<path d="${x}" fill="${cor}"/>` : `<path d="${x[0]}" fill="none" stroke="${cor}" stroke-width="${x[1]}" stroke-linecap="round" stroke-linejoin="round"/>`).join(''), g = `<mask id="m-${k}" maskUnits="userSpaceOnUse" x="-10" y="-10" width="${s.w + 20}" height="${s.h + 20}">${F(s.c, '#fff')}${F(s.f, '#000')}${F(s.d, '#fff')}</mask><rect x="-10" y="-10" width="${s.w + 20}" height="${s.h + 20}" fill="currentColor" mask="url(#m-${k})"/>`;
  writeFileSync(`${S}item-${k}.svg`, `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${s.w} ${s.h}">${g}</svg>\n`); sp += `<symbol id="item-${k}" viewBox="0 0 ${s.w} ${s.h}">${g}</symbol>\n`; n++; }
writeFileSync(S + 'icones.svg', `<svg xmlns="http://www.w3.org/2000/svg">\n${sp}</svg>\n`); console.log(Object.keys(I).length, 'ícones', Object.keys(A).length, 'apps', n, 'itens');
