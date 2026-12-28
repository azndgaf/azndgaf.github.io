// Lê o mapa de chão (dados/chao-*.json e as duas imagens). Sem Three, sem DOM: quem chama entrega os bytes das imagens.
// const c = abreChao(json, bytesA, bytesB, canais) -> c.em(x, z) = { tipo, nome, som, atrito, idade, umidade, sujeira, uso, tom } ou null fora do mapa. canais: 4 para getImageData, 3 para RGB cru.
export function abreChao(D, A, B, canais = 4){ const M = D.mapa, por = new Map(D.tipos.map((t) => [t.n, t]));
  const em = (x, z, molhado = 0) => { const i = Math.floor((x - M.x0) / M.passo_m), j = Math.floor((z - M.z0) / M.passo_m); if (i < 0 || j < 0 || i >= M.largura || j >= M.altura) return null; const k = (j * M.largura + i) * canais, t = por.get(Math.round(B[k + 1] / 8)); if (!t) return null;
    const uso = B[k] / 255, suj = A[k + 2] / 255; return { tipo: t.id, nome: t.nome, som: t.som, atrito: (t.atrito_seco + (t.atrito_molhado - t.atrito_seco) * molhado) * (1 - .08 * suj), idade: A[k] / 255, umidade: A[k + 1] / 255, sujeira: suj, uso, tom: B[k + 2] / 255 * 2 - 1 }; };
  return { D, em }; }
