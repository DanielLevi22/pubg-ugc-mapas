# Teste de peek: qual é o melhor para você

Aqui a gente troca opinião por número. Você joga e grava; o [Medidor de peek](../ferramentas/medidor-de-peek/medidor.html) conta quadro a quadro quanto do seu corpo o inimigo viu e por quanto tempo.

**Situação em 01/01/2027:** o medidor está pronto, mas **este teste está parado**. Jogamos um Modo Treino e dois TDM com o replay ligado, e o jogo não criou nenhum arquivo. Ainda não tentamos reiniciar o jogo nem uma partida comum. Enquanto isso, siga o [plano de treino](plano-de-treino.md).

## Os três números

| Número | O que diz |
|---|---|
| **Risco** | quanto do corpo apareceu × por quanto tempo. Menor é melhor |
| **Acertos** | balas no alvo em cada saída |
| **Nota** | acertos ÷ risco. Maior é melhor |

Um peek que acerta muito mas deixa você meio segundo inteiro de fora pode valer menos que um que acerta uma bala e some.

## Regras para o resultado valer

- **Mesma quina, arma, mira e distância** nos peeks comparados.
- **30 saídas de cada**, em blocos de 10 misturados: A, B, B, A, A, B. Assim o cansaço e o aquecimento não ajudam nenhum lado.
- **Saída errada também conta.** Um peek que falha muito é um peek pior para você hoje.
- **Diferença pequena é empate.** O medidor só aponta vencedor quando a diferença é clara.
- **Um vencedor por situação.** Não deve existir um peek melhor para tudo.

## Como gravar

1. Nas configurações do jogo, ligue a gravação de **Replay** e só depois entre na partida.
2. Escolha uma quina reta. Antes de começar, **saia de corpo inteiro** por 2 segundos e volte: o medidor usa isso como 100%.
3. Faça o bloco de 10 saídas. Entre uma e outra, fique escondido por 1 segundo.
4. Saia da partida e abra o replay. Com a câmera livre, pare no **lugar do inimigo**, na altura da cabeça dele, e não mexa mais.
5. Grave a tela. Com o replay em 0,5x, a medida fica duas vezes mais precisa. Grave no mesmo dia: um replay pode parar de abrir depois de uma atualização do jogo ([exemplo de 2018](https://www.newsweek.com/entertainment/video-games/pubg-update-21-live-training-mode-mk47-tukshai-patch-notes-1117969)).

## Como medir

Abra o arquivo `ferramentas/medidor-de-peek/medidor.html` no Chrome ou no Edge e siga os botões de 1 a 5. O vídeo não sai do seu computador.

## Os testes, na ordem

| # | Pergunta | Compara |
|---|---|---|
| 1 | Pela direita, em FPP, inclinar atrapalha? | Direita com E × sem E |
| 2 | E pela esquerda? | Esquerda com Q × sem Q |
| 3 | O E no fim do bad boy faz falta? | 5 teclas × 4 teclas |
| 4 | O CDE CAQ compensa a dificuldade? | CDE CAQ × vencedor do teste 1 |
| 5 | Agachar em alternar ou segurar? | o mesmo bad boy, nas duas opções |

O teste 5 fica por último porque exige uns dias para a mão se acostumar.

## Quanto confiar no medidor

Testado em 01/01/2027 com vídeos feitos por nós, em que a resposta certa era conhecida:

| O que testamos | Resultado |
|---|---|
| Achar as saídas | 12 de 12, nos dois vídeos |
| Tempo exposto | erro de até 30 ms em vídeo de 60 quadros |
| Corpo à vista | mede um pouco a mais: 22 a 25% onde era 20%; 45 a 51% onde era 40% |
| Dizer que há vencedor quando é empate | cerca de 2 em 100 com 30 saídas; 4 em 100 com 10 |
| Câmera que se mexe no meio | avisa e não dá resultado |

Ainda **não foi testado com um replay de verdade**. Use para comparar um peek com outro, não como medida exata.

## O que o número não mostra

- **A surpresa.** O inimigo do replay não reage. Só um 1v1 mostra isso.
- **O tempo exato ao vivo.** A internet atrasa o que cada um vê, e o replay pode não ser idêntico. Ele serve para comparar um peek com outro.
- **O seu teto.** É o retrato de hoje. Repita a cada duas semanas.
