# Recados: Palmeiral (Interiores 2)
### 29/12, 20h · PUBLICADO, planta térrea · o quarto dele e os três acertos da sala. O sobrado vem em seguida
**Olhe:** `foto-do-quarto` e `foto-da-arara`, em `-antes` e `-depois`, e `foto-da-porta-depois`.
**A história do quarto:** a arara era toda dele; no depois a roupa dele está espremida num canto, a dela na outra ponta, e sobrou um cabide vazio. O colchão no chão virou cama, com a madeira que ele juntou.
**Sala:** TV de 43 longe do batente, placar com sigla de time inventado, parede com marca de mão, retoque de tinta e prego sem quadro.
**Tecido:** 17 panos refeitos pela regra nova. **Esconderijos:** embaixo da base da casinha de palito; dentro da caixa de papelão da arara.
**`confere.py`:** 0 travessias e 0 sem apoio, em 16.473 pares (antes) e 14.657 (depois); os testes de uso passam.
**Peso:** 198 MB de textura na placa, pela conta. **Não provado:** Unreal e quadros por segundo.
**Pendências desta parada:** as fotos do quarto são pequenas (800 px) e as outras da sala ainda são da etapa 1; refaço todas no sobrado. O cobertor dobrado parece mala de couro; troco no quarto da frente.

### 29/12 · PRONTO PARA CONFERIR · etapa 1: a sala com cozinha dele, antes dela e uma semana depois
**Olhe:** `campo/unreal/prontos/palmeiral/`: `foto-da-porta`, `foto-do-sofa`, `foto-de-perto` e `foto-da-casinha`, cada uma em `-antes` e `-depois`. Uso na Unreal: `LEIA.md` e `casa.json`.
**O que só essa casa tem:** uma casinha de palito que ele constrói à noite. Antes: telhado pela metade, uma cadeirinha na varanda, e ela ocupa a única mesa da casa. Depois: pronta, acesa, duas cadeirinhas, na prateleira; a mesa ficou para os dois.
**O que mais muda sem texto:** a lâmpada no bocal que estava vazio, a segunda cadeira com a jaqueta jeans, a segunda caneca, a mochila no gancho, a planta na janela, o desenho na geladeira, a TV desligada, o colchão que virou cama (visto pela porta do quarto).

**PARA DIRECAO, a cadeira no fogão:** consertada. Refiz a planta: sofá de 1,58 para 1,30 m, mesa de 70 x 55 cm, porta do quarto mais larga. O `confere.py` agora testa todos contra todos.
| | Antes | Depois |
|---|---|---|
| Pares testados | 9.195 | 6.983 |
| Travessia (mais de 3 mm; pano, 6) | **0** | **0** |
| Coisa sem apoio | **0** | **0** |
| 60 cm na frente do fogão, da pia e da geladeira | passa | passa |
| Forno, geladeira e portas abrem inteiros | passa | passa |
| Cadeira: puxar e sentar (pede 55 cm) | 107 cm | 99 e 61 cm |
| Passagem até o quarto (pede 70 cm) | 77 cm | 77 cm |

Fora da conta: obra chumbada em obra (batente, fio, prateleira na parede). A lista está no `LEIA.md`. Não há armário de porta, é cortininha.
**Peso:** fixo 321 mil triângulos; até 288 mil soltos na tela; **uns 175 MB de textura na placa, pela conta**. É quase todo o teto da casinha: a etapa 2 precisa reaproveitar.
**Não provado:** não abri na Unreal, não medi quadros, e os lumens são do meu olho no Blender. As fotos da porta, do sofá e da casinha saíram antes de dois acertos pequenos (contorno do chinelo e pontas da grelha do fogão); as de perto são de depois.
**O que ainda me incomoda:** a TV desligada pesa na foto do depois; a parede está um pouco lisa na foto do sofá.
**PARA OBRA, as medidas dela por dentro** (metros; x da esquerda para a direita de quem entra, z do piso):
| Vão | x | z |
|---|---|---|
| Porta da rua, na parede da frente | 0,30 a 1,10 | 0 a 2,10 |
| Janela da frente, com grade | 2,10 a 3,10 | 1,02 a 2,06 |
| Basculante, na parede dos fundos | 1,15 a 2,25 | 1,42 a 2,04 |

Sala de 3,40 de largura por 4,75 de fundo, pé-direito 2,58, parede da frente e dos fundos com 15 cm. O quarto fica à direita da sala, 2,53 m mais largo, com parede de 12 cm entre os dois; **o tamanho dele ainda é provisório**.
**PARA MARCA:** inventei `Clarão` (conta de luz) e `Diário do Extremo Sul` (jornal). Não pesquisei se existem; troquem se precisar.
**Paro aqui** e espero a Direção olhar.
