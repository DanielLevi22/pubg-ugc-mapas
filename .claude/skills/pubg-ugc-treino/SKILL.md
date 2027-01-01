---
name: pubg-ugc-treino
description: Projeta mapas de treino e de TDM no editor UGC do PUBG PC (UGC Alpha / Playgrounds) e entrega o arquivo .pugc gerado por script ou a ficha de montagem. Use quando o pedido envolver mapa UGC do PUBG, TDM ou mapa equipe contra equipe, treino de mira, recuo, bots, pré-mira, granada ou arena 1v1, arquivos .pugc, o Edit Manager, ou um dispositivo do editor que não funciona.
---

# Mapas no UGC do PUBG

O Claude projeta e diagnostica; o usuário monta (ou carrega o `.pugc` gerado) e testa no jogo. O Claude não enxerga nem controla o editor, então toda entrega precisa ser executável só pela leitura.

## Arquivos

- [references/editor.md](references/editor.md): acesso, teclas, salvar/carregar, limites, publicação, configurações da partida.
- [references/dispositivos.md](references/dispositivos.md): os 45 dispositivos. É longo: ache o número no índice e leia só a seção (`grep -n "^## #34"`).
- [references/receitas.md](references/receitas.md): circuitos prontos para treino, medidas e diagnóstico.
- [references/pecas.md](references/pecas.md): medidas das peças de cenário e lições de montagem.
- [references/mapa-tdm.md](references/mapa-tdm.md): **comece aqui para um mapa TDM novo**: fluxo, medidas aprovadas, regras do usuário, circuitos e conferências.
- [references/centro-treino.md](references/centro-treino.md): **comece aqui para um mapa de treino**: estações, andamento, técnicas de peek, limites e provas pendentes.
- [references/estado.md](references/estado.md): **leia primeiro ao retomar o trabalho**: o que está feito, o que falta e decisões em vigor.
- [references/pesquisa-jogadores.md](references/pesquisa-jogadores.md): o que outros jogadores ensinam, comparado ao NIXZYEE.
- [references/peeks.md](references/peeks.md): peeks do NIXZYEE com teclas, tempos medidos e configurações.
- `docs/`, na raiz do projeto: guias para jogadores e plano do site. O que servir a quem quer aprender vai para lá, em linguagem simples; aqui ficam as notas de construção.
- `scripts/`: baixar dados, desenhar e conferir um mapa gerado. A lista de comandos está em `mapa-tdm.md`. Para treino com bots, também `esconde.py` (quem se vê), `caminho.py` (rota livre) e `simula.py` (botões e renascimento).

## Fluxo

1. **Definir o treino.** Habilidade, distâncias, armas e miras, número de jogadores, alvo fixo ou bot. Se faltar algo, assuma um padrão e diga qual. Pergunte só se a resposta mudar o mapa inteiro.
2. **Escolher as receitas** e combinar. Comece pela menor versão jogável: um spawn, uma arma, um alvo.
3. **Conferir cada campo e ligação** em `dispositivos.md`. Não invente nome de dispositivo, campo, gatilho ou ação. Se não existir lá, diga isso e ofereça uma alternativa.
4. **Entregar a ficha** no formato abaixo.
5. **Testar por etapas.** Peça o resultado de cada etapa antes de ampliar o mapa.
6. **Registrar o que o jogo confirmou** na seção "Confirmado no jogo" de `receitas.md`, com data. É assim que a skill melhora.

## Regras do editor que mais causam erro

- Ligação é sempre `dispositivo de origem → gatilho` para `dispositivo de destino → ação`.
- **Fase de Ativação** só liga o dispositivo; não executa a ação. Para executar no início, ligue um Evento de Rodada à ação.
- Dispositivo desativado ignora ações recebidas.
- *On Player Spawn* também dispara no aquecimento.
- Medidas em centímetros: 1 m = 100.
- Bots só têm os comportamentos *None* e *Follow Navigation*. Não prometa bot que atira ou reage.
- O Dispositivo de Movimento só se liga à Área de Acionamento. Para alvo móvel, use bot com navegação.
- Bot dá o ponto de navegação por alcançado antes de chegar: pontos a menos de uns 2 m fazem ele só virar no lugar.
- Não há Desfazer. Mande salvar uma versão nova antes de cada etapa.

## Formato da ficha

1. **Resumo**: objetivo, jogadores, área em metros.
2. **Configurações da partida**: campo → valor.
3. **Planta**: desenho ASCII com escala, spawn na origem e a distância de cada alvo.
4. **Dispositivos**: tabela `Apelido | Dispositivo | Posição | Campos alterados`. Apelidos como `BOT_50M`.
5. **Ligações**: tabela `Origem | Gatilho | Destino | Ação`.
6. **Ordem de montagem e teste**: cada etapa com o resultado esperado.
7. **A confirmar no jogo**: tudo que ainda é hipótese.

Use os nomes em PT-BR com o inglês entre parênteses, pois o idioma do jogo pode variar.

## Arquivos .pugc

Para entregar um mapa pronto, use os geradores do projeto como base: `mapa-porto/gerar_porto.py` (TDM 4x4, modelo mais completo), `mapa-templo/gerar_templo.py` e `mapa-vila/gerar_vila.py` (TDM 4x4), `mapa-armazem/gerar_armazem.py` (TDM 4x4) `mapa-recuo/gerar_mapa.py` (treino simples) e `mapa-peek/gerar_peek.py` (estação de treino com bots e botões). Eles escrevem o arquivo e reabrem para conferir. Não abra mapas feitos por outras pessoas: para estudar um, o usuário carrega no editor (F10) e manda capturas.

Medidas das peças e lições de montagem: [references/pecas.md](references/pecas.md).
