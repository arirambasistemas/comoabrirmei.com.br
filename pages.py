"""Registro de páginas: metadados de cada página do site.

kind:
  home     página inicial (conteúdo em content/home.html, sem moldura)
  section  conteúdo em seções de largura total (content/<slug>.html)
  article  texto corrido com índice e lateral (content/<slug>.html)
"""

OFICIAL_MEI = ("Portal do Empreendedor (gov.br/mei)", "https://www.gov.br/mei")
OFICIAL_SIMPLES = ("Portal do Simples Nacional (Receita Federal)", "https://www8.receita.fazenda.gov.br/SimplesNacional/")
LC238 = ("Lei Complementar 238/2026 (Planalto)", "https://planalto.gov.br/ccivil_03/leis/lcp/lcp238.htm")
LC123 = ("Lei Complementar 123/2006, a lei do Simples Nacional e do MEI (Planalto)", "https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp123.htm")
SEBRAE_GOLPES = ("Golpes e cobranças falsas contra o MEI (Agência Sebrae)", "https://agenciasebrae.com.br/cultura-empreendedora/nao-caia-em-golpe-conheca-as-cobrancas-falsas-em-alta-contra-o-mei")
CRC_GOLPES = ("Alerta sobre golpes contra MEIs (CRC-SP)", "https://online.crcsp.org.br/portal/noticias/noticia.asp?c=10982")

PAGES = []


def add(slug, **kw):
    kw["slug"] = slug
    PAGES.append(kw)


# ---------------------------------------------------------------- início
add("home", kind="home",
    title="Como abrir MEI: passo a passo, boleto e direitos | comoabrirmei.com.br",
    desc="Guia simples e atualizado sobre o MEI: como abrir de graça, quanto paga por mês, direitos no INSS, prazos, ajuda do governo e como fugir de golpes.",
    short="Início", blurb="")

# ---------------------------------------------------------------- guias principais
add("como-abrir-mei", kind="section", nav="como-abrir-mei",
    title="Como abrir MEI em 6 passos, de graça",
    desc="Passo a passo para abrir o MEI de graça no Portal do Empreendedor: quem pode, o que precisa, como pegar o CNPJ e organizar o primeiro mês.",
    h1="Como abrir o MEI em 6 passos",
    lead="Você faz tudo sozinho, pela internet, no Portal do Empreendedor. Não precisa de contador nem de despachante, e o CNPJ sai na hora.",
    short="Como abrir o MEI", blurb="Passo a passo, sem pagar nada.",
    related=["quanto-paga-mei", "mei-pode-ter-socio", "profissionais-liberais-mei", "golpes-mei"],
    sources=[OFICIAL_MEI, LC123])

add("quanto-paga-mei", kind="section", nav="quanto-paga-mei",
    title="Quanto o MEI paga por mês: valor do DAS em 2026 e 2027",
    desc="Valor do boleto do MEI (DAS) em 2026 e previsão para 2027: comércio, serviços e caminhoneiro. Veja o que está incluso e como pagar.",
    h1="Quanto o MEI paga por mês",
    lead="O MEI paga um valor fixo por mês, em um boleto só: o DAS. O valor é o mesmo se você vender muito ou nada, desde que fique dentro do limite.",
    short="Quanto o MEI paga", blurb="O valor do boleto mensal, em 2026 e 2027.",
    related=["como-emitir-das-mei", "limite-de-faturamento-mei", "direitos-do-mei", "boleto-falso-das-mei"],
    sources=[("Contribuição do MEI em 2026 (Agência Brasil)", "https://agenciabrasil.ebc.com.br/economia/noticia/2026-01/recolhimento-do-mei-sobe-para-r-8105-em-2026"),
             ("Salário mínimo previsto para 2027 (Agência Senado)", "https://www12.senado.leg.br/noticias/materias/2026/04/15/lei-de-diretrizes-orcamentarias-preve-salario-minimo-de-r-1-717-em-2027"),
             OFICIAL_SIMPLES])

add("limite-de-faturamento-mei", kind="section", nav="quanto-paga-mei",
    title="Limite de faturamento do MEI: R$ 81 mil, R$ 110 mil e R$ 140 mil",
    desc="Quanto o MEI pode faturar por ano em 2026, 2027 e 2028, o que acontece se passar do limite e como calcular o teto no ano em que abre o MEI.",
    h1="Quanto o MEI pode faturar por ano",
    lead="Hoje o limite é de R$ 81 mil por ano. Ele sobe para R$ 110 mil em 2027 e para R$ 140 mil em 2028. Veja o que acontece se passar e calcule o seu limite.",
    short="Limite de faturamento", blurb="R$ 81 mil hoje, R$ 110 mil em 2027.",
    parent="quanto-paga-mei",
    related=["novidades-mei-2027", "quanto-paga-mei", "mei-pode-ter-funcionario", "declaracao-anual-mei"],
    sources=[LC238, ("Teto do MEI (Ministério do Empreendedorismo)", "https://www.gov.br/memp/pt-br/teto-do-mei")],
    faq=[("Quanto o MEI pode faturar por mês?",
          "Não existe um limite por mês: o limite vale para o ano inteiro. Em 2026, ele é de R$ 81 mil por ano, o que dá em média R$ 6.750 por mês. Você pode vender mais em um mês e menos em outro."),
         ("O que acontece se eu passar do limite do MEI?",
          "Se passar até 20% do limite, você paga um boleto extra sobre o que passou e, no ano seguinte, vira microempresa. Se passar mais de 20%, vira microempresa desde o começo do ano e paga a diferença de imposto."),
         ("Quando o limite do MEI sobe para R$ 110 mil?",
          "A partir de 1º de janeiro de 2027, pela Lei Complementar 238/2026. Em 2028, o limite passa para R$ 140 mil. O aumento depende de o governo reservar essa verba no Orçamento de cada ano.")])

add("direitos-do-mei", kind="section", nav="direitos-do-mei",
    title="Direitos do MEI no INSS: aposentadoria, auxílio e salário-maternidade",
    desc="O que o MEI ganha ao pagar o boleto em dia: aposentadoria, auxílio-doença, salário-maternidade, pensão e tempo mínimo de pagamento de cada benefício.",
    h1="O que você ganha ao ser MEI",
    lead="Pagando o boleto em dia, você passa a contribuir para o INSS e ganha CNPJ, nota fiscal e acesso a crédito. Cada benefício paga um salário mínimo e pede um tempo mínimo de pagamento.",
    short="Direitos do MEI", blurb="Aposentadoria, auxílio-doença, maternidade e mais.",
    related=["quanto-paga-mei", "mei-e-clt", "como-emitir-das-mei", "ajuda-do-governo-para-mei"],
    sources=[("Benefícios do INSS e prazos mínimos (InfinitePay)", "https://www.infinitepay.io/blog/beneficios-do-mei"), OFICIAL_MEI])

add("prazos-do-mei", kind="section", nav="prazos-do-mei",
    title="Calendário do MEI: prazos do boleto e da declaração anual",
    desc="Calendário do MEI com o ano inteiro: vencimento do DAS todo mês, declaração anual até 31 de maio e a lista completa dos compromissos.",
    h1="O que o MEI precisa fazer, mês a mês",
    lead="São poucas obrigações, mas todas têm prazo. Veja o ano inteiro no calendário e a lista completa ao lado.",
    short="Prazos do MEI", blurb="Calendário do ano com o que pagar e entregar.",
    related=["como-emitir-das-mei", "declaracao-anual-mei", "nota-fiscal-mei", "como-dar-baixa-no-mei"],
    sources=[("Declaração anual do MEI (Agência Gov)", "https://agenciagov.ebc.com.br/noticias/202605/microempreendedor-individual-mei-tem-ate-31-de-maio-para-entregar-declaracao-anual"), OFICIAL_SIMPLES])

add("ajuda-do-governo-para-mei", kind="section", nav="ajuda-do-governo-para-mei", more=True,
    title="Ajuda do governo para MEI: crédito, perdão de dívidas e mais",
    desc="Crédito, renegociação de dívidas, perdão do DAS e compras públicas: o que o governo oferece ao MEI, o que já funciona e o que ainda depende de regras.",
    h1="O que o governo oferece ao MEI",
    lead="Crédito, renegociação de dívidas e compras públicas. Algumas ajudas já funcionam, outras começam em 2027 e outras foram só anunciadas. Clique em uma aba para ver só as de cada fase.",
    short="Ajuda do governo", blurb="Crédito, perdão de dívidas e compras públicas.",
    related=["novidades-mei-2027", "golpes-mei", "como-dar-baixa-no-mei", "quanto-paga-mei"],
    sources=[LC238, ("Prospera MEI e Contrata+Brasil (Diario de Pernambuco)", "https://www.diariodepernambuco.com.br/economia/2026/10/11727943-pix-de-ate-rs-5-mil-e-aposta-do-governo-para-fazer-meis-investirem-e-crescerem.html")])

add("novidades-mei-2027", kind="section", nav="novidades-mei-2027", more=True,
    title="Novidades do MEI para 2027: limite, empregados e dívidas",
    desc="O que muda para o MEI em 2027 e 2028: novo limite de faturamento, 2 empregados, perdão de dívidas, nota fiscal e valor do boleto, em ordem de data.",
    h1="O que mudou e o que vem por aí",
    lead="Em outubro de 2026, o governo anunciou o pacote Prospera MEI e sancionou a lei que muda o limite de faturamento, o número de empregados e as dívidas do MEI. Veja as datas em ordem.",
    short="Novidades de 2027", blurb="As mudanças aprovadas, em ordem de data.",
    related=["limite-de-faturamento-mei", "mei-pode-ter-funcionario", "nota-fiscal-mei", "ajuda-do-governo-para-mei"],
    sources=[LC238, ("Decreto 13.140/2026 (Senado, legislação)", "https://legis.senado.leg.br/norma/44277094/publicacao/44277785"),
             ("Votação do PLP 108/2021 cancelada (Mix Vale)", "https://www.mixvale.com.br/2026/11/26/camara-cancela-votacao-do-novo-teto-do-mei-na-comissao-especial/")])

# ---------------------------------------------------------------- dúvidas reais (artigos)
add("como-emitir-das-mei", kind="article", nav="quanto-paga-mei", parent="quanto-paga-mei",
    title="Como emitir o DAS do MEI (boleto) e pagar por Pix",
    desc="Passo a passo para emitir o DAS do MEI no Portal do Empreendedor ou no app MEI, pagar por Pix, boleto ou débito automático e o que fazer se atrasar.",
    h1="Como emitir o DAS do MEI",
    lead="O DAS é o boleto mensal do MEI. Ele sai de graça, em poucos minutos, no computador ou no celular.",
    short="Como emitir o DAS", blurb="Passo a passo do boleto, do Pix e do débito automático.",
    related=["quanto-paga-mei", "boleto-falso-das-mei", "prazos-do-mei", "declaracao-anual-mei"],
    sources=[("Como emitir o DAS MEI (InfinitePay)", "https://www.infinitepay.io/blog/como-emitir-das-mei"),
             ("Novo app do MEI facilita pagamento do DAS (Carta Capital)", "https://www.cartacapital.com.br/?p=535402"),
             ("DAS MEI em débito automático (Santander)", "https://www.santander.com.br/blog/seus-negocios/das-mei-debito-automatico/"),
             OFICIAL_SIMPLES],
    faq=[("Preciso pagar o DAS se eu não vendi nada no mês?",
          "Sim. O boleto do MEI tem valor fixo e vence todo mês, mesmo sem nenhuma venda. Se você parou de trabalhar, o caminho certo é dar baixa no MEI."),
         ("Posso pagar o DAS de vários meses de uma vez?",
          "Pode. No Portal do Empreendedor e no app MEI você escolhe os meses que quer pagar e gera uma guia para cada um, ou uma guia só quando há atrasos."),
         ("Perdi o boleto do DAS. E agora?",
          "Basta emitir de novo no Portal do Empreendedor ou no app MEI. A guia é gratuita e pode ser gerada quantas vezes você precisar.")])

add("declaracao-anual-mei", kind="article", nav="prazos-do-mei", parent="prazos-do-mei",
    title="Declaração anual do MEI (DASN-SIMEI): prazo e como fazer",
    desc="Quem precisa entregar a declaração anual do MEI, até quando, o que informar, como fazer passo a passo e a multa por atraso (mínimo de R$ 50).",
    h1="Declaração anual do MEI (DASN-SIMEI)",
    lead="Todo MEI entrega, uma vez por ano, a declaração do que faturou. É grátis, leva alguns minutos e vale mesmo para quem não vendeu nada.",
    short="Declaração anual", blurb="Prazo, passo a passo e multa por atraso.",
    related=["prazos-do-mei", "como-dar-baixa-no-mei", "nota-fiscal-mei", "limite-de-faturamento-mei"],
    sources=[("Manual da DASN-SIMEI (Receita Federal)", "https://www8.receita.fazenda.gov.br/SimplesNacional/Arquivos/manual/Manual_DASN-SIMEI.pdf"),
             ("Multa por atraso na declaração (Agência Sebrae)", "https://agenciasebrae.com.br/?p=40544"),
             ("Declaração anual do MEI (Agência Gov)", "https://agenciagov.ebc.com.br/noticias/202605/microempreendedor-individual-mei-tem-ate-31-de-maio-para-entregar-declaracao-anual")],
    faq=[("Quem não faturou nada precisa entregar a declaração anual?",
          "Precisa. A declaração é obrigatória para todo MEI, mesmo sem faturamento. Nesse caso, informe R$ 0,00."),
         ("Qual é a multa por entregar a DASN-SIMEI atrasada?",
          "A multa é de 2% ao mês sobre os tributos declarados, com valor mínimo de R$ 50 e máximo de 20%. Ela é gerada quando você entrega a declaração."),
         ("A DASN-SIMEI é a mesma coisa que o DAS?",
          "Não. O DAS é o boleto mensal. A DASN-SIMEI é a declaração anual do que você faturou.")])

add("mei-pode-ter-socio", kind="article", nav="como-abrir-mei", parent="como-abrir-mei",
    title="MEI pode ter sócio? Regras e o que fazer",
    desc="MEI pode ter sócio? Não. Entenda por quê, quem não pode ser MEI por ser sócio de outra empresa e quais são as opções para trabalhar em dupla.",
    h1="MEI pode ter sócio?",
    lead="A resposta é curta, mas tem um jeito de trabalhar em dupla sem quebrar a regra.",
    short="MEI pode ter sócio?", blurb="Por que não, e quais são as saídas.",
    related=["mei-pode-ter-funcionario", "como-abrir-mei", "limite-de-faturamento-mei", "profissionais-liberais-mei"],
    sources=[LC123, OFICIAL_MEI, ("Quem não pode ser MEI (C6 Bank)", "https://www.c6bank.com.br/blog/quem-nao-pode-ser-mei")],
    faq=[("Posso ser sócio de uma empresa e ter um MEI?",
          "Não. Quem é titular, sócio ou administrador de outra empresa não pode ser MEI."),
         ("Marido e mulher podem ter cada um o seu MEI?",
          "Podem. Cada pessoa tem o seu CPF, o seu CNPJ e o seu limite de faturamento. O que não pode é ser sócio um do outro."),
         ("Qual empresa devo abrir se quiser ter sócio?",
          "A opção mais comum é a microempresa, geralmente como sociedade limitada, no Simples Nacional. Peça ajuda a um contador para escolher.")])

add("mei-pode-ter-funcionario", kind="article", nav="como-abrir-mei", parent="como-abrir-mei",
    title="MEI pode ter funcionário? Quantos, custo e regras",
    desc="O MEI pode ter 1 empregado em 2026 e até 2 a partir de 2027. Veja quanto custa (3% de INSS e 8% de FGTS), qual salário pagar e como registrar.",
    h1="MEI pode ter funcionário?",
    lead="Pode, e a regra muda em 2027. Veja quantos, quanto custa e o que fazer para contratar do jeito certo.",
    short="MEI pode ter funcionário?", blurb="Quantos, quanto custa e como registrar.",
    related=["mei-e-clt", "limite-de-faturamento-mei", "novidades-mei-2027", "mei-pode-ter-socio"],
    sources=[LC238, ("MEI pode contratar funcionário: regras, custos e o limite de 2027 (Meu Contador Online)", "https://www.meucontadoronline.com.br/blog/mei-pode-contratar-funcionario/"),
             ("MEI pode contratar funcionário? Limites, custos e obrigações (Contábeis)", "https://sitecontabil.com.br/noticias_empresariais/ler/mei-pode-contratar-funcionario--entenda-os-limites--custos-e-obrigacoes"),
             ("Obrigações do MEI com empregado e eSocial (Jornal Contábil)", "https://jornalcontabil.com.br/noticia/mei-que-possui-funcionario-tambem-tera-que-aderir-ao-esocial/")],
    faq=[("Quantos funcionários o MEI pode ter em 2026?",
          "Até 1 empregado, que ganhe o salário mínimo ou o piso da categoria, o que for maior. A partir de 1º de janeiro de 2027, o limite sobe para 2 empregados."),
         ("Quanto custa um funcionário para o MEI?",
          "Além do salário, o MEI paga 3% de INSS e 8% de FGTS sobre a remuneração, ou seja, 11% a mais. Com o salário mínimo de R$ 1.621 de 2026, são R$ 178,31 por mês."),
         ("O que acontece se o MEI contratar mais empregados do que pode?",
          "O MEI deixa de poder ser MEI e passa para a microempresa, com outro tipo de imposto e mais obrigações.")])

add("mei-e-clt", kind="article", nav="mei-e-clt",
    title="MEI e CLT: dá para ter carteira assinada e ser MEI?",
    desc="Quem trabalha de carteira assinada pode abrir MEI? Veja o que a lei diz, o risco para o seguro-desemprego, o INSS e os cuidados com o seu empregador.",
    h1="MEI e CLT: dá para ter os dois?",
    lead="Dá. Mas existem cuidados com o seguro-desemprego, com o seu empregador e com quem quer contratar você como MEI no lugar de registrar em carteira.",
    short="MEI e CLT", blurb="Carteira assinada e MEI ao mesmo tempo.",
    related=["mei-pode-ter-funcionario", "direitos-do-mei", "profissionais-liberais-mei", "como-dar-baixa-no-mei"],
    sources=[("Seguro-desemprego com MEI ativo (Na Prática)", "https://napratica.org.br/noticias/como-garantir-o-seguro-desemprego-mesmo-tendo-um-cnpj-mei-ativo"),
             ("É possível ser MEI e ter vínculo de emprego? (Sebrae PR)", "https://sebraepr.com.br/comunidade/artigo/e-possivel-ser-mei-e-possuir-vinculo-empregaticio"),
             ("É possível ser CLT e MEI ao mesmo tempo? (DCI)", "https://www.dci.com.br/empreendedorismo/mei/e-possivel-ser-clt-e-mei-ao-mesmo-tempo-entenda/"),
             ("Novo limite do MEI e pejotização (Omie)", "https://www.omie.com.br/blog/novo-limite-mei-previdencia-pejotizacao/")],
    faq=[("Quem trabalha de carteira assinada pode abrir MEI?",
          "Pode. Nenhuma lei proíbe. Você mantém os direitos do emprego, como FGTS, férias e 13º, e passa a ter também o CNPJ."),
         ("Ter MEI faz perder o seguro-desemprego?",
          "Ter o CNPJ aberto, sozinho, não tira o direito. O que pesa é a renda: o governo pode negar se entender que o MEI dá renda suficiente para você e sua família."),
         ("A empresa pode me contratar como MEI no lugar de assinar a carteira?",
          "Pode contratar um MEI para prestar serviço. Mas, se houver horário fixo, ordens e exclusividade, pode ser vínculo de emprego disfarçado, e a empresa pode ter que pagar os direitos do empregado.")])

add("profissionais-liberais-mei", kind="article", nav="profissionais-liberais-mei",
    title="Profissionais liberais podem ser MEI? Quem pode e quem não pode",
    desc="Advogado, contador, médico e outras profissões com conselho não podem ser MEI. Veja o que decide, como conferir a sua atividade e quais são as alternativas.",
    h1="Profissional liberal pode ser MEI?",
    lead="Depende da profissão. O que decide é se ela tem conselho próprio e se está na lista oficial do MEI.",
    short="Profissionais liberais", blurb="Quem pode ser MEI e quais são as alternativas.",
    related=["como-abrir-mei", "mei-pode-ter-socio", "mei-e-clt", "limite-de-faturamento-mei"],
    sources=[OFICIAL_MEI, LC123,
             ("Quem pode e quem não pode ser MEI em 2026 (Contábeis)", "https://www.contabeis.com.br/noticias/74577/mei-descubra-quem-pode-e-quem-nao-pode-aderir-a-categoria-em-2026/"),
             ("Quem não pode ser MEI (C6 Bank)", "https://www.c6bank.com.br/blog/quem-nao-pode-ser-mei")],
    faq=[("Advogado pode ser MEI?", "Não. Profissões com conselho próprio, como a advocacia (OAB), não podem ser MEI."),
         ("Como sei se a minha atividade pode ser MEI?",
          "Procure o nome da sua ocupação na lista oficial de atividades permitidas, no Portal do Empreendedor. Se ela não estiver lá, não dá para abrir como MEI."),
         ("O profissional liberal sem MEI paga INSS?",
          "Paga, como autônomo (contribuinte individual). Existem o plano normal, de 20%, e o plano simplificado, de 11% sobre o salário mínimo, que dá menos benefícios.")])

add("como-dar-baixa-no-mei", kind="article", nav="prazos-do-mei", parent="prazos-do-mei",
    title="Como dar baixa no MEI: passo a passo e dívidas",
    desc="Como encerrar o MEI de graça no Portal do Empreendedor, qual declaração entregar depois da baixa, o que acontece com as dívidas e como evitar multa.",
    h1="Como dar baixa no MEI",
    lead="A baixa é grátis e dá para fazer pela internet. Mas só fechar o CNPJ não basta: tem uma declaração depois, e as dívidas continuam.",
    short="Como dar baixa", blurb="Passo a passo e o que fazer com as dívidas.",
    related=["declaracao-anual-mei", "ajuda-do-governo-para-mei", "como-emitir-das-mei", "mei-e-clt"],
    sources=[("Quero deixar de ser MEI (gov.br)", "https://www.gov.br/pt-br/servicos/portal-do-empreendedor-quero-deixar-de-ser-mei"),
             ("Declaração de extinção do MEI (Nubank)", "https://www.blog.nubank.com.br/declaracao-de-extincao-mei/"),
             ("Declaração anual e extinção (Contabilizei)", "https://www.contabilizei.com.br/contabilidade-online/dasn/"),
             ("Manual da DASN-SIMEI (Receita Federal)", "https://www8.receita.fazenda.gov.br/SimplesNacional/Arquivos/manual/Manual_DASN-SIMEI.pdf")],
    faq=[("Dar baixa no MEI apaga as dívidas?",
          "Não. Os boletos atrasados continuam como dívida depois da baixa e passam a ser cobrados no seu CPF."),
         ("Quanto custa dar baixa no MEI?", "Nada. O serviço é gratuito no Portal do Empreendedor."),
         ("Preciso entregar declaração depois da baixa?",
          "Sim. É a declaração de extinção, uma versão da DASN-SIMEI, com o que você faturou no ano da baixa. Sem ela, o sistema cobra multa.")])

add("nota-fiscal-mei", kind="article", nav="prazos-do-mei", parent="prazos-do-mei",
    title="MEI precisa emitir nota fiscal? Regras de 2026 e 2027",
    desc="Quando o MEI precisa emitir nota fiscal em 2026 e o que muda em 2027: venda para empresa, venda para pessoa física e onde emitir de graça.",
    h1="MEI precisa emitir nota fiscal?",
    lead="Depende de quem compra. A regra de 2026 e a que vale em 2027 estão na tabela abaixo.",
    short="Nota fiscal do MEI", blurb="Quando emitir em 2026 e o que muda em 2027.",
    related=["prazos-do-mei", "declaracao-anual-mei", "novidades-mei-2027", "quanto-paga-mei"],
    sources=[("Fim da nota fiscal para o MEI em 2027? (Omie)", "https://www.omie.com.br/blog/fim-nota-fiscal-mei-2027/"),
             ("Como a reforma tributária vai afetar o MEI (Seu Dinheiro)", "https://www.seudinheiro.com/2026/seu-negocio/como-a-reforma-tributaria-vai-afetar-o-mei-cbcb/"),
             ("Decreto 13.140/2026 (Senado, legislação)", "https://legis.senado.leg.br/norma/44277094/publicacao/44277785"),
             ("Projeto quer colocar a dispensa na lei (Congresso em Foco)", "https://www.congressoemfoco.com.br/noticia/121952/projeto-garante-isencao-de-nota-fiscal-ao-mei-apos-reforma-tributaria")],
    faq=[("O MEI precisa emitir nota fiscal para pessoa física?",
          "Em 2026, só se o cliente pedir. A partir de 1º de janeiro de 2027, a emissão fica dispensada nas vendas e serviços para pessoa física, pelo Decreto 13.140/2026 e pela Resolução CGSN 195/2026."),
         ("O MEI precisa emitir nota fiscal para empresa?",
          "Sim. Quando o cliente tem CNPJ, a nota continua obrigatória. Em algumas vendas de mercadorias, a empresa compradora pode emitir a nota de entrada."),
         ("Onde o MEI emite nota fiscal de graça?",
          "Para serviços, no emissor nacional de NFS-e. Para mercadorias, a regulamentação prevê o uso preferencial da Nota Fiscal Fácil, gratuita. Confira o que a sua prefeitura aceita.")])

# ---------------------------------------------------------------- golpes
add("golpes-mei", kind="article", nav="golpes-mei",
    title="Golpes contra o MEI: os mais comuns e como se proteger",
    desc="Boleto falso do DAS, devolução de Pix, taxa inventada, crédito falso e sites que imitam o governo: veja os golpes contra o MEI e como evitar cada um.",
    h1="Golpes contra o MEI: como reconhecer e evitar",
    lead="Depois que o CNPJ é aberto, os dados do MEI ficam públicos. Isso atrai golpistas. Aqui estão os golpes mais comuns e o que fazer.",
    short="Golpes contra o MEI", blurb="Os golpes mais comuns e como se proteger.",
    related=["boleto-falso-das-mei", "golpe-devolucao-pix-mei", "caiu-em-golpe-mei", "como-emitir-das-mei"],
    sources=[SEBRAE_GOLPES, CRC_GOLPES, ("Nova regra do Pix amplia prazo para contestar golpe (Agência Brasil)", "https://agenciabrasil.ebc.com.br/economia/noticia/2026-09/nova-regra-do-pix-amplia-prazo-para-contestar-golpe")],
    faq=[("A Receita Federal cobra o MEI por e-mail ou WhatsApp?",
          "Não. A Receita não entra em contato por e-mail sem o seu consentimento e não cobra por WhatsApp ou SMS. Ela se comunica pelo e-CAC, o centro virtual de atendimento."),
         ("Existe taxa para abrir ou manter o CNPJ do MEI?",
          "Não. Abrir o MEI é grátis e não existe taxa anual para manter o CNPJ. O único boleto obrigatório é o DAS mensal."),
         ("Onde posso gerar o boleto do MEI com segurança?",
          "Só no Portal do Empreendedor, no Portal do Simples Nacional ou no app MEI. Digite o endereço no navegador e não clique em links de mensagens.")])

add("boleto-falso-das-mei", kind="article", nav="golpes-mei", parent="golpes-mei",
    title="Boleto falso do DAS: como saber se a guia do MEI é verdadeira",
    desc="Como funciona o golpe do boleto falso do MEI, os sinais de alerta e como conferir se o DAS é verdadeiro antes de pagar. O que fazer se já pagou.",
    h1="Boleto falso do DAS: como conferir antes de pagar",
    lead="É o golpe mais comum contra o MEI: um boleto ou um aviso de “regularização” que parece oficial, mas leva o dinheiro para o golpista.",
    short="Boleto falso do DAS", blurb="Como conferir se a guia do MEI é verdadeira.",
    related=["golpes-mei", "como-emitir-das-mei", "caiu-em-golpe-mei", "quanto-paga-mei"],
    sources=[SEBRAE_GOLPES, CRC_GOLPES, OFICIAL_SIMPLES],
    faq=[("O governo manda o DAS por WhatsApp ou e-mail?",
          "Não. O DAS só é gerado por você, no Portal do Empreendedor, no Portal do Simples Nacional ou no app MEI. Ninguém envia a guia por e-mail ou WhatsApp."),
         ("Existe “regularização cadastral” obrigatória para o MEI?",
          "Não existe cobrança por esse nome. Mensagens que dizem que você precisa regularizar o cadastro pagando um valor baixo, só por Pix, são golpe.")])

add("golpe-devolucao-pix-mei", kind="article", nav="golpes-mei", parent="golpes-mei",
    title="Golpe da devolução de Pix: como o MEI se protege",
    desc="O golpe do Pix “enviado por engano” faz o MEI perder o dinheiro duas vezes. Entenda como funciona, o prazo de 80 dias do MED e como se proteger.",
    h1="Golpe da devolução de Pix: como funciona e como evitar",
    lead="Alguém faz um Pix para você, diz que foi engano e pede o dinheiro de volta. Se você devolver do jeito errado, pode perder o valor duas vezes.",
    short="Golpe da devolução de Pix", blurb="O Pix “por engano” e como se proteger.",
    related=["golpes-mei", "caiu-em-golpe-mei", "boleto-falso-das-mei", "como-emitir-das-mei"],
    sources=[SEBRAE_GOLPES,
             ("Nova regra do Pix amplia prazo para contestar golpe (Agência Brasil)", "https://agenciabrasil.ebc.com.br/economia/noticia/2026-09/nova-regra-do-pix-amplia-prazo-para-contestar-golpe"),
             ("Pix muda regra para dificultar o golpe da devolução em dobro (Tecnoblog)", "https://tecnoblog.net/noticias/pix-muda-regra-para-dificultar-golpes-da-devolucao-em-dobro/")],
    faq=[("O que é o MED do Pix?",
          "É o Mecanismo Especial de Devolução, criado pelo Banco Central. Ele permite pedir de volta, pelo seu banco, um Pix feito em caso de fraude, golpe ou falha. O pedido deve ser feito em até 80 dias."),
         ("Posso devolver um Pix recebido por engano?",
          "Pode, mas com cuidado: primeiro confirme que o valor realmente entrou e não foi cancelado, e prefira que a devolução passe pelo caminho de devolução do seu banco, não por um novo Pix para outra chave.")])

add("caiu-em-golpe-mei", kind="article", nav="golpes-mei", parent="golpes-mei",
    title="Caí em golpe sendo MEI: o que fazer agora",
    desc="Pagou boleto falso ou fez Pix para golpista? Avise o banco no mesmo dia, peça o MED, guarde as provas, registre o B.O. e proteja as contas.",
    h1="Caí em golpe, e agora?",
    lead="Quanto mais rápido você agir, maiores as chances de recuperar o dinheiro. Siga os passos, na ordem.",
    short="Caí em golpe, e agora?", blurb="Os passos para agir logo e proteger as contas.",
    related=["golpes-mei", "boleto-falso-das-mei", "golpe-devolucao-pix-mei", "como-emitir-das-mei"],
    sources=[SEBRAE_GOLPES,
             ("Nova regra do Pix amplia prazo para contestar golpe (Agência Brasil)", "https://agenciabrasil.ebc.com.br/economia/noticia/2026-09/nova-regra-do-pix-amplia-prazo-para-contestar-golpe"),
             ("MED: como funciona o Mecanismo Especial de Devolução (C6 Bank)", "https://www.c6bank.com.br/blog/mecanismo-especial-de-devolucao-pix")],
    faq=[("Qual é o prazo para pedir o dinheiro de volta de um Pix de golpe?",
          "Você tem até 80 dias a partir do Pix para pedir o MED ao seu banco. Mas peça no mesmo dia, porque o dinheiro pode sair da conta do golpista."),
         ("Se eu paguei um DAS falso, minha dívida com o governo some?",
          "Não. O DAS verdadeiro do mês continua em aberto. Emita a guia correta no Portal do Empreendedor e pague para não gerar multa e juros.")])

# ---------------------------------------------------------------- apoio
add("duvidas", kind="section", nav="duvidas", more=True,
    title="Dúvidas sobre MEI: respostas diretas e links para cada assunto",
    desc="As dúvidas mais comuns sobre MEI, com respostas curtas e páginas completas: sócio, funcionário, CLT, DAS, declaração anual, baixa, nota fiscal e golpes.",
    h1="Dúvidas sobre o MEI",
    lead="Escolha a sua pergunta. Cada assunto tem uma página com a resposta, o passo a passo e as fontes.",
    short="Dúvidas frequentes", blurb="Todas as perguntas, com a resposta direta.",
    related=["como-abrir-mei", "golpes-mei", "prazos-do-mei"],
    sources=[OFICIAL_MEI])

add("glossario-mei", kind="section", nav="glossario-mei", more=True,
    title="Glossário do MEI: DAS, CCMEI, DASN-SIMEI e outras siglas",
    desc="O que significam as palavras do MEI: CNPJ, DAS, CCMEI, DASN-SIMEI, INSS, PGMEI, eSocial, MED e outras, explicadas sem complicação.",
    h1="As palavras do MEI, sem complicação",
    lead="Você vai ouvir estes nomes o tempo todo. É isso que cada um quer dizer.",
    short="Glossário", blurb="O que cada sigla quer dizer.",
    related=["como-abrir-mei", "duvidas", "prazos-do-mei"],
    sources=[OFICIAL_MEI])

add("desafios-do-mei", kind="section", nav="desafios-do-mei", more=True,
    title="Os desafios de quem empreende como MEI",
    desc="Boleto em dia, limite de faturamento, dívidas, golpes e regras que mudam: os seis maiores desafios do MEI e como lidar com cada um.",
    h1="Os desafios de quem empreende como MEI",
    lead="O MEI é a porta de entrada para a empresa formal: em 2026, responde por mais de 75% das empresas abertas no país. Mas crescer sem tropeçar não é simples.",
    short="Desafios do MEI", blurb="Seis obstáculos comuns e como lidar com eles.",
    related=["como-emitir-das-mei", "limite-de-faturamento-mei", "golpes-mei", "ajuda-do-governo-para-mei"],
    sources=[("Pesquisa Perfil do MEI (Agência Sebrae)", "https://agenciasebrae.com.br/?p=43359"),
             ("Abertura de pequenos negócios em 2026 (Agência Sebrae)", "https://agenciasebrae.com.br/dados/abertura-de-pequenos-negocios-cresce-12-no-primeiro-semestre-deste-ano/"),
             ("Inadimplência do MEI (Jornal Contábil)", "https://jornalcontabil.com.br/noticia/inadimplencia-do-mei-veja-os-riscos-ao-atrasar-o-pagamento-do-das/")])

add("fontes", kind="section", nav="fontes", more=False,
    title="Fontes e como atualizamos as informações",
    desc="De onde vêm as informações do comoabrirmei.com.br: leis, órgãos oficiais, Sebrae e imprensa, e como o conteúdo é revisado e corrigido.",
    h1="De onde vêm as informações",
    lead="Valores e datas vêm de leis e de fontes oficiais, conferidos com a imprensa e com entidades do setor.",
    short="Fontes", blurb="Leis, órgãos oficiais e imprensa que usamos.",
    related=["sobre", "contato"], sources=[])

add("sobre", kind="article", nav="sobre", more=True,
    title="Sobre o comoabrirmei.com.br",
    desc="Quem somos, o que fazemos e o que não fazemos: guia independente sobre o MEI, sem cobrança para abrir empresa e sem ligação com o governo.",
    h1="Sobre o site",
    lead="Um guia independente, em linguagem simples, para quem quer abrir ou manter um MEI sem cair em erro ou em golpe.",
    short="Sobre o site", blurb="O que é este site e como ele funciona.",
    related=["fontes", "contato", "politica-de-privacidade"], sources=[])

add("contato", kind="article", nav="contato", more=True,
    title="Contato",
    desc="Fale com o comoabrirmei.com.br: envie uma correção, uma sugestão de assunto ou denuncie uma informação desatualizada.",
    h1="Fale com a gente",
    lead="Achou um erro, uma informação desatualizada ou quer sugerir um assunto? Escreva.",
    short="Contato", blurb="Correções, sugestões e dúvidas sobre o site.",
    related=["sobre", "fontes", "politica-de-privacidade"], sources=[])

add("politica-de-privacidade", kind="article", nav="privacidade", more=False,
    title="Política de privacidade",
    desc="Como o comoabrirmei.com.br trata dados pessoais: o que coletamos, o que não coletamos, fontes do Google, seus direitos pela LGPD e como falar conosco.",
    h1="Política de privacidade",
    lead="Explicamos, em linguagem simples, quais dados o site usa, para quê e quais são os seus direitos.",
    short="Política de privacidade", blurb="Quais dados o site usa e quais são os seus direitos.",
    related=["sobre", "contato", "fontes"], sources=[])
