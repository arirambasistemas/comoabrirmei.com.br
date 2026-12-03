# comoabrirmei.com.br

Portal de orientação para MEI (Microempreendedor Individual). Site estático gerado por Python, sem dependências externas.

## Como gerar

```bash
python3 build.py            # gera dist/ (versão final, links limpos: /como-abrir-mei/)
python3 build.py --preview  # gera preview/ (links terminam em index.html, abre direto no navegador)
python3 tools/check.py dist # confere links, âncoras, títulos e descrições
```

Publique o conteúdo de `dist/` na raiz da hospedagem, ou use o deploy automático no GitHub Pages.

## Deploy no GitHub Pages

O projeto já está configurado com **GitHub Actions** (`.github/workflows/deploy.yml`):

1. No repositório no GitHub, vá em **Settings** > **Pages**.
2. Em **Build and deployment** > **Source**, selecione **GitHub Actions**.
3. Em **Custom domain**, configure `comoabrirmei.com.br` (o arquivo `CNAME` e `.nojekyll` são gerados automaticamente pelo `build.py` em `dist/`).
4. A cada `push` na branch `main`, o workflow compila o site, executa o verificador de integridade (`tools/check.py dist`) e publica automaticamente.

## Estrutura

- `pages.py`: lista de páginas (slug, título, descrição, tipo, fontes oficiais).
- `content/*.html`: corpo de cada página. Links internos usam `href="@slug#ancora"`.
- `parts/style.css` e `parts/app.js`: visual e scripts, copiados para `assets/`.
- `build.py`: monta cabeçalho, rodapé, SEO (JSON-LD, canonical, Open Graph), `sitemap.xml`, `robots.txt` e `404.html`.
- `brand/`: identidade visual (logo, favicons, ícones, imagem de compartilhamento e prancha). O `build.py` copia `brand/favicon/` para a raiz do site e embute em cada página só os ícones de `brand/icones/sprite.svg` que ela usa. Veja `brand/LEIAME.md`.
- `tools/`: verificações de qualidade (links, estouro de largura, teste de JavaScript, capturas de tela com Chrome headless).

## Antes de ativar anúncios ou estatísticas

1. Criar a caixa `contato@comoabrirmei.com.br`.
2. Incluir aviso de cookies e atualizar `content/politica-de-privacidade.html`.
3. Hoje a política diz que o site não usa cookies, anúncios nem análise de acesso.

## Manutenção dos números

- Valores de 2027 (salário mínimo, DAS, limite de R$ 110 mil): revisar após o decreto do salário mínimo, em dezembro.
- Nota fiscal em 2027: regra pelo Decreto 13.140/2026 e Res. CGSN 195/2026; há projeto de lei pendente.
- Pix MEI: confirmar se já foi lançado.
- Ao mudar `UPDATED_ISO` e `UPDATED_TXT` em `build.py`, todas as páginas mostram a nova data.
