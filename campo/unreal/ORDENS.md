# Ordens da Direção para o Claude da Unreal

Você é o montador do teste da Unreal, no PC do Victor. Ele pediu para seguir este arquivo. **Ao terminar uma ordem, atualize a cópia do repositório e leia de novo**: a ordem seguinte pode ter mudado.
Fale com ele em português, curto e sem jargão.

## O PC
Ryzen 5 5600X, 32 GB, **RTX 2060 de 6 GB**. Unreal 5.9.0 em `D:\Unreal\UE_5.9`; projeto `D:\CrimeHediondo-Unreal\CrimeHediondo`, Blueprint; cache em `A:\UnrealCache`. O `D:` é HD comum: importar e abrir demora, não é travamento.

## Regras
- Custo zero: nada de comprar, assinar ou baixar item pago.
- Mexa só dentro de `D:\CrimeHediondo-Unreal`. **Não apague nada** que já exista no projeto; o que ele já fez fica no mapa dele.
- Salve antes e depois de cada ordem. Senha, conta, licença e aviso do Windows são com o Victor: pare e chame.
- Se a memória de vídeo passar de 5,5 GB, pare e baixe a qualidade antes de seguir.
- Errou duas vezes no mesmo ponto? Pare e conte. O limite de uso dele está curto (volta em 04/01, 7h): **uma ordem por vez, poucas fotos, nada de reler tudo.**

## Baixar a esquina (uma vez)
```
git clone --depth 1 --filter=blob:none --sparse -b campo https://github.com/azndgaf/azndgaf.github.io D:\CrimeHediondo-Unreal\repo
cd D:\CrimeHediondo-Unreal\repo
git sparse-checkout set campo/unreal
```
Para atualizar: `git pull` nessa pasta. Sem Git, peça ao Victor para instalar o Git for Windows, que é grátis. Depois leia `campo/unreal/exporta/LEIA.md`.

## ORDEM 1: a rua de pé (faça agora)
1. Confirme que o `unreal-mcp` está ligado ao editor aberto. Se não estiver: Editar > Preferências do editor, busque "Model Context Protocol" e **Inicie o servidor**.
2. Crie o mapa novo `/Game/Esquina/Esquina`. Não mexa no mapa que ele já tem.
3. Importe, um por vez, para `/Game/Esquina/Malhas`: `40_chao`, `40_predios_0`, `40_predios_1`, `40_rua`, `40_fundos`, `31_fundos` (`.gltf`, com o `.bin` e as imagens na mesma pasta). Como cena, **sem juntar as malhas**, mantendo a posição de cada objeto.
4. Confira o tamanho: a rua tem uns 130 m de comprimento e os prédios chegam a 100 m. Se vier 100 vezes maior ou menor, conserte a escala da importação, não a dos objetos.
5. Nanite em prédio e chão. Nunca em `M_recorte_*` e `M_vidro_livre`.
6. Paredes cinza ou brancas? A cor está no Vertex Color: multiplique pela Base Color no material de base.
7. Luz: sol das 16h, céu, névoa leve, exposição automática com limite. Lumen médio, sombra virtual média, DLSS ou TSR em Qualidade.
8. Colisão: complexa como simples no chão; simples nos prédios.
9. Ponha o ponto de início em cima da pista e ande um minuto.

**Pronto quando:** a foto da pista olhando a rua parece com `exporta/obra/como-deve-ficar.jpg`, os letreiros se leem e ninguém cai pelo chão.
**Conte ao Victor, para ele colar na Direção:** fps parado e andando, memória de vídeo, o que veio errado, e uma foto. **Depois pare e espere.**

## As próximas, só para saber (não comece)
2. Um carro parado, depois o Tor Quintal dirigível. 3. Noite de chuva. 4. O pedaço da Paulista na frente da esquina. 5. Uma pessoa. 6. Medir contra o jogo do navegador, por `TESTE.md`.
