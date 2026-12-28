// O QUE O DEV COPIA. Sem Three.js aqui: só busca os arquivos, monta a ficha e devolve a pose de cada peça.
import { liga, Carro } from '../ponte-jolt.js'; import { infoDoPronto, rodasGLB, paraGLB } from '../pronto.js';
const json = (u) => fetch(u).then((r) => { if (!r.ok) throw new Error(`${u}: ${r.status}`); return r.json(); }); let catalogo, calibrado;
// info pronto para new Carro(mundo, info, info.rodas, ...). campo: endereço da pasta campo/
export async function carregaInfo(id, campo = new URL('../../', import.meta.url).href){ catalogo ||= json(campo + 'carros/catalogo/carros.json'); calibrado ||= json(campo + 'fisica/calibrado.json'); const [c, k, p] = await Promise.all([catalogo, calibrado, json(`${campo}carros/prontos/${id}.json`)]), L = Array.isArray(c) ? c : c.carros; return infoDoPronto(L.find((x) => x.id === id), p, k); }
// 1) mundo = new MundoV(Jolt);  2) liga(mundo) ANTES do chão;  3) chão, laje, prédio;  4) poeCarro
export const ligaMundo = (mundo) => liga(mundo);
export function poeCarro(mundo, info, x, y, z, yaw, kmh = 0){ const c = new Carro(mundo, info, info.rodas, x, y, z, yaw); if (kmh) embala(mundo, c, kmh); return c; }
export function embala(mundo, c, kmh){ const v = kmh / 3.6, f = c.fis, l = new mundo.J.Vec3(f.r00 * v, f.r10 * v, f.r20 * v); mundo.bi.SetLinearVelocity(c.corpo.GetID(), l); mundo.J.destroy(l); c.dado = null; }
// a cada quadro: e = carro.estado(); a carroceria vai em (e.x, e.y, e.z, e.q) e cada roda em rodas(info, e), nos eixos do GLB
export const rodas = (info, e) => rodasGLB(info.pronto, e); export { paraGLB };
