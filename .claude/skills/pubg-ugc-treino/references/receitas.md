# Receitas de treino

Campos e ligações existem no catálogo do jogo. O comportamento em partida ainda **não foi testado**, salvo o que estiver em "Confirmado no jogo".

## Base de todo treino

Configurações: Usar Ressurgimento = Sim, Tempo para Gerar Novamente = 1, Usar Nocaute = Não, Caixas de Jogador Morto = Não, Pontuação Alvo = 9999, Limite de Tempo = 3600 (máximo), Contagem de Rodadas = 1, Contagem de Equipes ≥ 2. Jogador na equipe 1, bots na 2.

A rodada acaba em 60 minutos ou ao atingir a pontuação alvo.

## 1. Arma ao nascer, munição infinita

- Surgimento de Jogador (#2): Alvo = Equipe 1.
- Fornecimento de Itens (#12): Destinatário = Activating Player, Ação de Inventário = Reset All, arma e acessórios, Usar Munição Infinita = Sim. Para treinar também a recarga, deixe Não e use Recarregar sem Munição = Sim.

| Origem | Gatilho | Destino | Ação |
|---|---|---|---|
| #2 | On Player Spawn | #12 | Provide Item |

## 2. Trocar de arma por botão

Um Interação (#18) e um Fornecimento (#12) por arma. Interação: Duração = 0, Objeto = Controller.

| Origem | Gatilho | Destino | Ação |
|---|---|---|---|
| #18 | On Finish Interact | #12 da arma | Provide Item |

Com muitas armas, avalie o Mercado (#41, até 24 itens) ou Geração de Item (#11) em bancada.

**Bancada de acessórios:** um Geração de Item (#11) por acessório, com Gerar Novamente = 1. Acessórios do trilho inferior no catálogo: Foregrip (vertical), HalfGrip, LightweightForeGrip, ThumbGrip, TiltedGrip e LaserPointer. O angular não consta.

## 3. Alvo fixo com contagem

- Acionamento de Dano (#19): Objeto = RangeTarget1 a 7, Contagem de Acertos = 1.
- Pontuação (#1): Pontuação = 1, Alvo = Activating Team.

| Origem | Gatilho | Destino | Ação |
|---|---|---|---|
| #19 | On Hit Count Reached | #1 | Change Score |
| #19 | On Hit Count Reached | #19 (ele mesmo) | Reset Hit Count |

Se a autoligação não for aceita, use On Damaged → Change Score. Botão de zerar: #18 On Finish Interact → #1 Reset Score.

## 4. Bot parado que renasce

- Geração de Jogador de IA (#34): Comportamento = None, Gerar na Localização = Sim, Equipe = 2, Pose = Stand/Crouch/Prone.
- Evento de Rodada (#9): Round Start After Spawn.
- Evento de Jogador (#3): Equipe 1, Aciona ao Eliminar um Inimigo = Sim.
- Indicador de Tempo (#10): Intervalo = 1, Repetições = 1.

| Origem | Gatilho | Destino | Ação |
|---|---|---|---|
| #9 | On Condition Met | #34 | Spawn AI Player |
| #3 | On Condition Met | #10 | Start Timer |
| #10 | On Time Reached | #34 | Spawn AI Player |

A confirmar: se Máximo de Gerações (1–90) conta bots vivos ou o total criado. Teste com 1; se o bot não voltar, aumente. Com vários bots, o evento de eliminação não diz qual morreu, e a ação pode gerar em todos.

**Colete e capacete no bot** (dificuldade): #34 On AI Player Spawned → #12 Provide Item, Destinatário = Activating Player.

## 5. Bot em movimento

Navegação IA (#39): pontos A e B. A lista de próximos de A contém B, e a de B contém A, ambos com Equipe Autorizada = 2 e Valor Aleatório = 100. No #34: Comportamento = Follow Navigation, Primeiro Dispositivo = A.

- Strafe: A e B a 4–6 m, perpendiculares à linha de tiro.
- Imprevisível: 4 pontos ou mais, com pesos diferentes (até 20 próximos por ponto; peso 0 nunca é escolhido).

## 6. Alvo aleatório (reação)

Acionamento Aleatório (#22, Random Trigger): Target Count = 1, com On Trigger ligado à ação Spawn AI Player de cada #34. Quem inicia: #10 On Time Reached → #22 Trigger. No Indicador, use várias Repetições (0–999).

O Chance Trigger (#21) tem nome igual em PT-BR. Confira o inglês ou o ícone.

## 7. Desafio com cronômetro

| Origem | Gatilho | Destino | Ação |
|---|---|---|---|
| Botão #18 | On Finish Interact | #1 | Reset Score |
| Botão #18 | On Finish Interact | #46 | Start Stopwatch |
| #1 (Pontuação Alvo = N) | On Condition Met | #46 | Record Stopwatch |
| #1 (Pontuação Alvo = N) | On Condition Met | #46 | End Stopwatch |

A Pontuação Alvo daqui é a do dispositivo #1. A da partida continua em 9999.

## 8. Granadas

- #2 → #12 com granadas em Outros Itens. Ao entrar numa Área de Acionamento (#6), On Enter → #12 para repor, com Ação de Inventário = Preserve All.
- Alvo: #19 com Dano Radial = Sim, Dano Pontual = Não.
- Dano próprio: Status do Jogador (#20), Modo Ilimitado = Sim, Alvo = Activating Player; #2 On Player Spawn → #20 Apply All.

## 9. Salas e teletransporte

Um lobby com botões: #18 On Finish Interact → Teletransporte (#13) Teleport, Alvo = Activating Player. O #13 não tem campo de destino: posicione-o no ponto de chegada, um por sala (a confirmar no jogo). Em cada sala, um botão de volta.

## 10. Arena 1v1

Dois #2, um por equipe, com Alcance de Detecção do Inimigo para evitar nascer perto do rival; dois #12 iguais; #3 Enemy Kill → #1. Bloqueio de Área (#5) nas bordas. Aqui a Pontuação Alvo da partida é o placar real.

## Medidas sugeridas

Escolhas de projeto, não dados do jogo.

| Treino | Distâncias |
|---|---|
| Curta, hipfire | 5, 10, 15, 25 m |
| Recuo automático | 30, 50, 75, 100 m |
| DMR | 100, 150, 200 m |
| Sniper | 100, 200, 300, 400 m |

- Raia com 4 m ou mais de largura; placa visual a cada distância.
- Parede atrás dos alvos, para ler o espalhamento dos tiros.
- Espaço livre ao redor do spawn e nada acima dele.

## Diagnóstico

| Sintoma | Verificar |
|---|---|
| Nada acontece | A origem está ativa? A ligação foi salva? O destino está desativado? |
| Dispara no aquecimento | *On Player Spawn* dispara no aquecimento; use Evento de Rodada |
| Todos recebem a arma | Destinatário precisa ser Activating Player |
| Arma some ao pegar item | Ação de Inventário deve ser Preserve All |
| Bot não aparece | Falta quem dispare Spawn AI Player; equipe do bot; objeto no local |
| Bot não anda | Follow Navigation, equipe autorizada, peso acima de 0, caminho livre |
| Eliminação não pontua | Bot e jogador na mesma equipe? |
| Partida acaba cedo | Pontuação Alvo ou Limite de Tempo da partida |

Método: isole um par origem → destino e reconstrua a cadeia uma ligação por vez.

## Confirmado no jogo

Formato: `AAAA-MM-DD — o que foi testado — resultado`. Cliente 2612.1.2.7.

- 2026-12-30 — `.pugc` gerado por script, buildVersion 2612.1.1 — carrega e entra em UGC Play.
- 2026-12-30 — receita 1 com `bInfiniteAmmo` — nasce com a Beryl, 40 balas e ∞.
- 2026-12-30 — bloco 13001 como piso e parede, em pé e com escala 0,1 a 1 — aparece nas posições calculadas.
- 2026-12-30 — RangeTarget1 — é uma barraca de tiro com bancada e telhado; a frente aponta para +Y do modelo.
- 2026-12-30 — luz — face voltada para −Y (norte) recebe sol; voltada para −X fica escura. Atire para +Y.
- 2026-12-30 — bot com Máximo de Gerações = 1 — ausente no print; causa ainda não confirmada (Fill Test Players estava ligado).
- 2026-12-30 — `armazem.pugc` v1 — carrega; cenário, árvores e kit por #2 → #12 funcionam. Mesas vazias: #11 só com fase DeviceCreation e `firstSpawnTime` 0, sem ligação, não mostrou nenhum item.
- 2026-12-30 — tamanho do TDM — 45 a 51 m da base ao centro ficou apertado para o usuário; a v2 usa 65 a 71 m.
- 2026-12-30 — `armazem-v2.pugc` — o usuário pegou uma AUG na base, então os itens das mesas aparecem com `ActionSpawnItem`, `firstSpawnTime` 1 e fase RoundStart_AfterSpawn. 65 a 71 m até o centro ficou longe demais para 4x4.
- #11 só entrega arma sem acessório. Arma montada: #18 → #12 com `PreserveInventory`. Compatibilidade por arma em `MONTAGEM`, no gerador do Armazém.
- A confirmar — `armazem-v4-*rodadas.pugc`: botão que entrega arma montada; troca de lado por rodada (#9 SpecificRound ativa e desativa os #2); mesas na segunda rodada; caixa de loot; mudar a quantidade de rodadas pelo jogo (o usuário relatou que não funciona).
- 2026-12-30 — v4 no jogo — botões (#18 Controller) e armas aparecem nas mesas; com `bInfiniteAmmo` o pente nunca baixa de 40. Para gastar e recarregar sem bala no inventário: `bInfiniteAmmo` falso e `bReloadWithoutAnyAmmo` verdadeiro (na v6, a confirmar).
- 2026-12-30 — textura piscando — tábuas do pé das mesas estavam duplicadas no mesmo plano. Antes de entregar, procure faces retas de peças diferentes a menos de 3 cm no mesmo plano.
- 2026-12-30 — `templo-v1` no jogo — cores das peças do templo, tijolo e árvores aparecem bem; dá para subir na ponte. Ponte com piso a 2,9 m foi considerada injusta porque deixava o lado adversário inteiro sem cobertura; ponte em si não é problema.
- 2026-12-30 — `templo-v2` no jogo — muradas de 2,5 m foram consideradas altas demais: o usuário quer atirar por cima delas em pé. Usar 1,2 m.
- 2026-12-30 — `templo-v3`, hoje `templo-*rodadas.pugc` — aprovado pelo usuário e tornado oficial. Medidas, regras e pendências em [mapa-tdm.md](mapa-tdm.md).
- 2026-12-30 — `vila-*rodadas.pugc` — aprovado pelo usuário, com passarela a 2,6 m e pilhas de caixas de 2,5 m como cobertura embaixo.
- 2026-12-30 — `porto-*rodadas.pugc` no jogo — testado e aprovado pelo usuário ("ta otimo"), na primeira versão. Não detalhou escadas, desempenho nem munição.
