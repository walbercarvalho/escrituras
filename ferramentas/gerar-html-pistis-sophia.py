"""Gera a versão de estudo (HTML) da Pistis Sophia (Códice Askew) a partir dos dados de cada capítulo."""
from pathlib import Path
import html
import json
import re

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "05-traducao/codice-askew/01-pistis-sophia"
CAPS = sorted((p for p in (BOOK / "_trabalho").glob("pistis-sophia-*-dados.json")), key=lambda p: int(re.search(r"(\d+)", p.name).group(1)))

CSS = """<style>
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
</style>"""


def escaped(text):
    return html.escape(str(text)).replace("\n", "<br>\n")


def generate():
    data = [json.loads(p.read_text(encoding="utf-8")) for p in CAPS]
    nums = [str(d["capitulo"]) for d in data]
    duv = sum(g["portugues"].count("[?]") for d in data for g in d["registros"])
    parts = [f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Pistis Sophia: Códice Askew</title>
{CSS}
</head>
<body>
<header id="inicio">
<p class="source">Projeto Escrituras · versão de estudo · {escaped(data[-1]["data"])}</p>
<h1>Pistis Sophia</h1>
<p>Códice Askew (Londres, British Library, Add MS 5114) · quatro livros, 148 capítulos · copta saídico</p>
<p class="status"><strong>Rascunho em andamento.</strong> Capítulos traduzidos e conferidos: {", ".join(nums)}. Há {duv} marcas de dúvida, abertas para a revisão futura (F28). Aguarda o ajuste de estilo de Walber no primeiro capítulo.</p>
<p>Copta acima do português, com capítulo e frase da fonte digital. As notas, as trocas registradas na linha copta e as diferenças com o impresso ficam ao fim de cada capítulo.</p>
<p class="conventions"><strong>Convenções:</strong> [palavras], acrescentadas para a frase fechar em português ou supridas pelo editor; <span class="doubt">[?]</span>, dúvida para revisão; termo preservado com a escrita original e o sentido entre parênteses na primeira vez do capítulo. Texto-base: corpus pistis.sophia do Coptic Scriptorium (CC-BY 4.0), conferido na imagem da edição de Carl Schmidt (Brill).</p>
<nav aria-label="Escolher capítulo">"""]
    parts.extend(f'<a href="#capitulo-{c}">Capítulo {c}</a>' for c in nums)
    parts.append("</nav></header><main>")
    for c, d in zip(nums, data):
        parts.append(f'<section aria-labelledby="capitulo-{c}"><h2 id="capitulo-{c}">Capítulo {c}</h2>')
        parts.append(f'<p class="source">Trecho: {escaped(d["trecho"])} Conferência: {escaped(d["conferencia"])}</p>')
        parts.append(f'<p class="top"><a href="#notas-{c}">Notas deste capítulo</a> · <a href="#inicio">Escolher outro capítulo</a></p>')
        for g in d["registros"]:
            v = g["unidade"].split(":")[1]
            translation = escaped(g["portugues"]).replace("[?]", '<span class="doubt" title="Dúvida para revisão futura">[?]</span>')
            parts.append(f'<article class="unit" id="frase-{c}-{v}"><h3>{escaped(g["unidade"])}</h3><p class="original" lang="cop">{escaped(g["original"])}</p>'
                         f'<p class="translation" lang="pt-BR">{translation}</p></article>')
        parts.append(f'<section class="notes" aria-labelledby="notas-{c}"><h2 id="notas-{c}">Notas do capítulo {c}</h2>')
        for note in d["notas"]:
            parts.append(f'<article id="nota-{escaped(note["id"])}"><h3>{escaped(note["id"] + " · " + note["frases"])}</h3><p>{escaped(note["texto"])}</p></article>')
        parts.append('<article><h3>Trocas registradas na linha copta (F37)</h3>'
                     + "".join(f'<p>{escaped(t["ref"])}: <span lang="cop">{escaped(t["recebida"])}</span> na fonte digital, <span lang="cop">{escaped(t["trabalho"])}</span> no texto de trabalho. {escaped(t["onde"])}. {escaped(t["motivo"])}</p>' for t in d["trocas"]) + "</article>")
        parts.append('<article><h3>Diferenças entre a fonte digital e Schmidt que não viraram troca</h3>'
                     + "".join(f"<p>{escaped(x)}</p>" for x in d["diferencas"]) + "</article>")
        parts.append('</section><p class="top"><a href="#inicio">Voltar aos capítulos</a></p></section>')
    parts.append('<p class="source"><a href="pistis-sophia-leitura-fluida.html">Leitura corrida</a></p>')
    parts.append("</main></body></html>\n")
    rendered = "\n".join(parts)
    assert "\u2014" not in rendered
    output = BOOK / "pistis-sophia-leitura.html"
    output.write_text(rendered, encoding="utf-8", newline="\n")
    return output


if __name__ == "__main__":
    print(generate().relative_to(ROOT))
