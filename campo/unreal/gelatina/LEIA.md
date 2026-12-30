# Bala de verdade, corte de verdade, câmera da bala (Victor, 30/12, 14h17)

**30/12, 15h: SEGUNDA VERSÃO. O Victor disse da primeira:** "os bonecos tão duros não, achei paia, eles precisam ter reação ao impacto; achei o sangue muito mal trabalhado; precisa do designer de interiores pra deixar as coisas lindas."
- **Corpo com juntas e músculo** (`src/boneco.js`, motor Rapier, Apache 2.0): 14 ossos, cada junta com limite e força. Fica de pé porque os músculos seguram, não porque está pregado. O tiro empurra o osso atingido, o tronco gira para o lado do impacto, um pé sai para buscar o peso, a mão livre vai ao ferimento. Osso quebrado perde a força. Sem força, cai mole, cada vez de um jeito.
- **Membro por um fio se rompe:** a fatia que perdeu dois terços não segura o peso. Toco sangra em pulso e a pessoa enfraquece até cair.
- **Sangue líquido** (`src/sangue.js`): chão e parede são campos de altura em milímetros. A gota entra com o volume que tem, o excesso anda, a poça cresce e junta, a parede escorre. Cor pela espessura: fina é clara, funda é quase preta. Mais névoa, fios em fila, roupa que encharca em volta do furo e filete que desce pela pele.
- **Na Unreal:** Physical Animation e Physics Control no esqueleto; o campo de altura vira Render Target no chão e na parede perto do corpo; a roupa encharca por máscara na textura da pessoa.

**Pedido:** "o gore perfeito mesmo. Física de desmembramento a depender da arma e de como o tiro acerta. Que dê pra cortar um braço ou uma cabeça atirando uma bala do lado da outra; vários balins de uma 12 causam um spread maior. Estudos de gelatina balística. Munição é projétil real que sai da arma, atinge o alvo e causa dano. Bullet cam configurável: sempre, só no último inimigo, chance aleatória ou desligada. E a câmera lenta que mostra o cara tomando o tiro."

**Prova jogável: `ver.html`** (navegador, sem instalar). Fonte em `src/`. Os números são do jogo, não de arma real.

## As cinco ideias, já provadas aqui
1. **A bala existe.** Sai do cano, viaja, perde força a cada milímetro de carne e mais no osso, desvia, sai do outro lado e pode acertar quem está atrás.
2. **O corpo é matéria, não vida.** Uma grade guarda carne e osso. Cada tiro **remove** o que estava no caminho.
3. **Ninguém manda cortar.** Depois do tiro o programa pergunta: o que ainda está ligado? O que perdeu a ligação cai, com o peso que tem. Por isso três tiros lado a lado derrubam o braço e três espalhados não.
4. **Dois vãos.** O estudo de gelatina mostra um vão grande que abre e fecha em milésimos, e um menor que fica. O grande só aparece na câmera lenta e balança o corpo; o que fica é o buraco.
5. **A 12 são nove balas.** De perto entram juntas e abrem um buraco só; de longe, nove furos. Não há regra de "dano por distância": sai da conta.

## Para a Unreal
| No navegador | Na Unreal 5.9 |
|---|---|
| Bala andando em passos de 6 mm dentro do corpo | projétil próprio em C++ ou Blueprint: varredura por quadro fora do corpo, passo fino dentro |
| Grade de 12,5 mm no corpo inteiro | **grade por membro, presa ao osso do esqueleto** (cabeça, tronco, braço, antebraço, coxa, perna), de 10 mm, só acordada quando a pessoa leva tiro |
| Malha refeita no pedaço atingido | malha dinâmica para o miolo da ferida; a pele do personagem é escondida por máscara no buraco |
| Procura do que está ligado | igual, por membro. Cortou: solta o osso, ativa a física e veste a tampa com o miolo da grade |
| Corpo de 14 ossos com músculo | corpo com músculo: cede no lugar do tiro, a mão vai ao ferimento, tenta ficar de pé, cai do seu jeito |

**Orçamento:** 2 ms no quadro do tiro, zero nos outros; até 4 pessoas com grade acordada, as mais antigas viram malha parada.

## Câmeras (menu)
- **Da bala:** Sempre, Só no último, Às vezes, Desligada. "Último" é o último inimigo de pé, e só se o tiro for derrubar.
- **Lenta na queda:** Ligada ou Desligada. Recua, gira devagar em volta de quem cai, volta ao normal em meio segundo. Clicar pula.
- A câmera escolhe o lado sem parede nem corpo na frente.

## Ainda falta aqui
Reação de gente (é boneco duro), roupa que rasga como pano, pele descolando do osso, osso que lasca, respingo com névoa fina. **Fonte da gelatina:** Carr, Stevenson e Mahoney, 2018, revisão sobre gelatina em balística de ferimento (PMC6208714).
