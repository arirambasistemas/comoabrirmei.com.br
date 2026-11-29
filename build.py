#!/usr/bin/env python3
"""Gera o site em várias páginas.

Uso:
  python3 build.py            -> dist/     (links limpos: /pagina/)
  python3 build.py --preview  -> preview/  (links terminam em index.html, para abrir sem servidor)
"""
import html as _html
import json
import pathlib
import re
import shutil
import sys

from pages import PAGES

ROOT = pathlib.Path(__file__).resolve().parent
PREVIEW = "--preview" in sys.argv
OUT = ROOT / ("preview" if PREVIEW else "dist")

SITE = "https://comoabrirmei.com.br"
BRAND = "comoabrirmei.com.br"
SUFFIX = " | comoabrirmei.com.br"
UPDATED_ISO = "2026-11-29"
UPDATED_TXT = "29 de novembro de 2026"
EMAIL = "contato@comoabrirmei.com.br"
CF_BEACON_TOKEN = "a0fe2d19b9cf46b7bb6888a02e9cfd8c"
CF_SNIPPET = (
    f"<!-- Cloudflare Web Analytics --><script type='module' "
    f"src='https://static.cloudflareinsights.com/beacon.min.js' "
    f"data-cf-beacon='{{\"token\": \"{CF_BEACON_TOKEN}\"}}'></script>"
    f"<!-- End Cloudflare Web Analytics -->"
) if not PREVIEW else ""

BY_SLUG = {p["slug"]: p for p in PAGES}
esc = _html.escape

# ------------------------------------------------------------------ dúvidas rápidas (página /duvidas/)
FAQ = [
    ("Preciso de contador para abrir o MEI?",
     "Não. A abertura é grátis e você mesmo faz no Portal do Empreendedor (gov.br/mei). Um contador ajuda se o negócio crescer, se você tiver dúvida sobre Imposto de Renda ou se precisar virar microempresa.",
     "como-abrir-mei"),
    ("O MEI pode ter sócio?",
     "Não. O MEI é uma empresa de uma pessoa só. Quem é sócio, administrador ou dono de outra empresa não pode ser MEI. Para ter sócio, é preciso outro tipo de empresa, como a microempresa.",
     "mei-pode-ter-socio"),
    ("Servidor público pode ser MEI?",
     "Servidores públicos federais não podem. Servidores estaduais e municipais devem consultar as regras do seu estado ou município antes de abrir.",
     None),
    ("Quantas atividades posso colocar no MEI?",
     "Uma atividade principal e até 15 extras, todas da lista oficial de ocupações permitidas.",
     "profissionais-liberais-mei"),
    ("Quantos empregados o MEI pode ter?",
     "Até 1 empregado, que ganhe o salário mínimo ou o piso da categoria. A partir de 2027, o limite sobe para 2 empregados.",
     "mei-pode-ter-funcionario"),
    ("Posso ser MEI e ter carteira assinada?",
     "Pode. Nenhuma lei proíbe. Você mantém os direitos do emprego, mas confira o seu contrato de trabalho e o risco para o seguro-desemprego.",
     "mei-e-clt"),
    ("Quem recebe Bolsa Família pode abrir MEI?",
     "Pode. Abrir o MEI não cancela o benefício. O que conta é a renda por pessoa da família, e a Regra de Proteção mantém metade do benefício por um tempo se a renda crescer.",
     None),
    ("Esqueci de pagar o boleto. E agora?",
     "Gere a guia atualizada no Portal do Empreendedor ou no app MEI e pague com multa e juros. Quanto antes, melhor: dívida parada vira cobrança do governo e pode travar crédito e benefícios.",
     "como-emitir-das-mei"),
    ("Como dou baixa no MEI e o que acontece com as dívidas?",
     "A baixa é grátis e feita no Portal do Empreendedor. Os boletos atrasados continuam como dívida depois da baixa e podem ser resolvidos pelo Portal do Simples Nacional ou pelo app MEI. Dívidas do boleto criadas até 13 de outubro de 2026 entram no perdão que começa em 2027.",
     "como-dar-baixa-no-mei"),
    ("O MEI precisa emitir nota fiscal?",
     "Para vender a empresas, sim. Para pessoas físicas, só se o cliente pedir em 2026, e a dispensa fica mantida a partir de 2027.",
     "nota-fiscal-mei"),
]

AVISO = (
    "      <p><strong>Atrasou o boleto?</strong></p>\n"
    "      <p>Gere a guia atualizada no Portal do Empreendedor ou no app MEI. O atraso gera multa e juros. "
    "Com o tempo, a dívida passa para a cobrança do governo, o seu CPF pode ficar com o nome sujo e fica mais difícil conseguir crédito. "
    "Depois de 12 meses sem pagar, você pode perder a proteção do INSS.</p>"
)

# ------------------------------------------------------------------ menu
NAV_MAIN = [
    ("como-abrir-mei", "Como abrir"),
    ("quanto-paga-mei", "Quanto paga"),
    ("direitos-do-mei", "Direitos"),
    ("prazos-do-mei", "Prazos"),
    ("mei-e-clt", "CLT e MEI"),
    ("profissionais-liberais-mei", "Profissionais liberais"),
    ("golpes-mei", "Golpes"),
]
NAV_MORE = [
    ("duvidas", "Dúvidas frequentes"),
    ("ajuda-do-governo-para-mei", "Ajuda do governo"),
    ("novidades-mei-2027", "Novidades de 2027"),
    ("glossario-mei", "Glossário"),
    ("desafios-do-mei", "Desafios do MEI"),
    ("sobre", "Sobre o site"),
    ("contato", "Contato"),
]

FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E"
           "%3Crect width='64' height='64' rx='14' fill='%232142C8'/%3E"
           "%3Ctext x='32' y='45' text-anchor='middle' font-family='Arial,sans-serif' font-weight='900' font-size='38' fill='%23FFE14D'%3Em%3C/text%3E%3C/svg%3E")

SPRITE = """<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false">
  <defs>
    <symbol id="i-abrir" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/><path d="M12 11v6M9 14h6"/></symbol>
    <symbol id="i-pagar" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M14.8 9.4c-.5-.9-1.5-1.4-2.8-1.4-1.6 0-2.7.8-2.7 2 0 1.3 1.1 1.7 2.7 2.1 1.6.4 2.8.8 2.8 2.1 0 1.2-1.1 2-2.8 2-1.3 0-2.4-.5-2.9-1.5"/><path d="M12 6.4v1.6M12 16v1.6"/></symbol>
    <symbol id="i-direitos" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l7 3v5c0 4.5-3 8.2-7 10-4-1.8-7-5.5-7-10V6z"/><path d="M9 12l2 2 4-4"/></symbol>
    <symbol id="i-prazos" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3.5" y="5" width="17" height="15" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4"/></symbol>
    <symbol id="i-governo" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 10l9-6 9 6"/><path d="M5.5 10v8M9.8 10v8M14.2 10v8M18.5 10v8M3 20.5h18"/></symbol>
    <symbol id="i-fake" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 4l9.5 16h-19z"/><path d="M12 10v4.5M12 17.3v.1"/></symbol>
    <symbol id="i-clt" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="7.5" width="18" height="12" rx="2"/><path d="M9 7.5V5.5a1.5 1.5 0 0 1 1.5-1.5h3A1.5 1.5 0 0 1 15 5.5v2"/><path d="M3 13h18"/><path d="M11 13h2v2h-2z"/></symbol>
    <symbol id="i-liberal" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="8" r="3.5"/><path d="M5 20c.6-3.6 3.2-5.5 7-5.5s6.4 1.9 7 5.5"/><path d="M12 14.5l-1.2 2.3 1.2 2 1.2-2z"/></symbol>
    <symbol id="i-duvida" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M9.6 9.4a2.5 2.5 0 0 1 4.8.9c0 1.7-2.4 2-2.4 3.5"/><path d="M12 17v.1"/></symbol>
  </defs>
</svg>"""


# ------------------------------------------------------------------ links
def rel(slug, depth, absolute=False):
    """Endereço da página `slug` visto de uma página com `depth` níveis de pasta."""
    if absolute and not PREVIEW:
        return "/" if slug == "home" else f"/{slug}/"
    up = "../" * depth
    base = up + ("" if slug == "home" else f"{slug}/")
    if PREVIEW:
        base += "index.html"
    return base or "./"


def asset(name, depth, absolute=False):
    if absolute and not PREVIEW:
        return f"/assets/{name}"
    return "../" * depth + f"assets/{name}"


def resolve_links(text, depth, absolute=False):
    def sub(m):
        slug, anchor = m.group(1), m.group(2) or ""
        assert slug in BY_SLUG, f"link para página inexistente: {slug}"
        return 'href="' + rel(slug, depth, absolute) + anchor + '"'
    return re.sub(r'href="@([a-z0-9-]+)(#[^"]*)?"', sub, text)


def depth_of(slug):
    return 0 if slug == "home" else 1


def canonical(slug):
    return SITE + "/" if slug == "home" else f"{SITE}/{slug}/"


def full_title(p):
    t = p["title"]
    if p["slug"] == "home" or BRAND in t:
        return t
    return t + SUFFIX if len(t) + len(SUFFIX) <= 72 else t


def slugify(s):
    s = re.sub(r"<[^>]+>", "", s).lower()
    for a, b in (("áàâãä", "a"), ("éèêë", "e"), ("íìîï", "i"), ("óòôõö", "o"), ("úùûü", "u"), ("ç", "c")):
        for ch in a:
            s = s.replace(ch, b)
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:48]


def crumbs_of(p):
    chain, cur = [], p
    while cur.get("parent"):
        cur = BY_SLUG[cur["parent"]]
        chain.append(cur)
    return list(reversed(chain))


# ------------------------------------------------------------------ peças
def nav_html(depth, p, absolute=False):
    active = p.get("nav")
    li = []
    for slug, label in NAV_MAIN:
        cur = ' aria-current="page"' if active == slug else ""
        cls = ' class="is-flag"' if slug == "golpes-mei" else ""
        li.append(f'        <li><a{cls} href="{rel(slug, depth, absolute)}"{cur}>{label}</a></li>')
    sub = []
    for slug, label in NAV_MORE:
        cur = ' aria-current="page"' if active == slug else ""
        sub.append(f'            <li><a href="{rel(slug, depth, absolute)}"{cur}>{label}</a></li>')
    on = " is-on" if any(active == s for s, _ in NAV_MORE) else ""
    more = (
        '        <li class="has-sub">\n'
        f'          <button class="sub-btn{on}" type="button" aria-expanded="false" aria-controls="sub-mais">Mais</button>\n'
        '          <ul id="sub-mais" class="submenu">\n' + "\n".join(sub) + "\n          </ul>\n        </li>"
    )
    cta = f'        <li><a class="nav-cta" href="{rel("como-abrir-mei", depth, absolute)}">Quero abrir</a></li>'
    return "\n".join(li) + "\n" + more + "\n" + cta


def header_html(depth, p, absolute=False):
    home = rel("home", depth, absolute)
    return f"""<a class="skip" href="#conteudo">Pular para o conteúdo</a>

<header class="top">
  <div class="wrap top-in">
    <a class="brand" href="{home}" aria-label="comoabrirmei.com.br, página inicial"><span>como abrir</span><b>mei</b></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav">Menu</button>
    <nav id="nav" aria-label="Seções do site">
      <ul>
{nav_html(depth, p, absolute)}
      </ul>
    </nav>
  </div>
</header>
"""


def footer_html(depth, absolute=False):
    r = lambda s: rel(s, depth, absolute)
    return f"""<footer>
  <div class="wrap foot">
    <div>
      <a class="brand" href="{r('home')}"><span>como abrir</span><b>mei</b></a>
      <p style="margin-top:14px">Guia independente sobre o Microempreendedor Individual. Este site não tem ligação com a Receita Federal, o governo federal, o INSS ou o Sebrae, e não cobra para abrir MEI.</p>
      <p>As informações são gerais e não substituem um contador. Leis e valores mudam: confirme sempre nos canais oficiais.</p>
    </div>
    <div>
      <h2>Guias</h2>
      <ul>
        <li><a href="{r('como-abrir-mei')}">Como abrir o MEI</a></li>
        <li><a href="{r('quanto-paga-mei')}">Quanto o MEI paga</a></li>
        <li><a href="{r('limite-de-faturamento-mei')}">Limite de faturamento</a></li>
        <li><a href="{r('direitos-do-mei')}">Direitos do MEI</a></li>
        <li><a href="{r('prazos-do-mei')}">Prazos e calendário</a></li>
        <li><a href="{r('mei-e-clt')}">CLT e MEI</a></li>
        <li><a href="{r('profissionais-liberais-mei')}">Profissionais liberais</a></li>
      </ul>
    </div>
    <div>
      <h2>Dúvidas e proteção</h2>
      <ul>
        <li><a href="{r('golpes-mei')}">Golpes contra o MEI</a></li>
        <li><a href="{r('como-emitir-das-mei')}">Como emitir o DAS</a></li>
        <li><a href="{r('declaracao-anual-mei')}">Declaração anual</a></li>
        <li><a href="{r('mei-pode-ter-socio')}">MEI pode ter sócio?</a></li>
        <li><a href="{r('mei-pode-ter-funcionario')}">MEI pode ter funcionário?</a></li>
        <li><a href="{r('como-dar-baixa-no-mei')}">Como dar baixa</a></li>
        <li><a href="{r('duvidas')}">Todas as dúvidas</a></li>
      </ul>
    </div>
    <div>
      <h2>O site</h2>
      <ul>
        <li><a href="{r('sobre')}">Sobre</a></li>
        <li><a href="{r('contato')}">Contato</a></li>
        <li><a href="{r('politica-de-privacidade')}">Política de privacidade</a></li>
        <li><a href="{r('fontes')}">Fontes</a></li>
      </ul>
      <h2 style="margin-top:18px">Canais oficiais</h2>
      <ul>
        <li><a href="https://www.gov.br/mei" target="_blank" rel="noopener">gov.br/mei</a></li>
        <li><a href="https://www.gov.br/receitafederal" target="_blank" rel="noopener">gov.br/receitafederal</a></li>
        <li><a href="https://www.sebrae.com.br" target="_blank" rel="noopener">sebrae.com.br</a></li>
      </ul>
      <p style="margin-top:16px" class="small"><span style="color:#B9C4E2">Atualizado em {UPDATED_TXT}.<br>© comoabrirmei.com.br</span></p>
    </div>
  </div>
</footer>
"""


def faq_html(items):
    out = []
    for q, a, *rest in items:
        link = ""
        if rest and rest[0]:
            link = f'<p><a href="@{rest[0]}">Ler a página completa</a></p>'
        out.append(f"        <details>\n          <summary>{esc(q)}</summary>\n          <p>{esc(a)}</p>\n          {link}\n        </details>")
    return "\n".join(out)


def faq_cols_html(items):
    half = (len(items) + 1) // 2
    cols = []
    for chunk in (items[:half], items[half:]):
        cols.append('      <div class="faq-col">\n' + faq_html(chunk) + "\n      </div>")
    return "\n".join(cols)


def related_html(p):
    slugs = p.get("related") or []
    if not slugs:
        return ""
    red = " rel--red" if p.get("nav") == "golpes-mei" else ""
    cards = "".join(
        f'<a href="@{s}"><b>{esc(BY_SLUG[s]["short"])}</b><span>{esc(BY_SLUG[s]["blurb"])}</span></a>'
        for s in slugs if BY_SLUG[s].get("blurb"))
    return f'<h2>Veja também</h2>\n<div class="rel{red}">{cards}</div>'


def sources_html(p):
    src = p.get("sources") or []
    if not src:
        return ""
    lis = "".join(f'<li><a href="{esc(u)}" target="_blank" rel="noopener">{esc(t)}</a></li>' for t, u in src)
    return (f'<div class="src-box"><h2>Fontes desta página</h2><ul>{lis}</ul>'
            f'<p class="small" style="margin-top:12px">Última revisão em {UPDATED_TXT}. Viu algo errado? <a href="@contato">Avise</a>.</p></div>')


def toc_and_ids(content):
    heads = []

    def sub(m):
        attrs, inner = m.group(1), m.group(2)
        mid = re.search(r'id="([^"]+)"', attrs)
        hid = mid.group(1) if mid else slugify(inner)
        heads.append((hid, re.sub(r"<[^>]+>", "", inner)))
        if mid:
            return m.group(0)
        return f'<h2 id="{hid}"{attrs}>{inner}</h2>'
    return re.sub(r"<h2([^>]*)>(.*?)</h2>", sub, content, flags=re.S), heads


def side_html(p, heads):
    parts = []
    if len(heads) >= 3:
        lis = "".join(f'<li><a href="#{i}">{esc(t)}</a></li>' for i, t in heads)
        parts.append(f'<nav class="toc" aria-label="Nesta página"><h2>Nesta página</h2><ol>{lis}</ol></nav>')
    if p.get("nav") == "golpes-mei":
        if p["slug"] == "caiu-em-golpe-mei":
            parts.append('<div class="side-cta side-cta--red"><strong>Quer evitar o próximo?</strong><p>Veja os golpes mais comuns contra o MEI.</p><a class="btn btn--light" href="@golpes-mei">Ver os golpes</a></div>')
        else:
            parts.append('<div class="side-cta side-cta--red"><strong>Já caiu em golpe?</strong><p>Agir no mesmo dia aumenta a chance de recuperar o dinheiro.</p><a class="btn btn--light" href="@caiu-em-golpe-mei">Ver o que fazer</a></div>')
    elif p["slug"] in ("sobre", "contato", "politica-de-privacidade"):
        pass
    else:
        parts.append('<div class="side-cta"><strong>Abrir o MEI é grátis</strong><p>O único endereço oficial é gov.br/mei. Este site não cobra nada.</p><a class="btn btn--light" href="@como-abrir-mei">Ver o passo a passo</a></div>')
    return "\n".join(parts)


def page_head(p):
    chain = crumbs_of(p)
    items = [f'<li><a href="@home">Início</a></li>']
    for c in chain:
        items.append(f'<li><a href="@{c["slug"]}">{esc(c["short"])}</a></li>')
    items.append(f'<li><span aria-current="page">{esc(p["short"])}</span></li>')
    lead = f'<p class="lead">{esc(p["lead"])}</p>' if p.get("lead") else ""
    return f"""<div class="page-head">
  <div class="wrap">
    <nav class="crumbs" aria-label="Você está em"><ol>{''.join(items)}</ol></nav>
    <h1>{esc(p["h1"])}</h1>
    {lead}
    <p class="meta">Atualizado em <time datetime="{UPDATED_ISO}">{UPDATED_TXT}</time></p>
  </div>
</div>
"""


def jsonld(p):
    slug = p["slug"]
    graph = []
    if slug == "home":
        graph.append({"@type": "WebSite", "name": BRAND, "url": SITE + "/", "inLanguage": "pt-BR",
                      "description": p["desc"]})
    else:
        crumbs = [{"@type": "ListItem", "position": 1, "name": "Início", "item": SITE + "/"}]
        for c in crumbs_of(p):
            crumbs.append({"@type": "ListItem", "position": len(crumbs) + 1, "name": c["short"], "item": canonical(c["slug"])})
        crumbs.append({"@type": "ListItem", "position": len(crumbs) + 1, "name": p["short"], "item": canonical(slug)})
        graph.append({"@type": "BreadcrumbList", "itemListElement": crumbs})
        graph.append({"@type": "Article" if p["kind"] == "article" else "WebPage",
                      "headline": p["h1"], "name": p["h1"], "description": p["desc"], "inLanguage": "pt-BR",
                      "url": canonical(slug), "dateModified": UPDATED_ISO,
                      "publisher": {"@type": "Organization", "name": BRAND, "url": SITE + "/"}})
    faq = list(p.get("faq") or [])
    if slug == "duvidas":
        faq = [(q, a) for q, a, *_ in FAQ]
    if faq:
        graph.append({"@type": "FAQPage", "inLanguage": "pt-BR",
                      "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a, *_ in faq]})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)


def document(p, main_html, depth, absolute=False, noindex=False):
    slug = p["slug"]
    title = full_title(p)
    desc = p["desc"]
    kind = "website" if slug == "home" else "article"
    robots = "noindex,follow" if noindex else "index,follow,max-image-preview:large"
    doc = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="{robots}">
<meta name="theme-color" content="#101A3F">
<link rel="canonical" href="{canonical(slug)}">
<meta property="og:type" content="{kind}">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical(slug)}">
<meta name="twitter:card" content="summary">
<link rel="icon" href="{FAVICON}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:ital,wght@0,400;0,700;1,400&family=Gabarito:wght@500;700;800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{asset('style.css', depth, absolute)}">
<script>document.documentElement.className+=' js'</script>
<script type="application/ld+json">{jsonld(p)}</script>
</head>
<body>
{SPRITE}

{header_html(depth, p, absolute)}
<main id="conteudo">
{main_html}
</main>

{footer_html(depth, absolute)}
<script src="{asset('app.js', depth, absolute)}" defer></script>
{CF_SNIPPET}
</body>
</html>
"""
    doc = doc.replace("<!--AVISO-->", AVISO)
    return resolve_links(doc, depth, absolute)


# ------------------------------------------------------------------ montagem das páginas
def read_content(slug):
    f = ROOT / "content" / f"{slug}.html"
    assert f.exists(), f"falta content/{slug}.html"
    return f.read_text(encoding="utf-8")


def fill(text):
    text = text.replace("{{EMAIL}}", EMAIL if PREVIEW else f'<a href="mailto:{EMAIL}">{EMAIL}</a>')
    text = text.replace("{{UPDATED}}", UPDATED_TXT)
    if "<!--FAQ-->" in text:
        text = text.replace("<!--FAQ-->", faq_cols_html(FAQ))
    if "<!--SOURCES-ALL-->" in text:
        text = text.replace("<!--SOURCES-ALL-->", all_sources_html())
    return text


def all_sources_html():
    seen, blocks = set(), []
    for p in PAGES:
        items = [(t, u) for t, u in (p.get("sources") or []) if u not in seen]
        if not items:
            continue
        seen.update(u for _, u in items)
        lis = "".join(f'<li><a href="{esc(u)}" target="_blank" rel="noopener">{esc(t)}</a></li>' for t, u in items)
        blocks.append(f'<h3 class="src-h">{esc(p["short"])}</h3><ul class="src">{lis}</ul>')
    return "\n".join(blocks)


def build_page(p):
    slug, kind = p["slug"], p["kind"]
    depth = depth_of(slug)
    content = fill(read_content(slug))

    if kind == "home":
        main = content
    elif kind == "section":
        extra = ""
        faq = p.get("faq")
        if faq:
            extra += ('<section class="sec"><div class="wrap"><h2 style="font-size:clamp(1.55rem,3vw,2.1rem);margin-bottom:1.1rem" id="perguntas">Perguntas rápidas</h2>'
                      f'<div class="faq-one">{faq_html(faq)}</div></div></section>')
        after = related_html(p)
        src = sources_html(p)
        tail = ""
        last_open = content.rfind('<section class="sec')
        last_alt = last_open >= 0 and "sec--alt" in content[last_open:content.index(">", last_open)]
        tail_cls = "sec after" if last_alt else "sec sec--alt after"
        if after or src:
            tail = (f'<section class="{tail_cls}"><div class="wrap">' + after +
                    (f'<div style="margin-top:2.4rem">{src}</div>' if src else "") + "</div></section>")
        main = page_head(p) + content + extra + tail
    else:  # article
        content, heads = toc_and_ids(content)
        faq = p.get("faq")
        faq_block = ""
        if faq:
            faq_block = ('<h2 id="perguntas">Perguntas rápidas</h2>\n<div class="faq-one">' + faq_html(faq) + "</div>")
            heads.append(("perguntas", "Perguntas rápidas"))
        src = sources_html(p)
        side = side_html(p, heads)
        after = related_html(p)
        main = (page_head(p) +
                f'<div class="wrap art">\n  <article class="art-main prose">\n{content}\n{faq_block}\n  </article>\n'
                f'  <aside class="art-side" aria-label="Menu da página">\n{side}\n  </aside>\n</div>\n')
        tail = ""
        if after or src:
            tail = ('<section class="sec sec--alt after"><div class="wrap">' + after +
                    (f'<div style="margin-top:2.4rem">{src}</div>' if src else "") + "</div></section>")
        main += tail
    return document(p, main, depth)


def build_404():
    p = {"slug": "404", "kind": "article", "title": "Página não encontrada", "desc": "A página que você procurou não existe. Veja os assuntos mais buscados sobre o MEI.",
         "short": "Página não encontrada", "nav": None}
    cards = "".join(f'<a href="@{s}"><b>{esc(BY_SLUG[s]["short"])}</b><span>{esc(BY_SLUG[s]["blurb"])}</span></a>'
                    for s in ("como-abrir-mei", "quanto-paga-mei", "prazos-do-mei", "golpes-mei", "como-emitir-das-mei", "duvidas"))
    main = f"""<section class="wrap nf">
  <h1>Não achamos esta página</h1>
  <p>O endereço pode ter mudado ou estar escrito errado. Veja os assuntos mais buscados:</p>
  <div class="rel">{cards}</div>
</section>"""
    doc = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Página não encontrada | {BRAND}</title>
<meta name="robots" content="noindex,follow">
<meta name="theme-color" content="#101A3F">
<link rel="icon" href="{FAVICON}">
<link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:ital,wght@0,400;0,700;1,400&family=Gabarito:wght@500;700;800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{asset('style.css', 0, True)}">
<script>document.documentElement.className+=' js'</script>
</head>
<body>
{SPRITE}
{header_html(0, p, True)}
<main id="conteudo">
{main}
</main>
{footer_html(0, True)}
<script src="{asset('app.js', 0, True)}" defer></script>
{CF_SNIPPET}
</body>
</html>
"""
    return resolve_links(doc, 0, True)


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "assets").mkdir(parents=True)
    shutil.copy(ROOT / "parts" / "style.css", OUT / "assets" / "style.css")
    shutil.copy(ROOT / "parts" / "app.js", OUT / "assets" / "app.js")

    urls = []
    for p in PAGES:
        html = build_page(p)
        target = OUT / "index.html" if p["slug"] == "home" else OUT / p["slug"] / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(html, encoding="utf-8")
        urls.append(p["slug"])

    (OUT / "404.html").write_text(build_404(), encoding="utf-8")

    prio = {"home": "1.0", "como-abrir-mei": "0.9", "quanto-paga-mei": "0.9", "prazos-do-mei": "0.8", "golpes-mei": "0.8"}
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for s in urls:
        sm.append(f"  <url><loc>{canonical(s)}</loc><lastmod>{UPDATED_ISO}</lastmod><priority>{prio.get(s, '0.6')}</priority></url>")
    sm.append("</urlset>")
    (OUT / "sitemap.xml").write_text("\n".join(sm) + "\n", encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
    if not PREVIEW:
        (OUT / ".nojekyll").touch()
        (OUT / "CNAME").write_text("comoabrirmei.com.br\n", encoding="utf-8")
    print(f"ok: {len(urls)} páginas + 404 em {OUT}")


if __name__ == "__main__":
    main()
