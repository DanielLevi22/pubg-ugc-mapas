# Plano do site

Ideia: um lugar único para **baixar os mapas** e **aprender a jogar e a criar**. Nada foi construído ainda.

## Princípio

O conteúdo mora neste repositório. O site só mostra o que está aqui: corrigir um guia ou lançar um mapa é alterar um arquivo, e o site se atualiza.

## Etapas

| Etapa | O que entrega | Precisa de servidor? |
|---|---|---|
| **1. Vitrine** | Mapas com imagens e download, passo a passo para instalar, guias desta pasta | não |
| **2. Aulas interativas** | Teclado animado mostrando cada peek em câmera lenta; treino de teclas que compara o seu tempo com o do vídeo | não |
| **3. Comunidade** | Conta, progresso, comentários, mapas enviados por outras pessoas | sim |

A etapa 3 só vale a pena se houver público. Ela traz custo, moderação e cuidado com dados pessoais.

## Páginas da etapa 1

- **Início**: o que é e três botões: jogar, treinar, criar.
- **Mapas**: um cartão por mapa e uma página com planta, rotas e download de 3, 5 e 7 rodadas.
- **Treinar**: o que treinar e peeks.
- **Criar**: como fazer um mapa.
- **Ajuda**: instalação e problemas comuns.

## Tecnologia sugerida

Site estático em **Astro**, publicado de graça no **GitHub Pages**. Lê os guias em Markdown como estão, abre rápido no celular e aceita partes interativas na etapa 2.

## Regras da KRAFTON

Lidas em 30/12/2026: [política de mods](https://pubg.com/en/clause/pubg_mods_policy) e [guia de criação de conteúdo](https://pubg.com/en/clause/content_creation_guideline).

| Pode | Não pode |
|---|---|
| Distribuir os próprios mapas em qualquer plataforma | Vender mapa ou cobrar para acessar conteúdo com material do jogo |
| Anúncio comum ou pedido de doação na página, fora do mapa | Dar vantagem ou conteúdo exclusivo a quem doa |
| | Usar logotipo ou marca da empresa para promover os mapas |
| | Parecer oficial |
| | Publicar mapa derivado do de outra pessoa sem permissão |

Também é obrigatório **informar a versão do jogo** em que o mapa foi feito.

Consequências: nome e visual próprios, sem logotipo do PUBG; aviso de projeto de fã em todas as páginas; vídeo de terceiros só incorporado do YouTube, com crédito.

## Falta decidir

- Nome do site.
- Só português ou também inglês.
- Mesmo repositório (sugerido, numa pasta `site/`) ou outro.
