"""Atualiza os arquivos de leitura de Jubileus a partir dos capítulos já conferidos."""
from pathlib import Path
import html
import json
import re

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "05-traducao/jubileus/01-edicao-comparada"
WORK = BASE / "_trabalho"
TARGET = BASE / "jubileus-leitura.html"
escape = html.escape

def portuguese(text):
    return escape(text).replace("[?]", '<span class="doubt">[?]</span>')
books = [json.loads(p.read_text(encoding="utf-8")) for p in sorted(WORK.glob("jubileus-??-dados.json"))]
assert books and books[0]["capitulo"] == 1
rows = [r for b in books for r in b["registros"]]
assert len({r["unidade"] for r in rows}) == len(rows)
assert len({r["nota_id"].lower() for r in rows}) == len(rows)
for b in books:
    ch = b["capitulo"]
    expected = ([ "prologo" ] if ch == 1 else []) + [f"{ch}:{n}" for n in range(1, len(b["registros"]) + (0 if ch == 1 else 1))]
    assert [r["unidade"] for r in b["registros"]] == expected
    for r in b["registros"]:
        assert all(r.get(k) for k in ("geez", "portugues", "nota_id", "nota_titulo", "nota"))
    if ch == 1:
        continue
    md = f"# {b['livro']}\n\nCapítulo: {ch}.\nTexto-base: {b['base_continua']}.\nData: {b['data']}.\nEstado: **rascunho revisto** (revisão F49, 09-10/12/2026); dúvidas [?] e aprovação integral de Walber pendentes.\nComparação: {b['limites']}\nFormato: ge’ez acima do português; suplementos em colchetes; [?] remete às notas e à revisão futura.\n\n"
    for r in b["registros"]:
        md += f"## {r['unidade'].split(':')[1]}\n\n{r['geez']}\n\n"
        for comp in r.get("comparacoes", []):
            md += f"Comparação antiga ({comp['idioma']}): {comp['texto']}. {comp['testemunho']}.\n\n"
        md += f"{r['portugues']}\n\n[Nota {r['nota_id']}](#{r['nota_id'].lower()})\n\n"
    md += "## Notas do capítulo\n\n"
    for r in b["registros"]:
        md += f"<a id=\"{r['nota_id'].lower()}\"></a>\n\n### {r['nota_id']}: {r['nota_titulo']}\n\n{r['nota']}\n\n"
    md += "## Termos novos enviados ao glossário\n\n" + b.get("termos_glossario", "Escolhas lexicais e propostas onomásticas registradas em GLOSSARIO.md; páginas e limites nas consultas e notas deste capítulo.") + "\n"
    (BASE / f"jubileus-{ch:02}.md").write_text(md, encoding="utf-8", newline="\n")
    cons_path = WORK / f"jubileus-{ch:02}-consultas.json"
    if cons_path.exists():
        cons = json.loads(cons_path.read_text(encoding="utf-8"))
        cm = f"# Jubileus {ch}: consultas efetivamente realizadas\n\nAs páginas são da obra indicada. Imagem aberta no verbete é diferente de busca por palavra. A consulta não é certificação de sentido contextual nem de etimologia.\n\n"
        for c in cons:
            cm += f"- {c['obra']}, {c.get('verbete', c.get('secao', 'consulta'))}, p.{c['pagina_impressa']}/PDF{c['pagina_pdf']}: {c['uso']}. {c['consulta']}\n"
        (WORK / f"jubileus-{ch:02}-consultas.md").write_text(cm, encoding="utf-8", newline="\n")

# shortcut: mantém o CSS do HTML já aprovado; requer esse arquivo local para atualizar a leitura.
css = re.search(r"<style>(.*?)</style>", TARGET.read_text(encoding="utf-8"), re.S).group(1)
marks = sum(r["portugues"].count("[?]") for r in rows)
out = '<!doctype html>\n<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Jubileus: capítulos ' + ", ".join(str(b["capitulo"]) for b in books) + ', rascunho revisto</title><style>' + css + "</style></head><body><main>"
out += '<header><div class="kicker">መጽሐፈ ኩፋሌ</div><h1>Jubileus</h1><p class="meta">Livro das Divisões · Português do Brasil · 07/12/2026, revisto em 08/12/2026 e em 09-10/12/2026 (F49)</p><div class="stats"><span class="draft">Rascunho revisto</span><span>' + str(len(rows)-1) + ' versículos + prólogo</span><span>' + str(marks) + ' marcas de dúvida</span></div><p class="notice">Base contínua ge’ez de VanderKam (1989), transcrição Ran HaCohen autorizada. Comparações antigas ficam identificadas. Texto em elaboração: as dúvidas e a aprovação integral continuam pendentes.</p><nav>'
out += "".join(f'<a href="#capitulo-{b["capitulo"]}">Capítulo {b["capitulo"]}</a>' for b in books)
out += '<a href="#notas">Notas</a><a href="../../../REVISAO-PENDENTE.md">Revisão futura</a></nav></header>'
for b in books:
    out += f'<section id="capitulo-{b["capitulo"]}"><h2>Capítulo {b["capitulo"]}</h2><p class="meta">{escape(b["base_continua"])}</p><p class="meta">{escape(b["limites"])}</p>'
    for r in b["registros"]:
        vid = "v" + r["unidade"].replace(":", "-")
        out += f'<article class="unit" id="{vid}"><h3>{"Prólogo" if r["unidade"] == "prologo" else r["unidade"]}</h3><p class="original" lang="gez">{escape(r["geez"])}</p>'
        for c in r.get("comparacoes", []):
            out += f'<p class="meta">Comparação antiga: <span lang="grc">{escape(c["texto"])}</span> ({escape(c["testemunho"])}).</p>'
        out += f'<p class="portugues">{portuguese(r["portugues"])}</p><a class="noteref" href="#{r["nota_id"].lower()}">Nota {r["nota_id"]}</a></article>'
    out += "</section>"
out += '<section id="notas"><h2>Notas da tradução</h2>'
for b in books:
    out += f'<h2>Capítulo {b["capitulo"]}</h2>'
    for r in b["registros"]:
        out += f'<article class="note" id="{r["nota_id"].lower()}"><h3>{r["nota_id"]} · {r["unidade"]} · {escape(r["nota_titulo"])}</h3><p>{escape(r["nota"])}</p><a class="noteref" href="#v{r["unidade"].replace(":", "-")}">Voltar ao texto</a></article>'
out += "</section><footer><p>Ge’ez é a tradição antiga de tradução que conserva o livro completo; não é o original hebraico integral. Os fragmentos hebraicos e as citações antigas têm cobertura parcial. As opções comparadas não equivalem à recuperação certa de um original perdido.</p></footer></main></body></html>\n"
assert "\ufffd" not in out and "\u2014" not in out
TARGET.write_text(out, encoding="utf-8", newline="\n")
print(json.dumps({"capitulos": len(books), "versiculos": len(rows)-1, "prologos": 1, "notas": len(rows), "marcas_duvida": marks}))
