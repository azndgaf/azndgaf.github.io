# Movimento dos dois: plano para o PC (Movimento, 30/12/2026)
Só texto. **Nada foi aberto na Unreal.** "Medido" quer dizer lido no arquivo do clipe. "Partida" é número meu para começar, e o olho decide. A filmagem está em `ROTEIRO-FILMAGEM.md`.

## 0. Antes de tudo: a biblioteca da Epic fica na espera
A Game Animation Sample aparece marcada "Allow use with AI: No", segundo um estúdio no fórum (24/12). A licença da Epic proíbe usar conteúdo com essa marca como entrada de IA generativa. O PC é operado por um Claude. O estúdio perguntou se isso vale para assistente de código; na cópia que li não havia resposta. O contrato novo da Unreal (29/10) não mudou essa marca. Não vi a página da biblioteca com meus olhos.
**PC: não baixe, não abra, não converta, não fotografe a biblioteca** até a Direção escrever aqui que a Epic liberou. O Victor baixar com a mão dele não resolve: o projeto continuaria aberto para você.
**Comece já com a coluna livre abaixo.** Ela cobre a Fatia 1.

## 1. Quais movimentos usar

| Fonte | Licença | Pode ir ao repositório público? |
|---|---|---|
| **Rocketbox** (Microsoft), `Assets/Animations` | MIT; leve junto o texto da licença | sim |
| **CMU**, captura de gente, cópia `una-dinosauria/cmu-mocap` | livre, inclusive em jogo vendido; pede o crédito de `campo/anima/CREDITOS.md`; não revender os dados | só o que o jogo usa |
| **Biblioteca da Epic** | grátis, só na Unreal; em espera (item 0) | **nunca** |

A Rocketbox tem homem e mulher separados, 30 quadros por segundo, uma chave por quadro. **A Microsoft não diz se foi captura ou mão.** A CMU é captura com certeza. Na dúvida entre dois clipes, vence a CMU.

| | Ele | Ela | Na da Epic, se liberar |
|---|---|---|---|
| **Parado** | `m_idle_neutral_01` (11,7 s) | `f_idle_neutral_01` (15,5 s), `f_idle_look_around_01` (4,5 s) | parados |
| **Começar a andar** | `m_walk_start` | `f_walk_start` | saídas |
| **Andar** | `m_walk_neutral_01` (1,01 m/s). Prova contra CMU `104_35`, passo lento | `f_walk_neutral_01` (1,21). Com pressa: `f_walk_fast_01` (1,53) | andar |
| **Parar** | `m_walk_stop` (2,0 s) | `f_walk_stop` (1,8 s) | paradas |
| **Virar parado** | `m_turn_left_90`, `_right_90`, `_left_180`, `_right_180` | os mesmos com `f_` | giro no lugar |
| **Virar e sair** | `m_turn_left_180_to_walk`, `_right_` | os mesmos com `f_` | meia-volta |
| **Correr** | `m_run_slow_01` (2,41) | `f_run_neutral_01` (2,77); fugindo, `f_run_fast_01` (5,38) | correr, disparada |
| **Entrar e sair da corrida** | `m_run_start`, `m_run_stop` | `f_run_start`, `f_run_stop` | idem |
| **Pular muro baixo** | CMU `127_33`, `127_35` | CMU `127_25`, `127_26` (a bacia sobe a 1,46 m) | travessia |
| **Cair e pousar** | CMU `82_04`, de 1,9 a 4 s | CMU `82_03`, de 11,7 a 14 s | pouso leve e pesado |
| **Levantar do chão** | CMU `140_01`, `140_08` | os mesmos | levantar |

- **Buraco 1: muro alto, com a mão apoiada.** Não há clipe livre bom. Até a Epic responder, só muro que se pula sem mão. Confira a altura no clipe.
- **Buraco 2: queda longa.** Nenhum clipe livre. Use o corpo físico da própria Unreal no ar e `140_01` ou `140_08` para levantar.
- Muro e queda **não são da Fatia 1**. Deixe por último. Trombada e queda: nunca em criança.
- **De graça para os gestos**, se o vídeo falhar: `m_` e `f_` de `try_door_inwards`, `try_door_outwards`, `cell_phone_talk_01`, `drink_drinking`, `sit_stand_up_chair_01`. No telefone os dedos mexem.

## 2. Levar aos dois sem esticar osso
**A regra: o osso guarda o tamanho dele, só o giro passa.** Continua valendo `prontos/anima/LEVAR-SEM-ESTICAR.md`; aqui está o que muda com a fonte nova.

**A. Trazer**
1. Baixe só os clipes da tabela, não o repositório inteiro. Salve o projeto antes.
2. Fonte: importe `Male_Adult_01.fbx` e `Female_Adult_01.fbx` (`Assets/Avatars/Adults/`) como malha com esqueleto. Os clipes `m_` entram no esqueleto dele; os `f_`, no dela.
3. **Um clipe com número ímpar de quadros já derrubou a sua Unreal.** `f_walk_fast_01` tem 31 intervalos (32 chaves) e `f_run_neutral_01`, 23 (24 chaves). Importe um por vez e salve entre eles.
4. CMU: vem em BVH. Converta para FBX no Blender. **Jogue fora o primeiro quadro**, que é a pose em T. É 120 por segundo; reduza para 30. Não tem dedo: use a mão relaxada do MetaHuman.

**B. IK Rig da fonte**
Na Rocketbox a coxa pende de `Bip01 Spine`, não da bacia. Monte as cadeias à mão:

| Cadeia | Fonte (L e R) | MetaHuman (`_l` e `_r`) |
|---|---|---|
| bacia | `Bip01 Pelvis` | `pelvis` |
| coluna | `Bip01 Spine` a `Spine2` | `spine_01` a `spine_05` |
| pescoço, cabeça | `Bip01 Neck`; `Bip01 Head` | `neck_01` a `neck_02`; `head` |
| ombro | `Clavicle` | `clavicle` |
| braço | `UpperArm` a `Hand` | `upperarm` a `hand` |
| perna | `Thigh` a `Toe0` | `thigh` a `ball` |
| polegar | `Finger0` a `Finger02` | `thumb_01` a `_03` |
| outros dedos | `Finger1` a `Finger12`; o mesmo com 2, 3 e 4 | `index_01` a `_03`; `middle`, `ring`, `pinky` |

Fora das cadeias: `*_twist_*`, `*_metacarpal_*`, `Footsteps`, `Nub` e os ossos do rosto.

**C. IK Retargeter: dois, um para cada corpo**

| Operação | Como fica |
|---|---|
| *Pelvis Motion* | fonte `Bip01 Pelvis`, destino `pelvis` |
| *FK Chains*, todas | *Translation Mode* = **None**; *Rotation Mode* = *Interpolated*; dedos, *One to One* |
| *Root Motion* | *Generate From Target Pelvis* e *Snap To Ground*. *Rotate with Pelvis* ligado só nos de virar |
| *Run IK Rig* | objetivo nos dois pés; mãos desligadas |
| **Proibido** | *Stretch Bone Length*, *Orient and Scale*, *Absolute*; *Globally Scaled* em membro; qualquer opção de esticar no IK |

- *Root Motion* assim porque a fonte não tem osso de chão: o `Bip01` anda a 90 cm de altura. Sem isso o corpo voa ou fica parado.
- **Pose de base:** acerte **só girando** até casar com a fonte de frente, lado e cima. Ombro, cotovelo, palma e dobra de cada dedo. A mão mole nasce aqui.
- **Não baixe o *Rotation Alpha* do braço** para "acalmar" o movimento: ele puxa o braço para a pose de base e abre a asa.
- **No andar da Rocketbox os dedos ficam congelados** (medido). Ponha por cima os dedos relaxados do MetaHuman, cada um numa altura.

**D. Conferir: um "não" e volta**
1. `mede-osso.py`: menos de **1%** em todo osso. Ignore o alvo que ele escreve (59 e 53); vale **59,8 e 55,8**, medidos por você em 30/12.
2. Pé apoiado anda menos de **1 cm**. Passou? *Speed Plant IK Goals* no pé, antes de mexer em qualquer curva.
3. Sola não afunda nem flutua mais de 1 cm.
4. Velocidade: caminho do `root` dividido pelo tempo, **já no corpo de destino**. É esse número que vai para o jogo, não o da tabela. Não use o 0,88 antigo: nos ossos de 29/12 a perna mede 85,9 cm nele e 86,7 nela. Meça de novo nos corpos novos.
5. Laço: cinco voltas seguidas sem tranco.
6. Braço solto: cotovelo na cintura, punho de 3 a 6 cm acima da virilha.
7. **Rodando, de frente, lado e costas**, com calça e tênis. Foto parada não aprova.

## 3. O jeito de cada um
**O jeito vem do clipe. O ajuste só tempera.** Cada um tem o seu conjunto inteiro; nenhum clipe de andar ou parado é dividido. Se de costas e em silhueta não der para saber quem é, troque o clipe, não aumente o tempero.

| | **Ele: pesado, econômico** | **Ela: rápida, atenta** | Onde |
|---|---|---|---|
| Ritmo do clipe | 0,95 | 1,05 | *Play Rate*; nunca fora de 0,85 a 1,15 |
| Sair do lugar | chega à velocidade em 0,7 s | em 0,35 s | aceleração do personagem |
| Parar | dois passos, o peso assenta | um passo, já olhando | clipe de parar |
| Virar | corpo e cabeça juntos | olho, cabeça 0,15 s depois, corpo 0,3 s depois | alvo de olhar |
| Olhar em volta | a cada 8 a 14 s, um lado só | a cada 3 a 6 s, os dois lados | alvo de olhar |
| Quem vira no olhar | 60% peito, 40% cabeça | 20% peito, 80% cabeça | peso por osso |
| Tronco | 2 graus à frente | reto | soma em `spine_03` a `spine_05` |
| Braço | menos balanço | cotovelo 5 graus mais dobrado | soma por cima, nunca *Rotation Alpha* |
| Parado | não troca de perna antes de 12 s | troca entre 5 e 8 s | sorteio dos parados |
| Mistura entre clipes | 0,35 s | 0,2 s | transição |

Tudo aqui é partida. **Um ajuste por vez**, vídeo antes e depois. Com uns 15 clipes por pessoa basta estado (parado, sair, andar, parar, virar, correr) com mistura por velocidade; *Motion Matching* pede centenas.

## 4. Do vídeo do Victor para a Unreal
**Risco:** a Epic recomenda placa de 8 GB e 16 núcleos; o PC tem 6 GB e 6 núcleos. No fórum há quem veja o programa cair até com placa de 24 GB. **Um vídeo de prova antes de filmar doze.**
1. O Victor diz sim ao download do *MetaHuman Animator Markerless Motion Capture* (grátis). Antes, anote o tamanho e a marca de IA na página. Marca "No": pare e avise.
2. Feche jogo e Chrome. *Live Link Hub*, *Capture Manager*, *Mono Video Ingest*. Confira se o *Capture Data* mostra 60 quadros e o tamanho certo; há relato de vir zero.
3. *MetaHuman Performance*: rosto desligado, corpo ligado, *Head Movement Mode* em *Disable*, *Enable Tilt Correction* ligado. *Process*.
4. Exporte. Sai no corpo de quem filmou, no esqueleto SMPL-FN. **Tem de passar pelo repasse:** duplique `RTG_SMPLFN_MH` para ele e para ela, com as regras do item 2C, e confira pelo 2D.
5. Corte as pontas paradas. A mão encosta no objeto **dentro da Unreal**, com IK de mão só no instante do toque.
6. **Caiu duas vezes? Pare e anote o erro.** Use os clipes "de graça para os gestos" do item 1.

## 5. Ordem de trabalho
1. **Ele:** parado, sair, andar, parar. Passar no 2D. Mandar 10 s de vídeo.
2. **Ela:** o mesmo. Depois os dois lado a lado, de costas.
3. Virar e correr.
4. Vídeo de prova do gesto 9. Deu certo: o Victor filma os outros.
5. Muro e queda, só depois da Fatia 1.

## 6. O que não sei
Se a marca de IA alcança o Claude do PC. Se a captura roda em 6 GB. Se a Rocketbox foi captura. Se os menus da 5.9 têm os nomes exatos daqui: as operações vêm da página da 5.8. Se *Generate From Target Pelvis* segura bem os giros: prove no `m_turn_left_90` primeiro.

**Fontes:** [biblioteca](https://dev.epicgames.com/documentation/unreal-engine/game-animation-sample-project-in-unreal-engine) · [pergunta sobre a marca](https://forums.unrealengine.com/t/using-noai-fab-content-game-animation-sample-mutable-sample-with-an-ai-coding-assistant-during-game-development/2887463) · [licença de conteúdo](https://www.unrealengine.com/eula/content) · [mudança de 29/10](https://www.unrealengine.com/ue-devs-can-now-choose-to-train-ai-models-on-their-projects) · [Rocketbox](https://github.com/microsoft/Microsoft-Rocketbox) · [CMU](https://github.com/una-dinosauria/cmu-mocap) · [operações do repasse](https://dev.epicgames.com/documentation/en-us/unreal-engine/retargeting-operation-stack-in-unreal-engine-5-8) · [notas do MetaHuman 5.9](https://dev.epicgames.com/documentation/metahuman/metahuman-5-9-release-notes-in-unreal-engine) · [captura por vídeo](https://dev.epicgames.com/documentation/metahuman/character-animation-from-mono-video-capture-in-unreal-engine-and-unreal-editor-for-fortnite) · [placa](https://dev.epicgames.com/documentation/metahuman/metahuman-hardware-requirements-in-unreal-engine) · [queda do programa](https://forums.unrealengine.com/t/markerless-motion-capture-body-solve-crashes-instantly-with-directml-887a0005-on-rtx-4090/2848540)
