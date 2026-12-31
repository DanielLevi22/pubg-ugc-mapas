# Editor UGC: uso, limites e regras

Pesquisado em 30/12/2026. O jogo muda a cada atualização; se a tela divergir, vale a tela.

## Acesso

- Só PC. Criar sala exige BATTLEGROUNDS Plus.
- Jogar > Partida Personalizada > UGC Alpha > Criar. Ponha senha na sala. (Atualizações recentes podem exibir "Playgrounds".)
- Permanente desde a atualização 39.1 (dez/2025), que trouxe também os bots de IA.

## Teclas (guia da CurseForge, set/2026)

| Tecla | Função |
|---|---|
| P | Edit Manager (objetos, dispositivos, configurações) |
| F10 | Carregar arquivo |
| Espaço 2x | Voar; Espaço sobe, C desce; N atravessa paredes |
| B | Trocar perspectiva |
| Clique esquerdo / direito no objeto | Duplicar / recortar e mover |
| R, F, G, X | Selecionar grupo, empurrar, puxar, excluir |
| Clique direito com objeto na mão | Alternar modo rotação / escala |
| E, R, Tab | Girar ou redimensionar; trocar eixo (segurar Tab zera) |
| Q | Rotação em 90° |
| T, V | Encaixe por gravidade; encaixe na grade |

Não há Desfazer.

## Testar, salvar e carregar

- Testar: botão Play no canto inferior direito do editor.
- Fill Test Players (Configurações > Opções do Jogo) preenche equipes com bonecos de teste. É diferente do Dispositivo de Geração de Jogador de IA.
- Pasta dos mapas: `%localappdata%\TslGame\Saved\UGC`. Se não existir, entre uma vez numa sala UGC. Copie o `.pugc` para lá e reabra a tela de carregar; não precisa reiniciar.
- Antes de compartilhar: Configurações > Criador (nome, versão, descrição, tags, papel de criador).

## Limites

| Item | Máximo |
|---|---|
| Objetos (props) | 3000 |
| Dispositivos | 1000 (outra ferramenta da comunidade usa 1100) |
| Casa grande / média / pequena | 1 / 5 / 40 |
| Geração de veículo | 25 |
| Luz / fumaça | 100 / 30 |

Observados pela comunidade; o contador no canto superior esquerdo do editor é a referência.

## Publicação e política de mods (vigente desde 12/08/2026)

- Proibido vender ou monetizar o mapa. Não derive de mapa alheio sem permissão do autor.
- Ferramentas de terceiros: a empresa não garante segurança nem compatibilidade.
- Playgrounds não aceita envio direto; a seleção usa dados de jogo das Partidas Personalizadas. Há tag principal Training.

## Fontes

- Oficiais: [39.1](https://pubg.com/en/news/9466), [40.2](https://pubg.com/en/news/9809), [Playgrounds](https://pubg.com/en/news/10855), [Mods Policy](https://pubg.com/en/clause/pubg_mods_policy)
- [Guia de criação da CurseForge](https://blog.curseforge.com/create-custom-modes-in-pubg-battlegrounds/) e [instalação](https://blog.curseforge.com/how-to-install-custom-modes-in-pubg-battlegrounds/)
- [Documentação da comunidade](https://github.com/PUBGReddit/UGC) (ago/2025, anterior aos bots)
- [Catálogo de dispositivos](https://github.com/PlzDntKilMeh/pugc-editor)

## Campos das configurações (extraídos do cliente, maio/2026)

### roundRuleData

| Campo | Valores | Descrição |
|---|---|---|
| Contagem de Rodadas	 (Round Count	) | 1–100 | Set the total number of rounds. If a team wins more than half of the total rounds, that team is declared the winner and the match ends. If there are three or more teams and the number of wins is tied, all tied teams are declared… |
| Pontuação Alvo (Target Score) | 1–9999 | Set the target score required to win. The round ends when a team or player reaches the target score. If no one reaches the target score, the team or player with the higher score wins. If scores are tied, all tied teams are… |
| Limite de Tempo (segundos) (Time Limit (s)) | 1–3600 | Set the time limit per round. When the time limit expires, the team with the higher score wins the round. |
| Tempo de Aquecimento (segundos) (Warm-up Time (s)) | 1–120 | Set the warm-up time before the match starts. |
| Tempo de Aquecimento da Rodada (segundos) (Round Warm-up Time (s)) | 1–10 | Set the warm-up time before each round starts. |
| Contagem de Rodadas Alvo (Target Round Count) | 0–50 | Set the number of rounds required to win. If set to 0, the game ends when a team wins more than half of the rounds. If set to 1 or higher, the game ends when a team wins the specified number of rounds. In this case, winning more… |
| Transferência de Itens do Inventário (Inventory Item Carry-Over) | Sim/Não | Determine whether inventory items carry over to the next round. |
| Transferência de Itens do Inventário (Morto) (Inventory Item Carry-Over (Dead)) | Sim/Não | Determine whether inventory items carry over to the next round even if the player has died. |

### characterRuleData

| Campo | Valores | Descrição |
|---|---|---|
| `characterHP` | 1–500 |  |

### gameRuleData

| Campo | Valores | Descrição |
|---|---|---|
| Método de Atribuição de Equipes (Team Assignment Method) | Host Assignment / Balanced / Sequential / Team Selection UI | Set how players are assigned to teams. Host Assignment: The host manually assigns players to teams. Balanced: Players are assigned at random and automatically placed into evenly sized teams. Sequential: Players are assigned at… |
| Contagem de Equipes (Team Count) | 2–100 | Set the number of teams in the game. |
| Tamanho Mínimo de Equipe (Minimum Team Size) | 0–10 | Set the minimum number of players per team. |
| Tamanho Máximo de Equipe (Maximum Team Size) | 1–10 | Set the maximum number of players per team. |
| Configurações Individuais de Equipe (Individual Team Settings) | até 100 | Set player limits for each team individually. These settings take priority over the global settings. Teams with customized settings are displayed below. |
| ID da Equipe (Team ID) | 1–100 |  |
| Mínimo de Jogadores (Minimum Players) | 0–10 |  |
| Máximo de Jogadores (Maximum Players) | 1–10 |  |
| Proporção de Dano de Fogo Amigo (Friendly Fire Damage Ratio) | 0–100 | Set the damage modifier for friendly fire. |
| Usar Nocaute (Use DBNO) | Sim/Não | Determine whether the Down But Not Out system is enabled. |
| Visão da Câmera (Camera View) | FPS and TPS / FPS Only / TPS Only | Set the player's camera view. |
| Usar Ressurgimento (Use Respawn) | Sim/Não | Determine whether respawn is enabled. |
| Tempo para Gerar Novamente (segundos) (Respawn Time (s)) | 1–300 | Set the time it takes to respawn after death. |
| Usar Invencibilidade ao Ressurgir (Use Respawn Invincibility) | Sim/Não | Determine whether to apply an invincibility buff on respawn. |
| Duração da Invencibilidade (segundos) (Invincibility Duration (s)) | 1–300 | Set the invincibility buff duration after respawn. |
| Usar Caixas de Jogador Morto (Use Deathboxes) | Sim/Não | Determine whether to spawn a deathbox when a player dies. |
| Duração da Caixa de Jogador Morto (segundos) (Deathbox Duration (s)) | 0–600 | Set the duration for which the deathbox remains. |
| Mostrar Números das Equipes no Killfeed (Show Killfeed Team Numbers) | Sim/Não | Determine whether to show each team's number in the killfeed. |
| Mostrar Resultados (Show Scoreboard) | Sim/Não | Determine whether players can open and view the scoreboard during the match. |

### userSelectableData

| Campo | Valores | Descrição |
|---|---|---|
| Tipo de Modo (Mode Type) | NONE / SHOOTING: DEATHMATCH / SHOOTING: CONQUEST / OTHER SHOOTING / NON-SHOOTING: PARKOUR / NON-SHOOTING: TRAINING / OTHER NON-SHOOTING / SHOOTING: BATTLE ROYALE / NON-SHOOTING: DEFENSE | Determine the type of mode. |