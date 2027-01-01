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
| 0 | O Modo Treino grava replay? | **esperando.** Opção ligada às 10:20 de 2027-01-01; a sessão anterior começou às 09:52, com ela desligada. A entrada das 10:03 (MOD) também foi antes de ligar. Precisa entrar de novo. Busca na internet não respondeu se o treino grava |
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

## Próximos passos

1. Resolver o teste 0. Se o treino não gravar, tentar uma partida comum.
2. Testes 1 a 4, e atualizar `docs/peeks.md` com o resultado.
3. Imagens da estação 1 da progressão.
