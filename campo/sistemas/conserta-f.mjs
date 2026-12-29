// F na fuga: dá para tomar outro carro com a polícia atrás, e o F nunca mais rende nem troca de roupa. Uso: node campo/sistemas/conserta-f.mjs PASTA/paulista   (por último; pode rodar duas vezes)
// Achado do Victor na v71: "quando a polícia tava atrás ficava uns negócio na tela, não deixava mais roubar outros carros, só 1".
import fs from 'node:fs'; import path from 'node:path'; const P = process.argv[2]; if (!P) throw new Error('diga a pasta do jogo');
const T = { 'js/rua/ciclo.js': [
  ["function mira(){ if (fase !== 'procura' || j.noCarro) return null;", "function mira(){ if (!['procura', 'a_pe', 'padaria'].includes(fase) || j.noCarro) return null;"],
  ["    c.trava = true; cena = { e, c, vit, tf: e.t };", "    if (carro){ cid.roubo.roubados.delete(carro.id); carro = null; }   // o carro de antes fica onde está\n    c.trava = true; cena = { e, c, vit, tf: e.t };"],
  ["case 'a_pe': return [...(perto(carro, 3.2) ? [o('volta_carro', 'Entrar no carro')] : []), ...(!visto() ? [o('troca', 'Trocar de roupa')] : []), ...(nivel() ? [o('rende', 'Se render')] : [])];", "case 'a_pe': { const m = perto(carro, 3.2) ? null : mira(); return [...(perto(carro, 3.2) ? [o('volta_carro', 'Entrar no carro')] : m ? [o('toma', 'Tomar o carro', { alvo: m })] : []), ...(nivel() && !visto() ? [o('troca', 'Trocar de roupa')] : []), ...(visto() && j.v < .4 ? [o('rende', 'Se render')] : [])]; }"],
  ["case 'padaria': return perto(padaria, REGRA.porta) ? [loja.aberta() ? o('entra', 'Entrar') : o('espera', 'Esperar abrir')] : [];", "case 'padaria': { if (perto(padaria, REGRA.porta)) return [loja.aberta() ? o('entra', 'Entrar') : o('espera', 'Esperar abrir')]; const m = mira(); return m ? [o('toma', 'Tomar o carro', { alvo: m })] : []; }"],
  ["if (fase === 'procura') return { texto: TEXTO.procura", "if (fase === 'procura' && !n) return { texto: TEXTO.procura"],
  ["if (fase === 'dirige' || fase === 'a_pe'){ if (visto()) return { texto: TEXTO.visto", "if (fase === 'dirige' || fase === 'a_pe' || fase === 'procura'){ if (visto()) return { texto: TEXTO.visto"] ],
 'js/rua/missao.js': [
  ["function pinta(){ ops = menuDe(); }", "function pinta(){ const l = menuDe(); /* F só faz o que se espera dele; render-se e trocar de roupa ficam nas teclas 2 e 3 */ ops = l[0] && ['troca', 'rende'].includes(l[0].id) ? [{ id: 'nada', nome: '', oculto: true }, ...l] : l; }"],
  ["const o = ops[0]; if (o) { age(o);", "const o = ops[0]; if (o && !(o.oculto && !o.nome)) { age(o);"],
  ["else if (C.fase === 'procura') toast('Chegue", "else if (['procura', 'a_pe', 'padaria'].includes(C.fase)) toast('Chegue"] ],
 'js/interface/ponte.js': [["`Tomar: ${x.alvo.nome}, ${x.alvo.ano}` : x.nome]);", "`Tomar: ${x.alvo.nome}, ${x.alvo.ano}` : x.nome]).filter((x) => x[1]);"]] };
const novo = {}; let n = 0; for (const [f, l] of Object.entries(T)){ const p = path.join(P, f); let s = fs.readFileSync(p, 'utf8'); for (const [a, b] of l){ if (s.includes(b)) continue; if (s.split(a).length !== 2){ console.error(`NADA FOI ESCRITO. Não achei em ${f}: ${a.slice(0, 80)}`); process.exit(1); } s = s.replace(a, () => b); n++; } novo[p] = s; }
for (const p in novo) fs.writeFileSync(p, novo[p]); console.log(n ? `F na fuga consertado: ${n} trocas` : 'já estava');
