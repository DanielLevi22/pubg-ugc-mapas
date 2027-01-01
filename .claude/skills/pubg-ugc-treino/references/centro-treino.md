# Centro de treino: plano e andamento

**Comece aqui para qualquer mapa de treino.** Pedido do usuário (2026-12-30): treinar tudo que forma um jogador completo, incluindo peeks e truques avançados. Os mapas TDM estão prontos por enquanto.

## Como trabalhar

1. **Uma estação por vez.** Leia só a ficha dela e as receitas citadas. Não projete as outras no caminho; ideia nova vai para "Ideias guardadas".
2. Etapas: `ideia → imagem → aprovada → arquivo → testada → oficial`. Só gere o `.pugc` depois de o usuário aprovar a imagem.
3. Cada estação nasce em arquivo próprio e pequeno. Juntar num mapa único (lobby com botões, receita 9) é o último passo.
4. Ao mudar de etapa, atualize a tabela. O que o jogo confirmar vai, com data, para "Confirmado no jogo" de `receitas.md`.
5. **Toda estação serve para FPP e TPP** (pedido do usuário, que joga FPP): câmera "FPS and TPS", troca com B. Teste nos dois.
6. Só entra técnica legítima: nada de bug, macro ou script.

## Andamento

| # | Estação | Treina | Etapa | Próximo passo |
|---|---|---|---|---|
| 1 | **Peek** | sair, atirar e voltar | arquivo (`mapa-peek/peek.pugc`); teste do P1 passou | usuário testar os 5 postos |
| 2 | Spray | recuo de 10 a 100 m | arquivo (`mapa-recuo/recuo-v2.pugc`) | falta o retorno do usuário |
| 3 | Pré-mira e primeiro tiro | mira na altura da cabeça | ideia | |
| 4 | DMR | 100 a 200 m, parado e andando | ideia | depende dos bots |
| 5 | Troca de alvo | 2 a 4 alvos seguidos | ideia | |
| 6 | Granada | janela, porta, atrás de muro | ideia | |
| 7 | Movimento | pulo, janela, percurso com tempo | ideia | |
| 8 | 1v1 | tudo junto, com decisão | ideia | |

Peek em primeiro foi sugestão do Claude; o usuário ainda não confirmou a ordem.

## Provas técnicas pendentes

Resolva dentro da estação 1, porque as outras dependem delas.

- [x] (teste do P1, resposta geral do usuário) **Bot aparece?** No primeiro teste, com Máximo de Gerações = 1, não apareceu. Testar com valor maior e `Fill Test Players` desligado. Mapas de terceiros têm bots, então o editor permite.
- [x] (idem) **Bot anda** entre dois pontos (receita 5) e renasce (receita 4).
- [ ] **Área (#6) percebe o peek?** Ela deve detectar o corpo; não se sabe se a inclinação com Q/E conta.
- [ ] **Stop Timer zera a contagem**, ou o próximo Start continua de onde parou?
- [ ] **Quem leva o dano** quando o #17 é acionado pelo #10? Até saber, use Alvo = Selected Team, equipe 1, um jogador por vez.

## Limites do editor

- Bot não atira nem reage. Pressão real só com outra pessoa.
- Não há como detectar inclinação, mira no ombro ou luneta. O mapa cria a situação; a execução fica com o jogador.
- **O Temporizador (#10) tem intervalo mínimo de 1 s.** Exposição menor que isso não pode ser punida por tempo; use distância (abaixo). O Cronômetro (#46) mostra milissegundos, mas só mede.

## Técnicas

**As principais estão em [peeks.md](peeks.md)**: os peeks do vídeo que o usuário indicou, com teclas e tempos. A tabela abaixo é complemento, de guias da comunidade sem tempos, lidos em 2026-12-30.

| Técnica | Execução (teclas padrão) | Fonte |
|---|---|---|
| Lean peek | Q/E mirando; sair pela direita = E | [A] |
| Jiggle peek | aparecer por uma fração de segundo e voltar | [A] |
| Shoulder peek (DG98), direita | mira no ombro atrás da parede → D + E + luneta → atirar → A para voltar | [B] |
| Shoulder peek, esquerda | Q + mira no ombro → A + luneta → atirar → D para voltar | [B] |
| Variação do shoulder peek | acrescentar C (agachar) ao atirar; voltar em pé é mais rápido | [B] |
| Agachar atirando | C no início da luta, já atirando; repetir só até uns 15 m | [C] |
| Andar e plantar | A/D em ritmo irregular, parar e só então atirar | [C] |
| Pré-mira | mira na altura da cabeça antes de sair | [A] |

- O shoulder peek exige **mira no ombro e luneta em botões separados**: em Teclas > Combate, luneta no botão direito e mira no ombro em "Mouse Button 2" (nome usado pela fonte; conferir no menu).
- Encostar demais na parede levanta o cano da arma [B]. Deixe espaço atrás da cobertura.
- Fora do plano: "CC peek", que segundo [D] usa a diferença de ping e não é bem explicado.

[A] https://gamertagmythras.com/blog/pubg-battlegrounds/pubg-peeking-guide
[B] https://vortexgaming.io/en/postdetail/714600 (sem data)
[C] https://gamertagmythras.com/blog/pubg-battlegrounds/pubg-drop-shot-jiggle-peek-guide
[D] https://vortexgaming.io/en/postdetail/507530 (sem data)
Regras do jogo: https://pubg.com/en/clause/rules_of_conduct
Referência de mapa com bots (só a descrição; não abrir o arquivo): https://www.curseforge.com/pubg-battlegrounds/game-mods/esports-training-map-by-mersell

## Ficha 1: Peek

**Objetivo:** sair só o necessário, acertar e voltar antes de ser punido.

**Postos**, lado a lado, todos atirando para +Y (luz boa):

| Posto | Cobertura | Alvo | Peek treinado |
|---|---|---|---|
| P1 | parede reta, saindo pela direita | 25 m | AD, TPP clássico |
| P2 | parede reta, saindo pela esquerda | 12 m | tiro sem mira pela esquerda |
| P3 | sala fechada, uma porta de cada lado de um pilar | 5 m | escopeta, direita e esquerda |
| P4 | parede alta e, ao lado, muro baixo de 1,2 m; mira 3x | 50 m | CDE CAQ na parede, bad boy de 5 teclas no muro |
| P5 | carro ou cobertura inclinada | 40 m | bad boy de 4 teclas |

As distâncias são palpite do Claude; o vídeo não dá números. Ordem de aprendizado sugerida: TPP clássico, bad boy, tiro sem mira pela esquerda, escopeta, CDE CAQ. O AD entra conforme o teclado.

**Punição, em duas áreas (#6) fora da cobertura:**

- *Área curta*, colada na quina: tolera até 1 s. On Enter → #10 Start Timer; On Exit → #10 Stop Timer; #10 On Time Reached → #17 Damage Player.
- *Área funda*, um passo além: saiu demais, dano na hora. On Enter → #17 Damage Player. É ela que ensina, porque um peek bom dura 0,15 a 0,35 s e o temporizador só conta a partir de 1 s.

Dano 10 (25 matava rápido demais em treino) e área curta de 60 cm; ajustar no jogo.

**Não punir quem avança com área invisível.** A 1ª versão tinha uma na frente da cobertura, e o usuário tomou dano sem entender por quê (2026-12-31). Limite se mostra com peça.

**Estação completa:** `mapa-peek/gerar_peek.py` gera `peek.pugc`.

- *Chão:* tapetes coloridos (#6 decorativo de 6 cm): verde = fique aqui, amarelo = pode sair, vermelho = dano. Uma tira cinza de 4 cm não foi entendida.
- *Linha de tiro:* barreira vermelha 16103 com 0,55 m de altura; segura quem avança e não tapa o tiro.
- *Bots espiando:* parede estreita com um bot em cada ponta (P1, P2 e P4). Conferir com `esconde.py`: 0% do corpo à vista escondido, só uma parte ao sair. Bot no canto da frente da sala não serve: aparece inteiro pela porta mesmo com o jogador escondido.
- *Botões de atirar:* regra do usuário (2026-12-31): atirar só ativa **função do campo**, o botão é **vermelho e grande** (pilha de sacos de areia foi reprovada: não parece botão) e as **armas ficam na mesa** com todos os acessórios, como no TDM. Cada posto tem, no painel acima da cobertura: 1 BOT, TODOS, PARADO, PEEK, PEEK VARIADO, ANDANDO, VEL 1 a 7, CAPA 1 a 3, COLETE 1 a 3, SEM e LIMPAR.
- *Botão:* placa vermelha (#6 decorativo) com a bola RedBall (#19, `OnDamaged`) na frente. A bola tem uns 6 cm no jogo; vai com `scale3D` 12, e dispositivo aceita escala (visto no jogo).
- *1 BOT:* sorteia um lugar; morreu, nasce outro. *TODOS:* todos os lugares; cada bot que morre volta sozinho 3 s depois. Para isso cada bot é uma equipe só dele (vaga n = equipe n+1): #3 `bSendOnDeathByEnemy` da equipe → #10 → #34 daquele lugar. `teamSize` = 1 + vagas. O usuário achou que "ficou bom" (2026-12-31), sem falar do renascimento em separado. Reserva que já funcionou (print de 2026-12-31, equipe 2 com 4 pontos): contar as mortes com #1 (`targetPoint`) e chamar a leva inteira. Não usar `bSendOnEnemyKilledLast`: os bots amontoavam, provavelmente porque o jogo não conta bot como vivo.
- *Quantidade:* no máximo 1 ou 2 bots em cada ponta de cobertura (pedido do usuário), com as coberturas separadas.
- **Receita do bot que faz peek (versão que o usuário achou "muito boa" no jogo, 2026-12-31). Usar em toda estação nova:**
  1. Bot parado e teletransporte entre dois pontos; nunca andando.
  2. Encostado no cover, com a posição calculada do olho de quem atira: aparece cabeça e um ombro.
  3. Escondido = 0% à vista. Cover alto: recua para dentro. Cover baixo: some para longe, atrás da parede do fundo (salto de 5 m ou mais, senão o bot desliza e parece andar).
  4. Vizinhos do mesmo lado em ritmos diferentes.
  5. Um bot por vaga: limpar no botão, limpar de novo 1 s depois e só então nascer.
  6. Antes de entregar: `esconde.py` (0% escondido), `simula.py` (sem repetido, sem vizinhos juntos) e olhar as imagens de onde o jogador olha.
- *Quanto do bot aparece (pedido do usuário com print, 2026-12-31):* só cabeça e um ombro, com o corpo cortado pela quina, e pelo peitoril nas janelas. Vale para todos os bots. Montagem aprovada no jogo:
  - *Encostado:* centro do corpo 0,55 m atrás do cover (`ENCOSTO`). A até 1,8 m atrás, cada ângulo mostrava um tanto diferente, até o corpo inteiro. Perto demais, o jogo pode empurrar o bot no teletransporte.
  - *Medido do olho de quem sai no peek* (`OLHO` e `repica` em `gerar_peek.py`): a linha do olho ao bot passa 0,03 m para fora da quina no chão e 0,12 m nas janelas. Bot do outro lado do pátio pode aparecer menos ou sumir; aparece ao sair pela outra porta.
  - *Cobertura baixa:* 1,4 m de altura (`ALTURA`), para um bot em pé mostrar só cabeça e ombros. As peças originais têm de 0,9 a 1,2 m e mostravam o peito.
  - *Cobertura baixa no PEEK:* o bot some para o fim do terreno, atrás da parede de tijolo, e volta no mesmo lugar; de quem atira, parece que agachou e levantou. Antes ele pulava 0,9 m para o lado com a cabeça sempre à vista. Não há ação para agachar um bot já nascido.
- *Modos dos bots (pedido do usuário, 2026-12-31):* botões PARADO, PEEK (padrão), PEEK VARIADO e ANDANDO, válidos para todos os postos. O comportamento é fixo em cada #34, então cada lugar tem três, e só os do posto e do modo em uso ficam ligados (`PREPARA_<modo>`). Trocar o modo tira os bots e recomeça a função em uso (`RELE_*`).
  - *PARADO:* o mesmo ponto em que o bot do PEEK aparece.
  - *PEEK:* vaivém curto na ponta, como quem aperta A e D, por teletransporte; recolhe 0,95 m e some por completo.
  - *ANDANDO:* caminho de uns 4 m; nas janelas do lado, passa de uma para a outra. O usuário gostou como modo à parte.
  - **Raio de chegada do #39:** o jogo dá o ponto por alcançado antes de o bot chegar. Pontos a 0,8 a 1,4 m: só vira no lugar. A 2,55 m: o usuário achou que anda demais para um peek. A 4,3 m: anda quase tudo.
  - O bot vira o corpo para onde anda; o editor não tem passo lateral nem opção de olhar para o jogador. O usuário não gostou: parece ir para frente e para trás.
  - *PEEK por teletransporte (#13 `TeleportToTarget`), confirmado no jogo no P1 (2026-12-31): o usuário "gostou muito" e pediu em todos os postos.* Bot parado (`Nothing`), alternando dentro e fora. É o mesmo bot, então o dano acumula (exigência do usuário). Andar não serve: o bot para antes da ponta e no P3 as janelas ficaram vazias. **A confirmar:** bot no andar de cima não cai; qual alvo pega, `HasTagPlayer` (etiqueta do #8) ou `SelectedPlayer`. P1, P2, P4 e P5 usam os dois; o P3, só a etiqueta (poupa 26).
  - *VELOCIDADE 1 a 5 (pedido do usuário):* vale para o PEEK em todos os postos. Volta inteira / tempo fora: 2,2/0,9, 1,7/0,7, 1,3/0,55 (padrão), 1,0/0,45 e 0,7/0,3 s. **A confirmar** no jogo se a 5 aguenta o ritmo.
  - *Relógio:* o #10 não aceita menos de 1 s nem muda de tempo, então há um conjunto por velocidade, igual para todos os bots; o botão para todos e começa um. Cada "sai" já agenda o próximo "sai" e a "volta" dele. Quem sai com quem está em `RITMO`. Um conjunto por vaga passaria do limite de dispositivos.
  - *Vizinhos do mesmo lado nunca saem juntos (pedido do usuário, 2026-12-31).* P1, P2, P4 e P5: dois grupos alternados. P3 (13 bots): rodízio de quatro grupos, uns 3 à mostra por vez; cada bot sai uma volta sim, outra não. A lista `VIZINHOS` é conferida por `simula.py`.
  - *Bot repetido (visto no jogo, 2026-12-31):* ficavam dois na mesma vaga, e um empurrava o outro uns 0,7 m para longe da quina. Causa provável, reproduzida no simulador e não provada no jogo: a morte pela limpeza conta como abate e agenda um retorno; ou o bot com menos de 1 s de vida, invencível, escapa dela. Correção, aprovada no jogo: segunda limpeza 1 s depois do botão (`ZERA_1`), e cada morte limpa a vaga inteira.
- **Segunda leva (2026-12-31), testada em arquivo à parte e depois juntada ao `peek.pugc` a pedido do usuário.** Vale como método: o que já foi aprovado não muda enquanto o novo está em teste.
  - *PEEK VARIADO (pedido do usuário):* atrás de cobertura baixa, o bot some e volta em um de quatro pontos sorteados (#22), sempre atrás da própria cobertura (`VARIA`). Nas quinas e janelas fica igual ao PEEK.
  - *Sem padrão (pedido do usuário, 2026-12-31):* sorteio puro repete o mesmo canto e dá para adivinhar. Cada #13 usado se desliga e religa os outros três (`TriggerTeleport`), então o ponto nunca repete. **A confirmar:** se o #22 sorteia também os desligados; nesse caso, 1 vez em 4 o bot fica escondido mais uma volta, e o ritmo também varia. `simula.py` confere a repetição.
  - *Salto curto desliza (hipótese forte, 2026-12-31):* com o esconderijo a uns 3 m e um ponto diferente a cada volta, o usuário viu o bot "andando". Provável suavização do jogo: na Unreal, por padrão, salto abaixo de uns 3,8 m é suavizado. O esconderijo passou para o fim do terreno (saltos de 5 a 43 m). Depois disso o usuário disse "está ficando bom", sem falar de deslizar. Se o P4 (5 m) ainda deslizar e os outros não, o limite é maior.
  - *Entrega:* o usuário abre o mapa em `%localappdata%\TslGame\Saved\UGC`. Arquivo com nome novo não aparece lá sozinho: copiar e avisar o nome.
  - *Velocidades 6 e 7:* 0,5/0,2 e 0,4/0,2 s. Volta abaixo de 1 s = várias correntes de relógio (`CORRENTES`); com número ímpar, as outras partem do par 2, senão vizinhos saem juntos.
  - *A velocidade vale para o ANDANDO:* #20 `SetSpeedScale` de 50% a 200% (o máximo) sobre a etiqueta comum BOTS; a 3 é 100%. **A confirmar** se o #20 pega em bot.
  - *Qual alvo do #13 pega:* no VARIADO, `HasTagPlayer` está em P1 (os dois), P4 esquerda, P5 caixa e carro; `SelectedPlayer`, em P2 (os dois), P4 direita e P5 sacos. O usuário mandou juntar tudo sem apontar bot sumido, então os dois devem funcionar; ele não respondeu item por item. Se for preciso espaço, tirar um deles.
  - *Espaço:* 999 de 1000 dispositivos. A placa vermelha dos botões virou peça 16103 achatada (poupa 90) e o P3 ficou só com a etiqueta. Antes de pôr mais alguma coisa, cortar.
  - Dois bots na mesma cobertura andam em fileiras separadas por 0,9 m, para não se baterem.
  - Conferir com `caminho.py` (bate em peça? tem piso?), `esconde.py` (à mostra/recolhido/andando) e `simula.py` (mede também o tempo de cada velocidade).
- *P3, pátio de dois andares (pedido do usuário):* 16 x 21 m, sem teto, três janelas altas na frente, duas de cada lado, duas portas e coberturas no térreo: 13 bots. Janela lateral só serve a uns 10 m ou mais da porta: mais perto, o bot aparece com o jogador escondido. Atrás de janela, tijolo: branco sobre branco some.
- *Limite de 100 ações por dispositivo:* com 13 vagas e três modos os botões chegam a 100, o máximo; o que não cabe vai em um #10 de 1 s (`COM_VARIADO`). Mais bots exige dividir o botão com um #10.
- *Capa e colete nos bots:* um #12 por nível e por vaga, `recipientType` = equipe da vaga; o kit vale para todos os postos e a luz acende em todos. `TriggerDummySpawn` do #34 inicia um #10 que entrega 1 s depois, uma vez só: com duas entregas o chão encheu de capas e coletes. Bot aceita item do #12 (print de 2026-12-31).
- *Kit padrão dos bots:* capa 2 e colete 2 (pedido do usuário). SEM deixa os próximos sem nada; LIMPAR só tira os bots e zera, o kit escolhido continua.
- *Opção ativa acesa:* placa #6 verde maior que a vermelha, com `ActivateDevice`/`DeactivateDevice`. Funciona: desligada some, ligada aparece de dia (print de 2026-12-31). As luzes #33 saíram.
- *Distância:* mesas a uns 18 m do painel. A 7 m o usuário tinha de mirar para cima o tempo todo.
- *Mesa de madeira:* o usuário pediu outro material no lugar do concreto 13004; `tampo()` faz tábuas com a viga 12068 achatada.
- *Material das paredes:* os pisos 13001/13002 em pé parecem camuflagem suja e foram reprovados. `parede()` usa o painel branco 12016 do campo de treino (322 triângulos), enterrado no chão em vez de achatado; teto liso 13010 (12). No jogo ficou bom (print de 2026-12-31).
- *FPS:* o usuário sentiu queda (2026-12-31). Contar triângulos antes de entregar: os 88 contêineres 16058/16061 da borda tinham 553 mil dos 656 mil. Com o muro 12017 (244 cada) o mapa ficou em cerca de 116 mil. Contêiner só em pouca quantidade. **A confirmar:** se resolveu; se não, os próximos suspeitos são as 760 peças das letras e os volumes #6 translúcidos.
- *Botão atingido se desliga e volta em 1 s* (#10 → `ActivateDevice`), senão rajada ou chumbo de escopeta repete a função.
- *Letras:* não há texto livre nem peça de letra. `escrever()` em `gerar_peek.py` faz cada traço com o piso 13002 visto de topo (borda creme, a testar). Traço de 0,5 m ou mais, letra de 0,9 m ou mais. Não usar o cubo 16200 reduzido: a poucos metros ele some e só fica a sombra (print de 2026-12-31).
- No muro baixo e no carro o peek é para cima e não há punição.
- Cada lugar gera até 90 bots.

**FPP e TPP:** os mesmos postos servem aos dois. Em P1 e P2, o alvo precisa variar de posição, senão o TPP decora e o FPP não treina reação. Ver a tabela em [peeks.md](peeks.md).

**Ordem de teste:**

1. P1 com alvo fixo #19 e placar (receita 3).
2. P1 com as duas áreas coloridas visíveis e a punição.
3. Bot parado no lugar do alvo; depois andando.
4. Bot em posição aleatória (receita 6).
5. Copiar para P2 a P5.

Se os bots falharem, a estação continua útil com alvos fixos.

### Teste do P1 (arquivo de teste já apagado)

Botão com 1 tambor: bot sorteado (abateu, outro nasce em 1 s). 2 tambores: bot que anda a 20 m. 3 tambores: zera o placar. Bola vermelha sobre o tambor: alvo fixo de reserva. Temporizador à vista de propósito.

Resultado em 2026-12-30: o usuário disse "ta funcionando como voce ta falando", sem responder item por item. Tomado como: bots aparecem, renascem e andam, e a punição funciona. Inclinação e peek muito rápido continuam **sem resposta clara**.

O que cada resultado decide:

| Pergunta | Se sim | Se não |
|---|---|---|
| O bot sorteado aparece? | segue o plano | alvos fixos #19 |
| O bot que anda aparece e anda? | DMR com alvo móvel | falta malha de navegação na plataforma suspensa? testar no chão da ilha |
| ~~A área amarela cobre exatamente a tira cinza do chão?~~ | **sim**, print de 2026-12-30: `boxExtent` é meia medida | |
| Inclinar sem dar o passo aciona a amarela? | a área serve também para o lean | só passos são punidos |
| Um peek rápido faz o temporizador piscar? | a #6 vê saídas curtas | punição só pela vermelha |
| O temporizador volta a zero a cada saída? | Stop zera | trocar por outro circuito |
| Tomou dano ao demorar 1 s no amarelo? E ao pisar no vermelho? | circuitos valem | ver o Alvo do #17 |

## Progressão do campo de treino (2027-01-01)

O campo segue as seis etapas de `docs/plano-de-treino.md`; cada estação diz qual etapa treina. Ordem de montagem sugerida pelo Claude, a confirmar com o usuário:

| Ordem | Estação | Etapas | Aproveita | Depende de |
|---|---|---|---|---|
| 1 | **Quina da direita:** com e sem E; depois ver e atirar | 2, 3 | P1 do `mapa-peek`, com vermelho mais colado | aprovação das imagens |
| 2 | **Dois lados:** tronco ou bloco estreito, alvo alternado | 2, 4 | bot com teletransporte | – |
| 3 | **Bad boy em etapas:** muro baixo, vermelho à esquerda e à direita (subir e descer sem sair do lugar) | 1, 2, 3 | P4 | teste 3 |
| 4 | **Três distâncias:** primeira bala, rajada, tiro a tiro e dois alvos | 3, 4 | posto 2 do Peek Avançado | – |
| 5 | **Parou, pagou:** dano em quem fica fora depois do abate | 5 | `OnDeath` do bot → #10 → #17 | #10 não conta menos de 1 s |
| 6 | **Granada e entrada** | 4, 6 | – | – |
| 7 | **Prova:** 60 s, tudo sorteado | 5, 6 | posto 5 do Peek Avançado | 1 a 5 aprovadas |

**Estação 1, Quina da direita: `mapa-quina-direita/quina.pugc`, mapa completo esperando o teste do usuário (2027-01-01).**

- `gerar_quina.py` monta; cenário e painel em `prototipo.py`; mesas, relógios e roupas vêm do `mapa-peek` (só os dispositivos citados em `FICA`, com números novos). `simula.py` testa os botões. 388 dispositivos.
- SAIDA (bot parado), PRIMEIRA BALA (bot que sai e volta) e VER E ATIRAR (parado em 1 de 4 lugares). DIST 15, 25 ou 40 vale para os dois primeiros; VEL, só para PRIMEIRA BALA. Um bot por vez.
- **AMARELO 60, 45 ou 30 cm em botões:** a largura certa não saiu do teste, e escolher virou treino progressivo. Começa em 60.
- Lugares de bot: 15 m, 25 m (as duas pontas) e 40 m. `esconde.py`: 0% à vista no verde; todos à vista com o olho 12 cm fora da quina.
- **Visto no jogo com `teste-quina.pugc` (dois prints):** o usuário achou "muito bom" como os bots aparecem; bot morre e nasce outro em outro lugar; luzes #6 acendem. Não se sabe se o primeiro bot nasceu sozinho ou pelo botão.
- **Erro do teste:** luz 0 apagada com 10 a 60 acesas. Causa provável: o relógio de apagar, iniciado numa volta, disparou com o jogador já fora de novo. Não usar aquelas luzes como medida.
- O usuário confirmou que os bots funcionam no mapa completo ("sobre a pergunta dos bots, está funcionando", 2027-01-01).
- **PROVA: `quina-prova.pugc`, arquivo separado, na pasta do jogo; 1ª prova jogada em 2027-01-01, versão corrigida esperando novo teste.** `gerar_prova.py` acrescenta o botão PROVA sem mudar os três exercícios. 437 dispositivos.
  - 10 bots, um por vez, em 1 de 4 lugares; contagem de 5 s. Até 1 s +5, até 2 s +3, depois +1; cabeça +2; bala perdida −1; vermelho −3. Máximo 70.
  - O bot nasce escondido e aparece 1,3 s depois por teletransporte, pois recém-nascido é invencível por 1 s. O #46 só anda com bot à mostra. Um acerto mata (#31 em 1000%).
  - Bala perdida: #19 com a forma "Cube" (`Baltic_BarrierSand01`, 1,61 x 1,6 x 1,31 m, frente 92% sólida) esticada na ponta da parede, nas três paredes dos bots e no fundo. Bala no chão ou na parede lateral não conta. Bala depois do abate não conta (na 1ª versão contava e custou 25 pontos ao usuário).
  - Conferido só fora do jogo: `valida.py` sem erros; `simula.py prova [semente]` em 7 sementes, com placar e tempo batendo com conta à parte.
  - **Confirmado em vídeo:** #31 em 1000% mata com um acerto; #46 pausa, retoma e fica na tela (o nome do dispositivo aparece ao jogador); #19 esticado conta cada bala; vários #1 somam no mesmo placar, que aceita negativo; #10 mostra a contagem. A conta feita bala por bala fechou igual ao placar.
  - **Falha vista e corrigida:** #13 apontado para a equipe de um bot já morto trouxe o morto de volta, em pé e sem roupa, e ele valeu um abate. Agora cada #13 só liga com o bot dele vivo. Confirmado no vídeo da prova 2: sem fantasma, e bala depois do abate não desconta. O bônus de cabeça ainda não apareceu em nenhum vídeo.
  - Cada bot da prova nasce até 90 vezes por partida.
  - Falha achada pelo simulador em `quina.pugc`: LIMPAR não tira bot nascido há menos de 1 s. Corrigida só na prova (`LIMPA_DE_NOVO`); levar para `gerar_quina.py` quando mexer nele.
- A responder: inclinar com E, sem andar, dá dano com amarelo em 30? Dá para sair sem dano com 30?

Regra: uma estação só entra na seguinte etapa depois de aprovada no jogo. A velocidade dos bots (1 a 7) é o degrau da etapa 5.

## Ideias guardadas

- Rotina diária de 15 a 20 minutos passando pelas estações.
- Repetir a mesma quina muda pouco o treino: variar altura e lado a cada tentativa.

## Ideia guardada: Peek Avançado (2027-01-01)

Segundo mapa, separado do `mapa-peek`, com orçamento próprio de dispositivos. **Só existem as imagens; o usuário pediu para guardar a ideia, sem montar.**
Imagens e cenário em `mapa-peek-avancado/` (`prototipo.py` aproveita as funções de `mapa-peek/gerar_peek.py` e gera os JSON das vistas).

1. Quina fina: amarelo de 30 cm, dos dois lados, bots a 12 e 16 m.
2. Primeira bala: cobertura de 1,5 m, só a cabeça aparece, a 10, 17 e 26 m.
3. Fatiar a sala: 5 passos, 5 esconderijos, um bot sorteado; cada passo abre um esconderijo (conferido em planta).
4. Surpresa: parede alta e muro baixo, tempo e lugar sorteados, 6 saídas de 14 a 38 m.
5. Prova: 60 s, bots sorteados de 12 a 34 m, pontos no HUD.

Nunca testado no jogo: dano só na cabeça (#31 com o corpo em 0), tempo sorteado (#22) e pontos (#1). Ao retomar, montar antes um
arquivo de teste com os postos 2 e 4.
