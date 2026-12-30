# Os cinco minutos do Victor (30/12/2026, 14h14)

**O que ele quer fazer, nas palavras dele:** "Roubar um carro, atropelar pessoas, testar tiro em pessoas, ver muito sangue, mutilação, ver a física melhor que a do GTA 6, inclusive com peso no meu boneco, ver como as pessoas reagem aos tiros, ver como a polícia reage a outras pessoas cometendo crimes, só pra ficar assistindo a IA do jogo trabalhar. Polícia se comporta como polícia, ladrão como ladrão."

**Isto é o alvo do jogo inteiro.** O que não ajuda estes cinco minutos espera.

## Decisão da Direção: o Pátio
Um mapa separado e feio, **o Pátio**: asfalto, guia, um muro, um poste, uma vitrine, quatro carros, uma dúzia de pessoas adultas, uma viatura e as nossas armas. Tudo que é sistema nasce e se testa nele, com 60 quadros. Só depois de divertido no Pátio entra na rua bonita. **O Victor joga o Pátio cedo,** sem esperar a cidade.

## Onde dá para passar do GTA 6, e onde não
O Victor: "dá pra ser melhor que o GTA sim, só vai levar tempo". **Começamos ganhando em profundidade numa quadra só:** cada batida, queda e reação vista de perto. "Melhor" aqui é a tabela abaixo passando, não opinião.

## As sete provas
| # | Prova | Passa quando |
|---|---|---|
| 1 | **Peso no boneco** | Arranca em 0,4 a 0,6 s, freia em dois passos, inclina na curva, sente guia e ladeira. Cansa. Empurrão de ombro desequilibra e ele se recompõe sem trocar de animação na cara. Pé escorrega menos de 1 cm |
| 2 | **Roubar carro** | Quatro jeitos: porta aberta, vidro quebrado, motorista tirado à força, chave tomada. O dono reage de cinco formas: entrega, corre, agarra a porta, acelera, volta atrás |
| 3 | **Atropelar** | O corpo responde ao formato da frente e à velocidade (`dano-pessoas.md`): perna, capô, vidro, teto ou chão. A lataria amassa onde ele bateu e fica a marca. **Vinte batidas, nenhuma igual**, nenhum corpo tremendo, esticado ou atravessando |
| 4 | **Tiro em gente** | Cada parte reage do seu jeito: perna cede, braço solta o que segura, tronco dobra. Ninguém voa. Alguns caem e se arrastam, a mão vai ao ferimento, o rosto muda. Furo na roupa no ponto exato |
| 5 | **Sangue e mutilação** | Regras de `SANGUE.md` e a seção abaixo |
| 6 | **Povo reage** | Ouvir, olhar, entender, decidir: de 0,3 a 1,5 s. Congela, corre, deita, se esconde, filma, socorre, liga para a polícia, grita um nome. Em 20 pessoas, cinco reações diferentes no mínimo. Dez minutos depois a rua ainda sente |
| 7 | **Polícia e ladrão sem você** | Abaixo |

## Polícia e ladrão: o jogo que anda sozinho
**Teste de ouro: o Victor larga o controle e assiste dez minutos sem se entediar.**
- **O ladrão tem motivo e cabeça:** escolhe vítima distraída, olha em volta, desiste se vê farda, combina com o parceiro, foge pela rota que conhece, larga o que roubou se aperta. Medo e coragem variam.
- **A polícia tem trabalho:** ronda, para, aborda, erra, chama reforço no rádio, isola, socorre. Só sabe o que viu, ouviu ou recebeu no rádio. Há policial calmo, afobado e preguiçoso.
- **Vítima e testemunha contam na sequência:** descrevem errado, apontam, voltam ao local, um parente chega.
- **Não é roteiro.** O jogo põe pessoas com vontade no mesmo lugar e deixa acontecer. **Dez assaltos assistidos: pelo menos seis desfechos diferentes,** e em nenhum alguém fica parado olhando a parede.
- **Modo Assistir:** uma tecla solta a câmera. Voa, segue qualquer pessoa, desacelera, volta 30 segundos. Um nome discreto em cima diz o que ela quer naquela hora ("procura carteira", "volta pra casa").
- O papel de cada um nunca vem de cor, origem ou bairro: ladrão, polícia e vítima são sorteados entre todos os corpos.

## Mutilação: nível 5, só para adulto
1. **Só quando a matéria acaba:** o membro cai quando nada mais o segura. A 12 de perto faz de uma vez; a pistola faz com vários tiros lado a lado. **Já funciona no navegador: `gelatina/ver.html`, explicado em `gelatina/LEIA.md`.**
2. **Curto e pesado, nunca enfeite.** O som some um instante, quem está perto trava ou vomita. Não há prêmio, contagem nem close automático por isso.
3. **Como montar:** sem corte pronto. Carne e osso em grade por membro, como em `gelatina/LEIA.md`, com roupa rasgada no mesmo ponto e sangue de `SANGUE.md`.
4. **Desliga no menu.** Os níveis 1 a 4 não têm isso.
5. **Não existe criança no jogo** (Victor, 14h21). Só adulto, em todo lugar.

## Como fazer, com o que a Unreal já dá (medir cada um na 2060)
| Parte | Peça |
|---|---|
| Peso, queda e reação | física do corpo ligada por cima da animação (*Physics Control* e *Physical Animation*), com força por músculo que cai conforme o ferimento |
| Carro | *Chaos Vehicles*, com a deformação de `DESTRUIR.md` |
| Cabeça das pessoas | *StateTree* para decidir, *AI Perception* para ver e ouvir, *Smart Objects* para usar porta, banco e carro. As regras já testadas em `campo/sistemas` (rotina, reações, denúncia, polícia, escuta) são a especificação |
| Sangue | Niagara, decalque e textura por pessoa |

**Conta para começar:** 12 pessoas pensando por inteiro a menos de 25 m, 20 simplificadas até 60 m. Corpo com física completa: no máximo 6 ao mesmo tempo; os outros esperam a vez ou assentam.

## Ordem no PC, uma por vez, cada uma com vídeo de 20 segundos
1. PRONTO (da cama à esquina) e primeira pessoa, que já estavam na frente
2. Pátio vazio, com ele andando: **prova 1**
3. Atropelar: **prova 3**, com um carro e um corpo
4. Tiro com a Gattolocco V9: **provas 4 e 5** até o nível 4
5. Roubar carro: **prova 2**
6. Povo: **prova 6**
7. Um ladrão, uma vítima, um policial: **prova 7**. Depois o Modo Assistir
8. Nível 5, quando o resto estiver firme
