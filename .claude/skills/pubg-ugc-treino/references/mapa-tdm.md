# Guia: criar um mapa TDM novo

Aprendido no Armazém (v1 a v6), no Templo (v1 a v3), na Vila (com passarela) e no Porto. Templo, Vila e Porto foram aprovados pelo usuário em 2026-12-30. O Porto é o melhor modelo para copiar: saiu certo na primeira versão, com gerador e imagens no mesmo processo.

## Fluxo que funcionou

1. **Tema e três rotas**: perto, média e longa distância. Cada rota pede um jeito de jogar.
2. **Protótipo em imagem antes de entregar o `.pugc`**, com as malhas reais das peças. O jeito que funcionou melhor:
   1. `baixar.py` sem números traz o catálogo; escolha umas 60 peças do tema por nome, baixe e veja a cor em `icones.py`.
   2. `corte.py` mostra as portas dos prédios. O do centro precisa de porta nos quatro lados.
   3. Escreva o gerador na pasta temporária (passo 4) e gere o `.pugc` de rascunho ali.
   4. Rode `anda.py`, `alto.py` e `valida.py` no rascunho e corrija antes de mostrar.
   5. `colorida.py` com um `vistas.json` (modelo: `mapa-porto/vistas.json`) faz as vistas e a planta com as rotas. Olhe cada imagem.
   6. Copie só as imagens para `mapa-NOME/prototipo-*.png`: visão geral, centro por dentro, cada rota na altura dos olhos, o que se vê do ponto alto, e a planta.
   7. Entregue com a tabela das rotas, as alturas, os testes e a pergunta: monto assim ou muda algo?

   Sem tema definido pelo usuário, escolha um bem diferente dos existentes e diga qual foi. Mostre a **altura** no protótipo: a planta vista de cima escondeu que a ponte tinha 2,9 m, e isso custou uma versão.
3. **Aprovação do usuário**.
4. **Gerador**: copie `mapa-porto/gerar_porto.py` e troque só o trecho de `# --- chão e muros` até `# --- bases com as mesas`, além de `NOME`, `MX`, `MY`, `LUZES` e o nome do arquivo. O resto (bases, armas, kit, placar, troca de lado, empacotamento) serve igual.
5. **Conferências** da seção abaixo, todas, em cada versão.
6. **Teste no jogo** pelo usuário, com prints. Registre o resultado em `receitas.md`.
7. Versão nova recebe número. Quando o usuário aprovar, tire o número e apague as antigas a pedido dele.
8. **Publicar**, só quando o usuário pedir: troque os protótipos por `00-planta.png`, `01-geral.png`..., guarde o `vistas.json`, acrescente o mapa no README (lista, links de 3/5/7, seção com rotas, comando e pasta), confira se não há dado pessoal, commit sem Co-Authored-By e push. Depois apague a pasta temporária.

## Medidas aprovadas (4x4)

| Item | Valor | Por quê |
|---|---|---|
| Área | cerca de 109 x 76 m | |
| Base até o centro | 58 a 66 m andando | 45 a 51 m ficou apertado; 65 a 71 m, longe demais |
| Muro de cobertura | 1,2 m | atira por cima em pé, esconde agachado; 2,5 m foi reprovado |
| Piso elevado | pode, se o lado adversário tiver cobertura contra quem está em cima | a ponte de 2,9 m foi reprovada porque deixava todo o lado adversário descoberto, não por ser ponte (esclarecido em 2026-12-30) |
| Muro externo | 4,7 m; 6,5 m atrás das bases | ninguém escala nem pelo teto da base |
| Biombo na porta da base | 3 m | impede tiro em quem renasce |

## Desenho que melhora o jogo

- **Espelhe em x** (`esp`): as duas equipes têm o mesmo caminho e a mesma cobertura.
- **Prédio fechado no centro**, com porta nos quatro lados: tapa a visão de base a base e cria luta de perto. Dentro, caixas de 1,2 m e **um bloqueio de 3 m no meio**, porque portas alinhadas viram linha de tiro entre as bases.
- Ponto alto: quem está em cima atira por cima de muro de 1,2 m. Embaixo, ponha prédios, telhados ou bloqueios altos no caminho do adversário, e confira com `anda.py` quanto do mapa se vê lá de cima.
- Escada: a peça 14020 tem o primeiro degrau alto demais. Use dois lances de 1,3 m com o alicerce enterrado, como na Vila; confira com `anda.py` se dá para subir.
- Peça com escada própria (guindaste 10074, torres) pode levar a 26 m de altura. Erga sobre blocos (16046) ou deixe fora do muro, e confira a altura máxima alcançável.
- Peças que não podem ser espelhadas (casas) mudam o caminho de um lado: no Porto deu 63 e 70 m até o centro. Meça para as duas equipes.
- Muros baixos não tapam a visão. Quem tapa são os prédios, então distribua-os pelo mapa.
- Baixar uma construção grande também abre linhas de visão. Meça de novo depois de cada mudança de altura.
- Cor identifica o **lado do mapa**, não a equipe, porque as bases trocam a cada rodada.
- O editor não pinta peças. Escolha pela cor real do ícone oficial (`icones.py`).
- Baixe um prédio enterrando o alicerce (z menor) em vez de achatar a escala z, que encolhe portas e colunas.

## Regras padrão do usuário

- 2 equipes, 4x4, 40 abates, 600 s, renasce em 3 s com 3 s de proteção, sem derrubado e sem fogo amigo, caixa de loot por 30 s.
- Arquivos separados de 3, 5 e 7 rodadas. O usuário relatou que mudar as rodadas pelo jogo não funciona.
- Cada equipe renasce só na própria base, e as bases trocam a cada rodada.
- Kit: AUG (red dot) e Mk12 (mira 6x) montadas, 2 primeiros socorros, 1 analgésico, 1 energético, 1 granada, 1 flash, mochila 3, colete 2 e capacete 2. Sem kit médico.
- Mesas com todas as armas e acessórios; sem cura, colete 3 ou capacete 3. Botão ao lado entrega a arma montada (compensador, pente estendido rápido, punho vertical, coronha onde couber).
- Sem M249 no centro. Munição sem fim, mas o pente esvazia e recarrega.

## Circuitos

| Função | Ligação |
|---|---|
| Kit ao renascer | #2 `TriggerPlayerSpawnInDevice` → #12 `ActionProvideItem` (`AllClear`, ActivatingPlayer) |
| Placar | #3 `TriggerEvent` → #1 `ChangePointEvent` |
| Itens nas mesas | #9 início da rodada e #2 → #10 `StartTimer` → #11 `ActionSpawnItem`. Só ativar o #11 não coloca o item. Até 100 ações por dispositivo: um #10 por grupo de 90 |
| Repor as mesas | #18 botão → outro #10 → #11 |
| Arma montada | #18 `OnFinishInteract` → #12 com `PreserveInventory`; o #11 só entrega arma sem acessório |
| Troca de lado | #9 com `SpecificRound` ativa e desativa os #2 `NORMAL` e `TROCA` e zera os pontos |
| Munição | `bInfiniteAmmo` falso, `bReloadWithoutAnyAmmo` verdadeiro |

## Conferências

As ferramentas ficam em `../scripts`. Use uma pasta temporária para os dados e apague no fim.

```bash
cd .claude/skills/pubg-ugc-treino/scripts
python baixar.py PASTA 10439 12073 ...                      # catálogo, malhas e ícones das peças usadas
python icones.py PASTA folha.png 10439 12073 ...            # escolher peça pela cor real
python vista.py  PASTA MAPA.pugc GERADOR.py planta.png planta -33,19,3.2,0,1,4
python valida.py PASTA MAPA.pugc GERADOR.py                 # campos, itens e ligações: erros []
python lado.py   PASTA MAPA.pugc GERADOR.py                 # troca de lado: 30 de 30
python pisca.py  PASTA MAPA.pugc GERADOR.py                 # textura piscando
python anda.py   PASTA MAPA.pugc GERADOR.py ponte:0,25,0.57 # caminhos, fuga, visão e linhas de tiro
python alto.py   PASTA MAPA.pugc GERADOR.py -7.8,7.8,-25.2,-22.8,2.68  # ponto alto: quem sobe, quanto acerta, cobertura embaixo
python esconde.py PASTA MAPA.pugc GERADOR.py VISTAS.json                # treino: bots visíveis escondido e saindo
python colorida.py PASTA MAPA.pugc GERADOR.py VISTAS.json SAIDA        # imagens coloridas e planta com rotas
```

`corte.py PASTA ID [z0 z1 célula]` desenha a planta de uma peça, para achar portas e paredes de um prédio.

Referência da Vila (`mapa-vila/gerar_vila.py`, com passarela a 2,6 m, aprovada pelo usuário): 0 linha saída-saída, visão mediana do chão 12%, 63 e 64 m até o mercado, 73 m até a passarela, 80 m até a feira e 83 m até a avenida. Da passarela se acerta 25% do chão de um lado e 34% do outro, com cobertura a 2,4 m (mediana) e 8,5 m no pior ponto.

Referência do Porto (`mapa-porto/gerar_porto.py`, aprovado pelo usuário): 0 linha saída-saída, visão mediana do chão 11%, plataforma a 2,68 m com 25 a 28% do chão exposto e cobertura a 1,7 m (mediana) e 6 m no pior ponto.

Referência do Templo oficial: nenhum spawn preso, fuga 0, 1 linha de tiro saída-saída em 625, visão mediana do chão perto de 28%, ponte 41%, torre 38%.

As vistas mostram forma e posição, não textura nem luz do jogo. Só o teste no jogo confirma colisão, iluminação e munição.

## Ainda a confirmar no jogo

- Pente esvazia e recarrega sem bala no inventário.
- Mesas cheias e lado trocado na segunda rodada.
- Força das luzes #33 (`intensity` 5000, alcance de 8 a 12 m).
