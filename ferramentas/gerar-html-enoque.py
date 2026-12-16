"""Gera a versão de estudo de 1 Enoque em ge'ez (enoque-leitura.html) a partir de _trabalho/capNN/dados.json
e do texto de trabalho _trabalho/fonte/henoch-NNN.txt. Usa o CSS da versão de estudo de Jubileus."""
from pathlib import Path
import html
import json
import re

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "05-traducao/enoque/01-geez-dillmann"
WORK = BASE / "_trabalho"
TARGET = BASE / "enoque-leitura.html"
esc = html.escape


def pt(t):
    return esc(t).replace("[?]", '<span class="doubt">[?]</span>')


caps = [json.loads(p.read_text(encoding="utf-8")) for p in sorted(WORK.glob("cap*/dados.json"), key=lambda p: int(p.parent.name[3:]))]
assert caps and caps[0]["capitulo"] == 1
geez = {}
for c in caps:
    n = c["capitulo"]
    for l in (WORK / "fonte" / f"henoch-{n:03d}.txt").read_text(encoding="utf-8").splitlines():
        if "\t" in l:
            k, t = l.split("\t", 1)
            geez[(n, k)] = t
    assert [k for (m, k) in geez if m == n] == list(c["versiculos"]), n

css = re.search(r"<style>(.*?)</style>", (ROOT / "05-traducao/jubileus/01-edicao-comparada/jubileus-leitura.html").read_text(encoding="utf-8"), re.S).group(1)
nv = sum(len(c["versiculos"]) for c in caps)
marks = sum(v["pt"].count("[?]") for c in caps for v in c["versiculos"].values())
out = ('<!doctype html>\n<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
       f'<title>1 Enoque em ge’ez: capítulos {caps[0]["capitulo"]} a {caps[-1]["capitulo"]}, aprovado (F108)</title><style>{css}</style></head><body><main>')
out += ('<header><div class="kicker">መጽሐፈ ሄኖክ</div><h1>1 Enoque</h1><p class="meta">Livro de Henok · ge’ez de Dillmann (1851) · Português do Brasil</p>'
        f'<div class="stats"><span class="draft">Rascunho conferido</span><span>{len(caps)} capítulos, {nv} versículos</span><span>{marks} marcas de dúvida</span></div>'
        '<p class="notice">Texto-base: Liber Henoch aethiopice, Dillmann 1851, na transcrição de HaCohen conferida na imagem do impresso; trocas de letra registradas em _trabalho. Texto em elaboração: as dúvidas e a aprovação de Walber continuam pendentes.</p><nav>')
out += "".join(f'<a href="#capitulo-{c["capitulo"]}">Capítulo {c["capitulo"]}</a>' for c in caps)
out += '<a href="#notas">Notas</a><a href="../../../REVISAO-PENDENTE.md">Revisão futura</a></nav></header>'
for c in caps:
    n = c["capitulo"]
    out += f'<section id="capitulo-{n}"><h2>Capítulo {n}</h2><p class="meta">{esc(c["estado"])}</p>'
    for k, v in c["versiculos"].items():
        out += (f'<article class="unit" id="v{n}-{k}"><h3>{n}:{k}</h3><p class="original" lang="gez">{esc(geez[(n, k)])}</p>'
                f'<p class="portugues">{pt(v["pt"])}</p>'
                + "".join(f'<a class="noteref" href="#{i.lower()}">Nota {i}</a> ' for i in v["notas"]) + "</article>")
    out += "</section>"
out += '<section id="notas"><h2>Notas da tradução</h2>'
for c in caps:
    out += f'<h2>Capítulo {c["capitulo"]}</h2>'
    for nt in c["notas"]:
        out += f'<article class="note" id="{nt["id"].lower()}"><h3>{nt["id"]} · {esc(nt["titulo"])}</h3><p>{esc(nt["texto"])}</p><a class="noteref" href="#capitulo-{c["capitulo"]}">Voltar ao capítulo</a></article>'
out += "</section><footer><p>O ge’ez é a única tradição antiga que conserva 1 Enoque inteiro; os fragmentos aramaicos de Qumran (4Q201 e outros) têm cobertura parcial e estão traduzidos à parte.</p></footer></main></body></html>\n"
assert "�" not in out and "—" not in out
TARGET.write_text(out, encoding="utf-8", newline="\n")
print(json.dumps({"capitulos": len(caps), "versiculos": nv, "marcas_duvida": marks}))
