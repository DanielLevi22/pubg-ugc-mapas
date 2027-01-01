# Estado do trabalho (leia primeiro ao retomar)

Atualizado em **2027-01-01**. Ao terminar uma etapa, atualize aqui. Detalhe fica nos arquivos citados, não nesta página.

## Objetivo

Ensinar o usuário a jogar melhor (peek, mira, decisão) com dado medido, e montar um campo de treino progressivo no UGC. Depois, um site.

## Decisões em vigor

- **NIXZYEE é a fonte principal.** Divergência se resolve medindo no jogo.
- O usuário joga **FPP**; tudo cobre FPP e TPP.
- **Nunca automatizar teclas no PUBG**, nem na conta reserva: risco de banimento, e mediria um robô. O usuário joga e grava; o Claude mede.
- Conta reserva **sem Plus**: não abre mapa nosso. Sem amigo para ajudar.
- Imagem antes de mapa novo. Commit e push só com autorização a cada vez, sem Co-Authored-By.
- Não publicar quadros de vídeo de terceiros.

## Onde está cada coisa

| Assunto | Arquivo |
|---|---|
| Peeks para o jogador, com desenhos | `docs/peeks.md` |
| Plano com etapas e metas | `docs/plano-de-treino.md` |
| Como testar e medir | `docs/teste-de-peek.md` |
| Medidor (HTML, roda sozinho) | `ferramentas/medidor-de-peek/medidor.html` |
| Treino de teclas (etapa 1; HTML, roda sozinho) | `ferramentas/treino-de-teclas/treino.html` |
| O que os outros jogadores ensinam | `pesquisa-jogadores.md` |
| Estações e ordem de montagem | `centro-treino.md` |

## Testes no jogo

| # | Teste | Situação |
|---|---|---|
| 0 | O Modo Treino grava replay? | **de lado (decisão do usuário, 2027-01-01).** Um treino (10:39) e dois TDM (10:45 e 10:48) com a opção ligada não criaram arquivo. Não se tentou reiniciar o jogo nem partida comum. Antes: Opção ligada às 10:20 de 2027-01-01; a sessão anterior começou às 09:52, com ela desligada. A entrada das 10:03 (MOD) também foi antes de ligar. Precisa entrar de novo. Busca na internet não respondeu se o treino grava |
| 1 | Direita com E × sem E (FPP) | depende do 0 |
| 2 | Esquerda com Q × sem Q | depende do 0 |
| 3 | Bad boy 5 × 4 teclas | depende do 0 |
| 4 | CDE CAQ × vencedor do 1 | depende do 0 |
| 5 | Agachar: alternar × segurar | por último |

Para conferir o teste 0: procurar pasta `Demos` em `%localappdata%\TslGame\Saved` e `JoinToDedicatedServer` no `Logs\TslGame.log` (horário UTC).

## Ferramentas: o que já foi testado (2027-01-01)

- Medidor: 12 de 12 saídas em vídeo sintético; margem em `docs/teste-de-peek.md`. Erros achados e corrigidos: ruído de compressão virava corpo; câmera mexida dava 0 saídas sem aviso. Falta replay real.
- Treino de teclas: as 12 sequências conferidas e um bloco com teclado simulado. Falta o usuário usar.
- Edge de teste: usar perfil já aberto uma vez e um por vez; com perfil novo a página fica parada.

## Teclado do usuário

MCHOSE Ace 68 (não é Wooting), perfil **PUBG NIXZYEE**, com os valores do NIXZYEE copiados à mão pelo M HUB. Tab, Caps e X em 3,40 mm, o máximo dele. Remap não copiado.

## Peek do usuário: 1ª análise em vídeo (2027-01-01)

`Downloads/peek.mp4`, 72 s, 30 quadros/s, mapa `quina.pugc`, TPP com mira em primeira pessoa. Régua: posição da borda da parede na tela. Queixa dele: "movimento sujo"; fecha a vista quando tenta ir rápido.

| Trecho | Exercício | Imagem quase parada | Maior pausa | Mira na parede | Resultado |
|---|---|---|---|---|---|
| 8,8–17 s | SAIDA, 15 m | 20% | 0,20 s | 12% | 1º bot com 10 balas; o 2º levou 22 e não caiu |
| 32,7–38,9 s | PRIMEIRA BALA, 15 m, VEL 3 | 12% | 0,10 s | 40% | 18 balas, nenhum abate |
| 45,6–51,2 s | VER E ATIRAR | 35% | 0,50 s | 0% | abate com umas 14 balas |

- Erros: vai e volta sem parar (uns 0,45 s por ciclo no pior trecho); atira durante o movimento; agacha no meio do tiro e a mira sobe ou desce no alvo; fecha e reabre a mira no meio da luta (14,6, 47,2 e 48,5 s), ao contrário do NIXZYEE.
- Ponto bom: só 2 toques no vermelho. O problema é mira e ritmo, não exposição.
- Treino passado: sair, parar, 1 a 3 balas, voltar; sem C; mira sempre aberta. Novo vídeo depois, para comparar com esta tabela.
- **Mapa confirmado no vídeo:** bot volta depois de morrer, os três exercícios trocam, a limpeza funciona, dano de 10 no vermelho. Ficou em amarelo 60: falta saber se só inclinar com E dá dano em 30. Os bots funcionam, disse o usuário.
- Ler vídeo no Edge sem janela: esperar `requestVideoFrameCallback` depois de mudar o tempo; só `seeked` devolve quadro velho e parece vídeo congelado.

## Prova 1 do usuário (2027-01-01, `Downloads/prova.mp4`)

**−22 pontos, 16,89 s**, 60 balas, amarelo 60. Com a regra nova (bala depois do abate não desconta) daria **+3**. Um dos 10 abates foi do bot fantasma (falha do mapa), então é número de partida aproximado.

| Conta | Pontos |
|---|---|
| Abates (tempos de 0,83 a 2,64 s) | +26 |
| Cabeça: 0 de 10 | 0 |
| 17 balas erradas antes do abate | −17 |
| Vermelho: 2 vezes, as duas entre um bot e outro | −6 |
| 25 balas depois do abate | −25 |

- Matou com a 1ª bala em 3 de 10. Nesses, a borda da parede andou 58, 64 e 148 px no último 0,25 s; nos de 3 ou mais balas, quase sempre 184 a 202 px. Amostra pequena.
- O melhor exemplo é o 8º: recarregou atrás da parede, ficou 0,63 s parado, saiu e matou na 1ª bala.
- Vai e volta umas 3 inversões por segundo; fora o 8º, a maior pausa com bot à mostra foi 0,10 s. Medida com régua nova: não comparar com a tabela de cima.

## Prova 2 do usuário (2027-01-01, `Downloads/PROVAS-2.mp4`)

**+15 pontos, 17,89 s**, amarelo 60. Comparar com +3 da prova 1 (regra nova).

| | Prova 1 | Prova 2 |
|---|---|---|
| Balas erradas antes do abate | 17 | 10 |
| Abates com a 1ª bala | 3 de 10 | 4 de 10 |
| Toques no vermelho | 2 | 1 |
| Cabeça | 0 | 0 |
| Mudanças de direção por segundo | 3,0 | 2,0 |

- **Os 10 erros vieram da dupla de abertura:** ele toca duas balas rápidas; em 4 bots as duas erraram. Orientação: primeiro tiro sozinho (AUG em tiro único), só atirar de novo depois de corrigir.
- Esvaziou o pente no 8º bot e a recarga pegou o 9º: 3,70 s. Orientação: recarregar entre bots com menos de 15 balas.
- **Não se confirmou** a ligação "tela parada no último 0,25 s = mata na 1ª bala": nesta prova os valores se misturam (22 a 182 px com 1ª bala; 22 a 230 sem). Não repetir como regra.

## Próximos passos

1. Estação 1 (Quina da direita): `quina.pugc` jogado e funcionando. **`quina-prova.pugc` corrigido na pasta do jogo: prova 2 feita. Meta da prova 3: errar no máximo 5 balas, com o primeiro tiro sozinho.** O que confirmar está em `centro-treino.md`. Depois, novo vídeo para comparar com a tabela acima.
2. Prova aprovada, ela vira o mapa principal da estação; apagar `teste-quina.pugc` e `gerar_teste.py`, pôr o mapa no README e começar a estação 2 (Dois lados) pelas imagens.
3. Os testes 1 a 5 só voltam se um replay aparecer.
