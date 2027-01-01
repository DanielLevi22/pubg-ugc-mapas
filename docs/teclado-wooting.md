# Como ver a configuração de um teclado Wooting pelo código

Jogadores que usam teclado Wooting costumam divulgar um **código de perfil**. Com ele você vê toda a configuração da pessoa no site oficial, de graça, **sem ter o teclado**.

Testado em 01/01/2027, no Chrome, com o Wootility 5.4.3. O site é em inglês.

## Passo a passo

1. Abra **[wootility.io](https://wootility.io/)**.
2. Se aparecer *Your window size is too small for Wootility*, clique em **Continue anyway** ou diminua o zoom com `Ctrl` e `-`.
3. Clique em **Try out Wootility**. É o modo de teste, com um teclado de mentira. Não clique em *Initialise a device*: esse é para quem tem o teclado ligado no computador.
4. No menu da esquerda, clique em **My Profiles**.
5. No alto, à direita, clique em **Import Profile**.
6. Cole o código no campo **Profile code** e clique em **Import**.
7. O perfil aparece no fim da página, em **Inactive profiles**, e já fica selecionado. Confira o nome no alto da tela.

Para treinar, use o código do NIXZYEE. O perfil se chama *NIX Profile*:

```
98882799879c9a771261ab955f328e66ae03
```

## Onde olhar cada coisa

Com o perfil selecionado, use o menu da esquerda:

| Menu | O que mostra |
|---|---|
| **Actuation Point** | Quanto a tecla precisa descer para acionar, em mm. O número fica no canto de cada tecla. Menor = mais sensível. |
| **Rapid Trigger** | Quanto a tecla precisa subir para soltar e descer para acionar de novo. Tecla sem número = desligado. |
| **Advanced Keys** | As teclas com função especial. O SOCD aparece aqui, com o nome *Snappy Tappy*. Clique no par, como A e D, para ver a regra. |
| **Remap** | Teclas trocadas de lugar. |
| **Quick Settings** | Resumo, e se o *Tachyon Mode* (resposta mais rápida) está ligado. |

Duas teclas com setas em volta formam um par de SOCD. ***Last Input Priority*** quer dizer que vale a última tecla apertada.

## Se não funcionar

- **O código não importa:** confira se copiou inteiro, sem espaço no começo ou no fim. O dono também pode ter apagado o perfil.
- **Códigos antigos:** podem ser de uma versão anterior do programa e não abrir mais.
- **Não use o wootabase.com para isso:** é um site da comunidade, e só mostra os perfis cadastrados nele. O do NIXZYEE não está lá.

## Se você tiver um Wooting

Com o teclado ligado, o caminho para importar é o mesmo, mas aí a mudança vale de verdade. Depois de importar, arraste o perfil para **Onboard profiles** para gravar no teclado. Esta parte segue o que o site explica; nós só testamos o modo sem teclado.

Antes de copiar o perfil de alguém, leia o [aviso sobre SOCD](peeks.md#ad). A configuração do NIXZYEE já está resumida no [guia dos peeks](peeks.md#configuração-do-nixzyee).
