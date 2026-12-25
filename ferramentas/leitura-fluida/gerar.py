"""Gera o leitor de cada livro traduzido e a estante (F44 e F45).

Uso: python ferramentas/leitura-fluida/gerar.py                      (gera todos os livros e a estante)
     python ferramentas/leitura-fluida/gerar.py --exportar <pasta>   (só exporta para o portal; não gera nada em 05-traducao)

A exportação grava na pasta indicada, para cada livro, <id>.json com o mesmo texto do leitor (formato
exportacao-oficina/1, descrito no projeto do portal) e <id>.html, cópia do leitor já gerado. Na subpasta
modelo/ vão as três peças que montam o leitor (modelo.html, leitor.css e leitor.js), para o portal montar
com elas o leitor de outros livros (F140).

Cada livro tem uma ficha em livros.json e uma tabela de nomes em nomes/<id>.tsv. O texto sai dos
arquivos _trabalho/*-dados.json do livro; a versão de estudo e o glossário não mudam. A página de
cada livro junta modelo.html, leitor.css e leitor.js num arquivo só, que abre sem internet.

Formatos:
  versiculos  um versículo por linha (Jubileus, 1 Enoque); unidade "capítulo"
  rolo        linhas do rolo em texto corrido, com o número pequeno onde cada linha começa;
              o vacat e a troca de coluna abrem parágrafo (F45); unidade "coluna"

Tabela de nomes (TSV, uma linha por forma do texto de estudo):
  forma       como o nome aparece na tradução de estudo
  portugues   forma portuguesa corrente; em maiúsculas (SENHOR) sai em versalete
  original    escrita original, mostrada entre parênteses na primeira vez de cada capítulo ou coluna
  capitulos   vazio (sempre), "N" (só no N), "<N" (antes do N) ou ">=N" (do N em diante)
  excecao     não troca quando o nome vem seguido deste texto (depois de um espaço, ou colado
              quando o texto começa por vírgula ou outro sinal); "N|texto" vale só no capítulo N;
              várias separadas por ";"
  artigo      "sim" quando a forma portuguesa pede artigo (o Senhor, do Senhor, ao Senhor)
"""
from pathlib import Path
import html
import json
import re
import subprocess
import sys

AQUI = Path(__file__).resolve().parent
ROOT = AQUI.parent.parent
ESTANTE = ROOT / "05-traducao/estante.html"
PREPS = ("de", "da", "do", "das", "dos")
ESCRITA_ORIGINAL = re.compile(r"[\u0590-\u05FF\u1200-\u137F\u2C80-\u2CFF\u0370-\u03FF]")
CONTRAI = {(p, a): c for p, cs in {"de": "do da dos das", "a": "ao à aos às", "em": "no na nos nas", "por": "pelo pela pelos pelas"}.items()
           for a, c in zip(("o", "a", "os", "as"), cs.split())}
SEM_ARTIGO = {"o", "a", "os", "as", "do", "da", "dos", "das", "ao", "aos", "no", "na", "nos", "nas", "pelo", "pela", "pelos", "pelas",
              "seu", "teu", "meu", "nosso", "vosso", "seus", "teus", "meus", "nossos", "vossos",
              "este", "esse", "estes", "esses", "deus", "monte", "rio"}
ROMANOS = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100}


def romano(t):
    t = t.upper()
    n = 0
    for a, b in zip(t, t[1:] + " "):
        v = ROMANOS[a]
        n += -v if ROMANOS.get(b, 0) > v else v
    return n


class Nomes:
    def __init__(self, arquivo):
        self.t = {}
        for linha in arquivo.read_text(encoding="utf-8").splitlines()[1:]:
            if not linha.strip():
                continue
            c = (linha.split("\t") + [""] * 6)[:6]
            exc = []
            for e in filter(None, (x.strip() for x in c[4].split(";"))):
                cap, _, txt = e.rpartition("|")
                exc.append((int(cap) if cap else None, txt))
            art = c[5].strip()
            self.t.setdefault(c[0], []).append({"pt": c[1], "orig": c[2], "regra": c[3].strip(), "exc": exc,
                                                "artigo": "o" if art == "sim" else art})
        chaves = "|".join(re.escape(k) for k in sorted(self.t, key=len, reverse=True))
        self.rx = re.compile(r"(?<![\w’])(" + chaves + r")(?![\w])")
        self.rx_par = re.compile(r"(?<![\w’])(" + chaves + r")(\]?) \(([^()]*)\)")

    def linha_de(self, chave, cap, depois):
        """A linha da tabela que vale para esta ocorrência, ou None quando o nome fica como está."""
        for n in self.t[chave]:
            if any((c is None or c == cap) and (not txt or depois.startswith(txt if txt[:1] in ",;:." else " " + txt)) for c, txt in n["exc"]):
                continue
            r = n["regra"]
            if (not r or (r.startswith("<") and cap < int(r[1:])) or (r.startswith(">=") and cap >= int(r[2:]))
                    or (r.isdigit() and cap == int(r))):
                return n
        return None

    def tira_glosa(self, texto, cap, cont):
        """Tira a glosa entre parênteses da versão de estudo; se ela terminava em preposição (Senhor de), a preposição fica."""
        def f(m):
            depois = texto[m.end():]
            if not self.linha_de(m.group(1), cap, depois):
                return m.group(0)
            cont["parenteses_antigos"] += 1
            prep = m.group(3).split()[-1] if m.group(3).split() else ""
            glosa = m.group(3).strip()
            marca_orig = f"\x05{glosa}\x06" if ESCRITA_ORIGINAL.search(glosa) else ""
            if prep in PREPS and not re.match(r"\s*\[?(?:" + "|".join(PREPS) + r")\b", depois):
                cont["preposicoes"] += 1
                return m.group(1) + marca_orig + m.group(2) + " " + prep
            return m.group(1) + marca_orig + m.group(2)
        return self.rx_par.sub(f, texto)

    def troca(self, texto, cap, vistos, cont, ctx=""):
        """Põe a forma portuguesa no texto e o original entre parênteses na primeira vez da unidade.
        ctx é o texto da linha anterior, para decidir início de frase e artigo quando o nome abre a linha."""
        texto = self.tira_glosa(texto, cap, cont)
        saida, pos = "", 0
        self.contrai_anterior = None
        for m in self.rx.finditer(texto):
            chave = m.group(1)
            mo = re.match(r"\x05([^\x06]*)\x06", texto[m.end():])
            fim = m.end() + (mo.end() if mo else 0)
            d = self.linha_de(chave, cap, texto[fim:])
            if not d:
                continue
            antes = saida + texto[pos:m.start()]
            pt = d["pt"]
            if pt.isupper() and len(pt) > 1:
                pt = "\x03" + pt.capitalize() + "\x04"
            sozinho = antes.strip() in ("", "[")
            inicio = inicio_de_frase((ctx + " " + antes) if sozinho else antes)
            if d["artigo"]:
                art = d["artigo"]
                pm = re.search(r"(\S+)(\s\[?)$", antes)
                prev = pm.group(1).lower() if pm else (ctx.split() or [""])[-1].lower().strip("[]")
                if not pm and sozinho and (prev, art) in CONTRAI:
                    # a preposição ficou no fim da linha anterior: quem chama contrai lá (de | céus > dos | céus)
                    self.contrai_anterior = (prev, CONTRAI[(prev, art)])
                elif pm and (prev, art) in CONTRAI:
                    novo = CONTRAI[(prev, art)]
                    antes = antes[: pm.start(1)] + (novo.capitalize() if pm.group(1)[0].isupper() else novo) + pm.group(2)
                elif pm and "\x02" in pm.group(1):
                    # logo depois de um nome que ganhou parênteses: decide pela palavra antes deles ("Deus (El, אל) Altíssimo")
                    if re.sub(r"\x01[^\x02]*\x02", "", antes).split()[-1].lower() != "deus":
                        pt = (art.capitalize() if inicio else art) + " " + pt
                elif prev.strip("[],") not in SEM_ARTIGO and not (sozinho and prev in PREPS + ("a", "em", "por")):
                    pt = (art.capitalize() if inicio else art) + " " + pt
            elif pt[0].islower() and inicio:
                pt = pt[0].upper() + pt[1:]
            if chave not in vistos:
                vistos.add(chave)
                # a forma da própria linha, quando a versão de estudo a registrou; senão, a da tabela
                orig = d["orig"]
                if mo:
                    orig = mo.group(1) if d["pt"] == chave else mo.group(1).split(",")[0].strip()
                if d["pt"] == chave:
                    pt += f"\x01 ({orig})\x02" if orig else ""
                else:
                    pt += f"\x01 ({chave}, {orig})\x02" if orig else f"\x01 ({chave})\x02"
                cont["parenteses"] += 1
            cont["trocas"] += 1
            saida, pos = antes + pt, fim
        return saida + texto[pos:]


def inicio_de_frase(antes):
    return not antes.strip() or re.search(r"[.:;!?“\"]\s*$", antes) is not None


def marca(texto):
    t = html.escape(texto, quote=False)
    t = t.replace("\x01", '<span class="orig">').replace("\x02", "</span>")
    t = t.replace("\x03", '<span class="vl">').replace("\x04", "</span>")
    t = t.replace("[?]", '<sup class="d" title="dúvida aberta, ver versão de estudo">?</sup>')
    t = re.sub(r"\[(\.\.\.|…)\]", '<span class="lac" title="lacuna">[…]</span>', t)
    t = t.replace("\n", "<br>")
    return re.sub(r"\[([^\[\]]+)\]", r'<span class="a" title="acrescentado ou reconstruído">\1</span>', t)


def a(x):
    return html.escape(str(x), quote=True)


# ---------- formatos ----------

def secao(sid, titulo, pequeno, grande, corpo):
    return (f'<section class="cap" id="{a(sid)}" data-titulo="{a(titulo)}">'
            f'<h2 class="titulo"><small>{html.escape(pequeno)}</small><span>{html.escape(grande)}</span></h2>\n'
            + "\n".join(corpo) + "\n</section>")


def livro_versiculos(f, nomes, cont):
    secoes = []
    # ordem numérica: cap100 vem depois de cap99, e não depois de cap10
    num = lambda p: [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", p.as_posix())]
    for p in sorted((f["_pasta"]).glob(f["dados"][0]), key=num):
        b = json.loads(p.read_text(encoding="utf-8"))
        cap = b["capitulo"]
        vistos, versos = set(), []
        # 1 Enoque guarda os versículos como {"N": {"pt": ...}} em capNN/dados.json
        regs = b.get("registros") or [{"unidade": f"{cap}:{k}", "portugues": v["pt"]} for k, v in b["versiculos"].items()]
        for r in regs:
            cont["unidades"] += 1
            pt = marca(nomes.troca(r["portugues"], cap, vistos, cont))
            if r["unidade"] == "prologo":
                secoes.append(secao("prologo", "Prólogo", f["titulo"], "Prólogo", [
                    f'<p class="vs prologo" id="vprologo" data-ref="Prólogo" data-rl="{a(f["titulo"])}, prólogo">{pt}</p>']))
                continue
            v = r["unidade"].split(":")[1]
            versos.append(f'<p class="vs" id="v{cap}-{v}" data-ref="{cap}:{v}" data-rl="{a(f["prefixo"])} {cap}:{v}">'
                          f'<span class="v">{v}</span>{pt}</p>')
        secoes.append(secao(f"c{cap}", f"Capítulo {cap}", "Capítulo", str(cap), versos))
    return secoes, sum(1 for s in secoes if 'id="prologo"' not in s[:80])


def quebras_vacat(d):
    """Linhas antes das quais o rolo deixa um espaço em branco (vacat)."""
    antes = set()
    for e in d.get("vacat") or []:
        m = re.search(r",\s*(\d+)", e)
        if m:
            n = int(m.group(1))
            antes.add(n + 1 if e.strip().lower().startswith("após") else n)
    linhas = d.get("linhas") or []
    for i, l in enumerate(linhas):
        o = (l.get("original") or "").strip()
        num = int(re.match(r"\d+", str(l["numero"])).group())
        if o.startswith("vacat"):
            antes.add(num)
        if o.endswith("vacat") and i + 1 < len(linhas):
            antes.add(int(re.match(r"\d+", str(linhas[i + 1]["numero"])).group()))
    return antes


def paragrafos(linhas, cap, sid, ref_de, rl_de, e_de, nomes, vistos, cont, antes=(), ctx=None):
    pars, atual = [], []
    for l in linhas:
        cont["unidades"] += 1
        num = str(l["numero"])
        n0 = int(re.match(r"\d+", num).group())
        if atual and n0 in antes:
            pars.append(atual)
            atual = []
        pt = marca(nomes.troca(l["portugues"], cap, vistos, cont, ctx[0]))
        if nomes.contrai_anterior and atual:
            prep, novo = nomes.contrai_anterior
            atual[-1], k = re.subn(r"\b" + prep + r"(\]?) </span>$", novo + r"\1 </span>", atual[-1])
            cont["preposicoes"] += k
        ctx[0] = l["portugues"]
        atual.append(f'<span class="vs" id="v{a(sid)}-{a(num)}" data-ref="{a(ref_de(num))}" data-rl="{a(rl_de(num))}" '
                     f'data-e="{a(e_de(num))}"><span class="v">{html.escape(num)}</span>{pt} </span>')
    if atual:
        pars.append(atual)
    return ['<p class="par">' + "".join(p).rstrip() + "</p>" for p in pars]


def livro_rolo(f, nomes, cont):
    colunas, extras, ctx = [], [], [""]
    for padrao in f["dados"]:
        for p in sorted(f["_pasta"].glob(padrao)):
            d = json.loads(p.read_text(encoding="utf-8"))
            if "unidades" in d:
                extras.append(d)
            else:
                colunas.append(d)
    # coluna em número romano (Mar Morto) ou página do códice em algarismos (Nag Hammadi)
    num = lambda c: int(c) if c.isdigit() else romano(c)
    colunas.sort(key=lambda d: num(d.get("coluna") or d.get("unidade")))
    secoes = []
    for d in colunas:
        col = d.get("coluna") or d.get("unidade")
        cap = num(col)
        corpo = paragrafos(d["linhas"], cap, col, lambda n: f"{col},{n}", lambda n: f"{f['prefixo']} {col},{n}",
                           lambda n: f"linha-{col}-{n}", nomes, set(), cont, quebras_vacat(d), ctx)
        uni = f["unidade"].capitalize()
        secoes.append(secao(f"c{col}", f"{uni} {col}", uni, col, corpo))
    for d in extras:
        sigla = f.get("sigla_extra", "Fragmentos")
        corpo, vistos = [], set()
        for u in d["unidades"]:
            fr = u["fragmento"]
            corpo.append(f'<span class="fr">Fragmento {html.escape(fr)}</span>')
            corpo += paragrafos(u["linhas"], 999, f"{sigla}-{fr}", lambda n, fr=fr: f"{fr},{n}",
                                lambda n, fr=fr: f"{sigla} {fr},{n}", lambda n, fr=fr: f"linha-{sigla}-{fr}-{n}",
                                nomes, vistos, cont, (), ctx)
        secoes.append(secao(f"c{sigla}", f.get("titulo_extra", sigla), "Apêndice", sigla, corpo))
    return secoes, len(colunas)


FORMATOS = {"versiculos": livro_versiculos, "rolo": livro_rolo}


def gera_livro(f):
    f["_pasta"] = ROOT / f["pasta"]
    nomes = Nomes(AQUI / "nomes" / f"{f['id']}.tsv")
    cont = {"trocas": 0, "parenteses": 0, "parenteses_antigos": 0, "preposicoes": 0, "unidades": 0}
    secoes, n = FORMATOS[f["formato"]](f, nomes, cont)
    uni = f["unidade"]
    js_livro = json.dumps({"chave": f["chave"], "titulo": f["titulo"], "no": f"no {uni}" if uni == "capítulo" else f"na {uni}",
                           "estudo": f["estudo"]}, ensure_ascii=False)[1:-1]
    orig = f'<p class="geez">{html.escape(f["original"])}</p>' if f.get("original") else ""
    estante = Path("../" * len(Path(f["pasta"]).relative_to("05-traducao").parts) + "estante.html").as_posix()
    pagina = (AQUI / "modelo.html").read_text(encoding="utf-8")
    trocas = {
        "__CSS__": (AQUI / "leitor.css").read_text(encoding="utf-8").strip(),
        "__JS__": (AQUI / "leitor.js").read_text(encoding="utf-8").strip(),
        "__CONTEUDO__": "\n".join(secoes),
        "__TOTAL__": str(cont["unidades"]),
        "__MAX__": str(cont["unidades"] - 1),
        "__LIVRO__": js_livro,
        "__ORIGINAL__": orig,
        "__SOBRE__": html.escape(f["sobre"]),
        "__ANTERIOR__": html.escape(f"{uni.capitalize()} anterior"),
        "__PROXIMO__": html.escape(("Próximo " if uni == "capítulo" else "Próxima ") + uni),
        "__ESTUDO__": a(f["estudo"]),
        "__ESTANTE__": a(estante),
        "__LINGUA__": html.escape(f["lingua"]),
        "__SUBTITULO__": html.escape(f["subtitulo"]),
        "__TITULO__": html.escape(f["titulo"]),
    }
    for chave, valor in trocas.items():
        assert chave in pagina, chave
        pagina = pagina.replace(chave, valor)
    assert "—" not in pagina and "__" not in re.sub(r"<script>.*?</script>|<style>.*?</style>", "", pagina, flags=re.S)
    (f["_pasta"] / f["saida"]).write_text(pagina, encoding="utf-8", newline="\n")
    f["_conta"] = f"{n} {f['unidade_plural']}"
    print(f["id"], json.dumps(cont, ensure_ascii=False))


def gera_estante(livros):
    cartoes = []
    for f in livros:
        href = Path(f["pasta"]).relative_to("05-traducao").as_posix() + "/" + f["saida"]
        orig = f'<span class="o">{html.escape(f["original"])}</span>' if f.get("original") else ""
        conta = f["_conta"]
        cartoes.append(
            f'<a class="livro" href="{a(href)}" style="--c:{a(f["cor"])}">'
            f'<span class="capa"><span class="t">{html.escape(f["titulo"])}</span>{orig}</span>'
            f'<span class="info"><b>{html.escape(f["titulo"])}</b><span>{html.escape(f["subtitulo"])}</span>'
            f'<span>{html.escape(f["lingua"].capitalize())} · {html.escape(conta)}</span></span></a>')
    pagina = (AQUI / "estante-modelo.html").read_text(encoding="utf-8").replace("__LIVROS__", "\n".join(cartoes))
    assert "—" not in pagina
    ESTANTE.write_text(pagina, encoding="utf-8", newline="\n")
    print("estante", len(livros), "livros")


# ---------- exportação para o portal ----------

IDIOMAS = {"ge’ez": "gez", "hebraico": "he", "aramaico": "arc"}
PECAS = ("modelo.html", "leitor.css", "leitor.js")
PALAVRAS_ORIGINAIS = re.compile(r"[\u0590-\u05FF\u1200-\u137F]+(?:[ \u05BE][\u0590-\u05FF\u1200-\u137F]+)*")
MARCAS = re.compile(r"\x01([^\x02]*)\x02|\x03([^\x04]*)\x04|(\[\?\])|(\[(?:\.\.\.|…)\])|\[([^\[\]]+)\]|(\n)")


def nos(texto, idioma):
    """O texto já com os nomes trocados, em trechos e marcas: as mesmas que marca() transforma em HTML."""
    saida, pos = [], 0
    for m in MARCAS.finditer(texto):
        if m.start() > pos:
            saida.append(texto[pos:m.start()])
        original, versalete, duvida, lacuna, acrescimo, _ = m.groups()
        if original is not None:
            no = {"t": "original", "c": original.strip().removeprefix("(").removesuffix(")")}
            escrita = PALAVRAS_ORIGINAIS.findall(no["c"])
            if len(escrita) == 1:
                no.update(texto=escrita[0], idioma=idioma)
        elif versalete is not None:
            no = {"t": "versalete", "c": versalete}
        elif duvida:
            no = {"t": "duvida"}
        elif lacuna:
            no = {"t": "lacuna"}
        elif acrescimo is not None:
            no = {"t": "acrescimo", "c": nos(acrescimo, idioma)}
        else:
            no = {"t": "quebra"}
        saida.append(no)
        pos = m.end()
    if pos < len(texto):
        saida.append(texto[pos:])
    return saida


def exporta_versiculos(f, nomes, cont, idioma):
    divisoes = []
    num = lambda p: [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", p.as_posix())]
    for p in sorted(f["_pasta"].glob(f["dados"][0]), key=num):
        b = json.loads(p.read_text(encoding="utf-8"))
        cap, vistos, versos = b["capitulo"], set(), []
        regs = b.get("registros") or [{"unidade": f"{cap}:{k}", "portugues": v["pt"]} for k, v in b["versiculos"].items()]
        for r in regs:
            conteudo = nos(nomes.troca(r["portugues"], cap, vistos, cont), idioma)
            if r["unidade"] == "prologo":
                divisoes.append({"id": "prologo", "tipo": "prologo", "rotulo": "Prólogo", "estado": b.get("estado"), "unidades": [
                    {"n": "1", "ref": "Prólogo", "rotulo": f"{f['titulo']}, prólogo", "conteudo": conteudo}]})
                continue
            v = r["unidade"].split(":")[1]
            versos.append({"n": v, "ref": f"{cap}:{v}", "rotulo": f"{f['prefixo']} {cap}:{v}", "conteudo": conteudo})
        divisoes.append({"id": str(cap), "tipo": "capitulo", "rotulo": f"Capítulo {cap}", "estado": b.get("estado"), "unidades": versos})
    return divisoes


def exporta_linhas(linhas, cap, nomes, vistos, cont, idioma, antes, ctx, faz):
    """As linhas de uma coluna ou fragmento, com o número do parágrafo em que cada uma cai (como em paragrafos())."""
    unidades, textos, par = [], [], 1
    for l in linhas:
        num = str(l["numero"])
        abre = bool(unidades) and int(re.match(r"\d+", num).group()) in antes
        par += abre
        texto = nomes.troca(l["portugues"], cap, vistos, cont, ctx[0])
        if nomes.contrai_anterior and unidades and not abre:
            prep, novo = nomes.contrai_anterior
            textos[-1] = re.sub(r"\b" + prep + r"(\]?)$", novo + r"\1", textos[-1])
        ctx[0] = l["portugues"]
        textos.append(texto)
        unidades.append({**faz(num), "paragrafo": par, **({"equivale_declarado": l["versos"]} if l.get("versos") else {})})
    for u, texto in zip(unidades, textos):
        u["conteudo"] = nos(texto, idioma)
    return unidades


def exporta_rolo(f, nomes, cont, idioma):
    colunas, extras, ctx, divisoes = [], [], [""], []
    for padrao in f["dados"]:
        for p in sorted(f["_pasta"].glob(padrao)):
            d = json.loads(p.read_text(encoding="utf-8"))
            (extras if "unidades" in d else colunas).append(d)
    colunas.sort(key=lambda d: romano(d.get("coluna") or d.get("unidade")))
    for d in colunas:
        col = d.get("coluna") or d.get("unidade")
        divisoes.append({"id": col, "tipo": "coluna", "rotulo": f"Coluna {col}", "estado": d.get("estado"), "unidades": exporta_linhas(
            d["linhas"], romano(col), nomes, set(), cont, idioma, quebras_vacat(d), ctx,
            lambda n: {"n": n, "ref": f"{col},{n}", "rotulo": f"{f['prefixo']} {col},{n}"})})
    for d in extras:
        sigla, vistos, unidades = f.get("sigla_extra", "Fragmentos"), set(), []
        for i, u in enumerate(d["unidades"], 1):
            fr = u["fragmento"]
            unidades += [{**x, "paragrafo": i} for x in exporta_linhas(
                u["linhas"], 999, nomes, vistos, cont, idioma, (), ctx,
                lambda n: {"n": n, "ref": f"{fr},{n}", "rotulo": f"{sigla} {fr},{n}", "grupo": fr})]
        divisoes.append({"id": sigla, "tipo": "apendice", "rotulo": f.get("titulo_extra", sigla), "estado": d.get("estado"), "unidades": unidades})
    return divisoes


def exporta(livros, pasta):
    """Grava um JSON e uma cópia do leitor por livro. Exige os textos no git, para o commit gravado dizer a verdade."""
    git = lambda *c: subprocess.run(["git", "-C", str(ROOT), *c], capture_output=True, text=True, encoding="utf-8", check=True).stdout.strip()
    onde = ["--", *[f["pasta"] for f in livros], *[(AQUI / x).relative_to(ROOT).as_posix() for x in ("nomes", "livros.json", *PECAS)]]
    # diff, e não status: logo depois de gerar, o status acusa arquivo que só mudou a quebra de linha
    soltos = "\n".join(filter(None, (git("diff", "--name-only", "HEAD", *onde), git("ls-files", "--others", "--exclude-standard", *onde))))
    if soltos:
        sys.exit("Há textos ou leitores alterados sem commit; a exportação precisa deles no git:\n" + soltos)
    commit = git("rev-parse", "HEAD")
    pasta.mkdir(parents=True, exist_ok=True)
    for f in livros:
        if f["lingua"] not in IDIOMAS:
            print("não exportado", f["id"], "(o portal ainda não recebe livro em " + f["lingua"] + ")")
            continue
        f["_pasta"] = ROOT / f["pasta"]
        nomes = Nomes(AQUI / "nomes" / f"{f['id']}.tsv")
        cont = {"trocas": 0, "parenteses": 0, "parenteses_antigos": 0, "preposicoes": 0}
        faz = {"versiculos": exporta_versiculos, "rolo": exporta_rolo}[f["formato"]]
        divisoes = faz(f, nomes, cont, IDIOMAS[f["lingua"]])
        dados = {"esquema": "exportacao-oficina/1", "livro": f["id"], "chave": f["chave"], "formato": f["formato"], "titulo": f["titulo"],
                 "subtitulo": f["subtitulo"], "titulo_original": f.get("original") or None, "lingua": f["lingua"], "commit": commit, "divisoes": divisoes}
        (pasta / f"{f['id']}.json").write_text(json.dumps(dados, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
        (pasta / f"{f['id']}.html").write_text((f["_pasta"] / f["saida"]).read_text(encoding="utf-8"), encoding="utf-8", newline="\n")
        print("exportado", f["id"], len(divisoes), "divisões,", sum(len(d["unidades"]) for d in divisoes), "unidades")
    (pasta / "modelo").mkdir(exist_ok=True)
    for x in PECAS:
        (pasta / "modelo" / x).write_text((AQUI / x).read_text(encoding="utf-8"), encoding="utf-8", newline="\n")
    print("exportado o modelo do leitor:", ", ".join(PECAS))


def main():
    livros = json.loads((AQUI / "livros.json").read_text(encoding="utf-8"))
    if sys.argv[1:]:
        if len(sys.argv) != 3 or sys.argv[1] != "--exportar":
            sys.exit(__doc__.split("\n\n")[1])
        exporta(livros, Path(sys.argv[2]))
        return
    for f in livros:
        gera_livro(f)
    gera_estante(livros)


if __name__ == "__main__":
    main()
