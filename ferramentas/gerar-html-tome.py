"""Gera a versão de estudo (HTML) do Evangelho de Tomé (NHC II,2) a partir dos dados de cada página."""
from pathlib import Path
import html
import json
import re

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "05-traducao/nag-hammadi/01-evangelho-de-tome"
PAGES = sorted((p for p in (BOOK / "_trabalho").glob("tome-*-dados.json")), key=lambda p: int(re.search(r"(\d+)", p.name).group(1)))


def escaped(text):
    return html.escape(str(text)).replace("\n", "<br>\n")


def generate():
    data = [json.loads(p.read_text(encoding="utf-8")) for p in PAGES]
    nums = [d["pagina"] for d in data]
    parts = ["""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Evangelho de Tomé: NHC II,2</title>
<style>
:root {color-scheme: light; font-family: Georgia, "Times New Roman", serif; color: #26231e; background: #faf8f3}
* {box-sizing: border-box}
body {max-width: 54rem; margin: auto; padding: 2rem 1.4rem 5rem; font-size: 1.22rem; line-height: 1.7}
a {color: #315f72; text-underline-offset: .2em}
h1,h2,h3 {line-height: 1.25}
h1 {font-size: 2.3rem; margin-bottom: .6rem}
h2 {font-size: 1.85rem; margin-top: 3rem}
h3 {font-size: 1.1rem; margin-bottom: .4rem}
header {border-bottom: 1px solid #d4cabb; padding-bottom: 1.5rem}
.status,.source,.conventions {font: .96rem/1.6 system-ui, sans-serif}
.status {padding: .8rem 1rem; border-left: 4px solid #987736; background: #f1e9d9}
nav {display: flex; flex-wrap: wrap; gap: .5rem; margin: 1rem 0}
nav a {padding: .25rem .75rem; border: 1px solid #c9c0b1; border-radius: .3rem}
.unit {padding: .9rem 0 1.3rem; border-bottom: 1px solid #ddd5c8; break-inside: avoid}
.original {font-family: "Segoe UI Historic", "Antinoou", "Noto Sans Coptic", serif; font-size: 1.35rem; line-height: 1.8; margin: .3rem 0 .7rem}
.translation {margin: .3rem 0}
.doubt {background: #ffe4a3; color: #503b07; border-radius: .2em; white-space: nowrap}
.notes {font-size: 1rem; line-height: 1.65}
.notes article {margin: 1.3rem 0}
.notes h3 {font-family: system-ui, sans-serif; font-size: .95rem}
.notes p {margin-top: .4rem}
.top {font: .9rem system-ui, sans-serif}
:target {scroll-margin-top: 1rem}
@media (max-width: 600px) {body {padding: 1rem .9rem 3rem; font-size: 1.1rem} h1 {font-size: 1.85rem} .original {font-size: 1.25rem}}
@media print {body {max-width: none; background: white; color: black; font-size: 11pt; padding: 0} nav,.top {display: none} h2 {break-before: page} .original {font-size: 13pt} .doubt {background: none; font-weight: bold} a {color: inherit}}
</style>
</head>
<body>
<header id="inicio">
<p class="source">Projeto Escrituras · versão de estudo · __DATA__</p>
<h1>Evangelho de Tomé</h1>
<p>Nag Hammadi, Códice II, tratado 2 (NHC II,2) · páginas 32 a 51 do códice · copta saídico com traços licopolitanos</p>
<p class="status"><strong>Rascunho conferido do tratado inteiro, aprovado por Walber em 25/12/2026 (F132).</strong> Páginas traduzidas e conferidas: __PAGS__. Há __DUV__ marcas de dúvida, abertas para a revisão futura (F28).</p>
<p>Copta acima do português, com página e linha do códice. O número do dito fica entre parênteses onde ele começa. As notas ficam ao fim de cada página; as diferenças com o grego de P. Oxy. 654 estão nas notas, nunca no texto.</p>
<p class="conventions"><strong>Convenções:</strong> [palavras], acrescentadas para a frase fechar em português; <span class="doubt">[?]</span>, dúvida para revisão. Texto-base: edição de Paul Dilley no Coptic Scriptorium (CC-BY 4.0), conferida na imagem da edição de Layton (Brill).</p>
<nav aria-label="Escolher página">"""]
    parts.extend(f'<a href="#pagina-{c}">Página {c}</a>' for c in nums)
    parts.append("</nav></header><main>")
    for c, d in zip(nums, data):
        parts.append(f'<section aria-labelledby="pagina-{c}"><h2 id="pagina-{c}">Página {c}</h2>')
        parts.append(f'<p class="source">Linhas {escaped(d["linhas_codice"])} · ditos: {escaped(d["ditos"])}. Conferência: {escaped(d["conferencia"])}</p>')
        parts.append(f'<p class="top"><a href="#notas-{c}">Notas desta página</a> · <a href="#inicio">Escolher outra página</a></p>')
        for row in d["linhas"]:
            n = escaped(row["numero"])
            translation = escaped(row["portugues"]).replace("[?]", '<span class="doubt" title="Dúvida para revisão futura">[?]</span>')
            parts.append(f'<article class="unit" id="linha-{c}-{n}"><h3>{c},{n}</h3><p class="original" lang="cop">{escaped(row["original"])}</p>'
                         f'<p class="translation" lang="pt-BR">{translation}</p></article>')
        parts.append(f'<section class="notes" aria-labelledby="notas-{c}"><h2 id="notas-{c}">Notas da página {c}</h2>')
        for note in d["notas"]:
            parts.append(f'<article id="nota-{c}-{escaped(note["id"])}"><h3>{escaped(note["id"] + " · " + note["linhas"])}</h3><p>{escaped(note["texto"])}</p></article>')
        parts.append('<article><h3>Diferenças de sinal e de quebra de linha entre Dilley e Layton</h3>'
                     + "".join(f"<p>{escaped(x)}</p>" for x in d["diferencas_layton"]) + "</article>")
        parts.append('</section><p class="top"><a href="#inicio">Voltar às páginas</a></p></section>')
    parts.append('<p class="source"><a href="tome-leitura-fluida.html">Leitura corrida</a></p>')
    parts.append("</main></body></html>\n")
    rendered = "\n".join(parts)
    duv = sum(row["portugues"].count("[?]") for d in data for row in d["linhas"])
    rendered = (rendered.replace("__DUV__", str(duv)).replace("__PAGS__", ", ".join(nums))
                .replace("__DATA__", data[-1]["data"]))
    assert "—" not in rendered
    output = BOOK / "tome-leitura.html"
    output.write_text(rendered, encoding="utf-8", newline="\n")
    return output


if __name__ == "__main__":
    print(generate().relative_to(ROOT))
