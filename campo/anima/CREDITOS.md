# Créditos das animações
| Fonte | O que saiu dela | Licença | Conferido em |
|---|---|---|---|
| [Microsoft Rocketbox](https://github.com/microsoft/Microsoft-Rocketbox), pasta `Assets/Animations` | quase todo o andar, correr, parar, virar e parado; a pose sentada; a corrida da fuga | **MIT**, Copyright (c) 2020 Microsoft; texto em `LICENCA-Rocketbox-MIT.md` | 28/12/2026, no `LICENSE.md` do repositório |
| [CMU Graphics Lab Motion Capture Database](http://mocap.cs.cmu.edu), criada com verba da NSF (EIA-0196217); BVH de Bruce Hahne (cgspeed), cópia em [una-dinosauria/cmu-mocap](https://github.com/una-dinosauria/cmu-mocap) | `142_04` (marra), `142_05` (cansado), `142_07` (idoso), `142_17` (assustado), `136_25` (de costas), `140_01` (levantar do chão) | uso livre, inclusive em produto vendido; **não se pode revender os dados em si, nem convertidos** | 28/12/2026, no `READMEFIRST.txt` da cópia e no texto do banco citado por terceiros; a página da CMU não abriu daqui |
| Asen Studios | as cinco cenas de tomar o carro, entrar, sair, ao volante, guia, escada, sacola, e o código | nosso | |

Mudanças: convertido para o esqueleto do jogo, 30 quadros por segundo, laço fechado, pé travado no chão, estilos misturados entre si. Nada de Mixamo, de jogo ou de filme.

**Corpo vivo (28/12).** Capturas da CMU: `140_01` e `77_16` (levantar de bruços), `140_08` e `140_09` (de costas e do chão sentado; `senta_tonto` é a `140_08` ao contrário), `140_04` (de lado), `114_02` (levantar machucado). Mesmo termo de uso das outras. Tropeços e parede: feitos por mim em código. O giro (`virar_*`) segue da Rocketbox, com os pés refeitos em código.

**Jeitos de andar (28/12).** Capturas da CMU, uma por jeito: `07_01` firme, `08_01` largo, `12_01` calmo, `37_01` solto, `16_31` compacto, `43_01` elástico, `38_01` duro, `132_42` ombros, `132_29` saltitante, `142_13` relaxado, `142_08` contente, `142_15` triste e parte do arrastado, `142_19` tímido, `104_28` severo, `104_35` pesado, `137_42` forte, `91_23` malandro. Mesmo termo de uso.

**Reações (`ombrada_*`, `protege_*`) e `parado_solto`:** feitos em código nesta pasta (`oficina/reacao.mjs`, `oficina/solto.mjs`). A ombrada parte da caminhada `walk_neutral_01`, e os outros do parado `idle_neutral`, ambos da Microsoft Rocketbox (MIT).

**Gente da rua (`rua-m.glb`, `rua-f.glb`, 28/12).** Da Microsoft Rocketbox (MIT): `gestic_talk_neutral_01` e `gestic_talk_relaxed_01` (conversa_fala), `gestic_listen_neutral_01` (conversa_ouve), `gestic_listen_accept_01` (conversa_concorda), `gestic_laugh_low` (conversa_ri), `umbrella_idle_01` (parado_guarda_chuva). Encostado, susto, olhar o céu, estender a mão, cobrir a cabeça, abrir e fechar o guarda-chuva, braços de copo, alça e guarda-chuva, e rastejar: feitos em código em `oficina/rua.mjs`.

**Policial e abordagem (`policia-m.glb`, `policia-f.glb`, 28/12).** Feitos em código por este projeto (`oficina/policia.mjs`), sobre a respiração de `idle_neutral` da Microsoft Rocketbox (MIT). Nada de jogo ou filme.

**Quem dirige (`aovolante.js`, 28/12).** Feito em código por este projeto, sobre a respiração sentada de `sit_chair_idle_neutral_01` da Microsoft Rocketbox (MIT). Cinto, air bag e aro simples também são nossos. Nada de jogo ou filme.

**Parkour (`parkour-m.glb`, `parkour-f.glb`, 28/12).** Feito em código por este projeto (`oficina/parkour.mjs`), sobre a corrida `run_neutral_02` e a respiração `idle_neutral` da Microsoft Rocketbox (MIT). O rolamento no chão é a captura `127_24` da CMU (mesmo termo das outras). Nada de Mixamo, de jogo ou de filme.

**Os dois parados e andando (`campo/unreal/prontos/anima/`, 30/12).** Poses, andar e corridinha feitos em código por este projeto, sem captura. A figura de prova é a malha base do [MakeHuman / MPFB](https://github.com/makehumancommunity/mpfb2), **CC0**, conferido em 29/12/2026 no `LICENSE.ASSETS.md`. A mesma malha é a mão de prova de `campo/unreal/prontos/maos-dia/`.
