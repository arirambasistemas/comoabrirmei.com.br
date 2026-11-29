/* comoabrirmei.com.br — scripts
   Para atualizar os valores do site, edite apenas o objeto DADOS abaixo.
   (Os mesmos números também aparecem escritos no HTML das tabelas.) */
(function () {
  'use strict';

  var DADOS = {
    salarioMinimo: { 2026: 1621.00, 2027: 1741.00 }, // 2027 = projeção do Orçamento; trocar após o decreto de dezembro
    pctInss: 0.05,
    icms: 1.00,
    iss: 5.00,
    // base mensal para quem abre no meio do ano (Lei Complementar 238/2026 e regra atual)
    baseMensal: { 2026: 6750.00, 2027: 9166.67, 2028: 11666.67 },
    teto: { 2026: 81000, 2027: 110000, 2028: 140000 }
  };

  var brl = new Intl.NumberFormat('pt-BR', { style: 'currency', currency: 'BRL' });
  function r2(n) { return Math.round(n * 100) / 100; }
  function $(s, c) { return (c || document).querySelector(s); }
  function $$(s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); }
  function checkedValue(name) { var el = $('input[name="' + name + '"]:checked'); return el ? el.value : null; }

  /* ---------- menu no celular ---------- */
  var btn = $('.menu-btn'), nav = $('#nav');
  if (btn && nav) {
    btn.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    $$('#nav a').forEach(function (a) {
      a.addEventListener('click', function () {
        nav.classList.remove('open');
        btn.setAttribute('aria-expanded', 'false');
      });
    });
  }

  /* ---------- menu: submenu "Mais" ---------- */
  var sub = $('#nav .has-sub'), subBtn = sub && $('.sub-btn', sub);
  if (sub && subBtn) {
    var setSub = function (open) {
      sub.classList.toggle('open', open);
      subBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    };
    subBtn.addEventListener('click', function (e) { e.stopPropagation(); setSub(!sub.classList.contains('open')); });
    document.addEventListener('click', function (e) { if (!sub.contains(e.target)) setSub(false); });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && sub.classList.contains('open')) { setSub(false); subBtn.focus(); }
    });
    sub.addEventListener('focusout', function (e) { if (!sub.contains(e.relatedTarget)) setSub(false); });
  }

  /* ---------- cupom: valor do DAS ---------- */
  function updateReceipt() {
    if (!$('[data-f="inss"]')) return;
    var atv = checkedValue('atv') || 'comercio';
    var ano = checkedValue('ano') || '2026';
    var sm = DADOS.salarioMinimo[ano];
    var inss = r2(sm * DADOS.pctInss);
    var rows = {
      icms: atv === 'comercio' || atv === 'ambos',
      iss: atv === 'servicos' || atv === 'ambos'
    };
    var total = inss + (rows.icms ? DADOS.icms : 0) + (rows.iss ? DADOS.iss : 0);

    $('[data-f="inss"]').textContent = brl.format(inss);
    $('[data-f="icms"]').textContent = brl.format(DADOS.icms);
    $('[data-f="iss"]').textContent = brl.format(DADOS.iss);
    $('[data-f="total"]').textContent = brl.format(r2(total));
    $('[data-row="icms"]').hidden = !rows.icms;
    $('[data-row="iss"]').hidden = !rows.iss;

    var smTxt = brl.format(sm).replace(',00', '');
    $('[data-f="note"]').textContent = ano === '2026'
      ? 'Salário mínimo de ' + smTxt + ' (vale hoje). O valor é o mesmo se você vender muito ou nada, e vence todo dia 20.'
      : 'Previsão com salário mínimo de ' + smTxt + ', da proposta de Orçamento. O valor oficial sai por decreto em dezembro.';
  }
  $$('input[name="atv"], input[name="ano"]').forEach(function (i) { i.addEventListener('change', updateReceipt); });
  updateReceipt();

  /* ---------- calendário de prazos (ano inteiro + lista) ---------- */
  var cal = $('#cal');
  if (cal) {
    var MESES = ['janeiro', 'fevereiro', 'março', 'abril', 'maio', 'junho', 'julho', 'agosto', 'setembro', 'outubro', 'novembro', 'dezembro'];
    var MES3 = ['jan', 'fev', 'mar', 'abr', 'mai', 'jun', 'jul', 'ago', 'set', 'out', 'nov', 'dez'];
    var DIAS = ['domingo', 'segunda-feira', 'terça-feira', 'quarta-feira', 'quinta-feira', 'sexta-feira', 'sábado'];
    var agora = new Date();
    var HOJE = new Date(agora.getFullYear(), agora.getMonth(), agora.getDate());
    var cap = function (s) { return s.charAt(0).toUpperCase() + s.slice(1); };
    var addDias = function (d, n) { return new Date(d.getFullYear(), d.getMonth(), d.getDate() + n); };
    var chave = function (d) { return d.getFullYear() + '-' + d.getMonth() + '-' + d.getDate(); };
    var diasAte = function (d) { return Math.round((d - HOJE) / 864e5); };

    /* Dias sem banco: fins de semana, feriados nacionais, Carnaval, Sexta-feira Santa e Corpus Christi.
       Quando o dia 20 cai num deles, o boleto do DAS vence no próximo dia útil. */
    function pascoa(y) {
      var a = y % 19, b = Math.floor(y / 100), c = y % 100, d = Math.floor(b / 4), e = b % 4,
          f = Math.floor((b + 8) / 25), g = Math.floor((b - f + 1) / 3), h = (19 * a + b - d - g + 15) % 30,
          i = Math.floor(c / 4), k = c % 4, l = (32 + 2 * e + 2 * i - h - k) % 7,
          m = Math.floor((a + 11 * h + 22 * l) / 451), n = h + l - 7 * m + 114;
      return new Date(y, Math.floor(n / 31) - 1, (n % 31) + 1);
    }
    var cacheFeriados = {};
    function feriados(y) {
      if (cacheFeriados[y]) return cacheFeriados[y];
      var set = {}, p = pascoa(y);
      [[0, 1], [3, 21], [4, 1], [8, 7], [9, 12], [10, 2], [10, 15], [10, 20], [11, 25]].forEach(function (x) { set[y + '-' + x[0] + '-' + x[1]] = 1; });
      [-48, -47, -2, 60].forEach(function (n) { set[chave(addDias(p, n))] = 1; });
      cacheFeriados[y] = set;
      return set;
    }
    function ehUtil(d) { var w = d.getDay(); return w !== 0 && w !== 6 && !feriados(d.getFullYear())[chave(d)]; }
    function vencimentoDas(y, m) {
      var o = new Date(y, m, 20), d = o, motivo = '';
      if (o.getDay() === 0) motivo = 'no domingo';
      else if (o.getDay() === 6) motivo = 'no sábado';
      else if (!ehUtil(o)) motivo = 'em um feriado';
      while (!ehUtil(d)) d = addDias(d, 1);
      return { data: d, motivo: motivo };
    }

    /* todos os prazos com data de um ano, em ordem */
    function eventosDoAno(y) {
      var evs = [], m, v;
      for (m = 0; m < 12; m++) {
        v = vencimentoDas(y, m);
        evs.push({ k: 'das-' + m, tipo: 'das', data: v.data, motivo: v.motivo, ref: new Date(y, m - 1, 1) });
      }
      evs.push({ k: 'dasn', tipo: 'dasn', data: new Date(y, 4, 31), ano: y - 1 });
      evs.sort(function (a, b) { return a.data - b.data; });
      return evs;
    }

    /* o próximo prazo a partir de hoje (pode estar no ano seguinte) */
    var proxPrazo = null;
    [HOJE.getFullYear(), HOJE.getFullYear() + 1].forEach(function (y) {
      eventosDoAno(y).forEach(function (e) { if (!proxPrazo && e.data >= HOJE) proxPrazo = e; });
    });

    var MIN = HOJE.getFullYear(), MAX = MIN + 1, ano = MIN;
    var elMeses = $('#cal-meses'), elLista = $('#cal-lista'), elTitulo = $('#cal-titulo'), elListaH = $('#cal-lista-h');
    var btnAnt = $('#cal-ant'), btnSeg = $('#cal-seg');

    function miniMes(y, m, marc) {
      var primeiro = new Date(y, m, 1).getDay(), total = new Date(y, m + 1, 0).getDate(), i, cells = [], h;
      var atual = (y === HOJE.getFullYear() && m === HOJE.getMonth());
      h = '<div class="mes' + (atual ? ' cur' : '') + '"><table class="mini"><caption><span>' + cap(MESES[m]) + '</span></caption><thead><tr>';
      'DSTQQSS'.split('').forEach(function (l, j) { h += '<th scope="col"><abbr title="' + DIAS[j] + '">' + l + '</abbr></th>'; });
      h += '</tr></thead><tbody>';
      for (i = 0; i < primeiro; i++) cells.push('<td class="e"></td>');
      for (i = 1; i <= total; i++) {
        var d = new Date(y, m, i), e = marc[i], w = d.getDay(), cls = [], ehHoje = d.getTime() === HOJE.getTime(), c;
        if (w === 0 || w === 6) cls.push('we');
        if (d < HOJE) cls.push('pst');
        if (ehHoje) cls.push('hoje');
        if (e) cls.push('mk', 'mk--' + e.tipo);
        c = '<td' + (cls.length ? ' class="' + cls.join(' ') + '"' : '') + (e ? ' data-k="' + e.k + '" title="' + (e.tipo === 'das' ? 'Pagar o boleto do DAS' : 'Entregar a declaração anual') + '"' : '') + '>' + i;
        if (e) c += '<span class="sr">. Prazo: ' + (e.tipo === 'das' ? 'pagar o boleto do DAS' : 'entregar a declaração anual') + '.</span>';
        if (ehHoje) c += '<span class="sr"> Hoje.</span>';
        cells.push(c + '</td>');
      }
      while (cells.length < 42) cells.push('<td class="e"></td>');
      for (i = 0; i < 6; i++) h += '<tr>' + cells.slice(i * 7, i * 7 + 7).join('') + '</tr>';
      return h + '</tbody></table></div>';
    }

    function itemLista(ev) {
      var d = ev.data, n = diasAte(d), eProx = proxPrazo && ev.k === proxPrazo.k && d.getTime() === proxPrazo.data.getTime();
      var cls = (n < 0 ? 'is-past' : '') + (eProx ? ' is-next' : '');
      var h = '<li data-k="' + ev.k + '"' + (cls.trim() ? ' class="' + cls.trim() + '"' : '') + '>' +
              '<div class="leaf leaf--' + ev.tipo + '" aria-hidden="true"><span class="leaf-m">' + MES3[d.getMonth()] + '</span><span class="leaf-d">' + d.getDate() + '</span></div><div>';
      h += '<p class="sr">' + d.getDate() + ' de ' + MESES[d.getMonth()] + ', ' + DIAS[d.getDay()] + '.' + (n < 0 ? ' Já passou.' : '') + '</p>';
      if (eProx) h += '<p><span class="st">Próximo prazo · ' + (n === 0 ? 'é hoje' : n === 1 ? 'é amanhã' : 'faltam ' + n + ' dias') + '</span></p>';
      if (ev.tipo === 'das') {
        h += '<p class="t">Boleto do DAS de ' + MESES[ev.ref.getMonth()] + '</p>';
        if (ev.motivo) h += '<p class="shift">O dia 20 cai ' + ev.motivo + ', então o prazo vai até ' + DIAS[d.getDay()] + '.</p>';
      } else {
        h += '<p class="t">Declaração anual (DASN-SIMEI)</p>' +
             '<p class="small">Informe quanto você faturou em ' + ev.ano + '. É obrigatória mesmo sem faturamento: nesse caso, informe R$ 0,00. Atrasou? A multa é de 2% ao mês, até no máximo 20% dos tributos declarados.</p>';
      }
      return h + '</div></li>';
    }

    function mostrar(y) {
      ano = y;
      var evs = eventosDoAno(y), marc = [], m, h = '';
      for (m = 0; m < 12; m++) marc[m] = {};
      evs.forEach(function (e) { marc[e.data.getMonth()][e.data.getDate()] = e; });
      for (m = 0; m < 12; m++) h += miniMes(y, m, marc[m]);
      elMeses.innerHTML = h;
      elLista.innerHTML = evs.map(itemLista).join('');
      elTitulo.textContent = y;
      elListaH.textContent = 'Seus compromissos em ' + y;
      btnAnt.disabled = y <= MIN;
      btnSeg.disabled = y >= MAX;
    }
    btnAnt.addEventListener('click', function () { if (ano > MIN) mostrar(ano - 1); });
    btnSeg.addEventListener('click', function () { if (ano < MAX) mostrar(ano + 1); });

    /* passar o mouse (ou tocar) numa data destaca a mesma data na lista, e o contrário */
    function destacar(raiz, alvo, ligar) {
      var el = alvo.closest ? alvo.closest('[data-k]') : null;
      if (!el || !raiz.contains(el)) return;
      $$('[data-k="' + el.getAttribute('data-k') + '"]', cal).forEach(function (x) { x.classList.toggle('hl', ligar); });
    }
    cal.addEventListener('mouseover', function (e) { destacar(cal, e.target, true); });
    cal.addEventListener('mouseout', function (e) { destacar(cal, e.target, false); });
    cal.addEventListener('click', function (e) {
      var el = e.target.closest ? e.target.closest('[data-k]') : null;
      if (!el) return;
      var k = el.getAttribute('data-k'), ligado = el.classList.contains('hl');
      $$('.hl', cal).forEach(function (x) { x.classList.remove('hl'); });
      if (!ligado) $$('[data-k="' + k + '"]', cal).forEach(function (x) { x.classList.add('hl'); });
    });

    mostrar(ano);
    cal.hidden = false;
    var lista0 = $('#prazos-lista');
    if (lista0) lista0.hidden = true;
    var avisoFora = $('#aviso-fora');
    if (avisoFora) avisoFora.hidden = true;
  }

  /* ---------- abas: ajuda do governo ---------- */
  var tabs = $$('.tabs [role="tab"]'), panel = $('#gov-panel'), tabCount = $('#gov-count');
  if (tabs.length && panel) {
    var cards = $$('[data-status]', panel);
    var nOf = function (f) {
      return f === 'todas' ? cards.length : cards.filter(function (c) { return c.getAttribute('data-status') === f; }).length;
    };
    tabs.forEach(function (t) { t.querySelector('.n').textContent = nOf(t.getAttribute('data-f')); });
    tabs[0].parentNode.hidden = false;

    var selectTab = function (tab, animate) {
      var f = tab.getAttribute('data-f');
      tabs.forEach(function (t) {
        var on = t === tab;
        t.setAttribute('aria-selected', on ? 'true' : 'false');
        t.tabIndex = on ? 0 : -1;
      });
      cards.forEach(function (c) {
        var show = f === 'todas' || c.getAttribute('data-status') === f;
        c.hidden = !show;
        c.classList.remove('pop');
        if (show && animate) { void c.offsetWidth; c.classList.add('pop'); }
      });
      panel.setAttribute('aria-labelledby', tab.id);
      var n = nOf(f);
      tabCount.textContent = f === 'todas'
        ? 'Mostrando todas as ' + cards.length + ' ajudas.'
        : 'Mostrando ' + n + ' de ' + cards.length + (cards.length === 1 ? ' ajuda.' : ' ajudas.');
    };

    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { selectTab(t, true); });
      t.addEventListener('keydown', function (e) {
        var k = e.key, j = -1;
        if (k === 'ArrowRight' || k === 'ArrowDown') j = (i + 1) % tabs.length;
        else if (k === 'ArrowLeft' || k === 'ArrowUp') j = (i - 1 + tabs.length) % tabs.length;
        else if (k === 'Home') j = 0;
        else if (k === 'End') j = tabs.length - 1;
        if (j > -1) { e.preventDefault(); selectTab(tabs[j], true); tabs[j].focus(); }
      });
    });
    selectTab(tabs[0], false);
  }

  /* ---------- checklist: posso ser MEI? ---------- */
  var boxes = $$('#checker input[type="checkbox"]');
  var verdict = $('#verdict');
  function updateVerdict() {
    if (!verdict) return;
    var n = boxes.filter(function (b) { return b.checked; }).length;
    verdict.className = 'verdict';
    if (n === 0) {
      verdict.textContent = 'Marque os itens para ver o resultado.';
    } else if (n === boxes.length) {
      verdict.classList.add('ok');
      verdict.textContent = 'Tudo certo: você atende às regras básicas. Antes de abrir, confirme a sua atividade na lista oficial do Portal do Empreendedor.';
    } else {
      verdict.classList.add('warn');
      var faltam = boxes.length - n;
      verdict.textContent = faltam === 1
        ? 'Falta 1 item. Se ele não for verdade para você, o MEI pode não ser o melhor caminho: veja a microempresa.'
        : 'Faltam ' + faltam + ' itens. Se algum não for verdade para você, o MEI pode não ser o melhor caminho: veja a microempresa.';
    }
  }
  boxes.forEach(function (b) { b.addEventListener('change', updateVerdict); });

  /* ---------- calculadora do teto proporcional ---------- */
  var meses = ['janeiro', 'fevereiro', 'março', 'abril', 'maio', 'junho', 'julho', 'agosto', 'setembro', 'outubro', 'novembro', 'dezembro'];
  var selAno = $('#calc-ano'), selMes = $('#calc-mes'), out = $('#calc-out');
  if (selAno && selMes && out) {
    meses.forEach(function (m, i) {
      var o = document.createElement('option');
      o.value = String(i + 1);
      o.textContent = m.charAt(0).toUpperCase() + m.slice(1);
      selMes.appendChild(o);
    });
    var now = new Date();
    var y = Math.min(2028, Math.max(2026, now.getFullYear()));
    selAno.value = String(y);
    selMes.value = String(now.getFullYear() === y ? now.getMonth() + 1 : 1);

    var calc = function () {
      var ano = parseInt(selAno.value, 10), mes = parseInt(selMes.value, 10);
      var n = 13 - mes;
      var base = DADOS.baseMensal[ano];
      var limite = n === 12 ? DADOS.teto[ano] : r2(Math.min(DADOS.teto[ano], n * base));
      var txt = n === 1 ? '1 mês' : n + ' meses';
      var extra = ano === 2026
        ? ' Essa é a regra de hoje.'
        : ' Vale se o novo limite de ' + ano + ' começar como a lei prevê.';
      out.innerHTML = 'Abrindo em ' + meses[mes - 1] + ' de ' + ano + ', você tem ' + txt + ' de atividade no ano.'
        + '<span class="big">' + brl.format(limite) + '</span>'
        + 'é o máximo que você pode faturar nesse ano (' + brl.format(base) + ' por mês).' + extra;
    };
    selAno.addEventListener('change', calc);
    selMes.addEventListener('change', calc);
    calc();
  }
})();
