# Teste na Unreal: uma esquina, para decidir com prova

Victor, 28/12, 16h09: "senti o jogo meio baixo fps, efeitos estranhos travando tudo, acho que topo a Unreal então."
**Estado:** autorizado pelo Victor em 28/12, 16h26; ele tem o espaço e vai instalar a 5.9. O jogo do navegador continua saindo normalmente. Ninguém migra nada antes da comparação.

## Por que testar
- Muito do que está sendo pedido já vem pronto na Unreal: rosto e corpo de gente (MetaHuman), mão que se ajusta ao objeto (Control Rig), carro com suspensão e peça que quebra (Chaos), fogo e fumaça (Niagara), luz que rebate (Lumen), malha densa (Nanite), passagem de imagem pequena para grande com DLSS na RTX.
- Usar a 5.9 (10/12/2026). A Epic tem um plugin oficial, ainda experimental, que deixa um agente mexer no editor: https://dev.epicgames.com/community/learning/tutorials/l0R8y/unreal-engine-unreal-mcp-and-claude-code-in-ue-5-8-setup-and-a-python-bridge

## O que pode dar errado, sem enfeite
- **A placa tem 6 GB; a Epic recomenda 8.** Lumen e Nanite no máximo não vão rodar bem. O teste existe para saber quanto dá.
- Quadros por segundo **não sobem sozinhos** por ser Unreal. Mal configurada, ela é mais pesada.
- O editor roda **no PC do Victor**. Na nuvem não há placa: os 15 podem modelar, texturizar, gravar e escrever código, mas só um por vez abre o editor.
- Código do jogo (umas 16 mil linhas) seria refeito em C++ e Blueprint. Regra, dado, modelo, textura, som e voz se aproveitam.

## A esquina
Paulista com Augusta, 60 m para cada lado, noite de chuva e 16h. Um carro para dirigir (`tor-quintal`), dez carros parados, trinta pedestres, a padaria por dentro, a protagonista andando e entrando no carro.

| O que levar | De onde | Formato |
|---|---|---|
| rua, prédios, mobília | Obra | glTF, com colisão e material por nome |
| carros | `campo/carros/prontos` | glTF, peças separadas e pivôs do json |
| texturas | Materiais | cor, normal, rugosidade; 2K, para caber em 6 GB |
| dados da rua | Cidade | json |
| sons e vozes | Som e Vozes | wav |
| pessoas | base do MetaHuman, com o rosto dos dois como referência nossa | |

Licenças: conferir de novo cada item para uso dentro da Unreal, em especial GeoSampa (CC BY-SA, separado) e a licença do MetaHuman.

## Como decidir
Mesma resolução, mesmo lugar, mesma hora, na RTX 2060:
| Critério | Unreal precisa |
|---|---|
| quadros por segundo dirigindo na chuva | 60 firmes, pior 1% acima de 45 |
| imagem | três pares de foto lado a lado; tem de ganhar nos três |
| memória de vídeo | abaixo de 5,5 GB |
| abrir o jogo | menos de 30 s |
| trabalho dos agentes | uma tarefa inteira, do pedido ao jogo rodando, sem o Victor clicar em nada além de permitir |
**Se ganhar em tudo:** plano de mudança por partes, e o jogo do navegador vira a demonstração. **Se não:** fica no navegador, com a versão baixável.

## Passos
1. Victor: conta na Epic, licença e instalação (só ele pode).
2. Direção: ligar o Claude do PC ao editor e abrir um projeto vazio.
3. Exportar a esquina. Pode começar já, sem a Unreal.
4. Luz, chuva e asfalto. 5. Carro. 6. Gente. 7. Medir e comparar.

## Quem exporta o quê (depois da v69, sem atrasar a v69)
Entregar em `campo/unreal/exporta/<quem>/`, em metros, Y para cima, glTF binário, com LEIA.md dizendo origem e licença de cada item.
- **Obra:** os 60 m da Paulista com a Augusta, um arquivo por prédio ou peça, material com nome.
- **Materiais:** as texturas dessa esquina em 2K: cor, normal, rugosidade.
- **Cidade:** faixas, semáforos, calçada e vagas em json.
- **Direção:** `tor-quintal` e mais quatro carros, com roda, porta, capô e volante separados.
- **Som:** motor, chuva, passo e rua em wav.
Nada pesado demais para o repositório: até 25 MB por arquivo e 300 MB no total. Passou disso, avise antes.
