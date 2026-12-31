# Dispositivos do editor UGC (45)

Gerado do catálogo de PlzDntKilMeh/pugc-editor (dados extraídos do cliente do jogo, maio/2026). Nome em PT-BR do jogo, inglês entre parênteses. Se a tela do jogo divergir, vale a tela.

Comum a quase todos, omitido abaixo: campo **Fase de Ativação**, gatilhos *On Activate/Deactivate Device* e ações *Activate/Deactivate Device*.

## Índice

- #1 Dispositivo de Gerenciamento de Pontuação (Score Manager Device)
- #2 Dispositivo de Surgimento de Jogador (Player Spawn Device)
- #3 Dispositivo de Evento de Jogador (Player Event Device)
- #4 Dispositivo de Movimento (Mover Device)
- #5 Dispositivo de Bloqueio de Área (Area Blocking Device)
- #6 Dispositivo de Área de Acionamento (Trigger Area Device)
- #7 Dispositivo de Entrega Aérea (Air Drop Device)
- #8 Dispositivo de Tag do Jogador (Player Tag Device)
- #9 Dispositivo de Evento de Rodada (Round Event Device)
- #10 Dispositivo de Indicador de Tempo (Timer Device)
- #11 Dispositivo de Geração de Item (Item Spawn Device)
- #12 Dispositivo de Fornecimento de Itens (Item Provide Device)
- #13 Dispositivo de Teletransporte (Teleport Device)
- #15 Dispositivo da Zona Azul (Blue Zone Device)
- #17 Dispositivo de Dano ao Jogador (Player Damage Device)
- #18 Dispositivo de Interação (Interaction Device)
- #19 Dispositivo de Acionamento de Dano (Damage Trigger Device)
- #20 Dispositivo de Status do Jogador (Player Status Device)
- #21 Dispositivo de Acionamento Aleatório (Chance Trigger Device)
- #22 Dispositivo de Acionamento Aleatório (Random Trigger Device)
- #23 Dispositivo da Área de Conquista (Conquest Area Device)
- #25 Dispositivo de Geração de Veículo (Vehicle Spawn Device)
- #26 Dispositivo da Zona Especial (Special Zone Device)
- #28 Dispositivo de Ícone do Jogador (Player Icon Device)
- #29 Dispositivo de Supersalto (Super Jump Device)
- #30 Dispositivo do Avião (Airplane Device)
- #31 Dispositivo de Dano das Armas (Weapon Damage Device)
- #32 Dispositivo de Música de Fundo (BGM Device)
- #33 Dispositivo de Luz (Light Device)
- #34 Dispositivo de Geração de Jogador de IA (AI Player Spawn Device)
- #35 Dispositivo de Torre de Chip Azul (Blue Chip Tower Device)
- #36 Dispositivo de Fumaça (Smoke Device)
- #37 Dispositivo de Máquina de Venda Automática (Vending Machine Device)
- #38 HUD Control Device
- #39 Dispositivo de Navegação IA (AI Navigation Device)
- #40 Dispositivo de Restrição de Ação (Action Restriction Device)
- #41 Dispositivo de Mercado (Market Device)
- #42 Dispositivo de Configurações de Gerador da Zona Azul (Blue Zone Generator Settings Device)
- #46 Dispositivo Cronômetro (Stopwatch Device)
- #47 Dispositivo de Ponto de Controle (Checkpoint Device)
- #48 Dispositivo Gerenciador de Pontos de Controle (Checkpoint Manager Device)
- #49 Dispositivo de Painel (Billboard Device)
- #50 Dispositivo de Variável (Variable Device)
- #51 Dispositivo de Condição (Condition Device)
- #52 Dispositivo de Operação de Variável (Variable Operation Device)

## #1 Dispositivo de Gerenciamento de Pontuação (Score Manager Device)



| Campo | Valores | Descrição |
|---|---|---|
| ID do Membro da Equipe (Team Member ID) | 1–100 | Specify the ID of the team member to target. |
| Tag do Jogador (Player Tag) | String | Specify the tag of the players to target. |
| Alvo (Target) | Activating Team / All Players / Selected Team / Tagged Players | Set the target to which the effect is applied. Activating Team: Applies only to the team that activated the device. All Players: Applies to all players. Selected Team: Applies only to the selected team. Tagged Players: Applies… |
| ID da Equipe (Team ID) | 1–100 | Specify the ID of the team to target. |
| Ativar Limite de Ativação (Enable Activation Limit) | Sim/Não | Enable a limit on how many times the device can be activated. |
| Contagem Máxima de Ativações (Max Activation Count) | 1–2147483647 | Set the maximum number of times the device can be activated. |
| Pontuação Máxima (Max Score) | 0–9999 | Set a maximum score limit above which no points can be added. |
| Pontuação Mínima (Min Score) | -9999–0 | Set a minimum score limit below which no points can be subtracted. |
| Pontuação (Score) | -9999–9999 | Set the score to be added or subtracted. |
| Pontuação Alvo (Target Score) | -9999–9999 | Set the specific score that triggers an event. |

**Gatilhos (saída)**

- Quando a Condição for Atendida (On Condition Met): A selected device is activated, deactivated, or executed when the target score is achieved.
- Ao Mudar Pontuação (On Score Change): A selected device is activated, deactivated, or executed when the current score changes.
- Ao Diminuir Pontuação (On Score Decrease): A selected device is activated, deactivated, or executed when the current score decreases.
- Ao Aumentar Pontuação (On Score Increase): A selected device is activated, deactivated, or executed when the current score increases.

**Ações (entrada)**

- Alterar Pontuação (Change Score): Adds or subtracts score when receiving an event signal from another device.
- Redefinir Pontuação (Reset Score): Resets the score to 0 when receiving an event signal from another device.

## #2 Dispositivo de Surgimento de Jogador (Player Spawn Device)

Spawn and respawn players.

| Campo | Valores | Descrição |
|---|---|---|
| ID do Membro da Equipe (Team Member ID) | 1–100 | Specify the ID of the team member to target. |
| Tag do Jogador (Player Tag) | String | Specify the tag of the players to target. |
| Alvo (Target) | All Players / Selected Team / Selected Player / Tagged Players | Set the target to which the effect is applied. All Players: Applies to all players. Selected Team: Applies only to the selected team. Selected Player: Applies only to the selected player. Tagged Players: Applies only to players… |
| ID da Equipe (Team ID) | 1–100 | Specify the ID of the team to target. |
| Local-padrão de Surgimento (Default Spawn Location) | Sim/Não | Determine whether this location is a default spawn location. |
| Alcance de Detecção do Inimigo (centímetros) (Enemy Detection Range (cm)) | 0–500000 | Prevent spawning if an enemy is within the specified range of the device. |

**Gatilhos (saída)**

- No Surgimento do Jogador (On Player Spawn): A selected device is activated, deactivated, or executed when a player spawns.

## #3 Dispositivo de Evento de Jogador (Player Event Device)

Set conditions related to players and teams.

| Campo | Valores | Descrição |
|---|---|---|
| ID do Membro da Equipe (Team Member ID) | 1–100 | Specify the ID of the team member to target. |
| Tag do Jogador (Player Tag) | String | Specify the tag of the players to target. |
| Alvo (Target) | All Players / Selected Team / Selected Player / Tagged Players | Set the target to which the effect is applied. All Players: Applies to all players. Selected Team: Applies only to the selected team. Selected Player: Applies only to the selected player. Tagged Players: Applies only to players… |
| ID da Equipe (Team ID) | 1–100 | Specify the ID of the team to target. |
| Aciona por Nocaute por Inimigo (Trigger on DBNO by Enemy) | Sim/Não | Trigger an event when the player or a teammate enters the DBNO state caused by an enemy. |
| Aciona por Morte por Inimigo (Trigger on Death by Enemy) | Sim/Não | Trigger an event when the player or a teammate is killed by an enemy. |
| Aciona por Morte por Inimigo com Ícone de Jogador (Trigger on Death by Player Icon Enemy) | Sim/Não | Trigger an event when the player or a teammate is killed by an enemy with a player icon. |
| Aciona por Morte com Tiro na cabeça (Trigger on Headshot Death) | Sim/Não | Trigger an event when the player or a teammate is killed by headshot. |
| Aciona na Última Morte (Trigger on Final Death) | Sim/Não | Trigger an event when the player or a teammate is killed by the last enemy. |
| Aciona ao Nocautear Inimigo (Trigger on Enemy DBNO) | Sim/Não | Trigger an event when the player or a teammate causes an enemy to become DBNO. |
| Aciona ao Eliminar Inimigo com Ícone de Jogador (Trigger on Player Icon Enemy Kill) | Sim/Não | Trigger an event when the player or a teammate kills an enemy with a player icon. |
| Aciona ao Eliminar um Inimigo (Trigger on Enemy Kill) | Sim/Não | Trigger an event when the player or teammate kills an enemy. |
| Aciona ao Eliminar com Tiro na Cabeça (Trigger on Headshot Kill) | Sim/Não | Trigger an event when the player or a teammate kills an enemy with a headshot. |
| Aciona ao Eliminar o Último Inimigo (Trigger on Final Enemy Kill) | Sim/Não | Trigger an event when the player or a teammate kills the last enemy. |
| Aciona com o Último Sobrevivente (Trigger on Last Survival) | Sim/Não | Trigger an event when the player or a teammate is the last surviving player. |
| Aciona no Surgimento (Trigger on Spawn) | Sim/Não | Trigger an event when the player spawns. |
| Aciona ao Ganhar Pontos (Trigger on Score Gain) | Sim/Não | Trigger an event when the player or team gains points. |
| Definir Ganho de Pontos (Set Score Gain) | -9999–9999 | Trigger a score gain event when a specified number of points is gained. |
| Aciona ao Perder Pontos (Trigger on Score Loss) | Sim/Não | Trigger an event when the player or team loses points in the score. |
| Definir Perda de Pontos (Set Score Loss) | -9999–9999 | Trigger a score loss event when a specified number of points is lost. |
| Ao Usar o Item (On Item Use) | Sim/Não | Triggered when a selected item is used by a player or a teammate. |
| Lista de Itens (Item List) | até 20 | Set the list of items available for use. |
| `usingItemEventConfig.eventItemList[]` | Item |  |

**Gatilhos (saída)**

- Quando a Condição for Atendida (On Condition Met): A selected device is activated, deactivated, or executed when the condition is met.

## #4 Dispositivo de Movimento (Mover Device)

Move objects to a target location.

| Campo | Valores | Descrição |
|---|---|---|
| Retornar à Posição Inicial Quando Parado (Return to Start Position When Stopped) | Sim/Não | Move the object back to its original position when stopped. |
| Direção do Movimento (Movement Direction) | Vector | Set the direction in which the object moves. |
| Distância do Movimento (centímetros) (Movement Distance (cm)) | 0–10000 | Set how far the object moves, in centimeters. |
| Duração do Movimento (segundos) (Movement Duration (s)) | 0–5400 | Set how long the movement takes, in seconds. |

**Gatilhos (saída)**

- Ao Iniciar o Movimento (On Movement Start): Triggered when the movement is started.
- Ao Parar o Movimento (On Movement Stop): Triggered when the movement is stopped.

**Ações (entrada)**

- Iniciar Movimento (Start Movement): Starts the movement of the object.
- Parar Movimento (Stop Movement): Stops the movement of the object.

## #5 Dispositivo de Bloqueio de Área (Area Blocking Device)

Block areas to restrict player movement.

| Campo | Valores | Descrição |
|---|---|---|
| Área de Bloqueio (Block Area) | Sim/Não | Determine whether player movement is blocked in the area. |
| Bloquear Armas Arremessáveis (Block Throwables) | Sim/Não | Determine whether throwable weapons can penetrate the blocked area. |
| Bloquear Armas (Block Weapons) | Sim/Não | Determine whether weapons (excluding throwables) can penetrate the blocked area. |
| Efeito Azul (Blue Effect) | Sim/Não | Determine whether a blue visual effect is shown in the blocked area. |
| Tamanho da Área de Bloqueio (Block Area Size) | Vector | Set the X, Y, and Z dimensions of the blocked area. |
| `cubeExtent` | 0–100000 |  |
| `sphereRadius` | 0–100000 |  |
| Forma da Área de Bloqueio (Block Area Shape) | Box | Set the shape of the blocked area. |

**Ações (entrada)**

- Ativar Bloqueio (Activate Blocking): Enables the area blocking function.
- Ativar Efeito Azul (Activate Blue Effect): Enables the blue visual effect.
- Ativar Bloqueio de Armas Arremessáveis (Activate Throwable Blocking): Enables the blocking of throwable weapons.
- Ativar Bloqueio de Armas (Activate Weapon Blocking): Enables the blocking of weapons.
- Desativar Bloqueio (Deactivate Blocking): Disables the area blocking function.
- Desativar Efeito Azul (Deactivate Blue Effect): Disables the blue visual effect.
- Desativar Bloqueio de Armas Arremessáveis (Deactivate Throwable Blocking): Disables the blocking of throwable weapons.
- Desativar Bloqueio de Armas (Deactivate Weapon Blocking): Disables the blocking of weapons.

## #6 Dispositivo de Área de Acionamento (Trigger Area Device)

Triggers when conditions are met within a designated area.

| Campo | Valores | Descrição |
|---|---|---|
| ID do Membro da Equipe (Team Member ID) | 1–100 | Specify the ID of the team member to target. |
| Tag do Jogador (Player Tag) | String | Specify the tag of the players to target. |
| Alvo (Target) | All Players / Selected Team / Selected Player / Tagged Players | Set the target to which the effect is applied. All Players: Applies to all players. Selected Team: Applies only to the selected team. Selected Player: Applies only to the selected player. Tagged Players: Applies only to players… |
| ID da Equipe (Team ID) | 1–100 | Specify the ID of the team to target. |
| Tamanho da Área (Area Size) | Vector | Set size of a box-shaped area. |
| Intervalo de Verificação (segundos) (Check Interval (s)) | 0.10000000149011612–3600 | Set how often conditions are checked, in seconds. |
| `cubeExtent` | 0–100000 |  |
| Raio da Esfera (centímetros) (Sphere Radius (cm)) | 0–100000 | Set the radius of a sphere-shaped area, in centimeters. |
| Tipo de Acionamento (Trigger Type) | On Enter / On Exit / Both | Set the trigger condition. On Enter: Triggers an event when entering the trigger area. On Exit: Triggers an event when exiting the trigger area. Both: Triggers an event when entering or exiting the trigger area. |
| Cor da Área (Area Color) | Black / Blue / Cyan / Emerald / Green / Magenta / None / Orange / Purple / Red / Silver / Turquoise / White / Yellow | Set the color of the trigger area. |
| Formato da Área (Area Shape) | Box / Sphere | Set the shape of the trigger area. |

**Gatilhos (saída)**

- Ao Entrar (On Enter): Triggered when a target enters the trigger area.
- Ao Sair (On Exit): Triggered when a target exits the trigger area.

**Ações (entrada)**

- Iniciar Movimento (Start Movement): Starts the movement of the trigger area.
- Parar Movimento (Stop Movement): Stops the movement of the trigger area.

## #7 Dispositivo de Entrega Aérea (Air Drop Device)

Spawn air drop items at a specified location.

| Campo | Valores | Descrição |
|---|---|---|
| Tipo de Local de Envio (Drop Location Type) | Center / Device | Set the type of the drop location. |
| Tempo de Voo até o Local de Envio (Flight Time to Drop Location) | 1–3600 | Set the flight time until the item reaches the drop location. |
| Itens (Items) | até 20 | Set the list of items to be dropped. |
| `items[]` | Item |  |
| Intervalo Aleatório de Deslocamento no Eixo X (Random X Offset Range) | 0–100000 | Set the X-axis offset range for the drop location. |
| Intervalo Aleatório de Deslocamento no Eixo Y (Random Y Offset Range) | 0–100000 | Set the Y-axis offset range for the drop location. |

**Gatilhos (saída)**

- Na Entrega Aérea (On Air Drop): Triggered when the air drop is executed.

**Ações (entrada)**

- Entrega Aérea (Air Drop): Spawns air drop items at a specified location.

## #8 Dispositivo de Tag do Jogador (Player Tag Device)

Apply and remove player tags.

| Campo | Valores | Descrição |
|---|---|---|
| Tag | String | Set the tag to apply to the player. |
| ID do Membro da Equipe (Team Member ID) | 1–100 | Specify the ID of the team member to target. |
| Tag do Jogador (Player Tag) | String | Specify the tag of the players to target. |
| Alvo (Target) | Activating Team / Activating Player / All Players / Selected Team / Selected Player / Tagged Players | Set the target to which the effect is applied. Activating Team: Applies only to the team that activated the device. Activating Player: Applies only to the player who activated the device. All Players: Applies to all players.… |
| ID da Equipe (Team ID) | 1–100 | Specify the ID of the team to target. |

**Ações (entrada)**

- Adicionar Tag (Add Tag): Applies a tag to the player.
- Limpar Todas as Tags (Clear All Tags): Clears all tags from the player.
- Remover Tag (Remove Tag): Removes the specified tag from the player.

## #9 Dispositivo de Evento de Rodada (Round Event Device)

Set conditions for round-based events.

| Campo | Valores | Descrição |
|---|---|---|
| Escopo da Aplicação (Application Scope) | All Rounds / Specific Round | Specify the scope to which the event applies. All Rounds: Applies the event to all rounds. Specific Round: Applies the event only to a specific round. |
| Rodada (Round) | 1–100 | Specify the exact round number to which the event applies. |
| Atraso (segundos) (Delay (s)) | 1–3600 | Set a delay (in seconds) for the start of the event after the round starts. |
| Enviar Evento da Rodada (Send Round Event) — `sendRoundEvent.roundEventCondition` | Standby Before Spawn / Standby After Spawn / Round Start Before Spawn / Round Start After Spawn / Round Start After Delay / Round End / Round Timeout | Determine whether this device sends out a round event. Standby Before Spawn: Activates during the standby phase before players spawn. Standby After Spawn: Activates during the standby phase after players spawn. Round Start Before… |

**Gatilhos (saída)**

- Quando a Condição for Atendida (On Condition Met): A selected device is activated, deactivated, or executed when the condition is met.

## #10 Dispositivo de Indicador de Tempo (Timer Device)

Set an in-game timer.

| Campo | Valores | Descrição |
|---|---|---|
| Som de Término do Temporizador (Timer End Sound) | Sim/Não | Determine whether a sound effect is played when the timer ends. |
| Mostrar Widget (Show Widget) | Sim/Não | Determine whether the timer widget is displayed on-screen. |
| Número de Avisos de Término Iminente (Near-End Warning Count) | 0–999 | Set how many times the sound effect is played when the timer is about to end. |
| Intervalo (segundos) (Interval (s)) | 1–5400 | Set the interval in seconds for each timer cycle. |
| Contagem de Repetições (Repeat Count) | 0–999 | Set how many times the timer cycle repeats. |
| Formato de Hora (Time Format) | Seconds (SS) / Minutes, Seconds (MM:SS) / Minutes, Seconds, Milliseconds (MM:SS:MS) | Set the format used to display time in the timer widget. |
| Posição do Widget (Widget Position) | Left / Center | Select where the timer widget is displayed on the screen. |

**Gatilhos (saída)**

- Ao Atingir o Tempo (On Time Reached): Triggered when the timer cycle is completed.

**Ações (entrada)**

- Iniciar Indicador de Tempo (Start Timer): Starts the timer.
- Parar Temporizador (Stop Timer): Stops the timer.

## #11 Dispositivo de Geração de Item (Item Spawn Device)

Spawn items in a predetermined location.

| Campo | Valores | Descrição |
|---|---|---|
| Usar Munição Infinita (Use Infinite Ammo) | Sim/Não | Determine whether the spawned item has infinite ammo. |
| Usar Geração Duplicada (Use Duplicate Spawn) | Sim/Não | Determine whether items in the list can be spawned multiple times. |
| Usar Recarregar sem Munição (Use Reload Without Ammo) | Sim/Não | Allow reloading even when no ammo is available. |
| Usar Recarregar Automaticamente (Use Auto Reload) | Sim/Não | Allow automatically reloading when ammo is available. |
| Mostrar Dispositivo (Show Device) | Sim/Não | Determine whether to show the device object in play mode. |
| Tempo da Primeira Geração (segundos) (First Spawn Time (s)) | 0–3600 | Set the delay before the item is first spawned. |
| Lista de Itens (Item List) | Array | Set the list of items to be spawned. |
| `modItemList[]` | Item |  |
| Tempo para Gerar Novamente (segundos) (Respawn Time (s)) | 0–3600 | Set the time before the item respawns. |
| Tipo de Geração (Spawn Type) | Sequential / Random / No Repeats Random | Define the method by which the items are spawned. Sequential: Spawns items in order, one by one. Random: Spawns items randomly with possible repetition. No Repeats Random: Spawns items randomly without repetition. |

**Gatilhos (saída)**

- Ao Gerar Item (On Item Spawn): Triggered when an item is spawned.

**Ações (entrada)**

- Gerar Item (Spawn Item): Spawns the selected item.

## #12 Dispositivo de Fornecimento de Itens (Item Provide Device)

Directly give items to players.

| Campo | Valores | Descrição |
|---|---|---|
| Ação de Mochila Cheia (Full Backpack Action) | Drop Item / Do Not Provide | Specify item behavior when the player's backpack is full. Drop Item: Drops the item on the ground instead of providing it. Do Not Provide: Does not provide or drop the item. |
| Ação de Inventário (Inventory Action) | Reset All / Reset Inventory / Preserve All | Specify inventory behavior when providing items. Reset All: Resets all items, including equipped and inventory items. Reset Inventory: Resets only inventory items, keeping equipped items. Preserve All: Keeps both equipped and… |
| Mochila (Backpack) | Item | Set the backpack. |
| Capacete (Helmet) | Item | Set the helmet. |
| Arma Branca (Melee Weapon) | Item | Set the melee weapon. |
| Acessórios (Attachments) — `itemInfo.pistolWeaponId.attachmentIDs` | Array | Set the attachments. |
| `itemInfo.pistolWeaponId.attachmentIDs[]` | Item |  |
| Usar Munição Infinita (Use Infinite Ammo) — `itemInfo.pistolWeaponId.bInfiniteAmmo` | Sim/Não | Determine whether the provided item has infinite ammo. |
| Usar Recarregar sem Munição (Use Reload Without Ammo) — `itemInfo.pistolWeaponId.bReloadWithoutAnyAmmo` | Sim/Não | Allow reloading even when no ammo is available. |
| Usar Recarregar Automaticamente (Use Auto Reload) — `itemInfo.pistolWeaponId.bReloadedWhenProvide` | Sim/Não | Allow automatically reloading when ammo is available. |
| Arma Curta (Handgun) | Item | Set the handgun. |
| Acessórios (Attachments) — `itemInfo.primaryWeapon1.attachmentIDs` | Array | Set the attachments. |
| `itemInfo.primaryWeapon1.attachmentIDs[]` | Item |  |
| Usar Munição Infinita (Use Infinite Ammo) — `itemInfo.primaryWeapon1.bInfiniteAmmo` | Sim/Não | Determine whether the provided item has infinite ammo. |
| Usar Recarregar sem Munição (Use Reload Without Ammo) — `itemInfo.primaryWeapon1.bReloadWithoutAnyAmmo` | Sim/Não | Allow reloading even when no ammo is available. |
| Usar Recarregar Automaticamente (Use Auto Reload) — `itemInfo.primaryWeapon1.bReloadedWhenProvide` | Sim/Não | Allow automatically reloading when ammo is available. |
| Arma Primária 1 (Primary Weapon 1) | Item | Set the primary weapon in slot 1. |
| Acessórios (Attachments) — `itemInfo.primaryWeapon2.attachmentIDs` | Array | Set the attachments. |
| `itemInfo.primaryWeapon2.attachmentIDs[]` | Item |  |
| Usar Munição Infinita (Use Infinite Ammo) — `itemInfo.primaryWeapon2.bInfiniteAmmo` | Sim/Não | Determine whether the provided item has infinite ammo. |
| Usar Recarregar sem Munição (Use Reload Without Ammo) — `itemInfo.primaryWeapon2.bReloadWithoutAnyAmmo` | Sim/Não | Allow reloading even when no ammo is available. |
| Usar Recarregar Automaticamente (Use Auto Reload) — `itemInfo.primaryWeapon2.bReloadedWhenProvide` | Sim/Não | Allow automatically reloading when ammo is available. |
| Arma Principal 2 (Primary Weapon 2) | Item | Set the primary weapon in slot 2. |
| Outros Itens (Other Items) | Array | Set other (miscellaneous) items. |
| `itemInfo.stackableItems[]` | Item |  |
| Colete (Vest) | Item | Set the vest. |
| Localização (Location) | Player Location / Player Inventory | Set the location where items are provided. Player Location: Provides the item at the player's location. Player Inventory: Adds the item directly to the player's inventory. |
| ID do Membro da Equipe (Team Member ID) | 1–100 | Specify the ID of the team member to target. |
| Tag do Jogador (Player Tag) | String | Specify the tag of the players to target. |
| Destinatário (Recipient) | Activating Player / All Players / Selected Team / Selected Player / Tagged Players | Specify the recipient of the item. Activating Player: Applies only to the player who activated the device. All Players: Applies to all players. Selected Team: Applies only to the selected team. Selected Player: Applies only to… |
| ID da Equipe (Team ID) | 1–100 | Specify the ID of the team to target. |

**Gatilhos (saída)**

- Ao Fornecer (On Provide): Triggered when items are provided.

**Ações (entrada)**

- Fornecer Item (Provide Item): Provides items to the target player.

## #13 Dispositivo de Teletransporte (Teleport Device)

Teleport players to a specified location.

| Campo | Valores | Descrição |
|---|---|---|
| ID do Membro da Equipe (Team Member ID) | 1–100 | Specify the ID of the team member to target. |
| Tag do Jogador (Player Tag) | String | Specify the tag of the players to target. |
| Alvo (Target) | Activating Player / Selected Player / Tagged Players | Set the target to which the effect is applied. Activating Player: Applies only to the player who activated the device. Selected Player: Applies only to the selected player. Tagged Players: Applies only to players with a specified… |
| ID da Equipe (Team ID) | 1–100 | Specify the ID of the team to target. |
| Cor de Visualização (Visualization Color) | Black / Blue / Cyan / Emerald / Green / Magenta / None / Orange / Purple / Red / Silver / Turquoise / White / Yellow | Set the color used to visualize the teleporting location. |

**Gatilhos (saída)**

- Ao Teletransportar (On Teleport): Triggered when teleportation is executed.

**Ações (entrada)**

- Teletransportar (Teleport): Teleports the target to the specified location.

## #15 Dispositivo da Zona Azul (Blue Zone Device)

Create a damage zone that shrinks over time.

| Campo | Valores | Descrição |
|---|---|---|
| Configuração da Zona Azul (Blue Zone Options) | até 10 | Customize the Blue Zone parameters. |
| Dano por Segundo (Damage per Second) | 0–100 | Set the amount of damage taken per second in the Blue Zone. |
| Probabilidade na Terra (Land Probability) | 0–100 | Set the probability of the Blue Zone appearing over land. |
| Proporção do Encolhimento (Shrink Ratio) | 0–0.9900000095367432 | Set the ratio by which the Blue Zone shrinks. |
| Duração do Encolhimento (segundos) (Shrink Duration (s)) | 0–300 | Set the duration for the Blue Zone to shrink. |
| `blueZoneCustomOptions[].spreadBias` | 0–1 |  |
| Atraso do Início (segundos) (Start Delay (s)) | 0–300 | Set the delay before the Blue Zone starts. |
| Duração do Aviso (segundos) (Warning Duration (s)) | 0–300 | Set the duration of the warning before the Blue Zone shrinks. |
| Forma da Zona Azul (Blue Zone Shape) | Circle / Rectangle | Set the shape of the Blue Zone. |

**Gatilhos (saída)**

- Ao Pausar a Zona Azul (On Pause Blue Zone): Triggered when a Blue Zone is paused.
- Ao Retomar a Zona Azul (On Resume Blue Zone): Triggered when a paused Blue Zone resumes.
- Ao Iniciar a Zona Azul (On Start Blue Zone): Triggered when the Blue Zone starts.
- Ao Parar a Zona Azul (On Stop Blue Zone): Triggered when the Blue Zone is stopped.

**Ações (entrada)**

- Pausar Zona Azul (Pause Blue Zone): Pauses the Blue Zone.
- Retomar Zona Azul (Resume Blue Zone): Resumes the paused Blue Zone.
- Iniciar Zona Azul (Start Blue Zone): Starts the Blue Zone.
- Parar Zona Azul (Stop Blue Zone): Stops the Blue Zone.

## #17 Dispositivo de Dano ao Jogador (Player Damage Device)

Deal damage to players.

| Campo | Valores | Descrição |
|---|---|---|
| ID do Membro da Equipe (Team Member ID) | 1–100 | Specify the ID of the team member to target. |
| Tag do Jogador (Player Tag) | String | Specify the tag of the players to target. |
| Alvo (Target) | Activating Team / Activating Player / All Players / Selected Team / Selected Player / Tagged Players | Set the target to which the effect is applied. Activating Team: Applies only to the team that activated the device. Activating Player: Applies only to the player who activated the device. All Players: Applies to all players.… |
| ID da Equipe (Team ID) | 1–100 | Specify the ID of the team to target. |
| Quantidade de Dano (Damage Amount) | 1–1000000 | Set the amount of damage to apply. |

**Gatilhos (saída)**

- Ao Causar Dano ao Jogador (On Damage Player): Triggered when damage is applied to the player.

**Ações (entrada)**

- Causar Dano ao Jogador (Damage Player): Applies damage to the target.

## #18 Dispositivo de Interação (Interaction Device)



| Campo | Valores | Descrição |
|---|---|---|
| ID do Membro da Equipe (Team Member ID) | 1–100 | Specify the ID of the team member to target. |
| Tag do Jogador (Player Tag) | String | Specify the tag of the players to target. |
| Alvo (Target) | All Players / Selected Team / Selected Player / Tagged Players | Set the target to which the effect is applied. All Players: Applies to all players. Selected Team: Applies only to the selected team. Selected Player: Applies only to the selected player. Tagged Players: Applies only to players… |
| ID da Equipe (Team ID) | 1–100 | Specify the ID of the team to target. |
| Restringir Movimento (Restrict Movement) | Sim/Não | Determine whether movement is restricted during the interaction. |
| Duração da Interação (Interaction Duration) | 0–3600 | Set the duration required to complete the interaction. |
| Selecionar Objeto (Select Object) | Computer / Controller / Device / Generator / Pot | Select the object to interact with. |

**Gatilhos (saída)**

- Ao Cancelar a Interação (On Cancel Interact): Triggered when the interaction is canceled.
- Ao Terminar a Interação (On Finish Interact): Triggered when the interaction is completed.
- Ao Iniciar a Interação (On Start Interact): Triggered when the interaction starts.

## #19 Dispositivo de Acionamento de Dano (Damage Trigger Device)

Triggered when damage is taken.

| Campo | Valores | Descrição |
|---|---|---|
| ID do Membro da Equipe (Team Member ID) | 1–100 | Specify the ID of the team member to target. |
| Tag do Jogador (Player Tag) | String | Specify the tag of the players to target. |
| Alvo (Target) | Activating Team / Activating Player / All Players / Selected Team / Selected Player / Tagged Players | Set the target to which the effect is applied. Activating Team: Applies only to the team that activated the device. Activating Player: Applies only to the player who activated the device. All Players: Applies to all players.… |
| ID da Equipe (Team ID) | 1–100 | Specify the ID of the team to target. |
| Tipos de Dano Permitidos (Allowed Damage Types) | Array | Specify the list of allowed damage types. |
| Itens (Items) | Damage Bleed Out / Damage Blizzard / Damage Blue Zone / Damage Blue Zone GL / Damage Blue Zone Grenade / Damage Blue Zone Module / Damage Cable Car Hit / Damage Care Package Drop Hit / Damage CKO / Damage DBNO / Damage Drop Struct Hit / Damage Drown / Damage Explosion / Damage Explosion Black Zone … |  |
| Usar Dano Pontual (Use Point Damage) | Sim/Não | Determine whether point damage is allowed. |
| Usar Dano Radial (Use Radial Damage) | Sim/Não | Determine whether radial damage is allowed. |
| Quantidade de Dano (Damage Amount) | 0–1000000 | Set the amount of damage required to meet the condition. |
| Contagem de Acertos (Hit Count) | 0–1000000 | Set the number of hits required to meet the condition. |
| Selecionar Objeto (Select Object) | Cube / Cupboard / RangeTarget1 / RangeTarget2 / RangeTarget3 / RangeTarget4 / RangeTarget5 / RangeTarget6 / RangeTarget7 / RedBall / RedLight | Select the object to trigger. |

**Gatilhos (saída)**

- Ao Atingir a Quantidade de Dano (On Damage Amount Reached): Triggered when the specified amount of damage is reached.
- Ao Receber Dano (On Damaged): Triggered when damage occurs.
- Ao Atingir a Contagem de Acertos (On Hit Count Reached): Triggered when the specified number of hits is reached.

**Ações (entrada)**

- Redefinir Quantidade de Dano (Reset Damage Amount): Resets the accumulated damage amount.
- Redefinir Contagem de Acertos (Reset Hit Count): Resets the accumulated hit count.

## #20 Dispositivo de Status do Jogador (Player Status Device)

Set or change player statuses.

| Campo | Valores | Descrição |
|---|---|---|
| Usar Dano por Queda (Use Fall Damage) | Sim/Não | Determine whether the player takes fall damage. |
| Modo Ilimitado (God Mode) | Sim/Não | Enable or disable god mode for the player. |
| Mostrar Texto da Barra de Vida (Show Health Bar Text) | Sim/Não | Determine whether to show the health bar text. |
| Escala do Personagem (Character Scale) | 50–150 | Set the scale of the character's overall size. |
| Proporção da Gravidade (Gravity Ratio) | 10–200 | Set the ratio for gravity's influence on the character. |
| Vida (Health) | 1–1000000 | Set the player's health. |
| Proporção do Salto (Jump Ratio) | 10–200 | Set the ratio for the character's jumping height. |
| Vida Máxima (Max Health) | 1–1000000 | Set the player's maximum health. |
| Proporção do Volume do Personagem (Character Volume Ratio) | 10–200 | Set the ratio for the volume of character sounds. |
| Proporção de Velocidade (Speed Ratio) | 10–200 | Set the ratio for the character's movement speed. |
| ID do Membro da Equipe (Team Member ID) | 1–100 | Specify the ID of the team member to target. |
| Tag do Jogador (Player Tag) | String | Specify the tag of the players to target. |
| Alvo (Target) | Activating Team / Activating Player / All Players / Selected Team / Selected Player / Tagged Players | Set the target to which the effect is applied. Activating Team: Applies only to the team that activated the device. Activating Player: Applies only to the player who activated the device. All Players: Applies to all players.… |
| ID da Equipe (Team ID) | 1–100 | Specify the ID of the team to target. |

**Gatilhos (saída)**

- Ao Aplicar Tudo (On Apply All): Triggered when all settings are applied.
- Ao Alterar a Escala do Personagem (On Change Character Scale): Triggered when the character scale is changed.
- Ao Alterar o Dano por Queda (On Change Fall Damage): Triggered when the fall damage setting is changed.
- Ao Alterar o Modo Ilimitado (On Change God Mode): Triggered when the god mode status is changed.
- Ao Alterar a Proporção de Gravidade (On Change Gravity Ratio): Triggered when the gravity ratio is changed.
- Ao Alterar a Vida (On Change Health): Triggered when the health is changed.
- Ao Alterar a Proporção de Salto (On Change Jump Ratio): Triggered when the jump ratio is changed.
- Ao Alterar a Vida Máxima (On Change Max Health): Triggered when the maximum health is changed.
- Ao Alterar a Proporção de Velocidade (On Change Speed Ratio): Triggered when the movement speed ratio is changed.
- Ao Alterar o Volume do Personagem (On Character Volume Changed): Triggered when the character volume ratio setting is changed.

**Ações (entrada)**

- Aplicar Tudo (Apply All): Applies all configured attributes.
- Alterar Volume do Personagem (Change Character Volume): Changes the character sound volume ratio.
- Definir Escala do Personagem (Set Character Scale): Sets the character's scale.
- Definir Modo Ilimitado (Set God Mode): Sets god mode for the character.
- Definir Proporção da Gravidade (Set Gravity Ratio): Sets the gravity ratio applied to the character.
- Definir Vida (Set Health): Sets the character's health.
- Definir Visibilidade do Texto da Barra de Vida (Set Health Bar Text Visibility): Sets the visibility of the health bar text.
- Definir Proporção do Salto (Set Jump Ratio): Sets the character's jump height ratio.
- Definir Vida Máxima (Set Max Health): Sets the character's maximum health.
- Definir Proporção de Velocidade (Set Speed Ratio): Sets the character's movement speed ratio.
- Definir Usar Dano por Queda (Set Use Fall Damage): Sets whether fall damage is enabled.

## #21 Dispositivo de Acionamento Aleatório (Chance Trigger Device)

Trigger events based on chance.

| Campo | Valores | Descrição |
|---|---|---|
| Probabilidade (Probability) | 0–100 | Set the probability (%) for the trigger to succeed. |

**Gatilhos (saída)**

- Em Caso de Falha (On Fail): Triggered when the condition fails.
- Em Caso de Sucesso (On Success): Triggered when the condition succeeds.

**Ações (entrada)**

- Acionador (Trigger): Executes the selected trigger.

## #22 Dispositivo de Acionamento Aleatório (Random Trigger Device)

Execute a trigger randomly from a predetermined list.

| Campo | Valores | Descrição |
|---|---|---|
| Contagem de Alvos (Target Count) | 1–100000 | Set the target number of devices to trigger in the event. |

**Gatilhos (saída)**

- Ao Acionar (On Trigger): Triggered when the condition is met.

**Ações (entrada)**

- Acionador (Trigger): Executes the randomly selected trigger.

## #23 Dispositivo da Área de Conquista (Conquest Area Device)

Create areas that can be conquered.

| Campo | Valores | Descrição |
|---|---|---|
| Diminuição do Tempo de Área Vazia (segundos) (Area Empty Time Decrease (s)) | 0–3600 | Set the time by which conquest progress is reduced when the area is empty. |
| Manter Estado de Conquista (Maintain Conquered State) | Sim/Não | Determine whether to maintain conquered state after the area is conquered. |
| Usar Neutro ao Desativar (Use Neutral on Deactivate) | Sim/Não | Determine whether to reset conquered state to neutral on device deactivation. |
| Usar Conquista por Maioria (Use Conquer by Majority) | Sim/Não | Determine whether, when 2 or more teams enter the area, the team with more players is the one to conquer it. |
| Mostrar Limite da Área (Show Area Boundary) | Sim/Não | Determine whether to show the boundary of the conquest area. |
| Mostrar Efeitos no Solo (Show Ground Effects) | Sim/Não | Determine whether to show ground effects in the conquest area. |
| Mostrar Mensagens de Progresso (Show Progress Messages) | Sim/Não | Determine whether to show conquest progress messages. |
| Mostrar Ícones (Show Icons) | Sim/Não | Determine whether to show conquest area icons on the minimap or HUD. |
| Usar Acionador de Intervalo (Use Interval Trigger) | Sim/Não | Determine whether to trigger events in intervals while conquered state is maintained. |
| Usar Tempo de Recarga (Use Cooldown) | Sim/Não | Determine whether to use cooldown after conquest. |
| Tamanho da Área (Area Size) | Vector | Set the size of the conquest area. |
| Tempo de Conquista por Membro da Equipe (segundos) (Conquest Time per Team Member (s)) | 1–10 | Set how much conquest time is advanced per second for each team member in the conquest area. |
| Tempo de Conquista (segundos) (Conquest Time (s)) | 0–600 | Set the time required to conquer the area, in seconds. |
| Tempo de Recarga de Conquista (segundos) (Conquest Cooldown (s)) | 1–3600 | Set the duration of the cooldown period after conquest. |
| Contagem do Acionador de Intervalo (Interval Trigger Count) | 0–1000000 | Set the maximum number of times an event can be triggered while conquered state is maintained (0 = unlimited). |
| Acionador de Intervalo (segundos) (Interval Trigger (s)) | 1–3600 | Set the interval (in seconds) for triggering events while conquered state is maintained. |
| Tamanho do Cubo (Cube Size) | 0–100000 | Set the size of cube-shaped conquest areas. |
| Raio da Esfera (Sphere Radius) | 0–100000 | Set the radius of spherical conquest areas. |
| ID do Membro da Equipe (Team Member ID) | 1–100 | Specify the ID of the team member to target. |
| Tag do Jogador (Player Tag) | String | Specify the tag of the players to target. |
| Alvo (Target) | All Players / Selected Team / Selected Player / Tagged Players | Set the target to which the effect is applied. Activating Team: Applies only to the team that activated the device. Activating Player: Applies only to the player who activated the device. All Players: Applies to all players.… |
| ID da Equipe (Team ID) | 1–100 | Specify the ID of the team to target. |
| Formato da Área (Area Shape) | Box / Cube / Sphere | Set the shape of the conquest area. |

**Gatilhos (saída)**

- Ao Concluir a Conquista (On Conquest Completed): Triggered when conquest of the area is completed.
- Ao Progredir na Conquista (On Conquest Progress): Triggered when the conquest progress begins.
- Ao Concluir o Tempo de Recarga (On Cooldown Finished): Triggered when cooldown is finished.
- Em Acionador de Intervalo (On Interval Trigger): Triggered when an interval event is triggered.
- Em Neutro (On Neutral): Triggered when the conquest area becomes neutral.
- Em Empate (On Stalemate): Triggered when multiple teams contest the conquest area.

**Ações (entrada)**

- Ativar Raio X (Activate X-Ray): Enables X-ray, allowing players to see conquest areas through obstacles.
- Desativar Raio X (Deactivate X-Ray): Disables X-ray.
- Ocultar Ícone do Mapa (Hide Map Icon): Hides the icon on the map.
- Mostrar Ícone do Mapa (Show Map Icon): Shows the icon on the map.

## #25 Dispositivo de Geração de Veículo (Vehicle Spawn Device)

Spawn vehicles at a specified location.

| Campo | Valores | Descrição |
|---|---|---|
| Usar Nova Geração Automática (Use Auto Respawn) | Sim/Não | Determine whether the vehicle respawns automatically after destruction. |
| Usar Combustível (Use Fuel) | Sim/Não | Determine whether the vehicle consumes fuel. |
| Remover ao ser Destruído (Remove on Destruction) | Sim/Não | Determine whether the vehicle is removed upon destruction. |
| `boxExtent` | Vector |  |
| `cubeExtent` | 0–100000 |  |
| Combustível Inicial (Initial Fuel) | 0–100 | Set the initial fuel percentage for the vehicle. |
| Gerar Veículo (Spawn Vehicle) | AquaRail / ATV / Bicycle / Blanc / Boat / BRDM / Buggy / CoupeRB / Dacia / Dirtbike / Food_Truck / Jima / MiniBus / Mirado / Motorbike / Motorglider / PickupTruck / PicoBus / Pillar_Car / PonyCoupe / Porter / Rony / Scooter / Tukshai / UAZ | Set the vehicle to be spawned. |
| Tamanho da Área (Area Size) | 0–100000 | Set the size of the spawn area. |
| Vida do Veículo (Vehicle Health) | 1–5000 | Set the health of the vehicle. |
| Dano (Damage) | Sim/Não | Determine whether the vehicle can take damage. |
| Furo de Pneus (Tire Puncturing) | Sim/Não | Determine whether the vehicle's tires can be punctured. |
| Relação de Arrasto (Drag Ratio) | 0.10000000149011612–3 | Set the vehicle's drag ratio. Higher values reduce both top speed and acceleration. |
| Relação de Massa (Mass Ratio) | 0.10000000149011612–3 | Set the vehicle's overall mass ratio. Higher values reduce acceleration and deceleration responsiveness, but improve traction stability. |
| Relação de RPM Máxima (Max RPM Ratio) | 0.009999999776482582–3 | Set the vehicle's maximum RPM ratio. Higher values increase top speed. Actual top speed is also affected by factors like torque and drag. |
| Relação de Torque (Torque Ratio) | 0.009999999776482582–3 | Set the vehicle's torque ratio. Higher values increase acceleration. |
| Formato da Área (Area Shape) | Sphere | Set the shape of the spawn area. |

**Gatilhos (saída)**

- Ao Entrar no Veículo (On Enter Vehicle): Triggered when a player enters the vehicle.
- Ao Sair do Veículo (On Exit Vehicle): Triggered when a player exits the vehicle.
- Ao Gerar Veículo (On Spawn Vehicle): Triggered when the vehicle is spawned.
- Ao Destruir o Veículo (On Vehicle Destruction): Triggered when the vehicle is destroyed.

**Ações (entrada)**

- Gerar Veículo (Spawn Vehicle): Spawns the vehicle.

## #26 Dispositivo da Zona Especial (Special Zone Device)

Create a special zone with unique effects.

| Campo | Valores | Descrição |
|---|---|---|
| Intervalo entre Zonas (segundos) (Next Zone Interval (s)) | 1–1000 | Set the delay before the next special zone is created. |
| Tipo de Zona Especial (Special Zone Type) | None / Blizzard / Sandstorm / EMP / RedZone | Set the type of special zone to create. |
| Atraso do Início da Zona (segundos) (Zone Begin Delay (s)) | 1–1000 | Set the delay before the special zone begins. |
| Duração da Zona (segundos) (Zone Duration (s)) | 1–1000 | Set the duration for which the special zone remains active. |
| Raio da Zona (Zone Radius) | 2000–1000000 | Set the radius of the special zone. |
| Tempo de Repetição da Zona (segundos) (Zone Repeat Time (s)) | 1–1000 | Set the interval at which the special zone repeats. |

**Ações (entrada)**

- Solicitar Zona Especial (Request Special Zone): Requests a special zone to be created.

## #28 Dispositivo de Ícone do Jogador (Player Icon Device)

Display an icon above players.

| Campo | Valores | Descrição |
|---|---|---|
| Tipo de Ícone (Icon Type) | Commander / Cross / Defense / None / Number Eight / Number Five / Number Four / Number Nine / Number One / Number Seven / Number Six / Number Three / Number Two / Reinforced … | Set the type of icon to display. |
| ID do Membro da Equipe (Team Member ID) | 1–100 | Specify the ID of the team member to target. |
| Tag do Jogador (Player Tag) | String | Specify the tag of the players to target. |
| Alvo (Target) | Activating Team / Activating Player / All Players / Selected Team / Selected Player / Tagged Players | Set the target to which the effect is applied. Activating Team: Applies only to the team that activated the device. Activating Player: Applies only to the player who activated the device. All Players: Applies to all players.… |
| ID da Equipe (Team ID) | 1–100 | Specify the ID of the team to target. |

**Gatilhos (saída)**

- Ao Definir o Ícone (On Set Icon): Triggered when the icon is set.

**Ações (entrada)**

- Aplicar Ícone (Apply Icon): Applies the icon to the specified target.

## #29 Dispositivo de Supersalto (Super Jump Device)

Enable players to jump higher via jump pads.

| Campo | Valores | Descrição |
|---|---|---|
| Tipo de Alvo (Target Type) | All / Character Only / Vehicle Only | Select the type of target to which the super jump effect is applied. |
| Tipo (Type) | Caller Up / Reflect | Set the behavior type of the jump pad. Caller Up: Launches the calling player upward. Reflect: Reflects the player's direction based on the incoming velocity. |
| Proporção da Velocidade Ascendente (Upward Speed Ratio) | 1–1000 | Set the ratio for the upward jump speed provided by the jump pad. |

**Gatilhos (saída)**

- Ao Iniciar o Salto (On Jump Started): Triggered when a jump is initiated in the jump pad.

**Ações (entrada)**

- Lançar (Launch): Launches the player via the jump pad.

## #30 Dispositivo do Avião (Airplane Device)



| Campo | Valores | Descrição |
|---|---|---|
| Altitude do Avião (Airplane Altitude) | 1–100000 | Set the altitude at which the airplane flies. |
| Distância do Avião até o Alvo (Airplane Distance to Target) | 1–100000 | Set the airplane's flying distance to a target location. |
| Velocidade do Avião (Airplane Speed) | 1–100000 | Set the flying speed of the airplane. |
| Raio de Partida do Avião (Airplane Starting Radius) | 10–100 | Set the radius for the airplane's starting location. |
| Distância Mínima de Salto (Min Fall Distance) | 10–80 | Set the minimum distance at which you can fall from the airplane. |
| Altitude de Acionamento Automático do Paraquedas (Parachute Auto Deploy Altitude) | 100–100000 | Set the altitude at which the parachute is automatically deployed. |
| Altitude de Acionamento do Paraquedas (Parachute Start Deploy Altitude) | 100–100000 | Set the altitude at which the parachute can be manually deployed. |
| Tipo de Rota (Route Type) | Center / Blue Zone Center / Device Location / Random | Set the airplane's flight route type. Center: Sets the flight route through the center of the map. Blue Zone Center: Sets the flight route through the center of the Blue Zone. To use this option, the Blue Zone Device's start… |
| ID do Membro da Equipe (Team Member ID) | 1–100 | Specify the ID of the team member to target. |
| Tag do Jogador (Player Tag) | String | Specify the tag of the players to target. |
| Alvo (Target) | Activating Team / Activating Player / All Players / Selected Team / Selected Player / Tagged Players | Set the target to which the effect is applied. Activating Team: Applies only to the team that activated the device. Activating Player: Applies only to the player who activated the device. All Players: Applies to all players.… |
| ID da Equipe (Team ID) | 1–100 | Specify the ID of the team to target. |

**Gatilhos (saída)**

- Ao Ejetar o Jogador (On Player Eject): Triggered when player ejects from airplane.
- Ao Iniciar o Avião (On Start Airplane): Triggered when the airplane starts flying.

**Ações (entrada)**

- Iniciar Avião (Start Airplane): Starts the airplane flight.

## #31 Dispositivo de Dano das Armas (Weapon Damage Device)

Adjust the damage values of various weapons.

| Campo | Valores | Descrição |
|---|---|---|
| Dano por Munição - Braços (Bullet Damage - Arms) | 0–1000 | Set the multiplier for bullet damage in shots to the arms. |
| Dano por Munição - Cabeça (Bullet Damage - Head) | 0–1000 | Set the multiplier for bullet damage in headshots. |
| Dano por Munição - Pernas (Bullet Damage - Legs) | 0–1000 | Set the multiplier for bullet damage in shots to the legs. |
| Dano por Munição - Parte Inferior do Corpo (Bullet Damage - Lower Body) | 0–1000 | Set the multiplier for bullet damage in shots to the lower body. |
| Dano por Munição - Parte Superior do Corpo (Bullet Damage - Upper Body) | 0–1000 | Set the multiplier for bullet damage in shots to the upper body. |
| Dano Corpo a Corpo - Braços (Melee Damage - Arms) | 0–1000 | Set the multiplier for melee damage when hitting the arms. |
| Dano Corpo a Corpo - Cabeça (Melee Damage - Head) | 0–1000 | Set the multiplier for melee damage when hitting the head. |
| Dano Corpo a Corpo - Pernas (Melee Damage - Legs) | 0–1000 | Set the multiplier for melee damage when hitting the legs. |
| Dano Corpo a Corpo - Parte Inferior do Corpo (Melee Damage - Lower Body) | 0–1000 | Set the multiplier for melee damage when hitting the lower body. |
| Dano Corpo a Corpo - Parte Superior do Corpo (Melee Damage - Upper Body) | 0–1000 | Set the multiplier for melee damage when hitting the upper body. |
| Dano de Soco - Braços (Punch Damage - Arms) | 0–1000 | Set the multiplier for punch damage when hitting the arms. |
| Dano de Soco - Cabeça (Punch Damage - Head) | 0–1000 | Set the multiplier for punch damage when hitting the head. |
| Dano de Soco - Pernas (Punch Damage - Legs) | 0–1000 | Set the multiplier for punch damage when hitting the legs. |
| Dano de Soco - Parte Inferior do Corpo (Punch Damage - Lower Body) | 0–1000 | Set the multiplier for punch damage when hitting the lower body. |
| Dano de Soco - Parte Superior do Corpo (Punch Damage - Upper Body) | 0–1000 | Set the multiplier for punch damage when hitting the upper body. |
| ID do Membro da Equipe (Team Member ID) | 1–100 | Specify the ID of the team member to target. |
| Tag do Jogador (Player Tag) | String | Specify the tag of the players to target. |
| Alvo (Target) | Activating Team / Activating Player / All Players / Selected Team / Selected Player / Tagged Players | Set the target to which the effect is applied. Activating Team: Applies only to the team that activated the device. Activating Player: Applies only to the player who activated the device. All Players: Applies to all players.… |
| ID da Equipe (Team ID) | 1–100 | Specify the ID of the team to target. |
| Dano de Arremessáveis (Throwable Damage) | 0–1000 | Set the multiplier for throwable damage. |

**Ações (entrada)**

- Aplicar (Apply): Applies the configured damage multipliers.
- Redefinir (Reset): Resets the configured damage multipliers.

## #32 Dispositivo de Música de Fundo (BGM Device)

Configure background music settings.

| Campo | Valores | Descrição |
|---|---|---|
| Selecionar Música de Fundo (Select BGM) | BGM_Christmas_01 / BGM_Christmas_02 / BGM_Halloween_01 / BGM_Landmark_01 / BGM_POBG_01 / BGM_SLB_01 / BGM_TDM_01 / BGM_TDM_02 / Lone Survivor's Dream (Bizarre Battle Royale) / Ready To Battle (Early Access) | Select the background music (BGM) to play. |

**Gatilhos (saída)**

- Ao Redefinir Tudo (On All Reset): Triggered when all BGM settings are reset.
- Ao Diminuir Volume (On Lower Volume): Triggered when the volume is lowered.
- Ao Pausar a Música de Fundo (On Pause BGM): Triggered when the BGM is paused.
- Ao Reproduzir a Música de Fundo (On Play BGM): Triggered when the BGM starts playing.
- Ao Redefinir Velocidade (On Reset Speed): Triggered when the speed is reset.
- Ao Redefinir Volume (On Reset Volume): Triggered when the volume is reset.
- Ao Retomar a Música de Fundo (On Resume BGM): Triggered when the BGM is resumed.
- Ao Desacelerar (On Slow Down): Triggered when the BGM's playback speed is decreased.
- Ao Acelerar (On Speed Up): Triggered when the BGM's playback speed is increased.
- Ao Parar a Música de Fundo (On Stop BGM): Triggered when the BGM is stopped.

**Ações (entrada)**

- Redefinir Tudo (All Reset): Resets all BGM settings to default.
- Diminuir Volume (Lower Volume): Lowers the volume of the BGM.
- Pausar Música de Fundo (Pause BGM): Pauses the BGM.
- Reproduzir Música de Fundo (Play BGM): Starts playing the BGM.
- Redefinir Velocidade (Reset Speed): Resets the BGM speed to default.
- Redefinir Volume (Reset Volume): Resets the volume to its default level.
- Retomar Música de Fundo (Resume BGM): Resumes the paused BGM.
- Diminuir (Slow Down): Decreases the playback speed of the BGM.
- Acelerar (Speed Up): Increases the playback speed of the BGM.
- Parar Música de Fundo (Stop BGM): Stops the BGM.

## #33 Dispositivo de Luz (Light Device)

Create a light.

| Campo | Valores | Descrição |
|---|---|---|
| Raio de Atenuação (Attenuation Radius) | 0–100000 | Set the attenuation radius. |
| Projetar Sombras (Cast Shadows) | Sim/Não | Determine whether the light casts shadows. |
| Intensidade da Luz (Light Intensity) | 0–1000000 | Set the light intensity. |
| Cor da Luz (Light Color) | Blue / Cyan / Emerald / Green / Magenta / Orange / Purple / Red / Silver / Turquoise / White / Yellow | Set the color of the light. |
| Tipo de Luz (Light Type) | Point Light / Spot Light | Set the type of light. |

## #34 Dispositivo de Geração de Jogador de IA (AI Player Spawn Device)

Spawn AI players capable of performing specific actions.

| Campo | Valores | Descrição |
|---|---|---|
| Comportamento (Behavior) | None / Follow Navigation | Set the AI player's behavior once spawned. |
| Gerar na Localização do Dispositivo (Spawn at Device Location) | Sim/Não | Determine whether the AI player is guaranteed to spawn at the device location. If unchecked, the AI player may spawn at another location. |
| Teletransportar para o Primeiro Dispositivo de Navegação (Teleport to First Navigation Device) | Sim/Não | Determine whether the AI player teleports to the location of the first navigation device. |
| Primeiro Dispositivo de Navegação (First Navigation Device) | Device | Select the first navigation device for the AI player to move to. If none is selected, it moves to the nearest navigation device. |
| Máximo de Gerações (Max Spawn Count) | 1–90 | Set the maximum number of AI players that can be spawned. |
| Pose Inicial (Initial Pose) | Stand / Crouch / Prone | Set the initial pose the AI player spawns in. |
| ID da Equipe do Jogador de IA (AI Player Team ID) | 1–100 | Assign a team ID to the spawned AI player. |

**Gatilhos (saída)**

- No Surgimento do Jogador de IA (On AI Player Spawned): Triggered when an AI player is spawned.

**Ações (entrada)**

- Gerar Jogador de IA (Spawn AI Player): Spawns an AI player.

## #35 Dispositivo de Torre de Chip Azul (Blue Chip Tower Device)

Summon a Blue Chip Tower. Automatically provides a Blue Chip when the device is used. If respawn is allowed, the Blue Chip Tower becomes unavailable and no Blue Chip is provided.

| Campo | Valores | Descrição |
|---|---|---|
| Altitude do Avião (Airplane Altitude) | 1–100000 | Set the altitude at which the airplane flies. |
| Intervalo entre Voos de Convocação (Recall Flight Interval) | 1–10000 | Set the interval at which the recall flight is summoned, in seconds. |
| Distância do Avião até o Alvo (Airplane Distance to Target) | 1–100000 | Set the airplane's flying distance to a target location. |
| Velocidade do Avião (Airplane Speed) | 1–100000 | Set the flying speed of the airplane. |
| Raio de Partida do Avião (Airplane Starting Radius) | 10–100 | Set the radius for the airplane's starting location. |
| Distância Mínima de Salto (Min Fall Distance) | 10–80 | Set the minimum distance at which you can fall from the airplane. |
| Tipo de Rota (Route Type) | Center / Blue Zone Center / Device Location / Random | Set the airplane's flight route type. Center: Sets the flight route through the center of the map. Blue Zone Center: Sets the flight route through the center of the Blue Zone. To use this option, the Blue Zone Device's start… |

**Gatilhos (saída)**

- Ao Iniciar Voo (On Start Flight): Triggered when the recall flight is started.

**Ações (entrada)**

- Solicitar Retorno de Jogador (Request Player Return): Requests the return of teammates whose Blue Chips the player has in their inventory.

## #36 Dispositivo de Fumaça (Smoke Device)

Generate smoke.

| Campo | Valores | Descrição |
|---|---|---|

**Gatilhos (saída)**

- Ao Iniciar Fumaça (On Smoke Started): Triggered when the smoke propagation is started.
- Ao Interromper Fumaça (On Smoke Stopped): Triggered when the smoke propagation is stopped.

**Ações (entrada)**

- Iniciar Fumaça (Start Smoke): Starts smoke propagation.
- Interromper Fumaça (Stop Smoke): Stops smoke propagation.

## #37 Dispositivo de Máquina de Venda Automática (Vending Machine Device)

Install a vending machine.

| Campo | Valores | Descrição |
|---|---|---|
| Dano (Damage) | Sim/Não | Determine whether the vending machine can take damage and become deactivated. |
| Durabilidade (Durability) | 0.10000000149011612–9999 | Set the vending machine's maximum durability. |
| Recarga de Distribuição (Dispense Cooldown) | 1–9999 | Set the cooldown time before the vending machine can be used again after dispensing an item. |
| Limite de Distribuição (Dispense Limit) | 1–9999 | Set the maximum number of items the vending machine can dispense. |
| Lista de Itens (Item List) | Array | Set the list of items to be dispensed by the vending machine. |
| Prêmio (Jackpot) | Sim/Não | Determine whether the item is considered a jackpot. |
| `machineItemList[].itemInfo` | Item |  |
| Peso dos Itens (Item Weight) | 0–9999 | Set the weight value that affects the chance of each item being dispensed. |

**Gatilhos (saída)**

- Ao Dispensar Item (On Item Dispensed): Triggered when the vending machine dispenses an item.
- Ao Dispensar Prêmio (On Jackpot Dispensed): Triggered when the vending machine dispenses a jackpot item.

## #38 HUD Control Device



| Campo | Valores | Descrição |
|---|---|---|
| Interface do Mapa (Map UI) | Sim/Não | Enable or disable UI related to the game map, such as the map and minimap. |
| Interface da Partida (Match UI) | Sim/Não | Enable or disable UI related to match progress, such as players alive and the killfeed. |
| Interface do Jogador (Player UI) | Sim/Não | Enable or disable UI related to the player, such as player health and weapon details. |
| Interface do Retículo (Reticle UI) | Sim/Não | Enable or disable the reticle UI that appears when hip firing or ADS (aiming down sights). |
| ID do Membro da Equipe (Team Member ID) | Int | Specify the ID of the team member to target. |
| Tag do Jogador (Player Tag) | String | Specify the tag of the players to target. |
| Alvo (Target) | Activating Team / Activating Player / All Players / Selected Team / Selected Player / Tagged Players | Set the target to which the effect is applied. All Players: Applies to all players. Selected Team: Applies only to the selected team. Selected Player: Applies only to the selected player. Tagged Players: Applies only to players… |
| ID da Equipe (Team ID) | Int | Specify the ID of the team to target. |

**Gatilhos (saída)**

- Ao Definir Visibilidade de Dispositivo (On Set Widget Visibility): Triggered when the HUD widget visibility is set.

**Ações (entrada)**

- Definir Visibilidade de Dispositivo (Set Widget Visibility): Set the HUD widget visibility according to the applied settings.

## #39 Dispositivo de Navegação IA (AI Navigation Device)

Create a navigation path for AI.

| Campo | Valores | Descrição |
|---|---|---|
| Lista de Próximos Dispositivos (Next Device List) | até 20 | Select a list of candidate devices the AI can move to from this device. |
| ID de Equipe Autorizada (Allowed Team ID) | 1–100 | Select the team ID of the AIs that are allowed to use this device. |
| Próximo Dispositivo de Navegação (Next Navigation Device) | Device | Select the next navigation device to move to. |
| Valor Aleatório (Random Weight) | 0–1000 | Set the weight by which a device is selected. A weight of 0 means it will not be selected. |

**Gatilhos (saída)**

- Ao Alcançar Local (On Location Reached): Triggered when the AI reaches its destination.

## #40 Dispositivo de Restrição de Ação (Action Restriction Device)

Restrict or allow specific player actions.

| Campo | Valores | Descrição |
|---|---|---|
| Condução (Driving) | Sim/Não | Determine whether driving vehicles is restricted. |
| Salto (Jumping) | Sim/Não | Determine whether jumping is restricted. |
| Movimento (Movement) | Sim/Não | Determine whether movement is restricted. |
| Espaços de Arma (Weapon Slots) | até 20 | Set which weapon slots are restricted. |
| `restrictedWeaponSlotTypes[]` | Primary Weapon 1 / Primary Weapon 2 / Secondary Weapon / Melee Weapon / Throwables |  |
| ID do Membro da Equipe (Team Member ID) | 1–100 | Specify the ID of the team member to target. |
| Tag do Jogador (Player Tag) | String | Specify the tag of the players to target. |
| Alvo (Target) | Activating Team / Activating Player / All Players / Selected Team / Selected Player / Tagged Players | Set the target to which the effect is applied. Activating Team: Applies only to the team that activated the device. Activating Player: Applies only to the player who activated the device. All Players: Applies to all players.… |
| ID da Equipe (Team ID) | 1–100 | Specify the ID of the team to target. |

**Gatilhos (saída)**

- Ao Aplicar Restrições (On Restrictions Applied): Triggered when action restrictions are applied.
- Ao Remover Restrições (On Restrictions Removed): Triggered when action restrictions are removed.

**Ações (entrada)**

- Aplicar Restrições (Apply Restrictions): Applies the selected action restrictions.
- Remover Restrições (Remove Restrictions): Removes the applied action restrictions.

## #41 Dispositivo de Mercado (Market Device)

Create a market that allows items to be exchanged for currency.

| Campo | Valores | Descrição |
|---|---|---|
| ID do Membro da Equipe (Team Member ID) | 1–100 | Specify the ID of the team member to target. |
| Tag do Jogador (Player Tag) | String | Specify the tag of the players to target. |
| Alvo (Target) | All Players / Selected Team / Selected Player / Tagged Players | Set the target to which the effect is applied. All Players: Applies to all players. Selected Team: Applies only to the selected team. Selected Player: Applies only to the selected player. Tagged Players: Applies only to players… |
| ID da Equipe (Team ID) | 1–100 | Specify the ID of the team to target. |
| Lista de Itens (Item List) | até 24 | Select the list of items available for purchase in the market. |
| `sellItemList[].item` | Item |  |
| Preço (Price) | 0–100000 | Set the amount of currency required to purchase the item. |

**Gatilhos (saída)**

- Ao Comprar o Item (On Item Purchased): Triggered when an item is purchased from the market.

## #42 Dispositivo de Configurações de Gerador da Zona Azul (Blue Zone Generator Settings Device)

Configure Blue Zone Generator settings.

| Campo | Valores | Descrição |
|---|---|---|
| Propriedade (Ownership) | Sim/Não | Determine whether the Blue Zone Generator is bound to a specific player. |
| Mensagem de Instalação Concluída (Installation Complete Message) | Sim/Não | Determine whether a message is displayed when the Blue Zone Generator is installed. |
| Tamanho da Área (Area Size) | Vector | Area Size |
| Tamanho do Cubo (Cube Size) | 0–100000 | Cube Size |
| ID do Membro da Equipe (Team Member ID) — `defusableTargetInfo.squadMemberId` | 1–100 | Specify the ID of the team member to target. |
| Tag do Jogador (Player Tag) — `defusableTargetInfo.targetPlayerTag` | String | Specify the tag of the players to target. |
| Jogadores Desmontadores (Dismantling Players) | All Players / Selected Team / Selected Player / Tagged Players | Determine which players can dismantle the Blue Zone Generator. All Players: Applies to all players. Selected Team: Applies only to the selected team. Selected Player: Applies only to the selected player. Tagged Players: Applies… |
| ID da Equipe (Team ID) — `defusableTargetInfo.teamId` | 1–100 | Specify the ID of the team to target. |
| Duração da Desmontagem (segundos) (Dismantle Duration (s)) | 1–600 | Set the time it takes to dismantle the Blue Zone Generator. |
| Atraso na Detonação (segundos) (Detonation Delay (s)) | 1–60 | Set the time it takes for the Blue Zone Generator to detonate once installed. |
| Contagem Máxima Ativa (Max Active Count) | 1–100 | Set the maximum number of Blue Zone Generators that can be active at the same time. |
| Duração da Instalação (segundos) (Install Duration (s)) | 1–600 | Set the time it takes to install the Blue Zone Generator. |
| ID do Membro da Equipe (Team Member ID) — `plantableTargetInfo.squadMemberId` | 1–100 | Specify the ID of the team member to target. |
| Tag do Jogador (Player Tag) — `plantableTargetInfo.targetPlayerTag` | String | Specify the tag of the players to target. |
| Jogadores Instaladores (Installing Players) | All Players / Selected Team / Selected Player / Tagged Players | Determine which players can install the Blue Zone Generator. All Players: Applies to all players. Selected Team: Applies only to the selected team. Selected Player: Applies only to the selected player. Tagged Players: Applies… |
| ID da Equipe (Team ID) — `plantableTargetInfo.teamId` | 1–100 | Specify the ID of the team to target. |
| ID do Membro da Equipe (Team Member ID) — `provideTargetInfo.squadMemberId` | 1–100 | Specify the ID of the team member to target. |
| Tag do Jogador (Player Tag) — `provideTargetInfo.targetPlayerTag` | String | Specify the tag of the players to target. |
| Jogadores-Alvo (Target Players) | Activating Team / Activating Player / All Players / Selected Team / Selected Player / Tagged Players | Determine which players receive the Blue Zone Generator. Activating Team: Applies only to the team that activated the device. Activating Player: Applies only to the player who activated the device. All Players: Applies to all… |
| ID da Equipe (Team ID) — `provideTargetInfo.teamId` | 1–100 | Specify the ID of the team to target. |
| Raio da Esfera (Sphere Radius) | 0–100000 | Sphere Radius |
| Forma da Explosão (Explosion Shape) | Box / Cube / Sphere | Set the shape of the Blue Zone Generator explosion. |

**Gatilhos (saída)**

- Ao Detonar (On Detonate): Triggered when the Blue Zone Generator explodes.
- Ao Desmontar (On Dismantle): Triggered when the Blue Zone Generator is dismantled.
- Ao ser Atingido pela Explosão (On Hit by Explosion): Triggered when a player is hit by the Blue Zone Generator explosion.
- Ao Instalar (On Install): Triggered when the Blue Zone Generator is installed.

**Ações (entrada)**

- Conceder Gerador da Zona Azul (Give Blue Zone Generator): Grants the Blue Zone Generator to the target players when this device is triggered.

## #46 Dispositivo Cronômetro (Stopwatch Device)

Measure and control time.

| Campo | Valores | Descrição |
|---|---|---|
| Mostrar Widget (Show Widget) | Sim/Não | Determine whether the stopwatch widget is displayed on-screen. |
| Contagem Máxima de Registros (Max Record Count) | 1–5 | Set the maximum number of records that can be saved. |
| Escopo de Registros (Record Scope) |  | Set the scope of records saved. Global: Displays records of all players in the widget. Personal: Displays only personal records in the widget. |
| Tempo de Início (s) (Start Time (s)) | 0–600 | Set the start time in seconds. |
| Formato de Hora (Time Format) | Seconds (SS) / Minutes, Seconds (MM:SS) / Minutes, Seconds, Milliseconds (MM:SS:MS) | Set the format used to display time. |

**Gatilhos (saída)**

- Ao Terminar o Cronômetro (On Stopwatch End): Triggered when the stopwatch ends.
- Ao Pausar o Cronômetro (On Stopwatch Pause): Triggered when the stopwatch is paused.
- Ao Registrar o Cronômetro (On Stopwatch Record): Triggered when time is recorded.
- Ao Retomar o Cronômetro (On Stopwatch Resume): Triggered when the stopwatch resumes.
- Ao Iniciar o Cronômetro (On Stopwatch Start): Triggered when the stopwatch starts.

**Ações (entrada)**

- Encerrar Cronômetro (End Stopwatch): Ends the stopwatch.
- Pausar Cronômetro (Pause Stopwatch): Pause Stopwatch
- Registrar Cronômetro (Record Stopwatch): Records the current time.
- Retomar Cronômetro (Resume Stopwatch): Resumes the stopwatch.
- Iniciar Cronômetro (Start Stopwatch): Starts the stopwatch.

## #47 Dispositivo de Ponto de Controle (Checkpoint Device)

Create checkpoints for players to pass through.

| Campo | Valores | Descrição |
|---|---|---|
| Transparência (Transparency) | 0–0.699999988079071 | Set the transparency of the checkpoint area. |
| Altura (Height) | 1–10000 | Set the height of the checkpoint area in centimeters. |
| Raio (Radius) | 1–10000 | Set the radius of the circular checkpoint area in centimeters. |
| Forma da Área (Area Shape) | Rectangle / Circle | Set the shape of the checkpoint area. |
| Largura (Width) | 1–10000 | Set the width of the checkpoint area in centimeters. |

**Gatilhos (saída)**

- Ao Passar pelo Ponto de Controle (On Checkpoint Passed): Triggered when a player or designated target passes through the checkpoint.

## #48 Dispositivo Gerenciador de Pontos de Controle (Checkpoint Manager Device)

Manage multiple checkpoints in sequence.

| Campo | Valores | Descrição |
|---|---|---|
| ID do Membro da Equipe (Team Member ID) | 1–100 | Specify the ID of the team member to target. |
| Tag do Jogador (Player Tag) | String | Specify the tag of the players to target. |
| Alvo (Target) | All Players / Selected Team / Selected Player / Tagged Players | Set the target to which the effect is applied. All Players: Applies to all players. Selected Team: Applies only to the selected team. Selected Player: Applies only to the selected player. Tagged Players: Applies only to players… |
| ID da Equipe (Team ID) | 1–100 | Specify the ID of the team to target. |
| Repetir Sequência (Repeat Sequence) | Sim/Não | Determine whether the checkpoint sequence repeats after a player passes the final checkpoint. |
| Reproduzir Som (Play Sound) | Sim/Não | Play a sound when a player passes through a checkpoint. |
| Mostrar Widget do Próximo Ponto de Controle (Show Next Checkpoint Widget) | Sim/Não | Determine whether to display the widget that marks the location of the next checkpoint. |
| Mostrar Caminho de Edição (Show Edit Path) | Sim/Não | Determine whether to show the path between checkpoints in Edit mode. |
| Mostrar Widget de Navegação (Show Navigation Widget) | Sim/Não | Determine whether to display the navigation widget that guides a player to the next checkpoint. |
| Lista de Pontos de Controle (Checkpoint List) | até 50 | Select checkpoint devices that a player must pass through in order. |
| `checkpointList[]` | Device |  |
| Cor do Caminho de Edição (Edit Path Color) | Blue / Cyan / Emerald / Green / Magenta / Orange / Purple / Red / Silver / Turquoise / White / Yellow | Set the color of the path shown in Edit mode. |

**Gatilhos (saída)**

- Ao Passar por Todos os Pontos de Controle (On All Checkpoints Passed): Triggered when a player passes through all checkpoints.
- Ao Passar pelo Ponto de Controle (On Checkpoint Passed): Triggered each time a player passes a checkpoint.

## #49 Dispositivo de Painel (Billboard Device)

Display information from connected devices.

| Campo | Valores | Descrição |
|---|---|---|
| Dispositivos Conectados (Connected Devices) | Device | Select the devices to display on the billboard. |
| Ordem de Exibição (Display Order) | Ascending / Descending | Set the order of information displayed. |

**Ações (entrada)**

- Atualizar Painel (Update Billboard): Update the information displayed on the billboard.

## #50 Dispositivo de Variável (Variable Device)

Set the scope, type, and initial value of a variable.

| Campo | Valores | Descrição |
|---|---|---|
| Exibir no HUD (Show on HUD) | Sim/Não | Set whether the variable's value is displayed on the HUD. |
| Valor Inicial (Initial Value) | -9999–9999 | Set the initial value of the variable. |
| Escopo da Variável (Variable Scope) | Global / Player / Team | Set the scope of the variable. |
| Tipo de Variável (Variable Type) | Integer / Float / Boolean | Set the data type of the variable. |

**Gatilhos (saída)**

- `TriggerOnUpdateVariable`: 

**Ações (entrada)**

- `ActionResetVariable`: 

## #51 Dispositivo de Condição (Condition Device)

Set conditions and check whether they are met.

| Campo | Valores | Descrição |
|---|---|---|
| Operador Lógico (Logical Operator) | and / or | Set the logical operator used to combine multiple conditions. |
| Lista de Condições (Condition List) | até 10 | Set a list of conditions. Conditions are checked in the order they appear in the list and combined by the logical operator. |
| `conditions[].compareType` | == / != / > / >= / < / <= |  |
| `conditions[].lhsInput.inputType` |  |  |
| `conditions[].lhsInput.valueSource.fixedValue` | -9999–9999 |  |
| `conditions[].lhsInput.valueSource.presetValueType` | Current Round / Surviving Players / Elapsed Game Time / Players in Match |  |
| `conditions[].lhsInput.valueSource.sourceDeviceInstanceId` | Device |  |
| `conditions[].lhsInput.valueSource.sourceType` | Boolean / Blackboard / Input / System Variable |  |
| `conditions[].rhsInput.inputType` |  |  |
| `conditions[].rhsInput.valueSource.fixedValue` | -9999–9999 |  |
| `conditions[].rhsInput.valueSource.presetValueType` | Current Round / Surviving Players / Elapsed Game Time / Players in Match |  |
| `conditions[].rhsInput.valueSource.sourceDeviceInstanceId` | Device |  |
| `conditions[].rhsInput.valueSource.sourceType` | Boolean / Blackboard / Input / System Variable |  |

**Gatilhos (saída)**

- Ao Atender às Condições (On Conditions Met): Triggered when all set conditions are met or the logical result is True.
- Ao Não Atender às Condições (On Conditions Not Met): Triggered when the logical result of the set conditions is False.

**Ações (entrada)**

- Verificar Condições (Perform Check): Checks whether the set conditions are met.

## #52 Dispositivo de Operação de Variável (Variable Operation Device)

Calculate and update variable values using the set expressions.

| Campo | Valores | Descrição |
|---|---|---|
| Lista de Expressões (Expression List) | até 10 | Set a list of expressions. Expressions are calculated in the order they appear in the list. |
| `variableOperations[].lhsInput.inputType` |  |  |
| `variableOperations[].lhsInput.operationResultName` | String |  |
| `variableOperations[].lhsInput.valueSource.fixedValue` | -9999–9999 |  |
| `variableOperations[].lhsInput.valueSource.presetValueType` | Current Round / Surviving Players / Elapsed Game Time / Players in Match |  |
| `variableOperations[].lhsInput.valueSource.sourceDeviceInstanceId` | Device |  |
| `variableOperations[].lhsInput.valueSource.sourceType` | Boolean / Blackboard / Input / System Variable |  |
| `variableOperations[].operator` | and / or / + / - / * / / / % / Set |  |
| `variableOperations[].rhsInput1.inputType` |  |  |
| `variableOperations[].rhsInput1.operationResultName` | String |  |
| `variableOperations[].rhsInput1.valueSource.fixedValue` | -9999–9999 |  |
| `variableOperations[].rhsInput1.valueSource.presetValueType` | Current Round / Surviving Players / Elapsed Game Time / Players in Match |  |
| `variableOperations[].rhsInput1.valueSource.sourceDeviceInstanceId` | Device |  |
| `variableOperations[].rhsInput1.valueSource.sourceType` | Boolean / Blackboard / Input / System Variable |  |
| `variableOperations[].rhsInput2.inputType` |  |  |
| `variableOperations[].rhsInput2.operationResultName` | String |  |
| `variableOperations[].rhsInput2.valueSource.fixedValue` | -9999–9999 |  |
| `variableOperations[].rhsInput2.valueSource.presetValueType` | Current Round / Surviving Players / Elapsed Game Time / Players in Match |  |
| `variableOperations[].rhsInput2.valueSource.sourceDeviceInstanceId` | Device |  |
| `variableOperations[].rhsInput2.valueSource.sourceType` | Boolean / Blackboard / Input / System Variable |  |

**Gatilhos (saída)**

- Ao Concluir o Cálculo (On Calculation Completed): Triggered when the calculation is completed.

**Ações (entrada)**

- Realizar Cálculo (Perform Calculation): Runs the expressions in the list from top to bottom to calculate and update variable values.
