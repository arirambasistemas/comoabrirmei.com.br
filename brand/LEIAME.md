# Identidade visual — como abrir mei

Pacote para o site https://comoabrirmei.com.br/

## Neste repositório

Esta pasta (`brand/`) é a fonte da identidade visual e **o `build.py` já usa ela**:

- `brand/favicon/*` (menos `.html` e `.md`) é copiado para a **raiz** do `dist/`, e as tags de ícone, manifest e Open Graph são geradas no `<head>` de todas as páginas.
- `brand/icones/sprite.svg` fornece os ícones: cada página recebe, embutidos, só os símbolos que usa (`<use href="#icone-abrir-mei"/>`) mais a marca (`#icone-marca`).
- Para trocar um ícone ou o favicon, substitua o arquivo aqui e rode `python3 build.py`. Não é preciso colar nada à mão.

As seções abaixo valem para usar o pacote **fora** deste projeto.

## O que tem aqui

| Pasta | Conteúdo |
|---|---|
| `prancha-da-marca.png` | Visão geral: logos, conceito, cores, fontes, favicons, ícones e regras de uso |
| `logo/` | Logo horizontal e vertical (claro, escuro, monocromática), logotipo só texto, símbolo. SVG em `logo/`, PNG em `logo/png/` |
| `favicon/` | Todos os favicons e ícones de app, `site.webmanifest`, imagem de compartilhamento `og-image.png` e o trecho de `<head>` pronto |
| `icones/` | 18 ícones temáticos: `svg/` (um por arquivo), `png/` (256 px) e `sprite.svg` |

Nas SVGs de logo o texto já está convertido em curvas, então não precisa instalar fonte nenhuma.

## Instalar os favicons

1. Suba **todos os arquivos da pasta `favicon/`** (menos `COLE-NO-HEAD.html`) para a **raiz** do site, ao lado do `index.html`.
2. Abra `favicon/COLE-NO-HEAD.html`, copie as linhas e cole dentro do `<head>` de todas as páginas (ou do template).
3. Apague o `<link rel="icon" href="data:image/svg+xml,...">` provisório que existe hoje no site.
4. Dica: favicon fica em cache. Se não mudar na hora, force a atualização com Ctrl+Shift+R ou abra o site numa aba anônima.

## Usar os ícones no site

Um por arquivo:

```html
<img src="/icones/svg/abrir-mei.svg" width="48" height="48" alt="">
```

Ou todos num arquivo só (sprite):

```html
<svg width="48" height="48" aria-hidden="true"><use href="/icones/sprite.svg#icone-abrir-mei"/></svg>
```

Se o ícone vier acompanhado de texto, deixe `alt=""`. Se estiver sozinho, descreva no `alt`.

Ícones disponíveis: abrir-mei, boleto, beneficios, prazos, clt-e-mei, profissionais-liberais, governo, duvidas, golpes, declaracao-anual, nota-fiscal, limite-de-faturamento, gratis, socio-funcionario, dar-baixa, conferido, portal, app-mei.

## Cores

| Nome | Hex | Uso |
|---|---|---|
| Azul | `#2142C8` | cor da marca, botões, "mei" |
| Marinho | `#101A3F` | texto, contornos, fundo escuro |
| Amarelo | `#FFE14D` | destaque, porta acesa, números |
| Azul claro | `#E6EEFF` | fundos de seção |
| Papel | `#FBFCFE` | fundo da página |
| Azul escuro | `#162E91` | hover |
| Cinza-azulado | `#465071` | texto de apoio |
| Alerta | `#C8202F` | golpes e erros |
| Confirmado | `#17724A` | tudo certo |

Essas cores são as mesmas variáveis que já existem no CSS do site.

## Fontes (Google Fonts, licença livre)

- **Gabarito** 800 e 900: logo e títulos
- **Atkinson Hyperlegible** 400 e 700: texto corrido

## Regras rápidas

- Área de respiro: metade da altura do selo em volta da logo.
- Tamanho mínimo: selo 16 px; logo horizontal 120 px de largura.
- Sobre fundo escuro use `logo-horizontal-fundo-escuro`; sobre azul ou amarelo, as monocromáticas.
- Não estique, não troque as cores, não coloque sobre foto sem base sólida.
