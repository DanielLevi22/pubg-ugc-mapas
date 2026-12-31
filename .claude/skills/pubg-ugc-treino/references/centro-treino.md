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
| 1 | **Peek** | sair, atirar e voltar | ideia | imagem da estação |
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

- [ ] **Bot aparece?** No primeiro teste, com Máximo de Gerações = 1, não apareceu. Testar com valor maior e `Fill Test Players` desligado. Mapas de terceiros têm bots, então o editor permite.
- [ ] **Bot anda** entre dois pontos (receita 5) e renasce (receita 4).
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
| P2 | parede reta, saindo pela esquerda | 10–15 m | tiro sem mira pela esquerda |
| P3 | porta de sala | 5 m | escopeta, direita e esquerda |
| P4 | parede reta, com mira 3x | 50 m | CDC CAQ, bad boy de 5 teclas |
| P5 | carro ou cobertura inclinada | 40 m | bad boy de 4 teclas |

As distâncias são palpite do Claude; o vídeo não dá números. Ordem de aprendizado sugerida: TPP clássico, bad boy, tiro sem mira pela esquerda, escopeta, CDC CAQ. O AD entra conforme o teclado.

**Punição, em duas áreas (#6) fora da cobertura:**

- *Área curta*, colada na quina: tolera até 1 s. On Enter → #10 Start Timer; On Exit → #10 Stop Timer; #10 On Time Reached → #17 Damage Player.
- *Área funda*, um passo além: saiu demais, dano na hora. On Enter → #17 Damage Player. É ela que ensina, porque um peek bom dura 0,15 a 0,35 s e o temporizador só conta a partir de 1 s.

Começar com dano 25 e profundidade da área curta de 60 cm; são palpites para ajustar no jogo.

**FPP e TPP:** os mesmos postos servem aos dois. Em P1 e P2, o alvo precisa variar de posição, senão o TPP decora e o FPP não treina reação. Ver a tabela em [peeks.md](peeks.md).

**Ordem de teste:**

1. P1 com alvo fixo #19 e placar (receita 3).
2. P1 com as duas áreas coloridas visíveis e a punição.
3. Bot parado no lugar do alvo; depois andando.
4. Bot em posição aleatória (receita 6).
5. Copiar para P2 a P5.

Se os bots falharem, a estação continua útil com alvos fixos.

## Ideias guardadas

- Rotina diária de 15 a 20 minutos passando pelas estações.
- Repetir a mesma quina muda pouco o treino: variar altura e lado a cada tentativa.
