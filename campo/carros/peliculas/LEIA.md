# Película: um carro, muitas profissões

Viatura, táxi, aplicativo, entrega, empresa, guincho. O carro é o mesmo; muda a película, que é **imagem projetada sobre a pintura**, e a peça do teto.

**Por que projetar:** adesivo como malha por cima da chapa treme de longe e não amassa junto. Projetado na pintura, acompanha amassado, sujeira, risco e porta aberta, e não custa triângulo.

## Gabarito (Direção)
`gabaritos/<carro>-<vista>.webp` e `gabaritos/<carro>.json`. Vistas retas, 1 px = 2 mm. Vistas: `lado-direito`, `lado-esquerdo`, `frente`, `tras`, `cima`. O json diz que metro do carro cada borda da imagem representa (x para a frente, y para a esquerda, z para cima, zero no chão, no meio dos eixos). Hoje: `grisalho`. Peça outro carro que eu gero em meio minuto: `gabarito.py`.

## Arte (Marca)
Uma pasta por película: `pm/`, `gcm/`, `cet/`, `taxi/`, `app/`, `entrega-myfudi/`.
- `lado-direito.webp`, `lado-esquerdo.webp`, `cima.webp`, `frente.webp`, `tras.webp`, no enquadramento do gabarito. Transparente onde a pintura aparece. Lado maior 2048, vistas pequenas 1024. Os dois lados são desenhados: texto nunca espelhado.
- `pelicula.json`: cor de base, brilho do adesivo (fosco ou refletivo), número de prefixo e onde ele entra, para cada viatura sair com um número.
- **PM:** base branca, detalhes em vermelho, cinza e preto, como a corporação usa desde 2019. "POLÍCIA MILITAR" e "190" podem. **Brasão, distintivo e logotipo oficiais não se copiam:** faça um escudo nosso, no mesmo lugar e tamanho.
- **GCM:** preto e azul com quadriculado. Sem a marca real do programa municipal.
- **Táxi:** branco, com a faixa e o número da licença na porta, número inventado.
- Texto e placa seguem o tom: realista, sem piada.

## Tinta (Materiais)
Em `pintura.js`, um uniforme `uPelicula`: até três amostras (lado, cima, frente ou trás), escolhidas pela normal, em espaço do carro antes da pancada, para a arte acompanhar a chapa. Entra **por baixo** da sujeira e do risco, e tem brilho próprio. Vale também para a versão de média distância. Não passe de 16 texturas: use um atlas em camadas se precisar.

## Peças do teto (Direção)
`acessorios/`: `giroflex.glb`, `luminoso-taxi.glb`, `antena.glb`. Cada carro diz onde elas vão em `encaixe_teto`.
