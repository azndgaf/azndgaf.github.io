// Lê dados/vida-por-hora.json e diz o que está acontecendo. Função pura: mesma hora, mesma resposta. Sem Three, sem DOM.
// vida(dado, { dia: 0..6 (0 = domingo), hora: 0..24, quadra, chuva, feira, linha }) -> { lojas, camelos, sacos, coleta, varricao, entregas, feira, janelas, momento }
const TIPO = (d) => d === 0 ? 'domingo' : d === 6 ? 'sabado' : 'util', NOME = ['domingo', 'segunda', 'terca', 'quarta', 'quinta', 'sexta', 'sabado'];
const janela = (o, dia, h) => { const a = o[TIPO(dia)], v = (dia + 6) % 7, b = o[TIPO(v)]; if (a && h >= a[0] - 1 && h < a[1] + .5 && !(o.fecha_segunda && dia === 1)) return [a, h]; if (b && b[1] > 23.5 && h + 24 < b[1] + .5 && !(o.fecha_segunda && v === 1)) return [b, h + 24]; return null; };
export function loja(l, dia, h){ const j = janela(l, dia, h); if (!j) return { id: l.id, estado: 'fechada', porta: 0, luz: 0 }; const [[a, f], t] = j, s = l.abre_em_s / 3600;
  if (f - a >= 24) return { id: l.id, estado: 'aberta', porta: 1, luz: 1 };
  if (t < a - .35) return { id: l.id, estado: 'fechada', porta: 0, luz: 0 }; if (t < a) return { id: l.id, estado: 'arrumando', porta: l.porta === 'enrolar' ? .45 : 0, luz: .6, faz: l.rito[0] };
  if (t < a + s) return { id: l.id, estado: 'abrindo', porta: .45 + .55 * (t - a) / s, luz: 1 }; if (t < f - .2) return { id: l.id, estado: 'aberta', porta: 1, luz: 1 };
  if (t < f) return { id: l.id, estado: 'fechando', porta: l.porta === 'enrolar' ? .5 : 1, luz: .8 }; if (t < f + s) return { id: l.id, estado: 'fechando', porta: .5 * (1 - (t - f) / s), luz: .5 }; return { id: l.id, estado: t < f + .3 ? 'lavando por dentro' : 'fechada', porta: 0, luz: t < f + .3 ? .3 : 0 }; }
// onde está o caminhão: anda, para em cada monte. Devolve null fora do turno
function caminhao(c, D, dia, h){ if (!c.dias.includes(dia) || h < c.hora) return null; let t = (h - c.hora) * 3600; const v = c.vel_kmh / 3.6, R = c.rota, feito = []; const pts = D.lixo.pontos.filter((p) => p.rua === c.rua && p.sacos).sort((a, b) => a.s - b.s); let s = 0;
  for (const p of pts){ const anda = Math.max(0, p.s - s) / v; if (t < anda){ s += t * v; t = -1; break; } t -= anda; s = Math.max(s, p.s); if (t < c.para_s) { const e = onde(R, s); return { rua: c.rua, ...e, parado: true, em: p.lote, falta: 1 - t / c.para_s, feito }; } t -= c.para_s; feito.push(p.lote); }
  if (t >= 0){ s += t * v; if (s > (R.length - 1) * 8 + 4) return { rua: c.rua, foi: true, feito: pts.map((p) => p.lote) }; } return { rua: c.rua, ...onde(R, s), parado: false, feito }; }
const onde = (R, s) => { const k = Math.max(0, Math.min(R.length - 1.001, (s - 4) / 8)), i = Math.floor(k), a = R[i], b = R[i + 1], f = k - i, l = a[5] * .55; return { x: a[0] + (b[0] - a[0]) * f + a[3] * l, z: a[1] + (b[1] - a[1]) * f + a[4] * l, giro: a[2] }; };
export function vida(D, { dia = 3, hora: h = 15, quadra, chuva = 0, feira = false, linha } = {}){
  const Q = (l) => quadra ? l.filter((o) => o.quadra === quadra) : l, util = dia > 0 && dia < 6, o = {}; h = ((h % 24) + 24) % 24;
  o.lojas = Q(D.lojas).map((l) => loja(l, dia, h));
  const N = linha ? Math.round(linha[NOME[dia]][Math.floor(h)].camelo * (1 - .7 * chuva)) : 0;
  o.camelos = Q(D.camelos).filter((c) => { if (c.regra === 'linha') return c.ordem < N; const j = janela(c, dia, h); return j && j[1] >= j[0][0] && j[1] < j[0][1] && (chuva < .5 || c.chuva); }).map((c) => ({ ...c, vende: chuva >= .5 && c.chuva ? 'guarda-chuva' : c.vende }));
  const ontem = (dia + 6) % 7, [dl, hl] = h < 6 ? [ontem, h + 24] : [dia, h], turno = D.lixo.coleta.map((c) => caminhao(c, D, dl, hl)).filter(Boolean);      // a noite do lixo vai até as 6h do dia seguinte
  o.coleta = turno.filter((c) => !c.foi);
  const passou = new Set(turno.flatMap((c) => c.feito)), passa = new Set(D.lixo.coleta.filter((c) => c.dias.includes(dl)).map((c) => c.rua));      // só põe na rua em dia de coleta
  o.sacos = Q(D.lixo.pontos).map((p) => ({ lote: p.lote, x: p.x, z: p.z, n: passa.has(p.rua) && hl >= p.poe && !passou.has(p.lote) ? Math.ceil(p.sacos * Math.min(1, .4 + (hl - p.poe) / 3)) : 0, papelao: p.papelao && hl < 21 })).filter((p) => p.n > 0);
  o.varricao = D.varricao.filter((v) => v.horas.some((k) => h >= k && h < k + 1.2)).map((v) => ({ rua: v.rua, equipe: v.equipe, mecanizada: v.mecanizada, avanco: Math.min(1, (h - v.horas.filter((k) => h >= k).pop()) / 1.2) }));
  o.entregas = Q(D.entregas).filter((e) => e.dias.includes(dia) && h >= e.de && h < e.ate);
  const F = D.feira.opcional; o.feira = feira && dia === F.dia && h >= F.monta && h < F.ate ? { fase: h < F.vende[0] ? 'montando' : h < F.xepa ? 'vendendo' : h < F.vende[1] ? 'xepa' : h < F.lava ? 'desmontando' : 'lavando', bancas: h < F.lava ? F.bancas : [] } : null;
  const i = Math.floor(h), w = h - i, m = (l) => l[i] * (1 - w) + l[(i + 1) % 24] * w; o.janelas = { residencia: m(D.janelas.residencia), escritorio: util ? m(D.janelas.escritorio) : D.janelas.escritorio_fim_de_semana };
  if (quadra){ const l = (D.momentos[quadra] || []).map(([k, t]) => [(h - k % 24 + 24) % 24, t]).sort((a, b) => a[0] - b[0])[0]; o.momento = l && l[0] < 3 ? l[1] : null; }
  return o; }
