# Movimento de gente de verdade: o que usamos e como levar para os dois
Só texto. **Nada foi baixado, nada foi aberto na Unreal.** O que filmar está em `ROTEIRO-12-GESTOS.md`.

## 0. Decidir antes de baixar
1. **A licença pode barrar o nosso jeito de trabalhar.** Um estúdio relata no fórum da Epic (24/12) que a página da biblioteca marca "Allow use with AI: No". A licença proíbe usar conteúdo com essa marca "como entrada" de programa de IA generativa. O nosso PC é operado por um Claude. O estúdio perguntou se isso vale para assistente de código; **a Epic não respondeu**. Eu não consegui abrir a página da biblioteca para ver a marca. É decisão da Direção e do Victor, não minha nem do PC.
2. **A placa está abaixo do recomendado para a captura por vídeo.** A Epic pede RTX 3070 com 8 GB e 16 núcleos. O PC tem RTX 2060 de 6 GB e 6 núcleos. Pode falhar ou só demorar: ninguém sabe. **Prove com um vídeo antes de filmar doze.**
3. **O nosso repositório é público.** Arquivo da Epic não entra nele, nem convertido. Fica só no projeto do PC. O jogo montado pode levar.
4. **Disco:** a biblioteca tem uns 7 GB e o plugin de vídeo uns 5 GB (números de tutoriais, não medidos).

**Se a resposta da licença for não:** andar, correr e levantar saem da CMU, que é captura de gente, livre e já está em `campo/anima` (`CREDITOS.md`). O resto sai do vídeo.

## 1. O que usamos da Game Animation Sample
Vai até a Unreal 5.8. Para a 5.9: criar o projeto e trocar a versão no `.uproject`. As contagens são de um pacote que repassa a biblioteca inteira; os nomes dos clipes só se sabem abrindo.

| Precisamos | O que há | Ele: pesado, econômico | Ela: rápida, atenta | Fatia 1 |
|---|---|---|---|---|
| **Parar e ficar parado** | 45 parados; paradas dentro do andar e do correr | a parada mais longa; parado que quase não mexe | a parada mais curta; parado que troca de perna | sim |
| **Andar** | 446 | passo lento, alvo 1,1 m/s | passo curto e ligeiro, alvo 1,5 m/s | sim |
| **Virar** | giro parado e meia-volta andando | gira o corpo inteiro, em dois passos | olha primeiro, o corpo vem depois | sim |
| **Olhar** | 11 olhares e 42 só de cabeça | pouco e devagar | muito e rápido | sim |
| **Correr** | 442, mais 58 de disparada | corridinha, sem disparada | corridinha e disparada | sim, a corridinha |
| **Pular muro** | 78 de travessia, 145 de pulo | sobe com apoio, desce pesado | passa por cima | não |
| **Cair e levantar** | queda, pouso leve e pesado; boneco físico que se protege e levanta | igual para os dois | igual para os dois | não |
| **Agachar** | 431 | guardar | guardar | não |

- **Comece com uns 40 clipes por pessoa**, não com 1.800: parado, sair, andar, parar, virar, corridinha.
- **Um banco de busca para cada um.** Se os dois usarem o mesmo, andam iguais, que foi a queixa.
- **Risco:** não sei se a biblioteca tem mais de um jeito de andar. Se todos parecerem a mesma pessoa, velocidade não resolve. Aí o andar dela vem da CMU ou de vídeo.
- Empurrão, trombada e queda: **nunca em criança.**

**O que ela não tem**, pelas listas públicas: levantar da cama, chave, porta, pegar, guardar no bolso, pagar, telefone, beber, encostar na parede. Banco de sentar ela tem.

## 2. Como levar sem esticar
Vale a ficha `LEVAR-SEM-ESTICAR.md`: **o osso guarda o tamanho dele, só o giro passa.** O que muda é a fonte.

**Da biblioteca**
1. Abrir o exemplo como veio e ver o boneco da Epic andar. Só depois trocar o corpo.
2. No esqueleto do MetaHuman: tudo em *Skeleton*, `pelvis` em *Animation Scaled*, `root` em *Animation*.
3. Dois repasses, um por corpo: fonte `UEFN_Mannequin`, destino ele e ela. *FK Chains* com *Translation Mode* em **None**, dedos *One to One*, `*_twist_*` de fora.
4. Acertar a pose de base **só girando**, palma e dedos iguais aos da fonte. Mão mole nasce aqui.
5. Pôr o repasse em `IKRetargeter_Map`, no `ABP_GenericRetarget`. O exemplo anima um boneco escondido e copia a pose para o MetaHuman.
6. Raiz em *Globally Scaled* e IK de pé ligado. **A perna dela é mais curta: o passo encurta junto.** A velocidade do jogo tem de baixar na mesma proporção, senão o pé escorrega. Meça a perna dos dois no corpo atual; não use o 0,88 antigo.

**Do vídeo**
1. *Capture Manager* importa, *MetaHuman Performance* resolve, exporta a animação.
2. O repasse de fábrica é o `RTG_SMPLFN_MH`. Duplicar para ele e para ela, com a mesma regra do passo 3.
3. Cortar o começo e o fim parados. Corrigir por camada no Sequencer, nunca quadro a quadro.
4. **A mão encosta no objeto dentro da Unreal**, com IK de mão no último instante. O vídeo dá o corpo; o puxador de verdade dá o ponto. É só para isso que servem as medidas de `maos`, `maos-dia` e `maos-mixa`.

**Passa ou volta**, no corpo do MetaHuman:
- `mede-osso.py`: menos de 1% em todo osso (ainda não testado no editor);
- pé apoiado anda menos de 1 cm; osso parado treme menos de 2 mm;
- os dois lado a lado, de costas, sem roupa que ajude: dá para dizer quem é quem só pelo andar;
- olhar rodando, não em foto.

## 3. Ordem para o PC
1. Esperar a decisão da licença e o sim do Victor para cada download.
2. **Um vídeo de teste** (gesto 7 do roteiro) no plugin, sem o jogo aberto. Anotar memória da placa e tempo.
3. Biblioteca: ele parado, andando, parando e virando. Depois ela.
4. Passou? Então filmar os doze.

## 4. O que não confirmei
A marca de IA na página, o tamanho real, se a captura roda em 6 GB, os nomes dos clipes e quantos atores a biblioteca tem.

**Fontes:** [biblioteca, documentação](https://dev.epicgames.com/documentation/en-us/unreal-engine/game-animation-sample-project-in-unreal-engine) · [novidades da 5.8](https://www.unrealengine.com/tech-blog/download-the-latest-game-animation-sample-project-now-updated-for-ue-5-8) · [contagem](https://www.fab.com/listings/259f8545-f820-47b3-8fc1-e8ec5458214d) · [7 GB e troca para a 5.9](https://dev.epicgames.com/community/learning/tutorials/6G13a/your-first-game-with-ai-in-unreal-engine-5-9) · [pergunta sobre IA](https://forums.unrealengine.com/t/using-noai-fab-content-game-animation-sample-mutable-sample-with-an-ai-coding-assistant-during-game-development/2887463) · [licença](https://www.unrealengine.com/eula/content) · [captura por vídeo](https://dev.epicgames.com/documentation/metahuman/character-animation-from-mono-video-capture-in-unreal-engine-and-unreal-editor-for-fortnite) · [placa recomendada](https://dev.epicgames.com/documentation/metahuman/hardware-requirements) · [5 GB do plugin](https://addons.cgdive.com/tools/unreal-engine-markerless-mocap) · [notas da 5.9](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-release-notes)
