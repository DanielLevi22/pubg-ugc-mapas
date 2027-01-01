# Peeks do NIXZYEE (vídeo indicado pelo usuário)

Fonte: "PUBG Peeking Guide by TPPKING VP_NIXZYEE", 2026-09-06, 14:28, PUBG PC em terceira pessoa (TPP): https://youtu.be/ZS9M1Y4IN20
O usuário considera estas as técnicas mais importantes. São a base da estação de Peek.

**A versão para jogadores é [docs/peeks.md](../../../../docs/peeks.md)**, que também vai para o site. Mudou uma tecla ou um tempo aqui, mude lá.

**Como foi obtido:** 1ª leitura em 2026-12-30 (transcrição automática e teclas de 2,5 min). 2ª leitura em 2027-01-01: vídeo inteiro, teclas a 60 quadros/s, imagem a cada 0,1 s, ícone de postura do jogo (em pé/agachado) nos trechos-chave, descrição e 207 dos 216 comentários. A 2ª corrigiu:
- o nome: o título na tela é **CDE CAQ SPECIAL**; a legenda automática ouviu "CDC CAQ";
- o **bad boy estava invertido**: ele aparece em pé no A+C → Q e se esconde agachado no D+C → E;
- na **escopeta pela direita**, o C vem com o tiro, no fim da saída (435–440 s). O D → C → E anotado antes era a demonstração sem mira (403 s);
- a mira fica aberta atrás da cobertura no AD, CDE CAQ e bad boy.

**Os tempos não são meta** (usuário, 2027-01-01: o vídeo não mostra a realidade do tempo). Dependem do teclado, da arma e da prática dele. Valem só para comparar rápido e lento; o que se ensina é a ordem, o corpo e quanto ele se expõe.

**Desenhos:** `scripts/desenha_peeks.py docs/imagens/peeks` refaz as sequências do guia. São nossos; não pôr quadros do vídeo no repositório público. Mudou uma tecla, mude lá também.

## Sequências

`+` = juntas. O número é o tempo desde a primeira tecla. As teclas são toques curtos: D e A 100–250 ms, C 50–150 ms, E e Q 50–150 ms.

| Peek | Aparecer | Esconder | Ciclo | Vídeo |
|---|---|---|---|---|
| **AD** | segura A, toca D | soltar D volta sozinho (com SOCD) | não medido | 0:57 |
| **CDE CAQ** | D 0 → C 50 → E 100 | A 150–200 → C 200 → Q 250 | 0,42 s | 3:06 |
| **Escopeta, direita** | D 0 → E 200, mira e tiro em 400 | C com o tiro → A + C 500 | 0,8 s | 7:15 |
| **Escopeta, esquerda** | A + Q, por uns 0,45 s | mira e tiro com D + C, depois C | 0,8 s | 7:20 |
| **Tiro sem mira, esquerda** | Q + A, por 0,25–0,35 s, atirando | solta Q, D + C, depois C | 0,65 s | 7:50 |
| **Bad boy, 5 teclas** | A + C 0 → Q 50 (levanta) | D + C 100 → E 200 (agacha) | 0,40 s | 10:30 |
| **Bad boy, esquerda** | A + C → Q (levanta) | D + C (agacha, sem E) | 0,35 s | 11:05 |
| **Bad boy, direita** | A + C (levanta, sem Q) | D + C → E (agacha) | 0,45 s | 11:47 |
| **TPP clássico, direita** | D + C 0 → E 100 | A + C 200 | 0,45 s | 12:49 |

CDE CAQ e bad boy usam quase as mesmas teclas, mas a parte que **aparece** é oposta: no CDE CAQ começa em pé atrás de parede alta e sai no D/C/E (o C vem um instante depois do D, e o personagem não deve dobrar o joelho); no bad boy começa agachado atrás de muro baixo e sai no A+C/Q. Ele confirmou nos comentários que o CDE CAQ não é bad boy.

## Para que serve cada um

- **AD:** o mais fácil e, para ele, o mais importante. Ficar o mais colado possível à quina.
- **CDE CAQ:** o mais difícil. Surpreende quem está segurando o ângulo ou fazendo AD, com a mira já posta nele. Ele mesmo erra se não estiver aquecido.
- **Escopeta:** segurar o tiro sem mira antes de sair e apertar a mira (ADS) no meio, porque fecha o espalhamento. Atirar, cobrir, repetir. Pela esquerda é bem mais difícil.
- **Tiro sem mira, esquerda:** muita gente sai inteira por esse lado e morre. Soltar o Q assim que atirar. Melhor com submetralhadora.
- **Bad boy:** 5 teclas atrás de muro baixo e reto, subindo e descendo (visto no quadro de 11:00 e na fala "up and down"; antes estava anotado errado como quina de parede); 4 teclas quando a cobertura é inclinada (carro, terreno).
- **TPP clássico:** contra quem avança em você. Melhor com submetralhadora.
- **Peek para câmera (13:57):** expõe o corpo todo; ele diz para nem aprender.

## Regras que valem para todos

1. Mostrar o mínimo do corpo com a maior chance de acertar.
2. Olhar o **círculo amarelo** no centro: ele mostra onde a bala bate. Se estiver na parede, você está exposto atirando na parede.
3. As primeiras balas são as mais precisas; são elas que têm de acertar.

## FPP e TPP

O usuário joga FPP, mas quer cobrir **todos os modos** (2026-12-30). O vídeo só mostra TPP; a coluna FPP é dedução do Claude, a confirmar no jogo.

| Peek | TPP | FPP |
|---|---|---|
| AD, CDE CAQ, bad boy | sim | deve servir igual: são feitos mirando |
| Escopeta | sim | deve servir, mas sem ver o inimigo antes de sair |
| Tiro sem mira pela esquerda | sim | perde a vantagem: depende da câmera no ombro |
| TPP clássico | sim | não existe: vira lean peek com pré-mira |

Em TPP treina-se ver antes e sair na hora certa. Em FPP só se vê o que também pode ver você, então pesa mais a pré-mira e o tempo de reação: alvo em posição que o jogador não conhece antes de sair.

## Configurações que ele usa

- Agachar em **alternar**, não em segurar: segurando, o CDE CAQ fica errado para quem vê de fora.
- Settings > Gameplay > Function > **TPP Aim Camera Position = Latest Aim Shoulder**: o tiro sem mira sai no último ombro usado.
- Teclado magnético (Wooting): Q W E A S D C em 0,1 mm (resposta dele nos comentários) e rapid trigger no mínimo; ajuda no C, não é obrigatório. Perfil: `98882799879c9a771261ab955f328e66ae03`.
- Aperta o C com o polegar (comentários). Ninguém obteve resposta sobre os outros dedos.
- AD sem SOCD: alternar A D A D, "bem mais difícil" (comentários).
- Mouse na descrição: 800 DPI; 45 / 1.2 / 36 / 36 sem legenda (sensibilidades, provavelmente).
- O peek ruim do fim difere do bad boy porque a parte de baixo do corpo fica exposta, sem muro na frente (comentários).
- Opinião de um espectador que se diz ex-top 79 da Ásia: clássico e escopeta 10, CDE CAQ 8, bad boy 7, esquerda sem mira 2, AD 0. Só opinião.
- **SOCD:** segurando A, tocar D muda a direção em vez de parar o personagem. No vídeo ele só fala do A/D, mas o perfil tem dois pares: A/D e Q/E, *Last Input Priority*.
- Perfil inteiro lido no modo de teste do wootility.io (*Try out* → *My Profiles* → *Import Profile*), 2027-01-01; tabela em `docs/peeks.md`. Tachyon ligado.
- **Outras fontes a estudar** (achadas no YouTube, ainda não vistas): BadBoyy2k `oWeyxfg6eoM` (10:52, bad boy e hidepeek pelo autor), Fludd `SY9E6AqyBwQ` (14:03, dicas de peek de profissional), WackyJacky101 `epoRNI7W_Ig` (2:31, peek sem se expor), TGLTN `6epqmZ5lKqs` (5:19, atalho de teclas; o título fala em exploit, conferir se ainda vale e se é permitido).

**SOCD é permitido?** Sem confirmação. Nem as regras de conduta, nem o SUPER 6.0.0, nem o regulamento do PGS 2026 citam SOCD ou Snap Tap; proíbem macro de mouse e aparelho que dê vantagem injusta. O CS2 proibiu. O AD e o CDE CAQ também aparecem "bugados" para quem assiste, segundo ele. Não recomende ligar SOCD como se fosse liberado; o usuário decide.

## O que muda no mapa

- A exposição boa dura **0,15 a 0,35 s**. O Temporizador (#10, mínimo 1 s) não separa bom de ruim: serve só para quem esqueceu de voltar. Quem ensina é a **área funda** (saiu demais, dano na hora).
- Intervalo de Verificação da #6 em 0,1 s (o mínimo). Mesmo assim, uma saída de 0,15 s pode passar sem ser vista. Testar.
- Câmera: Visão da Câmera (Camera View) = **FPS and TPS**, trocando com B. Um mapa só cobre os dois modos.
- O editor não tem dispositivo de texto livre (o #49 só mostra dados de outros dispositivos), então a sequência de teclas fica fora do mapa: numa imagem de consulta.
