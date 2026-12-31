# Mapa de treino de recuo: ficha de montagem

> Existe uma versão pronta, `recuo-v2.pugc` (a `recuo.pugc` é a primeira tentativa), gerada por `gerar_mapa.py`. Diferenças em relação a esta ficha: plataforma suspensa a 80 m, muros de 3,3 m a 15 m do centro, equipes em modo Sequential e vaso (Pot) no botão de zerar. Use as seções 5 e 7 para conferir ou corrigir no editor.

**Objetivo:** controlar o recuo de Beryl, AUG, Mk12 e Dragunov a 25, 50, 75 e 100 m, comparando punhos.
**Área:** 26 × 114 m. **Dispositivos:** 25. **Jogadores:** 1 (a pontuação é da equipe).

![Planta](02-planta.png)

## 1. Configurações da partida

`P` > Configurações

| Campo | Valor |
|---|---|
| Método de Atribuição de Equipes (Team Assignment Method) | Host Assignment, e coloque-se na equipe 1 |
| Contagem de Equipes (Team Count) | 2 |
| Contagem de Rodadas (Round Count) | 1 |
| Pontuação Alvo (Target Score) | 9999 |
| Limite de Tempo (Time Limit) | 3600 |
| Tempo de Aquecimento (Warm-up Time) | 5 |
| Usar Ressurgimento (Use Respawn) | Sim |
| Tempo para Gerar Novamente (Respawn Time) | 1 |
| Usar Nocaute (Use DBNO) | Não |
| Usar Caixas de Jogador Morto (Use Deathboxes) | Não |

## 2. Posições

Escolha um terreno plano. O **ponto zero** é o centro da linha de tiro. "Lado" é a distância para a esquerda (−) ou direita (+); "frente" é a distância para os alvos (+) ou para trás (−). Tudo em metros.

**Como medir sem régua:** coloque uma Área de Acionamento (Trigger Area) no ponto zero, formato Sphere, raio 2500, 5000, 7500 e 10000. A borda da esfera, na direção reta para a frente, marca 25, 50, 75 e 100 m. Apague-a depois.

| Objeto | Lado | Frente | Tamanho |
|---|---|---|---|
| 5 muretas | −10, −5, 0, +5, +10 | 0 | 4,2 m × 1 m de altura |
| Parede da raia 1 | −10 | 27 | 4,4 × 3 m |
| Parede da raia 2 | −5 | 52 | 4,4 × 3 m |
| Parede da raia 3 | 0 | 77 | 4,4 × 3 m |
| Parede da raia 4 | +5 | 102 | 4,4 × 3 m |
| Parede da raia 5 | +10 | 52 | 4,4 × 3 m |
| Mesa dos punhos | +8,5 | −6 | 8,4 m × 0,9 m de altura |
| Muros laterais (opcional) | −13 e +13 | 0 a 105 | 1,2 m de altura |

Prefira parede lisa e clara, para enxergar as marcas dos tiros.

## 3. Dispositivos

| Apelido | Dispositivo | Lado | Frente | Campos |
|---|---|---|---|---|
| `SPAWN` | Surgimento de Jogador (Player Spawn) | 0 | −2,5 | Alvo = Selected Team, equipe 1; Local-padrão = Sim |
| `KIT_BERYL` | Fornecimento de Itens (Item Provide) | −10 | −8 | ver seção 4 |
| `KIT_AUG` | Fornecimento de Itens | −7 | −8 | ver seção 4 |
| `KIT_MK12` | Fornecimento de Itens | −4 | −8 | ver seção 4 |
| `KIT_DRAG` | Fornecimento de Itens | −1 | −8 | ver seção 4 |
| `BT_BERYL` | Interação (Interaction) | −10 | −6 | Duração = 0; Objeto = Controller |
| `BT_AUG` | Interação | −7 | −6 | igual |
| `BT_MK12` | Interação | −4 | −6 | igual |
| `BT_DRAG` | Interação | −1 | −6 | igual |
| `BT_ZERAR` | Interação | +2 | −6 | Duração = 0; Objeto = Generator, para diferenciar |
| `ALVO_25` | Acionamento de Dano (Damage Trigger) | −10 | 25 | Objeto = RangeTarget1; Usar Dano Pontual = Sim |
| `ALVO_50` | Acionamento de Dano | −5 | 50 | igual |
| `ALVO_75` | Acionamento de Dano | 0 | 75 | igual |
| `ALVO_100` | Acionamento de Dano | +5 | 100 | igual |
| `PONTOS` | Gerenciamento de Pontuação (Score Manager) | +4 | −8 | Pontuação = 1; Alvo = Activating Team |
| `BOT_50` | Geração de Jogador de IA (AI Player Spawn) | +10 | 50 | Comportamento = None; Gerar na Localização = Sim; Pose = Stand; Equipe = 2; Máximo de Gerações = 1 |
| `INICIO` | Evento de Rodada (Round Event) | +6 | −8 | Round Start After Spawn; All Rounds |
| `ABATE` | Evento de Jogador (Player Event) | +8 | −8 | Alvo = Selected Team, equipe 1; Aciona ao Eliminar um Inimigo = Sim |
| `VOLTA` | Indicador de Tempo (Timer) | +10 | −8 | Intervalo = 1; Repetições = 1; Mostrar Widget = Não |
| `PUNHO_1` a `PUNHO_6` | Geração de Item (Item Spawn) | +5; 6,4; 7,8; 9,2; 10,6; 12 | −6, sobre a mesa | um item em cada; Primeira Geração = 0; Gerar Novamente = 1 |

Itens da bancada, em ordem: vertical (Foregrip), meio punho (Half Grip), leve (Lightweight), polegar (Thumb Grip), inclinado (Tilted Grip) e laser (Laser Pointer). O punho angular não aparece na lista de itens do editor que consultei (maio/2026). Se aparecer na sua tela, acrescente um `PUNHO_7`.

Deixe a Fase de Ativação de todos em Device Creation. O Evento de Rodada não tem esse campo.

## 4. Kits das armas

Nos quatro: Destinatário = Activating Player; Localização = Player Inventory; Ação de Inventário = Reset All; mochila nível 3; Arma Primária 1 com Usar Munição Infinita = Sim.

| Kit | Arma | Mira | Boca | Punho inicial | Carregador |
|---|---|---|---|---|---|
| `KIT_BERYL` | Beryl M762 | Red dot | Compensador AR | Vertical | Ampliado rápido AR |
| `KIT_AUG` | AUG | Red dot | Compensador AR | Vertical | Ampliado rápido AR |
| `KIT_MK12` | Mk12 | 3x | Compensador compatível | Vertical, se aceitar | Ampliado rápido compatível |
| `KIT_DRAG` | Dragunov | 3x | Compensador compatível | provavelmente não aceita punho | Ampliado rápido compatível |

Se o editor não oferecer um acessório para a arma, deixe o espaço vazio.

## 5. Ligações

| Origem | Gatilho | Destino | Ação |
|---|---|---|---|
| `SPAWN` | No Surgimento do Jogador (On Player Spawn) | `KIT_BERYL` | Fornecer Item (Provide Item) |
| `BT_BERYL` | Ao Terminar a Interação (On Finish Interact) | `KIT_BERYL` | Fornecer Item |
| `BT_AUG` | Ao Terminar a Interação | `KIT_AUG` | Fornecer Item |
| `BT_MK12` | Ao Terminar a Interação | `KIT_MK12` | Fornecer Item |
| `BT_DRAG` | Ao Terminar a Interação | `KIT_DRAG` | Fornecer Item |
| `BT_ZERAR` | Ao Terminar a Interação | `PONTOS` | Redefinir Pontuação (Reset Score) |
| `ALVO_25`, `50`, `75`, `100` (uma ligação cada) | Ao Receber Dano (On Damaged) | `PONTOS` | Alterar Pontuação (Change Score) |
| `INICIO` | Quando a Condição for Atendida (On Condition Met) | `BOT_50` | Gerar Jogador de IA (Spawn AI Player) |
| `ABATE` | Quando a Condição for Atendida | `VOLTA` | Iniciar Indicador de Tempo (Start Timer) |
| `VOLTA` | Ao Atingir o Tempo (On Time Reached) | `BOT_50` | Gerar Jogador de IA |

## 6. Ordem de montagem

O editor não tem Desfazer: salve com um nome novo ao fim de cada etapa (`recuo-1`, `recuo-2`...).

1. **Nascer armado.** Configurações, `SPAWN`, `KIT_BERYL` e a primeira ligação. Play. *Esperado:* você nasce com a Beryl e a munição não acaba.
2. **Um alvo.** Mureta e parede da raia 1, `ALVO_25`, `PONTOS`. *Esperado:* cada acerto soma 1.
3. **Bot.** Parede da raia 5, `INICIO`, `BOT_50`, `ABATE`, `VOLTA`. *Esperado:* ele aparece, morre e volta em 1 segundo.
4. **Bancada.** Mesa e `PUNHO_1`. *Esperado:* o punho aparece, encaixa na Beryl e reaparece. Depois duplique para os outros cinco.
5. **Outras armas.** Os outros três kits, os cinco botões e as ligações. *Esperado:* cada botão troca a arma e o de zerar limpa os pontos.
6. **Completar.** Raias 2, 3 e 4 e muros laterais.

Trocar de arma pelo botão limpa a mochila e volta ao punho inicial. Escolha a arma primeiro e o punho depois.

## 7. A confirmar no jogo

| Dúvida | Se falhar |
|---|---|
| O bot volta com Máximo de Gerações = 1? | Aumente para 90 |
| O alvo conta cada bala? | Adicione dano de arma (Damage Gun) em Tipos de Dano Permitidos |
| O punho aparece sozinho na mesa? | Ligue `INICIO` → On Condition Met → `PUNHO_x` → Gerar Item (Spawn Item) |
| Qual RangeTarget tem o melhor tamanho? | Teste do 1 ao 7 na raia de 25 m |
| A esfera de medição fica visível no editor? | Meça com um marcador no mapa do jogo |
