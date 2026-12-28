// Marcas inventadas da Augusta; a lista vem do Diretor de Marca (campo/marca/pronto-augusta.txt). Uma célula 4:1 do atlas por marca (tex/letreiros.webp, assado por ferramentas/assar.mjs).
// ramo | nome | fundo | tinta | fonte | desenho (0 centro, 1 com faixa, 2 com moldura, 3 duas cores, 4 néon)
const L = `boteco|Bar do Tio Nércio|#b3271e|#fff2c8|lobster|1
boteco|Bar Meia Dúzia|#1d5a3a|#ffe27a|alfa|2
boteco|Bar Quixadá|#e9b51f|#5a1410|shrikhand|1
bar|VISCONDE|#141216|#ff5a86|monoton|4
bar|Bar Lombada|#20304a|#ffd9a0|bungee|2
bar|INFERNINHO DE BOLSO|#1a0d12|#ff8a3c|bebas|4
cafe|Café Catuaí|#efe4cd|#5a3018|abril|2
cafe|coador|#2f4a42|#f3e6c8|righteous|0
padaria|Panificadora Flor da Augusta|#f3d98a|#8a2318|lobster|1
roupa|RUA DE BAIXO|#101010|#f2f2ee|anton|0
roupa|Alfazema 77|#e6cdd2|#4a2036|abril|0
roupa|TRAPO|#d9d3c4|#1c1c1c|bebas|2
mercado|Mercado Irmãos Tanaka|#1c7a44|#fff6d8|alfa|1
mercado|EMPÓRIO 24 E POUCO|#e4572e|#fffbe8|anton|3
papelaria|Papelaria Borrão|#f4e04d|#1f3b8a|righteous|1
papelaria|Xerox do Seu Abílio|#f2f2ee|#b8202a|bebas|1
chaveiro|CHAVEIRO GIRA-MUNDO|#ffd400|#141414|anton|3
barbearia|Barbearia Calabrês|#18222c|#e8d2a0|limelight|2
barbearia|Salão Ideal|#6a1a1a|#f4e6cc|abril|2
salao|Salão da Neide|#8a3a78|#ffe4f2|shrikhand|0
salao|STUDIO MADEIXA|#f1ece6|#20201f|limelight|0
livraria|Livraria Colofão|#234a40|#f1e6c8|abril|2
livraria|SEBO TRAÇA GORDA|#d8a13a|#2a1a12|alfa|2
restaurante|Cantina Tia Zuleika|#7a1a1a|#ffe9c0|lobster|2
restaurante|CHURRASCARIA LADEIRA|#1a1a1a|#ff9a3c|bungee|1
restaurante|Restaurante Virado|#f0e8d4|#2f5a34|righteous|0
lanchonete|LANCHES RECREIO|#f2c21a|#c01f1f|alfa|1
lanchonete|Esfiha do Beco|#c4381e|#fff4d6|shrikhand|1
lanchonete|PASTEL & CIA LTDA|#1f4a9a|#ffe14a|bungee|1
farmacia|Drogaria Sossego|#0f8a6a|#ffffff|righteous|1
farmacia|FARMÁCIA ANCHIETA|#e8f4f2|#0b5f8a|anton|1
otica|ÓTICA VISTA GROSSA|#1c3a7a|#f8f8f4|bebas|1
discos|LADO B DISCOS|#151515|#ffcf3a|bungee|4
discos|Discoteca Martins|#e4602e|#1a1210|shrikhand|0
instrumentos|MUSICAL SEMITOM|#22262e|#f0d9a8|limelight|2
instrumentos|Casa do Trinca-Ferro|#8a5a24|#fff0cf|abril|1
tatuagem|SANTA AGULHA|#0f0f11|#e83a4a|anton|4
tatuagem|Tatuagem Caju|#e8e0cf|#16161a|abril|2
brecho|Brechó Vovó Era Punk|#d43a7a|#fff36a|shrikhand|3
brecho|OUTRA VIDA BRECHÓ|#3a6a62|#ffd9a8|righteous|2
hotel|Hotel Palácio Novo|#7a1f24|#ffe6b0|limelight|2
hotel|HOTEL ATLÂNTIDA|#1d2f52|#ffd98a|limelight|2
galeria|GALERIA ZODÍACO|#d8d0ba|#7a2a1a|righteous|2
galeria|GALERIA MEIO-FIO|#20242a|#ffb83a|bungee|4
estacionamento|ESTACIONAMENTO|#f2c500|#15161a|anton|3
estacionamento|ESTACIONE AQUI 24H|#123f8a|#ffffff|anton|1
boteco|Lanches Dois Irmãos|#f4efe0|#a8201c|lobster|1
bar|Clube Asfalto|#2a1238|#7af0d8|monoton|4
roupa|Costura Reta|#b9c4b0|#26302a|abril|0
banco|Banco Kafta|#5a1626|#f3e4c4|abril|2
mercado|Quitanda do Nélson|#2f8a3a|#ffe36a|lobster|1
livraria|FOLHA DE ROSTO|#f0e9da|#c0392b|bebas|0
banco|SÃO TOMÉ|#5b2a86|#ffffff|righteous|0
banco|TEDESCO|#123c2a|#e0ae2c|anton|1
discos|33 ROTAÇÕES|#c8c0ae|#b02a20|bungee|2
banco|IOWNU|#101210|#b8f02c|bungee|0
banco|Banco do Latino|#b8502e|#7fe0d4|shrikhand|0
aviso|PUXE|#f4f4f0|#1a1a1a|anton|0
aviso|ACEITAMOS CARTÃO|#f4f4f0|#1f4a9a|anton|0
aviso|SEG A SÁB 9H ÀS 20H|#1a1a1a|#f4f4f0|anton|0`;
// segunda folha (camada 3 do atlas), assada por ferramentas/marcas.py. Só entram onde a ficha do lote chama pelo nome: assim quem já tinha loja não muda de marca
const L2 = `cinema|CINE CURIANGO|#1a1d22|#ff6a40|limelight|4
otica|ÓTICA MEIO GRAU|#d9cbb8|#1d2a44|righteous|0
farmacia|Farmácia Dona Cotinha|#f1ead8|#7a1f2b|abril|2
cafe|compasso|#3a3f45|#e8e1d1|righteous|0
salao|Salão Dona Iracy|#f6d7da|#a3215a|lobster|2
tatuagem|CASA NANQUIM|#111112|#f3f0ea|bebas|4
restaurante|Grão de Sal|#2d5c4b|#f4e6bf|alfa|0
chaveiro|VOLTA E MEIA|#d63a22|#fff3d6|alfa|0
lavanderia|Lavanderia Varal|#e2e4df|#2f7fa8|righteous|0
sapataria|Sapataria Cadarço|#3a2418|#f0ddb0|abril|2
sorveteria|Sorvetes Itaúna|#f7f1df|#d6452f|shrikhand|1
lanchonete|Golden Ronalds|#143c2c|#d8b566|abril|2
celular|Viva-Voz|#0f7f7b|#fff25a|righteous|0
moveis|Cupim|#efeae1|#8a4b22|abril|0
celular|Taquara|#1f7a53|#eaffef|righteous|0
mercado|Boxxo|#3a1f6b|#ffb14a|alfa|3
academia|ACADEMIA SEGUNDA-FEIRA|#17191c|#f2d13c|bungee|1`;
export const LETREIROS = L.split('\n').map((l, i) => { const [ramo, nome, fundo, tinta, fonte, d] = l.split('|'), c = i % 4, y = Math.floor(i / 4), k = 128 / 2048; return { i, ramo, nome, fundo, tinta, fonte, desenho: +d, larg: 512, alt: 128, u0: c / 4 + .001, u1: (c + 1) / 4 - .001, v1: 1 - y * k - .001, v0: 1 - (y + 1) * k + .001 }; });
const BASE = LETREIROS.length; L2.split('\n').forEach((l, i) => { const [ramo, nome, fundo, tinta, fonte, d] = l.split('|'), c = i % 4, y = Math.floor(i / 4), k = 128 / 2048; LETREIROS.push({ i: BASE + i, cam: 3, so: true, ramo, nome, fundo, tinta, fonte, desenho: +d, larg: 512, alt: 128, u0: c / 4 + .001, u1: (c + 1) / 4 - .001, v1: 1 - y * k - .001, v0: 1 - (y + 1) * k + .001 }); });
export const AVISOS = LETREIROS.filter((m) => m.ramo === 'aviso').reverse();
const usados = new Map();
const fixa = new Map(); // nome mandado pela ficha do Marca
export function porRamo(ramo, chave){ if (fixa.has(chave)) return fixa.get(chave); let s = 7; for (const c of chave) s = (s * 31 + c.charCodeAt(0)) >>> 0; const l = LETREIROS.filter((m) => !m.so && m.ramo === ramo), q = l.length ? l : LETREIROS.filter((m) => !m.so && m.ramo === 'mercado');
  // cada loja fica com a marca que ganhou primeiro; a mesma marca só volta quando todas do ramo já apareceram
  const id = ramo + chave; if (usados.has(id)) return usados.get(id); const conta = (m) => [...usados.values()].filter((x) => x === m).length, min = Math.min(...q.map(conta)), livres = q.filter((m) => conta(m) === min), m = livres[s % livres.length]; usados.set(id, m); return m; }
// fixa a marca de cada loja na ordem do arquivo de lotes, para não depender de qual prédio foi construído primeiro
export function distribui(lotes){ lotes = lotes.filter((l) => l.tipo !== 'praca'); for (const l of lotes) (l.terreo || []).forEach((t, i) => { const m = t.atlas && LETREIROS.find((q) => q.nome.toLowerCase() === t.atlas.toLowerCase()); if (m){ fixa.set(t.hotel || t.tipo === 'galeria' ? l.id : l.id + i, m); usados.set(m.ramo + l.id + i, m); } }); for (const l of lotes) (l.terreo_lado || []).forEach((t, i) => { const m = t.atlas && LETREIROS.find((q) => q.nome.toLowerCase() === t.atlas.toLowerCase()); if (m) fixa.set(l.id + 'e' + i, m); }); for (const l of lotes){ (l.terreo || []).forEach((t, i) => { if (t.tipo === 'loja') porRamo(t.ramo, l.id + i); }); if (l.tipo === 'hotel') porRamo('hotel', l.id); if (l.tipo === 'galeria') porRamo('galeria', l.id); if (l.tipo === 'estacionamento') porRamo('estacionamento', l.id); if (l.esquina && l.terreo[0]) usados.set(l.terreo[0].ramo + l.id + 'e1', porRamo(l.terreo[0].ramo, l.id + '0')); } }
