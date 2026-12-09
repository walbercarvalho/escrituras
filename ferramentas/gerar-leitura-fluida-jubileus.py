"""Gera a versão de leitura fluida de Jubileus (F44): leitor no estilo de livro eletrônico, só com o português.

O texto sai de _trabalho/jubileus-NN-dados.json; a página junta modelo.html, leitor.css e leitor.js de
ferramentas/leitura-fluida/ num arquivo só, que abre sem internet. Um versículo por linha.

Nomes e títulos com forma portuguesa corrente passam para essa forma; na primeira ocorrência
de cada capítulo vêm a forma transliterada e o ge'ez entre parênteses. A tabela fica em
ferramentas/jubileus-leitura-fluida-nomes.tsv. Palavra acrescentada: sem colchetes, em cinza.
Dúvida [?]: ponto de interrogação pequeno sobrescrito. Os arquivos de estudo não mudam.
"""
from pathlib import Path
import html
import json
import re

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "05-traducao/jubileus/01-edicao-comparada"
WORK = BASE / "_trabalho"
TARGET = BASE / "jubileus-leitura-fluida.html"
TABELA = ROOT / "ferramentas/jubileus-leitura-fluida-nomes.tsv"

NOMES = {}
for linha in TABELA.read_text(encoding="utf-8").splitlines()[1:]:
    t, pt, gz, cap = (linha.split("\t") + ["", "", ""])[:4]
    NOMES[t] = (pt, gz, cap.strip())
CHAVES = sorted(NOMES, key=len, reverse=True)
RX = re.compile(r"(?<![\w’])(" + "|".join(re.escape(k) for k in CHAVES) + r")(?![\w])")
RX_PAR = re.compile(r"(?<![\w’])(" + "|".join(re.escape(k) for k in CHAVES) + r") \([^()]*\)")
CONTRAI = {"de": "do", "a": "ao", "em": "no", "por": "pelo"}
SEM_ARTIGO = {"o", "do", "ao", "no", "pelo", "seu", "teu", "meu", "nosso", "vosso", "este", "esse"}


def vale(chave, cap, depois):
    regra = NOMES[chave][2]
    if chave == "Sala" and depois.startswith(" Sadimaw"):
        return False
    if chave == "Robel" and cap == 34 and depois.startswith(" e Tamnatares"):
        return False  # 34:8: Robel aqui é cidade, não o filho de Leya
    if not regra:
        return True
    if regra.startswith("<"):
        return cap < int(regra[1:])
    if regra.startswith(">="):
        return cap >= int(regra[2:])
    return cap == int(regra)


def inicio_de_frase(antes):
    return not antes.strip() or re.search(r"[.:;!?“\"]\s*$", antes) is not None


def troca_nomes(texto, cap, vistos, cont):
    texto, n = RX_PAR.subn(r"\1", texto)
    cont["parenteses_antigos"] += n
    saida, pos = [], 0
    for m in RX.finditer(texto):
        chave = m.group(1)
        if not vale(chave, cap, texto[m.end():]):
            continue
        antes = "".join(saida) + texto[pos:m.start()]
        pt, gz, _ = NOMES[chave]
        if chave == "Egziabher":
            pm = re.search(r"(\S+)\s$", antes)
            prev = pm.group(1) if pm else ""
            if prev.lower() in CONTRAI:
                novo = CONTRAI[prev.lower()]
                if prev[0].isupper():
                    novo = novo.capitalize()
                antes = antes[: pm.start(1)] + novo + " "
            elif prev.lower() not in SEM_ARTIGO:
                pt = ("O " if inicio_de_frase(antes) else "o ") + pt
        elif pt[0].islower() and inicio_de_frase(antes):
            pt = pt[0].upper() + pt[1:]
        if chave not in vistos:
            vistos.add(chave)
            pt += f" ({chave}, {gz})" if gz else f" ({chave})"
            cont["parenteses"] += 1
        cont["trocas"] += 1
        saida = [antes, pt]
        pos = m.end()
    return "".join(saida) + texto[pos:]


def marca(texto):
    t = html.escape(texto, quote=False).replace("", '<span class="orig">').replace("", "</span>")
    t = t.replace("[?]", '<sup class="d" title="dúvida aberta, ver versão de estudo">?</sup>')
    return re.sub(r"\[([^\[\]]+)\]", r'<span class="a" title="acrescentado">\1</span>', t)


PASTA = ROOT / "ferramentas/leitura-fluida"

def main():
    livros = [json.loads(p.read_text(encoding="utf-8")) for p in sorted(WORK.glob("jubileus-??-dados.json"))]
    cont = {"trocas": 0, "parenteses": 0, "parenteses_antigos": 0, "versiculos": 0}
    secoes = []
    for b in livros:
        cap = b["capitulo"]
        vistos = set()
        versos = []
        for r in b["registros"]:
            cont["versiculos"] += 1
            pt = marca(troca_nomes(r["portugues"], cap, vistos, cont))
            if r["unidade"] == "prologo":
                secoes.append('<section class="cap" id="prologo" data-titulo="Prólogo">'
                              '<h2 class="titulo"><small>Jubileus</small><span>Prólogo</span></h2>'
                              f'<p class="vs prologo" id="vprologo" data-ref="Prólogo">{pt}</p></section>')
                continue
            v = r["unidade"].split(":")[1]
            versos.append(f'<p class="vs" id="v{cap}-{v}" data-ref="{cap}:{v}"><span class="v">{v}</span>{pt}</p>')
        secoes.append(f'<section class="cap" id="c{cap}" data-titulo="Capítulo {cap}">'
                      f'<h2 class="titulo"><small>Capítulo</small><span>{cap}</span></h2>\n' + "\n".join(versos) + "\n</section>")
    pagina = (PASTA / "modelo.html").read_text(encoding="utf-8")
    for chave, valor in {
        "__CSS__": (PASTA / "leitor.css").read_text(encoding="utf-8").strip(),
        "__JS__": (PASTA / "leitor.js").read_text(encoding="utf-8").strip(),
        "__CONTEUDO__": "\n".join(secoes),
        "__ULTIMO__": str(livros[-1]["capitulo"]),
        "__TOTAL__": str(cont["versiculos"]),
        "__MAX__": str(cont["versiculos"] - 1),
    }.items():
        assert pagina.count(chave) == 1, chave
        pagina = pagina.replace(chave, valor)
    assert "—" not in pagina
    TARGET.write_text(pagina, encoding="utf-8", newline="\n")
    print(json.dumps(cont, ensure_ascii=False))


if __name__ == "__main__":
    main()
