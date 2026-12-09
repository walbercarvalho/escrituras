/* Leitor dos livros traduzidos: páginas, sumário, busca, marcadores, destaques e ajustes de aparência.
   Os dados do livro (título, prefixo das referências, unidade, versão de estudo) vêm de window.JUB. */
(function () {
  "use strict";
  var D = document, R = D.documentElement, J = window.JUB, prefs = J.prefs;
  function $(s, r) { return (r || D).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || D).querySelectorAll(s)); }

  /* Armazenamento no navegador; quando ele recusa (página aberta como data:), fica só na memória. */
  var MEM = {};
  function ler(k, padrao) {
    try { var v = localStorage.getItem(J.chave + "-" + k); if (v !== null) return JSON.parse(v); }
    catch (e) { if (k in MEM) return MEM[k]; }
    return padrao;
  }
  function grava(k, v) {
    MEM[k] = v;
    /* a aparência vale para todos os livros; posição, marcadores e destaques, para cada livro */
    try { localStorage.setItem(k === "prefs" ? "leitor-prefs" : J.chave + "-" + k, JSON.stringify(v)); } catch (e) {}
  }

  var leitor = $("#leitor"), fluxo = $("#fluxo");
  var secoes = $$("section.cap", fluxo);
  var VS = $$(".vs", fluxo), N = VS.length;
  var acumulado = [], totalPal = 0;
  VS.forEach(function (el, i) {
    el._i = i;
    el._sec = el.closest("section");
    var num = $(".v", el);
    el._texto = num ? el.textContent.slice(num.textContent.length) : el.textContent;
    el._pal = (el._texto.match(/\S+/g) || []).length;
    acumulado.push(totalPal);
    totalPal += el._pal;
  });
  function ref(el) { return el ? el.getAttribute("data-ref") : ""; }
  function refLonga(el) { return el.getAttribute("data-rl") || ref(el); }
  function cauda(r) { return r.split(/[:,]/).pop(); }

  var sec = null, pagina = 0, paginas = 1, passo = 1, mapa = [], ancora = null;
  /* leitura: o ponto que o leitor escolheu ou alcançou virando páginas; os relayouts voltam a ele */
  var leitura = null;
  var historico = [];
  var marcadores = ler("marcadores", []), destaques = ler("destaques", []);
  var ppm = ler("ppm", 200), rodModo = ler("rodape", 0);
  var suave = matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth";

  function modoPag() { return R.getAttribute("data-modo") !== "rolagem"; }
  function aberto() { return !!$(".gaveta.on") || $("#aa").classList.contains("on"); }

  /* ---------- paginação ---------- */
  function medir() {
    if (!modoPag()) { fluxo.removeAttribute("style"); return; }
    var W = leitor.clientWidth, H = leitor.clientHeight;
    var dois = R.getAttribute("data-n") === "2";
    var G = dois ? Math.max(40, Math.round(W * 0.06)) : 60;
    passo = W + G;
    fluxo.style.width = W + "px";
    fluxo.style.height = H + "px";
    fluxo.style.columnCount = dois ? "2" : "1";
    fluxo.style.columnGap = G + "px";
    fluxo.style.setProperty("--h", H + "px");
  }
  var faixaRange = D.createRange();
  function faixa(el) {
    faixaRange.selectNodeContents(el);
    var rs = faixaRange.getClientRects();
    if (!rs.length) rs = el.getClientRects();
    if (!rs.length) return { ini: 0, fim: 0 };
    var b = fluxo.getBoundingClientRect().left;
    return { ini: Math.floor((rs[0].left - b + 2) / passo), fim: Math.floor((rs[rs.length - 1].left - b + 2) / passo) };
  }
  function abreSecao(s) {
    if (sec === s) return;
    if (sec) sec.classList.remove("atual");
    sec = s;
    sec.classList.add("atual");
  }
  function mapear() {
    mapa = $$(".vs", sec).map(function (el) { var f = faixa(el); return { el: el, ini: f.ini, fim: f.fim }; });
    var ult = sec.lastElementChild;
    paginas = Math.max(1, (mapa.length ? mapa[mapa.length - 1].fim : faixa(ult).fim) + 1);
  }
  function mostra(p, anima) {
    pagina = Math.max(0, Math.min(p, paginas - 1));
    fluxo.classList.toggle("anima", !!anima);
    fluxo.style.transform = "translateX(" + (-pagina * passo) + "px)";
    atualiza();
    leitura = ancora;
  }
  function irPara(el, anima) {
    if (!el) return;
    var s = el.tagName === "SECTION" ? el : el.closest("section");
    if (modoPag()) {
      if (s !== sec) { abreSecao(s); mapear(); anima = false; }
      mostra(el === s ? 0 : faixa(el).ini, anima);
    } else {
      sec = s;
      var alvo = el === s ? s : el;
      leitor.scrollTop += alvo.getBoundingClientRect().top - leitor.getBoundingClientRect().top - (el === s ? 0 : 12);
      atualiza();
    }
    leitura = el;
  }
  function refaz(alvo) {
    alvo = alvo || leitura || secoes[0];
    medir();
    if (modoPag()) {
      var s = alvo.tagName === "SECTION" ? alvo : alvo.closest("section");
      if (sec) sec.classList.remove("atual");
      sec = null;
      abreSecao(s);
      mapear();
    }
    irPara(alvo, false);
  }

  /* ---------- virar a página ---------- */
  var ultimaVirada = Date.now();
  function palavrasDaPagina(p) {
    var t = 0;
    mapa.forEach(function (m) { if (m.ini <= p && m.fim >= p) t += m.el._pal / (m.fim - m.ini + 1); });
    return t;
  }
  function aprende() {
    var agora = Date.now(), dt = agora - ultimaVirada;
    ultimaVirada = agora;
    if (!modoPag() || dt < 4000 || dt > 180000) return;
    var pal = palavrasDaPagina(pagina);
    if (pal < 20) return;
    var taxa = pal / (dt / 60000);
    ppm = Math.max(80, Math.min(600, ppm * 0.85 + taxa * 0.15));
    grava("ppm", Math.round(ppm));
  }
  function proxima() {
    if (!modoPag()) { leitor.scrollBy({ top: leitor.clientHeight * 0.9, behavior: suave }); return; }
    if (pagina < paginas - 1) { aprende(); mostra(pagina + 1, true); return; }
    var i = secoes.indexOf(sec);
    if (i < secoes.length - 1) { aprende(); abreSecao(secoes[i + 1]); mapear(); mostra(0, false); }
    else aviso("Fim do texto traduzido até aqui");
  }
  function anterior() {
    if (!modoPag()) { leitor.scrollBy({ top: -leitor.clientHeight * 0.9, behavior: suave }); return; }
    ultimaVirada = Date.now();
    if (pagina > 0) { mostra(pagina - 1, true); return; }
    var i = secoes.indexOf(sec);
    if (i > 0) { abreSecao(secoes[i - 1]); mapear(); mostra(paginas - 1, false); }
  }
  function capituloAnterior() {
    var s = secaoAtual(), i = secoes.indexOf(s);
    var primeiro = $(".vs", s);
    var noInicio = !ancora || ancora === s || ancora === primeiro && (!modoPag() || pagina === 0);
    salvaHistorico();
    irPara(noInicio && i > 0 ? secoes[i - 1] : s);
  }
  function proximoCapitulo() {
    var i = secoes.indexOf(secaoAtual());
    if (i < secoes.length - 1) { salvaHistorico(); irPara(secoes[i + 1]); }
  }
  function secaoAtual() { return ancora ? (ancora.tagName === "SECTION" ? ancora : ancora._sec) : secoes[0]; }

  /* ---------- estado e rodapé ---------- */
  function ancoraRolagem() {
    var topo = leitor.getBoundingClientRect().top + 4;
    var capa = secoes[0];
    if (capa.getBoundingClientRect().bottom > topo + 60) return capa;
    var lo = 0, hi = N - 1;
    while (lo < hi) {
      var m = (lo + hi) >> 1;
      if (VS[m].getBoundingClientRect().bottom > topo) hi = m; else lo = m + 1;
    }
    return VS[lo];
  }
  function versosNaPagina() {
    if (!modoPag()) return ancora && ancora._sec ? [ancora] : [];
    return mapa.filter(function (m) { return m.ini <= pagina && m.fim >= pagina; }).map(function (m) { return m.el; });
  }
  function minutos(pal) {
    var m = pal / ppm;
    if (m < 1) return "menos de 1 min";
    if (m < 60) return Math.round(m) + " min";
    var h = Math.floor(m / 60), r = Math.round(m % 60);
    return h + " h" + (r ? " " + r + " min" : "");
  }
  var tSalva = 0;
  function atualiza() {
    if (modoPag()) {
      /* âncora: o primeiro versículo que começa nesta página; se nenhum começa, o que continua da anterior */
      var comeca = null, continua = null;
      for (var i = 0; i < mapa.length; i++) {
        var m = mapa[i];
        if (m.ini === pagina) { comeca = m.el; break; }
        if (m.ini > pagina) break;
        if (m.fim >= pagina && !continua) continua = m.el;
      }
      ancora = comeca || continua || sec;
    } else {
      ancora = ancoraRolagem();
      sec = ancora.tagName === "SECTION" ? ancora : ancora._sec;
    }
    var s = secaoAtual(), titulo = s.getAttribute("data-titulo") || "";
    $("#cabeca").textContent = titulo;
    $("#topo-tit").textContent = titulo ? J.titulo + " · " + titulo : J.titulo;

    var vis = versosNaPagina(), ult = vis.length ? vis[vis.length - 1] : null;
    var lidas = ult ? acumulado[ult._i] + ult._pal : (ancora && ancora._sec ? acumulado[ancora._i] : 0);
    if (!ult && ancora && ancora.tagName === "SECTION" && ancora !== secoes[0]) { var pv = $(".vs", ancora); lidas = pv ? acumulado[pv._i] : 0; }
    var pct = Math.round(100 * lidas / totalPal);
    $("#prog").style.width = pct + "%";
    $("#rod-dir").textContent = s === secoes[0] ? "" : pct + "%";

    var esq = "";
    if (s !== secoes[0]) {
      var i0 = ancora && ancora._sec ? ancora._i : ($(".vs", s) || VS[0])._i;
      var ultSec = $$(".vs", s).pop();
      var modo = rodModo % 4;
      if (!modoPag() && modo === 2) modo = 3;
      if (modo === 0) esq = minutos(acumulado[ultSec._i] + ultSec._pal - acumulado[i0]) + " restantes " + J.no;
      else if (modo === 1) esq = minutos(totalPal - acumulado[i0]) + " restantes no livro";
      else if (modo === 2) esq = "Página " + (pagina + 1) + " de " + paginas + " " + J.no;
      else esq = "Posição " + (i0 + 1) + " de " + N;
    }
    $("#rod-esq").textContent = esq;

    var faixaCtl = $("#ctl-faixa");
    if (D.activeElement !== faixaCtl) faixaCtl.value = ancora && ancora._sec ? ancora._i : 0;
    $("#ctl-ref").textContent = ancora && ancora._sec ? ref(ancora) : (s === secoes[0] ? "Capa" : titulo);
    $("#ctl-pct").textContent = pct + "% lido";
    var voltar = $("#ctl-voltar");
    if (historico.length) {
      var h = D.getElementById(historico[historico.length - 1]);
      voltar.hidden = false;
      voltar.textContent = "Voltar a " + (h && h._sec ? ref(h) : (h && h.getAttribute("data-titulo")) || "capa");
    } else voltar.hidden = true;

    var marcado = vis.some(function (el) { return marcadores.indexOf(el.id) >= 0; });
    $("#marcador-canto").classList.toggle("on", marcado);
    $("#bt-marca").classList.toggle("ativo", marcado);

    clearTimeout(tSalva);
    tSalva = setTimeout(function () { if (leitura) grava("pos", leitura.id); }, 300);
  }

  /* ---------- histórico de saltos ---------- */
  function salvaHistorico() {
    if (!ancora) return;
    if (historico[historico.length - 1] !== ancora.id) historico.push(ancora.id);
    if (historico.length > 30) historico.shift();
  }
  function volta() {
    var id = historico.pop();
    var el = id && D.getElementById(id);
    if (el) irPara(el); else atualiza();
  }

  /* ---------- menus ---------- */
  function mostraMenu(sim) { D.body.classList.toggle("chrome", sim); }
  function fechaPaineis() {
    $$(".gaveta.on").forEach(function (g) { g.classList.remove("on"); });
    $("#veu").classList.remove("on");
    $("#aa").classList.remove("on");
    escondePop();
  }
  function fechaTudo() { fechaPaineis(); mostraMenu(false); }
  function abreGaveta(id) {
    fechaPaineis();
    mostraMenu(false);
    $(id).classList.add("on");
    $("#veu").classList.add("on");
  }

  /* ---------- toques, deslizes, roda e teclado ---------- */
  var IGNORA = "#topo,#controle,.gaveta,#aa,#sel-pop,#rod-esq,#veu,button,a,input,label,sup.d";
  var x0 = null, y0 = 0;
  D.addEventListener("pointerdown", function (e) {
    if (e.button || e.target.closest(IGNORA)) { x0 = null; return; }
    x0 = e.clientX; y0 = e.clientY;
  });
  D.addEventListener("pointerup", function (e) {
    if (x0 === null) return;
    var dx = e.clientX - x0, dy = e.clientY - y0;
    x0 = null;
    if (temSelecao()) return;
    if (aberto()) { fechaPaineis(); return; }
    if (modoPag() && Math.abs(dx) > 45 && Math.abs(dx) > Math.abs(dy) * 1.4) { mostraMenu(false); if (dx < 0) proxima(); else anterior(); return; }
    if (Math.abs(dx) > 8 || Math.abs(dy) > 8) return;
    if (D.body.classList.contains("chrome") && e.pointerType !== "mouse") { mostraMenu(false); return; }
    var w = innerWidth;
    if (!modoPag()) { mostraMenu(true); return; }
    if (e.clientX < w * 0.28) anterior();
    else if (e.clientX > w * 0.62) proxima();
    else mostraMenu(!D.body.classList.contains("chrome"));
  });

  /* Com mouse, a barra de cima e o controle de baixo aparecem quando o ponteiro chega perto da borda
     de cima ou de baixo, e somem sozinhos depois de um tempo parado longe deles. */
  var tMenu = 0;
  function agendaFecha(ms) {
    clearTimeout(tMenu);
    tMenu = setTimeout(function () {
      if (aberto() || D.activeElement === $("#ctl-faixa") || $("#topo:hover, #controle:hover")) { agendaFecha(1500); return; }
      mostraMenu(false);
    }, ms || 2200);
  }
  D.addEventListener("pointermove", function (e) {
    if (e.pointerType !== "mouse" || aberto()) return;
    var perto = e.clientY < 90 || e.clientY > innerHeight - 120;
    if (perto) { mostraMenu(true); agendaFecha(); }
  });
  D.addEventListener("pointercancel", function () { x0 = null; });

  var rUlt = 0, rBloq = false, rAc = 0;
  addEventListener("wheel", function (e) {
    if (!modoPag() || e.ctrlKey || e.target.closest(".gaveta,#aa")) return;
    e.preventDefault();
    var t = Date.now();
    if (t - rUlt > 220) { rBloq = false; rAc = 0; }
    rUlt = t;
    if (rBloq) return;
    rAc += Math.abs(e.deltaY) >= Math.abs(e.deltaX) ? e.deltaY : e.deltaX;
    if (Math.abs(rAc) >= 30) { rBloq = true; escondePop(); if (rAc > 0) proxima(); else anterior(); }
  }, { passive: false });

  D.addEventListener("keydown", function (e) {
    if (e.target.matches && e.target.matches("input[type=search]")) { if (e.key === "Escape") fechaTudo(); return; }
    if (e.altKey || e.ctrlKey || e.metaKey) return;
    var k = e.key, pag = modoPag();
    if (k === "Escape") { fechaTudo(); return; }
    if (aberto() && k !== "/") return;
    var faz = true;
    if (k === "ArrowRight" || k === "PageDown" || (pag && k === "ArrowDown")) proxima();
    else if (k === "ArrowLeft" || k === "PageUp" || (pag && k === "ArrowUp")) anterior();
    else if (k === " ") { if (e.shiftKey) anterior(); else proxima(); }
    else if (!pag && k === "ArrowDown") leitor.scrollBy({ top: 70 });
    else if (!pag && k === "ArrowUp") leitor.scrollBy({ top: -70 });
    else if (k === "Home") irPara(secaoAtual());
    else if (k === "End") { var vs = $$(".vs", secaoAtual()); irPara(vs[vs.length - 1]); }
    else if (k === "/") abreBusca();
    else if (k === "t" || k === "T") abreSumario("sumario");
    else if (k === "b" || k === "B") alternaMarcador();
    else if (k === "a" || k === "A") abreAa();
    else faz = false;
    if (faz) e.preventDefault();
  });

  var rolagemPendente = false;
  leitor.addEventListener("scroll", function () {
    if (modoPag() || rolagemPendente) return;
    rolagemPendente = true;
    requestAnimationFrame(function () { rolagemPendente = false; atualiza(); leitura = ancora; escondePop(); });
  });

  /* ---------- barra superior e controle ---------- */
  $("#bt-sumario").addEventListener("click", function () { abreSumario("sumario"); });
  $("#bt-busca").addEventListener("click", abreBusca);
  $("#bt-aa").addEventListener("click", function (e) { e.stopPropagation(); if ($("#aa").classList.contains("on")) fechaPaineis(); else abreAa(); });
  $("#bt-marca").addEventListener("click", alternaMarcador);
  $("#veu").addEventListener("click", fechaPaineis);
  $$(".gaveta .fecha").forEach(function (b) { b.addEventListener("click", fechaPaineis); });
  $("#comecar").addEventListener("click", function () { irPara(secoes[1]); });
  $("#rod-esq").addEventListener("click", function () { rodModo = (rodModo + 1) % 4; if (!modoPag() && rodModo === 2) rodModo = 3; grava("rodape", rodModo); atualiza(); });
  var faixaCtl = $("#ctl-faixa");
  faixaCtl.addEventListener("input", function () { $("#ctl-ref").textContent = ref(VS[+faixaCtl.value]); });
  faixaCtl.addEventListener("change", function () { salvaHistorico(); irPara(VS[+faixaCtl.value]); faixaCtl.blur(); });
  $("#ctl-ant").addEventListener("click", capituloAnterior);
  $("#ctl-prox").addEventListener("click", proximoCapitulo);
  $("#ctl-voltar").addEventListener("click", volta);

  /* ---------- sumário, marcadores e destaques ---------- */
  function esc(t) { return t.replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function trecho(t, n) { t = t.replace(/\s+/g, " ").trim(); return t.length > n ? t.slice(0, n).replace(/\s+\S*$/, "") + "…" : t; }
  var abaAtual = "sumario";
  function abreSumario(aba) {
    abaAtual = aba || abaAtual;
    $$("#gaveta-sumario .abas button").forEach(function (b) { b.setAttribute("aria-selected", String(b.dataset.aba === abaAtual)); });
    var ul = $("#lista-sumario"), html = "";
    if (abaAtual === "sumario") {
      var atual = secaoAtual();
      secoes.slice(1).forEach(function (s) {
        var pv = $(".vs", s);
        html += '<li' + (s === atual ? ' class="atual"' : "") + '><button type="button" data-ir="' + s.id + '"><span class="ref">' + esc(s.getAttribute("data-titulo")) + '</span><span class="trecho">' + esc(trecho(pv ? pv._texto : "", 110)) + "</span></button></li>";
      });
    } else {
      var lista = (abaAtual === "marcadores" ? marcadores : destaques).map(function (id) { return D.getElementById(id); }).filter(Boolean);
      lista.sort(function (a, b) { return a._i - b._i; });
      lista.forEach(function (el) {
        html += '<li><button type="button" data-ir="' + el.id + '"><span class="ref">' + esc(ref(el)) + '</span><span class="trecho">' + esc(trecho(el._texto, 140)) + '</span></button><button type="button" class="tira" data-tira="' + el.id + '" aria-label="Remover">×</button></li>';
      });
      if (!lista.length) html = '<li class="vazio">' + (abaAtual === "marcadores"
        ? "Nenhum marcador ainda. Toque no centro da página e use o ícone de marcador no alto, ou a tecla B."
        : "Nenhum destaque ainda. Selecione um trecho do texto e escolha Destacar.") + "</li>";
    }
    ul.innerHTML = html;
    if (!$("#gaveta-sumario").classList.contains("on")) abreGaveta("#gaveta-sumario");
    var a = $("li.atual", ul);
    if (a) a.scrollIntoView({ block: "center" });
  }
  $$("#gaveta-sumario .abas button").forEach(function (b) { b.addEventListener("click", function () { abreSumario(b.dataset.aba); }); });
  function cliqueLista(e) {
    var tira = e.target.closest("[data-tira]");
    if (tira) {
      var id = tira.dataset.tira;
      if (abaAtual === "marcadores") { marcadores = marcadores.filter(function (x) { return x !== id; }); grava("marcadores", marcadores); }
      else { destaques = destaques.filter(function (x) { return x !== id; }); grava("destaques", destaques); pintaDestaques(); }
      abreSumario(abaAtual);
      atualiza();
      return;
    }
    var b = e.target.closest("[data-ir]");
    if (!b) return;
    var el = D.getElementById(b.dataset.ir);
    salvaHistorico();
    fechaTudo();
    irPara(el);
    if (el.classList.contains("vs")) pisca(el);
  }
  $("#lista-sumario").addEventListener("click", cliqueLista);
  $("#lista-busca").addEventListener("click", cliqueLista);

  function alternaMarcador() {
    var vis = versosNaPagina();
    var ja = vis.filter(function (el) { return marcadores.indexOf(el.id) >= 0; }).map(function (el) { return el.id; });
    if (ja.length) {
      marcadores = marcadores.filter(function (x) { return ja.indexOf(x) < 0; });
      aviso("Marcador removido");
    } else if (ancora && ancora._sec) {
      marcadores.push(ancora.id);
      aviso("Marcador em " + ref(ancora));
    } else return;
    grava("marcadores", marcadores);
    atualiza();
  }
  function pintaDestaques() { VS.forEach(function (el) { el.classList.toggle("destaque", destaques.indexOf(el.id) >= 0); }); }
  function pisca(el) { el.classList.remove("piscar"); void el.offsetWidth; el.classList.add("piscar"); }

  /* ---------- busca ---------- */
  var indice = null;
  function normaliza(t) {
    var s = "", mapaPos = [];
    for (var i = 0; i < t.length; i++) {
      var n = t[i].normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase();
      for (var j = 0; j < n.length; j++) { s += n[j]; mapaPos.push(i); }
    }
    return { s: s, m: mapaPos };
  }
  function abreBusca(termo) {
    abreGaveta("#gaveta-busca");
    var c = $("#busca-campo");
    if (typeof termo === "string") { c.value = termo; busca(); }
    setTimeout(function () { c.focus(); c.select(); }, 60);
  }
  var tBusca = 0;
  $("#busca-campo").addEventListener("input", function () { clearTimeout(tBusca); tBusca = setTimeout(busca, 180); });
  function busca() {
    var q = $("#busca-campo").value.trim(), ul = $("#lista-busca"), info = $("#busca-info");
    if (q.length < 2) { ul.innerHTML = ""; info.textContent = q ? "Digite ao menos duas letras." : ""; return; }
    if (!indice) indice = VS.map(function (el) { var n = normaliza(el._texto); return { el: el, t: el._texto, s: n.s, m: n.m }; });
    var nq = normaliza(q).s, html = "", total = 0, ocorr = 0;
    indice.forEach(function (it) {
      var p = it.s.indexOf(nq);
      if (p < 0) return;
      total++;
      for (var k = p; k >= 0; k = it.s.indexOf(nq, k + nq.length)) ocorr++;
      if (total > 300) return;
      var a = it.m[p], b = it.m[p + nq.length - 1] + 1;
      var ini = Math.max(0, a - 55), fim = Math.min(it.t.length, b + 70);
      var antes = it.t.slice(ini, a), depois = it.t.slice(b, fim);
      if (ini > 0) antes = "…" + antes.replace(/^\S*\s/, "");
      if (fim < it.t.length) depois = depois.replace(/\s\S*$/, "") + "…";
      html += '<li><button type="button" data-ir="' + it.el.id + '"><span class="ref">' + esc(ref(it.el)) + '</span><span class="trecho">' + esc(antes) + "<mark>" + esc(it.t.slice(a, b)) + "</mark>" + esc(depois) + "</span></button></li>";
    });
    ul.innerHTML = html;
    info.textContent = total ? ocorr + (ocorr === 1 ? " ocorrência" : " ocorrências") + " em " + total + (total === 1 ? " versículo" : " versículos") + (total > 300 ? " (mostrando 300)" : "") : "Nenhum resultado.";
  }

  /* ---------- seleção: destacar, copiar, buscar, ver no estudo ---------- */
  var pop = $("#sel-pop"), selAtual = null;
  function temSelecao() { var s = getSelection(); return s && !s.isCollapsed && s.toString().trim().length > 0; }
  function versoDe(n) { var e = n && (n.nodeType === 1 ? n : n.parentElement); return e ? e.closest(".vs") : null; }
  function escondePop() { pop.classList.remove("on"); selAtual = null; }
  var tSel = 0;
  D.addEventListener("selectionchange", function () { clearTimeout(tSel); tSel = setTimeout(avaliaSelecao, 160); });
  function avaliaSelecao() {
    if (!temSelecao()) { escondePop(); return; }
    var s = getSelection(), r = s.getRangeAt(0);
    if (!fluxo.contains(r.commonAncestorContainer)) { escondePop(); return; }
    var a = versoDe(r.startContainer) || versoDe(r.endContainer), b = versoDe(r.endContainer) || a;
    if (!a) { escondePop(); return; }
    var lista = VS.slice(Math.min(a._i, b._i), Math.max(a._i, b._i) + 1);
    selAtual = { versos: lista, texto: s.toString().replace(/\s+/g, " ").trim() };
    var todos = lista.every(function (el) { return destaques.indexOf(el.id) >= 0; });
    $('[data-a="destacar"]', pop).textContent = todos ? "Remover destaque" : "Destacar";
    $('[data-a="buscar"]', pop).hidden = selAtual.texto.length > 40;
    pop.classList.add("on");
    var rc = r.getBoundingClientRect(), pw = pop.offsetWidth, ph = pop.offsetHeight;
    var top = rc.top - ph - 10;
    if (top < 8) top = rc.bottom + 10;
    pop.style.top = Math.min(top, innerHeight - ph - 8) + "px";
    pop.style.left = Math.max(8, Math.min(innerWidth - pw - 8, rc.left + rc.width / 2 - pw / 2)) + "px";
  }
  ["pointerdown", "mousedown"].forEach(function (t) { pop.addEventListener(t, function (e) { e.preventDefault(); }); });
  pop.addEventListener("click", function (e) {
    var b = e.target.closest("button");
    if (!b || !selAtual) return;
    var a = b.dataset.a, vs = selAtual.versos, texto = selAtual.texto;
    var r = vs.length > 1 ? refLonga(vs[0]) + "–" + cauda(ref(vs[vs.length - 1])) : refLonga(vs[0]);
    if (vs.length > 1 && vs[0]._sec !== vs[vs.length - 1]._sec) r = refLonga(vs[0]) + " a " + ref(vs[vs.length - 1]);
    if (a === "destacar") {
      var todos = vs.every(function (el) { return destaques.indexOf(el.id) >= 0; });
      vs.forEach(function (el) {
        var i = destaques.indexOf(el.id);
        if (todos && i >= 0) destaques.splice(i, 1);
        if (!todos && i < 0) destaques.push(el.id);
      });
      grava("destaques", destaques);
      pintaDestaques();
      aviso(todos ? "Destaque removido" : "Destaque salvo");
    } else if (a === "copiar") {
      copia("“" + texto + "” (" + r + ")");
    } else if (a === "buscar") {
      getSelection().removeAllRanges();
      escondePop();
      abreBusca(texto);
      return;
    } else if (a === "estudo") {
      window.open(J.estudo + "#" + (vs[0].getAttribute("data-e") || vs[0].id), "_blank");
    }
    getSelection().removeAllRanges();
    escondePop();
  });
  function copia(t) {
    function reserva() {
      var ta = D.createElement("textarea");
      ta.value = t; ta.style.position = "fixed"; ta.style.opacity = "0";
      D.body.appendChild(ta); ta.select();
      try { D.execCommand("copy"); aviso("Copiado com a referência"); } catch (e) { aviso("Não foi possível copiar"); }
      ta.remove();
    }
    if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(t).then(function () { aviso("Copiado com a referência"); }, reserva);
    else reserva();
  }
  var tAviso = 0;
  function aviso(t) {
    var a = $("#aviso");
    a.textContent = t;
    a.classList.add("on");
    clearTimeout(tAviso);
    tAviso = setTimeout(function () { a.classList.remove("on"); }, 1700);
  }

  /* ---------- painel Aa ---------- */
  function tamAtual() { return prefs.tam == null ? J.tamPadrao() : prefs.tam; }
  function marcaAa() {
    $$("#aa .op").forEach(function (g) {
      var v = g.dataset.p === "n" ? prefs.n : prefs[g.dataset.p];
      $$("button", g).forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.v === v)); });
    });
    $$("#aa .chk input").forEach(function (c) { c.checked = prefs[c.dataset.p] === "sim"; });
    var t = tamAtual(), html = "";
    J.TAMS.forEach(function (px, i) { html += '<i class="' + (i <= t ? "on" : "") + '" data-i="' + i + '" title="' + px + ' px"></i>'; });
    $("#pontos").innerHTML = html;
    $("#op-n").hidden = innerWidth < 900 || prefs.modo === "rolagem";
  }
  function muda(k, v) {
    var alvo = leitura;
    prefs[k] = v;
    grava("prefs", prefs);
    J.aplica(prefs);
    marcaAa();
    refaz(alvo);
  }
  function abreAa() { fechaPaineis(); mostraMenu(true); marcaAa(); $("#aa").classList.add("on"); }
  $$("#aa .op").forEach(function (g) {
    g.addEventListener("click", function (e) { var b = e.target.closest("button"); if (b) muda(g.dataset.p, b.dataset.v); });
  });
  $$("#aa .chk input").forEach(function (c) { c.addEventListener("change", function () { muda(c.dataset.p, c.checked ? "sim" : "nao"); }); });
  $$("#aa .tam > button").forEach(function (b) {
    b.addEventListener("click", function () { muda("tam", Math.max(0, Math.min(J.TAMS.length - 1, tamAtual() + Number(b.dataset.t)))); });
  });
  $("#pontos").addEventListener("click", function (e) { var i = e.target.closest("i"); if (i) muda("tam", Number(i.dataset.i)); });
  $("#restaurar").addEventListener("click", function () {
    for (var k in J.PADRAO) prefs[k] = J.PADRAO[k];
    muda("tam", null);
  });
  D.addEventListener("pointerdown", function (e) {
    if ($("#aa").classList.contains("on") && !e.target.closest("#aa,#bt-aa")) { $("#aa").classList.remove("on"); }
  }, true);
  if (window.matchMedia) {
    var mq = matchMedia("(prefers-color-scheme: dark)");
    if (mq.addEventListener) mq.addEventListener("change", function () { if (prefs.tema === "sistema") atualiza(); });
  }

  /* ---------- tamanho da janela ---------- */
  var tRes = 0, largura = innerWidth, altura = innerHeight;
  addEventListener("resize", function () {
    clearTimeout(tRes);
    tRes = setTimeout(function () {
      if (innerWidth === largura && innerHeight === altura) return;
      largura = innerWidth; altura = innerHeight;
      var alvo = leitura;
      J.aplica(prefs);
      marcaAa();
      refaz(alvo);
    }, 140);
  });

  /* ---------- início ---------- */
  pintaDestaques();
  var hash = decodeURIComponent((location.hash || "").slice(1));
  var inicial = (hash && D.getElementById(hash)) || D.getElementById(ler("pos", "") || "capa") || secoes[0];
  if (inicial.tagName !== "SECTION" && !inicial.classList.contains("vs")) inicial = inicial.closest("section") || secoes[0];
  refaz(inicial);
  /* ao abrir, mostra a barra por alguns segundos para o leitor saber onde ficam as opções */
  mostraMenu(true);
  agendaFecha(3500);
  if (D.fonts && D.fonts.ready) D.fonts.ready.then(function () { refaz(leitura); });
})();
