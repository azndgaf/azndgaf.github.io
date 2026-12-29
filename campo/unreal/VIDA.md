# Gente viva (Victor, 28/12/2026)

O que ele viu no navegador: **boneco tremendo, pescoço torto que não olha para você, mão estranha, ninguém parece vivo, "parece San Andreas".** Quer melhor que o GTA 6.

## Por que estava assim
No navegador, cada gesto é feito por conta nossa, em cima de poucos clipes antigos, e cada sistema puxa um osso: andar, olhar, física e mão brigam no mesmo quadro. Daí o tremor e o pescoço. **Não se conserta remendando.** A Unreal tem um só dono do esqueleto e movimento de ator de verdade.

## A base, de graça
**Game Animation Sample**, da Epic: mais de 500 movimentos capturados com atores, com *Motion Matching*: a cada instante o programa escolhe, entre todos, o pedaço que melhor continua o corpo. É o que faz virar, frear e subir guia sem tremer. Conferir se abre na 5.9; a última versão anunciada é a da 5.8.
**MetaHuman** para corpo, rosto, mão e olho, no mesmo esqueleto ou por *retarget*.

## O que faz parecer vivo, na ordem em que o olho percebe
1. **Olho antes da cabeça, cabeça antes do ombro.** Olha para você em 0,2 s com o olho; a cabeça vem depois, e só se valer a pena; o corpo, por último. Cabeça gira no máximo 60 graus sem o tronco. **Desvia o olhar** depois de 2 a 4 s: quem encara sem parar é boneco.
2. **Nunca parado.** Respira, muda o peso de perna a cada 5 a 12 s, pisca de 12 a 20 vezes por minuto, engole, coça.
3. **Mão com emprego:** celular, sacola, bolso, alça da mochila, cigarro, guarda-chuva. Mão aberta e dura ao lado do corpo é proibida. Dedo solto dobra um pouco, cada um diferente.
4. **Pé no chão:** não escorrega, sobe a guia, sente a ladeira.
5. **Cada um anda do seu jeito:** idade, pressa, salto, dor, chuva. Três ritmos por corpo, no mínimo; dois iguais nunca a menos de 25 m.
6. **Rosto acompanha a voz:** boca, sobrancelha, respiração antes de falar. Grito tem pescoço.
7. **Motivo:** cada pessoa está indo a algum lugar ou fazendo algo. As regras já existem em `campo/sistemas` (rotina, reações, denúncia): trazer a ideia, não o código.

## Reprova na hora
Tremor maior que 2 mm em osso parado; pescoço além de 60 graus; pé que escorrega mais de 1 cm; mão em garfo; olhar que atravessa você; dois no mesmo passo.

## Etapas, uma por vez
1. O personagem dele andando, correndo, parando, virando e subindo a guia com o Motion Matching, com o corpo do exemplo.
2. **Uma pessoa** parada na porta da Quitanda, que percebe você, olha, cumprimenta e volta ao que fazia. Só ela, até ficar viva.
3. Vestir com o MetaHuman dele e dela.
4. Seis pessoas na rua, cada uma com emprego para a mão.
5. Trinta, com as de longe baratas. Medir.
